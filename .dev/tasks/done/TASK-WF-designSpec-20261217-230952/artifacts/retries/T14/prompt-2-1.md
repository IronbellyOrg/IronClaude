b85c1aed3839d8baefdeabbba87719101c76b9aa
Review one task for spec compliance.

Task brief: ## Task 14: Amend WC-20 at its five edit sites and update its test pins

Depends on: Task 9

Edit `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` as in design section 3.6 (WC-20 amendment), with these final words; every changed line keeps the literal `DECISION NEEDED:`. In `WORKER-CONTRACT.md` line 73: the heading becomes `**WC-20. A worker that needs the owner or the coordinator ends its message with an ask block.**`; the sentence becomes the following (this is the new marker sentence that the launch prompt carries word for word):

```text
end that message with an ask block whose first line starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options.
```

then one added sentence `The lines under the marker follow the ask block of `~/.claude/output-styles/pragmatic.md`, section Decision requests.`, then the existing sentence `The launch prompt carries this same sentence word for word, and a test keeps the two equal.`, and last `This is the line the sweep matches; besides a file whose frontmatter holds `ask_format: 1`, nothing else counts as an ask, so a worker never relies on free text.` Line 75: the id list adds `ask1:<session id>:tu:<tool use id>#<n>` for an ask found in a file write. Line 152 (S14): `whose last turn ends in an ask block that starts with a `DECISION NEEDED:` line (WC-20)`. In `launch-prompt.md` line 24: the same sentence as the contract, word for word. Update the pins: `tests/skills/test_worker_contract.py` lines 334 and 335 (heading and sentence) and 349 (the S14 paragraph) change to the new words while 336 and 347 stay; in `tests/skills/test_launch_prompt_handoff.py` the constant `MARKER_SENTENCE` (lines 240-243) becomes the new sentence and the regular expression at line 273 becomes `end that message with an ask block .*? the options\.`. The four mutation cases at lines 277-291 must still fail on a paraphrase because the sentence keeps `DECISION NEEDED:`, `starts exactly` and `at the start of the line`.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_launch_prompt_handoff.py -v` passes, and the contract and the launch prompt template each hold the new sentence exactly once.
- The 11 other files that copy the old sentence (listed in design section 3.6 and FR-060 of the design's source spec) are not edited: `git diff --name-only` shows none of them.
- Dependents checked: `tests/skills/test_worker_contract.py:2040-2070` (the literal-drop test) passes unchanged.

AC ids (source order):
T14.AC1: `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_launch_prompt_handoff.py -v` passes, and the contract and the launch prompt template each hold the new sentence exactly once.
T14.AC2: The 11 other files that copy the old sentence (listed in design section 3.6 and FR-060 of the design's source spec) are not edited: `git diff --name-only` shows none of them.
T14.AC3: Dependents checked: `tests/skills/test_worker_contract.py:2040-2070` (the literal-drop test) passes unchanged.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: b85c1aed3839d8baefdeabbba87719101c76b9aa
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index d59947ace..88644f4f2 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -70,9 +70,9 @@ These bind the top-level session that received the dispatch preamble. This secti
 - **WC-12. Coordinator follow-ups are pulled, not pushed.** The worker runs the preamble's `check` at natural checkpoints and once before `worker_done`; if `check` returns `consumer_fenced` it stops without sending `worker_done`. Commands need no change for this. When `check` returns a batch, the worker handles every message in it before acknowledging the batch. For each coordinator message that answers or directs it, the worker first sends `status` with a body starting `ack <message_id> applied|queued|refused`, then acts. A message ID already applied gets only `ack <message_id> applied (duplicate)`.
 - **WC-13. No Orca fan-out from the worker session.** The worker's top-level session never calls `worker-start`, `dispatch` or `task-create`, Orca's low-level dispatch, or `orca-cli` `worktree create --agent` or `agent launch`, at any depth setting. Work it finds that needs another worker is stated in its `worker_done` body; the coordinator decides (section 4).
 - **WC-14. No turn ends between chain steps.** The worker session ends its turn only after `worker_done`, while blocked in the preamble's `ask`, or on `consumer_fenced`. The one exception is a coordinator interrupt that asks for a handoff (the S6 nudge, section 4): the worker writes its handoff file (WC-15), then ends its turn without `worker_done`. When a `Command:` line finishes, the next action in the same turn is the next `Command:` line, or the WC-5 steps after the last one.
-- **WC-20. A worker that needs the owner or the coordinator ends its message with the marker line.** Decision of the owner, 2026-12-02 (issue 980). Any worker session, with or without a Dispatch, that needs a decision, an approval or an answer from the owner or the coordinator must end that message with one line that starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options. The launch prompt carries this same sentence word for word, and a test keeps the two equal. This is the line the sweep matches; nothing else counts as an ask, so a worker never relies on free text.
+- **WC-20. A worker that needs the owner or the coordinator ends its message with an ask block.** Decision of the owner, 2026-12-02 (issue 980). Any worker session, with or without a Dispatch, that needs a decision, an approval or an answer from the owner or the coordinator must end that message with an ask block whose first line starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options. The lines under the marker follow the ask block of `~/.claude/output-styles/pragmatic.md`, section Decision requests. The launch prompt carries this same sentence word for word, and a test keeps the two equal. This is the line the sweep matches; besides a file whose frontmatter holds `ask_format: 1`, nothing else counts as an ask, so a worker never relies on free text.
   - Where a Dispatch is bound the worker still asks with the preamble's `ask` (WC-3, WC-14) and puts the same line first in the ask body. The marker adds a second channel; it never replaces `ask`.
-  - One id per ask across both channels. The id is built from the worker's own transcript and the worker never types or invents one: `ask1:<session id>:rec:<assistant record uuid>#<n>` for the n-th marker line of a record, and `ask1:<session id>:tu:<tool use id>` for an interactive selection or an `ask` call. An optional `[ask_id=<alias>]` at the end of the marker line is stored as an alias only, never as the id. An ask seen on the Dispatch channel and by polling is one question.
+  - One id per ask across both channels. The id is built from the worker's own transcript and the worker never types or invents one: `ask1:<session id>:rec:<assistant record uuid>#<n>` for the n-th marker line of a record, and `ask1:<session id>:tu:<tool use id>` for an interactive selection or an `ask` call, and `ask1:<session id>:tu:<tool use id>#<n>` for an ask found in a file write. An optional `[ask_id=<alias>]` at the end of the marker line is stored as an alias only, never as the id. An ask seen on the Dispatch channel and by polling is one question.
   - A grey suggestion, the startup placeholder and text typed into the prompt are screen state, not asks; they need no marker and never match it. The same words inside a quote, a code fence or a tool result are not a marker.
 - **WC-15. Context-safe reading and handoff files.** The worker reads files of unknown size and prior reports, logs and transcripts in pieces of at most 80 lines and never rereads a whole prior report. After each `Command:` line, whatever its outcome, the worker session writes `<report-dir>/handoff/<n>-<command>.md` (at most 40 lines: the command line, the Task ID and Dispatch ID, `worker_status`, deliverable paths, decisions, applied message IDs, the next `Command:` line) and lists it in `artifacts`.
 - **Heartbeats.** The worker session sends heartbeats at the cadence its preamble sets, using the preamble's own command; it sends none while blocked in `ask` or `check --wait`, and a subagent never sends one (WC-7). Each heartbeat carries a progress token, in the heartbeat's subject or phase text, or a `status` body line: the current `Command:` line index and a count that rises only when on-disk progress rises (WC-15), plus `expect_silence_min` before a step expected to outlast the cadence. A heartbeat whose token has not changed is evidence that the process exists, not that the work is progressing. Command steps keep each blocking wait short enough for this (WC-10).
