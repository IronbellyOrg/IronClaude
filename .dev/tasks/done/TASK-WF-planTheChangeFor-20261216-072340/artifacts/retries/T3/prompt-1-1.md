f631a6c4ab7cd06a55a35d19cc12d1a2d9266c27
Review one task for spec compliance.

Task brief: ## Task 3: Raise MAX_FIX_CYCLES to 3 in remediate.py and update its tests

Depends on: Task 1

Edit src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py: set MAX_FIX_CYCLES to 3 (line 41, keep the trailing comment), update the comment above route() that says "for at most MAX_FIX_CYCLES cycles" only if it names a number, and change the `--fix-cycles` argparse help "(0 to 2)" (line 1706) to "(0 to 3)". The code in route() (`fix_cycles > MAX_FIX_CYCLES` and row R1 `blocking and fix_cycles >= MAX_FIX_CYCLES`), `_cycles()` and `_chain_cycles()` read the constant and need no other edit. Edit tests/skills/test_workflow_remediation.py: the constant pin at line 323 becomes 3; the bad fix-cycle value 3 in the parametrize list at line 336 becomes 4 and the comment "more than two fix cycles never exist" (line 364) with its fix_cycles=3 case becomes "more than three" with fix_cycles=4; every CLI and route case that expects escalate or a refusal at 2 cycles moves to 3 (around lines 632 to 650, 700, 788, 797, 821) and a case at 2 cycles now expects the same route as an unfinished loop would (surgical when blockers are open); add one new test that route(1, 0, 0, first_review=False, fix_cycles=2) is surgical and route(1, 0, 0, first_review=False, fix_cycles=3) is escalate, and one that a regeneration still counts as one of the 3 cycles.

Acceptance criteria:
- T3.AC1: The tests show that `rm.MAX_FIX_CYCLES == 3`, route with 2 cycles and open blockers prints surgical, route with 3 cycles and open blockers prints escalate, and 4 cycles is refused with a ValueError and E-REMEDIATE-ARGS on the command line.
- T3.AC2: The chain-length refusal (E-REMEDIATE-STATE) now fires for a chain of 4 fix cycles, not 3.
- T3.AC3: `uv run pytest tests/skills/test_workflow_remediation.py -q -k "route or cli or chain or cycles"` passes.
Global constraints: ## Constraints

- Edit src/superclaude only. The four tracked mirrors under plugins/superclaude (remediate.py, remediation.md, the workflow SKILL.md and commands/workflow.md) are copied from src byte for byte in the last task; no other path under plugins/ or .claude/ is touched, and nothing under .claude/ is staged.
- Standing order O1 (src/superclaude/core/WORKER-CONTRACT.md line 328) and the Pragmatic output style cap are already correct; do not edit them.
- New stop, in the owner's words (2026-12-14): "keep the stop in place if it runs into the same block or twice". Read here as: a blocker that is still open or regressed in the re-review of two fix cycles in a row stops the loop and goes to the owner, as an escalation, even when cycles are left.
- Out of scope and left unchanged, because they are different loops and not plan-review loops: the PR monitor loop guard (src/superclaude/pr_submit, exactly 2 fix cycles), /sc:release-testing (2 fix cycles, 3 passes), the 2 extra fix rounds of the coordinator merge authority (WORKER-CONTRACT.md line 332), the QA gate cycle tables in src/superclaude/templates/workflow, and spec-panel and stoprule (already 3 fix cycles, 4 reviews).
- No new dependency and no new script machinery for the same-blocker stop: blocker ids are numbered per review and are not stable, so the script cannot match them; the rule is written in the docs and the gap is reported in the pull request body.
Start sha: f631a6c4ab7cd06a55a35d19cc12d1a2d9266c27
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index dc42bf127..052d5c4a8 100644
--- a/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -38,7 +38,7 @@ from pathlib import Path
 FORCED_ROUTES = ("none", "surgical", "regenerate")  # choices of --forced
 ROUTES = FORCED_ROUTES + ("medium",)  # every route a package contract can carry
 PRINTED_ROUTES = ROUTES + ("escalate",)  # every value `route` can print
-MAX_FIX_CYCLES = 2  # blocker fix cycles in one loop; a regeneration counts as one
+MAX_FIX_CYCLES = 3  # blocker fix cycles in one loop (4 reviews, issue 1350); a regeneration counts as one
 
 ID_RE = re.compile(r"^TASK-WF-([a-z][A-Za-z0-9]{0,15})-(\d{8}-\d{6})(?:-[2-9])?$")
 COUNT_KEYS = ("blocking", "label_high", "medium", "note")
