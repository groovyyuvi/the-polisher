---
dept: 8
name: Accessibility
applies_when: [always]
checks: 28
---

# Dept 8 — Accessibility

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

### Engines to run
- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: Verify category colours are glance-distinct from each other at pill and dot size [Part 29]
- Check: Verify any two similar category tones are re-spaced far apart, deltaE of at least 25, and distinguishable on both themes [Part 41]
- Check: Verify calendar dots use the lifted app tones, since deep tones nearly vanish on the dark theme [Part 41]
- Check: Verify contrast ratios are computed for deep text on tint and for text on deep tabs [Part 38]
- Check: Verify chip labels never truncate, using short codes (WU / DS / SS / RP / HR) rather than widening chips [Parts 91, 94]
- Check: Verify no text leaks over bubbles or chips anywhere in the app [Part 123]
- Check: Verify full locale support that the user can switch regardless of location [Part 137]
- Check: Verify every setting carries a plain description under it and a visual example of what it does [Part 2]
- Check: Verify every Advanced toggle explains itself in plain words at the point of turning it on [Part 57]
- Check: Verify bounded steppers cap at their scale's defined maximum and never wrap past it [Part 68]
- Check: Reduced-motion support is added everywhere — coverage is uneven across the animation sources today [Part 261]
- Check: Glass effects respect the user's transparency setting — check AccessibilityInfo.isReduceTransparencyEnabled() even when isLiquidGlassAvailable() is true [Part 278]
- Check: Safe-area insets are honored on every screen — the Pixel 9 Pro login-page bug (bottom buttons square and cut off against the phone's round corners) is the concrete failure [Parts 277, 324]
- Check: Accessibility coverage exists across the app — the App Store featuring criteria score it, and no entry in any doc covers it yet [Part 356] — gap closed by Part 509 (accessibility statement + real testing, the two checks below)
- Check: The site ships an accessibility statement page, linked in the footer, stating what was tested for disabilities; EU Accessibility Act requirements are mapped to the app with gaps tracked, not only a statement published [Part 509] 
- Check: The statement is backed by real testing before it goes up — screen reader, alt text on every image, keyboard navigation, color contrast; a generated statement page with no testing behind it is not a shield [Part 509] 
- Check: Every button is labeled with what it does — a screen reader must be able to name each control; test it with VoiceOver/TalkBack on every screen, and an unnamed button ("button", "image", silence) is a finding; the dynamic behaviour too — focus is trapped inside open sheets and modals and restored to the triggering control on dismiss; chips and steppers expose state/value traits; toasts, validation errors, and timer completion announce through live regions (without announcing every second); timed undo actions extend or persist while assistive tech is active; drag-and-drop reordering exposes semantic Move Up/Down actions; interactive charts expose screen-reader data summaries or tables; each control's accessibility label contains its visible text (WCAG 2.5.3); and layouts survive iOS Bold Text and Increase Contrast; informative images and charts carry meaningful accessibility labels or a data-table/text alternative a screen reader can read [Part 588] [Live doc — mirror gap found by Part 588; live in the doc, was missing from this checklist]
- Check: Verify keyboard focus is always visible and never hidden — tab and arrow-key through every scrollable row and tab strip: the focused item is never under a scroll-edge fade, a sticky bar, or a scroll chevron, and scroll containers carry scroll-padding so the focused item scrolls fully clear of the fade and the buttons and stops before them; scroll/chevron buttons are skipped in the tab order (arrow keys move along the row instead). A focus ring you cannot see is a finding. The fade itself is ruled in dept 9; every interactive web element is fully keyboard-operable, in a logical tab order, with no keyboard traps [Part 537] — this check is the focus half, not a second fade check [Part 646] 
- Check: Text contrast is checked with APCA-inspired perceptual math (unslop thresholds: 45 for large text, 60 for body), not WCAG ratios alone — the locked palette must pass both. Note: unslop's check is APCA-*inspired*, an approximation, not the full APCA spec [Part 547] 
- Check: Every animation respects the system's reduced-motion setting — when the user asks for reduced motion, animations stop or become instant. The Animations Pack note (Part 261) covers one animated background only; this is the general rule [Part 547] 
- Check: Every tap target is at least 44 x 44 pt (Apple HIG) — a 28 px button misses, a 44 px button fits, and smaller targets get missed, especially on the move; Apple's own line is "at least 44x44 pt". Grow the touch area without changing the visible size where the layout must not move (hitslop); close buttons on sheets and popups are the usual offenders, and two small targets side by side are worse than one [Parts 389, 390, 455, 606] 
- Check: Wrong answers get an explanation, never just a red X — feedback is never colour alone; the rule extends beyond feedback to every colour-coded indicator (heat maps, severity, status, chart lines), each carrying a label, icon, or pattern, verified under colour-blindness simulation and Differentiate Without Color [Part 390]
- Check: At the phone's largest text size, words wrap and never overlap or get cut off. Layouts grow with the text instead of fixed heights; cap the largest size only where a layout genuinely cannot stretch (a tab bar), never on body text; never turn text scaling off for the whole app [Parts 474, 606] 
- Check: Body text reads at arm's length — body around 16–17 pt, nothing under 12 pt except fine print, and every text colour meets 4.5 to 1 contrast against its background; grey placeholder text inside inputs is the usual contrast failure [Part 606] 
- Check: Verify interactive controls meet 3:1 contrast on their boundary, not just their fill — checkboxes, switches, radio buttons, and text fields are measured at the edge against the surface they sit on (WCAG 1.4.11), in every state (unchecked, checked, hover, error) and on every surface they appear on; never fix a failing control by lightening its fill and losing the brand colour — move the contrast to the edge (the reel's checkbox: fill 1.00:1, edge 3.18:1, holding on brand, light, danger, and dark surfaces). Text contrast is the checks above (lines 425, 430); this is the non-text half [Part 646] 
- Check: The app lays out correctly in a right-to-left language — switch the phone to Arabic and open every screen; no untranslated keys on screen (no 'settings.notifications.title'), no mirrored-but-broken layout, no clipped text [Part 608] 
- Check: Every user action gets feedback within ~400ms (Doherty Threshold) — acknowledge immediately, show loading/processing/success states when results are not instant, never leave users wondering whether their action registered [Part 456] 
- Note : lifted dot tones are the likely answer for calendar-dot readability, but the owner's pick after seeing the test render is what settles it [Part 40]
- Check: Decorative badges and labels on tappable rows never shrink or confuse the tap target — the badge sits clear of the row's tap area, the full row stays tappable, and the row's action stays obvious at a glance
