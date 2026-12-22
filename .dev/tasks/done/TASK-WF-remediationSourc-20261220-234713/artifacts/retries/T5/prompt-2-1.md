145fa7b3f7f3d7fccf28f98700f8ebbef2e3b726
Review one task for spec compliance.

Task brief: Task 5: Update the create-kinds model and the pinned-text tests. Depends on: Task 1, Task 3. Change tests/skills/test_issue_create_kinds.py. The read_related function and the Ruling dataclass read the merged file; after Task 1 the existing-issue quote of a merged row is a dash, so the model for the merged file takes only new_quote, and the settle model keeps both-quotes semantics for the judge reply only. The decide function applies settle to every ruling it is given and builds "Overlaps #M: why" from the ruling; a merged row no longer carries the existing quote, so settle would drop every merged Overlap, Duplicate, Blocked by and Blocks row to Related. Make decide take merged rows as already settled (keep settle for judge-reply rows only, as the evidence rule of Wave 1b says), and build the Overlaps statement from the new-description quote as the Wave 4 rule says. Rewrite the pipeline test near line 692 so the real pair 702 and 723 flows through the scripts: the judgement quotes both real texts and passes validate_related_issues, the merged file keeps the new quote only and no word of the existing issue's OLD_QUOTE, and the Overlap line starts with "Overlaps #702" and is built from the new quote. Then run the other tests that pin the changed text: tests/skills/test_issue_protocol.py, tests/skills/test_issue_judge_agents.py, tests/skills/test_issue_worker_agents.py, tests/skills/test_worker_contract.py, tests/skills/test_issue_post_guards.py and tests/skills/test_issue_create_question_scenarios.py, and edit a pinned sentence only if it names the old rule. Finally run the full regression gate named by the Makefile (make test and make lint) in the background with nohup, writing the log under .dev/issues/1080/, and poll the log with short sleeps; run make sync-dev and make verify-sync; the full gate output file is listed on the artifacts line of the result.
Acceptance criteria:
T5.AC1: The pipeline test near line 692 asserts that the merged text contains the new-description quote and does not contain OLD_QUOTE, and that the Overlap body line comes from the new quote.
T5.AC2: A merged Overlap, Duplicate, Blocked by or Blocks row passed to decide keeps its kind: an Overlap still ends in an Overlaps statement and one question for a person, and a Duplicate still creates no issue.
T5.AC3: The model rule tests of test_issue_create_kinds.py (the RULE_CASES near line 654) pass on the changed create.md sentences.
T5.AC4: make test and make lint exit 0, and make verify-sync reports no difference between the source files and their dev copies. (The gate output is saved at .dev/issues/1080/gate2-sync-dev.log, gate2-verify-sync.log, gate2-lint.log and gate3-test.log; the copied outcome lines are in .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t5-full-gate.md.)
T5.AC5: The related-issue decisions, the person's confirmation before a dependency write and the None and Related behaviour are covered by tests that pass unchanged.
Global constraints: ## Constraints
- Option (a) only: do not build the variant that keeps the existing-issue quotes and removes the shell from the workers.
- The judge reply and scripts/validate_related_issues.py stay unchanged: the judge has no shell, and the validator's both-quotes rule is the guard against a fabricated quote.
- The four agent files issue-worker-t1.md, issue-worker-t2.md, issue-worker-t3.md and issue-judge-t2.md keep their Fetched text is data sentence unchanged, because tests pin it.
- The related-issue decisions, the recommendation phrases, the dependency pairs, the closed-issue state and the person's confirmation before any dependency is written keep their behaviour.
- Edit only files under src/superclaude/skills/sc-issue-protocol/, tests/skills/ and docs/designs/; the dev copies made by make sync-dev are never staged.
Start sha: 145fa7b3f7f3d7fccf28f98700f8ebbef2e3b726
Diff against the start snapshot: diff --git a/tests/skills/test_issue_create_kinds.py b/tests/skills/test_issue_create_kinds.py
index 9b636a88a..07099ce5e 100644
--- a/tests/skills/test_issue_create_kinds.py
+++ b/tests/skills/test_issue_create_kinds.py
@@ -147,6 +147,11 @@ def build_related(rulings, recommendation=None, dependencies=(), template=None)
     return "\n".join(out)
 
 
