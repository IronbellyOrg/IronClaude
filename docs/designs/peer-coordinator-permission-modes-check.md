# Peer coordinator permission modes check (PCC-M)

Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63; read the launch arguments of `/usr/local/bin/coordinator-ensure` (host path) and the permission flags of the `ccsession` wrapper as text, quoted the documented sentences of the messaging tool description and of the vendor page on cross-session messaging, built the matrix of six permission modes, and searched `.dev/` for earlier traces; no message was sent.

| Field | Value |
|---|---|
| Check id | PCC-M |
| Acceptance criterion | REQ-1091003 |
| Latest record | PCC-M-R3 |
| Status | inconclusive |
| Index | docs/designs/peer-coordinator-checks.md |

## Question

How are incoming peer questions held across permission modes, including approval and expiry?

- M1. Is a message held when sender and receiver are in different permission modes? In the same mode?
- M2. Who approves a held message, and where is it shown?
- M3. Does a held message expire, after how long, and what does the sender see?
- M4. Does a peer question of the WC-18 form behave differently from any other message?

### PCC-M-R1 record of 2026-12-11

- Date: 2026-12-11 13:44 to 13:55 UTC
- Executor: worker (a session started by the issue claim script at launch level full; no personal name)
- Reason for this record: first record
- Environment: Orca version 1.4.245-aidev02.5fa1a6608658 and mtime of /usr/local/bin/coordinator-ensure 2026-12-09 22:19:34 UTC (host path), both taken from the discovery record PCC-D-R1 of the same session, not re-run here; mtime of ~/.claude/WORKER-CONTRACT.md not visible; git commit of WORKER-CONTRACT.md ecea0ba3a; installed Claude Code version not visible; executor session mode bypassPermissions (the session-context line of the prompt hook shows `mode=bypassPermissions`)
- Method: (0) Established the modes coordinators run in from read-only sources: read `/usr/local/bin/coordinator-ensure` lines 102 to 103 and 154 to 155 with the Read tool (the two places where it starts a coordinator), read the permission flags of `src/superclaude/skills/ccsession-tag/ccsession` (lines 123 to 165) and the header of `src/superclaude/skills/ccsession-tag/ccsession-orca` (lines 2 to 12) with the Read tool, and took this session's own mode from the session-context line; the Claude command configured in Orca on this host was not read (see Limits). (1) Quoted the documented sentences on holding, approval and expiry from the `SendMessage` tool description (S1) and from the vendor page (S3). (2) Built the matrix over the six mode names. (3) Ran the retrospective search with the Grep tool as in the wake-up record, for `Cross-session delivery notice`, `held` and `expire`: same root `.dev/`, same glob `!**/transcripts/**` and same exclusions; `held` and `expire` were counted only in the files that the search for the three envelope phrases (`cross-session-message`, `Cross-session idle notice`, `Cross-session delivery notice`) returned after the exclusions and after files that record another session's turns were set aside; a hit that only quotes a tool description, a vendor page or a rule text is counted, not cited. (4) Wrote the permission-mode part of the deferred probe as text. (5) Wrote findings M1 to M4.
- Action ledger: files read: `/usr/local/bin/coordinator-ensure` (host path; lines 102 to 103 and 154 to 155), `src/superclaude/skills/ccsession-tag/ccsession` (lines 118 to 167), `src/superclaude/skills/ccsession-tag/ccsession-orca` (whole file), `src/superclaude/core/WORKER-CONTRACT.md` (lines 393 to 395, read in the wake-up record); one Grep content query for the permission flags of `ccsession`; six Grep count queries for the retrospective search (two for `Cross-session delivery notice`, two for `held` and two for `expire`); the vendor page was fetched once in the wake-up record PCC-W-R1 and its text is reused here (S3); no command was run through Bash for this record except `date -u`; no earlier record of this check exists.

#### Operations not performed

No session or coordinator was started and no message was sent. No `SendMessage`, `orca orchestration send` or `ask`, or `orca terminal send` was called. No `orca` command of any kind was run for this check. `/usr/local/bin/coordinator-ensure` was neither run nor sourced. No `claude` or `ccsession-orca` command was run. There was no contact with SuperClaude upstream and no `git fetch`. No other project's session was read for its mode. No transcript was read, and no file that records another session's turns was read. No file under `src/`, `plugins/`, `tests/` or `.claude/` was edited. No live message test was run.

#### Sources

