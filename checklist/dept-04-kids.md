---
dept: 4
name: Kids
applies_when: [kids_audience]
checks: 7
---

# Dept 4 — Kids

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

### Engines to run
- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: If a kid under 13 could use the app, treat it like they do — no tracking, no ads, a real parent check [Part 373]
- Check: A child's data is never stored without verified parental consent; revoking parental consent freezes the child's account and deletes or freezes its data until consent is re-established [Part 373]
- Check: Signup collects a date of birth or age confirmation and blocks users under 13 — verify the live Kids-section wording states the signup block, not parental consent only (live wording check still open); the DOB field starts blank with no pre-filled adult default and the screen never states the minimum age; an under-age rejection locks re-attempts on that device/session instead of allowing an immediate retry with a fake older year; and the threshold is the local digital-consent age (up to 16 in EEA member states), not a hardcoded 13; the gate also runs on Apple/Google/SSO first-time account creation — there is no SSO path that creates an account before age is confirmed [Part 454] 
- Check: Age and date-of-birth inputs reject impossible values — a negative age, an age over 120, and a birthday in the future are refused at the field with a plain message, never saved; the under-13 block runs on the validated value, not the raw input. Test it: enter -5 as the age and pick a birthday next year; both must be refused [Part 637] 
- Check: Accounts aged 13–17 (or under the local digital-consent age, up to 16 in the EEA) default to a private profile, no stranger direct messages, and location tracking OFF, whatever the adult defaults are; StoreKit deferred “Ask to Buy” / Play pending purchases show a pending state and grant the entitlement automatically when the parent approves later [Part 721]
- Check: Third-party analytics, attribution, and advertising SDKs do not initialise or transmit device identifiers until the user has passed the age gate [Part 721]
- Check: Date of birth cannot be freely edited after signup — changes need verification or an audit trail — while legitimate birthday transitions advance age brackets automatically [Part 721]
