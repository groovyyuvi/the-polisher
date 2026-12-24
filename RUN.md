# RUN.md — how an AI agent runs The Polisher

You were pointed at this repo to audit an app or website (the target). Follow this loop exactly. The checks live in `checklist/dept-*.md`, the tools in `TOOLS-MANIFEST.json`, the runbook in `ENGINES.md`. Do not load `templates/` until step 5.

## Step 1 — Detect the stack, print the plan, start

Inspect the target (do not ask first): `package.json`, `app.json`, `ios/`, `android/`, `Dockerfile`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `supabase/`, `*.tf`, payment code (Stripe/RevenueCat/StoreKit), an AI feature, a kids audience. Read each department's `applies_when` frontmatter (or `checklist/INDEX.json`) and decide which departments apply. This detection scopes the whole run: anything it plainly excludes is ruled not-applicable at preflight (Step 2), never judged check by check later. Print a 4-line plan: what you detected, which departments run, which are skipped and why, and the time estimate (seeded in ENGINES.md). Then start — the user interrupts if the scope is wrong; silence is a go.

**Name the target exactly, and say how fresh it is.** Every report states its target precisely: the repo, the branch, the commit, and the date that source was captured. It also carries a freshness line: whether that source is known to match the live/shipped build, lags it, or is unknown. A source copy that lags the shipped build produces false behaviour findings — the freshness line is what tells the reader how far to trust them.

## Step 2 — Preflight

Build the target profile: languages, frameworks, entry points, file count after the standard exclude list (ENGINES.md). Check which `default`-class tools from `TOOLS-MANIFEST.json` are already installed. Never install anything unasked. Name the missing engines now — every check they would have proved is UNVERIFIED later, with the tool named.

**Scope out the not-applicable ground now, by rule.** Every department — and every check — whose `applies_when` conditions plainly exclude this target (app-store departments for a website, payment checks for a product with no payments) is recorded as not-applicable by rule and is never individually judged by any model. The accounting still covers every check on the list: total = passed + failed + unverified + not applicable. Rule-excluded items are counted and named as excluded — never silently skipped, and never paid for with per-check effort.

## Step 3 — Run the engines

Run `python3 scripts/run_engines.py <target>`: it runs the installed default engines in parallel with timeouts and writes `.polisher/engine-results.json` in the target — per tool ran / skipped-missing / failed, plus the `[engine: …]`-tagged checks a missing or failed engine leaves UNVERIFIED. An engine failure is never a silent skip and never a guessed verdict.

## Step 4 — Audit, one department per pass

For each applicable department, in order: load only that file, run Tier 1 (every check, fast pass, evidence per verdict), then Tier 2 (engine results + the strong-model read) on what Tier 1 surfaced. Write the results to `.polisher/results/dept-XX.md` **in the target project** before moving on — that file is the checkpoint. On resume, continue at the first department with no results file. A department is done when its file is written. Never auto-fix: fixes land later as branches named `polisher/<department>-<topic>`, and UI/UX changes go through the before/after approval flow.

**Split every finding by evidence kind as you write it.** An ARTIFACT finding is proven from a file that cannot be stale in the way code can — keys, secrets, policy text, config, stored-data handling. A BEHAVIOUR finding claims what the app does at runtime, read from code only. Every behaviour finding carries the tag `code-read, not live-tested` wherever it appears, results file and report alike: a code-read is a claim about behaviour, not a proof of it.

**Route the work by difficulty.** This is an instruction to you, the host agent — the Polisher cannot spawn models itself. Mechanical checks (presence/absence, measured values, pattern matches — in practice most of Tier 1) are delegated to the cheapest model class you can spawn. Judgment and skill-based checks stay on the frontier model running the audit. Independent departments may run in parallel. Every verdict lands in the same results files and folds into one report, regardless of which model produced it — the report never says which model did what. Fallback: a host that cannot spawn sub-agents runs everything itself, in the same order and the same output format; the routing is an optimisation, never a requirement.

## Step 5 — Render the deliverables (only now load templates/)

Load `templates/builder-report.md` and `templates/visual-report.html`. Compile every results file into the pair: the builder file (fixes in priority order, full evidence, a verify step each) and the visual report (health bar per department, worst first, every fail carded, counts as X of X), delivered as a PDF — the two named as a pair, each naming the other. The report opens with the target line and freshness line from Step 1, and the summary counts show behaviour findings as their own sub-count inside FAIL (of the fails, how many are behaviour findings, each tagged `code-read, not live-tested`). Attach each unique screenshot or image exactly once, at its first use; every later finding or section that needs it references it by its caption/label instead of re-attaching it. End with the missions, the standing end-of-run asks, the backlog and the next-step prompt, exactly as the builder template specifies.

## Standing rules (compressed — full text in the templates and ENGINES.md)

- Report progress as you go; a silent run reads as stalled. State the estimate before starting.
- Free tools run by default; paid or trial-gated tools are opt-in, on the owner's call only.
- Every new outside reference passes the SkillSpector gate (ENGINES.md) before its first run. Reference tools from upstream, never vendor them.
- Counts reconcile: passed + failed + unverified + not applicable = the full checklist total, stated as X of X. Not-applicable is decided by rule at preflight (Step 2), never by per-check judgment.
- Evidence honesty: findings are artifact or behaviour (Step 4). A behaviour finding contradicted by the owner's live test is corrected to PASS, with the test noted — never defended. The code was read; the owner ran the app; the app wins.