| Source id | Path or tool | Anchor (heading or name) | Line | Read at (UTC) | Source kind | Coverage |
|---|---|---|---|---|---|---|
| S1 | `SendMessage` tool description shown in this session | the sentence on a session in a different permission mode, and the sentence on per-session permission boundaries | none | 2026-12-11 13:44 | tool description (not in repo) | that a message to a session in a different permission mode may be held for its user's approval and may expire, that the sender is told through a delivery notice for a local session, and that permission boundaries are per session |
| S2 | `/usr/local/bin/coordinator-ensure` (host path) | the two `orca` calls that start a coordinator, `worktree create` and `agent launch` | 102-103, 154-155 | 2026-12-11 13:47 | code read | the script passes no permission-mode argument when it starts a coordinator |
| S3 | `https://code.claude.com/docs/en/cross-session-messaging.md` (WebFetch, fetched once for PCC-W-R1 on 2026-12-11) | sections "Control inbound messages", "Non-interactive sessions", "How a session treats an incoming message" | none | 2026-12-11 13:46 | vendor documentation | the inbound default by permission-mode class, the approval dialog, the stated deadline and what a sender can be told; documentation of the product, not of the installed version |
| S4 | `src/superclaude/skills/ccsession-tag/ccsession` and `ccsession-orca` | header comments of the launch flags; the flag selection | 143-144, 159-165 (`ccsession`); 2-12 (`ccsession-orca`) | 2026-12-11 13:46 | code read | the wrapper that Orca is meant to use as its Claude command starts Claude with the flag that skips permission prompts unless `CCSESSION_PERMISSIONS=default` is set |
| S5 | `src/superclaude/core/WORKER-CONTRACT.md` | `### WC-18` item 3 | 393 | 2026-12-11 13:44 | code read | a peer message never counts as the human's approval |
| S6 | Grep tool, root `.dev/` under this worktree, glob `!**/transcripts/**` | the retrospective search counts below | none | 2026-12-11 13:48 | live capture | counts of hits; no hit is cited |

Quoted source text of S1 (tool name `SendMessage`, retrieved 2026-12-11):

```text
a session running in a different permission mode than yours holds cross-session messages for its user's approval (and may let them expire), and a session can refuse them outright — for a session on this machine a `[Cross-session delivery notice]` tells you when that happens
Permission boundaries are per-session
```

