bf535c7282f5190305b56eee52a3ffcd17b8d4a7
Review one task for spec compliance.

Task brief: ## Task 7: Record rule 3 as an open owner decision and pin the unchanged stop

Covers: REQ-1454003, REQ-1454005

Source section: `./source.md` section 5, and Revision 1 (row 4). Files: `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, its plugin twin, tests in `tests/skills/test_workflow_remediation.py`. Text: `./artifacts/required-texts.md` section T-R6.

In `refs/remediation.md` section 2, insert the paragraph of T-R6 directly after the paragraph that holds the owner's quoted stop (the "Fix cycles:" paragraph, near line 67), unchanged; the sentence quoting the owner stays. Nothing else in sections 1, 2 and 6 changes, and `commands/workflow.md` line 95 and `managed-workspace.md` line 10 are not edited. Copy the file to the plugin twin.

Tests, five: `test_remediation_ref_records_rule_3_as_an_open_owner_decision` (section 2 holds the paragraph, including "review 3" and "The ten remediation fields are additive", and still holds "keep the stop in place if it runs into the same block or twice"); `test_route_r0_and_mark_fail_unchanged_after_issue_1454` (guard: `route(1, 0, 0, first_review=False, fix_cycles=2, repeats=1)` equals `("escalate", False)`, `"handoff" not in rm.PRINTED_ROUTES`, and `mark(..., review_fail=True, open_blockers="F1")` writes `review_verdict: FAIL`); `test_issue_1454_keeps_blocking_categories_and_cap` (guard: `rm.MAX_FIX_CYCLES == 3`, `reflect-reviewer.md` still holds `**Decision.**`, `**Missing.**`, `**Safety.**` and "This is never downgraded", `remediation.md` still holds "At most 3 fix cycles"); `test_repeat_handoff_preconditions_hold`, not marked xfail: build the chain with `_two_surgical(croot)` (near line 3495), call `rm.main(["route", ...])` in the test process (not the child-process helper `_route_cli`, whose interpreter would not see a patch; helper `_run` near lines 545-548) with the unpatched module and assert that `main` returned 0, the printed JSON parses, the printed route is `escalate` and `REPEAT_OUTCOME` is absent from the module; and `test_repeat_handoff_option_is_recorded_not_built` marked `pytest.mark.xfail(strict=True, reason="issue 1454 rule 3: owner decision D-1 open; the stop of 2026-12-14 stays")`, built on the same chain, which sets `monkeypatch.setattr(rm, "REPEAT_OUTCOME", "handoff", raising=False)` and holds only the assertion that the printed route is `handoff`. A strict expected failure without `raises=` turns every assertion of its test into an expected failure, which is why the setup assertions live in the sibling test.

Acceptance criteria:
- The two guard tests, the paragraph test and the precondition test pass; the expected-failure test is reported as xfailed (not passed, not failed), and would turn red if a handoff route were ever built; a broken chain makes the precondition test fail.
- `refs/remediation.md` still states the owner's stop word for word and the existing stop pins (`test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop` and the issue 1414 pins) pass.
- No `remediate.py` function, no `refs/return-contract.md` line other than the one Task 8 changes, and no command file is changed by this task.
- The plugin twin of `remediation.md` is byte-equal.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:67

AC ids (source order):
T7.AC1: The two guard tests, the paragraph test and the precondition test pass; the expected-failure test is reported as xfailed (not passed, not failed), and would turn red if a handoff route were ever built; a broken chain makes the precondition test fail.
T7.AC2: `refs/remediation.md` still states the owner's stop word for word and the existing stop pins (`test_remediation_ref_carries_the_issue_1350_cap_and_the_same_blocker_stop` and the issue 1414 pins) pass.
T7.AC3: No `remediate.py` function, no `refs/return-contract.md` line other than the one Task 8 changes, and no command file is changed by this task.
T7.AC4: The plugin twin of `remediation.md` is byte-equal.
T7.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:67
Global constraints: ## Constraints
- Keep the owner's stop of 2026-12-14 exactly as it is: route row R0, `mark --review-fail` writing `review_verdict: FAIL`, the gate refusal and the `/sc:implement` refusal. The proposal to replace the stop with a handoff (Option 3B in `./source.md` section 5) is an open owner decision (D-1) that Task 7 records in `refs/remediation.md`; no task builds it. No task changes `route`, `_gate_package` or `gate` in `remediate.py`.
- Keep the blocking categories Decision, Missing and Safety, the cap of 3 fix cycles and `contract_version: "1.1"`. A `Blocking (Safety):` finding is never regraded or downgraded. No key is added to any `return-contract.yaml`.
- `./source.md` section "Revision 1" wins over the earlier sections of that file where they differ: it fixes the state where route row R1 decides alone (Task 6), the front-matter `slug:` line in `changed_sections` (Task 1), the final-review brief (Task 8) and the Safety lookup (Task 5).
- Edit product files only under `src/superclaude/`, `plugins/superclaude/` and `tests/`. Anything under `.claude/` is a generated mirror: never edit it by hand and never stage it. Evidence a task owns goes under `./artifacts/` of this package.
- Every task that edits a file of `src/superclaude/skills/sc-workflow-protocol/` (or `managed-workspace.md`, the shared review prompt) copies the changed file byte for byte to its twin under `plugins/superclaude/` in the same task, because byte-equality tests (`tests/skills/test_workflow_remediation.py` near lines 2974 and 3630, `tests/commands/test_workflow_command.py` near lines 84 and 93) fail on any difference. `src/superclaude/agents/reflect-reviewer.md` has no plugin twin and none is created.
- Files outside the issue's allowed paths (the workflow skill folder and the three test files `tests/skills/test_workflow_remediation.py`, `tests/skills/test_plan_gate.py`, `tests/agents/test_workflow_reviser_readonly.py`) are: the plugin twins, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`, and everything in Phase 5 and Task 14. Decision D-3 of `./source.md` is given by the owner's approval of this plan: the approval request names D-3 and waits for the owner's own go. Without that go, stop before Task 1 and report: every skill-folder edit needs its plugin twin, and the twin tests fail without it.
- Word-for-word texts that tasks insert are in `./artifacts/required-texts.md`, sections T-R1 to T-R7. Insert them unchanged.
- Open owner decisions that stay open and are not decided by any task: D-1 replace the stop with a handoff; D-2 accept that a rule-2 finding takes a Medium pass and a final review, so "passes with notes" is not delivered as worded; D-4 the narrower after-merge definition; D-5 a separate sweep issue for the stale "cap of 2 fix cycles" line (the line is left alone; it is pinned verbatim in 14 files). Two consequences of D-2 are stated here for the owner: a `regraded` prior is not standing, so a blocker that already repeated is not stopped by row R0; and a regraded blocker whose route prints `none` (the Medium pass already used, or `--medium` 0) is only listed under `unresolved`, not repaired.
- Full test runs: run `make test` once, alone, in the background, wait on that process with a bounded wait, and keep only its summary line and its failure lines under `./artifacts/` (never the whole verbose log). Fix a red gate by fixing the environment first: `make sync-dev`, `uv sync --extra dev`, and `chmod 755` on scripts that git records as 755. A failure that remains is shown to fail identically on a clean checkout of `origin/integration` and is named in the evidence file.
- The recorded first-review runs named in `./source.md` section 7 call live models and are not run by this plan; Task 14 creates their suite files and the coordinator runs them.
- Run every Python command with `uv run`.
Start sha: bf535c7282f5190305b56eee52a3ffcd17b8d4a7
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md b/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
index b2afd0b4f..39d6ff560 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
+++ b/plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md
@@ -66,6 +66,8 @@ Order in full: `reserve`, `prepare`, reviser edits, Wave 3 gate on the copy, `ar
 
 Fix cycles: a re-review with an open, regressed or new blocker starts the next cycle, which repeats steps 1 to 6 with the placed package as `<old-id>` (counts from the re-reviewer card, section 1); step 7 (`mark`) runs once, after the last review of the run. At most 3 fix cycles (4 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap. A failed review runs this loop automatically and is never put to the owner first. The loop stops earlier, as on `escalate`, when a blocker that is still open or regressed in a re-review is the same blocker (same plan citation and same defect) as one that was open or regressed in the re-review before it: the owner's words (2026-12-14) are "keep the stop in place if it runs into the same block or twice". The re-reviewer marks each such blocker with a `repeat_of` link (section 4); `route --review` checks the links and answers `escalate` (row R0), so the script applies this stop. A first review counts as neither of the two: the earliest stop is the routing of review 3. The stop applies in the narrow state: a surgical package and a surgical parent, no `reviewed_plan_sha256`, below the cap, blockers open. Do not edit a placed package in place.
 
+**Open owner decision (issue 1454, rule 3).** Issue 1454 asks that the same class of blocker in two consecutive rounds hand the plan to implementation with the open items listed. That would replace the stop quoted above. Until the owner answers, the stop stays as written: row R0 escalates and `mark --review-fail` writes `review_verdict: FAIL`. The handoff is a separate option, switched off and not built. If built, it would fire only at the routing of review 3: a repeat at review 4 goes to row R1 and still writes FAIL, and issue 1444 ended on R1 with `fix_cycles: 3`. Its trigger would stay the same plan citation and the same defect, not a looser class. Its `open_items` key would turn "The ten remediation fields are additive" in `return-contract.md` into eleven.
+
 ## 2a. The Medium route
 
 The Medium route runs only when `route` prints `medium`: the blocker process has finished and the last review showed no blocking finding (rows R7 and R4). It runs once per package history (the placed package carries `medium_pass: used` afterwards) and sits outside the cap of 3 fix cycles, together with the one final review that follows it. Steps:
diff --git a/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md b/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
index b2afd0b4f..39d6ff560 100644
--- a/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
+++ b/src/superclaude/skills/sc-workflow-protocol/refs/remediation.md
@@ -66,6 +66,8 @@ Order in full: `reserve`, `prepare`, reviser edits, Wave 3 gate on the copy, `ar
 
 Fix cycles: a re-review with an open, regressed or new blocker starts the next cycle, which repeats steps 1 to 6 with the placed package as `<old-id>` (counts from the re-reviewer card, section 1); step 7 (`mark`) runs once, after the last review of the run. At most 3 fix cycles (4 reviews in all, counting the first review); a regeneration counts as one cycle. The Medium pass and its final review sit outside this cap. A failed review runs this loop automatically and is never put to the owner first. The loop stops earlier, as on `escalate`, when a blocker that is still open or regressed in a re-review is the same blocker (same plan citation and same defect) as one that was open or regressed in the re-review before it: the owner's words (2026-12-14) are "keep the stop in place if it runs into the same block or twice". The re-reviewer marks each such blocker with a `repeat_of` link (section 4); `route --review` checks the links and answers `escalate` (row R0), so the script applies this stop. A first review counts as neither of the two: the earliest stop is the routing of review 3. The stop applies in the narrow state: a surgical package and a surgical parent, no `reviewed_plan_sha256`, below the cap, blockers open. Do not edit a placed package in place.
 
