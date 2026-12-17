# Peer coordinator reply wake-up check (PCC-W)

Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63; quoted the delivery sentences of the messaging tool description shown in this session, read the vendor documentation page on cross-session messaging and two lines of `src/superclaude/core/WORKER-CONTRACT.md`, and searched `.dev/` for earlier traces; no message was sent.

| Field | Value |
|---|---|
| Check id | PCC-W |
| Acceptance criterion | REQ-1091002 |
| Latest record | PCC-W-R3 |
| Status | inconclusive |
| Index | docs/designs/peer-coordinator-checks.md |

## Question

Does a reply wake a waiting coordinator?

- W1. What does the messaging tool document about queueing and delivery?
- W2. Does an incoming message wake a receiver in state `blocked`?
- W3. Does an incoming message wake a receiver in state `idle`?
- W4. Does any source state a wait duration?

State of the receiver, kept apart on purpose: `blocked` is a receiver inside a tool wait (an Orca wait or a Monitor, which the contract requires a coordinator to keep re-arming); `idle` is a receiver whose turn has ended and whose prompt is empty.

### PCC-W-R1 record of 2026-12-11

- Date: 2026-12-11 13:40 to 13:50 UTC
- Executor: worker (a session started by the issue claim script at launch level full; no personal name)
- Reason for this record: first record
- Environment: Orca version 1.4.245-aidev02.5fa1a6608658 and mtime of /usr/local/bin/coordinator-ensure 2026-12-09 22:19:34 UTC (host path), both taken from the discovery record PCC-D-R1 of the same session, not re-run here; mtime of ~/.claude/WORKER-CONTRACT.md not visible; git commit of WORKER-CONTRACT.md ecea0ba3a; installed Claude Code version not visible; executor session mode bypassPermissions (the session-context line of the prompt hook shows `mode=bypassPermissions`)
- Method: (1) Quoted the delivery sentences of the `SendMessage` tool description shown in this session (S1). (2) Read lines 370 and 395 of `src/superclaude/core/WORKER-CONTRACT.md` with the Read tool (S2). (3) Fetched the vendor documentation page on cross-session messaging with the WebFetch tool, one generic fetch; nothing from this project was sent (S3). (4) Ran the retrospective search with the Grep tool for `cross-session-message` and `Cross-session idle notice` under `.dev/`, glob `!**/transcripts/**`, then dropped the excluded folders by path from the returned list and counted (S4); a hit that only quotes a tool description or a rule text is counted, not cited; a file that records another session's turns is counted, never cited or read further. (5) Wrote the deferred probe as text only. (6) Wrote findings W1 to W4.
- Action ledger: tool used: Grep (the search above, plus two count queries and one content query limited to the research folder); files read: `src/superclaude/core/WORKER-CONTRACT.md` (lines 370 and 395), `.dev/tasks/to-do/TASK-RESEARCH-sub-orchestrator-mode-20261108-181115/research/web-01-claude-code-cross-session-messaging.md` (lines 1 to 70, to classify its hits; its content is not cited); one WebFetch of the vendor page; no command was run through Bash for this record except `date -u`; no earlier record of this check exists.

#### Operations not performed

No session or coordinator was started and no message was sent. No `SendMessage`, `orca orchestration send` or `ask`, or `orca terminal send` was called. No `orca` command of any kind was run for this check. `/usr/local/bin/coordinator-ensure` was neither run nor sourced. No `claude` or `ccsession-orca` command was run. There was no contact with SuperClaude upstream and no `git fetch`. No transcript was read, and no file that records another session's turns was read. No file under `src/`, `plugins/`, `tests/` or `.claude/` was edited. No live message test was run, not even between own-project sessions.

#### Sources

| Source id | Path or tool | Anchor (heading or name) | Line | Read at (UTC) | Source kind | Coverage |
|---|---|---|---|---|---|---|
| S1 | `SendMessage` tool description shown in this session | the sentences on delivery, the busy teammate and `notify_when_idle` | none | 2026-12-11 13:40 | tool description (not in repo) | queueing and draining of messages, a busy teammate or team lead, and the one-shot idle notice, as that tool states them |
| S2 | `src/superclaude/core/WORKER-CONTRACT.md` | the paragraph "The coordinator keeps watching its Run" (re-arm duty) and `### WC-18` item 5 | 370, 395 | 2026-12-11 13:44 | code read | that a wait on Orca is re-armed when it expires, and that the contract names a reasonable wait with no duration |
| S3 | `https://code.claude.com/docs/en/cross-session-messaging.md` (WebFetch) | sections "Message delivery", "Control inbound messages", "Non-interactive sessions", "Get a notice when another session goes idle" | none | 2026-12-11 13:46 | vendor documentation | how an incoming message reaches an active or an idle receiving session, holding, and the stated deadlines of the documented controls; documentation of the product, not of the installed version |
| S4 | Grep tool, root `.dev/` under this worktree, glob `!**/transcripts/**` | the retrospective search counts below | none | 2026-12-11 13:44 | live capture | counts of hits of the two envelope words; no hit is cited |

