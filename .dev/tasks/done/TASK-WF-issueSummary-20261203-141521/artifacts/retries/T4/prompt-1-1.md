a1e65da65b4935833df90c37672b871416311789
Review one task for spec compliance.

Task brief: ## Task 4: Pin the corrected manual-launch sentence

Depends on: Task 3

Add one test to `tests/skills/test_issue_protocol.py`, next to `test_st9_final_output_lists_the_launch_results_and_every_launch_code` (line 592), that reads `refs/claim.md` through the existing `_text(REFS / "claim.md")` helper and asserts the new clause of Task 3 (the phrase naming the Pipeline value plus the `Approved` approval, and "never pass `--submit` by hand"). Use a mutation inside the test: the text with that clause removed must not satisfy the assertion.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_protocol.py -q` passes with the new test.
- Reverting the Task 3 clause to the old reason makes the new test fail.

AC ids: T4.AC1 = bullet 1; T4.AC2 = bullet 2
Global constraints: - Text only. `src/superclaude/cli/issue_pipeline/handoff.py` (`SUBMIT_AUTHORIZED = True`) and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` keep their behavior; no code change.
- The corrected text must not widen approval: the Full Submit go stays limited to a governed work agent at level `full-submit` running `/sc:pr-submit --monitor 3` in its own top-level session; every other worker and the coordinator stay barred, and a merge, a force push and a push to the default or a protected branch stay uncovered.
- Edit `src/superclaude/` sources only; never stage or edit anything under `.claude/` (run `make sync-dev` only if a later step needs the dev copy).
- Find each sentence by its content, because the line numbers in the issue have moved.
Start sha: a1e65da65b4935833df90c37672b871416311789
Diff against the start snapshot: diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 15b4cf68c..75614f32a 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -609,6 +609,23 @@ def test_st9_final_output_lists_the_launch_results_and_every_launch_code():
         assert code in claim and code in _text(SKILL), code
 
 
+_MANUAL_SUBMIT_BAN = (
+    "never pass `--submit` by hand: the Full Submit go is the owner's Pipeline value "
+    "plus an approval in the `Approved` field for that issue, only the governed agent "
+    "that the coordinator starts from the handoff carries it, and a hand launch has "
+    "no such go"
+)
+
+
+def test_the_manual_submit_ban_in_claim_md_names_the_missing_go_not_only_the_coordinator():
+    claim = _text(REFS / "claim.md")
+    assert _MANUAL_SUBMIT_BAN in claim
+    # the old reason (who starts the agent) alone no longer carries the ban
+    assert "the coordinator starts level `full-submit` through the handoff duty" not in claim
+    # mutation: without the clause the check must fail
+    assert _MANUAL_SUBMIT_BAN not in claim.replace(_MANUAL_SUBMIT_BAN, "")
+
+
 def test_st9_launch_result_file_is_documented_for_launched_and_failed():
     for path in (REFS / "claim.md", SKILL):
         lines = [ln for ln in _text(path).splitlines() if "launch-result.json" in ln]


Codegraph context:
index_state: fresh
checked_at: 2026-12-03T14:18:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1144
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1144
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep, floor): the new test reads src/superclaude/skills/sc-issue-protocol/refs/claim.md (changed by T3) through the existing _text and REFS helpers; no other test reads the new constant.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
