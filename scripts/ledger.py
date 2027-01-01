#!/usr/bin/env python3
"""The Polisher — the checklist ledger.

Every check gets an ID and starts as "not done". The runner records a verdict
for each one, in batches. The summary cannot be built while checks are still
not done unless the run states why it stopped.

    ledger.py init    <target> [--has ios,has_payments,...]
    ledger.py plan    <target>
    ledger.py batch   <target> [--dept N] [--size 40]
    ledger.py record  <target> <verdicts.jsonl>
    ledger.py ran     <target> <tool> <output-file>
    ledger.py app     <target> --url <address> | --failed "what you tried"
    ledger.py reopen  <target> --needs url,device
    ledger.py check-report <target> <report.html>
    ledger.py status  <target>
    ledger.py summary <target> [--stopped "why the run stopped early"]

State lives in <target>/.polisher/ (which ignores itself in git).
Python 3 standard library only.
"""

import argparse
import collections
import hashlib
import html
import json
import math
import os
import re
import shutil
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAG_RE = re.compile(r"\[engine:\s*([^\]<>]+)\]")
FLAGS = ["has_payments", "kids_audience", "has_email", "uses_ai", "ios", "android"]
STATUSES = ["pass", "fail", "unverified", "na", "suggestion"]
# What an unverified check is waiting for. This is what builds "next steps".
NEEDS = {
    "install": "Install a tool",
    "url": "Give a live or local URL",
    "device": "Run on a real device or simulator",
    "dashboard": "Check a dashboard or account setting (App Store, Supabase, Stripe, DNS...)",
    "decision": "Answer an owner decision",
}


# The four groups an owner can choose between. Split by department: a rule of
# thumb for which model a check needs, not a judgment made check by check.
GROUPS = collections.OrderedDict([
    ("tier1", "Tier 1, simple checks (a cheap model can do these)"),
    ("tier2", "Tier 2, skill checks (security, privacy, payments, AI, code: use a stronger model)"),
    ("design", "Design checks (how it looks and feels: stronger model, the running app helps)"),
    ("optional", "Optional design ideas (suggestions only, never faults)"),
])


def group(check):
    if check["option"]:
        return "optional"
    if check["dept"] in (9, 10, 11, 17):
        return "design"
    return "tier2" if check["dept"] in (1, 2, 3, 7, 12) else "tier1"


def chosen(only):
    names = [g for g in (only or "").split(",") if g] or list(GROUPS)
    bad = [g for g in names if g not in GROUPS]
    if bad:
        sys.exit("unknown group(s): %s. Valid: %s" % (", ".join(bad), ", ".join(GROUPS)))
    return names


