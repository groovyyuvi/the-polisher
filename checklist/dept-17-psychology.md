---
dept: 17
name: Psychology
applies_when: [always]
checks: 13
---

# Dept 17 — Psychology

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

Source: "Psychology source notes [Nov 10]" — the goal-gradient effect entry (Duolingo reel, car wash study). Only the checkable rules live here; the principles stay in the Psychology doc. Rules 2 (show what's left) and 4 (never start empty) already live in dept 9 as the Part 410 check — not repeated here. The streak rule is settled (20 Nov 26): streaks stay honest, with a one-day grace warning and 24 hours to recover. These checks verify the bar's starting state (UI), not the XP math — the XP/quest math exclusion in "What is NOT in this checklist" stands.

### Engines to run
- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: Every flow longer than one screen shows a visible progress bar — import, the first-five-minutes walkthrough, any multi-step flow; if the app has no onboarding screens, the rule lands on the flows that exist, never a long flow with no bar at all [Psychology source notes [Nov 10]] 
- Check: The first step of every multi-step flow moves the progress bar visibly on completion — the quickest step goes first so the bar jumps early, never a token sliver after step one; the bar may also open already part-full (about 20% before the first answer) so the user starts ahead, not at zero [Psychology source notes [Nov 10]; Part 700] 
- Check: After a level-up, the next level's bar starts with progress already in it, never empty — today the level bar resets to empty after every level-up, which is the fail this check catches [Psychology source notes [Nov 10]] 
- Check: After importing a log, progress displays reflect the imported history as a head start, not zero — the log a user brings in IS the head start, like the car wash card with two stamps already on it [Psychology source notes [Nov 10]] 
- Check: A missed day puts the streak on warning, not lost — the streak does not increase during the grace day, and the user has the remainder of the 24 hours after the missed day to log and recover it; only if the grace day passes with no log does the streak break and restart at zero — streaks act like streaks, a missed day is a missed day [Psychology source notes [Nov 10]] ; streak days are counted on the user's local calendar date and recurring reminders stay anchored to the chosen wall-clock hour across timezone travel and 23/25-hour DST days, proven by simulated-jump tests [RULED 20 Nov 26]
- Check: A streak can be shared between two users who hold it together — both must act to keep it alive, so a missed day lets a real person down, not just a counter; the partner sees only the streak state (kept / at risk / broken), never the other user's activity detail, unless that user turned sharing on (the Part 662 privacy gate applies) [Part 707] 
- Check: One "successful day" metric exists and its progress is prominent on the home screen — a single ring or bar for today that fills as the day's core actions complete, so a nearly-full day pulls the user to finish it; test it: open the home screen mid-day, the day's progress is visible without tapping anything [Part 707] 
- Check: The first win gets a tiny celebration the moment it lands — the first completed action in any flow (the first entry logged, the first task finished) is marked with a small animation or acknowledgment, never silence; momentum is built at the first success, not the tenth; the first session itself contains a real unlock (an achievement, a first badge, a completed first action), so the user lands on the home screen with progress already made, never at zero [Parts 700, 707] 
- Check: Permission asks land right after the first win, never at first launch — notifications (and any optional permission) are requested in the moment the user has just gotten value, with the benefit stated first; an ask that arrives before any value does is a finding [Part 700] 
- Check: [DESIGN OPTION] The user can name their plan when it is created — a plan carrying the user's own name for it feels like theirs, and they come back to things they named [Part 700] 
- Check: [DESIGN OPTION] Before the paywall, a "building your plan" moment shows the plan being assembled — the wait itself may be a brief manufactured pause (Part 333 allows it), but every step and number shown during it must be real, never fabricated progress content (the item-39 honesty rule); the wait builds the value the paywall then prices [Part 700] 
- Check: Social and engagement notifications carry a per-day frequency cap, batch rapid-fire events into one notification, and respect local quiet hours, separate from the user's per-type toggles [Part 721]
- Check: Paywalls, promotional offers, and dismissal flows contain no fake resetting countdown timers, fabricated scarcity, or confirmshaming copy; any countdown is backed by a real server-enforced expiry, and decline buttons use neutral wording [Part 721]
- Note : the app mappings in the source doc (levels, quests, streaks, import, first-five-minutes flow) are one reader's mapping, not rulings — the checks above verify the rule, not the read.
