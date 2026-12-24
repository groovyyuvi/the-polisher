---
dept: 6
name: Content and trust
applies_when: [always]
checks: 39
---

# Dept 6 — Content and trust

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

### Engines to run
- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: Verify every number, formula, and decision carries its full story: what it is, why it exists, how it was reached, and what it changes [Part 79]
- Check: Verify every entry passes the cold-reader test: the question in plain words first, then the decision, then what it means in practice, with no naked codes leading [Part 15]
- Check: Verify tapping any estimate opens a receipt showing how it was made: contributing evidence with shares, dates, and the conversion route [Part 111]
- Check: Verify every import claim is shown visually with its evidence and the user can pick their own cutoff date instead of accepting the detected one [Part 131]
- Check: Verify gaps are named and never invented, and every filled gap carries its method and confidence as data [Parts 108, 133]
- Check: Verify strength estimates wear an honesty range computed from named ingredients, never a bare point number [Part 72]
- Check: Verify a lagging gap is flagged in the moment with its reason and never as a silent drag discovered a year later [Part 146]
- Check: Verify an AI second pass reviews every AI-derived grouping before it ships, with a short reason per item, and disagreements feed a human override queue [Part 88]
- Check: Verify quest XP is shown upfront on every quest card with transparent pricing [Part 137]
- Check: Verify every quest is completable and checkable from logged data alone, with no honor-system claims [Part 137]
- Check: Verify custom entries never feed global data automatically; a person reviews them first, and 1,000 people doing a movement triggers an ASAP human review, not auto-entry [Part 159]
- Check: Every font, image, music track and open-source component is licensed or owned — an image pulled from a search is not licensed, some open-source licences force you to open-source your whole app, and fonts, scripts, and stylesheets are self-hosted so visitor IPs are not sent to Google or any third-party CDN [Parts 371, 373, 432, 454] 
- Check: Domain name and app name and icon are checked against trademark registers before launch — no one else's brand in the domain — and the App Store and Google Play are searched for a similar app with a similar name; if one exists, choose a new name before launch [Parts 371, 373, 602]
- Check: No live trademark clashes with the app's name in USPTO, WIPO, EUIPO, or your home trademark office, and the closest live look-alike mark (a same-name mark in an adjacent class) stays the named watch item [Part 341]
- Check: The chatbot must not invent policies or prices it cannot honor [Part 371]
- Check: Only factual fields are extracted from other apps — names, equipment and category data are facts; descriptions are eyes-only reference and the app's are written by us; plans and videos are never copied [Parts 249, 250, 251]
- Check: Reworded descriptions carry full detail, never summarized — every cue, position, and instruction preserved [Part 252]
- Check: No bulk screenshots of another app's demo visuals are extracted to feed the app's image pipeline — one screenshot only when a movement's form is genuinely unclear from text [Part 252]
- Check: MIT-licensed reference text may be carried verbatim with its notice kept; AGPL reference text is facts-only and its descriptions are rewritten in the app's own words, never pasted [Part 254]
- Check: No scraping of a paid app's full content library — gap analysis on names the user spots is the legal version of the ask [Part 249]
- Check: A clone evidence trail is kept from day one — design docs, design-token spec, dates on the living docs — so a takedown artifact writes itself [Part 322]
- Check: No fake testimonials or reviews, including AI-generated ones — only real reviews from real users, and the whole site is reviewed because AI builders insert placeholder testimonials that go unnoticed [Part 431]
- Check: Marketing never runs fake accounts — no AI influencer farm, no bought followers, no bot accounts posting about the app; every account that posts about the app is a real person or the labelled brand account, and any AI-generated marketing content is labelled as AI [Part 603] 
- Check: The page leads with proof, not product — three concrete guarantees, each with a number, under the hero [Parts 386, 393]
- Check: The offer is named up front — the first screen of the site and of the store listing states what the product is and what the user gets before any story, feature list, or proof; a visitor can say what is being sold from the hero alone [Part 677] 
- Check: One goal per screen, one action, with proof with numbers about users next to the action [Parts 387, 393]
- Check: Ad formats are stolen as shapes, never copied as ads — the format is the shape (a Trustpilot review, a tier list, an iPhone note) and the words, product and claims are the app's own [Parts 428, 434, 435, 451]
- Check: No unsupported claims anywhere — every superlative, percentage and "#1" on the site, in the store listing and in the app carries its evidence; a claim with no proof behind it comes out. Test it: read the listing and the site as a stranger and flag every superlative and number; each one needs its source or it goes — badges and seals are claims too: a trust badge, award ribbon, or "as featured in" mark with no real award, feature, or programme behind it comes out with the claim; and when a number comes from a study, the study's conditions travel with it — how many people, who they were, how long it ran, and what else they were taking; a result quoted without its conditions counts as an unsupported claim [Parts 568, 677, 690] 
- Check: Any revenue or download figure quoted from a third-party estimator (Sensor Tower, Appeeky, or similar) is carried with its range and its "estimate, not store-reported" label, never as a single-point fact — the reel's "~$2.5M/month" headline came off a card whose own range was $765K–$6.6M, and quoting the headline alone overstates certainty by design [Part 701] 
- Check: No vanity metrics ship as proof — a number shown to persuade (users, downloads, followers, views) must be one the product actually acts on and can back; a big number that measures nothing the user gains is replaced by the specific outcome it stands for, or cut [Part 677] 
- Note : the app's equivalent of trust is proof, not promises — the feed, the shared sessions, the reviews; show the proof before asking for anything [Parts 386, 387]
- Check: Every surface where users post or message carries report and block: a user can report any item and block any user, and a blocked user cannot message, follow, or appear to the blocker. Test it: block a test account; it vanishes from the blocker's feeds, inbox and follower lists, and its messages never arrive; a block is enforced bidirectionally on the server across indirect surfaces too (shared pods, leaderboards, search, mentions, shared streaks, invites, notifications), not only feeds and DMs; and report counts alone never auto-ban or permanently remove — reporter deduplication routes coordinated mass reports to human review with at most a temporary visibility hold; preventive per-user rate limits and spam heuristics run on posts, comments, and messages, not only reactive report/block [Part 715]
- Check: The Guideline 1.2 bundle is complete for any app with user content: a way to filter objectionable material before it posts, the report path, blocking, published contact information, and reports acted on within 24 hours — all five, because Apple rejects on this guideline by number [Part 715]
- Check: The moderation runbook names the illegal-content escalations before the first case arrives: child-safety material goes to NCMEC, credible threats go to police, and the evidence is preserved before anything is deleted. Test it: the runbook exists, names both routes, and a moderator can find it in under a minute [Part 715]
- Check: Social features open with stranger-safe defaults: messages and comments from accounts the user does not follow land in a filtered folder, not the main inbox, until the user chooses otherwise [Part 715]
- Check: Reserved official/system handles (`admin`, `support`, `official`, brand names) are blocked at registration, and referral/invite rewards enforce server-side anti-self-referral checks (same device / payment method) [Part 721]
- Check: Uploaded images are hashed and checked against known CSAM/illegal-content databases before they are stored or served, with a documented escalation path on a match [Part 722]
- Check: Uploaded images — profile photos, post and message attachments, any image a user supplies — are screened by an automated explicit-content (NSFW) detector BEFORE the image becomes visible to any other user; a flagged image is rejected or held for human review, never displayed first and moderated later, and the same screening covers re-uploads and edited or cropped versions of an image. Test it: upload a known explicit test image as a profile photo and as a post attachment — it must never appear to a second account. LATENT where the app takes no user image uploads [Part 765]
- Check: No reward, unlock, or benefit is offered for a store review or rating of any star level, and review prompts never condition anything on the rating given [Part 722]
- Check: User reports are triaged within a documented SLA, every moderation action is logged, the reporter is told the outcome, and users can appeal a removal [Part 722]