def load_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def save_json(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    os.replace(tmp, path)


def work_dir(target):
    path = os.path.join(target, ".polisher")
    os.makedirs(path, exist_ok=True)
    ignore = os.path.join(path, ".gitignore")
    if not os.path.exists(ignore):
        with open(ignore, "w", encoding="utf-8") as fh:
            fh.write("# Audit results list this app's holes. Never commit them.\n*\n")
    return path


def read_checks(dept_file):
    """Every check in one department file. Sub-bullets belong to their check."""
    checks, current, exemplar = [], None, False
    with open(os.path.join(REPO, "checklist", dept_file), encoding="utf-8") as fh:
        for raw in fh:
            line = raw.rstrip("\n")
            if line.startswith("#"):
                exemplar = "exemplar" in line.lower()
                current = None
            elif exemplar:
                continue
            elif line.startswith("- Check:") or line.startswith("- [DESIGN OPTION]"):
                current = {"text": line[2:].strip()}
                checks.append(current)
            elif current is not None and line.startswith("  - "):
                current["text"] += "\n  " + line.strip()
            elif line.startswith("- "):
                current = None
    return checks


def all_checks():
    index = load_json(os.path.join(REPO, "checklist", "INDEX.json"))
    out, seen = [], collections.Counter()
    for dept in index["departments"]:
        for c in read_checks(dept["file"]):
            digest = hashlib.sha256(c["text"].encode("utf-8")).hexdigest()[:6]
            cid = "D%02d-%s" % (dept["dept"], digest)
            seen[cid] += 1
            if seen[cid] > 1:
                cid += "-%d" % seen[cid]
            out.append({
                "id": cid,
                "dept": dept["dept"],
                "dept_name": dept["name"],
                "applies_when": dept["applies_when"],
                "option": "[DESIGN OPTION]" in c["text"].split("—")[0],
                "engines": [t.strip() for t in TAG_RE.findall(c["text"])],
                "text": c["text"],
            })
    return out


def load_ledger(target):
    ledger = load_json(os.path.join(target, ".polisher", "ledger.json"))
    if ledger is None:
        sys.exit("no ledger yet. Run: ledger.py init %s" % target)
    return ledger


def engine_status(target):
    data = load_json(os.path.join(target, ".polisher", "engine-results.json"))
    manual = load_json(os.path.join(target, ".polisher", "ledger.json"), {}).get("ran_by_hand", {})
    if data is None and not manual:
        return None
    status = {t["name"].lower(): t["status"] for t in (data or {"tools": []})["tools"]}
    status.update({name.lower(): "ran" for name in manual})
    return status


def engine_ran(check, status):
    return any((status or {}).get(e.lower()) == "ran" for e in check["engines"])


def cmd_init(args):
    saved = load_json(os.path.join(args.target, ".polisher", "ledger.json"), {})
    # Without --has, keep what an earlier run detected.
    flags = (saved.get("flags", []) if args.has is None
             else [f for f in args.has.split(",") if f])
    bad = [f for f in flags if f not in FLAGS]
    if bad:
        sys.exit("unknown flag(s): %s. Valid: %s" % (", ".join(bad), ", ".join(FLAGS)))
    path = os.path.join(work_dir(args.target), "ledger.json")
    old = load_json(path, {"checks": []})
    previous = {c["id"]: c for c in old["checks"]}
    checks = all_checks()
    for c in checks:
        applies = "always" in c["applies_when"] or any(f in flags for f in c["applies_when"])
        prior = previous.get(c["id"], {})
        verdict = prior.get("verdict")
        if not applies:
            verdict = {"status": "na", "reason": "department does not apply (%s)"
                       % ", ".join(c["applies_when"]), "by_rule": True}
        elif verdict and verdict.get("by_rule"):
            verdict = None
        c["verdict"] = verdict
    save_json(path, {"flags": flags, "started": old.get("started") or time.time(),
                     "ran_by_hand": old.get("ran_by_hand", {}), "app": old.get("app"),
                     "checks": checks})
    todo = sum(1 for c in checks if not c["verdict"])
    print("ledger ready: %d checks, %d to do, %d ruled out or already done"
          % (len(checks), todo, len(checks) - todo))
    print("flags: %s" % (", ".join(flags) or "none"))


def cmd_plan(args):
    ledger = load_ledger(args.target)
    live = [c for c in ledger["checks"] if not (c["verdict"] or {}).get("by_rule")]
    by_dept = collections.OrderedDict()
    for c in live:
        by_dept.setdefault((c["dept"], c["dept_name"]), []).append(c)
    out_dept = sorted({(c["dept"], c["dept_name"]) for c in ledger["checks"]
                       if (c["verdict"] or {}).get("by_rule")})
    print("THE PLAN\n")
    print("Will check (%d checks, %d of them optional design ideas):"
          % (len(live), sum(c["option"] for c in live)))
    print("\nBy group (choose any, or all):")
    status_now = engine_status(args.target)
    for key, label in GROUPS.items():
        mine = [c for c in live if group(c) == key]
        waiting = sum(1 for c in mine if c["engines"] and not engine_ran(c, status_now))
        print("  %-8s %4d checks  %s%s" % (key, len(mine), label,
              "; %d more become provable after installs" % waiting if waiting else ""))
    print()
    batches = 0
    for (num, name), checks in by_dept.items():
        n = math.ceil(len(checks) / 40)
        batches += n
        print("  %2d %-28s %4d checks, %2d batch(es)" % (num, name, len(checks), n))
    print("  total batches: %d" % batches)
    if out_dept:
        print("Skipped as not applicable: %s" % ", ".join(n for _, n in out_dept))

    manifest = load_json(os.path.join(REPO, "TOOLS-MANIFEST.json"))
    status = engine_status(args.target)
    print("\nTools:")
    if status is None:
        print("  not run yet. Run scripts/run_engines.py first, then plan again.")
    else:
        ran = sorted(t["name"] for t in manifest["tools"] if status.get(t["name"].lower()) == "ran")
        print("  ran: %s" % (", ".join(ran) or "none"))
        depts = {c["dept"] for c in live}
        tagged = collections.Counter()
        for c in live:
            if c["engines"] and not engine_ran(c, status):
                for e in c["engines"]:
                    tagged[e.lower()] += 1
        missing = [t for t in manifest["tools"] if t.get("run") == "default"
                   and status.get(t["name"].lower()) == "skipped-missing" and t["dept"] in depts]
        missing.sort(key=lambda t: -tagged[t["name"].lower()])
        if missing:
            print("  not installed (ask the owner once, for all of them together):")
        for t in missing:
            n = tagged[t["name"].lower()]
            proves = ("proves %d tagged check(s)" % n) if n else "supports department %s" % t["dept"]
            print("    - %s: %s, free\n      %s" % (t["name"], proves, t["run_form"].split(";")[0]))
    optional = collections.Counter()
    defaults = {t["name"].lower() for t in manifest["tools"] if t.get("run") == "default"}
    for c in live:
        if c["engines"] and not engine_ran(c, status):
            optional.update(e for e in c["engines"] if e.lower() not in defaults)
    if optional:
        print("  optional tools, only on the owner's say-so (some are paid or need vetting):")
        for name, n in optional.most_common():
            print("    - %s: proves %d tagged check(s)" % (name, n))
    depts = {c["dept"] for c in live}
    paid = [t["name"] for t in manifest["tools"]
            if t["cost"] != "free" and t["dept"] in depts]
    if paid:
        print("\nPaid or trial tools that touch these departments (never run unasked; nobody is")
        print("sponsored and The Polisher earns nothing): %s" % ", ".join(paid))
    print("\nTime: no full run has been timed yet. Record the first batch, then")
    print("`ledger.py status` projects the rest from this run's own speed.")


def cmd_batch(args):
    ledger = load_ledger(args.target)
    wanted = chosen(args.only)
    todo = [c for c in ledger["checks"] if not c["verdict"] and group(c) in wanted
            and (args.dept is None or c["dept"] == args.dept)]
    if not todo:
        print("nothing left to do%s" % ("" if args.dept is None else " in department %d" % args.dept))
        return
    dept = todo[0]["dept"]
    batch = [c for c in todo if c["dept"] == dept][:args.size]
    print("Department %d: %s — %d checks in this batch, %d left overall\n"
          % (dept, batch[0]["dept_name"], len(batch), len(todo)))
    for c in batch:
        print("[%s] %s" % (c["id"], c["text"]))


def problems_with(v, check, status):
    s = v.get("status")
    if s not in STATUSES:
        return ["status must be one of %s" % ", ".join(STATUSES)]
    out = []
    required = {"pass": ["evidence"], "fail": ["evidence", "means", "fix", "time", "severity", "kind"],
                "unverified": ["reason", "needs"], "na": ["reason"], "suggestion": ["evidence"]}[s]
    out += ["%s needs '%s'" % (s, f) for f in required if not str(v.get(f, "")).strip()]
    if s == "unverified" and v.get("needs") and v["needs"] not in NEEDS:
        out.append("needs must be one of %s. Hard, slow or unread is not a block: judge it, "
                   "and add \"second_opinion\": true if unsure" % ", ".join(NEEDS))
    if s == "fail" and v.get("kind") and v["kind"] not in ("artifact", "behaviour"):
        out.append("kind must be artifact or behaviour")
    if s == "suggestion" and not check["option"]:
        out.append("only [DESIGN OPTION] items can be a suggestion")
    if s == "fail" and check["option"]:
        out.append("a [DESIGN OPTION] is never a fail; use suggestion")
    if s == "pass" and check["engines"] and not engine_ran(check, status):
        out.append("needs engine %s, which has not run: record unverified with needs=install"
                   % " or ".join(check["engines"]))
    return out


def stamp(v):
    """The text that must differ between checks, or None where sharing is honest."""
    if v.get("by_rule"):
        return None
    if v["status"] == "pass":
        return ("pass", str(v["evidence"]).strip().lower())
    if v["status"] == "unverified" and v["needs"] != "install":
        return ("unverified", str(v["reason"]).strip().lower())
    return None


def cmd_app(args):
    ledger = load_ledger(args.target)
    if not (args.url or args.failed):
        sys.exit("give --url <address> or --failed \"what you tried and the error\"")
    ledger["app"] = {"url": args.url} if args.url else {"failed": args.failed}
    save_json(os.path.join(args.target, ".polisher", "ledger.json"), ledger)
    print("recorded: %s" % (args.url or "could not run the app: " + args.failed))


def cmd_reopen(args):
    """Put unverified checks back on the to-do list."""
    ledger = load_ledger(args.target)
    wanted = args.needs.split(",")
    n = 0
    for c in ledger["checks"]:
        v = c["verdict"]
        if v and v["status"] == "unverified" and v.get("needs") in wanted:
            c["verdict"] = None
            n += 1
    save_json(os.path.join(args.target, ".polisher", "ledger.json"), ledger)
    print("reopened %d checks" % n)


def cmd_check_report(args):
    """The report's headline numbers must be the ledger's numbers."""
    ledger = load_ledger(args.target)
    count = collections.Counter(c["verdict"]["status"] if c["verdict"] else "todo"
                                for c in ledger["checks"])
    with open(args.report, encoding="utf-8") as fh:
        text = " ".join(re.sub(r"<[^>]+>|[*_]", " ", fh.read()).split())
    want = ["%d of %d checks pass" % (count["pass"], len(ledger["checks"])),
            "%d fail" % count["fail"], "%d unverified" % count["unverified"],
            "%d not applicable" % count["na"], "%d design ideas" % count["suggestion"]]
    missing = [w for w in want if not re.search(r"(?<![\d,])" + re.escape(w), text)]
    if missing:
        sys.exit("report does not match the ledger. Missing: " + "; ".join(missing))
    print("report matches the ledger")


def cmd_record(args):
    ledger = load_ledger(args.target)
    by_id = {c["id"]: c for c in ledger["checks"]}
    status = engine_status(args.target)
    accepted, errors = [], []
    with open(args.file, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            if not line.strip():
                continue
            try:
                v = json.loads(line)
                check = by_id[v["id"]]
            except (ValueError, KeyError, TypeError):
                errors.append("line %d: not JSON, or unknown id" % n)
                continue
            found = problems_with(v, check, status)
            if found:
                errors.append("line %d %s: %s" % (n, v["id"], "; ".join(found)))
            else:
                accepted.append((check, v))
    # One sentence stamped on many checks is not a verdict. Count what is already
    # in the ledger too, so splitting the file does not get around it.
    app = ledger.get("app") or {}
    seen = collections.Counter(stamp(c["verdict"]) for c in ledger["checks"] if c["verdict"])
    for check, v in list(accepted):
        why = None
        if v["status"] == "unverified" and v["needs"] == "url":
            if app.get("url"):
                why = "the app is at %s: open it and judge this check" % app["url"]
            elif not app.get("failed"):
                why = ("try to run the app first, then record it: ledger.py app <target> "
                       "--url <address>, or --failed \"what you tried and the error\"")
        key = stamp(v)
        if not why and key:
            seen[key] += 1
            if seen[key] > 5:
                why = ("the same sentence is on more than 5 checks; say what THIS check "
                       "needs. Not having read the code yet is not a reason: leave it not done")
        if why:
            accepted.remove((check, v))
            errors.append("%s: %s" % (check["id"], why))
    for check, v in accepted:
        v.pop("id")
        v["at"] = time.time()
        check["verdict"] = v
    save_json(os.path.join(args.target, ".polisher", "ledger.json"), ledger)
    left = sum(1 for c in ledger["checks"] if not c["verdict"])
    print("recorded %d, rejected %d, still not done %d" % (len(accepted), len(errors), left))
    for e in errors:
        print("  " + e)
    if left:
        print("RUN NOT FINISHED. Do not reply to the owner yet: run `ledger.py batch` again now.")
    if errors:
        sys.exit(1)


def cmd_ran(args):
    """Record a tool the agent ran itself, outside run_engines.py."""
    ledger = load_ledger(args.target)
    proof = os.path.join(args.target, args.output)
    if not os.path.isfile(proof) or not os.path.getsize(proof):
        sys.exit("no output file at %s: a tool counts as run only with its output saved" % proof)
    ledger.setdefault("ran_by_hand", {})[args.tool] = args.output
    save_json(os.path.join(args.target, ".polisher", "ledger.json"), ledger)
    print("%s counted as run" % args.tool)


def cmd_status(args):
    ledger = load_ledger(args.target)
    rows = collections.OrderedDict()
    for c in ledger["checks"]:
        row = rows.setdefault((c["dept"], c["dept_name"]), collections.Counter())
        row[c["verdict"]["status"] if c["verdict"] else "todo"] += 1
    print("%-31s %5s %5s %5s %5s %5s %5s" % ("department", "todo", "pass", "fail", "unver", "n/a", "idea"))
    for (num, name), r in rows.items():
        print("%2d %-28s %5d %5d %5d %5d %5d %5d" % (num, name, r["todo"], r["pass"], r["fail"],
                                                     r["unverified"], r["na"], r["suggestion"]))
    print()
    for key in GROUPS:
        mine = [c for c in ledger["checks"]
                if group(c) == key and not (c["verdict"] or {}).get("by_rule")]
        print("%-8s %4d of %4d done" % (key, sum(1 for c in mine if c["verdict"]), len(mine)))
    done = sorted(c["verdict"]["at"] for c in ledger["checks"]
                  if c["verdict"] and "at" in c["verdict"])
    todo = sum(1 for c in ledger["checks"] if not c["verdict"])
    # Gaps over 20 minutes are breaks, not work.
    worked = sum(min(b - a, 1200) for a, b in zip([ledger["started"]] + done, done))
    if done and todo and worked > 0:
        print("\n%d judged, %d to go: about %d min left at this run's speed (rough)"
              % (len(done), todo, math.ceil(worked / len(done) * todo / 60)))


PAGE_ORDER = [("fail", "Failed"), ("todo", "Not done"), ("unverified", "Unverified"),
              ("suggestion", "Design ideas"), ("pass", "Passed"), ("na", "Not applicable")]


def write_all_checks(target, checks):
    """One page listing every check, so no number in a report is a dead end."""
    esc = html.escape
    sections = []
    for status, title in PAGE_ORDER:
        items = [c for c in checks
                 if (c["verdict"]["status"] if c["verdict"] else "todo") == status]
        depts = collections.OrderedDict()
        for c in items:
            depts.setdefault(c["dept_name"], []).append(c)
        body = []
        for name, group in depts.items():
            rows = []
            for c in group:
                v = c["verdict"] or {}
                notes = [(label, v[key]) for key, label in
                         [("needs", "Waiting on"), ("reason", "Why"), ("means", "Means"),
                          ("fix", "Fix"), ("time", "Time"), ("evidence", "Evidence")] if v.get(key)]
                if v.get("second_opinion"):
                    notes.append(("Note", "worth a second opinion"))
                rows.append("<li><code>%s</code> %s%s</li>" % (
                    c["id"], esc(c["text"]),
                    "".join("<br><small><b>%s:</b> %s</small>" % (k, esc(str(x))) for k, x in notes)))
            body.append("<details><summary>%s (%d)</summary><ul>%s</ul></details>"
                        % (esc(name), len(group), "".join(rows)))
        sections.append("<h2>%s (%d)</h2>%s" % (title, len(items), "".join(body)))
    page = """<!DOCTYPE html><meta charset="utf-8"><title>Polisher: all checks</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>body{font:15px/1.5 system-ui,sans-serif;max-width:60em;margin:auto;padding:1em}
li{margin:.6em 0;white-space:pre-wrap}summary{cursor:pointer}input{width:100%%;padding:.6em}</style>
<h1>All %d checks</h1><input placeholder="Search every check" oninput="
var q=this.value.toLowerCase();
document.querySelectorAll('li').forEach(l=>l.hidden=!l.textContent.toLowerCase().includes(q));
document.querySelectorAll('details').forEach(d=>d.open=!!q)">
%s""" % (len(checks), "".join(sections))
    path = os.path.join(target, ".polisher", "all-checks.html")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(page)
    return path


def cmd_summary(args):
    ledger = load_ledger(args.target)
    checks = ledger["checks"]
    todo = [c for c in checks if not c["verdict"]]
    if todo and not (args.stopped or "").strip():
        sys.exit("NOT FINISHED: %d checks have no verdict. Keep going with `ledger.py batch`, "
                 "or state why you stopped: ledger.py summary <target> --stopped \"...\"" % len(todo))

    def having(s):
        return [c for c in checks if c["verdict"] and c["verdict"]["status"] == s]

    fails = having("fail")
    behaviour = sum(c["verdict"]["kind"] == "behaviour" for c in fails)
    lines = ["# Polisher run summary", ""]
    if todo:
        lines += ["**THIS RUN IS NOT FINISHED. Why: %s**" % args.stopped.strip(), ""]
    lines += ["%d checks = %d pass + %d fail + %d unverified + %d not applicable + %d design ideas + %d not done"
              % (len(checks), len(having("pass")), len(fails), len(having("unverified")),
                 len(having("na")), len(having("suggestion")), len(todo)),
              "Of the fails, %d are behaviour findings (code-read, not live-tested)." % behaviour, ""]

    judged = len(having("pass")) + len(fails) + len(having("suggestion"))
    blocked = len(having("unverified"))
    if blocked > judged:
        lines[-1:] = ["**WEAK RUN: more checks were left unverified (%d) than judged (%d). "
                      "Do not treat this as a finished audit.**" % (blocked, judged), ""]
    status = engine_status(args.target)
    ran = sorted(k for k, v in (status or {}).items() if v == "ran")
    lines += ["Tools that ran: %s" % (", ".join(ran) or "none (this is a static audit)"), ""]

    lines += ["## Fails, worst first", ""]
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
    for c in sorted(fails, key=lambda c: order.get(str(c["verdict"]["severity"]).lower(), 4)):
        v = c["verdict"]
        lines.append("- [%s] %s %s: %s\n  Means: %s\n  Fix: %s (%s)\n  Evidence: %s, %s"
                     % (c["id"], v["severity"], c["dept_name"], c["text"].split("\n")[0][:200],
                        v["means"], v["fix"], v["time"], v["evidence"], v["kind"]))

    lines += ["", "## Not verified, grouped by what unlocks it", ""]
    groups = collections.defaultdict(list)
    for c in having("unverified"):
        groups[c["verdict"]["needs"]].append(c)
    for need, items in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        depts = collections.Counter(c["dept_name"] for c in items)
        lines.append("### %s: %d checks" % (NEEDS.get(need, "Not judged (old excuse, reopen these)"), len(items)))
        lines.append("Departments: " + ", ".join("%s %d" % d for d in depts.most_common()))
        reasons = collections.Counter(c["verdict"]["reason"] for c in items)
        lines += ["- %s (%d)" % r for r in reasons.most_common()] + [""]

    if todo:
        lines += ["## Not done", ""]
        for name, n in collections.Counter(c["dept_name"] for c in todo).most_common():
            lines.append("- %s: %d checks" % (name, n))

    path = os.path.join(args.target, ".polisher", "summary.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines[:8]))
    print("\nwrote %s" % path)
    print("wrote %s (every check, readable and searchable)" % write_all_checks(args.target, checks))


def main():
    ap = argparse.ArgumentParser(description="The Polisher checklist ledger")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in [("init", cmd_init), ("plan", cmd_plan), ("batch", cmd_batch),
                     ("record", cmd_record), ("ran", cmd_ran), ("app", cmd_app),
                     ("reopen", cmd_reopen), ("check-report", cmd_check_report), ("status", cmd_status), ("summary", cmd_summary)]:
        p = sub.add_parser(name)
        p.set_defaults(fn=fn)
        p.add_argument("target")
        if name == "init":
            p.add_argument("--has", help="comma list of: " + ", ".join(FLAGS))
        if name == "batch":
            p.add_argument("--only", help="comma list of: tier1, tier2, design, optional")
            p.add_argument("--dept", type=int)
            p.add_argument("--size", type=int, default=40)
        if name == "record":
            p.add_argument("file")
        if name == "ran":
            p.add_argument("tool")
            p.add_argument("output", help="saved output file, relative to the target")
        if name == "app":
            p.add_argument("--url")
            p.add_argument("--failed")
        if name == "reopen":
            p.add_argument("--needs", required=True, help="comma list of: " + ", ".join(NEEDS))
        if name == "check-report":
            p.add_argument("report")
        if name == "summary":
            p.add_argument("--stopped")
    args = ap.parse_args()
    args.target = os.path.abspath(args.target)
    if not os.path.isdir(args.target):
        sys.exit("target is not a directory: %s" % args.target)
    args.fn(args)


if __name__ == "__main__":
    main()