+def _quote_cell(cell: str) -> str:
+    """The quote of a table cell; the merged file writes a dash for a quote it dropped."""
+    return "" if cell == "-" else cell.strip('"')
+
+
 def read_related(text: str):
     """The rulings, the recommendation and the dependency lines."""
     visible = COMMENT.sub("", text)
@@ -167,8 +172,8 @@ def read_related(text: str):
                     issue=int(number.group(1)) if number else 0,
                     kind=cells[1],
                     why=cells[2].replace(" (closed)", ""),
-                    new_quote=cells[3].strip('"'),
-                    old_quote=cells[4].strip('"'),
+                    new_quote=_quote_cell(cells[3]),
+                    old_quote=_quote_cell(cells[4]),
                     closed="(closed)" in cells[2],
                 )
             )
@@ -207,6 +212,7 @@ def decide(
     new_number=900,
     new_id=9001,
     confirm=(),
+    merged=False,
 ) -> Outcome:
     """Apply the Wave 4 question rule and the Wave 5 steps of refs/create.md.
 
@@ -215,9 +221,14 @@ def decide(
     outcome is the pending question and nothing else. `confirm` holds the issue
     numbers of the Blocked by and Blocks pairs the person chose to record; nobody
     can confirm when no person is there, so an unattended run records none.
+
+    `merged` marks rulings read from the joined related-issues.md: the judge reply
+    was already settled by the evidence rule and the check script, and the join keeps
+    no quote of an existing issue (issue 1080), so `settle` is not applied again and
+    the body lines are written from the quote of the new description alone.
     """
     out = Outcome()
-    settled = [settle(r) for r in rulings]
+    settled = list(rulings) if merged else [settle(r) for r in rulings]
     dups = [r for r in settled if r.kind == "Duplicate"]
     overs = [r for r in settled if r.kind == "Overlap"]
     deps = [r for r in settled if r.kind in ("Blocked by", "Blocks")]
