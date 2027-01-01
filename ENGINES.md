# Polisher engines — the wired inventory

The inventory of scanners and skills the Polisher can wire in lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — every engine named in the checklist departments, with its install and run form, pin and fallback (the manifest backfill, 16 Dec 26). This file is the runbook: status legend, the Tier 2 rule, the gate, slicing, fallbacks and excludes. Per-department sections below are pointers, plus the gaps (departments where no free engine has been found yet).

Status of each engine:
- WIRED = named in the kickoff brief Part 1 (the builder wires it in when building).
- KNOWN = verified live, free, ready to wire in.
- SCANNING = skill, SkillSpector scan running (gate: SAFE only).
- GAP = no free engine found yet for that department.
- WIRED-IN means the entry below carries the install and run commands. A name without a command is KNOWN, not wired. Never run a name without its command.

**Tier 2 execution rule (15 Dec 26):** these engines are not shelf decoration — in a full Polisher run, Tier 2 executes them for real. Every free, useful, runnable engine runs by default, no asking; paid or trial-gated tools (Hinoki, Strix, Qodo) stay opt-in, on the owner's call; an engine that cannot run leaves its checks UNVERIFIED with the tool named, and a run that executes zero engines is a static audit, not a full run. Every new outside reference — a new skill, a new tool, an updated tool or rule-set version — passes the SkillSpector gate before its first run, and runs always pull current from upstream (reference, don't vendor). Each tool's placement, cost class and run class live in TOOLS-MANIFEST.json.

Note: the checklist departments' slop and design engines too (dept 10: Lucide, Diagram Design, expo-glass-effect; dept 11: taste-skill humanizer, Impeccable, apple-design-skill, Hallmark, Frontend Design, Agent Skills, Ponytail, Humanizer) are all in the manifest as of the 16 Dec 26 reconciliation — the department files carry checks only, and this file carries no tool lists.

