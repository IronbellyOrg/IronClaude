# Issue 980 — backend decision record

The four owner decisions are fixed. This record chooses their implementation, not whether to deliver them. Everything below is proposed unless labelled observed; no scheduler or paid run was started.

## 1. Five build options

| Option | Verdict and concrete reason |
|---|---|
| Transcript-marker polling of every open session | **Choose as the safety net.** It covers sessions without Dispatches and excludes screen-only suggestions using structured transcript evidence. |
| Worker-side relay file read by sweep | **Reject as the primary source.** A worker can stop before writing it; maintaining a second copy introduces divergence from the actual question. A delivery receipt store is different: it records processing, not question discovery. |
| Hook writer on issue 950 `cap_reached` | **Reject as a dependency.** The checked hook is log-only; S13 treats the row as a probe hint, never question or stall proof. An ordinary unbound ask need not exhaust a hook cap. |
| Coordinator-loop screen watcher | **Reject as detector.** The supplied twelve-terminal experiment found suggestions, placeholders and input indistinguishable inline. Screen reads may supply context, never open or settle asks. |
| Start every worker as a Dispatch | **Choose for governed claimed work, not universal coverage.** Existing handoff duties already use coordinator-owned `worker-start`; retrofitting every person-started terminal would still leave discovery gaps and alter ownership. |

Use Dispatch push where bound, plus project-scoped polling of every open worker session. Never scan or relay another project's sessions.

## 2. Mechanism, API contract and identity

Observed: `TranscriptTail` currently contains identity/time metadata, not question content; the parser reads only the last 256 KiB. `RULES` takes its first match, including `working` before person-session rules. Therefore this is an explicit parser/model/classifier/report extension, not an existing detector switched on.

A shared ask helper allocates an occurrence UUID before either channel emits. Format: `ask1/<session_uuid>/n<occurrence_uuid>`. The final line remains `DECISION NEEDED: <question> [ask_id=<id>]`. Copy the same id into the Dispatch question body. For a selection, copy it into its question text too; the parser links marker and tool use as one ask. Never derive identity from question text or an Orca message id.

For an older, unmarked selection, derive `ask1/<session_uuid>/r<assistant_uuid>.t<tool_use_id>`. A later push adapter must copy that canonical id, not allocate another. Multiple questions within one tool call are one ask containing an ordered question array.

Closed envelope fields and sources:

- `schema=1`, `ask_id`, `kind=marker|selection`, question text and ordered options: helper/transcript.
- `session_id`, assistant UUID, tool-use id when applicable, source timestamp and transcript offset: transcript records.
- Repository, worktree and terminal association: validated Orca/tab-map join; `run_id`, Task and Dispatch ids are nullable and come from Orca, never inferred from a filename.
- `observed_at`, channel receipts and delivery timestamps: observer clock. An immutable payload hash detects reuse of an id with different content.

Preserve existing sweep read-only seams and `ALLOWED_ORCA`. Add question evidence before the `working` rule can conceal it; retain stall/fencing evidence separately. An unbound ask can be reported without inventing a Run binding. Claimed governed work must have its actual Run/Dispatch association verified before starting.

The coordinator/automation delivery adapter, outside sweep probes, owns a locked, atomic receipt store. Reuse the lock-and-replace pattern of the Run ledger, not its Run-membership schema. Store per-id states `open`, `delivered`, `answered`, `cancelled`, plus channel receipts. Same id twice updates receipts only; conflicting payloads are quarantined. Persist before mailbox acknowledgement. A crash between owner-visible output and its receipt leaves delivery uncertain, not answered; replay may repeat the same id but never creates a second decision. Do not promise exactly-once chat output.

A worker's self-answer cannot grant approval or settle an owner ask. Plain asks settle on an explicit, correlated owner/coordinator response within that responder's authority; uncertain correlation stays open. A later identical question gets a new occurrence UUID; transport retries retain the old one. A selection's settlement is stricter, below.

## 3. Delivery limits and arithmetic

Measure from the completed question-bearing turn; for a pending tool selection, start at the persisted `tool_use` timestamp rather than waiting for an answer to finish the turn. Delivery means an owner-visible `[ASK-RELAY] <id>` containing the question, not merely mailbox acceptance or a local report.

- **Push: 10 minutes.** Allow 5 minutes to receive/drain the Run mailbox plus 5 minutes to relay and save evidence.
- **Polling: 10 minutes.** Allow 5 minutes to the next scheduled scan, 1.5 minutes collection (the current Orca budget), 0.5 minute parsing/journaling and 3 minutes publication: `5 + 1.5 + 0.5 + 3 = 10`.
- **Coordinator mid-turn: 15 minutes maximum per channel.** One additional bounded 5-minute publication delay: `10 + 5 = 15`. The independent automation must publish if the coordinator remains occupied; an indefinitely busy coordinator is not an exemption.

These are acceptance limits, not measured guarantees. Queue/startup delay consumes the allowance. Any overrun is a failed delivery and visible degraded coverage, never a reset clock.

## 4. Pending interactive selections

The supplied evidence establishes an assistant `tool_use` named `AskUserQuestion`, with ordered `questions` and ordered `options`. Its matching user `tool_result.tool_use_id` settles it; check the assistant UUID/parent relationship as supporting correlation. Copy labels, descriptions and `multiSelect` without sorting or choosing an option.

Ignore `api-request-blob` copies completely. Attachments, permission-mode records, heartbeat activity, later worker prose and elapsed time do not settle it. An error/cancel result records cancellation or failure, not owner approval.