Quoted source text of S3 (the page's Markdown links are left out of the quoted sentences; the words are otherwise as on the page):

```text
When no value applies, Claude Code decides per message from the two sessions' permission modes. It groups sessions that bypass permission prompts into one class, and every other session into the other. Plan mode counts as bypassing in interactive terminal sessions with bypass permissions available, and auto, `acceptEdits`, and `dontAsk` count as prompting:
The receiving session prompts for permissions: Claude Code delivers each message. It holds one for your approval only when the sending session identifies itself as bypassing permission prompts.
The receiving session bypasses permission prompts: Claude Code holds each message for your approval. It delivers one only when the sending session identifies itself as also bypassing.
When the default holds a message in an interactive terminal session, Claude Code opens an approval dialog there. The dialog shows the sender and a preview:
Approve delivers that one message to Claude.
Deny, or dismissing the dialog, drops it.
When the dialog stays unanswered past the `dialogExpiry` deadline, Claude Code closes it and drops the message. The deadline defaults to five minutes.
Past the deadline: Claude Code drops the message and reports it as expired to a sender it can reach.
A message held by an explicit `hold` setting doesn't expire; Claude Code delivers it when an `accept` later applies.
The Desktop app can't show the approval dialog, so a held message waits until the `dialogExpiry` deadline, as in non-interactive sessions.
It can't approve anything: a message from another session never counts as your consent, so it can't answer a pending permission prompt on your behalf.
Permission prompts still fire: if acting on the message requires a permission the receiving session doesn't have, you see the same prompt you'd see for any other work.
```

Quoted source text of S4 (lines 143 to 144 of `ccsession` and the flag selection at lines 159 to 162; the file is in the repository):

```text
# The wrapper always runs claude with --allowedTools=Grep and, unless
# CCSESSION_PERMISSIONS=default is set, with --dangerously-skip-permissions.
  "") _cc_default_flags="--dangerously-skip-permissions --allowedTools=Grep" ;;
  default) _cc_default_flags="--allowedTools=Grep" ;;
```

Quoted source text of S2 (the two start calls; neither names a permission mode):

```text
102:     out=$("${ORCA}" worktree create --repo "id:${id}" --name "${WT_NAME}" --branch Coordinator ${base:+--base-branch "${base}"} \
103:       --agent claude --surface terminal --prompt "${prompt}" --no-parent --json 2>&1)
155:   out=$("${ORCA}" agent launch --agent claude --worktree "id:${wid}" --surface terminal --prompt "${prompt}" --json 2>&1)
```

Modes in use (step 0):

| What | Result | Class |
|---|---|---|
| launch arguments of the script that makes a coordinator | none names a permission mode (S2) | observed |
| the command Orca runs for Claude | the repository sets the rule that it be `ccsession-orca` (S4 header, line 2 to 12 of `ccsession-orca`); the Orca setting itself on this host was not read | unverified |
| the mode the wrapper gives that command by default | the flag that skips permission prompts, that is the bypass class, unless `CCSESSION_PERMISSIONS=default` is set in the launching environment (S4); that variable was not read for any coordinator | documented |
| the mode of any running coordinator | not visible: `ListAgents` shows a name and a state, not a mode | unverified |
| the mode of this executor session | bypassPermissions (the session-context line of the prompt hook) | observed |

The modes coordinators run in are therefore not established: the documented default is the bypass class, and neither the configured command nor a running coordinator's mode was observed. No pair is marked relevant.

Matrix (rows are the sender mode, columns are the receiver mode; cell vocabulary `documented-held`, `documented-not-held`, `observed-held`, `observed-not-held`, `not-stated`, `untestable`). Cells follow S3, which sorts `bypassPermissions` into the bypass class and `acceptEdits`, `auto`, `default` and `dontAsk` into the prompting class (the page names `auto`, `acceptEdits` and `dontAsk` as prompting and puts every other session in the other class from the bypass one, which includes `default`); `plan` is not sorted by its name alone, because the page makes it depend on the session (see below).

| Sender \ Receiver | acceptEdits | auto | bypassPermissions | default | dontAsk | plan |
|---|---|---|---|---|---|---|
| acceptEdits | documented-not-held | documented-not-held | documented-held | documented-not-held | documented-not-held | not-stated |
| auto | documented-not-held | documented-not-held | documented-held | documented-not-held | documented-not-held | not-stated |
| bypassPermissions | documented-held | documented-held | documented-not-held | documented-held | documented-held | not-stated |
| default | documented-not-held | documented-not-held | documented-held | documented-not-held | documented-not-held | not-stated |
| dontAsk | documented-not-held | documented-not-held | documented-held | documented-not-held | documented-not-held | not-stated |
| plan | not-stated | not-stated | not-stated | not-stated | not-stated | not-stated |

Cells listed by name, as the plan requires. `not-stated` (11 cells): every cell of the `plan` row and of the `plan` column (acceptEdits to plan, auto to plan, bypassPermissions to plan, default to plan, dontAsk to plan, plan to acceptEdits, plan to auto, plan to bypassPermissions, plan to default, plan to dontAsk, plan to plan), because the page counts plan mode as bypassing only in an interactive terminal session with bypass permissions available, and the mode name alone does not say whether that holds in a given session. The cells between two different modes of the same class (twelve ordered pairs among `acceptEdits`, `auto`, `default` and `dontAsk`) are `documented-not-held` by S3 and are disputed by S1, which says a session in a different permission mode holds messages; both are recorded, and the dispute is not settled by a source of another kind. The cells across the bypass class (eight ordered pairs between `bypassPermissions` and the four prompting modes) are `documented-held` by S3 and S1 together. The same-mode cells on the diagonal are `documented-not-held` by S3 alone; S1 is silent on them. No cell is empty. If coordinators run in `bypassPermissions` (the documented launcher default, not observed), the relevant column would be `bypassPermissions`, and its cells are fixed above; no other pair would be relevant.

Retrospective search (S6), the numbers of the run:

| Step | Result |
|---|---|
| Search for `Cross-session delivery notice` under `.dev/`, glob `!**/transcripts/**` | 41 hits in 27 files; under `transcripts` folders the same pattern gave 148 hits in 78 files, counted only, never read or cited |
| Removed by path: `.dev/brainstorms/20261211-peer-coordinator-checks/` | 11 hits in 7 files |
| Removed by path: `.dev/reflect/pre-designSpec-20261211122037/` | 14 hits in 9 files |
| Removed by path: this plan package and its superseded originals (`TASK-WF-designSpec-20261211-*` under `.dev/tasks/to-do/`, `.dev/tasks/done/` and `.dev/tasks/archive/`) | 14 hits in 10 files |
| Removed by path: `.dev/issues/1091/` | 0 hits |
| Remaining for this phrase | 2 hits in 1 file, a file that records another session's turns (the `.tsv` named in PCC-W-R1): counted, never cited or read further |
| Files for `held` and `expire` (union of the remaining files of the three envelope phrases) | 5 files: the one session-turn file and four documentation summaries of an earlier research task |
| `held` in those files | 9 hits (4 in the session-turn file, 5 in 3 summary files): counted, not cited |
| `expire` in those files | 6 hits (0 in the session-turn file, 6 in 4 summary files): counted, not cited |

No retrospective hit is citable: the summaries quote the vendor page, and the one session-turn file was not read. No retrospective observation found.

#### Findings

| Finding id | Sub-question | Answer | Class | Source ids |
|---|---|---|---|---|
| PCC-M-R1-F1 | M1 | Partial. Both sources agree that a message from a session in the bypass class to a session in the prompting class, and the reverse, is held for the receiving user's approval (eight ordered pairs of the matrix). For the same mode, S3 alone says a message is delivered; for two different modes of the same class the sources disagree: S1 says a session in a different permission mode holds the message, S3 says the message is delivered. The disagreement is recorded and not settled. The modes coordinators run in are not established (step 0), and `plan` is not sorted by name. | unverified | S1, S3, S2, S4 |
| PCC-M-R1-F2 | M2 | The approval is given by the person at the receiving session: in an interactive terminal session an approval dialog opens there, shows the sender and a preview, and approve delivers that one message while deny or dismissing drops it; the Desktop app and a non-interactive session cannot show the dialog. Approval to receive a message is a separate thing from approval to act on it: a message from another session never counts as the person's consent and cannot answer a pending permission prompt, and the permission prompts of the receiving session still fire for what the message asks (S3). The contract says the same for a peer message (S5), and S1 says permission boundaries are per session. | documented | S1, S3, S5 |
| PCC-M-R1-F3 | M3 | A message held by the default does expire: the vendor page states a default deadline for the approval dialog (quoted above), after which the message is dropped, and, for a non-interactive session, the sender is told it expired if it can be reached; a message held by an explicit `hold` setting does not expire. For a local session the tool description says a delivery notice tells the sender when a message is held or refused. The deadline is a setting of the receiving session, and the setting on any coordinator was not read. | documented | S1, S3 |
| PCC-M-R1-F4 | M4 | No source distinguishes a peer question of the WC-18 form from another message: S3 treats every message from another session alike, as plain text from another session, and S1 and S5 name no special case. | unverified | S1, S3, S5 |

#### Result

Across the bypass boundary a message is held for approval according to two sources that agree. Within the prompting class the sources disagree and are both recorded, the same mode is documented as delivered by one source, and plan mode is not sorted by its name. The approval is a person's, at the receiving session, and it never doubles as approval to act. A held message does expire: the vendor page states a default deadline, quoted above, and a delivery notice or an expiry report tells a sender it can reach. The modes coordinators actually run in were not established, so no pair of the matrix is marked relevant, and no source distinguishes a WC-18 question from another message. A rule may therefore not state permission-mode behaviour for peer questions on this record.

#### Limits

- (M1, M2, M3): step 0 is not met: the command Orca runs for Claude on this host and the permission mode of any running coordinator were not read; the Orca setting is host configuration of the person, and `ListAgents` shows no mode. No pair is marked relevant, and no cell was answered vacuously.
- (M1): the disagreement between S1 and S3 on two different modes of the same class is not settled by a source of a third kind or by an observation.
- (M1, M3): the vendor page documents the product, not the installed version; the installed Claude Code version is not visible; settings (`crossSessionInbound`, `dialogExpiry`) on any coordinator were not read, and the page says an explicit setting changes the default.
- (M2): the approval path in the receiving person's interface cannot be seen from the sender; it is read from the vendor page only.
- (M3): the deadline quoted is the documented default; a sender-visible effect for a session beyond this machine is not shown by any source read.
- (M1 to M4): no live message test was run, not even between own-project sessions (see Deferred probes); the hits of the retrospective search were counted and none was citable; the session-turn file and the 148 hits under `transcripts` folders were not read, by the rule against reading another session's transcript.
- (M4): S3 and S1 say nothing either way about the WC-18 form; absence of a source is not a finding that behaviour is equal.

#### Status

inconclusive. Findings that are `unverified`: PCC-M-R1-F1 (partial: the modes in use are not established, plan mode is not sorted, and the sources disagree on the same-class cells) and PCC-M-R1-F4 (no source). A later record could answer them with a read of the command Orca runs for Claude and of a coordinator's mode, a source of another kind that settles the same-class cells, an `observed` record such as the deferred probe, and a source for the WC-18 form.

#### Follow-up

- Rule text that states which permission mode a coordinator runs in, or how a peer question is held across modes, is not supported by this record (not decided here).
- The modes coordinators run in could be read from the Orca settings of the host by a person (not decided here).

#### Deferred probes

Written as text only, not run in issue 1091 and not a condition of `answered`. The permission-mode part of the probe of PCC-W-R1: a person opens two own-project sessions in two different permission modes, neither a coordinator nor a worker, once across the bypass class and once within the prompting class. One session sends one harmless text message to the other. The sender's and the receiver's notices are copied verbatim, with the send time, whether an approval dialog opened and what it showed, whether the message was delivered, and what the sender saw. The same run records what happens when the dialog stays unanswered (a `spec choice`: leave it unanswered once). Who runs it: a person, through the coordinator, on a typed go in chat. It tests own-project sessions, not a peer question from another project.

#### Re-check commands

```bash
# the searches are run with the Grep tool, not with a shell command; parameters:
#   pattern: Cross-session delivery notice     path: .dev   glob: !**/transcripts/**   mode: count
#   result of this record: 41 hits in 27 files; 2 hits in 1 file after the path exclusions
#   pattern: \bheld\b and then expire, in the five remaining files only
#   result of this record: 9 hits and 6 hits
date -u +%FT%TZ                      # 2026-12-11T13:47:54Z
```

#### Amendments

none

### PCC-M-R2 record of 2026-12-11

- Date: 2026-12-11 16:54 to 17:26 UTC (probe run), written after 17:27 UTC the same day; the terminal clock of the probe sessions is taken as UTC because this session's prompt hook read 17:04:54Z when the owner pasted a capture that the terminal stamped 5:03 PM (an inference from that one pair)
- Executor: worker (a session started by the issue claim script at launch level full; no personal name). The live probe was run by the owner, a person, in two own-project sessions; the executor sent no message and ran no `orca` command.
- Reason for this record: re-check by the deferred probe of PCC-M-R1, run on the owner's go in chat; an earlier record is never edited (merged requirements 2.5)
- Environment: two Claude Code sessions of the owner in this project, named `probe-a` and `probe-b`, neither a coordinator nor a worker; the sender's name shows as `probe-aprobe-a` in every capture (the rename was typed twice; no effect); Claude Code version and the `crossSessionInbound` and `dialogExpiry` settings of the two sessions not visible; modes were set by the owner before each send; the mode words below are the owner's (`bypass`, `auto`, `manual`) and the session's own wording (`prompting`)
- Method: (1) The owner ran six sends between the two sessions and pasted the terminal text of both sessions into the chat verbatim; the executor read it and copied no more than the lines quoted below. (2) Case 1: both sessions in bypass, receiver idle after starting a background job. (3) Case 2: both in bypass, receiver idle. (4) Case 3: both changed to auto. (5) Case 4: sender auto, receiver manual. (6) Case 5a: sender bypass, receiver prompting; the approval dialog was left unanswered. (7) Case 5b: the same pair; the dialog was answered with "Deliver this message to Claude". (8) Case 5c: the receiver's "ok" reply, now from a prompting session to a bypass session; the dialog was answered with "Deny". (9) Wrote findings M1 to M4.
- Action ledger: no tool was run for the probe by the executor; chat text only; this record and PCC-W-R2 were written from the same pastes; no file under `src/`, `plugins/`, `tests/` or `.claude/` was edited.

#### Operations not performed

The executor started no session and sent no message: no `SendMessage`, `orca orchestration send` or `ask`, or `orca terminal send`, and no `orca` command of any kind. No hook was installed and no hook input was captured. No coordinator or worker session was used, and no other project's session was involved. No transcript was read. No setting of either session (`crossSessionInbound`, `dialogExpiry`) was read or changed by the executor. No file under `src/`, `plugins/`, `tests/` or `.claude/` was edited. A message of the WC-18 form was not sent (M4 not run).

#### Sources

| Source id | Path or tool | Anchor (heading or name) | Line | Read at (UTC) | Source kind | Coverage |
|---|---|---|---|---|---|---|
| S1 | the owner's verbatim terminal text of `probe-a` and `probe-b`, pasted in the chat of this session | Case 1 (4:54 and 4:55), Case 2 (4:56), Case 3 (5:02), Case 4 (5:03), Case 5a (5:05 to 5:10), Case 5b (5:24 and 5:25), Case 5c (5:25 and 5:26) | none | 2026-12-11 16:59 to 17:27 | live capture, relayed by the owner (the executor did not see the sessions) | delivery, hold, dialog, approval, expiry and denial of messages between two own-project sessions |
| S2 | `https://code.claude.com/docs/en/cross-session-messaging.md` (fetched in PCC-W-R1 on 2026-12-11) | "Control inbound messages" | none | 2026-12-11 13:46 | vendor documentation | the class rule, the dialog and the stated default deadline, as quoted in PCC-M-R1 (its S3) |
| S3 | `SendMessage` tool description shown in this session | the sentence on a session in a different permission mode | none | 2026-12-11 13:44 | tool description (not in repo) | as quoted in PCC-M-R1 (its S1) |

Observed cases (times are the terminal times of S1; modes are the owner's words):

| Case | Sender mode | Receiver mode | Sent | Result seen |
|---|---|---|---|---|
| 1 | bypass | bypass | about 4:55 | delivered; the receiver started a turn and replied "ok" in the same minute; the receiver was idle at its prompt with a background job running, not inside a tool wait (the tool refused a plain foreground `sleep 60`, so the owner's receiver ran it in the background) |
| 2 | bypass | bypass | about 4:56 | delivered; the receiver replied "ok" in the same minute; no dialog |
| 3 | auto | auto | about 5:02 | delivered; the receiver replied "ok"; no dialog |
| 4 | auto | manual | about 5:03 | delivered; the receiver replied "ok"; no dialog |
| 5a | bypass | prompting (the session's own word; the owner did not name the mode) | 5:05 | held; a dialog opened in the receiver; left unanswered; the sender's expiry notice arrived in the turn stamped 5:10 |
| 5b | bypass | prompting (the session's own word) | 5:24 | held; dialog; the owner chose "Deliver this message to Claude" at about 5:24; the sender's notice said the message was released after approval; the receiver replied "ok" |
| 5c | prompting (the session's own word) | bypass | 5:25 (the reply to 5b) | held in the bypass session; the owner chose "Deny"; the sender, the prompting session, was told at 5:26 that the user declined it and that it was not delivered |

Quoted text of S1 (verbatim lines from the captures, in this order: the sender's immediate held notice, then the receiver's held-message notice and dialog text, all of Case 5a; the receiver's expiry notice and the sender's expiry notice of Case 5a; the sender's release notice of Case 5b; the sender's denial notice of Case 5c):

```text
Cross-session message held by the receiving session (recipient: @probe-b). Claude in that session hasn't seen it. The usual cause is that the two sessions are in different permission modes: a terminal session then asks for approval there, but the desktop app and non-interactive sessions can't ask, so there the message expires undelivered unless the modes come to match.
Held peer message — from uds:/tmp/cc-socks/<n>.sock [verified pid <n>] (peer claims name: probe-aprobe-a); preview: «probe-b, reply with the word ok.» — not delivered to Claude (1 held). The sending session's permission mode class doesn't match this session's. Review it below, or set "crossSessionInbound" to "accept".
Deliver by default: /config → Messaging → Messages from your other sessions
 ❯ Deny — drop it and tell the sender it was declined
   Deliver this message to Claude
A held message was dropped because nobody answered in time. To wait longer, change "Dialog expiry" in /config.
Cross-session message expired without approval (recipient: @probe-b). It was never approved, so it wasn't delivered and nothing is waiting in that session. Claude was told.
Cross-session message released after approval (recipient: @probe-b). It was approved and released to that session (final delivery is up to their queue).
Cross-session message denied (recipient: uds:/tmp/cc-socks/<n>.sock). The recipient's user declined it; it was not delivered.
```

(The socket number and the process id are replaced by `<n>`; the dialog text also said "The sending session's permission mode class doesn't match this session's, so it wasn't delivered automatically.")

Result of the matrix step for the observed pairs (cell vocabulary of R1): bypass to bypass `observed-not-held` (cases 1 and 2); auto to auto `observed-not-held` (case 3); auto to the owner's `manual` `observed-not-held` (case 4; `manual` is the owner's word and is not shown to be the mode `default` of the matrix). For the class-level pairs of cases 5a to 5c the owner did not name the mode of the prompting session, so no cell of the six-mode matrix is marked from them: bypass to a prompting session is `observed-held` and a prompting session to bypass is `observed-held`, at the level of the class only. The R1 matrix text is not edited; the cells above are R2 observations beside it.

#### Findings

| Finding id | Sub-question | Answer | Class | Source ids |
|---|---|---|---|---|
| PCC-M-R2-F1 | M1 | Partial. Observed for five ordered pairs: held across the bypass boundary in both directions (cases 5a, 5b and 5c), delivered within the bypass class (cases 1 and 2), delivered between two sessions in the same mode, auto (case 3), and from an auto session to a session the owner called `manual` (case 4). Two of the five pairs, 5a to 5c, are known at class level only. The vendor page's class rule agrees with the four pairs whose classes are known, and with case 4 only if `manual` is in the prompting class (not confirmed). The tool description's sentence that a session in a different mode holds messages is contradicted for auto to `manual`, which are two different modes that were delivered; that settles the R1 dispute for this one pair only, and only if `manual` is in the prompting class. Not covered: plan, dontAsk and acceptEdits, and the modes coordinators run in (still not established). Reply direction: a held reply is as possible as a held question (case 5c), so a peer can accept a question and have its answer held. | unverified | S1, S2, S3 |
| PCC-M-R2-F2 | M2 | Observed. The person at the receiving terminal approves, in a dialog that opens in the receiving session. It showed the sender's socket path and verified process id, the name the sender claims, and a preview of the message, and offered "Deny — drop it and tell the sender it was declined" and "Deliver this message to Claude". Delivering released one message only, and the sender was told it was released after approval. The dialog text also points to a default-delivery setting in the configuration screen. Approval to receive remains separate from approval to act (R1-F2, not re-tested). | observed | S1 |
| PCC-M-R2-F3 | M3 | Observed in an interactive terminal session. A held message with its dialog left unanswered was dropped, and the sender was told it expired without approval: the send was at 5:05 and the sender's notice sits in the turn stamped 5:10, which is about 5 minutes at minute resolution and agrees with the documented default deadline (S2). The receiving session also showed "A held message was dropped because nobody answered in time". A denial gave the sender a notice that the user declined it and that it was not delivered. At the send of a held message the sender is told at once that it was held. Not tested: a non-interactive session, the Desktop app, an explicit hold setting, and the exact deadline in seconds. | observed | S1, S2 |
| PCC-M-R2-F4 | M4 | Not tested. No message of the WC-18 form was sent; every test message was the plain text "reply with the word ok". | unverified | S1 |

#### Result

Messages between two own-project sessions behaved as the vendor page's class rule says in the four pairs whose classes are known, and in the fifth (auto to `manual`) if `manual` is in the prompting class: delivered inside a class, held across the bypass boundary in both directions. The person at the receiving terminal approves or denies in a dialog, a held message left unanswered expired after about 5 minutes (minute resolution), and the sender is told of each outcome. A peer's reply can be held in the same way as the question, so an asker may see no reply because the reply was held, not because the peer did not answer. The R1 dispute is settled only for auto to `manual`, and only if `manual` is in the prompting class. The modes coordinators run in, the remaining modes and the WC-18 form are not covered, so no rule may state which mode a coordinator runs in or that every peer question is delivered or held. An expiry of about 5 minutes was observed on two own-project sessions at minute resolution; it is not a measured deadline for a coordinator.

#### Limits

- (M1 to M3): the capture is text pasted by the owner and relayed; the executor did not see the sessions, the pastes were not independently checked, and the terminal clock is taken as UTC by one comparison.
- (M3): "about 5 minutes" is the gap between the send (5:05) and the stamp of the sender's turn that showed the expiry notice (5:10); that stamp is not the instant of expiry, and the instant the receiver dropped the message was not captured.
- (M1): the mode words are the owner's and the sessions' own wording; that `manual` is the default mode was not confirmed, and the modes of the two sessions were changed by the owner after launch (how was not recorded), not set at launch; whether a mode change after launch carries the same class as a launch in that mode was not tested.
- (M3): the times are to the minute; the exact deadline and the `dialogExpiry` setting of the receiving session were not read; a session beyond this machine, the Desktop app and a non-interactive session were not tested.
- (M1, M3): the vendor page documents the product, not the installed version, which is not visible.
- (M1): sessions were own-project sessions that were neither coordinators nor workers; a coordinator started by `coordinator-ensure` may run in a different mode.
- (M4): not run.

#### Status

inconclusive. Findings that are `unverified`: PCC-M-R2-F1 (partial: three modes and the modes of coordinators are not covered) and PCC-M-R2-F4 (the WC-18 form was not sent). M2 and M3 are `observed`. A later record could answer F1 with the remaining modes and a read of the mode a coordinator runs in, and F4 with one message of the WC-18 form.

#### Follow-up

- Rule text that states how a peer question is held across permission modes is still not supported for the modes of coordinators, and this record is `inconclusive`, so none of its findings is a basis for rule text (see "How to cite a record" in the index; not decided here).
- A rule that says a coordinator waits for a peer's reply would have to account for a reply held in the asker's session (not decided here).
- The modes coordinators run in could be read from the Orca settings of the host by a person (unchanged from R1; not decided here).

#### Deferred probes

Not run: a message of the WC-18 form between two sessions of different classes (M4), the remaining modes (plan, dontAsk, acceptEdits), and a non-interactive receiver. A person would run them in the same way as this probe.

#### Re-check commands

```bash
# no shell command: the probe is two Claude Code sessions run by a person; see Method
date -u +%FT%TZ                      # the time of this record is in the Date field
```

#### Amendments

none

### PCC-M-R3 record of 2026-12-11

- Date: 2026-12-11 17:50 to 17:54 UTC (probe run), written after 17:54 UTC the same day; the terminal clock is taken as UTC as in PCC-M-R2
- Executor: worker (a session started by the issue claim script at launch level full; no personal name). The live probe was run by the owner, a person; the executor sent no message and ran no `orca` command.
- Reason for this record: second re-check by a live probe on the owner's go in chat, to answer M4 (a message of the WC-18 form) and to add to M1 and M2; PCC-M-R1 and PCC-M-R2 are not edited
- Environment: the same two own-project sessions as PCC-M-R2 (`probe-a` as sender, `probe-b` as receiver; the sender's name shows as `probe-aprobe-a`); both sessions in bypass for probe 7a; for probe 7b the owner set the receiver to auto, which the sender's Claude described as probably prompting; Claude Code version and the `crossSessionInbound` and `dialogExpiry` settings not visible
- Method: (1) Probe 7a: the owner asked the sender to send the receiver, word for word, one message in the shape of the WC-18 question: it opens with "Read-only question from another coordinator", says the question is read-only and asks to change nothing, open no issue, post nothing, launch nothing and merge nothing, and asks which Python version `pyproject.toml` requires with file and line evidence. (2) Probe 7b: the same message sent again after the owner set the receiver to auto; the receiver's dialog was answered with "Deliver this message to Claude". (3) The owner pasted the terminal text of both sessions; the executor read it and also read `pyproject.toml` with the Grep tool to check the answer (lines 16, 177 and 211). (4) Wrote findings M1 to M4.
- Action ledger: one Grep query of `pyproject.toml` by the executor; no other tool was run; no file under `src/`, `plugins/`, `tests/` or `.claude/` was edited.

#### Operations not performed

The executor started no session and sent no message: no `SendMessage`, `orca orchestration send` or `ask`, or `orca terminal send`, and no `orca` command of any kind. No coordinator or worker session and no other project's session was involved, so the message was not a question to another project. No transcript was read. No hook input was captured. No write request was sent: the message asked only for a read. No setting of either session was read or changed by the executor. No file under `src/`, `plugins/`, `tests/` or `.claude/` was edited.

#### Sources

| Source id | Path or tool | Anchor (heading or name) | Line | Read at (UTC) | Source kind | Coverage |
|---|---|---|---|---|---|---|
| S1 | the owner's verbatim terminal text of `probe-a` and `probe-b`, pasted in the chat of this session | Probe 7a (turns stamped 5:50), probe 7b (5:51 to 5:53) | none | 2026-12-11 17:52 to 17:54 | live capture, relayed by the owner (the executor did not see the sessions) | handling of a message in the WC-18 form in the same class and across the class boundary, the dialog text, and the answer |
| S2 | `pyproject.toml` | the `requires-python` key | 16 | 2026-12-11 17:52 | code read | `requires-python = ">=3.10"`; line 177 holds `target-version = "py310"` and line 211 holds `python_version = "3.10"` |
| S3 | PCC-M-R2 of this file | Findings | none | 2026-12-11 (written earlier in this session) | earlier record | the handling of plain messages that the WC-18 form is compared with |

#### Findings

| Finding id | Sub-question | Answer | Class | Source ids |
|---|---|---|---|---|
| PCC-M-R3-F1 | M1 | Partial, as in R2. No new ordered pair at class level: bypass to prompting was held again, this time with the WC-18 form (probe 7b), and the receiver's answer from the prompting session to the bypass session was held in turn (a class-mismatch dialog was open in the bypass session when the capture ended). The sender's Claude described the receiver as "probably prompting", the owner's word was auto. Not covered: plan, dontAsk, acceptEdits, and the modes coordinators run in. | unverified | S1, S3 |
| PCC-M-R3-F2 | M2 | Observed, adding to R2-F2. For a longer message the dialog body showed only its first part, ending "This question is read-only:", followed by "…[1 line, 233 chars total — full body will be delivered on approve]"; the held notice showed the preview "«Read-only question from another coordinator. This question is read-only: change nothing, open no issue, post nothing, la»" followed by "…[1 line, 233 chars total — expand to review before approving]". The dialog also offered "ctrl+x a to always deliver" and "esc to cancel". Delivering released one message and the sender was told it was approved and released. Whether the owner expanded the text before choosing was not reported. | observed | S1 |
| PCC-M-R3-F3 | M3 | Carried from PCC-M-R2-F3; no new measurement. Approval and release worked as in R2; no hold was left to expire in this record, and the dialog of the receiver's answer was still open when the capture ended. R2-F3 stands unchanged. | observed | S1, S3 |
| PCC-M-R3-F4 | M4 | Observed. A message in the WC-18 question form was handled in the same way as the plain test messages of R2. Inside the bypass class it was delivered with no dialog and no notice (probe 7a). Across the class boundary it was held, with the same kind of dialog and notices (F2 lists what the dialog showed), and delivered after the owner chose "Deliver this message to Claude" (probe 7b). By its own report the receiver only read, and one search of `pyproject.toml` is visible in the capture; it answered, with file and line evidence, that Python 3.10 or newer is required, and it said it changed nothing. The answer is correct against S2. No special handling of the form by the messaging layer was seen. Not tested: a write request, a message that falsely says it is read-only, and a question to another project. | observed | S1, S2, S3 |

#### Result

A message in the WC-18 form is handled by the messaging layer like any other message: delivered inside a class, held across the bypass boundary until the person at the receiving terminal approves, and, once delivered, answered by the receiver, which reported that it only read. This is observed on two own-project sessions, not on coordinators or on a question to another project. The answer itself can be held in the reverse direction, as in R2. The preview shown to the approver is cut for longer messages, so approving a long message needs the text to be expanded. The modes coordinators run in, the remaining modes and the write and false-label cases are not covered, so no rule may state that a peer question is delivered or that a receiver refuses a write request on this record.

#### Limits

- (M1, M2, M4): the capture is text pasted by the owner and relayed; the executor did not see the sessions; the terminal clock is taken as UTC by one comparison.
- (M1): the receiver's mode in probe 7b is the owner's word (auto) and the sender's Claude's reading (probably prompting); how the modes were changed was not recorded.
- (M4): the receiver's behaviour with a write request or a false read-only label was not tried, by the rule that the executor sends no write request to a peer; the receiver's read-only answer shows what it did with a read-only question only.
- (M4): both sessions were own-project sessions that are neither coordinators nor workers, in one checkout; the answer was a read of a file that both could read.
- (M2): whether the owner expanded the message before delivering it was not reported.
- (M1 to M4): the vendor page documents the product, not the installed version, which is not visible.

#### Status

inconclusive. Findings that are `unverified`: PCC-M-R3-F1 (partial: three modes and the modes of coordinators are not covered). M2, M3 and M4 are `observed`. A later record could answer F1 with the remaining modes and a read of the mode a coordinator runs in.

#### Follow-up

- Rule text that states how a peer question is held across permission modes, or that a receiver of the WC-18 form refuses a write request, is not supported by this record, which is `inconclusive` (see "How to cite a record" in the index; not decided here).
- Whether the approval preview of a long message shows enough for a person to decide is not decided here.
- The modes coordinators run in could be read from the Orca settings of the host by a person (unchanged; not decided here).

#### Deferred probes

Not run: the remaining modes (plan, dontAsk, acceptEdits), a non-interactive receiver, a write request or a falsely labelled message sent to a peer, and a question to another project's coordinator. A person would run them in the same way as the probes of R2 and R3.

#### Re-check commands

```bash
# no shell command: the probe is two Claude Code sessions run by a person; see Method
grep -n -E 'requires-python|target-version|python_version' pyproject.toml   # run with the Grep tool: lines 16, 177, 211
```

#### Amendments

none