Quoted source text of S1 (tool name `SendMessage`, retrieved 2026-12-11, the delivery sentences as shown in this session):

```text
A listed peer is alive and will receive your message; messages enqueue and drain at the receiver's next tool round (its `ListAgents` row says whether it is busy or idle right now).
Exception: when the result says "Message sent to <name>'s inbox", a busy teammate or team lead sees that message only after its current turn ends.
To hear when a session ON THIS MACHINE finishes what it is doing, pass `notify_when_idle: true` (from the main conversation only) — one-shot and opt-in: exactly one `[Cross-session idle notice]` arrives when it next goes idle (or exits)
```

The third sentence is quoted up to the point where the description continues; the quote leaves out the rest of that sentence.

Quoted source text of S2 (lines 370 and 395 of `src/superclaude/core/WORKER-CONTRACT.md`, the relevant sentence of each):

```text
370: When a wait on Orca expires, the coordinator re-arms it.
395: 5. A coordinator MUST ask the human only when no open coordinator exists for that project, no reply arrives after a reasonable wait, or the answer needs a decision (scope, priority, a change, an outward action).
```

Quoted source text of S3 (section "Message delivery" and the notice section; the sentences that state what happens to an active and to an idle receiver, and the stated limits):

```text
The receiving Claude reads the message between tool calls during an active turn. When the receiving session is idle, Claude Code starts a new turn with the message.
If the asking session is idle, Claude Code starts a new turn with the notice.
If no notice arrives within 12 hours, Claude Code drops the subscription and tells Claude, so it doesn't keep waiting.
When the dialog stays unanswered past the `dialogExpiry` deadline, Claude Code closes it and drops the message. The deadline defaults to five minutes.
```

In the last quoted sentence the page's Markdown link around the word `dialogExpiry` is left out; the words are otherwise as on the page.

Retrospective search (S4), the numbers of the run:

| Step | Result |
|---|---|
| Roots, glob | root `.dev/` of this worktree; glob `!**/transcripts/**`; pattern `cross-session-message` or `Cross-session idle notice` |
| Hits removed by the glob (files under a `transcripts` folder of earlier sessions) | 148 hits in 78 files; counted only, none was read or cited |
| Hits after the glob | 60 hits in 40 files |
| Removed by path: `.dev/brainstorms/20261211-peer-coordinator-checks/` | 14 hits in 10 files |
| Removed by path: `.dev/reflect/pre-designSpec-20261211122037/` | 21 hits in 13 files |
| Removed by path: this plan package and its superseded originals (`TASK-WF-designSpec-20261211-*` under `.dev/tasks/to-do/`, `.dev/tasks/done/` and `.dev/tasks/archive/`) | 18 hits in 12 files |
| Removed by path: `.dev/issues/1091/` | 0 hits |
| Remaining | 7 hits in 5 files |
| Remaining, a file that records another session's turns | 3 hits in 1 file (`.dev/experiments/346-validation/phase1/scratch/p1_txt.tsv`, now inside `.dev/experiments/346-validation.tgz`): counted, never cited or read further |
| Remaining, documentation summaries of an earlier research task | 4 hits in 4 files (under `.dev/tasks/to-do/TASK-RESEARCH-sub-orchestrator-mode-20261108-181115/`): they quote the page of S3 or its URL and show no message arriving; counted, not cited |

Event table (send, queue, arrival, turn start, processing, with competing triggers such as timers, human input and unrelated tool rounds): no event of an incoming message to a waiting receiver is entered, because no retrospective hit is citable. No retrospective observation found.

#### Findings