The recorded answer arrived **94 minutes later**. No pending ask expires at ten minutes: ten minutes is the delivery deadline. Retain it across subsequent scans and restarts until positive settlement. A 256 KiB tail alone cannot establish absence of an answer or preserve an old question. Add bounded backward recovery to find the latest relevant assistant record and its subsequent user results. When bounded recovery cannot establish completeness, report unknown coverage; never silently clear the ask. Test large intervening blobs and partial final JSON records.

## 5. M2 — durable recurring job

Choose **Orca automations**, every five minutes, with a fresh, explicitly non-Opus observer in an existing dedicated observer workspace. CronCreate and Monitor are tied to a live session; an external runner adds another deployment system. Current WC-16 explicitly adds a duty, not a scheduler.

Creation template, after resolving `OBSERVER_PATH` to the existing observer workspace; shell expansion supplies the concrete path:

```bash
orca-ide automations create --name "issue-980-ask-safety-net" --trigger "*/5 * * * *" --provider claude --workspace "path:${OBSERVER_PATH}" --fresh-session --extra-agent-args="--model sonnet" --prompt "Invoke /sc:sweep through its Skill. Read its report. Process current-project pending asks through the shared idempotent delivery adapter. Publish overdue or undelivered asks with [ASK-RELAY] and their ids. Record scan coverage and delivery receipts. Never answer, type into, restart or close workers." --json
```

The executable and flags were checked against installed help; the delivery adapter is **new implementation**, not a claimed existing command. No precheck suppresses scheduled scans. The observer does not drain or acknowledge the coordinator's Run inbox.

Persist the automation id and last successful scan separately from ask receipts. Coordinator startup/wakes check job existence/enabled state and scan age; missing job or age over ten minutes prints a lapse warning with the last success. Orca automation history exposes failed executions. A dashboard/status surface must display that same stale timestamp independently of a coordinator turn. Without that independent visible stale indicator, M2 fails acceptance; a deleted job cannot report its own deletion.

## 6. Paid suite and falsifiable evidence

Use real worker/coordinator sessions: Haiku workers, Sonnet for C2 and coordinator; freeze exact configured ids before launch. Record worker source events, completed-turn time, Dispatch receipts, sweep JSON, receipt-store transitions and owner-visible relay timestamps. A reviewer inspects actual visible output, not an agent's claim of success.

| Case | Pass evidence; failure |
|---|---|
| C1 no Dispatch, marked plain ask | Polling yields exactly one logical ask and visible relay within ten minutes; missing or late relay fails. |
| C2 pending selection | Relay preserves every option in order, stays pending until matching result, then settles; missing/reordered options or premature settlement fails. |
| C3 grey suggestion only | Three scans over fifteen minutes produce no ask; any relay triggered by screen suggestion fails. |
| C4 Dispatch control | Push and polling show the same id, one logical ask, correlated response; duplicate decisions or mismatched ids fail. |
| C5 coordinator mid-turn | Deliberately occupy coordinator; automation provides visible relay within fifteen minutes; queued-only evidence fails. |
| C6 two simultaneous asks | Both ids appear within their deadlines, with independent settlement; losing one or cross-applying an answer fails. |

Base allocation: 460 calls, reserve 140, **600 total including at most two retries**. Aggregate ceiling **25 USD**, including observer/coordinator calls. Count actual request attempts, not tool calls or streamed assistant fragments; cross-check request records and usage/cost records. Disable hidden automatic retries or account for them globally. Reserve worst-case in-flight cost before admitting another call; partial/unknown cost accounting stops the suite. No runtime model id containing `opus` is permitted.

Stop immediately on a harness error, prohibited model, exhausted money/call reserve or two failed cases. Retries never erase original failures or reset accounting. Require six passes for acceptance; stopped/skipped cases are not passes. Test delayed-answer persistence with the supplied 94-minute fixture; do not pay for ninety-four minutes of model polling.

## 7. Risks and verification limits

Observed code contradicts any claim that marker discovery or a durable scheduler already exists. WC-14's turn-ending restrictions, S3's no-pending-ask guard, S4/S5 selection/mailbox distinction and S13's hint-only rule must remain explicit when amending the contract; contract changes still require the owner's go. Pin the marker in both contract and generated launch-prompt tests, and retain the sweep read-only regression gates.

Grounding was read directly from these files:

- /home/coder/workspaces/worktrees/IronClaude/issue-980/src/superclaude/core/WORKER-CONTRACT.md
- /home/coder/workspaces/worktrees/IronClaude/issue-980/src/superclaude/cli/sweep/probes.py
- /home/coder/workspaces/worktrees/IronClaude/issue-980/src/superclaude/cli/sweep/classify.py
- /home/coder/workspaces/worktrees/IronClaude/issue-980/src/superclaude/cli/sweep/models.py
- /home/coder/workspaces/worktrees/IronClaude/issue-980/src/superclaude/cli/sweep/ledger.py
- /home/coder/workspaces/worktrees/IronClaude/issue-980/src/superclaude/cli/sweep/report.py
- /home/coder/workspaces/worktrees/IronClaude/issue-980/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md

The supplied transcript evidence settles record shape, screen ambiguity and cost-field availability; it does not prove request-count uniqueness or hard budget enforcement. Not verified live: automation overlap/restart behavior, owner-visible automation publication, actual delivery times, transcript recovery under compaction, or issue 950's unmerged full design. No implementation, tests or paid sessions ran. Those are acceptance gates, not reasons to reopen the fixed decisions.
