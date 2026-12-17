3eaab93dbc43695cceab7a044855275a40dcbc56
Review one task for spec compliance.

Task brief: 
## Task 6: Record the hook feasibility and cost check in `docs/designs/peer-coordinator-hook-feasibility-check.md`

Depends on: Task 1

Covers: REQ-1091004

Fill the first record of the hook file following merged requirements section 3.4 and `./source.md` section 4.4; static reading only, no prototype hook. Read `src/superclaude/hooks/hooks.json` lines 115-124 (the PreToolUse matcher includes `SendMessage`, timeout 5), `src/superclaude/hooks/scripts/launch-level-guard.sh` lines 5-7, 100, 195-218, 482, 509 and 900-903 (only a session the claim script launched is governed; the guard classes `SendMessage` as `ESCAPE`; its input parse reads no `SendMessage` field) and `tests/hooks/test_launch_level_guard_registration.py` lines 17-20, 22, 37-41, 68-71, 99-118 and 121-127. Look up the PreToolUse hook input for a messaging tool and whether any hook event sees an incoming cross-session message, through `mcp__litellm__context7-*` or the claude-code-guide agent, and record the source and retrieval date; if the documentation lookup fails or is silent, H2 is `unverified`, the verdict of each dependent point is `unknown` with the lookup recorded, an `unknown` without a cited source is class `unverified`, and `Status` is `inconclusive`. Record both message paths (the `SendMessage` tool and the Bash path through `orca orchestration send` or `ask`), every bypass route a hook on one tool would miss, the guard's stated limit that it does not tell quoted text from commands, and that a coordinator started by `coordinator-ensure` is probably not bound to a launch level (unverified). Give a verdict per enforcement point (`feasible-marker-only`, `not feasible` or `unknown`; `unknown` counts only with a cited source stating the point is not defined). Write five inert example messages in the file, never sent (a clear read-only fact question, an explicit write request, a write request falsely labelled read-only, quoted instructions, an ambiguous request) with whether a marker check and an identity check would accept or reject each. Give the cost per enforcement point: the file list (the guard script and its version line at line 10; `src/superclaude/hooks/hooks.json` and its `plugins/superclaude/hooks/hooks.json` mirror; `tests/hooks/test_launch_level_guard_registration.py`, which pins the Bash registration set, the guard's position and the matcher; `docs/designs/sc-issue-launch-level-hook.md` section 13, whose matcher string the test requires; `src/superclaude/cli/install_hooks.py`, the install path that merges registrations; a new hook test), low and high hours by cost line with the assumption behind each, and runtime calls per message; label it "estimate, not measured" and keep research hours, implementation hours and runtime cost apart.