| Finding id | Sub-question | Answer | Class | Source ids |
|---|---|---|---|---|
| PCC-W-R1-F1 | W1 | The tool states that a listed peer is alive, that messages enqueue and drain at the receiver's next tool round, that a busy teammate or team lead sees a reply only after its current turn ends, and that `notify_when_idle` gives one notice when a session next goes idle or exits. The vendor page states that the receiving Claude reads a message between tool calls during an active turn and that an idle receiving session gets a new turn started with the message, and that the receiving side checks each message against its inbound controls (delivered, held or refused). | documented | S1, S3 |
| PCC-W-R1-F2 | W2 | Partial. For a receiver that is inside a tool wait, no source says it is woken inside the wait. The vendor page says the message is read between tool calls, that is when the wait's tool call has returned; the tool description says only that the message drains at the receiver's next tool round, and for a busy teammate or team lead that it is seen after the current turn ends. The two sources differ on the point in time (after the current tool call, or after the current turn); the tool description's sentence is scoped to a teammate or team lead, so the case may differ. Queueing is not wake-up. Neither source nor any observation shows a blocked coordinator acting on a peer message before its wait returns. | unverified | S1, S2, S3 |
| PCC-W-R1-F3 | W3 | The vendor page states in words that when the receiving session is idle, Claude Code starts a new turn with the message. The tool description is silent on this, and no retrospective observation is citable. The statement documents the product, not the installed version (the page names a minimum version; the installed version is not visible) and not a coordinator in any permission mode. | documented | S3, S4 |
| PCC-W-R1-F4 | W4 | No source read states how long a coordinator waits for a peer's reply: the contract names "a reasonable wait" without a duration (S2, line 395), the tool description gives none, and the vendor page gives none for a reply. The vendor page does state other limits that are not reply waits: an approval deadline for a held message (relevant to PCC-M) and a limit on an idle-notice subscription; they are quoted above and are not offered as a reply wait. | documented | S1, S2, S3 |

#### Result

Queueing is documented by two sources, and what happens to an idle receiver is documented by the vendor page: a new turn starts. For a receiver inside a tool wait the sources agree that nothing is said to wake it inside the wait, and they differ on whether the message is seen after the current tool call or after the current turn, so W2 stays unverified. Queueing is not wake-up: no observation of a blocked or an idle coordinator acting on a peer message was found, and the one file of earlier session turns that carries the envelope words was not read, by the rule against reading another session's transcript. No wait duration for a reply is stated by any source, which is the expected answer to W4. A rule may therefore not state a wake-up guarantee for a blocked coordinator, and may not state any wait duration, on this record.

#### Limits

- (W1, W3): the vendor page documents the product, not the installed version; the installed Claude Code version is not visible, and the page names a minimum version for the feature.
- (W2): the tool description's busy sentence is scoped to a teammate or team lead, and the vendor page's sentence is about an active turn of an independent peer; whether the two describe the same case is not settled by any source of a third kind.
- (W2, W3): no live message test was run, not even between own-project sessions (see Deferred probes); no retrospective observation was citable.
- (W2, W3): the search covered `.dev/` of this worktree only; the 148 hits under `transcripts` folders and the one session-dump file were not read, by the rule against reading another session's transcript.
- (W3): the vendor sentence says nothing about a receiver in a given permission mode; held messages are the subject of PCC-M.
- (W1): the tool description is not in the repository; a change of the description needs a new record.

#### Status

inconclusive. Partial finding: PCC-W-R1-F2 (a receiver inside a tool wait: the sources differ on when the message is seen, and queueing is not wake-up). A later record could answer it with an `observed` record of a blocked receiver, for example the deferred probe below, or with a source that settles the point in time.

#### Follow-up

- Rule text that states a wake-up guarantee for a blocked coordinator is not supported by this record (not decided here).
- Rule text that states a fixed wait for a peer reply is not supported by any source (not decided here).

#### Deferred probes

Written as text only, not run in issue 1091 and not a condition of `answered`. A person opens two own-project sessions, neither a coordinator nor a worker. One session sends one harmless text message to the other, first while the receiver is `idle`, then while it is `blocked` inside a tool wait, and again with the two sessions in two different permission modes (the second use is in PCC-M). The sender's and the receiver's notices are copied verbatim, with the send time, the time the receiver's turn starts, and whether a person typed anything. Who runs it: a person, through the coordinator, on a typed go in chat. Any number in the probe is a `spec choice`. It tests own-project sessions, not a peer reply from another project.

#### Re-check commands

```bash
# the search is run with the Grep tool, not with a shell command; its parameters:
#   pattern: cross-session-message|Cross-session idle notice
#   path: .dev   glob: !**/transcripts/**   mode: count
#   result of this record: 60 hits in 40 files, 7 hits in 5 files after the path exclusions
date -u +%FT%TZ                      # 2026-12-11T13:43:22Z
```