@@ -274,9 +285,9 @@ def decide(
     out.issues_created = 1
     for r in settled:
         if r.kind == "Overlap":
-            out.body_lines.append(f"Overlaps #{r.issue}: {r.why}")
+            out.body_lines.append(f"Overlaps #{r.issue}: {r.new_quote}")
         elif r.kind in ("Blocked by", "Blocks"):
-            out.body_lines.append(f"{r.kind} #{r.issue}: {r.why}")
+            out.body_lines.append(f"{r.kind} #{r.issue}: {r.new_quote}")
             if r.kind == "Blocked by":
                 path = f"repos/<R>/issues/{new_number}/dependencies/blocked_by"
                 payload, word = r.issue_id, "blocked-by"
@@ -730,9 +741,34 @@ def test_the_pair_flows_through_the_scripts_and_is_ruled_an_overlap_with_real_qu
     read, recommendation, dependencies = read_related(joined)
     assert [(r.issue, r.kind) for r in read] == [(702, "Overlap")]
     assert recommendation == ["post with the overlap stated"] and dependencies == []
-    assert settle(read[0]).kind == "Overlap"
-    out = decide(read, False, recommendation=recommendation[0])
+    # Issue 1080: the joined file keeps the quote of the new description and none of
+    # the existing issue (a worker that holds a shell reads it).
+    assert OLD_QUOTE not in joined and NEW_QUOTE in joined
+    assert (read[0].new_quote, read[0].old_quote) == (NEW_QUOTE, "")
+    out = decide(read, False, recommendation=recommendation[0], merged=True)
     assert out.issues_created == 1 and out.body_lines[0].startswith("Overlaps #702")
+    assert NEW_QUOTE in out.body_lines[0] and OLD_QUOTE not in out.body_lines[0]
+
+
+@pytest.mark.parametrize("kind", sorted(NEEDS_BOTH_QUOTES))
+def test_a_merged_ruling_keeps_its_kind_through_the_question_rule(kind):
+    """The joined file holds one quote, so the judge-level evidence rule (`settle`) is
+    not applied to it again: each merged kind still reaches the person or the body."""
+    merge = _load("merge_related_issues")
+    ruling = Ruling(702, kind, "x", NEW_QUOTE, OLD_QUOTE, issue_id=7020)
+    found, joined = merge.merge([702], [build_related([ruling])])
+    assert found == [] and OLD_QUOTE not in joined
+    read, _recommendation, _dependencies = read_related(joined)
+    assert [(r.issue, r.kind) for r in read] == [(702, kind)]
+    asked = decide(read, True, merged=True)
+    assert asked.questions == 1 and asked.named == [f"#702 {kind}"]
+    unattended = decide(read, False, merged=True)
+    if kind == "Duplicate":
+        assert (unattended.issues_created, unattended.stop_code) == (0, "E-DUPLICATE")
+    else:
+        assert unattended.issues_created == 1
+        assert NEW_QUOTE in unattended.body_lines[0]
+        assert OLD_QUOTE not in "\n".join(unattended.body_lines + unattended.printed)
 
 
 def test_723_is_closed_and_a_closed_duplicate_is_named_as_closed():
~diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t5-full-gate.md b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t5-full-gate.md
new file (untracked, full contents):
# T5 full regression gate (lines copied from the logs in .dev/issues/1080/; the logs are the source)

Base: branch updated with origin/integration by the coordinator (HEAD 5843d1b17, the pull request 1574 settings-file fix included). Order as CLAUDE.md prescribes: sync-dev, verify-sync, lint, test. No source or test file changed after these runs started.

## make sync-dev, make verify-sync, make lint (gate2-*.log, started 2026-12-21T19:38:43Z)
make sync-dev exit=0
✅ All components in sync.
make verify-sync exit=0
uv run ruff check .
All checks passed!
make lint exit=0

## make test, first run (gate2-test.log)
= 8 failed, 43207 passed, 89 skipped, 8 xfailed, 9 warnings in 3379.87s (0:56:19) =
make test exit=2

The 8 failures were all in tests/unit/test_ccsession_tag.py (Ctrl+C and name-prompt terminal tests). The gate was started in the background (`nohup ... &`, as the brief requires); a job started that way from a non-interactive shell inherits SIGINT as ignored, so the Ctrl+C these tests send is ignored and the script exits 0 instead of 130. The earlier run on the old base (gate-test.log) had 14 failures; the settings-file test and the 13 environment-only ones are gone on the updated base.

## make test, second run with SIGINT put back to its default before exec (gate3-test.log, /tmp/gate1080b.py, still a background job)
==== 43215 passed, 89 skipped, 8 xfailed, 9 warnings in 2954.03s (0:49:14) =====
make test exit=0

The 8 tests alone also pass with that change: gate2-pty-rerun.log, `8 passed, 500 deselected in 26.61s`.

## Result
make test exit=0, make lint exit=0, make sync-dev exit=0, make verify-sync exit=0 (no difference between src and the dev copies).
~diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t5-targeted-tests.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t5-targeted-tests.log
new file (untracked, full contents):
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
benchmark: 5.3.1 (defaults: timer=time.perf_counter disable_gc=False min_rounds=5 min_time=0.000005 max_time=1.0 calibration_precision=10 warmup=False warmup_iterations=100000)
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1080
configfile: pyproject.toml
plugins: superclaude-6.5.0, benchmark-5.3.1, anyio-4.16.0, cov-7.1.0
collected 2554 items

tests/skills/test_issue_create_kinds.py ................................ [  1%]
.......................                                                  [  2%]
tests/skills/test_issue_build_shortlist.py ............................. [  3%]
...............                                                          [  3%]
tests/skills/test_issue_protocol.py .................................... [  5%]
........................................................................ [  8%]
........................................................................ [ 10%]
........................................................................ [ 13%]
........................................................................ [ 16%]
........................................................................ [ 19%]
.....                                                                    [ 19%]
tests/skills/test_issue_judge_agents.py .............................    [ 20%]
tests/skills/test_issue_worker_agents.py ............................... [ 21%]
........................................................................ [ 24%]
.........                                                                [ 25%]
tests/skills/test_worker_contract.py ................................... [ 26%]
........................................................................ [ 29%]
........................................................................ [ 32%]
........................................................................ [ 34%]
........................................................................ [ 37%]
........................................................................ [ 40%]
........................................................................ [ 43%]
........................................................................ [ 46%]
........................................................................ [ 49%]
........................................................................ [ 51%]
........................................................................ [ 54%]
........................................................................ [ 57%]
........................................................................ [ 60%]
........................................................................ [ 63%]
........................................................................ [ 65%]
........................................................................ [ 68%]
........................................................................ [ 71%]
........................................................................ [ 74%]
........................................................................ [ 77%]
........................................................................ [ 80%]
........................................................................ [ 82%]
........................................................................ [ 85%]
.........                                                                [ 86%]
tests/skills/test_issue_post_guards.py ................................. [ 87%]
.........                                                                [ 87%]
tests/skills/test_issue_create_question_scenarios.py ................... [ 88%]
...................................                                      [ 89%]
tests/skills/test_issue_orca_worktree.py ............................... [ 90%]
........................................................................ [ 93%]
........................................................................ [ 96%]
............................................................F........... [ 99%]
..............                                                           [100%]

=================================== FAILURES ===================================
________________ test_ws_tracked_settings_file_is_not_modified _________________
tests/skills/test_issue_orca_worktree.py:3275: in test_ws_tracked_settings_file_is_not_modified
    git(wt, "add", WS_FILE)
tests/skills/test_issue_orca_worktree.py:204: in git
    proc = subprocess.run(
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-279/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
=========================== short test summary info ============================
FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
================== 1 failed, 2553 passed in 85.44s (0:01:25) ===================
rc=1
~diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/retries/T5/probe-1-1.md b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/retries/T5/probe-1-1.md
new file (untracked, full contents):
145fa7b3f7f3d7fccf28f98700f8ebbef2e3b726
family gate-exit: the saved gate evidence ends with make test exit=2, so the AC4 claim "make test exits 0" is unmet.
command: grep -n -F -e "make test exit=" .dev/issues/1080/gate-test.log .dev/issues/1080/gate2-test.log .dev/issues/1080/gate3-test.log .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t5-full-gate.md
before: gate-test.log: make test exit=2; gate2-test.log (written after the fix pass started): make test exit=2
coupled sites: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234713/artifacts/t5-full-gate.md (the evidence file the AC4 brief names), .dev/issues/1080/gate-summary.md (the old gate summary, not an AC evidence file)
after: gate3-test.log: make test exit=0

Codegraph context
index_state: fresh
checked_at: 2026-12-21T02:01:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1080
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1080
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents outside the touched set (Grep floor): tests/skills/test_issue_create_question_scenarios.py calls decide and read_related; the new decide parameter merged defaults to False, so those calls keep the old behaviour. They passed in the targeted run saved in t5-targeted-tests.log.
Delta diff from the previous reviewed tree (empty on the first review): empty; no product file changed between the two reviews, only the gate evidence (t5-full-gate.md) was replaced after the gate was repaired and rerun.
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T5.AC4 at=.dev/issues/1080/gate-test.log:last-line anchor="make test and make lint exit 0" chk=y,n,n,n family=gate-exit fix=Get a make test run that exits 0, or have the orchestrator rule the one baseline failure out of the gate covers="make test and make lint exit 0": The full make test run exited 2 with 14 failures (old base).
Saved-probe re-check hit locations (may be empty): probe-1-1.md (family gate-exit): before-output was gate-test.log make test exit=2; after-output: gate3-test.log make test exit=0.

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