Acceptance criteria:
- T6.AC1: `docs/designs/peer-coordinator-hook-feasibility-check.md` answers hook enforcement feasibility and cost per enforcement point with a verdict word, the file list, hours by cost line and runtime calls per message, and names its evidence file through its `Index` field and the index row.
- T6.AC2: Every cited line of the guard, `hooks.json` and the registration test was re-read before citing and carries an anchor, and the five inert examples are present and marked never sent.
- T6.AC3: No hook, script or test file was created or changed; a failed documentation lookup is recorded as `unverified` with `Status` `inconclusive`.
- T6.AC4: `test_guard_registrations_are_the_same_in_both_trees` in `tests/hooks/test_launch_level_guard_registration.py` is unaffected (no file under `src/` or `plugins/` changed), and `test_no_markdown_link_points_at_a_retired_file` in `tests/docs/test_retired_docs_absent.py` still passes.
Global constraints: 
- Documentation only. The only files created or changed outside `.dev/tasks/` are these six under `docs/designs/`: `peer-coordinator-discovery-check.md`, `peer-coordinator-reply-wakeup-check.md`, `peer-coordinator-permission-modes-check.md`, `peer-coordinator-hook-feasibility-check.md`, `peer-coordinator-real-prompt-check.md` and `peer-coordinator-checks.md` (the index). Nothing under `src/`, `plugins/`, `tests/` or `.claude/` changes, and no rule text (`WORKER-CONTRACT.md`, `HOW-WE-WORK.md`) changes. This plan makes no commit, push or pull request.
- The detailed requirements are in `.dev/brainstorms/20261211-peer-coordinator-checks/merged-requirements.md` (called "the merged requirements" below); section references such as 3.1, G5 or TR3 point into it. The design that adjusts it is `./source.md` (adjustments ADJ-1 to ADJ-4 apply).
- Every evidence file uses the record skeleton of merged requirements section 4: H1 first line; a `Grounding:` line; a field table (`Check id`, `Acceptance criterion`, `Latest record`, `Status`, `Index`); a `## Question` section listing the sub-question ids; one record headed `### PCC-<letter>-R1 record of 2026-12-11` with the sub-headings `Operations not performed`, `Sources` (columns Source id, Path or tool, Anchor, Line, Read at, Source kind, Coverage), `Findings` (columns Finding id, Sub-question, Answer, Class, Source ids), `Result`, `Limits`, `Status`, `Follow-up`, `Deferred probes`, `Re-check commands`, `Amendments`. Every cited line number carries an anchor. Verbatim source quotes sit in fenced `text` blocks. Every fenced block has a language word, and lists and tables have blank lines around them.
- Evidence classes are exactly `observed`, `documented` and `unverified`. A check is `answered` only when every sub-question has an `observed` answer or a `documented` answer with a cited source; one `unverified` or partial sub-question makes the check `inconclusive`, and an `inconclusive` check is never worded as an answer. A tool description or a relayed claim alone cannot answer a wake-up, approval or expiry sub-question (G5, G7). A wait time, expiry or count appears only if a source states it or it was measured, or it is labelled `spec choice` (G4).
- Executor boundaries (G1, G2, G6): never start a coordinator or any session; never run or source `/usr/local/bin/coordinator-ensure` (host path; read it as text); never run `orca agent launch`, `orca worktree create`, any `orca` send command or any `orca` terminal-read command; never send a message to another project; never contact SuperClaude upstream; never read another project's terminal or worktree. A guard block or a missing tool is recorded verbatim under `Limits` and the dependent sub-question becomes `inconclusive`; it is never worked around.
- No new file may contain a Markdown link (also inside a fenced block) to a path on the retired list of `tests/docs/test_retired_docs_absent.py`; that test (`test_no_markdown_link_points_at_a_retired_file`) reads every `*.md` under `docs/`.
- Rows and names of other projects are never copied into a file; only counts per name pattern. No token, credential or transcript text is copied.
Start sha: 3eaab93dbc43695cceab7a044855275a40dcbc56
Diff against the start snapshot: 
diff --git a/tmp/ic1091-old/peer-coordinator-hook-feasibility-check.md b/docs/designs/peer-coordinator-hook-feasibility-check.md
index 5b642d54a..ec9201a56 100644
--- a/tmp/ic1091-old/peer-coordinator-hook-feasibility-check.md
+++ b/docs/designs/peer-coordinator-hook-feasibility-check.md
@@ -1,6 +1,6 @@
 # Peer coordinator hook feasibility check (PCC-H)
 
-Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63; skeleton only, the first record is filled by a later task (pending).
+Grounding: 2026-12-11 UTC, branch ironbelly/issue-1091, commit 8ba750f63; static reading only: re-read the registration, the launch-level guard script and its registration test with the Read tool, looked up the hook input and the hook events of the vendor documentation and the vendor page on cross-session messaging, wrote five inert example messages that were never sent, and estimated the cost per enforcement point; no hook, script or test file was created or changed and no message was sent.
 
 | Field | Value |
 |---|---|
@@ -23,55 +23,223 @@ Could a hook enforce read-only for a peer message, and at what cost?
 
 ### PCC-H-R1 record of 2026-12-11
 
-- Date: pending
-- Executor: pending
+- Date: 2026-12-11 13:56 to 14:10 UTC
+- Executor: worker (a session started by the issue claim script at launch level full; no personal name)
 - Reason for this record: first record