## 1. Security
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status per tool). Dept-01's checks carry an [engine: <name>] tag where a specific tool proves them, and an engine that cannot run leaves its tagged checks UNVERIFIED (Dept 1 pilot of the two-layer structure, 16 Dec 26 — the other departments still carry their inventories here and in their files until the rollout is approved). What stays in this file for Dept 1 is runbook only: the gate procedure and gate notes below, the status legend and Tier 2 rule above, and the slicing map, fallbacks and exclude list further down.
- Shelf note (Part 768): pqaudit (github.com/PQCWorld/pqaudit, free, MIT) — post-quantum crypto audit: quantum-breakable RSA/ECC in code and dependencies, TLS/SSH endpoint probes, CBOM/SARIF output. REFERENCE ONLY: brand-new project, tiny adoption, provenance not yet vetted — it does not run until vetted per the standing rule.
- Shelf note (31 Dec 26): ARTEX (github.com/baarai/artex, free, AGPL-3.0) — a self-hosted autonomous penetration-testing platform beside pentest-agents/Strix/Decepticon: a planner agent dispatches intents to worker agents running real scanners from disposable sandbox containers behind a scope-checked egress proxy, findings are verified only when bound to captured request/response evidence, and a retester re-runs findings after fixes. Own or explicitly authorized targets only (Dept 7 Part 484), owner-call only, pinned to v0.7.3 at capture. Warnings: Turbo mode auto-approves and is on by default for web-UI tasks — turn it off unless the owner pre-approved the run; a running instance holds LLM keys, target credentials and captured sessions, so the instance itself needs protecting; its star/fork counts are implausible for its age and count for nothing. Gate: docs-level pass 31 Dec 26 with those flags; dormant, nothing installed or run.
- Note: Trail of Bits and security-review both scored 100/CRITICAL on the static scan alone. That is pattern noise on security tooling (YARA docs, legit API calls), not a malice verdict. Neither passes the SAFE-only gate yet. The LLM-judged re-run settles it and needs an API key (the owner's call).
- GATE PROCEDURE (SkillSpector): install `git clone https://github.com/NVIDIA/skillspector.git`, then `uv venv --python 3.12 .venv` and `uv sync --all-extras` (or `pip install -e ".[dev]"`); scan `skillspector scan ./<skill>/` (or `docker run --rm -v "$PWD:/scan" skillspector scan ./<skill>/ --no-llm`). LLM-judged scan needs ANTHROPIC_API_KEY (the owner's call).

## 2. Privacy and data
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.

## 3. Payments and subscriptions
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.
- Dashboard steps only (App Store Connect / StoreKit, Stripe) plus a manual code read for the payment flow — no scanner engine.

## 4. Kids
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.
- GAP: no free engine found yet for this department.

## 5. Email
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.

## 6. Content and trust
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.
- GAP: no free engine found yet. The fake-accounts check (Part 603) is a manual rule, not a scan.

## 7. AI safety
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.
- Shelf note (Part 768): Snyk Agent Scan (github.com/snyk/agent-scan, free with a free Snyk API token, Apache-2.0) — machine-wide inventory and scan of every installed agent, MCP server and skill for prompt injection and poisoned tools; complements SkillSpector's one-skill-at-a-time gate. SkillSpector gate required before live use.

## 8. Accessibility
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.

## 9. UI/UX (good animation and UI/UX rules)
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.
- Shelf note (Part 768): Chrome DevTools MCP (github.com/ChromeDevTools/chrome-devtools-mcp, Google official, free) — an MCP server that gives the agent a real Chrome: console errors, network requests, screenshots, device emulation, live-page profiling; also serves Depts 15 and 16. SkillSpector gate required before live use.
- Shelf note (18 Dec 26): UI Journey Review (github.com/BIAsia/ui-journey-review, free, MIT; site: ui-journey.bymona.dev) — an agent skill that makes a coding agent present what it built as one interactive pan-and-zoom user-flow canvas: real Light/Dark screenshot pairs per screen, actions, decisions, branches, errors and retries, plus an evidence index separating observed / verified-in-code / assumed — flow-level evidence for Dept 9 reviews instead of loose screenshots. Zero dependencies, zero remote requests, Python 3.10+; install by repo commit, never a floating npx latest. SkillSpector gate required before live use.
- Shelf note (30 Dec 26): ShipRight Audit (github.com/aiwithaltaz/shipright-audit, free, MIT) — a live UX audit engine beside Depts 9/10/8: it crawls the running web app, script-measures what can be measured (spacing, contrast, overflow, focus, settings persistence) and judges the rest from screenshot contact sheets, returning a fix pack whose every fix names what must not change, plus a --recheck mode that verifies fixes on the live app and remembers owner-rejected findings across runs. Owner-call only, pinned to v0.17.1-beta.1 at capture; its plugin's SessionStart auto-update hook must be disabled (SHIPRIGHT_NO_UPDATE_CHECK=1) before any use; it holds a live sign-in session in its audit folder — delete .session.json and the profile after a run. Web only. Gate: docs-level pass 30 Dec 26 with those flags; dormant, nothing installed or run.

## 10. Design consistency
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.

## 11. AI slop cleanup
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.

## 12. Code cleanup
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.
- Shelf note (27 Dec 26): Argus (github.com/Meru143/argus, free, MIT) — a self-hosted AI code reviewer that reads the whole codebase (repo map, semantic search, git history), not just the diff: an independent second reviewer beside the Part 429 manual pass. Owner-call only, pinned to a named release (v0.5.6 at capture); install from source (cargo) or Homebrew, never the npm route (its postinstall downloads a binary with no checksum verification). Review/search send code to the configured cloud LLM/embedding provider — a paid key or Ollama, never the Gemini free tier for private code; api_key in env only, never in .argus.toml; --post-comments and --apply-patches are write powers, off by default. Gate: docs-level pass 27 Dec 26 with those flags; dormant, nothing installed or run.

## 13. Legal and compliance
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.
- Note: the legal checks confirm the required pieces are PRESENT. They are not a legal verdict. The checklist is not legal advice.

## 14. App Store, iOS
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.

## 15. Speed and reliability
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.
- Shelf note (30 Dec 26): Fast Anything (github.com/EL4CTEO/fast-anything, free, dual MIT OR Apache-2.0) — a profile-and-prove engine beside Part 1047: it profiles a real command, trials a fix in a private copy, and qualifies the win statistically (interleaved runs against an unchanged control, behaviour replay, memory cost beside time), plus git-regression tracing and a PR performance gate. Owner-call only, pinned to v4.0.1 at capture; it executes the project's own commands with the user's permissions, so trusted projects and disposable data only; install the named version explicitly (npm floats to latest, the cargo launcher runs through npx); the CLI --agent mode (external editor, possible provider cost) stays off unless the owner authorizes it. Gate: docs-level pass 30 Dec 26 with those flags; dormant, nothing installed or run.
- Standing warning: @shopify/react-native-performance — DO NOT ADOPT (archived and deprecated upstream; a production review says do-not-adopt). It stays off the sheet on purpose.

## 16. Launch checklist
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.
- Shelf note (Part 768): Claude SEO (github.com/AgriciDaniel/claude-seo, free, MIT) — dedicated SEO audit toolkit for the product's live site: technical SEO, content quality, structured data and AI-search readiness. SkillSpector gate required before live use.

## 17. Psychology
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.
- Checklist-driven, no scanner: the checkable rules live in the checklist (dept 17); the principles stay in the Psychology doc.

## 18. Google Play and Android
- Tool inventory for this department lives in [TOOLS-MANIFEST.json](TOOLS-MANIFEST.json) — the single source of truth (upstream, cost, run class, gate status, run form, pin, fallback per tool). What stays in this file is runbook only: the gate procedure, the slicing map, fallbacks and the exclude list below.

## Gate
- SkillSpector (NVIDIA, free, sheet row 476) scans every skill before it is wired in. SAFE only.
- Scanners (binaries, not skills) are vetted by provenance: official-org repos only.
- GATE PROCEDURE: install `git clone https://github.com/NVIDIA/skillspector.git`, then `uv venv --python 3.12 .venv` and `uv sync --all-extras` (or `pip install -e ".[dev]"`); scan `skillspector scan ./<skill>/` (or `docker run --rm -v "$PWD:/scan" skillspector scan ./<skill>/ --no-llm`). No skill runs before its gate.

## Slicing map — which rule packs a run loads (15 Dec 26)

Semgrep is the engine whose cost scales with rules × files, so it is the one that slices. `--config auto` loads the whole community registry; a scoped run instead passes only the packs its checks in scope actually test (e.g. `semgrep scan --config p/security-audit --config p/secrets`), and the run report MUST name the packs loaded, so coverage is transparent and nothing silently shrinks. A full run loads the full map below.

| Scope | Semgrep packs |
|---|---|
| 1. Security | `p/security-audit` + `p/secrets` + `p/owasp-top-ten` + `p/<language>` for each language in the target profile (e.g. `p/typescript`, `p/python`, `p/java`) |
| 2. Privacy and data | `p/security-audit` (its data-handling rules are the privacy-relevant subset; no dedicated privacy pack is known) [a dedicated pack name, if one exists, to confirm on first run] |
| 7. AI safety | `p/secrets` + `p/<language>` (key and prompt handling in code). The department's real engine is Promptfoo, which does not slice |
| 12. Code cleanup | `p/default` |
| Full run, Dept 1 addition | + `p/cwe-top-25` [pack name to confirm on first run] |
| Every other department | No Semgrep slice — no engine, or an engine that does not slice |

Engines that do not slice because they are already fast: Gitleaks, osv-scanner, npm audit. Trivy's cost is its vulnerability-DB refresh, paid once per freshness cycle, not per scan.

## Engine fallbacks — when an engine cannot run (15 Dec 26)

Every engine names its fallback before it is needed. A fallback produces the same evidence by another route; when no fallback can, the engine's checks are UNVERIFIED with the reason named — never a silent skip, never a guessed verdict.

- **Semgrep** — a full-tree scan that times out is retried scoped (target-profile excludes + the sliced packs above). If it still cannot complete, its checks are UNVERIFIED with the timeout named (case: a large web tree, three attempts, 15 Dec 26).
- **npm audit** — the registry audit endpoint can refuse outright (403 policy_denied on some networks, 15 Dec 26); osv-scanner against the same committed lockfiles runs instead and produces the dependency evidence.
- **osv-scanner** — if the OSV database is unreachable, npm audit (where its endpoint allows) or Trivy fs covers the dependency half; otherwise the dependency checks are UNVERIFIED.
- **Gitleaks** — TruffleHog in verified-results mode, or a manual pattern pass over the hotspots the run names; a secrets check is never silently dropped.
- **Trivy** — osv-scanner covers the dependency half; the container/image half has no substitute and goes UNVERIFIED if Trivy cannot run.
- **Nuclei** — no free-standing substitute; the live-surface checks it would have run fall back to manual reads and are reported as manual, not as engine results.
- **CodeQL CLI** — the sliced Semgrep packs cover the SAST half; checks that specifically need CodeQL's dataflow are UNVERIFIED until it runs.

## Running the engines

`python3 scripts/run_engines.py <target>` runs the installed default engines, redacts found secrets from their saved output, and lists every tagged check whose engines did not run.

## Default exclude list — the per-target profile (15 Dec 26)

Built once per target, reused every run, and the excludes are named in the run report. The profile also records the target's languages, frameworks, entry points, and its file count after excludes — the number the pre-flight estimate uses.

- **Data payloads:** bulk JSON/JSONL data files, seed data, fixture corpora, content text files (prayer texts, catalogues, copy decks) — content, not code.
- **Bundled and minified assets:** `*.min.js`, `dist/`, `build/`, and bundled web assets shipped inside native wrappers.
- **Vendored code:** `node_modules/`, `vendor/`, `Pods/`, third-party SDK drops.
- **Generated files:** generated clients and snapshots. Lockfiles are read by the dependency engines only (osv-scanner, npm audit), never by SAST.
- **Media and binaries:** images, fonts, audio, archives, compiled binaries.

Scanning data files as if they were code is what blew the 15 Dec 26 timeouts (one large web tree's text payloads); this list is the fix.

## Estimation heuristic — seeded from the 15 Dec 26 delta run (a small shared machine)

Seeded from ONE run on a small shared machine. A starting point, not a promise: every finished run records estimate vs actual and this table is updated from real runs. Faster hardware scales the engine rows down roughly with CPU; the audit rows scale with the model, not the box.

| Piece | Typical time (seed box) |
|---|---|
| Tier 1 audit, per target | ~6 min |
| Gitleaks, per target | seconds to ~1 min |
| osv-scanner, per target | seconds to ~1 min |
| Semgrep, full ruleset (`--config auto`), per target | 10+ min; timed out on the largest tree (three attempts) |
| Semgrep, sliced + scoped (profile excludes + in-scope packs only) | a few minutes per target — EXPECTATION, not yet measured |
| Cold toolbox setup (first run ever) | several minutes, dominated by the Semgrep install; paid once, then cached |

