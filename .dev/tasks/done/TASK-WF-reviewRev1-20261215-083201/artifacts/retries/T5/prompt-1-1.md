e72003a89503f329481b69cdcd00d04affa6fda5
Review one task for spec compliance.

Task brief: ## Task 5: Make the ci-checks item compare the job names of the Tests workflow for equality

Depends on: Task 3, Task 4

Covers review finding CR-05 (see ./source.md section 7 row CR-05; section 8 item 3).

In `scripts/staging_parity.py` the `ci_checks` item (with its helper `_check_names`) checks only that the reference names are present (`lacking = sorted(want - got)`) and prints "the same names" even when the proof head has more. Proof evidence P2 in `docs/developer-guide/branch-protection.md` asks for the same names of the workflow `Tests` (defined in `.github/workflows/test.yml`, `name: Tests`).

Add the tests first in `tests/identity/test_staging_parity.py` and extend the shared fake in `tests/identity/conftest.py` (`fake_world`). Today the healthy `actions/runs?head_sha=<sha>` answer returns the same runs for every head sha (`conftest.py` lines 157 to 158) and gives the runs no `id`. The extended fake gives each run an `id` that depends on the sha (or each case overrides the runs answer keyed on the head sha through the existing substring override of `fake_world`, lines 161 to 164), and a new answer for `actions/runs/<id>/jobs` lists the job names of that run, so the proof head and the reference head can have different job names. One rule drives every case (M1): each test sets both the old `check-runs` answer and the new jobs answer, with the same names in both unless the case is about a difference, and the default jobs answer lists the same names as the default `check-runs` answer for every sha. The unfixed `ci_checks` reads only `check-runs` (through `_check_names`) and never a job answer, so under this rule a case is a defect case exactly when the unfixed script gives a wrong result for its answers.

Defect cases (they fail before the fix): an extra job name on the proof head only, in both answers (the unfixed one-way check passes it; expected `FAIL`, naming the extra name); an empty reference set on the latest merged pull request, in both answers (expected `FAIL`, saying the reference has no `Tests` jobs); unreadable job answers with the `check-runs` answers healthy (the unfixed script never reads jobs and passes; expected a failure through `_bad`, never `PASS`); and the new PASS text for equal sets, which says how many job names of the `Tests` workflow were equal on both heads and that every workflow ran (the unfixed script prints a fixed text of its own) (M1). Preservation cases (they pass before and after): equal sets in both answers (expected `PASS`, the status only) (M1); a job name missing from the proof head, in both answers (expected `FAIL`, naming it, which the one-way check already did); an empty set on the proof head, in both answers (expected `FAIL`, which the unfixed script already gives because the reference names are then lacking; assert the status only) (M1); the choice of the latest merge by `merged_at`; the cut-from cut-off. Save the run as `./artifacts/t5-before.log`.

Then change `ci_checks`: read the runs of each head, keep the runs named `Tests`, read their jobs and compare the two sets of names for equality (union over the runs of that head); keep the existing selection of the latest merged pull request by `merged_at`, the cut-from cut-off and the check that every workflow has a run; replace the PASS text with what is compared. The existing cases that override `check-runs` (`test_the_latest_merge_is_chosen_by_merge_time_not_by_list_order`, `test_a_check_added_to_development_after_the_cut_does_not_fail_a_cut_from_run`) keep their intent: they keep their old `check-runs` overrides until `./artifacts/t5-before.log` is saved (so they pass in the before-run), and have their overrides moved to the new job answers after it (M1). If no other caller of `_check_names` remains, remove it.

Update the evidence row P2 of the runbook (`docs/developer-guide/branch-protection.md`) to say the script compares the job names of the `Tests` workflow for equality, and add one pin for that sentence in `tests/docs/test_branch_protection_rulesets.py` as a defect case, written and run before the runbook edit so that its failure is in `./artifacts/t5-before.log` (M1).

