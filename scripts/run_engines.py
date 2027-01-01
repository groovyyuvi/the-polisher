#!/usr/bin/env python3
"""The Polisher — Tier 2 engine runner.

Reads TOOLS-MANIFEST.json, considers only tools whose run class is `default`,
detects which are already installed, runs the installed ones in parallel with
the standard exclude list and a hard per-tool timeout, and writes
.polisher/engine-results.json in the TARGET project.

It NEVER installs anything. A tool that is not already on PATH (or in the
target's node_modules/.bin) is reported as skipped-missing, not fetched.
A tool with no non-interactive scan form (manual service, dashboard, library
call, skill, needs a live URL) is reported as skipped-manual with the reason.

For every check in the checklist carrying an [engine: <name>] tag, if that
tool did not run, the check is listed in the results as UNVERIFIED material:
the audit step marks those checks UNVERIFIED, with the tool named. An engine
failure is never a silent skip and never a guessed verdict.

Zero-dependency: Python 3 standard library only.

Usage:
    python3 scripts/run_engines.py <target> [--url <live-url>]
        [--timeout <seconds-per-tool>] [--manifest <path>] [--checklist <dir>]
"""

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

# Standard exclude list (ENGINES.md, per-target profile, 15 Dec 26): data
# payloads, bundled/minified assets, vendored code, generated files, media.
EXCLUDE_DIRS = ["node_modules", "vendor", "Pods", "dist", "build", ".git", ".polisher"]
EXCLUDE_GLOBS = ["*.min.js"]

DEFAULT_TIMEOUT = 600  # seconds per tool, hard

# Detection: binary looked up on PATH (or in the target's node_modules/.bin).
BINARIES = {
    "Semgrep": "semgrep",
    "Gitleaks": "gitleaks",
    "Trivy": "trivy",
    "npm audit": "npm",
    "TruffleHog": "trufflehog",
    "osv-scanner": "osv-scanner",
    "Nuclei": "nuclei",
    "CodeQL CLI": "codeql",
    "SkillSpector": "skillspector",
    "Lighthouse": "lighthouse",
    "Promptfoo": "promptfoo",
    "Knip": "knip",
    "madge": "madge",
    "dependency-cruiser": "depcruise",
    "Vitest": "vitest",
    "ESLint": "eslint",
    "license-checker": "license-checker",
    "fastlane": "fastlane",
    "k6": "k6",
    "BackstopJS": "backstop",
    "ghost-qa": "ghost-qa",
    "agent-browser CLI": "agent-browser",
    "Maestro": "maestro",
    "Stylelint": "stylelint",
}

# Default-class tools this script never executes, with the reason. These are
# manual services, dashboards, library calls, references, skills (agent-run,
# gate-governed) or target-setup procedures — not target scans.
MANUAL = {
    "CanaryTokens": "manual service: plant a decoy token and wait for the alert; no scan to run",
    "Supabase Security Advisor": "manual dashboard step in the target's Supabase project; no CLI",
    "OWASP CheatSheetSeries": "reference, not a scanner: it executes nothing",
    "vibe-shield / vibe-condom": "agent-run scan pass over agent-config files; no installable CLI captured",
    "Presidio": "Python API procedure, not a CLI; run by the audit step, not this script",
    "axe-core": "library call inside the target's own tests, not a CLI",
    "Mailpit": "a local service to start and inspect, not a scan",
    "Kickstart": "manual web service (kickstart.tools), no install, no CLI",
    "TLA+ / TLC": "model checker runs per-spec by hand; no generic target scan form",
    "Humanizer (blader)": "agent skill (humanizer class): runs inside the agent, not as a target scan",
    "taste-skill / lint.mjs": "agent skill + lint pass run by the audit step on the owner's computer",
    "Interface Skills": "agent skills: run inside the agent, not as a target scan",
    "responsiveness-check": "agent skill: runs inside the agent on the owner's computer",
    "SkillSpector": "the gate: runs per skill before wiring in, not per target",
    "modern-web-guidance legacy-scan": "invoked via npx @latest, which downloads code; this script never installs, so it is reported, not run",
}


