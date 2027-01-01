---
dept: 11
name: AI slop cleanup
applies_when: [always]
checks: 30
---

# Dept 11 — AI slop cleanup

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

### Engines to run
- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: Verify every rep and set-type breakdown carries an also-known-as line with the other names lifters use and what it counts like [Part 112]
- Check: Verify the wiki explains concepts and best practice with visuals and never exposes the inner math mechanisms [Part 72]
- Check: Verify every Advanced explanation is in plain words with the full context attached, naming what acts on which number [Part 57]
- Check: Borrowed design discipline transfers, styling does not — Tessel, Wabi, and dashboard references are mined for system rules, never copied for look [Parts 277, 280, 324]
- Check: Every human-facing surface goes through the taste-skill humanizer before it ships, and no AI-generated design pattern is left unpolished (Impeccable) [Part 452]
- Check: Skills are invoked intentionally with the slash command (/impeccable) per job, when you need them, not automatically [Part 452]
- Check: apple-design-skill is used as a design-review lens for the iOS build and a principles reference for Android, not a look to copy [Part 452]
- Check: The agent commits to a bold direction before writing a line of code — brutal minimal, maximalist, editorial, retro-futuristic; a design with no direction reads as generic [Part 473] 
- Check: Every page passes Hallmark's slop-test gates before it ships — page macrostructure picked, one of 20 themes applied, no AI-made look [Part 473] 
- Check: No purple gradients — the AI's favourite look; pick one brand colour and use it on purpose (the app's look is locked to its ruled palette) [Part 474] 
- Check: No excess padding — every card floating in its own box is tightened so the screen reads as one thing [Part 474] 
- Check: No emojis as icons — use one real icon set [Part 474] 
- Check: No placeholder-grade assets ship — every image on a shipped surface is a real product photo or a deliberate asset made for that surface in the locked style; generic stock-looking imagery and leftover generator defaults are findings. the strict form: product images are real photos only, never generated, and catalog imagery follows the locked house rule [Part 677] 
- Check: No image sits on a surface in a mismatched box — a photo or asset blends into the background it sits on (matched background, a blend treatment, or a deliberate frame); a white or off-tone rectangle pasted onto a coloured surface is a finding [Part 677] 
- Check: No shipped surface stacks the AI-design tells — scan every screen and page against the tell list: arrows on every button, dot separators between words (interpuncts), eyebrow labels overused, cream backgrounds, exactly one italic word in the headline, sparkle icons, everything in a card, numbered sections, pulsing green live dots, blurry glows behind the hero, Instrument Serif, the default font left in place (Inter on a surface that never chose it), coloured left borders, three icon cards in a row, pills above the headline, the words "quiet" and "real" as headline filler, two-word sentences, sections fading in on scroll, dithering. Test it: one tell on its own is fine; three or more stacked on one surface is a finding — restyle until the stack is gone (a locked house look already rules several out: the settled font, never Instrument Serif; the ruled palette, never cream) [Part 641] 
- Check: Every icon earns its place — an icon that labels nothing, navigates nowhere, and adds no meaning comes out; decorative icon rows and sparkle-style filler are findings on their own, not only when stacked [Part 677] 
- Check: [DESIGN OPTION] Verify the phone app's top destinations live in a tab bar, not behind a hamburger or drawer menu — the main sections are reachable in one tap from anywhere (detector rule: drawer-nav) [Part 659] 
- Check: Verify the native back gesture works on every screen — swipe-back / predictive back is never disabled, and no hand-built back button replaces it and loses the gesture (detector rule: back-gesture) [Part 659] 
- Check: Verify no content sits under the notch, the home indicator, or the system bars on any supported device — every screen respects the safe area (detector rule: safe-area-off) [Part 659] 
- Check: [DESIGN OPTION] Verify every main screen passes the cover-the-logo test — hide the logo and the app name; if the screen could belong to a banking app or a to-do app just as well, it is the generated default (white cards, gray borders, one accent), however clean it looks [Part 659] 
- Check: Verify no invented numbers or unbacked claims ship in the app or the listing — every stat, count, and social-proof line ("Trusted by 10,000+ teams") traces to something the product actually measured (detector rules: invented-stat, unverified-claim) [Part 659] 
- Check: No internal label ships on a user surface — build numbers, internal IDs, debug counters, tool chrome, and builder-side metadata never render in the shipped app or on the site; if the user can read it, it was written for the user [Part 677] 
- Check: Verify long lists render only what is on screen (virtualized or windowed) — a list that renders every row up front is a finding (detector rule: unvirtualized-list) [Part 659] 
- Check: Claude writes only the code the task needs — check whether it needs to exist, whether it is already in the codebase, whether the standard library or a native feature does it, only then write the minimum that works, plus one small test if it has logic (Ponytail) [Part 477] 
- Check: Shipped copy carries no AI-writing tells — no "Not X but Y", no one-line closers, no sayings that sound deep, no staged run-ups, no arguing with no one (Humanizer rewrite half; lint.mjs is the check half) [Part 477] 
- Check: A humanizer or anti-slop rewrite never invents — every name, number, quote, date and conclusion in the rewritten copy was already in the draft it was given, and the pass returns a change list beside the rewrite (what it cut, what it reworded, what it flagged and left alone). A rewrite that adds a fact, turns a number into a stronger claim, or silently drops a qualifier is a finding; the style suggestions themselves stay recommendations, never auto-applied (HUMANIZER CLASS). Test it: pick the last three humanized surfaces and diff each rewrite against its draft — every factual token traces to the draft, and a change list exists for each. (From conorbronsdon/avoid-ai-writing and petergyang/no-ai-slop, via Simplifying AI @simplifyinai carousel DhAvY6KEjEt, 31 Dec 26.) [Part 1086]
- Check: No raw translation keys, missing-locale fallbacks, or untranslated English strings appear in the shipped UI in any supported language [Part 722]
- Check: Before a new surface is built, a real reference is named in the build brief and the one specific detail being borrowed from it is written down (a hover behaviour, an animation, a menu pattern) — the AI never designs a layout from nothing; what transfers is the detail and the discipline, never the reference's look (Part 324 still rules) [Part 762]
- Check: The first version of a new surface gets on screen fast and is then iterated on in place — fixes land as changes to the rendered version, never as a fresh from-scratch re-prompt that throws the working version away [Part 762]
- Check: [DESIGN OPTION] One deliberate off-grid moment per marketing/hero surface — an overlapping element or asymmetric break of the container grid — offered as a mock for the owner's call; never inside the app's functional screens, where familiar patterns win (Part 456) [Part 762]
- Note: the taste-override rule still stands — skills are craft, never taste authorities, and the owner's direction wins when a skill's built-in taste conflicts [Part 452]
- Note : the taste-override rule stands — these skills are craft, never taste authorities; the app's look is locked and wins over any skill's default taste [Parts 473, 477]