@@ -149,7 +149,7 @@ These are the v1 liveness rules. Every time and cap below is a starting value, n
 - A semantic change is a substantive change of the progress token, the contract file or the transcript content. A message arrival or a repeated identical read is not one.
 - Starting values: startup grace 10 minutes; a read-only probe after 10 minutes with no semantic change; a named state or an L5 report by 15 minutes after the last semantic change; an unreachable report after 10 minutes of continuous `unverifiable`.
 
-**Terminal asks (S14).** A worker terminal whose last turn ends in a `DECISION NEEDED:` line (WC-20), or that stops at a pending interactive selection (an `AskUserQuestion` with no result yet), and whose ask id has no later answer, is state S14. It applies to every open worker terminal, with or without a Dispatch, including a session a person started.
+**Terminal asks (S14).** A worker terminal whose last turn ends in an ask block that starts with a `DECISION NEEDED:` line (WC-20), or that stops at a pending interactive selection (an `AskUserQuestion` with no result yet), and whose ask id has no later answer, is state S14. It applies to every open worker terminal, with or without a Dispatch, including a session a person started.
 
 - **Delivery limit: 10 minutes on both channels** (15 minutes when degraded), measured from the time of the marker record, or of the selection's tool use, to an owner-visible relay. The relay is a message to the person whose first line is `[ASK-RELAY] <ask id>`, followed by the question word for word and, for a selection, every option label in the order shown. A message that only reached a mailbox, or a line in a report nobody read, is not a relay.
 - The coordinator never answers an S14 ask by assumption and never treats it as covered by an earlier grant, ruling or approval. Only the person's own answer (WC-3, WC-17) settles it. A person-started session is never messaged (WC-16); its ask goes to the person only. Standing order O4 does not reach it: a worker's permission prompt and a DECISION NEEDED line still go to the person.
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
index 3f419791b..4549a538c 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
@@ -21,7 +21,7 @@ Never merge anything, and never push to `master` or `main`.
 
 Only the coordinator writes to an issue, a label or a Project. You never post an issue comment, never change an issue, a label or a Project field, and never run the coordinator's completion step; you report only through your result file (the last step below).
 