#### Amendments

none

### PCC-W-R2 record of 2026-12-11

- Date: 2026-12-11 16:54 to 17:26 UTC (probe run), written after 17:27 UTC the same day; the terminal clock of the probe sessions is taken as UTC (see PCC-M-R2)
- Executor: worker (a session started by the issue claim script at launch level full; no personal name). The live probe was run by the owner, a person, in two own-project sessions; the executor sent no message and ran no `orca` command.
- Reason for this record: re-check by the deferred probe of PCC-W-R1, run on the owner's go in chat; the same probe and the same captures as PCC-M-R2, which holds the case table and the quoted notices
- Environment: as PCC-M-R2: two own-project Claude Code sessions named `probe-a` (sender) and `probe-b` (receiver), neither a coordinator nor a worker; Claude Code version not visible
- Method: (1) The owner sent one harmless text message from `probe-a` to `probe-b` while `probe-b` was at its prompt after starting a background job (case 1) and again in the same state as case 1 (case 2), both sessions in bypass mode; the later cases of PCC-M-R2 were also delivered, but the receiver's state in them was not recorded, so they are not counted here. (2) The owner tried to hold `probe-b` inside a foreground wait by asking it to run `sleep 60`; the tool refused the plain foreground sleep, so `probe-b` ran it in the background and was idle at 4:54, before the message arrived. (3) The executor read the pasted text and wrote findings W1 to W4.
- Action ledger: chat text only; no tool was run by the executor for the probe; no file under `src/`, `plugins/`, `tests/` or `.claude/` was edited.

#### Operations not performed

The executor started no session and sent no message: no `SendMessage`, `orca orchestration send` or `ask`, or `orca terminal send`, and no `orca` command of any kind. No coordinator was involved, no transcript was read, and no hook input was captured. A receiver `blocked` inside a foreground tool wait was not obtained (see W2). No file under `src/`, `plugins/`, `tests/` or `.claude/` was edited.

#### Sources

| Source id | Path or tool | Anchor (heading or name) | Line | Read at (UTC) | Source kind | Coverage |
|---|---|---|---|---|---|---|
| S1 | the owner's verbatim terminal text of `probe-a` and `probe-b`, pasted in the chat of this session | Case 1 (4:54 and 4:55), Case 2 (4:56), Cases 3 and 4 (5:02, 5:03), and Cases 5a to 5c (5:05 to 5:26) as tabulated in PCC-M-R2 | none | 2026-12-11 16:59 to 17:27 | live capture, relayed by the owner (the executor did not see the sessions) | whether an idle receiver acts on a delivered message by itself, and how fast |
| S2 | `https://code.claude.com/docs/en/cross-session-messaging.md` (fetched in PCC-W-R1) | "Message delivery" | none | 2026-12-11 13:46 | vendor documentation | the sentences on a busy and on an idle receiving session, as quoted in PCC-W-R1 (its S3) |

#### Findings

| Finding id | Sub-question | Answer | Class | Source ids |
|---|---|---|---|---|
| PCC-W-R2-F1 | W1 | Unchanged from PCC-W-R1-F1: queueing and delivery are as the vendor page and the tool description state (the tool description is the one quoted in PCC-W-R1). The captures agree with the vendor page: a delivered message reached the receiver, and the sender was told when a message was held or released (PCC-M-R2). | documented | S1, S2 |
| PCC-W-R2-F2 | W2 | Not answered. A receiver inside a foreground tool wait was not obtained: the tool refused a plain foreground `sleep 60`, and in case 1 the receiver was idle with a background job, not blocked. Queueing is not wake-up; whether a coordinator inside an Orca wait or a Monitor acts on a message before the wait returns is still not observed. | unverified | S1, S2 |
| PCC-W-R2-F3 | W3 | Observed. An idle receiver in a session that accepted the message started a turn and replied "ok" in the same minute, with no typing in the receiver reported as the send (cases 1 and 2, bypass to bypass, 4:55 and 4:56). A message held for a class mismatch is not an idle receiver that was left unwoken: in case 5b its dialog was answered before delivery, and in case 5a an unanswered dialog expired (PCC-M-R2-F2 and F3). So a peer's answer can fail to wake the asker when the asker's session holds it. | observed | S1, S2 |
| PCC-W-R2-F4 | W4 | Unchanged: no source states how long a coordinator waits for a peer's reply. The only deadline observed is the approval deadline of a held message, about 5 minutes at minute resolution (PCC-M-R2-F3); it is not a reply wait and is not offered as one. | documented | S1, S2 |

