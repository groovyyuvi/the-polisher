---
name: polisher
description: Run The Polisher — a 1000+ check pre-launch audit of an app or website across 18 departments (security, privacy, payments, app stores, AI safety, design, launch), using the checklist and free tools in this repo. Use when the user asks to polish, audit, harden, or pre-launch-check their app or site, or says "run the Polisher".
---

# The Polisher

Follow [RUN.md](RUN.md) in this repo, exactly and in order. It is the whole run procedure: detect the target's stack, preflight the engines in `TOOLS-MANIFEST.json`, run them via `scripts/run_engines.py`, audit one department per pass with checkpoint files, and render the report pair from `templates/` only at the end.

Do not improvise a different flow, do not load the templates early, and do not auto-fix anything — a run reports; fixes land as branches for a human to review.
