22c5ebfb9a6d6f9f08187df27628871444749f2b
Review one task for spec compliance.

Task brief: ## Task 6: Run the regraded guard on every re-review that carries a card, except where row R1 decides

Depends on: Task 5

Covers: REQ-1454001, REQ-1454005

Source section: `./source.md` section 4.3 and DV-2 of section 1, and Revision 1 (rows 1, 7 and 11). File: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`; tests in `tests/skills/test_workflow_remediation.py`.

Change `_cmd_route` (lines 180-243). Keep the first steps as they are (`_validate_package`, `first_review`, `used`, `cycles`, the `--fix-cycles` equality, lines 181-190). Compute `decided = args.blocking >= 1 and cycles >= MAX_FIX_CYCLES`: the one state that route row R1 decides alone (`remediate.py:136-137`), where `route` prints `escalate` from the counts whatever a card says. Compute `head_open = _surgical_open(pkg)` and, when `head_open`, `simple = _complexity(_read_source_text(pkg))` (Task 2; the file is read once with `errors="replace"`). Keep the refusal of `--review` on a head that is not an open surgical package and the V1 regular-file check (lines 192-199).

New, only when `not decided`: when `head_open and simple and review is None`, refuse with `E-REMEDIATE-ARGS` "--review is required for the re-review of a Simple surgical package"; when `review` is given and `head_open` (Simple or not), read `pkg/artifacts/prior-findings.md` (V2, as lines 209-214), run `_check_current_card` (lines 1247-1317) to get `finds, priors`, then `_check_prior_lines`, then `regraded_check`. When `decided`, none of these new steps runs: `--review` is neither required nor read, as today. Then the existing flow: `_narrow_state` and, only when it returns a parent, `repeat_count`, then `route`. The new checks run at cycles 1, 2 and 3 and at `--blocking 0` (the states `_narrow_state` excludes, lines 890-896), before `repeat_count` and before any route is printed. A non-Simple open surgical package without `--review` routes exactly as today, so no existing fixture changes outcome (they carry a `source.md` of "the source", `_mkpkg` near line 592), and the existing test `test_cli_route_repeat_at_the_cap_skips_link_checks` (`tests/skills/test_workflow_remediation.py:3605-3609`: open surgical head, three cycles, a review file that is not a card, `--blocking 1`, expects `escalate`) stays unmodified and green because its call is the `decided` state. Copy `remediate.py` to its plugin twin.

Tests, nine, using `rm.main([...])` with `capsys` for the CLI tests; every refusal test names its cycle and `--blocking` and asserts the message text of Task 5 (stderr holds it), not only the code:
- `test_route_accepts_regraded_at_cycles_1_to_3_and_b0` (Simple package, prior `regraded` with its Medium pair: cycles 1 and 2 with `--blocking 1`, cycle 3 with `--blocking 0`, and cycle 1 with `--blocking 0`: a route is printed, never a refusal; cycle 1 uses `_chain(root, ["surgical"])` plus `_with_reviews`, cycles 2 and 3 use `_two_surgical` and a three-link `_chain`). The review before in each of these fixtures needs the table row of Task 5 appended where it holds none, or the accept is refused as unreadable.
- `test_route_refuses_regraded_safety_at_cycle_1`, `test_route_refuses_regraded_when_grade_unreadable_at_cycle_1` and `test_route_refuses_regraded_on_non_simple_at_cycle_1` (cycle 1, `--blocking 1`).
- `test_route_cycle_3_blocking_0_refuses_regraded_on_non_simple` (cycle 3, `--blocking 0`: the guard still runs at the cap when R1 does not decide).
- `test_route_requires_review_for_simple_open_surgical_package` (cycle 1 with `--blocking 1` and cycle 3 with `--blocking 0`, no `--review`: `E-REMEDIATE-ARGS`).
- `test_route_non_simple_without_review_routes_as_today`, `test_medium_ids_counts_regraded_pair` (`medium-ids` lists the paired line once) and `test_route_at_the_cap_with_blockers_needs_no_review_on_a_simple_package` (Simple head, cycle 3, `--blocking 1`, no `--review`: prints `escalate`).

Acceptance criteria:
- The nine new tests pass. The first six fail on the unchanged file (at cycle 1 and at cycle 3 with `--blocking 0` the unchanged code never reads the card, so no refusal is printed; at cycle 2 the unchanged V10 refuses the status); the last three are guards that pass before and after.
- A Simple open surgical package routed without `--review` outside the `decided` state is refused; a non-Simple one routes unchanged; every existing `_route_cli` test passes unmodified, `test_cli_route_repeat_at_the_cap_skips_link_checks` and `test_cli_route_same_blocker_escalates_with_review` included.
- `route` writes nothing in any case.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:180
- The plugin twin of `remediate.py` is byte-equal to the source file.

AC ids (source order):
T6.AC1: The nine new tests pass. The first six fail on the unchanged file (at cycle 1 and at cycle 3 with `--blocking 0` the unchanged code never reads the card, so no refusal is printed; at cycle 2 the unchanged V10 refuses the status); the last three are guards that pass before and after.
T6.AC2: A Simple open surgical package routed without `--review` outside the `decided` state is refused; a non-Simple one routes unchanged; every existing `_route_cli` test passes unmodified, `test_cli_route_repeat_at_the_cap_skips_link_checks` and `test_cli_route_same_blocker_escalates_with_review` included.
T6.AC3: `route` writes nothing in any case.
T6.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:180
T6.AC5: The plugin twin of `remediate.py` is byte-equal to the source file.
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
Start sha: 22c5ebfb9a6d6f9f08187df27628871444749f2b
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index 3be0cdef8..afcb267a4 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -189,14 +189,49 @@ def _cmd_route(args):
             f"counted from the supersedes chain of {pkg.name}",
         )
     review = args.review
+    # the one state row R1 decides alone: a card changes nothing there, so none is required or read
+    decided = args.blocking >= 1 and cycles >= MAX_FIX_CYCLES
+    head_open = _surgical_open(pkg)
+    simple = head_open and _complexity(_read_source_text(pkg))
     if review is not None:
-        if not _surgical_open(pkg):
+        if not head_open:
             _fail(
                 "E-REMEDIATE-ARGS",
                 "--review is only for the re-review of a placed surgical package",
             )
         if os.path.islink(review) or not Path(review).is_file():  # V1
             _fail("E-REMEDIATE-SOURCE", f"--review {review} must be a regular file")
+    before = pkg / "artifacts" / "prior-findings.md"  # the review before
+    if not decided and review is not None:
+        if os.path.islink(before) or not before.is_file():  # V2
+            _fail(
+                "E-REMEDIATE-SOURCE",
+                f"{before} is missing: the review before cannot be read",
+            )
+        before_text = before.read_text(encoding="utf-8", errors="replace")
+        finds, priors = _check_current_card(
+            Path(review).read_text(encoding="utf-8", errors="replace"),
+            before_text,
+            blocking=args.blocking,
+            cycles=cycles,
+            review_label=str(review),
+            prior_label=str(before),
+        )
+        _check_prior_lines(priors, str(review))
+        regraded_check(
+            finds,
+            priors,
+            before_text,
+            simple=simple,
+            cycles=cycles,
+            review_label=str(review),
+            prior_label=str(before),
+        )
+    elif not decided and simple:
+        _fail(
+            "E-REMEDIATE-ARGS",
+            "--review is required for the re-review of a Simple surgical package",
+        )
     repeats = 0
     parent = _narrow_state(tasks, pkg, args.blocking, cycles)
     if parent is not None:
@@ -206,12 +241,6 @@ def _cmd_route(args):
                 "--review is required for the re-review of a second surgical package "
                 "in a row",
             )
-        before = pkg / "artifacts" / "prior-findings.md"  # the review before
-        if os.path.islink(before) or not before.is_file():  # V2
-            _fail(
-                "E-REMEDIATE-SOURCE",
-                f"{before} is missing: the review before cannot be read",
-            )
         grand = parent / "artifacts" / "prior-findings.md"  # the review before that
         grand_text = None
         if not os.path.islink(grand) and grand.is_file():
diff --git a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index 3be0cdef8..afcb267a4 100644
--- a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -189,14 +189,49 @@ def _cmd_route(args):
             f"counted from the supersedes chain of {pkg.name}",
         )
     review = args.review
+    # the one state row R1 decides alone: a card changes nothing there, so none is required or read
+    decided = args.blocking >= 1 and cycles >= MAX_FIX_CYCLES
+    head_open = _surgical_open(pkg)
+    simple = head_open and _complexity(_read_source_text(pkg))
     if review is not None:
-        if not _surgical_open(pkg):
+        if not head_open:
             _fail(
                 "E-REMEDIATE-ARGS",
                 "--review is only for the re-review of a placed surgical package",
             )
         if os.path.islink(review) or not Path(review).is_file():  # V1
             _fail("E-REMEDIATE-SOURCE", f"--review {review} must be a regular file")
+    before = pkg / "artifacts" / "prior-findings.md"  # the review before
+    if not decided and review is not None:
+        if os.path.islink(before) or not before.is_file():  # V2
+            _fail(
+                "E-REMEDIATE-SOURCE",
+                f"{before} is missing: the review before cannot be read",
+            )
+        before_text = before.read_text(encoding="utf-8", errors="replace")
+        finds, priors = _check_current_card(
+            Path(review).read_text(encoding="utf-8", errors="replace"),
+            before_text,
+            blocking=args.blocking,
+            cycles=cycles,
+            review_label=str(review),
+            prior_label=str(before),
+        )
+        _check_prior_lines(priors, str(review))
+        regraded_check(
+            finds,
+            priors,
+            before_text,
+            simple=simple,
+            cycles=cycles,
+            review_label=str(review),
+            prior_label=str(before),
+        )
+    elif not decided and simple:
+        _fail(
+            "E-REMEDIATE-ARGS",
+            "--review is required for the re-review of a Simple surgical package",
+        )
     repeats = 0
     parent = _narrow_state(tasks, pkg, args.blocking, cycles)
     if parent is not None:
@@ -206,12 +241,6 @@ def _cmd_route(args):
                 "--review is required for the re-review of a second surgical package "
                 "in a row",
             )
-        before = pkg / "artifacts" / "prior-findings.md"  # the review before
-        if os.path.islink(before) or not before.is_file():  # V2
-            _fail(
-                "E-REMEDIATE-SOURCE",
-                f"{before} is missing: the review before cannot be read",
-            )
         grand = parent / "artifacts" / "prior-findings.md"  # the review before that
         grand_text = None
         if not os.path.islink(grand) and grand.is_file():
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 503c9c3cc..1813d54ab 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -3939,6 +3939,113 @@ def test_cli_route_repeat_writes_nothing(croot):
     assert _snapshot(croot) == before
 
 
+# ------------------------------------------------ issue 1454: the regraded guard in route
+_SURGICAL_CHAINS = {
+    1: ["surgical"],
+    2: ["surgical", "surgical"],
+    3: ["surgical", "surgical", "surgical"],
+}
+
+
+def _regraded_route(
+    mkroot,
+    cycles,
+    blocking,
+    before=_RG_BEFORE,
+    *,
+    simple=True,
+    review=True,
+    **review_kw,
+):
+    """Run ``route`` on a surgical chain of ``cycles`` links; returns the process.
+
+    The review regrades F1 and carries its Medium pair (and one new blocker when
+    ``blocking`` is 1). ``review=False`` passes no ``--review``.
+    """
+    root = mkroot()
+    head = _chain(root, _SURGICAL_CHAINS[cycles])[-1]
+    if simple:
+        _set_label(head, "simple")
+    _with_reviews(head, before)
+    lines = [_fl("F2")] if blocking else []
+    lines += [_fl("M1", False, regraded_of=f"{cycles}:F1"), _pl("F1", "regraded")]
+    extra = ("--review", str(_card_file(root, _card(lines)))) if review else ()
+    return _route_cli(head, blocking, *extra, medium=1, cycles=cycles)
+
+
+def _refused_with(p, code, text):
+    _refused(p, code)
+    assert text in p.stderr, p.stderr
+
+
+def test_route_accepts_regraded_at_cycles_1_to_3_and_b0(mkroot):
+    for cycles, blocking in ((1, 1), (2, 1), (3, 0), (1, 0)):
+        p = _regraded_route(mkroot, cycles, blocking)
+        assert "route" in _printed(p), (cycles, blocking)
+
+
+def test_route_refuses_regraded_safety_at_cycle_1(mkroot):
+    before = _card([_fl("F1", category="safety")]) + "\n" + _ROW_F1
+    p = _regraded_route(mkroot, 1, 1, before)
+    _refused_with(
+        p, "E-REMEDIATE-REPEAT", "regraded prior F1: its target is Safety or data-loss"
+    )
+
+
+def test_route_refuses_regraded_when_grade_unreadable_at_cycle_1(mkroot):
+    p = _regraded_route(mkroot, 1, 1, _card([_fl("F1")]))  # no table row names F1
+    _refused_with(
+        p,
+        "E-REMEDIATE-REPEAT",
+        "regraded prior F1: the grade of its target is unreadable",
+    )
+
+
+def test_route_refuses_regraded_on_non_simple_at_cycle_1(mkroot):
+    p = _regraded_route(mkroot, 1, 1, simple=False)
+    _refused_with(
+        p, "E-REMEDIATE-REPEAT", "regraded prior F1: the package is not Simple"
+    )
+
+
+def test_route_cycle_3_blocking_0_refuses_regraded_on_non_simple(mkroot):
+    # three cycles but no blocker: row R1 does not decide, so the guard still runs
+    p = _regraded_route(mkroot, 3, 0, simple=False)
+    _refused_with(
+        p, "E-REMEDIATE-REPEAT", "regraded prior F1: the package is not Simple"
+    )
+
+
+def test_route_requires_review_for_simple_open_surgical_package(mkroot):
+    need = "--review is required for the re-review of a Simple surgical package"
+    for cycles, blocking in ((1, 1), (3, 0)):
+        p = _regraded_route(mkroot, cycles, blocking, review=False)
+        _refused_with(p, "E-REMEDIATE-ARGS", need)
+
+
+def test_route_non_simple_without_review_routes_as_today(mkroot):
+    p = _regraded_route(mkroot, 1, 1, simple=False, review=False)
+    assert _printed(p) == {"route": "surgical", "forced": False}
+
+
+def test_route_at_the_cap_with_blockers_needs_no_review_on_a_simple_package(mkroot):
+    p = _regraded_route(mkroot, 3, 1, review=False)
+    assert _printed(p) == {"route": "escalate", "forced": False}
+
+
+def test_medium_ids_counts_regraded_pair(mkroot, tmp_path):
+    root = mkroot()
+    _loop_start(root, 1, superseded_by=2)
+    pkg = _link(root, 2, 1, "surgical")
+    _prior(pkg, _RG_BEFORE)
+    _live(pkg, "anchor of M1")
+    report = _report(
+        tmp_path / "rr", [_fl("M1", False, regraded_of="1:F1"), _pl("F1", "regraded")]
+    )
+    out = _printed(_mids(pkg, report))
+    assert (out["medium"], out["ids"]) == (1, ["R1:M1"])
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
- _cmd_route (remediate.py): one caller, main (the `route` subcommand lambda); its arguments and its printed JSON are unchanged. It now calls _surgical_open once more than before (head_open), _complexity and _read_source_text (Task 2), _check_current_card, _check_prior_lines (Task 4) and regraded_check (Task 5). The V2 check of the review before moved up and runs once for every re-review that carries --review outside the `decided` state; the narrow-state branch below it no longer repeats it.
- repeat_count still re-runs _check_current_card inside the narrow state (pure, same inputs), so its refusals and messages are unchanged.
- Existing tests that call route with --review (test_cli_route_*) pass unmodified; test_cli_route_repeat_at_the_cap_skips_link_checks is the `decided` state and still prints escalate with a non-card review.
- The nine new tests: the "accepts" test passes against the Task 6 start too, because Task 4 already made V10 accept regraded; the other four refusal tests and the requires-review test fail there.
- Plugin twin plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py is byte-equal.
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