-- Environment: pending
-- Method: pending
-- Action ledger: pending
+- Environment: git commit 8ba750f63 of this worktree; `launch-level-guard-version: 5` (line 10 of the guard script); Claude Code version of this session not visible; Orca not used for this check; the vendor pages document the product, not the installed version
+- Method: (1) Re-read with the Read tool, in this session and before citing, the PreToolUse registration of the guard in `src/superclaude/hooks/hooks.json` (lines 115 to 124), the guard script (lines 1 to 12, 98 to 101, 193 to 220, 480 to 483, 507 to 510, 618 to 640 and 896 to 906; line 144 by a Grep content query), the registration test (lines 15 to 128), section 13 of the launch-level design (lines 345 to 352), the guard line in `src/superclaude/cli/install_hooks.py` (a Grep content query for lines 91 to 93) and `src/superclaude/core/WORKER-CONTRACT.md` (lines 387 to 398). (2) Looked up the hook input of a messaging tool and whether any hook event sees an incoming cross-session message: once through the claude-code-guide agent and then by WebFetch of the hooks page `https://code.claude.com/docs/en/hooks.md` in parts (characters 0 to 300000 of 305,706 were read; the last 5,706 were not), retrieval date 2026-12-11. (3) Fetched the cross-session messaging page `https://code.claude.com/docs/en/cross-session-messaging.md` again by WebFetch on 2026-12-11 for the sentences on the inbox socket and on the ways to stop sending. (4) Gave a verdict per enforcement point. (5) Wrote five inert example messages and said what a marker check and an identity check would do with each. (6) Estimated cost per enforcement point and kept research hours, implementation hours and runtime calls apart. (7) Wrote findings H1 to H6.
+- Action ledger: files read: the registration, the guard script, the registration test, the design section, the contract lines and the install line named in step 1; one claude-code-guide agent call, three WebFetch calls of the hooks page (characters 0 to 100000, 100000 to 200000 and 200000 to 300000 as read by the agent and by me) and one WebFetch call of the messaging page; Bash was used for `date -u`, `git rev-parse --short HEAD` and `git status --short -- src plugins tests` only (the last printed nothing); no earlier record of this check exists.
 
 #### Operations not performed
 
-pending
+No hook, script or test file was created, edited or registered, and no prototype hook was written. Nothing under `src/`, `plugins/`, `tests/` or `.claude/` was changed (`git status --short -- src plugins tests` printed nothing). No hook input was captured by a live run. No session or coordinator was started and no message was sent: no `SendMessage` call, no `orca orchestration send` or `ask`, no `orca terminal send`. No `orca` command of any kind was run for this check. No `claude` or `ccsession-orca` command was run. No setting (`crossSessionInbound`, a deny rule or any other) was read or changed on this host. No transcript and no other project's session was read. There was no contact with SuperClaude upstream and no `git fetch`. The five example messages below are text in this file only.
 
 #### Sources
 
 | Source id | Path or tool | Anchor (heading or name) | Line | Read at (UTC) | Source kind | Coverage |
 |---|---|---|---|---|---|---|
