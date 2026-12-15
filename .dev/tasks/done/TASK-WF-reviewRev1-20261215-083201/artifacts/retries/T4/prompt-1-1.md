e49212aac395327cd9c94d365b4b8d6a6e9ecd9b
Review one task for spec compliance.

Task brief: ## Task 4: Make the real GitHub reader treat a cut or failed answer as no answer

Covers review finding CR-06 (see ./source.md section 7 row CR-06; section 8 item 2).

Add the tests first in `tests/identity/test_staging_parity.py`. They call the real `gh_read` from `scripts/staging_parity.py` (the `parity` fixture of `tests/identity/conftest.py` loads the module) with `subprocess.run` replaced by a fake that returns a `CompletedProcess` with a chosen `returncode` and `stdout`.

Defect cases (they fail before the fix): a 200 status line with a body cut off and exit code 1 (expected `(0, None)`); a 200 status line with an unparsable body and exit code 0 (expected `(0, None)`). Also through `run_parity`, the override `{"orgs/IronbellyOrg/actions/secrets": (200, None)}` must make the `secrets-and-environments` item not `PASS`.

Preservation cases (they pass before and after): a 404 with a JSON message body and exit code 1 (expected `(404, {...})`, because items such as `branch_exists`, the protection reads and `codeowners` treat a 404 as an ordinary answer); a 500 with an unparsable body (the status stays 500); empty output with exit code 1 (status 0); and a healthy 200 with a JSON body (expected `(200, body)`).

Run them first and save the output as `./artifacts/t4-before.log`.

Then in `scripts/staging_parity.py` change `gh_read` so that a non-zero exit code, or a body that does not parse, is a failed read (status 0, body None) only when the reported status is a 2xx or is missing; a 4xx or 5xx keeps its status and body. Change `secrets_and_environments` at the organization secrets read (`status, _ = gh_read(f"orgs/{ORG}/actions/secrets")`) to keep the body and to treat a 200 whose body is not a dict as unreadable (`_bad`), so a cut 200 can no longer pass. Do not copy `gh_graphql`'s `200 if returncode == 0 else 0` rule (it is a separate reader and is not changed).

Acceptance criteria (ids in source order):
T4.AC1: The defect cases fail before the change and pass after it; the preservation cases (the 404 with a JSON body, the 500 with an unparsable body, the empty output with exit code 1, the healthy 200) pass before and after it; the before-run and after-run are saved under `./artifacts/`.
T4.AC2: The 23 callers of `gh_read` in `scripts/staging_parity.py` (`_effective`, `_check_names`, `ci_checks`, `classic_protection`, `_workflow_names`, `ruleset_file`, `secrets_and_environments`, `required_checks`, `codeowners`, `branch_exists`, `coder_monitor`, `default_branch`, `_rulesets`, `repo_wide_settings`, `hooks_and_keys`, `workflows`, `_listing`, `ruleset_bypass`, `actions_settings`, `_is_admin`, `dependency_bots`, `review_bots`, `installed_apps`) keep working: every test in `tests/identity/test_staging_parity.py` that passed before still passes, and `test_the_real_gh_read_refuses_a_call_that_carries_a_method` still passes.
T4.AC3: The script still never lets an item that raises, or an unreadable answer, count as `PASS`, and `PARITY_OK items=21` is still printed only when all 21 items pass.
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
Start sha: e49212aac395327cd9c94d365b4b8d6a6e9ecd9b
Diff against the start snapshot: diff --git a/scripts/staging_parity.py b/scripts/staging_parity.py
index 6d4f0367c..1a0cb2076 100644
--- a/scripts/staging_parity.py
+++ b/scripts/staging_parity.py
@@ -73,7 +73,13 @@ def gh_read(path: str) -> tuple[int, Any]:
     done = subprocess.run(
         ["gh", "api", "--include", path], capture_output=True, text=True, check=False
     )