def build_command(name, target, out_file, url):
    """Return (argv, cwd, stdout_to_file) or (None, reason) for a detected tool."""
    if name == "Semgrep":
        argv = ["semgrep", "scan", "--config", "auto", "--json",
                "--output", out_file]
        for d in EXCLUDE_DIRS:
            argv += ["--exclude", d]
        for g in EXCLUDE_GLOBS:
            argv += ["--exclude", g]
        argv.append(target)
        return argv, None, False
    if name == "Gitleaks":
        return (["gitleaks", "detect", "--redact", "--source", target, "--report-format",
                 "json", "--report-path", out_file, "--no-banner"], None, False)
    if name == "Trivy":
        return (["trivy", "fs", "--format", "json", "--output", out_file,
                 target], None, False)
    if name == "TruffleHog":
        return (["trufflehog", "filesystem", target, "--json"], None, True)
    if name == "osv-scanner":
        return (["osv-scanner", "-r", "--format", "json", "--output",
                 out_file, target], None, False)
    if name == "npm audit":
        if not os.path.exists(os.path.join(target, "package-lock.json")):
            return None, "target has no package-lock.json"
        return (["npm", "audit", "--json"], target, True)
    if name == "Nuclei":
        if not url:
            return None, "needs a live URL (pass --url); live surface only, own app only"
        return (["nuclei", "-u", url, "-jsonl", "-o", out_file], None, False)
    if name == "Lighthouse":
        if not url:
            return None, "needs a live or local URL (pass --url)"
        return (["lighthouse", url, "--output", "json", "--output-path",
                 out_file, "--quiet"], None, False)
    if name == "ghost-qa":
        if not url:
            return None, "needs a live URL (pass --url)"
        return (["ghost-qa", "test", url], None, True)
    if name == "agent-browser CLI":
        if not url:
            return None, "needs a deployed or local URL (pass --url)"
        return None, "browser drive is an agent-run step on the owner's computer, not a batch scan"
    if name == "CodeQL CLI":
        return None, "multi-step database create + analyze per language; run by the audit step, not this script"
    if name == "Promptfoo":
        if not any(f.startswith("promptfoo") for f in os.listdir(target)):
            return None, "target has no promptfoo eval config; nothing to evaluate"
        return (["promptfoo", "eval"], target, True)
    if name == "fastlane":
        return None, "lanes are target-specific (Fastfile); run by the release step, not this script"
    if name == "k6":
        return None, "needs a target-specific load script (k6 run <script>.js)"
    if name == "BackstopJS":
        if not os.path.exists(os.path.join(target, "backstop.json")):
            return None, "target has no backstop.json; not configured"
        return (["backstop", "test"], target, True)
    # Project tools: run the target's own pinned binary from node_modules/.bin
    project_args = {
        "Knip": ["knip"],
        "madge": ["madge", "src" if os.path.isdir(os.path.join(target, "src")) else "."],
        "dependency-cruiser": ["depcruise",
                               "src" if os.path.isdir(os.path.join(target, "src")) else "."],
        "Vitest": ["vitest", "run"],
        "ESLint": ["eslint", "."],
        "license-checker": ["license-checker", "--json"],
        "Stylelint": ["stylelint", "**/*.css"],
    }
    configs = {"ESLint": ("eslint.config", ".eslintrc"),
               "Stylelint": ("stylelint.config", ".stylelintrc")}
    if name in configs and not any(f.startswith(configs[name]) for f in os.listdir(target)):
        return None, "target has no %s config; not set up for this project" % name
    if name in project_args:
        return (project_args[name], target, True)
    return None, "no batch run form in this script; see run_form in TOOLS-MANIFEST.json"