-Marker rule: whenever you need a decision, an approval or an answer from the owner or the coordinator, end that message with one line that starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options. Never type an ask id; it is built from your transcript. Where you have a Dispatch, still ask with the preamble's `ask` and put the same line first in the body. A grey suggestion, the startup placeholder and text typed into the prompt are not asks.
+Marker rule: whenever you need a decision, an approval or an answer from the owner or the coordinator, end that message with an ask block whose first line starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options. Never type an ask id; it is built from your transcript. Where you have a Dispatch, still ask with the preamble's `ask` and put the same line first in the body. A grey suggestion, the startup placeholder and text typed into the prompt are not asks.
 
 Claimed-session asks: The agent that the coordinator starts for a claimed issue with `worker-start` is bound to the project's one Run, so an ask it sends with the preamble's `ask` arrives in the coordinator's inbox; a session without a live Dispatch, the claim session included, has no `ask` and ends its message with the marker line instead. An ask reaches the owner within 10 minutes of the message that holds it (15 minutes when degraded), on the push channel and on the polling channel alike.
 
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 14ec259c2..3751e4140 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2547,7 +2547,9 @@ STAGE_TEXT_PINS = {
             # text is unchanged. The previous digest was 099377a5b98978b9460e2dcfc59dc1b7a7bd0754c3ce40116441b67d9676a583.
             # The issue 1078 follow-up added the Ruling halt: paragraph to the common block; the card-moving
             # text is unchanged. The previous digest was b38f52cd0fe57c7fd0c963c0f03367eeac851b5256d91ff23c43eeef25efd93a.
-            "084214b0367274d9c1d8bc40bbfae820aa9dd541e8cb8fd72449ac40789ec1c0",
+            # Issue 1298 changed the marker sentence of the common block (an ask block, not one line);
+            # the card-moving text is unchanged. The previous digest was 084214b0367274d9c1d8bc40bbfae820aa9dd541e8cb8fd72449ac40789ec1c0.
+            "f60254b8c4e90372d66bde37a89b13c855636623c343e0f88e3f8bf6f6f0587e",
         ),
     ],
 }
