---
dept: 13
name: Legal and compliance
applies_when: [always]
checks: 27
---

# Dept 13 — Legal and compliance

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

### Engines to run
- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: Verify content from any third-party source is used only within its licence — a source that is not openly licensed may inform structure, taxonomy and cross-checks only, and is never copied wholesale [Part 132]
- Check: Verify provenance, source plus license per entry, stays in the data even though it is never surfaced as a decision topic [Part 133]
- Check: Verify leaderboards segment only where the product's fairness genuinely requires it, and a user is shown their position only on boards that apply to them [Part 134]
- Check: Verify onboarding asks only the personal attributes the product genuinely needs, each shown with a one-line reason for asking, and a prefer-not-to-say path still lets the person use the product fully [Part 147]
- Check: A DMCA agent is registered (costs $6), plus a takedown page, a report button, and a repeat-infringer policy — registering the agent is a human step at copyright.gov, code cannot file it [Parts 371, 454] 
- Check: A data processing agreement is signed with every service that handles user data for you (analytics, auth, payments, AI providers, hosting) — the agreement says what they may do with the data, that they delete it when you say so, and that they keep it secure, and with no agreement, no personal data goes through that service [Part 432]
- Check: For every use of user data, the lawful basis is named — consent, contract, legitimate interest, or legal obligation, because consent is only one of the six, and if you cannot name the basis, do not do the processing [Part 432]
- Check: Terms of service exist, in plain words, and are written for this app and this business — search the text; any other company's or product's name left in is a finding — and the Terms ban copying, scraping and bulk extraction of the product and its content in plain words [Parts 432, 763]
- Check: A privacy policy exists, linked from the app and the site, in plain words [Part 432]
- Check: The privacy policy is audited claim by claim against the live product — every data type the policy says is collected is actually asked for and stored, every visibility/sharing claim is true of what the API actually returns, and anything the app collects that the policy never mentions is a finding. Test it: build the policy's claim list, then walk signup, settings and the raw API responses against it; any claim the product doesn't honour, in either direction, is a finding [Part 1028]
- Check: The laws where your users are are checked, not just where you are — that is how you check whether GDPR applies [Part 432]
- Check: The app's EU AI Act duties are named and met if it serves users in the EU with AI features [Part 597] 
- Check: If you pay a developer, IP ownership is put in writing first [Part 432]
- Check: The licences of every dependency are checked [Part 432]
- Check: Before launch, run the six-trap legal audit on the repo (Claude Code, from the repo root) and report PASS or FAIL with exact file and line for each — age gate, font hosting, session replay, email compliance, renewal terms, user uploads; fix the five code can fix, do the one human step (DMCA agent registration) by hand [Part 454] 
- Check: The app shows a plain non-medical fitness and injury-risk disclaimer before training or plan guidance, and signup captures affirmative acceptance storing which exact version of the Terms and Privacy Policy each user accepted, with a timestamp [Part 721]
- Check: Wherever the product names or references a third party it is not affiliated with — a league, brand, platform, person or organisation used descriptively (fan content, comparisons, 'works with' claims) — a visible disclaimer states the product is independent and unofficial, is not affiliated with, endorsed or sponsored by that party, and that the names and trademarks remain their owners' property. Test it: open every surface that names such a third party (in-app, site, store listing); the disclaimer is present and names the parties it covers; a named third party with no disclaimer is a finding. LATENT where the product references no third party that way [Part 769]
- Check: EU Digital Services Act trader details are submitted and show as verified in App Store Connect and Google Play Console before any monetized build is distributed in the EU [Part 721]
- Check: Direct web checkout calculates, collects, and remits VAT/sales tax per buyer jurisdiction (or sells through a Merchant of Record) and issues compliant, itemised tax receipts [Part 721]
- Check: International data transfers are covered by an adequacy decision or standard contractual clauses for every processor and region, and the transfer basis is disclosed in the privacy policy [Part 722]
- Check: The Terms name the governing law, venue, and dispute-resolution route [Part 722]
- Check: Health and fitness features and marketing claims are reviewed against medical-device regulation before launch, so nothing the app says or does crosses into regulated medical advice or measurement [Part 722]
- Check: A record of processing activities (ROPA) exists covering every personal-data use, and is current [Part 722]
- Check: A rights inventory exists for every third-party brand, logo, image, and asset that ships inside the app or appears on the site or store listing — 'Trusted by' rows named explicitly as permission items — each entry names the owner and the licence or permission covering its use; the trademark checks cover the app's own name and icon, not other people's branding inside it (Jared Hall's FansLineup stalled when clubs declined to license their branding after Apple rejected the app) [Part 724]
- Check: A copyright notice stands on the site (footer) and in the shipped code (license/notice file and bundle header where the stack supports it), naming the owner and the year — the notice costs nothing and is the first exhibit in any takedown. Test it: open the site footer and the shipped bundle; the notice is present and current [Part 738]
- Check: Someone watches for clones after launch: the app stores and the web are checked on a schedule for the product's name, icon, screenshots and distinctive content, and a found copycat has a ready path — the evidence trail (Part 322), the registered DMCA agent and the store's IP complaint form — that a named owner works within days, not whenever it is noticed. Test it: name the owner, the schedule and the last check's date; 'we would notice' is a finding [Part 758]
- Check: The site shows the business's legal details where a visitor can find them (footer or legal page): company name and legal form, where it is registered, its registered number and registered office address, and its VAT number where VAT-registered; a trading name alone, or details that belong to a different entity, is a finding [Part 763]
- Note: this prompt is a checklist, not legal advice — laws differ by state and country; talk to a lawyer before launch if you handle minors, payments, or user uploads at scale [Part 454]
- Note: the "getting sued" lists in Parts 371, 427, 431 and 432 are covered by the checks in Security, Privacy and data, Payments and subscriptions, and Content and trust above — no separate legal checks beyond these [Parts 371, 427, 431, 432]
- Note (placement): Part 493's permission-screen checks are filed in dept 14 (App Store, iOS) per the draft's (d) placement (the source draft's app-store, iOS section) — even though the same draft's (e) section flags them as "legal & compliance department" material. Placement conflict flagged, not silently resolved [Part 493]
- Note (placement): Part 509's accessibility-statement checks are filed in dept 8 (Accessibility) per the draft's placement (the source draft's accessibility section) — this department is the secondary home [Part 509]
