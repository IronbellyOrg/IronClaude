7c3976356db01017982e4f409399e86925c442ec
Review one task for spec compliance.

Task brief: ## Task 6: Add a text test for the design's F12 row and baseline declaration

Depends on: Task 5

In `tests/skills/test_worker_contract.py`, beside `test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_the_pipeline`, add one test that reads `docs/designs/issue-closeout-coordinator-route.md` and asserts: line 3 names the exception for F12, the F12 row names commit `27e91dc2d3e70d3da4e1c62e165f54983313793e`, and the text "(this branch)" no longer appears in the F12 row. Add a mutation inside the test (the row with the commit name replaced by "this branch") that must fail the assertion.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_issue_protocol.py -q` passes.
- Putting "(this branch)" back into the F12 row makes the new test fail.
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_issue_protocol.py -q` ends with no failure (B1).

AC ids: T6.AC1 = bullet 1; T6.AC2 = bullet 2; T6.AC3 = bullet 3
Global constraints: - Text only. `src/superclaude/cli/issue_pipeline/handoff.py` (`SUBMIT_AUTHORIZED = True`) and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` keep their behavior; no code change.
- The corrected text must not widen approval: the Full Submit go stays limited to a governed work agent at level `full-submit` running `/sc:pr-submit --monitor 3` in its own top-level session; every other worker and the coordinator stay barred, and a merge, a force push and a push to the default or a protected branch stay uncovered.
- Edit `src/superclaude/` sources only; never stage or edit anything under `.claude/` (run `make sync-dev` only if a later step needs the dev copy).
- Find each sentence by its content, because the line numbers in the issue have moved.
Start sha: 7c3976356db01017982e4f409399e86925c442ec
Diff against the start snapshot: diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index a91ddcf71..f93caf734 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4458,6 +4458,31 @@ def test_the_push_rule_names_full_submit_and_grants_the_coordinator_nothing_on_t
             ), sentence
 
 
+_F12_COMMIT = "27e91dc2d3e70d3da4e1c62e165f54983313793e"
+
+
+def _f12_names_its_commit(opening: str, f12: str) -> bool:
+    return (
+        "except row F12" in opening
+        and _F12_COMMIT in opening
+        and _F12_COMMIT in f12
+        and "this branch" not in opening
+        and "this branch" not in f12
+    )
+
+
+def test_the_closeout_design_names_the_commit_of_its_f12_line_numbers():
+    lines = (_REPO / "docs/designs/issue-closeout-coordinator-route.md").read_text(
+        encoding="utf-8"
+    ).splitlines()
+    opening = lines[2]
+    f12 = next(ln for ln in lines if ln.startswith("| F12 |"))
+    assert _f12_names_its_commit(opening, f12)
+    # mutation: the old "this branch" wording in the F12 row must fail the check
+    assert not _f12_names_its_commit(opening, f12.replace(_F12_COMMIT, "this branch"))
+    assert not _f12_names_its_commit(opening.replace("except row F12", "except none"), f12)
+
+
 def test_owner_records_are_given_in_chat_and_recorded_by_the_agent():
     text = _contract()
     assert "still written by the owner" not in text


Codegraph context:
index_state: fresh
checked_at: 2026-12-03T14:18:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1144
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1144
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep, floor): the new test reads docs/designs/issue-closeout-coordinator-route.md (changed by T5); no other test reads the new helper.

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