-    return _status(done.stdout), _json(done.stdout)
+    status = _status(done.stdout)
+    body, parsed = _json(done.stdout)
+    # A 2xx answer that gh cut off (non-zero exit) or whose body does not parse is no answer at all.
+    # A 4xx or 5xx keeps its status and body: items read a 404 as an ordinary answer.
+    if (status == 0 or 200 <= status < 300) and (done.returncode != 0 or not parsed):
+        return 0, None
+    return status, body
 
 
 def _status(text: str) -> int:
@@ -81,12 +87,15 @@ def _status(text: str) -> int:
     return int(match.group(1)) if match else 0
 
 
-def _json(text: str) -> Any:
+def _json(text: str) -> tuple[Any, bool]:
+    """(parsed body or None, whether the body was readable): an absent body is readable."""
     parts = re.split(r"\r?\n\r?\n", text, maxsplit=1)
+    if len(parts) != 2 or not parts[1].strip():
+        return None, True
     try:
-        return json.loads(parts[1]) if len(parts) == 2 else None
+        return json.loads(parts[1]), True
     except ValueError:
-        return None
+        return None, False
 
 
 PROJECT_QUERY = 'query{organization(login:"IronbellyOrg"){projectV2(number:2){workflows(first:20){nodes{name enabled}}}}}'
@@ -539,10 +548,10 @@ def secrets_and_environments(c: Ctx):
         if status != 200 or not isinstance(data, dict):
             return _bad(status, f"{label} unreadable")
         reads[label] = data
-    status, _ = gh_read(f"orgs/{ORG}/actions/secrets")
+    status, org_secrets = gh_read(f"orgs/{ORG}/actions/secrets")
     if status in (401, 403, 404):
         return NEEDS_ADMIN, f"organization secrets: HTTP {status}"
