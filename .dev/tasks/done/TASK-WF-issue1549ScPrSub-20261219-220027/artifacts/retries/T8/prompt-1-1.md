c9fd6673d37df19fdc354dd5b823a5e2c3bc16e2
Review one task for spec compliance.

Task brief: 
## Task 8: Remove the prose pins this change breaks in `test_merge_guard_protocol.py`

Depends on: Task 6, Task 7

In `tests/pr_submit/test_merge_guard_protocol.py`, delete only what the new text makes false and add nothing: the phrase `"There is no bounded wait"` in `test_the_security_review_row_names_its_four_values_and_holds_any_other` (line 245); the `"review_pending"` and `"rereview_pending"` entries of the reason list in `test_every_reason_the_ref_names_is_returned_by_the_module` (lines 349 to 350), which the module no longer returns; and the assertion `"every other exit leaves the PR held as a draft" in final` (line 824), together with any other assertion on text Tasks 6 and 7 removed (find them by running the file).

Acceptance criteria:
- T8.AC1: `uv run pytest tests/pr_submit/test_merge_guard_protocol.py` passes, and no new prose assertion was added.

Global constraints: 
- Build small (Clay's order, in the source): reuse, delete first, no new wait loop, timer, flag, script, rules file or reference page; one small test per behaviour in the existing test file; no test that pins the wording of skill prose; no per-verb tables in prose. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- `FinalEvidence` keeps its fields and `final_release_decision` keeps its signature. The only new code symbol is one small helper that names the last commit Codex reviewed.
- Plain English in every changed text; no em or en dashes. The only `CHANGELOG.md` heading added starts with `Fixed:`.
- Edit `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`. `--frozen-head` runs never toggle the draft and stay as they are.

Start sha: c9fd6673d37df19fdc354dd5b823a5e2c3bc16e2
Diff against the start snapshot: 
diff --git a/tests/pr_submit/test_merge_guard_protocol.py b/tests/pr_submit/test_merge_guard_protocol.py
index 5a22b962a..6c339c48d 100644
--- a/tests/pr_submit/test_merge_guard_protocol.py
+++ b/tests/pr_submit/test_merge_guard_protocol.py
@@ -181,7 +181,7 @@ def test_the_final_release_is_the_only_release_and_runs_after_wave_8b_and_the_ci
     text = _text()
     final = _subsection("Final release")
     assert "the only place where the skill makes a ready call" in final
-    assert "CI is clean" in final and "`mergeable` re-read" in final
+    assert "`mergeable` re-read" in final
     assert final.index("Disposition replies (Wave 8b)") < final.index("**Decide**")
     assert final.index("**Evidence.**") < final.index("**Decide**")
     assert "Retry once" in final and "`changed: false`" in final
@@ -242,7 +242,6 @@ def test_the_security_review_row_names_its_four_values_and_holds_any_other():
         "one fresh comment poll taken right before the evidence is built",
         "`codex-security-review:v1` marker",
         "full `headSha` names the live head",
-        "There is no bounded wait",
         # the fresh poll is also read for open bot threads, which the marker helper ignores
         "`codex_security_review` reads comments and ignores threads",
         "`fresh_poll_evidence(payload, contract, current_head_sha=<live head>, logged_unanswered=<the run-log count>, dispositioned_thread_ids=<the run log's resolved_thread_ids>)`",
@@ -346,8 +345,6 @@ def test_every_reason_the_ref_names_is_returned_by_the_module():
         "ci_green_sha_unknown",
         "push_unconfirmed",
         "redraft_without_progress",
-        "review_pending",
-        "rereview_pending",
         "threads_blocking",
         "threads_unanswered",
         "finalized_resume",
@@ -821,7 +818,6 @@ def test_the_final_release_text_in_skill_md_states_once_after_the_ci_wait():
         "the final release happens once, after the CI wait and the `mergeable` re-read"
         in final
     )
-    assert "every other exit leaves the PR held as a draft" in final
     assert "`source=post_ready`" in final and "no state change" in final
     assert "never merges and never enables auto-merge" in final
     skill = _skill()
@@ -1248,7 +1244,6 @@ def test_the_rules_for_unknown_are_stated():
     probe = _section("Probe table")
     assert "`ready_starts_review: unknown` is treated as `yes`" in probe
     assert "`draft_trigger: unknown` posts the initial trigger once" in probe
-    assert "`no` posts nothing and holds with the stream named" in probe
     assert "Auto-merge after a conversion to draft is unverified" in probe
     assert "a draft is a workflow barrier, not a universal lock" in probe
 

Codegraph context:
index_state=fresh checked_at=2026-12-19T22:06:26Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1549 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1549
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task changes tests only (no symbol). Dependents: none; the edited test file is read by pytest only. Tasks 1 to 7 changed the text and module these pins checked.

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (none)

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
