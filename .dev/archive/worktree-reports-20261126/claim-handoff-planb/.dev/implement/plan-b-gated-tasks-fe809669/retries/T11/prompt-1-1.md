38da36742f046ff385b8ae28a25042a98f949ee2
Review one task for spec compliance.

Task brief: ## Task 11: Change the watcher's claim prompt to `--pipeline none`

Depends on: Task 9, Task 10, Task 20

Edit `src/superclaude/cli/issue_watch/launch.py`: `PROMPT_PATTERN` (:33) becomes `^/sc:issue --claim [1-9][0-9]{0,8} --pipeline none$`, `build_claim_prompt` (:84) returns `/sc:issue --claim <n> --pipeline none`, and the docstrings that quote the old prompt are updated. `launch_argv` stays a 12-element list and `retry_argv` inherits the new prompt. `src/superclaude/cli/issue_watch/record.py` and the at-most-once `dispatch.json` are not touched. Callers that change behaviour only through the prompt string: `_launch` (cycle.py:1026) and `status_report` (cycle.py:1270). Update every test that quotes the prompt: tests/issue_watch/test_launch.py (:41, :47, :54, :67, :75, :95, :102, :141, :152, :805, :817, :841, :913), tests/issue_watch/test_security_invariants.py (:451, :522, :584, :621, :697, :921), tests/issue_watch/test_no_text.py (:464), tests/issue_watch/test_cli.py (:582), tests/issue_watch/test_cycle.py, tests/issue_watch/test_cli_e2e.py, tests/issue_watch/test_crash_injection.py and tests/issue_watch/conftest.py (:279). The prompt constants and input lists change too: `PROMPT` (test_launch.py:36), `PROMPT_SHAPE` (test_no_text.py:66), `_PROMPT_RE` (test_security_invariants.py:67) and the accepted and rejected input lists (test_security_invariants.py:79-111, test_launch.py:89 and :121-134), where `/sc:issue --claim 1` (test_security_invariants.py:81) moves from accepted to rejected; these line numbers are at base 0406ef5b0 and are found again after the rebase. A grep for `--claim`, `PROMPT_PATTERN` and `build_claim_prompt` found 113 mentions in 11 files, which also include docs/designs/issue-watcher.md, docs/designs/issue-watcher-setup.md, launch.py and cycle.py, so the test list above is part of that set, not all of it. This is the last code change that switches the watcher off the governed agent, so it ships only when a coordinator is running, because after it no agent starts for a claimed issue until the coordinator starts the worker.

Start condition: waits on the recorded first live test (Task 20) and on a running coordinator that has the duties of Task 9. Q35 is answered B1b.