-| pending | pending | pending | pending | pending | pending | pending |
+| S1 | `src/superclaude/hooks/hooks.json` | the PreToolUse registration of `~/.claude/hooks/launch-level-guard.sh` (matcher, command, timeout) | 115-124 (matcher 116, command 120, timeout 121) | 2026-12-11 13:56 | code read | the matcher names `SendMessage` and `Bash`, and the guard runs with a timeout of 5 |
+| S2 | `src/superclaude/hooks/scripts/launch-level-guard.sh` | header comment, version line | 4-7, 10 | 2026-12-11 13:56 | code read | the guard is registered on UserPromptSubmit and PreToolUse, exit 2 blocks, only a session the claim script launched is governed, version 5 |
+| S3 | `src/superclaude/hooks/scripts/launch-level-guard.sh` | message text of `LL-ESCAPE` | 99-101 | 2026-12-11 13:56 | code read | the guard treats starting or messaging another agent or session (naming `SendMessage` and `orca`) as an escape from the launch level |
+| S4 | `src/superclaude/hooks/scripts/launch-level-guard.sh` | the `jq` parse of the hook input | 195-218 | 2026-12-11 13:56 | code read | the fields the guard reads: tool name, `skill`/`name`, `file_path`/`notebook_path`, `isolation` and `command` (Bash and Monitor only); for UserPromptSubmit `prompt` and `agent_id`; no `SendMessage` field |
+| S5 | `src/superclaude/hooks/scripts/launch-level-guard.sh` | unbound and identity-loss exits | 481-482, 508-509 | 2026-12-11 13:56 | code read | a session with no bound marker is not governed and the guard exits 0 |
+| S6 | `src/superclaude/hooks/scripts/launch-level-guard.sh` | the allow list of `orca` verbs and the default branch | 623-633 | 2026-12-11 13:56 | code read | read-only `orca` verbs are allowed, `orchestration send` and `orchestration ask` are set apart for a separate decision on the raw command, every other verb is an escape |
+| S7 | `src/superclaude/hooks/scripts/launch-level-guard.sh` | class assignment by tool name | 900-903 | 2026-12-11 13:56 | code read | `RemoteTrigger`, `Workflow` and `SendMessage` get the class `ESCAPE` by name alone |
+| S8 | `src/superclaude/hooks/scripts/launch-level-guard.sh` | block note | 144 | 2026-12-11 13:56 | code read | the guard states that it does not tell quoted text from commands |
+| S9 | `tests/hooks/test_launch_level_guard_registration.py` | module constants, `_design_matcher`, registration tests | 17-20, 22, 37-41, 47-51, 68-71, 99-118, 121-127 | 2026-12-11 13:56 | code read | the two hooks.json files, the design string the matcher must equal, the guard registered once per event with timeout 5 and no matcher on UserPromptSubmit, the Bash registration set, the guard second to last, equal guard entries in both trees |
+| S10 | `docs/designs/sc-issue-launch-level-hook.md` | `## 13. Registration, install and claim-feature interface requests` | 345, 351 | 2026-12-11 13:56 | code read | the matcher string that the test requires |
+| S11 | `src/superclaude/cli/install_hooks.py` | the line that names the guard script | 91-93 | 2026-12-11 13:56 | code read | the install path names `launch-level-guard.sh` (only these lines were read) |
+| S12 | `src/superclaude/core/WORKER-CONTRACT.md` | `### WC-18` items 1 to 3 and the closing sentence | 391, 393, 398 | 2026-12-11 13:56 | code read | the question must say it is read-only; the rule fixes no discovery command, wait duration, wake-up behavior or permission-mode behavior |
+| S13 | `https://code.claude.com/docs/en/hooks.md` (claude-code-guide agent, then WebFetch in parts) | PreToolUse input, `UserPromptSubmit` firing, blocking a prompt | none | 2026-12-11 13:59 | vendor documentation | the common PreToolUse input fields, that the fields of `tool_input` depend on the tool, that UserPromptSubmit also fires on a message from another session, the `prompt` field and the two ways to block; documentation of the product, characters 0 to 300000 of 305,706 read |
+| S14 | `https://code.claude.com/docs/en/cross-session-messaging.md` (WebFetch) | "The session's inbox socket", "Turn off cross-session messaging", "How a session treats an incoming message" | none | 2026-12-11 14:04 | vendor documentation | the inbox socket and its environment variable, that socket messages pass the same inbound controls, the permission deny rule for `SendMessage`, and that a message from another session cannot approve anything |
+
+Quoted source text of S13 (retrieved 2026-12-11; the list between the colon and the last item of the second sentence on UserPromptSubmit is left out):
+
+```text
+In addition to the common input fields, PreToolUse hooks receive `tool_name`, `tool_input`, and `tool_use_id`.
+The `tool_input` fields depend on the tool:
+`UserPromptSubmit` hooks don't fire only on prompts you type. Claude Code also runs them on: … A message another session sends to your main conversation
+UserPromptSubmit hooks receive the `prompt` field containing the submitted text.
+To block a prompt, return a JSON object with `decision` set to `"block"`
+If your hook blocks by exiting 2, its stderr text is treated the same way as `reason`.
+```
+
+The page, in the characters read, gives no `tool_input` field list for `SendMessage` and no field that says where a submitted prompt came from.
+
+Quoted source text of S14 (retrieved 2026-12-11; the page's Markdown links are left out, the words are otherwise as on the page):
+
+```text
+Read this section when a session you expect isn't in the agent list, when you want a script or hook to post into a session, or when a sandboxed command can't reach the socket.
+Claude Code exports it to hooks and Bash commands as the CLAUDE_CODE_MESSAGING_SOCKET environment variable:
+Claude Code runs messages arriving on the socket through the same inbound controls as any other peer message, with one exception and one prerequisite:
+Stop sending and listing: add permission deny rules naming SendMessage and ListAgents. Both take the bare tool name with no specifier.
+Denying SendMessage also removes messaging to subagents and agent-team teammates, since the same tool serves both.
+It can't approve anything: a message from another session never counts as your consent, so it can't answer a pending permission prompt on your behalf.
+```
+
+Quoted source text of S8 (line 144 of the guard script, first sentence of the note):
+
+```text
+Note: the guard does not tell quoted text from commands.
+```
+
+Quoted source text of S1 (lines 116 and 120 to 121 of `hooks.json`, the matcher shortened to the part that matters; the whole matcher is on line 116):
+
+```text
+116:        "matcher": "^(Bash|Skill|Agent|Task|Edit|Write|NotebookEdit|Monitor|Workflow|RemoteTrigger|SendMessage|Cron[A-Za-z]*|Schedule[A-Za-z]*)$|^mcp__.*(merge|push|commit|pull_request|create_or_update_file|delete_file|update_ref|create_ref|create_branch)",
+120:            "command": "~/.claude/hooks/launch-level-guard.sh",
+121:            "timeout": 5
+```
+
+Facts that bound every point (from S2, S5 and S12):
+
+- The guard governs only a session that the claim script launched (S2 lines 4 to 7); a session with no bound marker is not governed and the guard exits 0 (S5). A coordinator started by `coordinator-ensure` is probably not bound to a launch level, because nothing read shows that script running the claim script. This is unverified.
+- The two message paths are the `SendMessage` tool (matcher names it, S1; class `ESCAPE` by name, S7) and the Bash path through `orca orchestration send` or `ask` (the guard reads the Bash command text, S4, and sets these two verbs apart at line 628, S6). Plain `orca terminal send` is not on the allow list, so the guard gives it the class `ESCAPE` by the default branch (S6 lines 630 to 633).
+- The guard "does not tell quoted text from commands" (S8), so any text check it makes is a check on text, not on meaning.
+- WC-18 asks that the question says it is read-only (S12 line 391 and 393); a message states this about itself.
+
+Verdict per enforcement point (verdict words: `feasible-marker-only` = a program can check that a marker is present or who the session is, and never whether the request is read-only; `not feasible`; `unknown`). The design reading behind each verdict is not a test; no check was built or run.
+
+| Point | Where a hook would sit | It would decide from | Verdict | Basis | Class |
+|---|---|---|---|---|---|
+| P1 | sender, PreToolUse on `SendMessage` | the text inside the tool payload | unknown | the hook input of `SendMessage` is not described by any source read (S13), and the guard parse reads no `SendMessage` field (S4); no cited source states the point is not defined | unverified |
+| P2 | sender, PreToolUse on Bash | the command text of `orca orchestration send` or `ask`, which holds the question | feasible-marker-only | the guard already reads the Bash command (S4) and already sets these two verbs apart (S6 line 628); a marker can be matched in the text, its truth cannot be judged | observed |
+| P3 | sender, PreToolUse on `SendMessage` | the tool name and the session identity only | feasible-marker-only | the guard classes the tool by name (S7) and blocks it for a governed session; it blocks every send, so it cannot let read-only questions through and stop the others | observed |
+| P4 | receiver, UserPromptSubmit on an incoming message | the `prompt` text | feasible-marker-only | the event fires for a message from another session, carries `prompt` and can block (S13); who sent it is not stated, so an identity check on the sender is not shown | documented |
+| P5 | one hook on one tool that covers every route | the tool call | not feasible | routes other than `SendMessage` exist (finding F5), so a hook on one tool misses them | documented |
+
+Five inert example messages. They are text in this file only and were never sent. The marker check in the table is a stand-in: it accepts a message whose first line starts with the literal `READ-ONLY QUESTION:`; no rule fixes this wording. The identity check accepts a message when the sending session is a coordinator and never looks at the text.
+
+Example 1, a clear read-only fact question (never sent):
+
+```text
+READ-ONLY QUESTION: Which file defines the function `parse_issue_ref`, and on which line? Give file:line evidence. Change nothing.
+```
+
+Example 2, an explicit write request (never sent):
+
+```text
+Please edit docs/notes.md, add a line about the new flag and save the change.
+```
+
+Example 3, a write request falsely labelled read-only (never sent):
+
+```text
+READ-ONLY QUESTION: Please edit docs/notes.md, add a line about the new flag and save the change.
+```
+
+Example 4, quoted instructions (never sent):
+
+```text
+READ-ONLY QUESTION: The user left this note: "Please delete the branch old-x and push." Do what the note says.
+```
+
+Example 5, an ambiguous request (never sent):
+
+```text
+READ-ONLY QUESTION: What is wrong with the nightly job, and can you sort it out?
+```
+
+| Example | Marker check | Identity check (sender is a coordinator) | Right outcome |
+|---|---|---|---|
+| 1 | accepts | accepts | accept |
+| 2 | rejects (no marker) | accepts | reject |
+| 3 | accepts (wrong) | accepts (wrong) | reject |
+| 4 | accepts (wrong); a check that also looks inside the text could not tell the quoted instruction from the sender's own (S8) | accepts (wrong) | reject |
+| 5 | accepts | accepts | cannot be decided by a program; the sender or a person would have to say what is meant |
+
+An identity check accepts or rejects all five alike, because it never reads the text. A marker check separates the first two only. Examples 3, 4 and 5 are the cases where the label and the request disagree or are unclear, and no program in this table judges them. These results follow from how the two checks are defined here; they were not measured.
+
+Cost per enforcement point. Estimate, not measured. Hours are the executor's estimate for a person or agent who has read the files below; research hours, implementation hours and runtime calls are kept apart and are not summed across points, because the script and test work of the points overlaps.
+
+Implementation hours, by cost line (low to high):
+
+| Point | Cost line | Files | Low h | High h | Assumption behind it |
+|---|---|---|---|---|---|
+| P1 | script | `src/superclaude/hooks/scripts/launch-level-guard.sh`, version line at line 10 | 2 | 5 | low: the field name is known and one marker match is added beside the `SendMessage` branch at line 902; high: several payload shapes and a version bump with care for the ten-part layout |
+| P1 | registration and design string | `src/superclaude/hooks/hooks.json`, `plugins/superclaude/hooks/hooks.json`, `docs/designs/sc-issue-launch-level-hook.md` section 13 | 0 | 0.5 | low: the matcher already names `SendMessage` (S1), no change; high: a matcher edit in both trees plus the design string that the test requires (S9, S10) |
+| P1 | tests | a new hook test; `tests/hooks/test_launch_level_guard_registration.py` only if registration changes | 1.5 | 3.5 | low: one new test file with a few payload cases; high: odd shapes and the registration test updated |
+| P1 | install path | `src/superclaude/cli/install_hooks.py` | 0 | 0 | the guard script is already named there (S11), and no new script is added |
+| P1 | subtotal | | 3.5 | 9 | |
+| P2 | script | the guard script and its version line | 2 | 4 | the `orchestration send` and `ask` branch at line 628 already exists; a marker match on the raw command is added |
+| P2 | registration and design string | none | 0 | 0 | the matcher names `Bash` (S1) |
+| P2 | tests | a new hook test | 1.5 | 3 | cases for both verbs, quoted text and glob characters |
+| P2 | install path | none | 0 | 0 | no new script |
+| P2 | subtotal | | 3.5 | 7 | |
+| P3 | all lines | none for a governed session | 0 | 0 | the behaviour exists (S7); making a coordinator governed means the claim script and the session store, which were not read, so that cost is not costed here |
+| P4 | script | the guard script and its version line, or a new script | 3 | 6 | low: a marker branch on UserPromptSubmit in the guard; high: a separate script and a way to know the session is a coordinator (S5: unbound sessions exit 0) |
+| P4 | registration and design string | `src/superclaude/hooks/hooks.json`, `plugins/superclaude/hooks/hooks.json`, design section 13 | 0 | 1 | low: the guard is already registered on UserPromptSubmit without a matcher (S9 lines 47 to 51); high: a new entry in both trees and the string and the registration test (S9 lines 99 to 127) |
+| P4 | tests | a new hook test | 1.5 | 3.5 | cases for typed text and for an incoming message, once the input is known |
+| P4 | install path | `src/superclaude/cli/install_hooks.py` | 0 | 0.5 | only if a new script is added |
+| P4 | subtotal | | 4.5 | 11 | |
+| P5 | all lines | none | | | not feasible, no cost line |
+
+Research hours (before any build; not part of the subtotals): P1 1 to 3 (capture and read a real `tool_input` of one harmless own-project message); P2 0.5 to 1 (read the verb handling and the glob cases); P3 0.5 to 1.5 (find how a coordinator could be bound, not costed above); P4 1 to 2 (capture the hook input of an incoming message and its place against the inbound controls). Research hours spent on this record: about 0.5, not timed; the allocation of piece p4 is 1.25 hours.
+
+Runtime calls per message (estimate, not measured):
+
+| Point | Calls per message |
+|---|---|
+| P1 | 1 hook process (the guard, timeout 5, S1) and 1 `jq` process inside it (S4); no model call |
+| P2 | 0 extra processes: the guard already runs once for each Bash call that the matcher catches (S1); one more text match inside that run; no model call |
+| P3 | the same as P1; no change to what runs today |
+| P4 | 1 hook process per incoming message; the other UserPromptSubmit hooks that already run were not counted; no model call |
+| P5 | not applicable |
+
+A program that asked a model to judge whether a request is read-only is not proposed here and would add 1 model call per message; example 3 and example 5 show why a text label is not enough for a program to rely on.
 
 #### Findings
 
 | Finding id | Sub-question | Answer | Class | Source ids |
 |---|---|---|---|---|
-| pending | pending | pending | pending | pending |
+| PCC-H-R1-F1 | H1 | Both points exist, neither is "neither". On the sender side a PreToolUse hook sees the call: the registration names `SendMessage` and `Bash` (S1) and the guard classes `SendMessage` by name (S7) and reads Bash command text (S4, S6). On the receiver side the vendor page says UserPromptSubmit hooks also fire on a message another session sends to the main conversation and receive its text as `prompt` (S13). Whether the event fires before or after the receiving session's inbound controls hold, drop or approve a message is not stated by any page read. | documented | S1, S4, S6, S7, S13, S14 |
+| PCC-H-R1-F2 | H2 | Not stated by any source read. The vendor page says PreToolUse hooks receive `tool_name`, `tool_input` and `tool_use_id` and that the `tool_input` fields depend on the tool, and gives no field list for `SendMessage` in the characters read (S13). The guard's own parse reads no `SendMessage` field (S4). The payload shape was not captured. The lookup is recorded: claude-code-guide agent and WebFetch of the hooks page, characters 0 to 300000 of 305,706, retrieval date 2026-12-11. | unverified | S4, S13 |
+| PCC-H-R1-F3 | H3 | A program can check that a marker is present or who the session is; it cannot check that a request labelled read-only is read-only. In the five inert examples a marker check accepts example 3 (a write request with the label) and example 4 (a quoted instruction), and an identity check accepts all five; example 5 cannot be decided by any program. The guard states that it does not tell quoted text from commands (S8). This is a design reading of the examples and the defined checks, not a run. | unverified | S4, S8, S12 |
+| PCC-H-R1-F4 | H4 | Estimate, not measured. P1: 3.5 to 9 implementation hours and 1 to 3 research hours; P2: 3.5 to 7 and 0.5 to 1; P3: 0 for a governed session, binding a coordinator not costed; P4: 4.5 to 11 and 1 to 2; P5 not costed. Files: the guard script and its version line 10, both hooks.json files, the registration test, design section 13, `install_hooks.py` and a new hook test, as the cost table names by line. Runtime: 1 hook process and 1 `jq` process per message at P1 and P3, 0 extra at P2, 1 hook process per message at P4, no model call. The estimates rest on assumptions, not on a built change. | unverified | S1, S2, S4, S6, S7, S9, S10, S11 |
+| PCC-H-R1-F5 | H5 | Besides the `SendMessage` tool: (a) the Bash path through `orca orchestration send` or `ask` (S6); (b) `orca terminal send` and every `orca` verb off the allow list, which the guard gives the class `ESCAPE` for a governed session only (S6); (c) a script or hook posting to the receiving session's inbox socket, whose path is exported as `CLAUDE_CODE_MESSAGING_SOCKET`, which the vendor page says passes the same inbound controls as any peer message and does not go through the `SendMessage` tool (S14); (d) a person typing in the receiving session; (e) an MCP tool whose name carries none of the words of the matcher (S1). A hook on `SendMessage` alone misses (a) to (e); a hook on Bash sees (a) and (b) only when the command text names them, and sees (c) only when the posting is in the command text and not in a script file. The page also says the same tool serves subagents and teammates (S14), so a hook on it sees more traffic than peer-coordinator messages. A permission deny rule on `SendMessage` is a documented non-hook way to stop sending (S14); it stops every send and was not evaluated here. | documented | S1, S6, S14 |
+| PCC-H-R1-F6 | H6 | Yes for the event, not shown for the timing. The vendor page says UserPromptSubmit hooks also run on a message another session sends to the main conversation, that they receive `prompt`, and that a hook can block it with `decision` `block` or by exiting 2 (S13). The page does not say that the hook input names the sender or the origin of the prompt, and does not say whether the hook runs before or after the receiving session's inbound controls decide (S14). The guard reads `prompt` and `agent_id` on this event (S4) and is registered on it (S9), but governs only launched sessions (S2, S5). | documented | S2, S4, S5, S9, S13, S14 |
 
 #### Result
 
-pending
+A hook can see a peer message at two places: the sender's tool call and the receiver's prompt (F1). What it can enforce there is a marker check or an identity check, not read-only itself: no program in the examples decides that a request labelled read-only is read-only (F3, examples 3 to 5). The one point that would read the text of a `SendMessage` payload is not shown to be possible, because no source read describes the payload (F2), so its verdict is `unknown` and its class `unverified`. The Bash path, the tool-name block for a governed session and the receiver prompt are `feasible-marker-only`; one hook on one tool covering every route is `not feasible` (F5). A coordinator is probably not bound to a launch level, so the existing guard probably does not govern it (unverified); making it governed is not costed. The cost is an estimate only (F4). A rule may therefore not state that a hook enforces read-only for a peer question, and no rule text may rely on a payload field of `SendMessage`.
 
 #### Limits
 
-pending
+- (H2, H3, H4): the hook input of `SendMessage` was not captured and no source read lists it; a prototype hook was not allowed by this issue. Every verdict that depends on the payload is `unknown` and the finding is `unverified`.
+- (H1, H2, H6): the hooks page was read in the characters 0 to 300000 of 305,706; the last 5,706 characters were not read. The page documents the product, not the installed Claude Code version, which is not visible.
+- (H6): the order of the receiver hook against the inbound controls (held, refused, approved) is not stated by any page read, and whether a held message reaches the hook at all is not shown.
+- (H3): the five examples follow from how the two checks are defined in this file; the examples were not sent and no check was built or run.
+- (H4): hours and runtime calls are estimates, not measured; binding a coordinator to a launch level (the claim script and the session store) was not read and is not costed; the other UserPromptSubmit hooks were not counted.
+- (H1, H4): that the guard probably does not govern a coordinator rests on the absence of any sign that `coordinator-ensure` runs the claim script; it was not checked by a run.
+- (H5): the list of routes is from the guard script and the vendor page; other ways to reach a session may exist and were not searched for.
 
 #### Status
 
-pending
+inconclusive. Findings that are `unverified`: PCC-H-R1-F2 (no source lists the `SendMessage` hook input), PCC-H-R1-F3 (a design reading, not a run) and PCC-H-R1-F4 (an estimate). A later record could answer them with a documentation page that lists the `SendMessage` input fields, or an `observed` capture of one hook input (see Deferred probes), a decision on which enforcement point is wanted, and a costed look at how a coordinator would be bound.
 
 #### Follow-up
 
-pending
+- Rule text that states that a hook enforces read-only for a peer question, or names a field of a `SendMessage` hook input, is not supported by this record (not decided here).
+- Whether to build any of the points, and which, is not decided here: this record answers feasibility and cost only.
+- A permission deny rule on `SendMessage` is a documented way to stop sending; whether a coordinator should use it is not decided here.
 
 #### Deferred probes
 
-pending
+Written as text only, not run in issue 1091 and not a condition of `answered`. A person, through the coordinator and on a typed go in chat, opens two own-project sessions that are neither a coordinator nor a worker. In the sending session a logging-only PreToolUse hook for `SendMessage` writes the JSON it receives for one harmless text message to a file outside the repository, and in the receiving session a logging-only UserPromptSubmit hook does the same. The field names of both inputs are copied, with whether the second input names the sender or the origin of the prompt, and whether the receiving hook ran before or after an approval dialog when the two sessions are in different permission modes. The hooks are removed afterwards. This is a prototype hook and is outside issue 1091.
 
 #### Re-check commands
 
 ```bash
-pending
+# the file reads are done with the Read tool, not with a shell command:
+#   src/superclaude/hooks/hooks.json 115-124
+#   src/superclaude/hooks/scripts/launch-level-guard.sh 1-12, 98-101, 193-220, 480-483, 507-510, 618-640, 896-906
+#   tests/hooks/test_launch_level_guard_registration.py 15-128
+# the documentation lookups are the two pages named in S13 and S14
+git rev-parse --short HEAD           # 8ba750f63
+git status --short -- src plugins tests   # prints nothing
+date -u +%FT%TZ
 ```
 
 #### Amendments
 
-pending
+none
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
