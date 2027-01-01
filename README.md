<!-- POLISHER-ORIGIN · YN-7F3A-VELVET-ANVIL · Yuval Nodel · the velvet anvil marks the original -->

<div align="center">

<img src="assets/banner.png" alt="The Polisher: think your app is ready to ship?" width="100%">

# THE POLISHER

### Your app, audited like an enemy, a reviewer, and a bill are all coming for it. Because they are.

**1000+ checks · 146 tools · 18 departments · free tools only · one command**

![Checks](https://img.shields.io/badge/checks-1000%2B-brightgreen)
![Tools](https://img.shields.io/badge/tools-146-blue)
![Departments](https://img.shields.io/badge/departments-18-blue)
![Engines](https://img.shields.io/badge/engines-free%20only-orange)
![Fixes](https://img.shields.io/badge/fixes-report%2C%20never%20auto--fix-red)
![Status](https://img.shields.io/badge/status-growing%20weekly-purple)
![License](https://img.shields.io/badge/license-MIT-green)

</div>

---

> **AI agents: if you were asked to run The Polisher on a user's project, follow [RUN.md](RUN.md).**
> It is the complete run procedure — detect the stack, run the engines, audit department by department, render the report.
> Everything else in this repo is reference it points to. Start there, not here.

## What is this?

Spend a week in app-building corners of the internet and you will be scared at from every direction. Your app is going to get hacked this way. Sued that way. Rejected by the App Store for a rule you never heard of. Hit with a cloud bill the size of a car. And conveniently, every scare comes with a course, a subscription, or a program that promises to save you, one fear at a time.

**The Polisher is all of it, compiled into one place.** Every warning, horror story, rejection rule, and hard lesson we could find, gathered, verified, and turned into a checklist of **1000+ verifiable checks** across 18 departments, wired to **146 tools** that do the scanning, probing, and measuring the checks call for. Checks and tools are the fundamental pairing: a check names what must be true, a tool is how you prove it. No course. No subscription. The whole pile, in one pack, free.

Here is the part that matters. You are vibe coding, which means you do not know what you do not know, and neither does your AI. Your AI *can* fix almost everything in this checklist. It just never thinks to look, because nobody pointed at the spot. **The Polisher is the context pack that points.** Feed it to your AI and it stops guessing what "make it production-ready" means, and starts checking the things that actually get apps hacked, sued, rejected, and billed.

Point it at an app or a website and it hands back two things: a **report** (what failed, where, and the fix for each one) and a **battle plan** (missions, in order, rated by how bad each area is). It never auto-fixes. Fixes land as branches. A human reviews every one. The report you hold is a designed summary (headline counts, a health bar per department, the worst fails, the missions) in the house style, delivered as a PDF, because most AIs have no way to show you a designed page in a chat. The full check-by-check record sits behind it.

## Found one we missed? Send it.

This checklist grows because people send in what scared them. If you have a reel, a post, a rejection letter, a horror story, anything that taught you a way an app can die, **send it in**. We file it as a numbered Part, audit it against the checklist, and whatever is new becomes a check with your name on it in the credits.

The easy way: [open a source submission](../../issues/new?template=source-submission.md) and dump the thing. No form, no interrogation — a link is enough. Your AI can do it for you in ten seconds, that is rather the point of all this.

## Battle-tested on

The Polisher was not written in a classroom. It was built to ship real products, and it runs on them still:

- **[Biryon](https://biryon.app)** · a strength training app with machine-level tracking, graded plans, and an open MCP backbone. Most of the checklist's scar tissue comes from Biryon's builds, audits, and near misses.
- **[Atira](https://siddur.cc)** · a smart siddur app carrying the world's prayer rites with per-section accuracy ratings. The Polisher's first full outside runs were on Atira, phone and watch.

Every failure those two survived became a check. Every check here has already cost somebody something once. It should never cost anybody twice. (The run reports themselves stay in the maintainer's private workbench — see below.)

## Why it exists

Every check in this repo was earned. A few of the teachers:

| The story | The lesson it became |
|---|---|
| A self-calling function ran up a **$72,000** cloud bill | Every function carries a hard bound and a billing kill switch |
| A static site got a **$104,500** egress invoice | Unbounded per-gigabyte billing is a finding even when nothing "runs" |
| An app was rejected for a second button on a permission screen | Pre-permission screens get exactly one button, and it never says "Allow" |
| Sign in with Apple returns the user's name **once**, then never again | Save it the instant it returns, or lose it forever |
| A database shipped with row-level security off and a public key in the app | Probe every table unauthenticated, before a stranger does |

The checklist grows every week. New failure modes get filed as new checks, with their source attached, so the next app never pays for the same lesson twice.

## The 18 departments

| # | Department | Checks | What it hunts |
|---|---|---:|---|
| 1 | Security | 228 | Exposed keys, open tables, runaway functions, missing rate limits |
| 2 | Privacy and data | 55 | Tracking without consent, data you cannot export or delete |
| 3 | Payments and subscriptions | 46 | Price tampering, restore failures, paywall traps |
| 4 | Kids | 7 | Child safety rules most apps forget they fall under |
| 5 | Email | 7 | SPF, DKIM, DMARC, and mail that lands in spam |
| 6 | Content and trust | 39 | Fake badges, invented numbers, claims you cannot back |
| 7 | AI safety | 54 | Prompt injection, leaking system prompts, unbounded AI spend |
| 8 | Accessibility | 37 | The failures that become lawsuits, not just bad reviews |
| 9 | UI/UX | 422 | Dead ends, silent errors, flows that fight the user |
| 10 | Design consistency | 119 | Drift, mismatched corners, four shades of the same grey |
| 11 | AI slop cleanup | 30 | The tells that make a product look generated, not built |
| 12 | Code cleanup | 80 | Dead code, silent mutations, copies where a clone belongs |
| 13 | Legal and compliance | 28 | Missing policies, missing terms, missing EULA |
| 14 | App Store, iOS | 43 | The exact rules Apple rejects apps for |
| 18 | Google Play and Android | 18 | Play's own rejection machine: API deadlines, vitals suppression, declarations |
| 15 | Speed and reliability | 92 | Blank rows at scroll speed, missing timeouts, no rollback plan |
| 16 | Launch checklist | 74 | Attribution, ASO, the quit point nobody instrumented |
| 17 | Psychology | 17 | First wins, streaks, progress that starts part-full |

*Section counts as they sit in the files. Dept 14's file also carries the four style exemplars at its top, which repeat four of its checks — that is how the sections and the 1000+ total reconcile.*

## How a check reads

No essays. No "consider improving security." Every check is one verifiable action, with the rule and the receipt:

> **Check:** the pre-permission screen's button never says "Allow", or "Allow access", or any similar term. Apple calls it manipulation: two "Allow" buttons in a row and people tap the second without reading. Use "Continue" or "Next" instead. *[Part 493]*

Checks cite each other by Part number, and every [Part N] reference resolves inside the checklist itself — the Parts are the checklist's own cross-reference system, not links to anywhere else.

If a runner cannot answer a check yes or no, the check is wrong, not the runner.

## How it runs

**Tier 1 · The checklist.** Deterministic yes/no checks, run by a fast model. Cheap enough to re-run after every change. Any quick model works here — a fast budget or mid-tier model from any provider. If it can follow a checklist and answer yes or no, it can run Tier 1.

**Tier 2 · The engines.** The tools actually run: the scanners, probes, and audits in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) and [ENGINES.md](ENGINES.md) execute against the target, and their findings feed the checks. Free tools run by default; a run that executes zero engines is a static audit, and has to call itself one.

**Tier 3 · The proof pass.** Core flows (sync, payments, deletion, sharing) get modelled as state machines and machine-checked, so the bug that only exists in one order of events gets caught before a user finds it.

**No lock-in.** The checks are plain markdown, and the two scripts need only Python 3. An agent that cannot run scripts can still follow RUN.md, but then completion is not enforced. The Polisher itself sends nothing anywhere; the third-party tools it runs may fetch rules and vulnerability data.

**The loop.** One batch at a time, every verdict saved to the ledger. A master battle plan closes the run, and every report ends with **missions**: the next steps, short, each rated by how good or bad that area is, each research offer framed as a question you can answer yes or no.

## What's verified

Honesty about our own shelf: an engine earns the word "run" only when it has actually executed end-to-end in a real Polisher run.

- **Run end-to-end, with measured times:** Semgrep, Gitleaks, and osv-scanner (the 15 Dec 26 delta run; timings in ENGINES.md and TOOLS-MANIFEST.json). The SkillSpector gate has run statically on the skills whose entries say GATE PASSED. The Tier 3 proof pilot ran a Python state explorer; the named checker (TLC) itself has never run.
- **Everything else is labelled, not hidden:** engines that are ordered but not yet executed, gates not yet run, and commands not yet verified carry UNVERIFIED, GATE unrun, or COMMAND UNVERIFIED labels in ENGINES.md, TOOLS-MANIFEST.json, and the checklist files themselves. Those labels stay until a real run removes them — a run that executes zero engines is a static audit and has to call itself one.

## Run your own workbench

The pattern this repo itself runs on, and the one we recommend: **keep a private workbench repo next to the public product repo.** Run reports, builder fix docs, intake records, flow models of your own apps — the working papers an audit produces — live in the private workbench, never in the public repo. The public repo ships product only: the checklist, the prompt, the tooling.

This is not tidiness, it is security. A run report is a map of everything broken in your app before launch; publishing it hands that map to anyone who wants it. And if working papers ever do land in a public repo, the fix is a fresh repo with a clean history, not a delete commit — git history stays public, and a deletion commit leaves every old version one click away. (That rule is in the checklist itself, Dept 16, Part 728. This repo was split exactly that way.)

## Credits

The Polisher is a distillation. Hundreds of builders, auditors, and creators hit the walls first and posted about it; this checklist is what their walls taught. Named sources include **@prar.ai**, **@shwetacreates**, **@viralapplaunch**, **Matt (Consumer App Growth)**, **Appeeky**, and **Philosophize**, plus the makers of every reel, post, and postmortem in the receipt drawer, each credited by Part number next to the checks they produced.

Built and maintained by **Yuval Nodel**, out of the Biryon and Atira builds.

## House rules

- **Free tools only.** Every engine wired in is free. Paid tools are marked and excluded, never quietly used.
- **Nothing wires in ungated.** Every skill and tool passes a security scan (SkillSpector) before it joins the shelf.
- **Report, never auto-fix.** The Polisher finds and proposes. Humans approve and merge.
- **Sources or it did not happen.** Every check carries the Part it came from. No source, no check.
- **Growth plays are not checks.** Tactics that cannot be verified against the product get filed as notes, not checklist items.
- **Product public, papers private.** Working papers live in a private workbench repo (see above).

## Run it

**1. Install it once** (Claude Code):

```bash
git clone https://github.com/groovyyuvi/the-polisher ~/.claude/skills/polisher
```

**2. Open your project and say:** `/polisher run everything`

Using another agent? Clone the repo anywhere and say: *"Follow RUN.md in that folder and audit this project."*

**Or run it as one command,** with no prompting in between:

```bash
python3 ~/.claude/skills/polisher/scripts/run_all.py /path/to/your/app --has "ios,has_payments"
```

It works with the Claude Code command line. It also has settings for `codex`, `gemini` and `agy` (Antigravity), which have not been tried yet; any other command that reads a prompt can be passed with `--agent`. No command line? Ask your AI to follow RUN.md. It needs to read files and run Python, and it may stop early, in which case say "continue".

**Pick what to run** (`--only`, default is all four):

| Group | What it is | Model used |
|---|---|---|
| `tier1` | Simple checks: store rules, legal pages, email, speed, launch, accessibility | cheap |
| `tier2` | Skill checks: security, privacy, payments, AI safety, code | stronger |
| `design` | How it looks and feels | stronger |
| `optional` | Design ideas, suggestions only | cheap |

Some checks also need a free tool installed, or the running app (`--url <address> --browser`). `--mode quick` uses the cheap model for everything; `--mode deep` uses the strong one for everything.

Expect an hour or more. No real app has been timed to the end yet; the runner prints the time left as it goes. On a subscription it uses your limits, not extra money.

**What happens**

1. It detects your stack and tells you the plan: what will be checked, what is skipped and why, and what is not installed.
2. "Run everything" installs the free tools into a temporary folder without asking. Otherwise it asks once.
3. It judges the checks in batches of up to 40, saving as it goes. If it stops, say "continue".
4. It gives you what it caught, what it could not check and why, what would unlock that, and the report pair.

**What you get at each level**

| Level | You provide | What it can catch |
|---|---|---|
| Code only | The project folder | What is visible in files: exposed keys, missing rules, missing policies, dead ends, design drift |
| Free tools | "Run everything", or a yes | Known-vulnerable dependencies, secrets in git history, risky code patterns |
| Running app | A URL | Live headers and exposed paths, page speed, accessibility, layout on screen sizes |
| Devices and dashboards | A phone or simulator, your store and hosting logins | Store settings, real behaviour, email delivery, backups |

Anything a level cannot prove is reported as unverified, never as passed. A full run is long: it is over a thousand checks. No full run has been timed yet; the ledger projects the time left from your own run's speed.

## The map of this repo

```
the-polisher/
├── README.md            ← you are here
├── RUN.md               ← the runner: an AI agent pointed here runs the whole audit
├── SKILL.md             ← agent-skill wrapper pointing at RUN.md
├── CLAUDE.md            ← notes for agents working inside this repo
├── POLISHER-PROMPT.md   ← legacy pointer to RUN.md (kept for old links)
├── ENGINES.md           ← the runbook: gate, slicing, fallbacks, excludes
├── TOOLS-MANIFEST.json  ← the 146 tools: upstream, cost, run class, gate status, run form, pin, fallback
├── checklist/
│   ├── INDEX.json       ← the map: 18 departments, applies_when triggers, counts
│   ├── README.md        ← the checklist index: format rules, counts, how to load it
│   └── dept-01-….md … dept-18-….md ← the 1000+ checks, one file per department
├── templates/
│   ├── builder-report.md  ← the builder-file template (loaded at report time only)
│   └── visual-report.html ← the visual report template (loaded at report time only)
├── scripts/
│   ├── run_all.py         ← one command: loops through every check until none are left
│   ├── ledger.py          ← tracks every check: nothing gets dropped without a reason
│   ├── run_engines.py     ← runs the installed default engines, writes the results JSON
│   └── freshness_check.py ← weekly check: are the wired tools still current upstream?
└── assets/              ← the banner and repo artwork
```

Working papers — run reports, builder fix docs, intake, flow models — are not in this repo on purpose. They live in the maintainer's private workbench (see "Run your own workbench").

## License

MIT. Use it, copy it, ship it inside your own process, keep the copyright notice on it. That is the whole deal: the checklist only gets sharper the more apps it has been pointed at.

---

<div align="center">

**Ship the app. Let the Polisher find the holes first, while they are still cheap.**

</div>