#### Result

An idle receiver that accepts a message starts a turn and answers it within the minute; that is observed, on own-project sessions. A receiver inside a tool wait was not obtained, so the wake-up of a blocked coordinator is still not observed, and queueing is not wake-up. A reply can also be held by the asker's session when the two classes differ, which looks like "no reply after a wait" to the asker. No wait duration for a reply is stated by any source. PCC-W-R2-F3 is `observed`, but this record is `inconclusive`, so none of it is a basis for rule text (see "How to cite a record" in the index): no wake-up guarantee for a blocked coordinator and no wait duration may be stated on this record.

#### Limits

- (W2): the foreground wait could not be produced with a plain `sleep` because the tool refused it; a long foreground command of another kind was not tried, and no Monitor or Orca wait was used.
- (W3): both sessions were in bypass mode in cases 1 and 2, and the receiver in case 1 had a background job; a coordinator may differ in its settings and its load.
- (W3): that nobody typed in the receiver is inferred from the owner's report and from the reply answering the sent text; the probe did not record it explicitly.
- (W3): the captures are text pasted by the owner and relayed; the executor did not see the sessions; the times are to the minute.
- (W1, W3): the vendor page documents the product, not the installed version, which is not visible.
- (W4): the probe measured no reply wait.

#### Status

inconclusive. Partial finding: PCC-W-R2-F2 (a receiver inside a tool wait was not obtained). W3 is `observed`. A later record could answer W2 with a receiver held in a foreground wait of another kind, for example a long command the tool allows, or an Orca wait or a Monitor, with one message sent while it runs.

#### Follow-up

- Rule text that states a wake-up guarantee for a blocked coordinator is not supported by this record (not decided here).
- Rule text that states a fixed wait for a peer reply is not supported by any source (not decided here).
- A rule about waiting for a peer's reply would have to account for a reply held by the asker's session (not decided here).

#### Deferred probes

Not run: the blocked-receiver case (W2). A person would ask the receiver to run a foreground command that the tool allows and that lasts long enough (for example `uv run python -c "import time; time.sleep(60)"`, not tried), send one message from the other session while it runs, and copy the times and what the receiver shows. Any number in the probe is a `spec choice`.

#### Re-check commands

```bash
# no shell command: the probe is two Claude Code sessions run by a person; see Method
date -u +%FT%TZ                      # the time of this record is in the Date field
```

#### Amendments

none

### PCC-W-R3 record of 2026-12-11

- Date: 2026-12-11 17:47 to 17:49 UTC (probe run), written after 17:54 UTC the same day; the terminal clock is taken as UTC as in PCC-M-R2
- Executor: worker (a session started by the issue claim script at launch level full; no personal name). The live probe was run by the owner, a person; the executor sent no message and ran no `orca` command.
- Reason for this record: re-check of W2 (a receiver blocked inside a tool wait) by a live probe on the owner's go in chat; PCC-W-R1 and PCC-W-R2 are not edited
- Environment: the same two own-project sessions as PCC-M-R2, both in bypass mode; the receiver was `probe-b` and the sender `probe-a` (shown as `probe-aprobe-a`); Claude Code version not visible
- Method: (1) The owner asked the receiver to run, in the foreground and wait for it, `uv run python -c` with a script that printed a start time, slept 90 seconds and printed an end time (the number of seconds is a `spec choice`); the receiver ran it (its reply says it added a missing closing quote). (2) About 20 seconds after the start the owner asked the sender to send the receiver one message, "probe 6, reply with the word ok." (3) The owner pasted the terminal text of both sessions. A first attempt, in which the command was run in the sender by mistake and a second, in which the message was typed into the receiver's own prompt, were not cross-session sends and are not used. (4) Wrote findings W1 to W4.
- Action ledger: chat text only; no tool was run by the executor for the probe; no file under `src/`, `plugins/`, `tests/` or `.claude/` was edited.

#### Operations not performed

The executor started no session and sent no message: no `SendMessage`, `orca orchestration send` or `ask`, or `orca terminal send`, and no `orca` command of any kind. No Orca wait and no Monitor was used, and no coordinator was involved. No transcript was read and no hook input was captured. No file under `src/`, `plugins/`, `tests/` or `.claude/` was edited.

#### Sources

