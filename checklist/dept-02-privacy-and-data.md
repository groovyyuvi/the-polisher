---
dept: 2
name: Privacy and data
applies_when: [always]
checks: 49
---

# Dept 2 — Privacy and data

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

### Engines to run
- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: Verify the app makes zero network requests in its local-first mode, so nothing leaves the phone [Part 136]
- Check: Verify close friends see data in depth, friends see posts and achievements, following sees data except perhaps notes, and the user controls how far back and what each tier sees [Part 134]
- Check: Verify there is no cap on close friends, so a user who wants everyone to see the data can do so [Part 134]
- Check: Verify precise location tracking is opt-in — the app only knows the user's location context when the user allows it [Part 118]
- Check: Verify the data-health banner is in-app only and never a notification, unless the user requested it [Part 94]
- Check: Verify every integrated series shows its completeness on its face, e.g. food logged 19 of the last 30 days [Part 103]
- Check: Verify below a completeness threshold the overlay shows series side by side and draws no connecting claim [Part 103]
- Check: Verify a personal rename changes only the display label while stats, splits, and updates keep flowing through the shared identity [Part 58]
- Check: Verify when customs are renamed or linked to an official entry, the affected users are notified of the change [Part 58]
- Check: Verify import migrates only items with real usage history and leaves never-used entries archived, not imported [Part 86]
- Check: Verify wearable data is read only from the on-device hub and never built on the Google Fit API, which is dead [Part 101]
- Check: Verify linking a wearable happens at the moment of need, when the user picks an outdoor activity without a linked hub [Part 137]
- Check: Verify location linking is optional, and the location prompt offers clear choices (use this location now, make it the default, or a traveling state) [Part 158]
- Check: California users can opt out of the sale of their personal information through a visible "Do Not Sell My Personal Information" link, and the opt-out actually works [Part 371]
- Check: Never train the AI on user content (photos, text, uploads) without explicit consent — a regulator can order the whole model deleted [Part 371]
- Check: Written consent exists before collecting any biometric data (face, fingerprint, voice, photos used for recognition), plus a biometric data policy [Part 371]
- Check: A breach notification process exists — the regulator is notified within 72 hours where the law requires it, and affected users are told [Parts 371, 432]
- Check: Session replay never runs without consent — replay is consent-gated, off by default, and the recording scope is explicit; a replay records what the user did in the app, which can be sensitive, so what gets recorded must be stated explicitly, not assumed [Parts 334, 353, 454, 461] 
- Check: The JSON backup is complete and lossless — every record type the app stores, plus settings, all restore; the export runs as a streaming/background job that survives 10,000+ records plus uploaded media on a low-RAM phone and delivers via a short-lived authenticated download link; the file restores into a clean install with matching counts, and importing the same file twice creates zero duplicates; and the statutory export archive includes every personal-data category (profile, posts, messages, uploaded media, consent records, payment history) with a plain schema README, covering every category, not only the app's primary records; the export also carries derived data (estimates, achievements) and user preferences/settings, not only raw logged records [Part 304]
- Check: A partial export is labelled as partial — an export that drops whole record types says so on its face, so users are never told it is complete [Part 304]
- Check: The FitNotes export writes the FitNotes-semantics load per mode (per-side writes 2x typed + bar, plates-total writes typed + bar, assisted never writes a negative weight) — today per-side bench exports as roughly a third of the real load [Part 304]
- Check: A successful local file export updates the last-backup timestamp — a settings screen that still says "Not backed up yet" after a successful export is a finding [Part 304]
- Check: Production logs contain no IP addresses, emails, or other PII — log IDs and event types only; PII is redacted before it is written [Part 544] 
- Check: Every user-supplied image is decoded and re-encoded server-side before storing, with metadata dropped (orientation kept via rotate) — the original bytes, EXIF GPS included, are never stored or served as-is [Part 546] 
- Check: Both CSV exports carry a UTF-8 BOM so non-Latin names survive Excel on Windows [Part 304]
- Check: A companion CSV ships alongside the main export in the source tool's own established shape (the measurement file that accompanies a FitNotes export), so values recorded outside the main data keep their context after the move [Part 304]
- Check: The privacy policy says what you collect, why, who sees it, how long you keep it, and how the user deletes it [Parts 431, 432]
- Check: The policy discloses AI use and automated decisions, and AI-generated content and AI chats are labelled clearly [Parts 431, 381]
- Check: The policy names every third party and SDK that receives data — analytics, auth, payments, AI providers [Parts 431, 432, 373]
- Check: Audit every third-party SDK for what it collects and sends. Remove any you do not need; the merged Android manifest and iOS Info.plist are diffed for permissions and background modes an SDK added that the app itself does not use [Live doc — mirror gap found by Part 568; live in the doc, was missing from this checklist]
- Check: Only the data the app actually needs is collected — every field on every form is reviewed, and fields collected but never used are deleted, especially ID photos, selfies and location, because what you don't store you can't leak [Part 373]
- Check: Users can ask for their data to be deleted with a visible delete option in the app, and uploads they delete are actually deleted from storage, not just hidden — deletion covers storage, backups and the trash. Apple rejects the app without in-app account deletion, Guideline 5.1.1(v). Deleting an account frees the email — the same email can register a fresh account after deletion; 'This email is already in use' on a deleted account is a finding. The same rule covers messages: a message the user deleted must not come back through any API call; delete it, then fetch it by ID and list the conversation; both must come back empty; when the account used Sign in with Apple, deletion also calls Apple's /auth/revoke endpoint and handles the consent-revoked notification (Guideline 5.1.1(v)); deletion purges or suppresses the profile and push token at every connected third-party processor (analytics, email, push, CRM) and halts all outbound marketing and push immediately; and shared surfaces render an anonymised “Deleted user” placeholder instead of crashing, with nothing from the deleted account resurfacing if the same email re-registers later [Parts 373, 431, 432, 567, 608, 613]
- Check: Users can export a copy of their own data from inside the app (an 'Export my data' action in settings) — the export covers everything the app holds on them (profile, logs, history), arrives as a readable file (CSV or JSON), and is built from live data, not a stale snapshot. Test it: log something today, export, and confirm today's entries are in the file; an export that only opens an email form or a support ticket is a finding [Part 712] 
- Check: A retention schedule exists for each kind of data — how long it is kept, then deleted. Test it: name the retention period for each kind of data the app keeps (content, messages, uploads); no stated period is a finding [Part 597] 
- Check: Data is encrypted at rest and in transit, and backups are encrypted too [Part 432]
- Check: No tracking pixel or analytics fires before the user consents, and the cookie banner actually asks before tracking loads, with a real Reject button as easy as Accept and no consent option pre-ticked or pre-selected [Parts 371, 373, 432, 763]
- Check: Third-party embeds load nothing from the third party until the user asks for them: videos use the privacy-enhanced/no-cookie embed or a click-to-load facade (a thumbnail the user taps), map embeds are static images or click-to-load, and chat widgets initialise only after the user opens the chat — an embed that phones home, sets cookies, or loads a tracker on page render, before consent, is a finding. Test it: load every page carrying an embed with a clean browser profile and watch the network panel; any request to the embed provider's domains before the user interacts with the embed is a finding [Part 1038]
- Check: A cookie policy exists saying what each cookie does [Part 432]
- Check: Explicit opt-in comes before any marketing text or email, with proof of consent kept [Part 432]
- Check: Data read from the on-device health hubs (HealthKit / Health Connect) never flows into analytics events, crash-report breadcrumbs, session replay, or ad SDKs, and health fields are excluded from unencrypted OS backups; analytics events use a fixed allowlist of event names and property keys, so no free-text note, email, or health value can ride along [Part 721]
- Check: iOS builds request App Tracking Transparency permission before any access to the IDFA or cross-app ad attribution, and all such tracking halts when the user denies [Part 721]
- Check: Users can withdraw consent for analytics, session replay, and optional AI/data features in Settings, and revoking stops SDK transmission immediately — withdrawing is as easy as giving consent was [Part 721]
- Check: Push notification payloads and lock-screen previews contain no health data, private message content, or PII; sensitive notifications show a generic prompt and reveal detail only inside the app [Part 722]
- Check: Screens showing health data, account details, or payment status block screenshots and screen recording, or are blanked in the app-switcher preview [Part 722]
- Check: Location permission is foreground-only ("while using the app") unless a named feature truly needs background location; any background use is disclosed and separately consented [Part 722]
- Check: The app reads the clipboard only in response to an explicit paste action — never on launch, focus, or backgrounding [Part 722]
- Check: Health-hub consent is granular per data type: allowing one type (e.g. heart rate) never silently imports others (weight, body fat) the user did not approve [Part 722]
- Check: Share, publish and preview links are private by default — "anyone with the link" is never the preselected access setting, choosing it carries a warning that a link is a public copy (links travel by forwarding and link scanners, and apps published on their own hostname are enumerable through passive-DNS indexes), and a link exposes only what the owner chose to share. Test it: publish or share with the default untouched, then open the link signed out — it must refuse (Claroc's GhostShares study: Grok Build preselected "anyone with the link", and 35,578 of 37,571 published apps opened for anyone, SpaceXSI's own internal material among them) [Part 725]
- Check: Every form that collects a name or email carries its own consent line at the point of collection — a plain line saying what the details will be used for, linking to the privacy policy, and any marketing sign-up on the form is a separate box the visitor ticks themselves, unticked by default; a form with no consent line, or a pre-ticked marketing box, is a finding [Part 763]
- Note: Location is ON by default, explained benefit-first: at the beginning, the app tells the user why it needs location and what benefit it gives, makes clear the benefits don't come without it, then requests the permission [Part 156]
- Note : Health-platform writes carry only what the write is for (the session and its vitals) — no app-internal scores or derived metrics are written to the health store [Part 258]
