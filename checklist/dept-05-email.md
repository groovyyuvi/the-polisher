---
dept: 5
name: Email
applies_when: [has_email]
checks: 7
---

# Dept 5 — Email

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

### Engines to run
- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: Every marketing email carries a postal address and an unsubscribe link that works; every marketing send carries RFC 8058 List-Unsubscribe and List-Unsubscribe-Post: List-Unsubscribe=One-Click headers with the opt-out completing signed-out in one click, and hard-bounce and spam-complaint webhooks automatically write the address to a permanent suppression list that future sends skip; unsubscribing is by category (marketing vs product/security notices), not all-or-nothing [Parts 371, 454] 
- Check: Email-sending endpoints (resend, verification, password reset, GDPR requests) are rate-limited, because that is the endpoint an attacker spams; transactional sends are idempotent per user and event, so a retried webhook or queue replay never sends the same verification, reset, or receipt email twice [Part 380]
- Check: Transactional mail (password resets, verification) and marketing mail go out from separate sending setups/subdomains — a marketing send never shares the transactional sender's reputation. Test it: compare the sending subdomain on a password-reset email vs a marketing email; the same setup is a finding; each sending subdomain carries its own SPF, DKIM and DMARC records — authenticating the main domain does not authenticate a subdomain sender. Test it: look up the DNS records on each sending subdomain itself; a subdomain with no records of its own is a finding [Parts 591, 693] 
- Check: A new-feature email goes only to users who have not used that feature yet — keep a per-user used-it flag; users who already tried it never get that email [Part 457] 
- Check: Verify re-engagement does not depend on the sign-in email — 2 in 3 Apple sign-ins hide the real email behind a relay address (e.g. ...@privaterelay.appleid.com); Apple forwards it until the user turns it off, so launch and re-engagement mail needs in-app / push, not email [Part 538] 
- Check: A welcome email goes out on signup — it confirms the account is in, gives ONE first action (the same first action the app itself opens with), and nothing else; no feature tour, no second ask. Test it: sign up with a fresh address; the email must arrive, and the one action in it must match the app's first screen [Part 631] 
- Check: Transactional emails (verification, reset, receipts) render correctly in the major mail clients and stay fully usable with images blocked — links and buttons readable and tappable [Part 722]