Acceptance criteria (ids in source order):
T5.AC1: The defect cases (the new PASS text and the P2 pin among them) fail before the change and pass after it; the preservation cases pass before and after it (the two moved cases keep their intent); both runs are saved under `./artifacts/`.
T5.AC2: `test_every_item_passes_in_a_healthy_world` passes, and the healthy fake world still ends `PARITY_OK items=21`.
T5.AC3: An extra `Tests` job on the proof head and an empty reference are no longer a `PASS`.
T5.AC4: The P2 row of the runbook and the PASS text of the script say the same thing, and the other 20 items are unchanged.
Global constraints: ## Constraints
- Add no size, line-count or file-count limit anywhere: no new test, constant or sentence that caps a skill, command, reference, plan or diff. Existing assertions and guidance of that kind are for issue 1379 and pull request 1381 to remove or keep; this plan edits none of them and does not remove the developer guide's real size guidance (group C of the review's section 6). Judge the pr-submit skill against the practice of the eight top skills (issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot, reflect) and the developer guide checklist, not against figures.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and confirm with `make verify-sync`. Stage no path of the project's `.claude` mirror except `.claude/settings.json`. Do not edit `CLAUDE.md` (guard tests tied to issue 769 refuse it); any patch it needs goes under `./artifacts/` and is listed in the pull request body as waiting for the issue 769 owner.
- Use `uv run` for every Python and test command. Use no `rm` command: scratch folders come from `mktemp -d` and stay; a test may remove its own temporary files with Python code inside `tmp_path`.
- Shared files (`tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`) are edited by other workers at the same time: keep every addition on a conflict and merge `origin/integration` before each push.
- Phases 1, 2 and 5 touch the runbook, the parity script, their tests and the disposition records. Phases 3 and 4 touch the pr-submit skill, command, references, user guides and `tests/pr_submit`. The two groups share no file, so they may go out as separate pull requests, each cut from `origin/integration` and never stacked on another pull request's branch, each opened through `/sc:pr-submit --monitor 3`. Nothing is merged. The only writes to GitHub that the tasks make themselves are the one issue filed in Task 14 and the one comment posted in Task 15; every other GitHub write goes through the pull requests.
- Create nothing on GitHub for OI-1: the staging branch, its ruleset, the hook install, the vendor bot settings and the parity run are owner-run admin work and stay OWNER-GATED. Issue 1268 stays open and no text says staging is ready.
- Owner choices taken without asking, on the authority of the launch prompt of issue 1388 and rule 4 of the brief (take the review's recommendation, or the safer option, and record it with what flipping it would change): they are recorded under "Answered by the builder" in `.dev/issues/1388/progress.md`. CR-02 records the freeze by reusing the existing `run_started` event (a lost flag fails open to level 3, so recording is the safer option); CR-03 gives the fallback review the level `L1+` and a frozen run passes `--no-remediation-offer`; CR-04 appends one clause to the Wave 4 bullet and leaves the plan gate line and its registry key alone; CR-05 rejects an empty reference instead of picking another merged pull request; CR-09 adds the pattern test and leaves the three loaders as they are.
- Tests are split by what they guard. A defect case guards a behaviour that is wrong today: it fails before the change and passes after it. A preservation case guards a behaviour that already works and must keep working: it passes before and after the change. Each task that adds tests names its preservation cases in its acceptance criteria and saves the run taken before the fix as `./artifacts/t<N>-before.log` (N is the task number; the log shows the defect cases failing and the preservation cases passing); the fix saves the passing run as `./artifacts/t<N>-after.log`. A task whose tests are all preservation cases says so and gives its own proof that the tests can fail.
- The final whole-plan checks belong to the executor: the full repository suite, lint (`make lint`), the format check and `make verify-sync`, with the actual command output saved under `./artifacts/`. They also include a search of `./artifacts/` and of the pull request body text written at the pull request step, which must find no sentence that calls the reference-model tests a live run (P1).
Start sha: e72003a89503f329481b69cdcd00d04affa6fda5
Diff against the start snapshot: diff --git a/docs/developer-guide/branch-protection.md b/docs/developer-guide/branch-protection.md
index 3605426cc..06c8cd202 100644
--- a/docs/developer-guide/branch-protection.md
+++ b/docs/developer-guide/branch-protection.md
@@ -133,7 +133,7 @@ The proof passes only when all of this is observed and recorded:
 | # | Evidence | How it is read |
 |---|---|---|
 | P1 | The pull request's base is the staging branch | `gh pr view <N> --repo IronbellyOrg/IronClaude --json baseRefName` |
-| P2 | CI runs: the workflow `Tests` ran on the pull request, with the same check names as the latest merged pull request into the development branch (today six: Test Summary, SuperClaude Doctor Check, Swarm imm acceptance lane, Swarm inv acceptance lane, Test on Python 3.10, and "Lint, Plugin, Sync and Dependency Checks") | `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/check-runs --jq '[.check_runs[].name]'` |
+| P2 | CI runs: the workflow `Tests` ran on the pull request, and the script compares the job names of the `Tests` workflow for equality with those of the latest merged pull request into the development branch, an empty set on either head being a failure (today six: Test Summary, SuperClaude Doctor Check, Swarm imm acceptance lane, Swarm inv acceptance lane, Test on Python 3.10, and "Lint, Plugin, Sync and Dependency Checks") | `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/check-runs --jq '[.check_runs[].name]'` (it lists every check of the commit, the path-filtered ones of P3 included; the script reads only the `Tests` jobs) |
 | P3 | The two path-filtered workflows ran (Boundary Guards, Contract) | the same read |
 | P4 | `augmentcode[bot]` reviewed or commented | the `/sc:pr-submit` return contract shows `reviewers.augment` as `present`, and `gh api repos/IronbellyOrg/IronClaude/pulls/<N>/reviews` |
 | P5 | `chatgpt-codex-connector[bot]` reviewed or commented | the contract shows `reviewers.codex` as `present`, same read |
diff --git a/scripts/staging_parity.py b/scripts/staging_parity.py
index 1a0cb2076..9d609a641 100644
--- a/scripts/staging_parity.py
+++ b/scripts/staging_parity.py
@@ -582,12 +582,25 @@ def _workflow_names(ref: str) -> tuple[int, list[str]]:
     return 200, names
 
 
-def _check_names(sha: str) -> tuple[int, set[str]]:
-    status, data = gh_read(f"{API}/commits/{sha}/check-runs?per_page=100")
-    runs = (data or {}).get("check_runs") if isinstance(data, dict) else None
-    if status != 200 or not isinstance(runs, list):
-        return status, set()
-    return 200, {r.get("name", "") for r in runs}
+TESTS_WORKFLOW = "Tests"
+
+
+def _run_jobs(sha: str) -> tuple[int, set[str], set[str]]:
+    """(status, names of the workflows that ran on `sha`, job names of its `Tests` runs)."""
+    status, runs = gh_read(f"{API}/actions/runs?head_sha={sha}&per_page=100")
+    listed = runs.get("workflow_runs") if isinstance(runs, dict) else None
+    if status != 200 or not isinstance(listed, list):
+        return status, set(), set()
+    jobs: set[str] = set()
+    for run in listed:
+        if run.get("name") != TESTS_WORKFLOW:
+            continue
+        status, data = gh_read(f"{API}/actions/runs/{run.get('id')}/jobs?per_page=100")
+        found = data.get("jobs") if isinstance(data, dict) else None
+        if status != 200 or not isinstance(found, list):
+            return status, set(), set()
+        jobs |= {j.get("name", "") for j in found}
+    return 200, {r.get("name") for r in listed}, jobs
 
 
 def review_bots(c: Ctx):
@@ -617,9 +630,9 @@ def ci_checks(c: Ctx):
     sha, base = pull["head"]["sha"], pull["base"]["ref"]
     if base != c.stg:
         return FAIL, f"pull request {c.pr} targets {base}, not {c.stg}"
-    status, got = _check_names(sha)
+    status, ran, got = _run_jobs(sha)
     if status != 200:
-        return _bad(status, "check runs of the proof head unreadable")
+        return _bad(status, "runs or jobs of the proof head unreadable")
     status, closed = gh_read(
         f"{API}/pulls?state=closed&base={c.dev}&sort=updated&direction=desc&per_page=30"
     )
@@ -642,25 +655,27 @@ def ci_checks(c: Ctx):
     merged = max(merges, key=lambda p: p["merged_at"], default=None)
     if status != 200 or merged is None:
         return _bad(status, "no merged pull request into the development branch found")
-    status, want = _check_names(merged["head"]["sha"])
+    status, _, want = _run_jobs(merged["head"]["sha"])
     if status != 200:
-        return _bad(status, "check runs of the latest merged pull request unreadable")
-    lacking = sorted(want - got)
+        return _bad(status, "runs or jobs of the latest merged pull request unreadable")
+    if not want:
+        return FAIL, f"the latest merged pull request has no {TESTS_WORKFLOW} jobs"
+    if not got:
+        return FAIL, f"the proof head has no {TESTS_WORKFLOW} jobs"
     status, names = _workflow_names(c.stg)
     if status != 200:
         return _bad(status, f"workflow names on {c.stg} unreadable")
-    status, runs = gh_read(f"{API}/actions/runs?head_sha={sha}&per_page=100")
-    ran = (
-        {r.get("name") for r in (runs or {}).get("workflow_runs", [])}
-        if status == 200
-        else set()
-    )
+    lacking, extra = sorted(want - got), sorted(got - want)
     silent = sorted(set(names) - ran)
-    if lacking or silent:
-        return FAIL, f"missing check names {lacking}; workflows with no run {silent}"
+    if lacking or extra or silent:
+        return FAIL, (
+            f"{TESTS_WORKFLOW} job names missing from the proof head {lacking}; "
+            f"only on the proof head {extra}; workflows with no run {silent}"
+        )
     return (
         PASS,
-        f"{len(got)} checks, the same names as the latest merged pull request; every workflow ran",
+        f"{len(got)} job names of the {TESTS_WORKFLOW} workflow, the same on both heads; "
+        "every workflow ran",
     )
 
 
diff --git a/tests/docs/test_branch_protection_rulesets.py b/tests/docs/test_branch_protection_rulesets.py
index 0888e279b..6500d6a92 100644
--- a/tests/docs/test_branch_protection_rulesets.py
+++ b/tests/docs/test_branch_protection_rulesets.py
@@ -271,3 +271,11 @@ def test_step_r3_opens_a_new_proof_pull_request_from_a_fresh_head():
 @pytest.mark.parametrize("step", ["R5", "R6"])
 def test_parity_runs_name_the_machine_that_runs_the_agents(step):
     assert "on the machine that runs the agents" in _step_row(step)
+
+
+def test_evidence_p2_says_the_script_compares_the_tests_job_names_for_equality():
+    # CR-05: the script compares the job names of the `Tests` workflow on both heads for equality.
+    assert (
+        "the script compares the job names of the `Tests` workflow for equality"
+        in _step_row("P2")
+    )
diff --git a/tests/identity/conftest.py b/tests/identity/conftest.py
index 57233340d..c61485f95 100644
--- a/tests/identity/conftest.py
+++ b/tests/identity/conftest.py
@@ -51,6 +51,11 @@ def _workflow_names():
     ]
 
 