@@ -1703,7 +1703,7 @@ def main(argv=None):
         "--fix-cycles",
         type=_cycles,
         required=True,
-        help="blocker fix cycles run in this loop (0 to 2); must equal the count derived from the package chain",
+        help="blocker fix cycles run in this loop (0 to 3); must equal the count derived from the package chain",
     )
     r.add_argument("--forced", choices=FORCED_ROUTES, default=None)
     r.add_argument(
diff --git a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
index dc42bf127..052d5c4a8 100644
--- a/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
+++ b/src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py
@@ -38,7 +38,7 @@ from pathlib import Path
 FORCED_ROUTES = ("none", "surgical", "regenerate")  # choices of --forced
 ROUTES = FORCED_ROUTES + ("medium",)  # every route a package contract can carry
 PRINTED_ROUTES = ROUTES + ("escalate",)  # every value `route` can print
-MAX_FIX_CYCLES = 2  # blocker fix cycles in one loop; a regeneration counts as one
+MAX_FIX_CYCLES = 3  # blocker fix cycles in one loop (4 reviews, issue 1350); a regeneration counts as one
 
 ID_RE = re.compile(r"^TASK-WF-([a-z][A-Za-z0-9]{0,15})-(\d{8}-\d{6})(?:-[2-9])?$")
 COUNT_KEYS = ("blocking", "label_high", "medium", "note")
@@ -1703,7 +1703,7 @@ def main(argv=None):
         "--fix-cycles",
         type=_cycles,
         required=True,
-        help="blocker fix cycles run in this loop (0 to 2); must equal the count derived from the package chain",
+        help="blocker fix cycles run in this loop (0 to 3); must equal the count derived from the package chain",
     )
     r.add_argument("--forced", choices=FORCED_ROUTES, default=None)
     r.add_argument(
diff --git a/tests/skills/test_workflow_remediation.py b/tests/skills/test_workflow_remediation.py
index 5d97ee2e8..8ebe6bba3 100644
--- a/tests/skills/test_workflow_remediation.py
+++ b/tests/skills/test_workflow_remediation.py
@@ -85,7 +85,7 @@ _ROWS = [
         (0, 0, 4), _later(0, used=True), ("none", False), id="row13a-R7-pass-used-c0"
     ),
     pytest.param(
-        (0, 0, 4), _later(2, used=True), ("none", False), id="row13b-R7-pass-used-c2"
+        (0, 0, 4), _later(3, used=True), ("none", False), id="row13b-R7-pass-used-c3"
     ),
     pytest.param(
         (2, 0, 0),
@@ -94,22 +94,28 @@ _ROWS = [
         id="row14-R9-final-review-blocker",
     ),
     pytest.param(
-        (1, 0, 0), _later(2), ("escalate", False), id="row15a-R1-blockers-at-cap"
+        (1, 0, 0),
+        _later(2),
+        ("surgical", False),
+        id="row15d-R9-third-cycle-still-allowed-issue-1350",
+    ),
+    pytest.param(
+        (1, 0, 0), _later(3), ("escalate", False), id="row15a-R1-blockers-at-cap"
     ),
     pytest.param(
         (5, 0, 0),
-        _later(2, used=True, forced="regenerate", owner_order=True),
+        _later(3, used=True, forced="regenerate", owner_order=True),
         ("escalate", False),
         id="row15b-R1-beats-forced-and-owner-order",
     ),
     pytest.param(
         (1, 0, 0),
-        _later(2, forced="surgical", owner_order=True),
+        _later(3, forced="surgical", owner_order=True),
         ("escalate", False),
         id="row15c-R1-beats-owner-order",
     ),
     pytest.param(
-        (0, 0, 5), _later(2), ("medium", False), id="row16-R7-zero-blockers-at-cap"
+        (0, 0, 5), _later(3), ("medium", False), id="row16-R7-zero-blockers-at-cap"
     ),
     pytest.param(
         (3, 0, 0),
@@ -307,10 +313,13 @@ def test_route_kept_facts_of_the_old_tests(args, kwargs, expected):
         ),
         # blockers at the cap escalate
         pytest.param(
-            (1, 0, 0), _later(2), ("escalate", False), id="blockers-at-the-cap"
+            (1, 0, 0), _later(3), ("escalate", False), id="blockers-at-the-cap"
+        ),
+        pytest.param(
+            (1, 0, 0), _later(2), ("surgical", False), id="blockers-below-the-cap"
         ),
         pytest.param(
-            (0, 0, 0), _later(2), ("none", False), id="zero-blockers-at-the-cap"
+            (0, 0, 0), _later(3), ("none", False), id="zero-blockers-at-the-cap"
         ),
     ],
 )