-    if status != 200:
+    if status != 200 or not isinstance(org_secrets, dict):
         return _bad(status, "organization secrets unreadable")
     policy = [
         e.get("name")
diff --git a/tests/identity/test_staging_parity.py b/tests/identity/test_staging_parity.py
index 1d61e53e9..67bd82b71 100644
--- a/tests/identity/test_staging_parity.py
+++ b/tests/identity/test_staging_parity.py
@@ -215,3 +215,53 @@ def test_a_check_added_to_development_after_the_cut_does_not_fail_a_cut_from_run
     assert statuses["ci-checks"] == "PASS"
     _, statuses, _ = run_parity("--pr", "9", overrides=overrides)
     assert statuses["ci-checks"] == "FAIL"
+
+
+# The real reader (issue 1388, CR-06): a cut or failed 2xx answer is no answer; a 4xx or 5xx keeps its status.
+_BRANCH_PATH = f"{_API}/branches/staging"
+
+
+def _gh_says(monkeypatch, returncode, stdout):
+    def fake(args, **kwargs):
+        return subprocess.CompletedProcess(args, returncode, stdout, "")
+
+    monkeypatch.setattr(subprocess, "run", fake)
+
+
+def test_a_200_with_a_cut_body_and_a_failing_exit_code_is_no_answer(
+    parity, monkeypatch
+):
+    _gh_says(monkeypatch, 1, 'HTTP/2.0 200 OK\r\nContent-Type: x\r\n\r\n{"a": [1, 2')
+    assert parity.gh_read(_BRANCH_PATH) == (0, None)
+
+
+def test_a_200_with_an_unparsable_body_is_no_answer(parity, monkeypatch):
+    _gh_says(monkeypatch, 0, "HTTP/2.0 200 OK\r\nContent-Type: x\r\n\r\nnot json")
+    assert parity.gh_read(_BRANCH_PATH) == (0, None)
+
+
+def test_a_cut_organization_secrets_answer_is_not_a_pass(run_parity):
+    _, statuses, _ = run_parity(
+        *_FULL, overrides={"orgs/IronbellyOrg/actions/secrets": (200, None)}
+    )
+    assert statuses["secrets-and-environments"] != "PASS"
+
+
+def test_a_404_with_a_json_body_keeps_its_status_and_body(parity, monkeypatch):
+    _gh_says(monkeypatch, 1, 'HTTP/2.0 404 Not Found\r\n\r\n{"message": "Not Found"}')
+    assert parity.gh_read(_BRANCH_PATH) == (404, {"message": "Not Found"})
+
+
+def test_a_500_with_an_unparsable_body_keeps_its_status(parity, monkeypatch):
+    _gh_says(monkeypatch, 1, "HTTP/2.0 500 Server Error\r\n\r\n<html>oops</html>")
+    assert parity.gh_read(_BRANCH_PATH) == (500, None)
+
+
+def test_empty_output_and_a_failing_exit_code_is_no_answer(parity, monkeypatch):
+    _gh_says(monkeypatch, 1, "")
+    assert parity.gh_read(_BRANCH_PATH) == (0, None)
+
+
+def test_a_healthy_200_with_a_json_body_is_returned(parity, monkeypatch):
+    _gh_says(monkeypatch, 0, 'HTTP/2.0 200 OK\r\n\r\n{"name": "staging"}')
+    assert parity.gh_read(_BRANCH_PATH) == (200, {"name": "staging"})

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t4-before.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 30 items

tests/identity/test_staging_parity.py .......................FFF....     [100%]

=================================== FAILURES ===================================
E   assert (200, None) == (0, None)
      
      At index 0 diff: 200 != 0
      Use -v to get more diff
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/identity/test_staging_parity.py:235: assert (200, None) == (0, None)
E   assert (200, None) == (0, None)
      
      At index 0 diff: 200 != 0
      Use -v to get more diff
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/identity/test_staging_parity.py:240: assert (200, None) == (0, None)
E   AssertionError: assert 'PASS' != 'PASS'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/identity/test_staging_parity.py:247: AssertionError: assert 'PASS' != 'PASS'
=========================== short test summary info ============================
FAILED tests/identity/test_staging_parity.py::test_a_200_with_a_cut_body_and_a_failing_exit_code_is_no_answer
FAILED tests/identity/test_staging_parity.py::test_a_200_with_an_unparsable_body_is_no_answer
FAILED tests/identity/test_staging_parity.py::test_a_cut_organization_secrets_answer_is_not_a_pass
========================= 3 failed, 27 passed in 2.91s =========================


--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t4-after.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 263 items

tests/identity/test_github_files_and_floors.py ..................        [  6%]
tests/identity/test_roles_file.py ...............................        [ 18%]
tests/identity/test_staging_parity.py ..............................     [ 30%]
tests/org_rulesets/test_apply.py ...................................     [ 43%]
tests/org_rulesets/test_checks.py ...............................        [ 55%]
tests/org_rulesets/test_cli.py ...........................               [ 65%]
tests/org_rulesets/test_page.py ........s..                              [ 69%]
tests/org_rulesets/test_render.py .....................................  [ 83%]
tests/org_rulesets/test_runner.py ......................                 [ 92%]
tests/docs/test_branch_protection_rulesets.py ....s................      [100%]

======================== 261 passed, 2 skipped in 3.69s ========================

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor, confirmed by Read): gh_read has 23 callers, all inside scripts/staging_parity.py (the touched file): _effective, _check_names, ci_checks, classic_protection, _workflow_names, ruleset_file, secrets_and_environments, required_checks, codeowners, branch_exists, coder_monitor, default_branch, _rulesets, repo_wide_settings, hooks_and_keys, workflows, _listing, ruleset_bypass, actions_settings, _is_admin, dependency_bots, review_bots, installed_apps. _status and _json have one caller, gh_read. The test fixture tests/identity/conftest.py replaces gh_read, so only the new tests that patch subprocess.run exercise the real reader.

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
