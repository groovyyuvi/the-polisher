#!/usr/bin/env python3
"""Polisher weekly freshness check — plain script, no agent.

Reads TOOLS-MANIFEST.json (repo root), asks GitHub / npm / PyPI for each
tool's latest upstream version, and compares it against the last version
this script saw (scripts/freshness-state.json) — the manifest's
last_run_version is what a verified run actually executed and is never
written by this script.

Behaviour (the watching rule: scripts stare, agents think):
- Nothing changed  -> prints nothing, exits 0. Silence is the normal case.
- Something changed -> appends one dated delta line per moved tool to
  FRESHNESS.md (repo root) and prints exactly ONE summary line.
- First ever run    -> records baselines in the state file, prints nothing.
- Fetch failures    -> counted in the state file, never printed.

Changed tools are "pending verification": per POLISHER-PROMPT.md (THE GATE
COVERS EVERY NEW OUTSIDE REFERENCE) an updated tool or rule set does not
run until the verification sequence passes.

Usage:
    python3 scripts/freshness_check.py [--dry-run] [--limit N]

NOT scheduled on purpose — scheduling is a separate step. Intended cadence
when scheduled: weekly, Sunday morning (design: the 15 Dec 26 tool audit).
"""

import argparse
import datetime
import json
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MANIFEST = os.path.join(ROOT, "TOOLS-MANIFEST.json")
STATE = os.path.join(HERE, "freshness-state.json")
FRESHNESS_MD = os.path.join(ROOT, "FRESHNESS.md")
UA = {"User-Agent": "polisher-freshness-check/1.0"}


def fetch_json(url, timeout=15):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def latest_github(repo):
    try:
        data = fetch_json(f"https://api.github.com/repos/{repo}/releases/latest")
        if data.get("tag_name"):
            return data["tag_name"].lstrip("v")
    except Exception:
        pass
    # Skill repos often have no releases — fall back to the newest tag.
    data = fetch_json(f"https://api.github.com/repos/{repo}/tags?per_page=1")
    if data and data[0].get("name"):
        return data[0]["name"].lstrip("v")
    return None


def latest_npm(package):
    quoted = urllib.parse.quote(package, safe="")
    data = fetch_json(f"https://registry.npmjs.org/{quoted}/latest")
    return data.get("version")


def latest_pypi(package):
    data = fetch_json(f"https://pypi.org/pypi/{urllib.parse.quote(package)}/json")
    return data.get("info", {}).get("version")


FETCHERS = {"github": latest_github, "npm": latest_npm, "pypi": latest_pypi}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dry-run", action="store_true",
                    help="fetch and report, but write neither state nor FRESHNESS.md")
    ap.add_argument("--limit", type=int, default=None,
                    help="only check the first N queryable tools (testing)")
    args = ap.parse_args()

    with open(MANIFEST) as f:
        manifest = json.load(f)

    state = {}
    if os.path.exists(STATE):
        with open(STATE) as f:
            state = json.load(f)
    seen = state.get("seen", {})
    errors = state.get("errors", {})

    queryable = [t for t in manifest["tools"]
                 if t["release_source"]["type"] in FETCHERS]
    if args.limit:
        queryable = queryable[:args.limit]

    today = datetime.date.today().isoformat()
    deltas = []   # (name, old, new, source-type)
    failures = 0

    for tool in queryable:
        src = tool["release_source"]
        try:
            latest = FETCHERS[src["type"]](src["id"])
        except Exception as exc:  # network, 404, rate limit — stay silent
            failures += 1
            errors[tool["name"]] = f"{today}: {type(exc).__name__}"
            continue
        if not latest:
            failures += 1
            errors[tool["name"]] = f"{today}: no version found"
            continue
        errors.pop(tool["name"], None)
        old = seen.get(tool["name"])
        if old is not None and old != latest:
            deltas.append((tool["name"], old, latest, src["type"]))
        seen[tool["name"]] = latest

    if not args.dry_run:
        state = {"seen": seen, "errors": errors, "last_run": today}
        with open(STATE, "w") as f:
            json.dump(state, f, indent=2, sort_keys=True)
            f.write("\n")
        if deltas:
            new_file = not os.path.exists(FRESHNESS_MD)
            with open(FRESHNESS_MD, "a") as f:
                if new_file:
                    f.write("# Polisher freshness — upstream tool deltas\n\n"
                            "Appended by scripts/freshness_check.py. Every entry is an update "
                            "PENDING VERIFICATION: it does not run until the gate sequence in "
                            "POLISHER-PROMPT.md passes (provenance -> SkillSpector re-scan for "
                            "skills -> checksum/changelog -> fixture run vs baseline).\n\n")
                for name, old, new, stype in deltas:
                    f.write(f"- {today} · {name}: {old} -> {new} (via {stype}) "
                            f"— update pending verification.\n")

    if deltas:
        moves = "; ".join(f"{n} {o} -> {w}" for n, o, w, _ in deltas)
        print(f"Polisher freshness: {len(deltas)} tool(s) moved ({moves}). "
              f"All updates pending verification — see FRESHNESS.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
