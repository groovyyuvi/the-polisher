# Builder report template — The Polisher

Loaded ONLY at the final reporting step of a run (RUN.md step 5) — never at run start. This file carries the report format, the two deliverables, the battle plan, missions and the harvest, moved out of POLISHER-PROMPT.md on 16 Dec 26 so the run instructions stay small. The visual counterpart is templates/visual-report.html.

## Report format (visual, standing rule, 15 Nov 26)

The report is VISUAL, not a text dump. A person should see the health of the app at a glance. It renders as a visual page (HTML), not a wall of text. Bars for the health ratings, color by severity, one department per section.

**Bite-size is the output standard (standing rule, 1 Jan 27):** plain words, short — what ran, what didn't, what the owner has to decide. If a report needs a translator, it failed.

**The target line (every report, near the top):** the target stated precisely — repo, branch, commit, and the date that source was captured — plus a freshness line: whether that source is known to match the live/shipped build, lags it, or is unknown. A lagging source produces false behaviour findings; the freshness line is how the reader knows how far to trust them.

### [Department] — Health [score 0-100] ([Healthy / Needs work / At risk]) — [X] pass, [Y] fail, [Z] unverified, [W] not applicable

- FAIL — [check]: [file:line] — [what's wrong] — Means: [what it means for the owner, in one short plain line — what breaks, who hits it, how bad; never jargon] — Severity: [Critical/High/Medium/Low] — Fix: [what to change] — Keep: [what must not change with this fix — the neighbouring behaviour, the shared component's other screens, the token it must reuse] — Time: [how long the fix takes, as a real estimate the owner can picture — minutes / an hour / half a day, plain words; if the estimate is long, this same field says why] — Evidence: [artifact / behaviour; a behaviour finding adds the tag "code-read, not live-tested"]
- UNVERIFIED — [check]: [why it couldn't be checked]

Every number carries its what and why: a score means nothing without what it measures and why it matters.

Across the whole report the counts reconcile in one line: total checks = pass + fail + unverified + not applicable. Not-applicable items were excluded by rule at preflight (RUN.md step 2) — counted and named as excluded, never silently skipped.

**The evidence split (every report):** findings are split by evidence kind, and the split is shown. An ARTIFACT finding is proven from a file that cannot be stale in the way code can — keys, secrets, policy text, config, stored-data handling. A BEHAVIOUR finding claims what the app does at runtime, read from code only. The summary counts show behaviour findings as their own sub-count inside FAIL ("of the [Y] fails, [Z] are behaviour findings"), and every behaviour finding carries the tag **code-read, not live-tested** wherever it appears. **Correction rule:** a behaviour finding contradicted by the owner's live test is corrected to PASS, with the test noted — never defended. The code was read; the owner ran the app; the app wins.

**One attachment per image (standing rule, 17 Dec 26):** each unique screenshot or image is attached exactly ONCE in a report, at its first use; every later finding or section that needs it references it by its caption/label instead of re-attaching it. The same screenshot appearing under finding after finding is a report bug, not emphasis.

**The engines line (every report, stated once, near the top):** whether the engine layer ran and how much it proved — "Engines: ran, 212 checks engine-verified" — or that it did not run, and why ("Engines: not run — no default engines installed on this machine"). One line, no per-engine receipts. A check whose engine was missing or failed is UNVERIFIED, never passed.

**The tier line (every report, right after the engines line — the owner's call, 1 Jan 27):** which model ran this pass and what that tier is for, stated out loud in plain words — "this ran on the quick-check tier" — plus the step up offered as a plain choice: run it again on the higher tier, or open a fresh chat for tier-two testing. The owner never has to guess which tier produced a report, and a cheaper tier's report never dresses itself up as the deep pass.

**The state of this run (every report, right after the tier line — the owner's call, 1 Jan 27):** the report opens by spoon-feeding the state, in plain words, before any finding: (a) what ran and what the answers were (the reconciled counts); (b) what did NOT run, grouped in the tiers of the What's next section below (surface / next-step / deeper add-ons / complex); (c) the one clear action per tier that unlocks it. And the full-instruction rule: "run it" means run everything that can possibly run right now — if the owner asked for everything and only a slice ran, the run failed the instruction, and the state block says so in its first line, never buried — and says why it stopped, in the same first lines, in plain words. His standard: "It should basically spoon feed me what to do next to make sure I actually get everything done."

### Severity — reports only (standing rule, 17 Dec 26)

A failed finding carries a severity grade in the report — critical / high / medium / low — assigned at verdict time by this coarse rubric, with no extra investigation spent on grading:

- **Critical** — user data, money or accounts are exposed or lost.
- **High** — legal exposure, a security hole, or a core function broken.
- **Medium** — a real function degraded, or a trust/paperwork gap.
- **Low** — polish and consistency.

Severity lives ONLY in reports: the checklist itself carries no severity tags (standing ruling), and passes, unverified and not-applicable items are never graded.

### The deliverables the user holds (standing rule, 15 Dec 26)

A run hands back TWO things, because they have two different readers:

1. **The builder file (for the AI or the coder):** a self-contained markdown document with the fixes in priority order, each carrying its full evidence (file and line), what to change, a verify step, and a Keep line naming what must not change with it — the neighbouring behaviour, the shared component's other screens, the token it must reuse. A fix that quietly breaks what the Keep line named is not done, however well it verifies. This is the file that gets pasted into a builder chat to clean the app up. The full check-by-check report stands behind it as the record.
2. **The visual report (for the human):** a designed summary the person reviews so they know what is going on and can catch things themselves. Counts are stated as **X of X** ("256 of 873 checks pass"), never bare numbers. It shows the main fails first as full cards, then **every** remaining fail — the minor ones get real cards too, never dropped or shrunk to nothing. Cards are colour-coded by severity (critical, high, medium, low) and every card carries its department and its fix time, so the reader can sort by what matters and by what is cheap. Departments get a health bar with their own pass fraction ("22 of 65 pass"), worst first. It closes with what happens next and the missions, and then, as the last element on the page, the **star band**: a large, gold-bordered block asking the reader, in plain words, to star the repo on GitHub and pass it to a friend who builds the same way, with one big button linking straight to the repo. The ask is honest about why: the tool is free, it does not charge the hundreds of dollars a review like this costs elsewhere, and it was built over many hours and given away. The band ships in templates/visual-report.html; a visual report without it is unfinished, the same as a run missing a deliverable. **The support banner lives in exactly two places, never more (standing rule, 1 Jan 27):** (1) at the TOP of the visual report, one small one-line banner ("Found this useful? Star the repo, and share it with someone who builds."), small and out of the way, never competing with the results; (2) at the BOTTOM, the big star band above, the last element on the page, written for the person who read the whole thing ("You made it through the whole report. If this run saved you time, support the project."). The builder file carries the same two placements in text form: the small line at its top, the support block at its end. Banner copy is plain words with no em-dashes: periods, colons, or commas only. Two placements total; a third banner anywhere is a report bug. **Design findings can be shown — on the owner's say-so only (standing rule, 15 Dec 26; opt-in ruling, 1 Jan 27):** a finding from the design departments (9 UI/UX, 10 Design consistency, 11 AI slop cleanup) may carry a visual in the designed report — a before/after pair or an annotated view of the actual screen — but visuals are opt-in per item or per batch, never produced in bulk unasked: some are design-intensive and heavy to generate. The report offers the choice in plain terms ("want this one shown visually?") and produces the visual only for the items or batches the owner picks. A design finding with no visual is NOT unfinished: it still states its problem, what it means for the owner, and its fix time in words, so skipping the visual loses nothing. (The UI/UX approval flow below already works this way for proposed changes; this extends the same choice to the findings themselves.) When a Proof Pass ran, the visual report also carries one proof page per flow (machine diagram, rules in plain words, PROVED with its bounds or the breaking steps as a story).

The two files are a **pair, never merged and never separated** (standing rule, 15 Dec 26): they ship together, named as a pair (same run name, one marked BUILDER, one marked REPORT), and each names the other on its first page — the visual report's closing band names the builder file, and the builder file opens by naming the visual report.

**The delivery message is bite-size (standing rule, 1 Jan 27):** the pair may be as long as the run needs — the depth lives in the documents. The message that hands them over is three parts only: (1) the headline state — what ran, the counts that matter; (2) the one decision or the single best next step, if there is one; (3) the link or path to the pair. Nobody should have to open the long document to know where things stand; a delivery message that only makes sense with the report open beside it has failed. The same shape holds for every "do more" return. One home means one folder holding both, not one file holding everything: the full spec dump appended to the PDF would make it enormous and worse for both readers, since PDFs are poor AI input and spec dumps are poor human reading.

The visual report carries the house design language — near-black and olive with gold accents, Open Sans, clean cards, generous spacing. Most AIs have no way to show a designed page inside a chat, so the visual report is delivered as a **PDF file** the user can open, save and share; when the host genuinely can render a designed page in place, the same design goes out as that page, with the PDF still saved alongside. The pretty report is a summary layer on purpose: its evidence is trimmed, so it is NOT the file an AI fixes from — the builder file is. A run that ends without both deliverables is unfinished.

## What the report ends with (standing rule, 21 Nov 26)

The report presents three things, in this order, so the owner can act on it without asking for anything else:

1. What you found — the findings, worst first, per department, with file and line.
2. What you did — the safe, mechanical fixes you built, one branch each, named `polisher/<department>-<topic>`, with what each branch changes.
3. What the owner has to do — the owner's actions, as a short list: the judgment calls to pick (with before/after), the merges to approve, the questions only the owner can answer. Nothing else is asked of the owner.
4. The Hinoki ask (standing rule, 3 Dec 26): at the very end of every whole run, ask the owner whether to run a Hinoki sweep — the Tier 2 attacker-read of the codebase (HO1 on AQ, paid in AQ credits, cents to a few dollars per scan; each finding comes with evidence and a proposed fix). The owner wants to be asked every time so they stay mindful of it. Never run it unasked: it costs money and it sends the code to a third-party model. If the owner said no on a previous run, ask again on the next one — the ask is standing, not a one-off.
5. The Proof Pass ask (standing rule, 15 Dec 26): at the end of a whole run, name the core flows the run found (the ones passing the Tier 3 flow test) and offer the Proof Pass on them, per flow. It needs the owner's sign-off on each flow's rules in plain words before any checking runs, so it is never run unasked and never bundled silently into a "whole thing" run.

## How a run ends (standing rule, 15 Dec 26)

- **Every run, full or partial, ends with the visual report** for the work that run covered.
- **A full run also produces the builder file** (the markdown an AI or coder implements from).
- **A partial run ends by asking, intelligently, what next** — one clear choice, in the report and in the handoff: keep going (the next department or the rest of the list), go Tier 2 on what was found, or stop here and take the builder file for just the covered ground. Never a dead end, never a silent stop.
- **Everything accumulates in one place.** Later work on the same app either ships as an additional run or folds into the existing report for that app — verdicts updated in place, totals re-stated — so the app's whole story always lives in one home, never scattered across fragments. (Live example: one app's Security department was completed in a follow-up pass and folded into the same report, totals updated, rather than started as a second document.)

## Where the work lives (standing rule, 21 Nov 26)

- A `polisher/` folder in the repo, with a README explaining everything and one report per department.
- Fix branches named `polisher/<department>-<topic>`.
- For handoff to a builder chat, a bundle plus a `NOTE.md` per branch. The bundle is the canonical home; keep a copy somewhere the owner can open it without git.

## NEXT-STEP PROMPT: hand this back every time

At the end of every department AND at the end of the whole run, hand back a paste-able prompt for the next chat, in this exact shape:

- What was done (department, tier, checks passed/failed/unverified).
- The file (repo and path) where the work lives.
- What to do next (the next backlog item, in one line).
- The exact prompt text to paste into the next model, in a code block, ready to copy. Name which tier it is for.

When the owner says "next", take the next backlog item, do it (or hand back its prompt if it belongs to a different model or chat), and return a new next-step prompt. The chain never ends with a dead end: every report ends with a prompt the owner can paste.

## BACKLOG

Every fix not done yet goes on a numbered backlog, in severity order:

1. [Severity] [Department] [fix] [file:line] Tier [1 fast / 2 frontier] [what it unblocks]

A backlog item is done only when its fix is merged or the owner says to drop it. Nothing falls off the list silently.

## Master battle plan format

1. [Severity] [Department] — [fix] — [file:line] — [what it unblocks] — Time: [how long, plain words]
...

NEEDS YOUR DECISION: [anything that is a judgment call, a cost, or a policy decision]

## WHAT'S NEXT AND WHAT IT UNLOCKS — every report carries it (the owner's call, 1 Jan 27)

Everything that did not run is accounted for in ONE section — the tiers, the install asks, the deeper options, and the single best next step, in that order — after the findings and before the missions, in both deliverables. Never a separate document, never scattered notes, never questions dripped across the report. The default posture behind it: maximum checks completed per minute of the owner's time — the run does everything it can on its own before asking the owner anything.

The section's shape, in both deliverables:

- **Tiers, in this order.** (1) **Surface checks** — the basic checklist and the already-installed engines; these should have run on their own, and if any are unfinished the run is incomplete: the section opens with that, in plain words — finish the basic checks first; the deeper tiers never substitute for an unfinished basic pass. (2) **Next-step checks** — each blocked on exactly one install or one owner decision; these form the one combined ask. (3) **Deeper add-ons** — every shelf engine in `TOOLS-MANIFEST.json` (the DORMANT / owner-call references) relevant to this target's departments that did not run; nothing on the shelf is ever silently skipped, and nothing on it runs itself. (4) **Complex checks** — each names the stronger model it needs.
- **Model cost is labelled.** Simple checks say so (a cheap model class can run them); complex checks name the stronger model they need, so the owner sees why a check sits in the tier it sits in.
- **Order by payoff.** Within the section, the biggest check-count unlock for the smallest install or effort comes first; the three not-run items that would close the most UNVERIFIED findings lead their tier, each with one line on why.
- **Install asks are quantified, always.** For every missing engine or tool: what the install is, how many checks it unlocks, which checks those are — named by department in plain words, never bare check numbers — what it costs if anything, and how long it takes. The unlock count is a real count, computed from `TOOLS-MANIFEST.json`, the `[engine:]` wiring, and department relevance — never a made-up number; where it is an estimate, it is labelled an estimate and the line says how it was derived. The asks come up front, before the run goes deeper — never discovered mid-run.
- **One decision point.** All the asks are presented together, once. One yes from the owner and the whole next tier runs.
- **Every item carries four things, grouped by kind.** Each not-run item states in plain words: what it is and what it would do; what it needs (an install, an owner call, a live URL, money); how easy it is (quick / standard / heavy); and whether it is worth it (one plain line, "low value" included where true). Inside each tier, items are grouped by kind — installs together, owner decisions together, stronger-model items together — so a whole class can be taken with one yes.
- **Paid options come last, always.** A paid option — a paid tool, a paid tier, a paid service — is raised only after every free option has actually been run or offered. Asking for a paid tool up front, before the free ones are done, is not allowed.
- **Every step states its burn before it runs.** Each tier step names, in plain words, roughly how much usage it will use and roughly how long it will take ("this next pass is the big one: about two hours, heavy usage"); if the cost is unknown, the item says so and gives the worst case. Cost is stated before it is spent, never reported after the fact.
- **Every item is a choice the owner picks.** In the visual report each item is a clickable element; in the builder file each is a checkbox line the owner can tick.
- **The section ends with the single best next step** — the one move that unlocks the most checks for the least effort — with the runner-up options under it.
- **"Do more" is a command.** When the owner says "do more" or "continue", the runner takes the next tier on its own, runs it, and comes back with the results plus the refreshed tiers and the new single best next step. The owner never has to know an engine name or a check number to push the run forward.

```
## What's next and what it unlocks

The state of this run: [what ran, the answers in one line]. Not run: [N] checks in the next tier, [M] deeper add-ons, [K] complex checks.

[Only when the owner asked for everything and only a slice ran:] This run did not do what was asked: you said run everything, and [what ran] is what ran. [Why, in one line.]

[Only when surface checks are unfinished:] This run is not finished: [what is left — the unfinished departments, the UNVERIFIED findings the basic checks could still settle]. Finish the basic checks first; the tiers below go deeper, they do not replace them.

Tier 1 — Surface checks (should have run on their own): [done / what is left and why]

Tier 2 — Next-step checks — one yes runs this whole tier (free options first; a paid option appears here only after every free option has run or been offered). Items grouped by kind: installs first, then decisions.
- [ ] Install [tool] — unlocks [N] checks in [departments, named in plain words] — Cost: [free / $X] — Takes: [~N min] — Ease: [quick / standard / heavy] — Worth it: [one plain line] — Burn: [rough usage + rough time, or "unknown — worst case: …"]
- [ ] Decide [decision] — unlocks [N] checks in [departments, named in plain words] — Ease: [quick / standard / heavy] — Worth it: [one plain line]

Tier 3 — Deeper add-ons (simple checks unless marked):
- [ ] [Engine] — [what it would check] — Unlocks: [N checks / estimate: how derived] — Needs: [owner call / live URL / install] — Ease: [quick / standard / heavy] — Worth it: [one plain line]
- [ ] ...

Tier 4 — Complex checks:
- [ ] [Check group] — [N] checks — Needs: [stronger model class] — Worth it: [one plain line]

**The single best next step:** [the move] — unlocks [N] checks for [the effort].
Runners-up: [option] · [option]
```

## MISSIONS — the report ends with these (the owner's call, 17 Nov 26)

The report doesn't just list findings. It ends with missions: the next steps, each one short.

### How missions are generated (Part 515, the self-learning loop)

A mission is a `product_lessons` row. Generate it the way the loop generates a lesson: read the run's findings (the evidence), name the single highest-leverage next thing, carry it forward, re-check it next run.

- Lead with the single highest-leverage mission: the one next thing. The rest follow in leverage order, one per area with its rating. Not an undifferentiated list.
- Each mission carries five fields: evidence (the check that failed), lesson (what it means), recommended_change (the fix), success_metric (how you know it worked), result (what happened after the fix — filled in on the next run, not guessed now).
- Next run reads the previous missions first: record the result of each, then move to the next lesson. A mission is done only when its success metric is met or the owner says to drop it.

### The shape (the owner's call, 17 Nov 26)

- One line each. A rating on how good or bad that area is (Healthy / Needs work / At risk, the same as the department health rating).
- Each mission carries its research offer, framed as: "Want me to look into X to find out Y so we can be sure of Z?"
- The missions adapt to where he is in the journey: pre-launch missions are about getting ready to launch; launched missions are about what the live app needs next.
- Short reports, not super long ones. Findings first, worst first, then missions at the end.
- He approves, declines, or modifies each mission. Only the approved ones run. Nothing runs on a mission he hasn't tapped yes on.
- Run-scoping offers (the owner's call, 15 Dec 26): the end-of-run offers include department-scoped runs as options he can tap — "also run the design department?", "run Tier 2 on Security only?", "run the whole thing?" — so widening or narrowing the next run is one tap, never a new negotiation.
- The NEXT-STEP PROMPT then carries the approved missions forward.

## THE HARVEST — findings that become checks (the owner's call, 15 Dec 26)

A run's findings are evidence about one app. Some of them are also lessons about every app. At the end of every run, beside the missions, the runner harvests them:

- **Scan the run's findings** — the check verdicts, the engine output, the addenda — for patterns that generalize beyond the target they were found on. A finding that only makes sense for this one app stays in this app's report and goes no further.
- **Judge every candidate against the FULL checklist text**, the gap-hunt discipline, never against titles or memory. Each candidate lands in exactly one bucket:
  - **NEW** — no existing check covers it as written. File it as the next Part, in its department, with its originating case cited in the check or its sync-log entry (the case is the proof the check earns its place).
  - **MERGE** — an existing check is the natural home and the candidate is a clause it is missing. The wording amendment is written out as a PROPOSAL in the run report for the owner's ruling. A merge proposal is never a silent edit: the checklist changes only when the owner rules.
  - **DEAD** — an existing check already covers it as written. Name the covering check in the harvest note and file nothing.
- **The harvest is reported with the run**: how many candidates, how many NEW (with their Part numbers), how many MERGE proposals, how many DEAD and what covers them. A run with no harvest note is unfinished, the same as a run with no missions.
- First harvest (15 Dec 26, from the delta run and the Proof Pilot): Parts 731–734 filed (repo-held data in the secrets scan; lockfile identity drift; no borrowed dependency trees; confirm-tokens on destructive repair operations), one MERGE proposal carried against Part 727 (recorded dispositions for scanner false-positive classes), two DEAD (idempotency keys and tombstone dominance, both already covered as written).