diff --git a/tests/skills/test_launch_prompt_handoff.py b/tests/skills/test_launch_prompt_handoff.py
index 3399f766c..d06ed8186 100644
--- a/tests/skills/test_launch_prompt_handoff.py
+++ b/tests/skills/test_launch_prompt_handoff.py
@@ -238,8 +238,9 @@ def test_c9_secrets_line_in_every_prompt_equals_the_contract(level, submit, stag
 # Issue 980: the marker rule of the `common` block. MARKER_SENTENCE is the one sentence
 # that the worker contract (WC-20) and the launch prompt both carry word for word.
 MARKER_SENTENCE = (
-    "end that message with one line that starts exactly `DECISION NEEDED:` at the "
-    "start of the line, followed by the question and, for a choice, the options."
+    "end that message with an ask block whose first line starts exactly "
+    "`DECISION NEEDED:` at the start of the line, followed by the question and, "
+    "for a choice, the options."
 )
 MARKER_PARAGRAPH_START = "Marker rule: whenever you need a decision"
 
@@ -270,7 +271,9 @@ def test_marker_sentence_in_the_prompt_equals_the_contract():
     assert template.count(MARKER_SENTENCE) == 1
     rendered = _render("worktree", False)
     for text in (contract, template, rendered):
-        found = re.findall(r"end that message with one line .*? the options\.", text)
+        found = re.findall(
+            r"end that message with an ask block .*? the options\.", text
+        )
         assert found == [MARKER_SENTENCE]
 
 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 35dbc9f9f..32ba9fc62 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -331,8 +331,8 @@ RULE_PHRASES = {
     "ask-marker-worker": (
         "WC-20",
         [
-            "**WC-20. A worker that needs the owner or the coordinator ends its message with the marker line.**",
-            "must end that message with one line that starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options.",
+            "**WC-20. A worker that needs the owner or the coordinator ends its message with an ask block.**",
+            "must end that message with an ask block whose first line starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options.",
             "The launch prompt carries this same sentence word for word, and a test keeps the two equal.",
             "One id per ask across both channels.",
             "the worker never types or invents one",
@@ -346,7 +346,7 @@ RULE_PHRASES = {
             "| S14 terminal ask |",
             "The transcript tail shows a `DECISION NEEDED:` line in the last assistant text",
             "within the delivery limit of 10 minutes (15 when degraded)",
-            "**Terminal asks (S14).** A worker terminal whose last turn ends in a `DECISION NEEDED:` line (WC-20)",
+            "**Terminal asks (S14).** A worker terminal whose last turn ends in an ask block that starts with a `DECISION NEEDED:` line (WC-20)",
             "**Delivery limit: 10 minutes on both channels**",
             "The coordinator never answers an S14 ask by assumption and never treats it as covered by an earlier grant",
             "**One ask, one relay.** The ask id is the dedupe key (WC-20).",


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. This is the re-review after the one fix pass. The fix pass changed no file: the only change that would remove finding F1.1 is to drop the digest update in tests/skills/test_issue_protocol.py, and then that test (a pin of the sha256 of the whole launch prompt, which Task 14 must change) fails and `make test` of Task 29 fails. The reviewed tree is therefore the tree of the first review. Everything else is as in the first review: the contract and launch prompt edits, the pins in tests/skills/test_worker_contract.py and tests/skills/test_launch_prompt_handoff.py (1660 passed together), tests/skills/test_issue_protocol.py (392 passed with the new digest), none of the 11 other files that copy the old sentence in `git diff --name-only`. The extra path is recorded in /home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/allowed-list-differences.md.
Delta diff from the previous reviewed tree (empty on the first review): (empty diff)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_issue_protocol.py:2547-2551 anchor="Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate." chk=n,n,n,y family=allowed-list-gap fix=Do not revert the digest bump, because the whole-file pin fails without it. Add `tests/skills/test_issue_protocol.py` to the Task 29 allowed list, which is the amendment already recorded in `.dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/artifacts/allowed-list-differences.md`. covers="a path outside that list fails the gate" first=A1 origin=new: The pin update is a mechanical, forced and documented change. The digest matches the file on disk and 392 tests in that file pass. Literally, though, the path is absent from the Task 29 allowed list (the list has `tests/skills/test_worker_contract.py` and `tests/skills/test_launch_prompt_handoff.py` but not this file), so the gate fails unless the plan list is amended. This is a plan-list defect, not a defect in the code.
Saved-probe re-check hit locations (may be empty): family allowed-list-gap (grep -n -F -e test_issue_protocol .dev/tasks/to-do/TASK-WF-designSpec-20261217-230952/TASK-WF-designSpec-20261217-230952.md): 0 hits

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
