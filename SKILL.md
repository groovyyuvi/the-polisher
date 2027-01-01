---
name: polisher
description: Run The Polisher — a 1000+ check pre-launch audit of an app or website across 18 departments (security, privacy, payments, app stores, AI safety, design, launch), using the checklist and free tools in this repo. Use when the user asks to polish, audit, harden, or pre-launch-check their app or site, or says "run the Polisher".
---

# The Polisher

Follow [RUN.md](RUN.md) in this folder, exactly and in order. The target is the user's project, not this folder (unless they ask to audit The Polisher itself).

The short version: open the ledger, run the engines, tell the user the plan, install the free tools (asking first only if they did not say "run everything"), judge every check (with `scripts/run_all.py` where a command-line agent exists), then build the summary and the report pair. Do not skip the ledger, do not load the templates early, and do not auto-fix anything.
