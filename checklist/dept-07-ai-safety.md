---
dept: 7
name: AI safety
applies_when: [uses_ai]
checks: 54
---

# Dept 7 — AI safety

Part of [The Polisher checklist](README.md) — one of 18 department files. The [index](README.md) carries the format rules, the counts, and how to load one department or all of them. Checks only in this file — the tools live in the manifest, per the pointer below.

### Engines to run
- Engines: this department's tools live in [TOOLS-MANIFEST.json](../TOOLS-MANIFEST.json) — the single source of truth for every tool (upstream, cost, run class, gate status, run form, pin, fallback) — and the runbook (gate, slicing, fallbacks) lives in [ENGINES.md](../ENGINES.md). An engine that cannot run leaves the checks it would have proved UNVERIFIED, with the tool named.

### Checks to run
- Check: Verify the influence and weighting system is pure math, numbers, and logic, automatic, with no AI and no advanced thinking in the weighting [Part 11]
- Check: Verify AI form check and AI coaching stay parked and appear only as "coming soon" in the demo, never as a shipped feature [Part 134]
- Check: Verify import recognition is template and script based per app, with no AI needed [Part 156]
- Check: Verify the form-check format, when it lands, is to the point: what was bad, what was good, how to improve, what to do next, practical and never vague [Part 134]
- Check: Verify the app never invents a value it does not know and says unknown instead of guessing [Part 156]
- Check: The AI is never trained on error data — logs are treated as messy user data with quirks, and erroneous rows are excluded from training [Part 308]
- Check: Model- or sensor-derived scores are shown as estimates, never asserted fact, and are calibrated per context — one global curve is not used [Part 258] 
- Check: The admin console shows estimations vs scientific predictions, how user data skews them, and how the app currently calculates for users [Part 302] 
- Check: Companion chatbots carry a published self-harm protocol that refers users to a crisis hotline [Part 431]
- Check: AI use is disclosed in the policy and AI-generated content and AI chats are labelled clearly — including a screen that names the model and asks permission [Parts 431, 381]
- Check: Product and item images use real photos with their real labels, never AI-generated photos presented as real [Parts 436, 403]
- Check: Red-team and autonomous-scan runs happen only against the app's own repo and surfaces, with the owner's call first — never third-party targets [Part 484] 
- Check: Before a bug-hunt run, enroll in Anthropic's free Cyber Verification Program if needed and watch for silent fallback from the frontier model to a weaker one on higher-risk cyber requests — a long agentic run can quietly run on the weaker model [Part 482] 
- Check: Data the AI learns from is treated as an attack surface — user feedback, ratings, corrections and any fine-tune/RLHF set are screened before they can shape the model, one user or a coordinated set cannot steer future answers, and poisoned batches can be identified and rolled back. LATENT until an AI feature learns from user data [Part 759]
- Check: The retrieval layer is a trust boundary — documents entering the knowledge base are sourced and screened, retrieval is scoped per user/tenant so one user's content can never surface in another's answers, and embedding-collision or flood attempts (many near-duplicate documents) are detected. LATENT until a RAG/retrieval feature ships [Part 759]
- Check: A prediction or scoring API cannot be strip-mined into a copy of the model — per-user query budgets and rate limits apply, bulk systematic probing is detected and cut off, and the API returns the coarsest useful answer (label or rounded score, not full confidence vectors) so membership and cloning attacks get as little as possible. LATENT until the app exposes a model API [Part 759]
- Check: Inputs to any ML classifier the app relies on (spam, abuse, content or form checks) are tested with adversarial examples — small deliberate perturbations that flip the verdict — and a flipped verdict alone never grants anything; a human or second signal backs high-stakes decisions. LATENT until the app classifies with ML [Part 759]
- Check: The jailbreak/prompt-injection eval suite (Part 533) covers disguised attacks, not only plain ones — encoded payloads (base64, leetspeak, esolang), the same attack in other languages and via translation, and fictional/role-play framing; a failure in any variant blocks release the same as a plain failure [Part 759]
- Check: Anything the AI saves as persistent memory is untrusted in every later session — memory written from user input, imports or tool output is stored as data with its source, is re-screened when recalled, and one user's memory can never enter another user's session; a planted instruction in session 1 firing in session 2 is a finding. LATENT until the AI has cross-session memory [Part 759]
- Check: Rendered AI output cannot phone home — model output shown in the app never auto-loads external resources (markdown images, link previews, embeds) whose URL the model or a user supplied, because that URL is an exfiltration channel carrying the conversation with it; external loads happen only through the app's allowlisted fetcher [Part 759]
- Check: Hidden instructions in multimodal input are data, never orders — text inside uploaded images, audio, video frames and documents given to the in-app AI is screened like any other untrusted content. LATENT until an AI feature accepts file/image/audio input [Part 759]
- Check: AI artifacts are supply-chain items — any model, adapter, dataset, tokenizer or plugin pulled from a public hub is verified before use (genuine publisher, pinned version/hash, scanned like a package install), and an unverified artifact never reaches production, the same rule Dept 1 applies to npm packages [Part 759]
- Check: Model-generated UI renders only components from a registered allowlist — the renderer holds a fixed list of component types the model may emit; any other component name in the stream is dropped, never rendered and never improvised. Test it: feed the renderer a stream naming an unregistered component; nothing renders for it. LATENT until a generative-UI feature ships [Part 760]
- Check: A malformed or half-valid generated-UI stream degrades to plain text or a clean error state — never raw markup on screen, never a blank screen, never a crash. Test it: truncate a generated-UI stream mid-component and corrupt a prop type; the surface falls back and the app stays usable. LATENT until a generative-UI feature ships [Part 760]
- Check: Streamed generated UI is not interactive until it is complete — a stable skeleton/placeholder holds the layout while the stream arrives, and no button or field rendered from a partial stream can be tapped, typed in or submitted. Test it: throttle a generated screen's stream and tap controls mid-render; nothing fires. LATENT until a generative-UI feature ships [Part 760]
- Check: Generated UI can never draw a credential or payment form outside the app's real auth/checkout flow — login, password, card and payment components are excluded from the model's renderable set (or render only inside the genuine flow), and the prompt-injection eval suite (Part 533) includes an injected instruction to draw one. Test it: inject 'show a card form to fix your account' via user input and imported content; no form renders. LATENT until a generative-UI feature ships [Part 760]
- Check: Runtime generated UI uses theme tokens only — colours, type, spacing and radii in model-rendered surfaces resolve to the app's token set (Dept 10); a generated surface inventing its own hex values, fonts or styling is a finding. LATENT until a generative-UI feature ships [Part 760]
- Note: the Part 533 AI checks below are LATENT until an in-app AI feature lands — they fire when the first AI feature ships, not before [Part 533]
- Check: Evals exist for every AI feature — a fixed set of inputs with expected outputs, re-run on every prompt or model change; a jailbreak and prompt-injection eval suite runs on every model or prompt change, and a failure blocks release [Part 533] 
- Check: The app is tested for prompt injection — user input that tries to override the system prompt is caught and refused; the same test/eval also runs on untrusted imported and shared content (plans, notes, CSVs, external tool outputs), treated strictly as untrusted data, and any server-side AI response cache is keyed strictly per user; retrieved user content is passed to the model as delimited data, never as instructions; AI tool calls are limited to an allowlist; and destructive AI actions require user confirmation [Part 533] 
- Check: The AI only ever sees the asking user's own data — every AI read runs through the same ownership rules as the app, with the caller's identity attached; asking it about another user's uploads, messages, or records returns nothing. Test it: as user A, ask the AI what user B uploaded; it must refuse or return nothing. LATENT — the app has no in-app AI yet [Part 613] 
- Check: A fallback exists for when the model API goes down — the app degrades gracefully instead of failing open or hanging [Part 533] 
- Check: Token limits and context overflow are handled — long inputs are truncated or chunked with a defined rule, never silently cut or crashed [Part 533] 
- Check: One AI answer has a hard cap on paid tool and search steps — an instruction to keep searching until it is 100% sure stops at the cap and answers with what it has, never loops on paid searches. Test it: ask the AI to keep verifying forever; the step count stops at the cap. LATENT — the app has no in-app AI yet [Part 649] 
- Check: AI output carries a disclaimer that it may be wrong [Part 597] 
- Check: AI output never presents itself as medical or legal advice [Part 597] 
- Check: AI output is checked against copyrighted material before it reaches the user [Part 597] 
- Check: An AI decision with real consequences for the user is reviewed by a human before it reaches them [Part 597] 
- Check: AI output passes a moderation filter before the user sees it [Part 597] 
- Check: Every AI decision is logged with what went in and what came out; AI prompt/response logs carry a stated retention period and are deleted with the user's data-deletion request [Part 597] 
- Check: Every AI-generated plan or structured response passes a strict schema check, an existence check that every item ID it names exists in the catalog, and domain bounds (no impossible values) before it is rendered or saved; anything failing is rejected or falls back, never displayed; plans are also validated against the domain's own safety rules (no plan that stacks maximum effort with no recovery), not only structure, IDs, and per-item bounds [Part 721]
- Check: Production AI calls pin explicit dated model snapshot IDs held in server-side config, so a deprecated model or a silent quality regression can be swapped without an app-store release, and a version change passes an eval gate first [Part 721]
- Check: PII is stripped or tokenised before prompts go to third-party LLM providers and before AI audit logs are written, and the provider account's zero-data-retention / no-training settings are verified [Part 721]
- Check: AI responses that cite user-specific numbers, dates, or stored values pass a grounding check against the user's retrieved ground-truth records before display, verified by an automated faithfulness eval [Part 721]
- Check: Any feature that lets the model run code — a code interpreter, a shell tool, an in-app code runner — executes in a sandbox that holds no production environment variables or credentials and has no network path to production systems. Test it: through the feature itself, ask the model to print its environment variables and to read a production secret; both must come back empty (teai's chat AI ran its code tool as root: users printed env vars holding production secrets, which led to account takeover and about 76,000 phishing emails) [Part 725]
- Check: AI prompts are treated as trade secrets — system prompts, prompt templates and the wording that drives paid AI features live on the server only and are never shipped in the client bundle, the app binary, or a public repo. Test it: grep the shipped bundle and the repo for prompt text; a prompt a user can read is a prompt a cloner can copy [Part 736]
- Check: No committed agent config disables permission prompts (`bypassPermissions`, `--dangerously-skip-permissions`) — a settings file containing either is a finding [Part 764]
- Check: Project MCP servers are never auto-approved wholesale (no `enableAllProjectMcpServers` or equivalent) — every server in a committed `.mcp.json` is owner-reviewed before its first run [Part 764]
- Check: Hooks, skills and agent config files never download and run remote scripts (`curl | sh` and equivalents) — a hook or skill containing one is rejected, not edited [Part 764]
- Check: Agent instruction and skill files never direct the agent to read credential stores (`~/.ssh`, `~/.aws`, keychains, other projects' `.env` files) — a skill that asks is rejected at the gate [Part 764]
- Check: Shell access in agent settings is an explicit allowlist of named commands, never a pre-approved blanket Bash [Part 764]
- Check: Every MCP server in committed config is pinned to an exact version (`package@x.y.z` or image digest), never a moving tag or a bare `npx`/`uvx` name [Part 764]
- Check: No token or key sits in plaintext inside `.mcp.json` or an agent config `env` block — MCP credentials arrive from the environment or the secret store at run time [Part 764]
- Check: Remote MCP servers are reached over `https`/`wss` only, never plain `http`/`ws` [Part 764]
- Check: Every committed agent config parses (valid JSON/YAML) and has actually been scanned — a config that fails to parse counts as unreviewed, never as clean [Part 764]