Acceptance criteria:
- T11.AC1: `uv run pytest tests/issue_watch/ -v` passes with the full suite, including `test_prompt_regex_property` (security invariants :451) generating only the new form and the NFR-001 tests rejecting every other input.
- T11.AC2: A test pins the 12-element argv with the longer prompt, the `retry_argv` form with `--retry-launch <id>` before `--json`, and that `dispatch.json` entries have the same keys as before.
- T11.AC3: A test asserts that `build_claim_prompt(9)` returns exactly `/sc:issue --claim 9 --pipeline none`, that the old form `/sc:issue --claim 9` no longer matches `PROMPT_PATTERN`, and that `launch_argv` refuses it.
- T11.AC4: Two grep checks, each run before and after the change, replace the earlier pattern that could not match the f-string in the source. `grep -nF -- '--claim {n}' src/superclaude/cli/issue_watch/launch.py | grep -vc 'pipeline none'` and `grep -nF 'claim [1-9]' src/superclaude/cli/issue_watch/launch.py | grep -vc 'pipeline none'` each print 1 before the change (they match `build_claim_prompt` at line 92 and `PROMPT_PATTERN` at line 33 at base d4d1662a8) and must print 0 after it.
Global constraints: 
- Plan only. This is Plan B of two; Plan A (package `TASK-WF-planDecision6BFo-20261114-174909`) holds Tasks 16, 1, 2, 8, 3 to 7 and 19. The owner decisions are answered in Plan A Task 19; what stays open are facts the first live test must measure (Plan A Task 8). Task numbers are stable across both plans, so they are not contiguous here.
- File order is the gate. `/sc:implement` runs items in file order and ignores `Depends on` and `Start condition` text, so Task 20 (the owner-run gate: the first live test run and recorded in docs/designs/issue-pipeline-fu1.md) comes first and no later item runs before the owner has recorded it. This file has no managed-plan front matter on purpose, so `/sc:implement` cannot run it as a managed plan; run it only on the owner's separate go (it is already in its own package, so Plan A's archive does not touch it). A `Depends on` line names only a task earlier in this file or a task of Plan A. No push, PR, GitHub write or Orca write verb is authorized by this plan.
- Rebase first. This plan was written on base 0406ef5b0. origin/master is now d4d1662a8 and already holds PR #539 (sweep) and PR #548 (the D2 "claim-only" superseded note in docs/designs/issue-watcher.md). Every task below starts from a worktree based on current origin/master.
- Evidence for every factual claim is in ./artifacts/validation.md (read-only measurements, file and line citations, and what is UNVERIFIED). Real code locations are in ./artifacts/codegraph-grounding.md.
- Chosen claim-side change: B1b, the watcher claims with `--pipeline none` and the coordinator runs the existing `orca_worktree.py worktree` step, then `worker-start --worktree path:<that worktree>`. The owner confirmed it on 2026-11-14 and again on 2026-11-15 (Q35 = B1b; the first reply wrote "Q53 b1b" next to "2. Approved", read as Q35). B2, a new claim level, is not built.
- Owner answers: see Plan A Task 19.
- Owner decision Q34 (2026-11-14): the plan-writing worker runs without the launch-level guard (G1) for ONE test issue only. The written acceptance must cover the loss of the guard itself (no block on commit, push, merge, GitHub writes or /sc:implement), the owner writes that issue's text, and it is not stretched from the Decision 1 acceptance of permission checks off. Before any other issue runs through this flow, the guard is changed (G2, Tasks 13 to 15 of this file).
- Accepted earlier and carried here: only the coordinator tells the worker to proceed; one person-opened coordinator owns all watcher-claimed issues on this host with a lock per issue; nothing starts while the coordinator is down; one grant row per pipeline issue; one GitHub login on this host means an agent could apply the approval label or post the approval comment (Decision 4, accepted).
- New code goes in a new package `src/superclaude/cli/issue_pipeline/` and tests in `tests/issue_pipeline/`. The tests in tests/issue_watch/test_module_boundaries.py pin what each issue_watch module may import, and tests/issue_watch/test_no_text.py forbids a gh call that asks for comment text, so issue_pipeline imports from issue_watch and never the reverse.
- Never edit `.claude/` mirrors; edit `src/superclaude/` and run `make sync-dev`. Always stage `.dev/tasks` and the `src/` changes, never `.claude/`; commit only when the owner asks.
- The merged requirements file in the brainstorm folder is not edited by any task; Plan A Task 19 writes the change list for it inside this package.
- Every command is run with `uv run`.
Start sha: 38da36742f046ff385b8ae28a25042a98f949ee2
Diff against the start snapshot (git diff 38da36742f046ff385b8ae28a25042a98f949ee2 8557d78511473dcf43ea91494ef592a0e016d833, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T05:53:42Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents of build_claim_prompt/PROMPT_PATTERN are launch_argv, retry_argv and cycle._launch and status_report (callers, unchanged) plus the tests in the diff. make verify-sync is not needed: no installed primitive changed.
diff --git a/src/superclaude/cli/issue_watch/launch.py b/src/superclaude/cli/issue_watch/launch.py
index 7dc162ef3..1c5cf889b 100644
--- a/src/superclaude/cli/issue_watch/launch.py
+++ b/src/superclaude/cli/issue_watch/launch.py
@@ -30,7 +30,7 @@ ORCA_AGENT = "claude"
 MAX_ISSUE_NUMBER = 999_999_999
 """Largest issue number ``build_claim_prompt`` accepts (FR-012)."""
 
-PROMPT_PATTERN = re.compile(r"^/sc:issue --claim [1-9][0-9]{0,8}$")
+PROMPT_PATTERN = re.compile(r"^/sc:issue --claim [1-9][0-9]{0,8} --pipeline none$")
 """Every prompt ``build_claim_prompt`` can return, and nothing else."""
 
 OPERATION_ID_PATTERN = re.compile(r"^[A-Za-z0-9._:-]{1,128}$")
@@ -82,14 +82,14 @@ def _check_timeout(timeout: object) -> float:
 
 
 def build_claim_prompt(n: object) -> str:
-    """Return ``/sc:issue --claim <n>`` for an ``int`` in 1..999999999.
+    """Return ``/sc:issue --claim <n> --pipeline none`` for an ``int`` in 1..999999999.
 
     A ``bool``, a ``str``, a ``float`` or an out-of-range ``int`` raises
     ``ValueError`` (FR-012, design 9.3).
     """
     if type(n) is not int or not 1 <= n <= MAX_ISSUE_NUMBER:
         raise ValueError("issue number must be an int in 1..999999999")
-    return f"/sc:issue --claim {n}"
+    return f"/sc:issue --claim {n} --pipeline none"
 
 
 def launch_argv(orca: str, worktree: Path | str, prompt: str) -> list[str]:
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index 92f1a2445..bda4c01e7 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -237,7 +237,7 @@ def retry_argv(orca: str, n: int, cwd: str, op: str) -> list[str]:
         "--surface",
         "terminal",
         "--prompt",
-        f"/sc:issue --claim {n}",
+        f"/sc:issue --claim {n} --pipeline none",
         "--retry-launch",
         op,
         "--json",
@@ -601,10 +601,14 @@ def test_build_deps_wires_the_real_dependencies_from_the_config(config, monkeypa
     # The launcher is the Orca launcher and runs through a SubprocessRunner, with
     # the worktree as the working directory (the one call that passes cwd).
     assert isinstance(deps.launcher, launch.OrcaLauncher)
-    deps.launcher.launch("orca-x", config.worktree, "/sc:issue --claim 9", 30.0)
+    deps.launcher.launch(
+        "orca-x", config.worktree, "/sc:issue --claim 9 --pipeline none", 30.0
+    )
     assert seen == [
         (
-            launch.launch_argv("orca-x", config.worktree, "/sc:issue --claim 9"),
+            launch.launch_argv(
+                "orca-x", config.worktree, "/sc:issue --claim 9 --pipeline none"
+            ),
             30.0,
             str(config.worktree),
         )
diff --git a/tests/issue_watch/test_cli_e2e.py b/tests/issue_watch/test_cli_e2e.py
index 67b4dae3f..074cdcebe 100644
--- a/tests/issue_watch/test_cli_e2e.py
+++ b/tests/issue_watch/test_cli_e2e.py
@@ -252,7 +252,7 @@ def launch_argv_literal(orca: str, worktree: Path) -> list[str]:
         "--surface",
         "terminal",
         "--prompt",
-        "/sc:issue --claim 9",
+        "/sc:issue --claim 9 --pipeline none",
         "--json",
     ]
 
@@ -363,7 +363,7 @@ def test_fr010_fr013_eligible_issue_launches_once_through_orca_ide(tmp_path, stu
     )
     assert len([orca_ide, *launch_call["argv"]]) == 12
     assert launch_call["argv"][launch_call["argv"].index("--prompt") + 1] == (
-        "/sc:issue --claim 9"
+        "/sc:issue --claim 9 --pipeline none"
     )
     assert Path(launch_call["cwd"]).resolve() == watcher.config.worktree.resolve()
     # orca-ide is resolved first, so the plain orca stub is never called
diff --git a/tests/issue_watch/test_crash_injection.py b/tests/issue_watch/test_crash_injection.py
index ac4cbd17c..a58d43d77 100644
--- a/tests/issue_watch/test_crash_injection.py
+++ b/tests/issue_watch/test_crash_injection.py
@@ -35,7 +35,7 @@ from .conftest import (
 ISSUE = 9
 RERUNS = 5
 GAP_S = 300  # the clock moves 5 minutes before each run, as a timer would
-PROMPT = f"/sc:issue --claim {ISSUE}"
+PROMPT = f"/sc:issue --claim {ISSUE} --pipeline none"
 USER_ARGV = tuple(github.argv_user())
 
 
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 8e20fc637..79c11b50d 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -2380,7 +2380,7 @@ _LAUNCH_TRACE = [
     "items:9",
     "origin",
 ]
-_CLAIM_9 = "/sc:issue --claim 9"
+_CLAIM_9 = "/sc:issue --claim 9 --pipeline none"
 _T_MARK = T_APPROVED + timedelta(minutes=1)  # a claim marker after the approval
 _SHADOW_AT = "2026-11-07T13:00:00Z"  # CYCLE_NOW, as dry-run.json writes it
 
@@ -3769,7 +3769,7 @@ def test_s1_case_b_fifteen_eligible_issues_examine_and_launch_exactly_one__fr016
     lines1 = _lines_of(tmp_state, res1)
     assert (res1.exit_code, res1.launched_issue) == (0, 1)
     assert _decisions(lines1) == [(1, "launched")]
-    assert [c[2] for c in launcher.calls] == ["/sc:issue --claim 1"]
+    assert [c[2] for c in launcher.calls] == ["/sc:issue --claim 1 --pipeline none"]
     assert _touched(world) == {1}  # later candidates are neither read ...
     stored = tmp_state.load()
     assert dict(stored.considered) == {1: CYCLE_NOW}  # ... nor stamped
@@ -3780,8 +3780,8 @@ def test_s1_case_b_fifteen_eligible_issues_examine_and_launch_exactly_one__fr016
     res2, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
     assert _decisions(_lines_of(tmp_state, res2)) == [(2, "launched")]
     assert [c[2] for c in launcher.calls] == [
-        "/sc:issue --claim 1",
-        "/sc:issue --claim 2",
+        "/sc:issue --claim 1 --pipeline none",
+        "/sc:issue --claim 2 --pipeline none",
     ]
     assert sorted(tmp_state.load().entries) == [1, 2]
     assert dict(tmp_state.load().considered) == {
@@ -4244,7 +4244,9 @@ def _prompt_numbers(launcher) -> list[int]:
     """The issue numbers the launcher was asked for, after checking each prompt."""
     numbers = []
     for _orca, _worktree, prompt, _timeout in launcher.calls:
-        prefix, _, digits = prompt.rpartition(" ")
+        head, _, tail = prompt.rpartition(" ")
+        assert tail == "none" and head.endswith(" --pipeline")
+        prefix, _, digits = head[: -len(" --pipeline")].rpartition(" ")
         assert prefix == "/sc:issue --claim"
         assert digits.isdigit() and digits == str(int(digits))
         numbers.append(int(digits))
@@ -4358,7 +4360,10 @@ def test_acceptance_property(tmp_path, tmp_state, gh_world, count):
         assert made in (0, 1)  # at most one launch per cycle
         assert (res.exit_code, res.launched_issue is None) == (0, made == 0)
         if made:
-            assert launcher.calls[-1][2] == f"/sc:issue --claim {res.launched_issue}"
+            assert (
+                launcher.calls[-1][2]
+                == f"/sc:issue --claim {res.launched_issue} --pipeline none"
+            )
         world.clock.advance(_HALF_HOUR)
         return res, lines
 
@@ -4478,7 +4483,9 @@ def test_the_three_reserved_calls_remain_for_the_re_read__nfr009(
     assert _per_issue_calls(world) == 35
     assert _the_cycle_line(lines)["gh_calls"] == 2 + 35
     assert _reads(world, 9) == [] and _reads(world, 10) == []
-    assert [c[2] for c in deps.launcher.calls] == ["/sc:issue --claim 8"]
+    assert [c[2] for c in deps.launcher.calls] == [
+        "/sc:issue --claim 8 --pipeline none"
+    ]
     assert _entry(tmp_state, 8).state == "launched"
 
 
diff --git a/tests/issue_watch/test_launch.py b/tests/issue_watch/test_launch.py
index 84edcc654..245a072f5 100644
--- a/tests/issue_watch/test_launch.py
+++ b/tests/issue_watch/test_launch.py
@@ -33,14 +33,14 @@ from .conftest import result
 
 ORCA = "/opt/orca/bin/orca-ide"
 WORKTREE = "/work/tree"
-PROMPT = "/sc:issue --claim 9"
+PROMPT = "/sc:issue --claim 9 --pipeline none"
 
 # --- prompt (FR-012, design 9.3) ----------------------------------------------
 
 
 def test_ac7_prompt_accepts_only_the_int_nine__fr012_nfr001():
     """AC-7 FR-012 NFR-001: of the spec's seven inputs only ``9`` returns a prompt."""
-    assert build_claim_prompt(9) == "/sc:issue --claim 9"
+    assert build_claim_prompt(9) == "/sc:issue --claim 9 --pipeline none"
 
 
 @pytest.mark.parametrize("value", ["9", True, 0, -1, 10**9, 9.0])
@@ -60,8 +60,8 @@ def test_ac7_prompt_rejects_hostile_non_ints__fr012_nfr001(value):
 @pytest.mark.parametrize(
     ("value", "expected"),
     [
-        (1, "/sc:issue --claim 1"),
-        (999999999, "/sc:issue --claim 999999999"),
+        (1, "/sc:issue --claim 1 --pipeline none"),
+        (999999999, "/sc:issue --claim 999999999 --pipeline none"),
     ],
 )
 def test_ac7_prompt_accepts_both_range_ends__fr012(value, expected):
@@ -86,7 +86,7 @@ def test_ac8_launch_argv_equals_the_literal_twelve_elements__fr013():
         "--surface",
         "terminal",
         "--prompt",
-        "/sc:issue --claim 9",
+        "/sc:issue --claim 9 --pipeline none",
         "--json",
     ]
     assert len(argv) == 12
