# RUN.md — how an AI agent runs The Polisher

You were asked to audit an app or website (the **target**). Follow these steps in order. `<polisher>` is the folder this file is in. The **owner** is the person who asked for the run.

**The one rule: every check ends with a verdict or a stated reason.** `scripts/ledger.py` holds the list. You do not keep count in your head.

"Run everything" means every applicable check and every installed tool, all the way to the end, without stopping to ask. It is also the owner's yes to installing the free tools (Step 2). It is never a yes to fixes, paid tools, or sending code to another service.

If no target is named, ask which project to audit. If you cannot run scripts, say so before starting: completion cannot be enforced, and the report must say that.

## Step 0 — Use the latest rules

If `<polisher>` is a git clone with no local changes, run `git -C <polisher> pull --ff-only` and re-read this file. If that fails, carry on and say the rules may be old.

## If they ask what this is or what it can do

Answer with this, briefly, then wait:

> The Polisher checks an app before launch: over a thousand checks covering security, privacy, payments, app store rules, accessibility, design and launch. It reports problems and does not change your code.
>
> - **Quick:** a simple model checks everything. Least usage. Good for a first look or a re-check.
> - **Full (recommended):** the same, then a stronger model takes a second look at problems and doubtful calls.
> - **Deep:** the stronger model checks everything. Best judgment, much more usage. For right before a launch.
> - **Running app:** add its address to also check screens, speed and accessibility. Needs a browser.
>
> It is long: expect an hour or more. It saves as it goes, so it can be stopped and resumed. On a subscription it counts against your usage limits; on an API key it costs money. After the first batch I can give you a better estimate for your code.

## Choosing how to run

Four groups of checks. `ledger.py plan` gives the counts for this project.

| Group | What it is | Model |
|---|---|---|
| `tier1` | Simple checks: store rules, legal pages, email, speed, launch, accessibility | cheap |
| `tier2` | Skill checks: security, privacy, payments, AI safety, code | stronger |
| `design` | How it looks and feels. Better with the running app | stronger |
| `optional` | Design ideas. Suggestions only | cheap |

- "Run everything": all four, with the models above. Do not ask.
- "Run tier 1" (or tier 2, design, optional): only that group (`--only tier1`). The summary says what was not run.
- Nothing chosen: show the table once and take one answer.
- You can only change models if your host lets you. If not, run in the same order and say which model ran.

**Installs are just a step, not a question,** when the owner asked for a run that needs them. Say it in one line: "Installing these free tools, which lets me prove N more checks", and go on. Some checks need the running app in a browser. Paid tools are a separate, later choice: name what each would add, and say nobody is sponsored and The Polisher earns nothing from them.

## When the owner says "continue"

1. Pull the latest rules (Step 0).
2. `ledger.py init <target>` with no `--has`: it keeps the earlier verdicts and choices.
3. `ledger.py reopen <target> --needs model,other` to clear excuses that are no longer accepted.
4. `ledger.py status <target>`, then keep judging from Step 3 until nothing chosen is left. If the earlier groups are finished, take the next one.

## Step 0 — Use the latest rules

If `<polisher>` is a git clone with no local changes, run `git -C <polisher> pull --ff-only` and re-read this file. If that fails, carry on and say the rules may be old.

## If they ask what this is or what it can do

Answer with this, briefly, then wait:

> The Polisher checks an app before launch: over a thousand checks covering security, privacy, payments, app store rules, accessibility, design and launch. It reports problems and does not change your code.
>
> - **Quick:** a simple model checks everything. Least usage. Good for a first look or a re-check.
> - **Full (recommended):** the same, then a stronger model takes a second look at problems and doubtful calls.
> - **Deep:** the stronger model checks everything. Best judgment, much more usage. For right before a launch.
> - **Running app:** add its address to also check screens, speed and accessibility. Needs a browser.
>
> It is long: expect an hour or more. It saves as it goes, so it can be stopped and resumed. On a subscription it counts against your usage limits; on an API key it costs money. After the first batch I can give you a better estimate for your code.

## Choosing how to run

If the owner said "run everything" (or similar), use **full** and do not ask. Otherwise show this once and take one answer:

| Choice | What happens | Cost |
|---|---|---|
| Quick | Tier 1: a small model judges every check | lowest |
| Full (default) | Tier 1, then a strong model takes a second look at the fails and the doubtful ones | medium |
| Deep | A strong model judges everything | highest |
| Add the live app | Opens it in a browser for the visual, speed and accessibility checks | extra, and needs a browser |

On a cloud machine the free tools have to be installed each time, which adds some minutes. Paid tools are a separate, later choice: name what each would add, and say plainly that nobody is sponsored and The Polisher earns nothing from them.

## Step 1 — Detect the stack and open the ledger

Read `package.json`, `app.json`, `ios/`, `android/`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `supabase/`, `*.tf` and the code, without asking. Set each flag that is true: `has_payments`, `kids_audience`, `has_email`, `uses_ai`, `ios`, `android`. When unsure, set the flag: a wrong flag costs some time, a missing one silently drops a department.

```bash
python3 <polisher>/scripts/ledger.py init <target> --has has_payments,ios
python3 <polisher>/scripts/run_engines.py <target>      # add --url <address> if there is one
python3 <polisher>/scripts/ledger.py plan <target>
```

Also note:
- **The target:** repo, branch, commit, date captured, and whether it matches the live build, lags it, or is unknown.
- **Owner decisions:** if the target has a decisions file or design rulings, read it now. A written decision beats the check it conflicts with; name the decision in the verdict.
- **Earlier runs:** if `.polisher/` already holds results, every earlier fail is answered again: still failing, fixed, wrong, or not seen. A finding the owner rejected with a reason stays rejected unless that code changed.

**Get the app running.** Visual, speed and accessibility checks need it. Use its public address if it has one (look in the README, the config, and the repo name). Otherwise build and serve it locally, in a scratch copy if installing its dependencies would change the project. Then record it: `ledger.py app <target> --url <address>`. Only after a real attempt fails: `ledger.py app <target> --failed "what you tried and the error"`. A check that can be judged by reading code is never waiting for a URL.

## Step 2 — Tell the owner the plan, install, go

In plain words, short:

1. **What will run:** departments and number of checks. What is skipped and why.
2. **What cannot run yet:** from `plan`, every missing tool with its install line and what it proves. Also anything needing a live URL, a device, a dashboard login, or a decision.
3. **Cost:** the number of batches. A full run is long and uses a lot. No full run has been timed, so say that, and give a real projection after the first few batches with `ledger.py status`.

**Installing.** If the owner said "run everything" or chose a group, do not ask: install the missing free tools that `plan` lists, then run `run_engines.py` again, with the install folder on `PATH`, and continue. Otherwise ask once, and install nothing without a yes.

Automatic installs have limits:
- Only command-line tools marked `default` in `TOOLS-MANIFEST.json`, from the upstream named there.
- Into a temporary folder or virtual environment outside the project. No `sudo`, and no change to the project's files or dependencies.
- Never agent skills, plugins, `opt-in` or `owner-call` tools, paid tools, or anything needing a login.

A tool that will not install under these limits stays not run, with the reason. Do not stop for it.

## Step 3 — Judge every check

**If a command-line agent is installed (`claude`, `codex`, `gemini`, `agy`, or any command that reads a prompt on stdin, via `--agent`), use the runner.** It keeps the loop itself, so nothing depends on you remembering to continue:

```bash
python3 <polisher>/scripts/run_all.py <target> --mode full --has <flags>
# with the running app: add --url <address> --browser  (lets the agent run commands)
# other agents: add --agent codex|gemini|agy --small <model> --strong <model>
```

Run it in the background if it may outlast your command time limit, and run the same command again if it is interrupted. When it finishes, go to Step 5.

**Otherwise judge the batches yourself, and do not end your turn while `batch` still prints checks.** No progress summary is a stopping point. If you can start sub-agents, give each one a department.


```bash
python3 <polisher>/scripts/ledger.py batch <target>             # prints up to 40 checks; add --only tier1 to stay in a group
python3 <polisher>/scripts/ledger.py record <target> batch.jsonl
```

Repeat until `batch` says there is nothing left. Write one JSON line per check into a file under `.polisher/`:

```json
{"id":"D01-1a2b3c","status":"pass","evidence":"api/auth.ts:41 checks the session before reading"}
{"id":"D01-4d5e6f","status":"fail","evidence":"lib/db.ts:12 service key shipped to client","means":"anyone can read every user's data","fix":"move the call server-side","time":"an hour","severity":"critical","kind":"artifact"}
{"id":"D01-7a8b9c","status":"unverified","needs":"url","reason":"rate limit can only be proven against a running server"}
{"id":"D03-aaaaaa","status":"na","reason":"no subscriptions, one-time purchase only"}
{"id":"D09-bbbbbb","status":"suggestion","evidence":"totals do not animate; an option, not a fault"}
```

- `needs` is one of `install`, `url`, `device`, `dashboard`, `decision`. There is no "needs a deeper review": you are the reviewer. If a check is hard, judge it and add `"second_opinion": true`. It builds the next-steps list, so pick the true one.
- `kind` is `artifact` (proven from a file: keys, config, policy text) or `behaviour` (what the app does when running, read from code only, tagged "code-read, not live-tested").
- `severity`: critical (data, money or accounts exposed) · high (legal, security hole, core function broken) · medium (degraded function, trust gap) · low (polish).
- Evidence is specific to that check: a file and line, or what you searched and did not find. Never one sentence pasted across a batch.
- A check you did not actually look at is not a pass. "I ran out of room" is not a verdict: leave it not done.
- Start each batch by looking at the code it is about. Read the engine output in `.polisher/engine-output/` for tagged checks.

If you run a tool yourself that `run_engines.py` did not, save its output under `.polisher/` with any secrets removed, then count it: `ledger.py ran <target> "<tool name>" .polisher/<file>`.

"Unverified" means something outside your reach blocks the proof. Code you have not read yet is not blocked: leave it not done and read it in a later batch.

The ledger rejects incomplete or copied verdicts. Fix the rejected lines and record again.

**Report progress after each department** in one line. If your context fills, nothing is lost: the ledger is the checkpoint, and `batch` continues where it stopped.

**Models, if you can start sub-agents and the owner is fine with the cost:** a cheap model for presence and pattern checks, a mid model for judgment, the strongest only for disputed verdicts and a final spot-check by a different model from the one that judged. Otherwise do it all yourself and say which model ran.

## Step 4 — Stopping early

Keep going. If something really stops you (usage limit, context, a blocker), say it:

```bash
python3 <polisher>/scripts/ledger.py summary <target> --stopped "hit the usage limit after department 8"
```

The first line of your reply then says the run is not finished, why, what is left, and that "continue" resumes it.

## Step 5 — Build the summary

```bash
python3 <polisher>/scripts/ledger.py summary <target>
```

It refuses while checks have no verdict. Its numbers are the report's numbers. It also writes `.polisher/all-checks.html`, which lists every check with its verdict and reason. Deliver that file with the report pair, attached or sent to the owner, not only as a path on your machine.

## Step 6 — The report

Only now load `templates/builder-report.md` (it holds all the report rules) and `templates/visual-report.html`. Produce the pair in `.polisher/`: the builder file for the AI or coder, and the visual report for the person.

Then run `ledger.py check-report <target> <the visual report .html>` and fix any mismatch before sending it.

The message that hands them over is short:

1. **What ran:** X of Y checks, pass, fail, unverified, tools used, which model. Finished or not, and why.
2. **What it caught:** the worst few, one line each: problem, what it means, time to fix.
3. **What did not run and what unlocks it:** grouped by need, biggest first: what to install or provide, how many checks it opens, what it could catch, how long. Say "unknown" when you don't know the time.
4. **The single best next step,** and where the two files are.

Plain words. No check numbers or tool jargon without saying what it is.

## Standing rules

- **Report, never auto-fix.** Fixes happen only when the owner asks.
- **Free first.** A paid tool is offered only after every free option has run or been offered, with its price.
- **Gate:** a new outside tool or skill passes the scan in `ENGINES.md` before its first run.
- **Design ideas are suggestions.** Never applied because the owner said "run everything". Mockups only when asked.
- **The owner's live test wins.** A behaviour finding the owner disproves becomes a pass, noted.
- **"Do more"** means take the next unlock on your own, after saying what it will cost, then update the same report.
- **Recheck after fixes:** re-judge only the earlier fails, from fresh evidence, never from a commit message. Open with "N fixed, N still failing, N new".
- **Never commit `.polisher/`.**