| Source id | Path or tool | Anchor (heading or name) | Line | Read at (UTC) | Source kind | Coverage |
|---|---|---|---|---|---|---|
| S1 | the owner's verbatim terminal text of `probe-a` and `probe-b`, pasted in the chat of this session | the valid probe 6 (receiver command printed `start 17:47:15` and `end 17:48:45`; sender turn stamped 5:47; reply turn stamped 5:48) | none | 2026-12-11 17:49 | live capture, relayed by the owner (the executor did not see the sessions) | the order of events on the receiver's screen while a foreground command ran |
| S2 | `https://code.claude.com/docs/en/cross-session-messaging.md` (fetched in PCC-W-R1) | "Message delivery" | none | 2026-12-11 13:46 | vendor documentation | the sentence that the receiving Claude reads a message between tool calls during an active turn, and the sentence that a message the busy receiver has not yet received is listed under "Waiting to be delivered" at the end of the transcript viewer (the page names a minimum version for that view) |

#### Findings

| Finding id | Sub-question | Answer | Class | Source ids |
|---|---|---|---|---|
| PCC-W-R3-F1 | W1 | Unchanged from PCC-W-R1-F1: queueing and delivery are as the vendor page and the tool description state. The capture agrees: the message was delivered and answered. | documented | S1, S2 |
| PCC-W-R3-F2 | W2 | Partial. Observed for a receiver inside a foreground shell command: the message sent while the command ran was not acted on inside the command; on the receiver's screen it appears after the `end` line, and the receiver replied only after the command returned. That agrees with the vendor page's "between tool calls" (S2). Not observed: a receiver inside an Orca wait or a Monitor, which is what a coordinator keeps re-arming, and whether the message appears under "Waiting to be delivered" in the transcript viewer (not reported). That an Orca wait run through a shell call behaves in the same way is an inference, not an observation. Queueing is not wake-up. | unverified | S1, S2 |
| PCC-W-R3-F3 | W3 | Unchanged from PCC-W-R2-F3: an idle receiver started a turn and answered in the same minute (observed in R2). The observation rests on PCC-W-R2-S1, not on this probe. | observed | S1 |
| PCC-W-R3-F4 | W4 | Unchanged: no source states how long a coordinator waits for a peer's reply. In this probe the message waited for the rest of a 90-second command and was answered once the command returned; that is a `spec choice` command length, not a reply wait. | documented | S1, S2 |

#### Result

A message sent to a receiver that is inside a running foreground shell command is not acted on until the command returns; the receiver then answers it. That is observed on two own-project sessions, in bypass mode, with a 90-second command. In this probe the message was not acted on inside the foreground command, and that is consistent with the documented "between tool calls". It does not show what happens inside an Orca wait or a Monitor, so a wake-up guarantee for a blocked coordinator still cannot be stated, and the record stays `inconclusive`. No wait duration for a reply is stated by any source.

#### Limits

- (W2): only a foreground shell command was tried; an Orca wait and a Monitor were not, and a coordinator may keep its waits in another way.
- (W2): the sender's send time is known to the minute (a turn stamped 5:47) and by the owner's instruction (about 20 seconds after the start); the receiver's screen order shows the message after the `end` line, but the instant of arrival was not captured, so the message may have been queued earlier or at the end.
- (W2): the `Ctrl+O` check of "Waiting to be delivered" was not reported.
- (W2, W3): the captures are text pasted by the owner and relayed; the executor did not see the sessions; the terminal clock is taken as UTC by one comparison; both sessions were in bypass mode.
- (W2): the number of seconds of the command is a `spec choice`.

#### Status

inconclusive. Partial finding: PCC-W-R3-F2 (a receiver inside an Orca wait or a Monitor was not tried). W3 is `observed`. A later record could answer W2 with one message sent to a receiver inside an Orca wait or a Monitor.

#### Follow-up

- Rule text that states a wake-up guarantee for a blocked coordinator is not supported by this record, which is `inconclusive` (see "How to cite a record" in the index; not decided here).
- Rule text that states a fixed wait for a peer reply is not supported by any source (not decided here).

#### Deferred probes

Not run: a receiver inside an Orca wait or a Monitor (W2). A person would start the wait in the receiver, send one message from the other session while it runs, and copy the order of events. Any number in the probe is a `spec choice`.

#### Re-check commands

```bash
# no shell command: the probe is two Claude Code sessions run by a person; see Method
date -u +%FT%TZ                      # the time of this record is in the Date field
```

#### Amendments

none
