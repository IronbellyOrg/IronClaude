8c9760bdbacbcd2a614310b9d78045719053da22
Review one task for spec compliance.

Task brief: Task 3: Add the marker rule to the issue launch prompt (depends on Task 2). Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: add the marker rule to the `common` block (after the "Only the coordinator writes to an issue" paragraph near line 22) so every level, stage and round carries it: when the agent needs the owner or the coordinator it ends the message with a line that starts `DECISION NEEDED:` and the ask id. Change the `worktree` block's "print its path and the words `Waiting for approval`" sentence (near line 31) so the approval wait is also a `DECISION NEEDED:` line. Check `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` `prompt` still keeps the `common` block in every assembled prompt and adjust its docstring (near lines 35 to 40) only if the block list changed.
Acceptance criteria:
- T3.AC1: A prompt assembled by `orca_worktree.py prompt` for every level (`worktree`, `full`), with and without `--submit`, and for each stage block contains exactly one copy of the marker rule.
- T3.AC2: `tests/skills/test_launch_prompt_handoff.py` (including `test_c9_block_order_is_pinned`) and `tests/skills/test_issue_orca_worktree.py` pass; the assertion at `tests/skills/test_issue_orca_worktree.py` line 1179 about `Waiting for approval` is updated to the new text.
Context for the reviewer (paths relative to /home/coder/workspaces/worktrees/IronClaude/issue-980): the decision record `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/brainstorm-decision.md` says the ask id is built from the transcript and never typed by the worker, so the rule says "Never type an ask id" and the id format is in the contract (WC-19, `src/superclaude/core/WORKER-CONTRACT.md`). The `Waiting for the coordinator` line of the `implementworktree` block is deliberately left for Task 9 (its test pin at test_issue_orca_worktree.py:1317 is unchanged). Evidence logs: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-181322/artifacts/t3-render-check.log` (24 renders over level x submit x stage, 0 bad) and `.../artifacts/t3-test.log`. `render_prompt` is the function behind `prompt`; the docstring block list is unchanged, so no docstring edit was needed.
Global constraints: The plan's `## Constraints` section (verbatim):
- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.
Owner ruling of 2026-12-02 ("980 Decision: Go with A", recorded in ./artifacts/brainstorm-decision.md section 9): the relay command with its ask ledger, the installer and the pilot case C0 are added as named parts of Tasks 11 and 13 (the plan file is hash-pinned); the delivery limit is 10 minutes on both channels, 15 when degraded.
Start sha: 8c9760bdbacbcd2a614310b9d78045719053da22
Diff against the start snapshot: Full diff (tracked files; no untracked files in the touched set):
```diff
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
index d329188d3..cbb38ba4f 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
@@ -21,6 +21,8 @@ Never merge anything, and never push to `master` or `main`.
 
 Only the coordinator writes to an issue, a label or a Project. You never post an issue comment, never change an issue, a label or a Project field, and never run the coordinator's completion step; you report only through your result file (the last step below).
 
+Marker rule: whenever you need a decision, an approval or an answer from the owner or the coordinator, end that message with one line that starts exactly `DECISION NEEDED:` at the start of the line, followed by the question and, for a choice, the options. Never type an ask id; it is built from your transcript. Where you have a Dispatch, still ask with the preamble's `ask` and put the same line first in the body. A grey suggestion, the startup placeholder and text typed into the prompt are not asks.
+
 Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.
 
 At the start of every stage, including a stage a person tells you in this session to begin, first delete `.dev/issues/<N>/result.md` if it exists, then write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.
@@ -28,7 +30,7 @@ At the start of every stage, including a stage a person tells you in this sessio
 <!-- block:worktree -->
 Level: worktree. Follow the steps of `next-steps.md` up to the line `Plan boundary: after step <K>` (the number after `after step` is the last step you may run before a human approves). If the line reads `Plan boundary: before step 1`, there is nothing to run yet. Do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`.
 
-When the plan exists, print its path and the words `Waiting for approval`, then wait. A human approves only by running the printed implement command in this session, a prompt whose first line starts `/sc:implement`, `/sc:task` or `/task`. After that, run the remaining steps, still with no commit, no push and no `/sc:pr-submit`.
+When the plan exists, print its path, then end the message with the marker line `DECISION NEEDED: approve the plan at <path>?` and wait. A human approves only by running the printed implement command in this session, a prompt whose first line starts `/sc:implement`, `/sc:task` or `/task`. After that, run the remaining steps, still with no commit, no push and no `/sc:pr-submit`.
 
 Two exceptions. For the stage `plan`, write `.dev/issues/<N>/result.md` before you print any wait line; the stage has no wait for implementation approval beyond that written result. For the stage `implement`, you run no implement step yourself (the launch guard would refuse it); the `implement` block below says what to do instead.
 
diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index 24158c09f..2e8d47eca 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -1176,7 +1176,8 @@ def test_pr1_prompt_levels_keep_only_their_own_block(tmp_path: Path) -> None:
     worktree, full = worktree_out.read_text(), full_out.read_text()
     assert "Level: worktree." in worktree and "Level: full." not in worktree
     assert "Level: full." in full and "Level: worktree." not in full
-    assert "Waiting for approval" in worktree and "Waiting for approval" not in full
+    wait_line = "DECISION NEEDED: approve the plan at <path>?"
+    assert wait_line in worktree and wait_line not in full
     assert "owner asked for the commit" not in worktree + full
 
 
```
Codegraph context: index_state fresh, checked_at 2026-12-02T19:06:16Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-980; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: the template is read by `render_prompt` in orca_worktree.py (unchanged) and pinned by tests/skills/test_issue_orca_worktree.py and tests/skills/test_launch_prompt_handoff.py (both run, see t3-test.log).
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
