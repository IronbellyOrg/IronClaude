092ee6e924909c7d832943e4c04a933fa1a55f90
Review one task for spec compliance.

Task brief: ## Task 5: Add one drift test for a changed .dev/ file

Depends on: Task 4

In `tests/skills/test_post_release_anchor.py`, next to `test_drift_lists_what_reached_the_head_after_the_docs_commit_grouped`, add one test that uses the existing `_drift_repo` and `_drift` helpers: after the docs commit, change one file under `.dev/` (for example `.dev/issues/9/notes.md`) and one file `src/app.py`, commit, run `_drift`, and assert that the `.dev/` file is not in the listed paths and that `changed` is `1`. No new helper and no new test file.

Acceptance criteria (ids T5.AC1, T5.AC2, ... in bullet order):
- The new test passes with the Task 4 change and fails without it (the `.dev/` file would be listed and `changed` would be `2`).
- `uv run pytest tests/skills/test_post_release_anchor.py tests/skills/test_post_release_contract.py tests/skills/test_post_release_resolve.py -v` passes.
Global constraints: - Build small: no new module, no new script, no new test file, no new rules file. Every removal is one the issue lists; remove nothing else.
- Edit the source of truth under `src/superclaude/skills/sc-post-release-protocol/`. The skill has no copy under `plugins/superclaude/` and no `.claude/` copy is staged.
- The rest of the helper pattern stays: helpers read, one step merges their findings, writers edit after the plan.
- One small test for the new behaviour, added to an existing test file. No test pins the wording of prose that stays.
- Plain English in every changed text, no em or en dashes.
Start sha: 092ee6e924909c7d832943e4c04a933fa1a55f90
Diff against the start snapshot: diff --git a/tests/skills/test_post_release_anchor.py b/tests/skills/test_post_release_anchor.py
index 6b9230e71..1deb350cf 100644
--- a/tests/skills/test_post_release_anchor.py
+++ b/tests/skills/test_post_release_anchor.py
@@ -485,6 +485,16 @@ def test_drift_lists_what_reached_the_head_after_the_docs_commit_grouped(tmp_pat
     assert not [p for p in paths if p[-1].startswith("docs/testing/v2.0.0/")]
 
 
+def test_drift_lists_nothing_for_a_changed_dev_file(tmp_path):
+    repos, prep, docs = _drift_repo(tmp_path)
+    _write(repos, ".dev/issues/9/notes.md", "working record\n")
+    _write(repos, "src/app.py", "x = 2\n")
+    _commit_all(repos, "fix: one real file and one working record")
+    word, fields, paths = _drift(repos)
+    assert word == "DRIFT_OK" and fields["changed"] == "1"
+    assert paths == [["M", "code", "src/app.py"]]
+
+
 def test_drift_with_nothing_after_the_docs_commit_is_ok_with_zero_paths(tmp_path):
     repos, prep, docs = _drift_repo(tmp_path)
     word, fields, paths = _drift(repos)


Codegraph context: index_state: unavailable (graph:unlisted); call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: readers of the ref files outside the touched set are tests/skills/test_post_release_contract.py, tests/skills/test_release_prep_runs_post_release.py and tests/unit/test_cli_install.py (file list only); they are context, not a wider scope.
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
