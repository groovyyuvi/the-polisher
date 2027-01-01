# The Polisher — checklist index

**1000+ checks across 18 departments** (department checks + the 4 style exemplars in Dept 14), one file per department. Every check was earned from a real failure and carries the Part it came from. Checks cite each other by Part number — every [Part N] reference resolves to a check inside these files.

## How to load it

- **Full run:** follow [`../RUN.md`](../RUN.md). It loads the checks in batches with `../scripts/ledger.py`, so no file has to be loaded whole.
- **Scoped run:** load only the departments in scope, plus `../ENGINES.md`. A check that cites another department's Part can be read in that department's file when needed.
- **No file access?** Attach `../RUN.md` plus every department file in scope. Without the ledger script, completion is not enforced, and the report must say so.

## How to read the checks

- One check = one verifiable action, one or two lines. Format: `Check: <what to verify> — <the rule> [Part N]`.
- Every department has two clean halves: **Engines to run** (the repos/tools, free only) and **Checks to run** (the action items). Like items sit back-to-back so the runner tackles one section in one pass.
- **Free only.** Every engine listed is free. Paid tools are marked `[PAID — OUT]` and excluded from the runnable list.
- **Report, never auto-fix.** Fixes go in as branches. The owner reviews them.
- A note is context for the runner, never a check the runner enforces.
- `[DECISION — yours: ...]` = a choice the audit cannot make for the app owner: the question, and what each answer means. Until the owner decides, the check reports LATENT. Decide it, and the check runs.
- `[CONFLICT]` = two Parts disagree. Flag it, do not silently pick one.
- `[DESIGN OPTION]` = an optional design choice, not a requirement. The runner reports these separately from hard checks and offers to mock each one up so the owner can see it before deciding.
- Tier 1 (a fast model) runs the checks. Tier 2 (a frontier model) runs the judgment reviews. See `../RUN.md`.

## The departments

| # | Department | Checks | File |
|---|---|---:|---|
| 1 | Security | 228 | [dept-01-security.md](dept-01-security.md) |
| 2 | Privacy and data | 55 | [dept-02-privacy-and-data.md](dept-02-privacy-and-data.md) |
| 3 | Payments and subscriptions | 46 | [dept-03-payments-and-subscriptions.md](dept-03-payments-and-subscriptions.md) |
| 4 | Kids | 7 | [dept-04-kids.md](dept-04-kids.md) |
| 5 | Email | 7 | [dept-05-email.md](dept-05-email.md) |
| 6 | Content and trust | 39 | [dept-06-content-and-trust.md](dept-06-content-and-trust.md) |
| 7 | AI safety | 54 | [dept-07-ai-safety.md](dept-07-ai-safety.md) |
| 8 | Accessibility | 37 | [dept-08-accessibility.md](dept-08-accessibility.md) |
| 9 | UI/UX | 422 | [dept-09-ui-ux.md](dept-09-ui-ux.md) |
| 10 | Design consistency | 119 | [dept-10-design-consistency.md](dept-10-design-consistency.md) |
| 11 | AI slop cleanup | 30 | [dept-11-ai-slop-cleanup.md](dept-11-ai-slop-cleanup.md) |
| 12 | Code cleanup | 80 | [dept-12-code-cleanup.md](dept-12-code-cleanup.md) |
| 13 | Legal and compliance | 28 | [dept-13-legal-and-compliance.md](dept-13-legal-and-compliance.md) |
| 14 | App Store, iOS | 43 | [dept-14-app-store-ios.md](dept-14-app-store-ios.md) |
| 15 | Speed and reliability | 92 | [dept-15-speed-and-reliability.md](dept-15-speed-and-reliability.md) |
| 16 | Launch checklist | 74 | [dept-16-launch-checklist.md](dept-16-launch-checklist.md) |
| 17 | Psychology | 17 | [dept-17-psychology.md](dept-17-psychology.md) |
| 18 | Google Play and Android | 18 | [dept-18-google-play-and-android.md](dept-18-google-play-and-android.md) |

*Dept 14's file also carries the 4 style exemplars at its top — the shape every check follows — which repeat 4 of its checks. That is how the department counts and the 1000+ total reconcile.*

## What is NOT in this checklist (left out on purpose)

- **Growth plays, not checks.** Post daily, DM methods, ad-format lists, viral hooks, the 0–100k ladder, nano-creator armies, "steal users from competitor reviews" (Part 490), TikTok side shows (Part 472), the 4 free channels (Part 483). They are launch plays, not verifiable checks. Skipped Parts: 320, 321, 343, 359, 361, 362, 365, 367, 368, 378, 379, 382, 420, 421, 422, 425, 439, 443, 448 (except the no-paid-ads check), 460, 472, 483, 485, 488, 490, 495, 499, 504, 511, 513, 518, 523, 524, 525, 528, 530, 532.
- **Psychology principles, not checks (from "Psychology source notes [Nov 10]").** The goal-gradient effect itself ("the closer people feel to the finish, the harder they push"), the car wash study numbers (19% vs 34% — evidence, not the rule), and the "How entries get added" meta-entry. Only the five verifiable rules went in, as dept 17; Rules 2 and 4 were already dept 9 (Part 410), so dept 17 holds the other three plus the import head-start and the streak landing.
- **Form Cues (Parts 462–470).** Exercise-form content for a separate form-cues document, not app-review departments. No checks.
- **Exercise science, catalog/naming rules, workout-logging math, XP/quest math, social features, gym-CRM vision, build-specific findings.** Not Polisher checks. (Draft A kept only the rules that read as app-review checks; the rest stayed out.)
- **Creator figures that are unverified claims.** Dollar amounts, percentages, user counts, "X users" — dropped unless the figure IS the check (44pt tap target, 0.16s press, 1,000 MAU ceilings). Known bad math flagged, not carried: Part 426 "six pence × 8M downloads ≠ £100K"; Part 422 title "3x" vs chart ~5x; Part 460 "five times" vs $44 vs $14 (~3.1x); Part 460's "four things" that presents three.
- **Drafted lines whose wording was never confirmed.** A few counted-but-never-written lines stay out until their wording exists — unconfirmed wording is not a check [Part 371].
- **Part 526 (the "show one" launch rule).** Left out on purpose. It cannot be scored without judging creative work, and it pulls against the demo shapes already chosen. If the owner wants it, it lands as one reviewer question in the launch review flow (dept 16), never a pass/fail check [Part 526].
- **The two "Vibecoders getting hacked" screenshot gaps (build logs leaking secrets; NoSQL injection).** Not filed Parts — awaiting the owner's word and the source link. Not checks until the owner says so.