@@ -118,9 +118,17 @@ def test_ac8_orca_agent_constant_is_claude__fr013():
     "prompt",
     [
         "",
+        "/sc:issue --claim 9",
+        "/sc:issue --claim 9 --pipeline worktree",
+        "/sc:issue --claim 9 --pipeline none --pipeline full",
+        "/sc:issue --claim 9 --pipeline none ",
+        "/sc:issue --claim 0 --pipeline none",
+        "/sc:issue --claim 09 --pipeline none",
+        "/sc:issue --claim 1000000000 --pipeline none",
         "/sc:issue --claim 0",
         "/sc:issue --claim 09",
         "/sc:issue --claim 1000000000",
+        "/sc:issue --claim 9 --pipeline none --dangerously-skip-permissions",
         "/sc:issue --claim 9 --dangerously-skip-permissions",
         "/sc:issue --claim 9\n",
         "/sc:issue --claim 9\n/sc:issue --claim 10",
@@ -163,7 +171,7 @@ def test_ac9_retry_argv_puts_retry_launch_right_before_json__fr015():
         "--surface",
         "terminal",
         "--prompt",
-        "/sc:issue --claim 9",
+        "/sc:issue --claim 9 --pipeline none",
         "--retry-launch",
         "op-1",
         "--json",
@@ -916,3 +924,29 @@ def test_ac8_orca_agent_is_pinned_to_the_literal_claude__fr013_df11():
     assert ORCA_AGENT == "claude"
     assert ORCA_AGENT == EXPECTED_AGENT
     assert launch_argv(ORCA, WORKTREE, PROMPT)[4] == EXPECTED_AGENT
+
+
+# --- the claim prompt carries --pipeline none (Plan B Task 11) ------------------
+
+
+def test_build_claim_prompt_returns_exactly_the_pipeline_none_form():
+    assert build_claim_prompt(9) == "/sc:issue --claim 9 --pipeline none"
+
+
+def test_the_old_claim_prompt_no_longer_matches_and_launch_argv_refuses_it():
+    old = "/sc:issue --claim 9"
+    assert launch.PROMPT_PATTERN.fullmatch(old) is None
+    assert launch.PROMPT_PATTERN.fullmatch(build_claim_prompt(9)) is not None
+    with pytest.raises(ValueError):
+        launch_argv(ORCA, WORKTREE, old)
+    with pytest.raises(ValueError):
+        retry_argv(ORCA, WORKTREE, old, "op-1")
+
+
+def test_launch_and_retry_argv_keep_their_shape_with_the_longer_prompt():
+    prompt = build_claim_prompt(9)
+    argv = launch_argv(ORCA, WORKTREE, prompt)
+    assert len(argv) == 12 and argv[9:] == ["--prompt", prompt, "--json"]
+    retry = retry_argv(ORCA, WORKTREE, prompt, "op-1")
+    assert len(retry) == 14
+    assert retry[-4:] == [prompt, "--retry-launch", "op-1", "--json"]
diff --git a/tests/issue_watch/test_no_text.py b/tests/issue_watch/test_no_text.py
index 1b8257a06..93ce48e22 100644
--- a/tests/issue_watch/test_no_text.py
+++ b/tests/issue_watch/test_no_text.py
@@ -63,7 +63,7 @@ _REAL_BUILD_DEPS = cli.build_deps
 SENT = "PWNED-TITLE"
 STEM = "PWNED"  # a shorter needle also catches a truncated or re-cased copy
 HOSTILE_PAD = "x" * 600
-PROMPT_SHAPE = re.compile(r"^/sc:issue --claim [1-9][0-9]{0,8}$")
+PROMPT_SHAPE = re.compile(r"^/sc:issue --claim [1-9][0-9]{0,8} --pipeline none$")
 LOCAL_MOUNTINFO = "1 0 0:1 / / rw - ext4 /dev/sda1 rw\n"
 FILLER = "#"  # first character of the padding line the rotation test writes
 
@@ -462,7 +462,9 @@ def _build_scenarios() -> list[Scenario]:
 
 
 def _orca_reply(world: GhWorld, reply: CommandResult) -> None:
-    argv = launch.launch_argv(ORCA_PATH, world.config.worktree, "/sc:issue --claim 7")
+    argv = launch.launch_argv(
+        ORCA_PATH, world.config.worktree, "/sc:issue --claim 7 --pipeline none"
+    )
     world.runner.script[tuple(argv)] = reply
 
 
@@ -555,9 +557,9 @@ def test_a_launching_cycle_records_the_prompt_and_stays_clean(
     out = run.once()
     run.status()
     assert out.exit_code == 0 and "cycle: cycle_complete" in out.output
-    assert [c[2] for c in run.launcher.calls] == ["/sc:issue --claim 7"]
+    assert [c[2] for c in run.launcher.calls] == ["/sc:issue --claim 7 --pipeline none"]
     assert run.launcher.argvs[0][run.launcher.argvs[0].index("--prompt") + 1] == (
-        "/sc:issue --claim 7"
+        "/sc:issue --claim 7 --pipeline none"
     )
     assert run.spy.canary_served()
     run.check()
diff --git a/tests/issue_watch/test_security_invariants.py b/tests/issue_watch/test_security_invariants.py
index fa94daf57..cc9bc761d 100644
--- a/tests/issue_watch/test_security_invariants.py
+++ b/tests/issue_watch/test_security_invariants.py
@@ -2,8 +2,8 @@
 
 These tests pin the controls of design section 9.1 that cut across modules:
 
-- T1, NFR-001, AC-7: the only text after ``--prompt`` is ``/sc:issue --claim <n>``
-  for an ``int`` in 1..999999999, whatever GitHub, the config or the login holds.
+- T1, NFR-001, AC-7: the only text after ``--prompt`` is
+  ``/sc:issue --claim <n> --pipeline none`` for an ``int`` in 1..999999999, whatever GitHub, the config or the login holds.
 - T5, T9, NFR-002, NFR-003, AC-20: every argv the runner sees is one of the
   allowed forms, never names the upstream repository, ``{owner}``, a title or a
   body, and every REST path call carries ``--method GET`` (DF-28).
@@ -64,7 +64,7 @@ FORK = "IronbellyOrg/IronClaude"
 
 # Every prompt a launch may carry. ``fullmatch`` (not ``$``) so a trailing newline
 # fails too.
-_PROMPT_RE = re.compile(r"/sc:issue --claim [1-9][0-9]{0,8}")
+_PROMPT_RE = re.compile(r"/sc:issue --claim [1-9][0-9]{0,8} --pipeline none")
 _TEXT_FIELD = re.compile(r"(?i)\b(?:title|body\w*)\b")
 _REST_PATH = re.compile(
     r"repos/IronbellyOrg/IronClaude/issues/[1-9][0-9]{0,8}(?:/(?:events|comments))?"
@@ -90,6 +90,17 @@ HOSTILE = [
 # Strings that look like a claim prompt but are not one.
 PROMPT_ATTACKS = [
     "",
+    # the old claim prompt, without the level, is no longer a claim prompt
+    "/sc:issue --claim 1",
+    "/sc:issue --claim 9",
+    "/sc:issue --claim 9 --pipeline worktree",
+    "/sc:issue --claim 9 --pipeline full",
+    "/sc:issue --claim 9 --pipeline none ",
+    "/sc:issue --claim 9 --pipeline none\n",
+    "/sc:issue --claim 9 --pipeline  none",
+    "/sc:issue --claim 9 --pipeline none --pipeline full",
+    "/sc:issue --claim 9 --pipeline NONE",
+    "/sc:issue --pipeline none --claim 9",
     "/sc:issue --claim 0",
     "/sc:issue --claim 09",
     "/sc:issue --claim 1000000000",
@@ -214,7 +225,7 @@ def _literal_launch(orca: str, worktree: object, n: int) -> tuple[str, ...]:
         "--surface",
         "terminal",
         "--prompt",
-        f"/sc:issue --claim {n}",
+        f"/sc:issue --claim {n} --pipeline none",
         "--json",
     )
 
@@ -290,7 +301,7 @@ def classify_argv(argv: object, worktree: object) -> str:
     assert len(argv) == 12 and argv[1:3] == ["agent", "launch"], shown
     prompt = argv[10]
     assert is_claim_prompt(prompt), shown
-    assert tuple(argv) == _literal_launch(argv[0], worktree, int(prompt.split()[-1])), (
+    assert tuple(argv) == _literal_launch(argv[0], worktree, int(prompt.split()[2])), (
         shown
     )
     return "launch"
@@ -466,7 +477,7 @@ def test_prompt_regex_property(tmp_path):
         if is_claim_number(value):
             valid["valid"] += 1
             prompt = build_claim_prompt(value)
-            assert prompt == f"/sc:issue --claim {value}", where
+            assert prompt == f"/sc:issue --claim {value} --pipeline none", where
             assert is_claim_prompt(prompt), where
             argv = launch_argv(ORCA_PATH, worktree, prompt)
             assert len(argv) == 12 and argv[10] == prompt, where
@@ -508,7 +519,9 @@ def test_prompt_regex_property(tmp_path):
     for k, n in enumerate(numbers):
         ran = run_world(tmp_path / f"cycle-{k}", lambda w, n=n: w.issue(n))
         assert (ran.result.exit_code, ran.result.launched_issue) == (0, n), n
-        assert ran.prompts == [f"/sc:issue --claim {n}"], f"cycle {k}: issue {n}"
+        assert ran.prompts == [f"/sc:issue --claim {n} --pipeline none"], (
+            f"cycle {k}: issue {n}"
+        )
         assert all(is_claim_prompt(p) for p in ran.prompts), n
         assert ran.store.load().entries[n].launches == 1, n
 
@@ -555,7 +568,9 @@ def test_hostile_labels_logins_and_commenters_never_reach_the_prompt(tmp_path, h
     ran = run_world(tmp_path, build)
     assert ran.result.exit_code == 0 and ran.result.reason == "cycle_complete"
     assert ran.result.launched_issue == 9
-    assert ran.prompts == ["/sc:issue --claim 9"], f"hostile: {hostile!r:.100}"
+    assert ran.prompts == ["/sc:issue --claim 9 --pipeline none"], (
+        f"hostile: {hostile!r:.100}"
+    )
     assert ran.forms == list(SCENARIOS["eligible"].forms)
     for argv in ran.argvs:
         assert not any(hostile in arg for arg in argv), (
@@ -590,7 +605,7 @@ def test_hostile_config_labels_stay_one_argv_element_and_never_reach_the_prompt(
         config_over={"trigger_label": trigger, "approval_label": approval},
     )
     assert (ran.result.exit_code, ran.result.launched_issue) == (0, 9)
-    assert ran.prompts == ["/sc:issue --claim 9"]
+    assert ran.prompts == ["/sc:issue --claim 9 --pipeline none"]
     holders = [argv for argv in ran.argvs if any(trigger in arg for arg in argv)]
     assert len(holders) == 1 and holders[0][:3] == ("gh", "issue", "list"), holders
     assert holders[0][holders[0].index("--label") + 1] == trigger  # one element
@@ -919,7 +934,7 @@ def test_both_graphql_constants_name_the_literal_repository_and_only_read(name):
     ],
 )
 def test_launch_argv_is_the_twelve_element_list_with_no_extra_flag(orca, worktree):
-    argv = launch_argv(orca, worktree, "/sc:issue --claim 9")
+    argv = launch_argv(orca, worktree, "/sc:issue --claim 9 --pipeline none")
     assert argv == [
         orca,
         "agent",
@@ -931,7 +946,7 @@ def test_launch_argv_is_the_twelve_element_list_with_no_extra_flag(orca, worktre
         "--surface",
         "terminal",
         "--prompt",
-        "/sc:issue --claim 9",
+        "/sc:issue --claim 9 --pipeline none",
         "--json",
     ]
     assert len(argv) == 12
@@ -956,7 +971,7 @@ def test_the_launch_the_cycle_makes_is_the_literal_argv_in_the_worktree(tmp_path
             "--surface",
             "terminal",
             "--prompt",
-            "/sc:issue --claim 9",
+            "/sc:issue --claim 9 --pipeline none",
             "--json",
         )
     ]
@@ -966,3 +981,33 @@ def test_the_launch_the_cycle_makes_is_the_literal_argv_in_the_worktree(tmp_path
     ]
     # Only the launch carries the prompt flag; no gh or git argv has one.
     assert [a for a in ran.argvs if "--prompt" in a] == ran.launches
+
+
+# The keys of a dispatch.json entry are unchanged by the longer claim prompt
+# (Plan B Task 11); this list is written out here, not imported.
+_DISPATCH_ENTRY_KEYS = {
+    "issue",
+    "state",
+    "attempts",
+    "launches",
+    "operation_id",
+    "approver_id",
+    "approval_event_id",
+    "approved_at",
+    "launch_cwd",
+    "launch_login",
+    "launch_account_id",
+    "consumed_at",
+    "pending_at",
+    "created_at",
+    "updated_at",
+    "lease_expires_at",
+    "last_reason",
+}
+
+
+def test_dispatch_json_entries_keep_their_keys_with_the_pipeline_none_prompt(tmp_path):
+    ran = run_world(tmp_path, lambda w: w.issue(9))
+    assert ran.prompts == ["/sc:issue --claim 9 --pipeline none"]
+    raw = json.loads((ran.store.state_dir / "dispatch.json").read_text("utf-8"))
+    assert set(raw["entries"]["9"]) == _DISPATCH_ENTRY_KEYS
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