@@ -320,7 +329,7 @@ def test_route_issue_cases(args, kwargs, expected):
 
 def test_route_constants():
     assert not hasattr(rm, "REGEN_CAP")
-    assert rm.MAX_FIX_CYCLES == 2
+    assert rm.MAX_FIX_CYCLES == 3  # issue 1350: 3 fix cycles, 4 reviews
     assert rm.FORCED_ROUTES == ("none", "surgical", "regenerate")
     assert rm.ROUTES == ("none", "surgical", "regenerate", "medium")
     assert rm.PRINTED_ROUTES == ("none", "surgical", "regenerate", "medium", "escalate")
@@ -335,7 +344,7 @@ def test_route_rejects_bad_counts(bad):
             _route(*counts, first_review=True)
 
 
-@pytest.mark.parametrize("bad", [-1, 1.5, "1", True, None, 3])
+@pytest.mark.parametrize("bad", [-1, 1.5, "1", True, None, 4])
 def test_route_rejects_a_bad_fix_cycle_count(bad):
     with pytest.raises(ValueError):
         _route(1, 0, 0, first_review=False, fix_cycles=bad)
@@ -361,9 +370,9 @@ def test_route_rejects_inconsistent_state():
         _route(1, 0, 0, first_review=True, fix_cycles=1)
     with pytest.raises(ValueError):
         _route(0, 0, 3, first_review=True, medium_pass_used=True)
-    # more than two fix cycles never exist
+    # more than three fix cycles never exist
     with pytest.raises(ValueError):
-        _route(1, 0, 0, first_review=False, fix_cycles=3)
+        _route(1, 0, 0, first_review=False, fix_cycles=4)
     # a bool count
     with pytest.raises(ValueError):
         _route(True, 0, 0, first_review=True)
@@ -430,9 +439,9 @@ def _walk(steps, *, forced=None):
             id="B0M3-final-B1-rereview-B0M4-no-second-medium-pass",
         ),
         pytest.param(
-            [(2, 0, 0), (2, 0, 0), (1, 0, 0)],
-            ["surgical", "surgical", "escalate"],
-            id="B2-B2-B1",
+            [(2, 0, 0), (2, 0, 0), (2, 0, 0), (1, 0, 0)],
+            ["surgical", "surgical", "surgical", "escalate"],
+            id="B2-B2-B2-B1",
         ),
         pytest.param(
             [(0, 0, 10), (0, 0, 10), (0, 0, 10)],
@@ -440,9 +449,9 @@ def _walk(steps, *, forced=None):
             id="B0M10-three-times",
         ),
         pytest.param(
-            [(1, 0, 0), (1, 0, 0), (0, 0, 3), (1, 0, 0)],
-            ["surgical", "surgical", "medium", "escalate"],
-            id="B1-B1-B0M3-final-B1",
+            [(1, 0, 0), (1, 0, 0), (1, 0, 0), (0, 0, 3), (1, 0, 0)],
+            ["surgical", "surgical", "surgical", "medium", "escalate"],
+            id="B1-B1-B1-B0M3-final-B1",
         ),
     ],
 )
@@ -456,7 +465,7 @@ def test_route_never_regenerates_after_the_first_review_and_never_loops():
         (b, h, m) for b in (0, 1, 3, 4, 7, 12) for h in (0, 6) for m in (0, 3, 10)
     ]
     states = [(True, 0, False)] + [
-        (False, c, u) for c in (0, 1, 2) for u in (False, True)
+        (False, c, u) for c in (0, 1, 2, 3) for u in (False, True)
     ]
     for b, h, m in counts:
         for first, cycles, used in states:
@@ -476,8 +485,8 @@ def test_route_never_regenerates_after_the_first_review_and_never_loops():
                     if route == "regenerate":
                         assert first
                     if route == "escalate":
-                        assert b and cycles >= 2 and printed_forced is False
-                    if b and cycles >= 2:
+                        assert b and cycles >= 3 and printed_forced is False
+                    if b and cycles >= 3:
                         assert route == "escalate"
                     if route == "medium":
                         assert b == 0 and not used and m >= 1