def find_binary(name, target):
    binary = BINARIES.get(name)
    if not binary:
        return None
    path = shutil.which(binary)
    if path:
        return path
    local = os.path.join(target, "node_modules", ".bin", binary)
    if os.path.isfile(local) and os.access(local, os.X_OK):
        return local
    return None


def redact(name, path):
    """Never leave a found secret sitting in the results folder."""
    if name not in ("TruffleHog", "Semgrep") or not os.path.exists(path):
        return
    with open(path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    try:
        if name == "TruffleHog":
            clean = []
            for line in text.splitlines():
                if line.strip():
                    item = json.loads(line)
                    for key in ("Raw", "RawV2", "ExtraData", "StructuredData"):
                        item.pop(key, None)
                    clean.append(json.dumps(item))
            text = "\n".join(clean)
        else:
            data = json.loads(text)
            for item in data.get("results", []):
                item.get("extra", {}).pop("lines", None)
                item.get("extra", {}).pop("metavars", None)
            text = json.dumps(data)
    except (ValueError, AttributeError):
        text = "output removed: it could not be parsed, so it could not be redacted\n"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def run_tool(tool, target, out_dir, url, timeout):
    name = tool["name"]
    result = {"name": name, "dept": tool.get("dept"), "status": None,
              "exit_code": None, "duration_s": None, "output": None,
              "reason": None}
    if name in MANUAL:
        result["status"] = "skipped-manual"
        result["reason"] = MANUAL[name]
        return result
    if name not in BINARIES:
        result["status"] = "skipped-manual"
        result["reason"] = "no batch form in this script; see run_form in TOOLS-MANIFEST.json"
        return result
    binary_path = find_binary(name, target)
    if not binary_path:
        result["status"] = "skipped-missing"
        result["reason"] = ("not installed (looked for %s on PATH and in the "
                            "target's node_modules/.bin); this script never "
                            "installs" % BINARIES.get(name, name))
        return result
    safe = re.sub(r"[^A-Za-z0-9_.-]+", "-", name).strip("-")
    out_file = os.path.join(out_dir, safe + ".out")
    built = build_command(name, target, out_file, url)
    if built[0] is None:
        result["status"] = "skipped-manual"
        result["reason"] = built[1]
        return result
    argv, cwd, stdout_to_file = built
    argv[0] = binary_path if os.path.sep in argv[0] or argv[0] == binary_path else argv[0]
    if os.path.dirname(binary_path) == os.path.join(target, "node_modules", ".bin"):
        argv[0] = binary_path
    start = time.time()
    try:
        proc = subprocess.run(argv, cwd=cwd or target,
                              stdout=subprocess.PIPE if stdout_to_file else subprocess.DEVNULL,
                              stderr=subprocess.PIPE, timeout=timeout)
        result["exit_code"] = proc.returncode
        result["status"] = "ran"
        if stdout_to_file:
            with open(out_file, "wb") as fh:
                fh.write(proc.stdout or b"")
        if proc.returncode not in (0, 1) or not os.path.exists(out_file):
            tail = (proc.stderr or b"").decode("utf-8", "replace").strip()[-400:]
            if proc.returncode not in (0, 1):
                result["status"] = "failed"
                result["reason"] = "exit %d: %s" % (proc.returncode, tail)
    except subprocess.TimeoutExpired:
        result["status"] = "failed"
        result["reason"] = "hard timeout after %ds" % timeout
    except OSError as exc:
        result["status"] = "failed"
        result["reason"] = "could not execute: %s" % exc
    result["duration_s"] = round(time.time() - start, 2)
    redact(name, out_file)
    if os.path.exists(out_file):
        result["output"] = os.path.relpath(out_file, target)
    return result


TAG_RE = re.compile(r"\[engine:\s*([^\]]+)\]")
CHECK_RE = re.compile(r"^- Check:")


def unverified_checks(checklist_dir, tool_status):
    """Tagged checks where none of the named engines ran.

    Every tag counts, including opt-in and owner-call tools this script never
    starts: a check must not vanish from the list because its tool is optional.
    """
    out = []
    if not checklist_dir or not os.path.isdir(checklist_dir):
        return out
    lowered = {k.lower(): v for k, v in tool_status.items()}
    for fname in sorted(os.listdir(checklist_dir)):
        if not (fname.startswith("dept-") and fname.endswith(".md")):
            continue
        with open(os.path.join(checklist_dir, fname), encoding="utf-8") as fh:
            for lineno, line in enumerate(fh, 1):
                if not CHECK_RE.match(line):
                    continue
                engines = [t.strip() for t in TAG_RE.findall(line)]
                statuses = [lowered.get(e.lower(), "not-run-by-default") for e in engines]
                if engines and "ran" not in statuses:
                    out.append({
                        "dept_file": fname,
                        "line": lineno,
                        "engine": ", ".join(engines),
                        "tool_status": ", ".join(statuses),
                        "check_sha256": hashlib.sha256(
                            line.strip().encode("utf-8")).hexdigest(),
                    })
    return out


def main():
    ap = argparse.ArgumentParser(description="Polisher Tier 2 engine runner")
    ap.add_argument("target", help="target project directory")
    ap.add_argument("--url", default=None, help="the target's live/local URL")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT,
                    help="hard per-tool timeout in seconds (default %d)" % DEFAULT_TIMEOUT)
    ap.add_argument("--manifest", default=None,
                    help="path to TOOLS-MANIFEST.json (default: repo root)")
    ap.add_argument("--checklist", default=None,
                    help="path to the checklist dir (default: repo checklist/)")
    args = ap.parse_args()

    target = os.path.abspath(args.target)
    if not os.path.isdir(target):
        print("target is not a directory: %s" % target, file=sys.stderr)
        return 2
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    manifest_path = args.manifest or os.path.join(repo_root, "TOOLS-MANIFEST.json")
    checklist_dir = args.checklist or os.path.join(repo_root, "checklist")

    with open(manifest_path, encoding="utf-8") as fh:
        manifest = json.load(fh)
    default_tools = [t for t in manifest["tools"] if t.get("run") == "default"]

    out_dir = os.path.join(target, ".polisher", "engine-output")
    os.makedirs(out_dir, exist_ok=True)
    ignore = os.path.join(target, ".polisher", ".gitignore")
    if not os.path.exists(ignore):
        with open(ignore, "w", encoding="utf-8") as fh:
            fh.write("# Audit results list this app's holes. Never commit them.\n*\n")

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(run_tool, t, target, out_dir, args.url,
                               args.timeout) for t in default_tools]
        for fut in concurrent.futures.as_completed(futures):
            results.append(fut.result())
    results.sort(key=lambda r: (str(r["dept"]), r["name"]))

    tool_status = {r["name"]: r["status"] for r in results}
    unverified = unverified_checks(checklist_dir, tool_status)

    summary = {}
    for r in results:
        summary[r["status"]] = summary.get(r["status"], 0) + 1
    payload = {
        "generated_by": "scripts/run_engines.py (The Polisher)",
        "target": target,
        "url": args.url,
        "timeout_per_tool_s": args.timeout,
        "tools_considered": len(default_tools),
        "summary": summary,
        "tools": results,
        "unverified_checks": unverified,
        "note": ("Checks listed in unverified_checks carry an [engine:] tag "
                 "naming a tool that did not run; the audit step marks them "
                 "UNVERIFIED with the tool named. Nothing was installed."),
    }
    results_path = os.path.join(target, ".polisher", "engine-results.json")
    with open(results_path, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    print("wrote %s" % results_path)
    print("tools considered (run class default): %d" % len(default_tools))
    for status in sorted(summary):
        print("  %s: %d" % (status, summary[status]))
    print("unverified tagged checks: %d" % len(unverified))
    return 0


if __name__ == "__main__":
    sys.exit(main())