+def run_id(sha, workflow):
+    """The id the fake gives the run of `workflow` on head `sha`: it depends on both."""
+    return int(sha[:8], 16) * 100 + _workflow_names().index(workflow)
+
+
 def fake_world(admin=True, apps=None, overrides=None):
     """A `gh_read` that answers every read of a healthy repository.
 
@@ -155,7 +160,17 @@ def fake_world(admin=True, apps=None, overrides=None):
         if "/check-runs" in p:
             return 200, {"check_runs": [{"name": n} for n in CHECKS]}
         if "/actions/runs?head_sha=" in p:
-            return 200, {"workflow_runs": [{"name": n} for n in _workflow_names()]}
+            sha = p.split("head_sha=")[1].split("&")[0]
+            return 200, {
+                "workflow_runs": [
+                    {"name": n, "id": run_id(sha, n)} for n in _workflow_names()
+                ]
+            }
+        if "/actions/runs/" in p and "/jobs" in p:
+            ident = int(p.split("/actions/runs/")[1].split("/")[0])
+            name = _workflow_names()[ident % 100]
+            names = CHECKS if name == "Tests" else ["A job of another workflow"]
+            return 200, {"jobs": [{"name": n} for n in names]}
         return 404, None
 
     def read(path):
@@ -167,6 +182,21 @@ def fake_world(admin=True, apps=None, overrides=None):
     return read
 
 
+@pytest.fixture
+def tests_jobs():
+    """tests_jobs(sha, names) -> the override that gives the `Tests` run of head `sha` those job names."""
+
+    def entry(sha, names):
+        return {
+            f"/actions/runs/{run_id(sha, 'Tests')}/jobs": (
+                200,
+                {"jobs": [{"name": n} for n in names]},
+            )
+        }
+
+    return entry
+
+
 @pytest.fixture(scope="session")
 def parity():
     """scripts/staging_parity.py under a unique module name (it defines dataclasses)."""
diff --git a/tests/identity/test_staging_parity.py b/tests/identity/test_staging_parity.py
index 67bd82b71..39e4e59f5 100644
--- a/tests/identity/test_staging_parity.py
+++ b/tests/identity/test_staging_parity.py
@@ -169,16 +169,17 @@ def test_a_workflow_file_only_on_staging_fails_a_cut_from_run(run_parity):
     assert statuses["workflows"] == "FAIL"
 
 
-def test_the_latest_merge_is_chosen_by_merge_time_not_by_list_order(run_parity):
+def test_the_latest_merge_is_chosen_by_merge_time_not_by_list_order(
+    run_parity, tests_jobs
+):
     old, new = "d" * 40, "c" * 40
     closed = [
         {"merged_at": "2026-12-01", "head": {"sha": old}},
         {"merged_at": "2026-12-10", "head": {"sha": new}},
     ]
-    only_old = (200, {"check_runs": [{"name": "Only the old one"}]})
     overrides = {
         "/pulls?state=closed": (200, closed),
-        f"/commits/{old}/check-runs": only_old,
+        **tests_jobs(old, ["Only the old one"]),
     }
     _, statuses, _ = run_parity(*_FULL, overrides=overrides)
     assert statuses["ci-checks"] == "PASS"
@@ -196,7 +197,7 @@ def test_a_status_check_required_by_classic_protection_is_found(run_parity):
 
 
 def test_a_check_added_to_development_after_the_cut_does_not_fail_a_cut_from_run(
-    run_parity,
+    run_parity, tests_jobs
 ):
     later = {
         "merged_at": "2026-12-11T09:00:00Z",
@@ -206,10 +207,7 @@ def test_a_check_added_to_development_after_the_cut_does_not_fail_a_cut_from_run
     cut = {"merged_at": "2026-12-10", "head": {"sha": "c" * 40}}
     overrides = {
         "/pulls?state=closed": (200, [later, cut]),
-        f"/commits/{'e' * 40}/check-runs": (
-            200,
-            {"check_runs": [{"name": "A job added after the cut"}]},
-        ),
+        **tests_jobs("e" * 40, ["A job added after the cut"]),
     }
     _, statuses, _ = run_parity(*_FULL, overrides=overrides)
     assert statuses["ci-checks"] == "PASS"
@@ -265,3 +263,69 @@ def test_empty_output_and_a_failing_exit_code_is_no_answer(parity, monkeypatch):
 def test_a_healthy_200_with_a_json_body_is_returned(parity, monkeypatch):
     _gh_says(monkeypatch, 0, 'HTTP/2.0 200 OK\r\n\r\n{"name": "staging"}')
     assert parity.gh_read(_BRANCH_PATH) == (200, {"name": "staging"})
+
+
+# ci-checks compares the job names of the `Tests` workflow on both heads for equality (issue 1388, CR-05).
+# One rule drives every case: each test sets the old check-runs answer and the jobs answer of a head to the
+# same names, unless the case is about a difference.
+_PROOF, _LATEST = "b" * 40, "c" * 40
+_TWO = ["Test Summary", "Test on Python 3.10"]
+
+
+def _both(tests_jobs, sha, names):
+    return {
+        f"/commits/{sha}/check-runs": (
+            200,
+            {"check_runs": [{"name": n} for n in names]},
+        ),
+        **tests_jobs(sha, names),
+    }
+
+
+def _ci_line(lines):
+    return next(ln for ln in lines if " ci-checks:" in ln)
+
+
+def test_ci_checks_equal_sets_pass(run_parity):
+    _, statuses, _ = run_parity(*_FULL)
+    assert statuses["ci-checks"] == "PASS"
+
+
+def test_ci_checks_pass_text_counts_the_equal_job_names(run_parity):
+    _, _, lines = run_parity(*_FULL)
+    line = _ci_line(lines)
+    assert "2 job names of the Tests workflow" in line
+    assert "every workflow ran" in line
+
+
+def test_ci_checks_an_extra_job_on_the_proof_head_fails(run_parity, tests_jobs):
+    overrides = _both(tests_jobs, _PROOF, [*_TWO, "A job only the proof has"])
+    _, statuses, lines = run_parity(*_FULL, overrides=overrides)
+    assert statuses["ci-checks"] == "FAIL"
+    assert "A job only the proof has" in _ci_line(lines)
+
+
+def test_ci_checks_a_job_missing_from_the_proof_head_fails_and_is_named(
+    run_parity, tests_jobs
+):
+    overrides = _both(tests_jobs, _PROOF, _TWO[:1])
+    _, statuses, lines = run_parity(*_FULL, overrides=overrides)
+    assert statuses["ci-checks"] == "FAIL"
+    assert "Test on Python 3.10" in _ci_line(lines)
+
+
+def test_ci_checks_an_empty_reference_fails(run_parity, tests_jobs):
+    overrides = _both(tests_jobs, _LATEST, [])
+    _, statuses, lines = run_parity(*_FULL, overrides=overrides)
+    assert statuses["ci-checks"] == "FAIL"
+    assert "no Tests jobs" in _ci_line(lines)
+
+
+def test_ci_checks_an_empty_proof_set_fails(run_parity, tests_jobs):
+    _, statuses, _ = run_parity(*_FULL, overrides=_both(tests_jobs, _PROOF, []))
+    assert statuses["ci-checks"] == "FAIL"
+
+
+def test_ci_checks_unreadable_job_answers_are_never_a_pass(run_parity):
+    _, statuses, _ = run_parity(*_FULL, overrides={"/jobs": (500, None)})
+    assert statuses["ci-checks"] != "PASS"

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t5-before.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 108 items

tests/identity/test_github_files_and_floors.py ..................        [ 16%]
tests/identity/test_roles_file.py ...............................        [ 45%]
tests/identity/test_staging_parity.py ...............................FF. [ 76%]
F.F                                                                      [ 79%]
tests/docs/test_branch_protection_rulesets.py ....s................F     [100%]

=================================== FAILURES ===================================
E   AssertionError: assert '2 job names of the Tests workflow' in 'PASS ci-checks: 2 checks, the same names as the latest merged pull request; every workflow ran'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/identity/test_staging_parity.py:299: AssertionError: assert '2 job names of the Tests workflow' in 'PASS ci-checks: 2 checks, the same names as the latest merged pull request; every workflow ran'
E   AssertionError: assert 'PASS' == 'FAIL'
      
      - FAIL
      + PASS
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/identity/test_staging_parity.py:306: AssertionError: assert 'PASS' == 'FAIL'
E   AssertionError: assert 'PASS' == 'FAIL'
      
      - FAIL
      + PASS
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/identity/test_staging_parity.py:322: AssertionError: assert 'PASS' == 'FAIL'
E   AssertionError: assert 'PASS' != 'PASS'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/identity/test_staging_parity.py:333: AssertionError: assert 'PASS' != 'PASS'
E   assert 'the script compares the job names of the `Tests` workflow for equality' in '| P2 | CI runs: the workflow `Tests` ran on the pull request, with the same check names as the latest merged pull req... Dependency Checks") | `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/check-runs --jq \'[.check_runs[].name]\'` |'
     +  where '| P2 | CI runs: the workflow `Tests` ran on the pull request, with the same check names as the latest merged pull req... Dependency Checks") | `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/check-runs --jq \'[.check_runs[].name]\'` |' = _step_row('P2')
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:278: assert 'the script compares the job names of the `Tests` workflow for equality' in '| P2 | CI runs: the workflow `Tests` ran on the pull request, with the same check names as the latest merged pull req... Dependency Checks") | `gh api repos/IronbellyOrg/IronClaude/commits/<sha>/check-runs --jq \'[.check_runs[].name]\'` |'
=========================== short test summary info ============================
FAILED tests/identity/test_staging_parity.py::test_ci_checks_pass_text_counts_the_equal_job_names
FAILED tests/identity/test_staging_parity.py::test_ci_checks_an_extra_job_on_the_proof_head_fails
FAILED tests/identity/test_staging_parity.py::test_ci_checks_an_empty_reference_fails
FAILED tests/identity/test_staging_parity.py::test_ci_checks_unreadable_job_answers_are_never_a_pass
FAILED tests/docs/test_branch_protection_rulesets.py::test_evidence_p2_says_the_script_compares_the_tests_job_names_for_equality
=================== 5 failed, 102 passed, 1 skipped in 5.71s ===================


--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t5-after.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 271 items

tests/identity/test_github_files_and_floors.py ..................        [  6%]
tests/identity/test_roles_file.py ...............................        [ 18%]
tests/identity/test_staging_parity.py .................................. [ 30%]
...                                                                      [ 31%]
tests/org_rulesets/test_apply.py ...................................     [ 44%]
tests/org_rulesets/test_checks.py ...............................        [ 56%]
tests/org_rulesets/test_cli.py ...........................               [ 66%]
tests/org_rulesets/test_page.py ........s..                              [ 70%]
tests/org_rulesets/test_render.py .....................................  [ 83%]
tests/org_rulesets/test_runner.py ......................                 [ 91%]
tests/docs/test_branch_protection_rulesets.py ....s.................     [100%]

======================== 269 passed, 2 skipped in 9.95s ========================

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor, confirmed by Read): _check_names (removed) had one caller, ci_checks in scripts/staging_parity.py (updated in this diff); a repository-wide Grep for `_check_names` finds no other use (the other hits are unrelated test names). ci_checks is called only through the ITEMS table of scripts/staging_parity.py. New helper _run_jobs has one caller (ci_checks). tests/identity/conftest.py fake_world is used by the run_parity fixture for every test of tests/identity; the new run ids and jobs answer are additive (the old check-runs answer is unchanged). The 23 callers of gh_read are unchanged.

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