@@ -606,7 +615,7 @@ def test_cli_takes_fix_cycles_and_owner_order(mkroot):
         "forced": False,
     }
     # a wrong --fix-cycles value and a bad count are refused (argparse exit 2)
-    for bad in ("3", "-1", "x"):
+    for bad in ("4", "-1", "x"):
         p = _run(
             "route",
             *("--blocking", "1", "--label-high", "0", "--medium", "0"),
@@ -629,18 +638,19 @@ def test_cli_forced_and_escalate(mkroot):
     later = _link(root, 2, 1, "surgical")
     p = _route_cli(later, 1, "--forced", "regenerate", cycles=1)
     assert _printed(p) == {"route": "surgical", "forced": False}
-    # R1: blockers still open after 2 fix cycles (a regeneration counts as one) escalate,
-    # forced false, even under an owner order
+    # R1: blockers still open after 3 fix cycles (a regeneration counts as one) escalate,
+    # forced false, even under an owner order (issue 1350: the cap was 2 before)
     root = mkroot()
     _loop_start(root, 1, superseded_by=2)
     _link(root, 2, 1, "regenerate", state="archive", superseded_by=3)
-    head = _link(root, 3, 2, "surgical")
+    _link(root, 3, 2, "surgical", state="archive", superseded_by=4)
+    head = _link(root, 4, 3, "surgical")
     for extra in (
         [],
         ["--forced", "regenerate"],
         ["--forced", "surgical", "--owner-order"],
     ):
-        p = _route_cli(head, 1, *extra, cycles=2)
+        p = _route_cli(head, 1, *extra, cycles=3)
         assert _printed(p) == {"route": "escalate", "forced": False}
 
 
@@ -780,14 +790,22 @@ def test_cli_route_accepts_a_fresh_package_and_a_slug_free_placed_contract(mkroo
 
 
 def test_cli_route_derives_the_cycle_count(mkroot):
-    # a regenerate link plus a surgical link count 2
+    # a regenerate link plus a surgical link count 2: one cycle is still left (issue 1350)
     root = mkroot()
     _loop_start(root, 1, superseded_by=2)
     _link(root, 2, 1, "regenerate", state="archive", superseded_by=3)
     head = _link(root, 3, 2, "surgical")
-    assert _printed(_route_cli(head, 1, cycles=2))["route"] == "escalate"
-    for wrong in (0, 1):
+    assert _printed(_route_cli(head, 1, cycles=2))["route"] == "surgical"
+    for wrong in (0, 1, 3):
         _refused(_route_cli(head, 1, cycles=wrong), "E-REMEDIATE-ARGS")
+    # one more surgical link counts 3: the cap is reached and the route escalates
+    root = mkroot()
+    _loop_start(root, 1, superseded_by=2)
+    _link(root, 2, 1, "regenerate", state="archive", superseded_by=3)
+    _link(root, 3, 2, "surgical", state="archive", superseded_by=4)
+    head = _link(root, 4, 3, "surgical")
+    assert _printed(_route_cli(head, 1, cycles=3))["route"] == "escalate"
+    _refused(_route_cli(head, 1, cycles=2), "E-REMEDIATE-ARGS")
     # a medium link adds 0
     root = mkroot()
     _loop_start(root, 1, superseded_by=2)
@@ -812,13 +830,14 @@ def test_cli_route_derives_the_cycle_count(mkroot):
     _link(root, 2, 3, "surgical", state="archive")
     looped = _link(root, 3, 2, "surgical")
     _refused(_route_cli(looped, 1, cycles=0), "E-REMEDIATE-STATE")
-    # a count above 2 refuses
+    # a count above 3 refuses
     root = mkroot()
     _loop_start(root, 1, superseded_by=2)
     _link(root, 2, 1, "surgical", state="archive", superseded_by=3)
     _link(root, 3, 2, "surgical", state="archive", superseded_by=4)
-    deep = _link(root, 4, 3, "surgical")
-    _refused(_route_cli(deep, 1, cycles=2), "E-REMEDIATE-STATE")
+    _link(root, 4, 3, "surgical", state="archive", superseded_by=5)
+    deep = _link(root, 5, 4, "surgical")
+    _refused(_route_cli(deep, 1, cycles=3), "E-REMEDIATE-STATE")
 
 
 @pytest.mark.parametrize("regenerations", ["3", "9"])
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