+**Open owner decision (issue 1454, rule 3).** Issue 1454 asks that the same class of blocker in two consecutive rounds hand the plan to implementation with the open items listed. That would replace the stop quoted above. Until the owner answers, the stop stays as written: row R0 escalates and `mark --review-fail` writes `review_verdict: FAIL`. The handoff is a separate option, switched off and not built. If built, it would fire only at the routing of review 3: a repeat at review 4 goes to row R1 and still writes FAIL, and issue 1444 ended on R1 with `fix_cycles: 3`. Its trigger would stay the same plan citation and the same defect, not a looser class. Its `open_items` key would turn "The ten remediation fields are additive" in `return-contract.md` into eleven.
+
 ## 2a. The Medium route
 
 The Medium route runs only when `route` prints `medium`: the blocker process has finished and the last review showed no blocking finding (rows R7 and R4). It runs once per package history (the placed package carries `medium_pass: used` afterwards) and sits outside the cap of 3 fix cycles, together with the one final review that follows it. Steps:
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 1813d54ab..46f183ec9 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -4046,6 +4046,68 @@ def test_medium_ids_counts_regraded_pair(mkroot, tmp_path):
     assert (out["medium"], out["ids"]) == (1, ["R1:M1"])
 
 
+# ------------------------------------------- issue 1454: rule 3 stays an open owner decision
+def test_remediation_ref_records_rule_3_as_an_open_owner_decision():
+    sec2 = _between(_ref(), "## 2. ", "## 2a.")
+    assert "**Open owner decision (issue 1454, rule 3).**" in sec2
+    assert "the routing of review 3" in sec2
+    assert 'The ten remediation fields are additive" in `return-contract.md`' in sec2
+    assert "keep the stop in place if it runs into the same block or twice" in sec2
+    assert "The handoff is a separate option, switched off and not built." in sec2
+
+
+def test_route_r0_and_mark_fail_unchanged_after_issue_1454(repo):
+    assert rm.route(1, 0, 0, first_review=False, fix_cycles=2, repeats=1) == (
+        "escalate",
+        False,
+    )
+    assert "handoff" not in rm.PRINTED_ROUTES
+    pkg = make_pkg(repo)
+    rm.mark(pkg, review_fail=True, open_blockers="F1")
+    assert "review_verdict: FAIL" in (pkg / "return-contract.yaml").read_text()
+
+
+def test_issue_1454_keeps_blocking_categories_and_cap():
+    assert rm.MAX_FIX_CYCLES == 3
+    reviewer = (_REPO / "src/superclaude/agents/reflect-reviewer.md").read_text()
+    for text in (
+        "**Decision.**",
+        "**Missing.**",
+        "**Safety.**",
+        "This is never downgraded",
+    ):
+        assert text in reviewer, text
+    assert "At most 3 fix cycles" in _ref()
+
+
+def _repeat_route(croot, capsys):
+    """Run ``route`` in this process on the chain that makes review 3 repeat F1."""
+    head = _two_surgical(croot)
+    card = _card_file(croot, _R3)
+    rc = rm.main(
+        ["route", "--blocking", "1", "--label-high", "0", "--medium", "0"]
+        + ["--package", str(head), "--fix-cycles", "2", "--review", str(card)]
+    )
+    return rc, capsys.readouterr().out
+
+
+def test_repeat_handoff_preconditions_hold(croot, capsys):
+    rc, out = _repeat_route(croot, capsys)
+    assert rc == 0
+    assert json.loads(out)["route"] == "escalate"
+    assert not hasattr(rm, "REPEAT_OUTCOME")
+
+
+@pytest.mark.xfail(
+    strict=True,
+    reason="issue 1454 rule 3: owner decision D-1 open; the stop of 2026-12-14 stays",
+)
+def test_repeat_handoff_option_is_recorded_not_built(croot, capsys, monkeypatch):
+    monkeypatch.setattr(rm, "REPEAT_OUTCOME", "handoff", raising=False)
+    _, out = _repeat_route(croot, capsys)
+    assert json.loads(out)["route"] == "handoff"
+
+
 # ------------------------------------------------------ issue 1414: the protocol text

Codegraph context
index_state: fresh
checked_at: 2026-12-22T14:58:42Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1454
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1454
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep and Read floor plus codegraph; context only):
- refs/remediation.md section 2: one paragraph added after the "Fix cycles:" paragraph (word for word T-R6 of required-texts.md). Readers of that file: the existing text pins in tests/skills/test_workflow_remediation.py (owner quote, R0 sentence, stop definition, issue 1414 pins) all still pass; tests/agents/test_workflow_reviser_readonly.py, tests/commands/test_workflow_command.py and tests/skills/test_plan_gate.py also pass.
- No remediate.py function, no return-contract.md line and no command file changed. The plugin twin of remediation.md is byte-equal.
- New tests only read the ref, reflect-reviewer.md, rm.route, rm.PRINTED_ROUTES, rm.MAX_FIX_CYCLES and rm.main; the strict-xfail test sets a module attribute REPEAT_OUTCOME with raising=False, which monkeypatch removes again.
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
