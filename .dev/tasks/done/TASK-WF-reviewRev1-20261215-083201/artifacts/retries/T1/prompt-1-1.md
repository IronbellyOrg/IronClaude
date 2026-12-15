fd12bfd5256496524d023655dbb14f0e58728cdf
Review one task for spec compliance.

Task brief: ## Task 1: Add the failing runbook tests for the proof step, steps R3, R5 and R6

Covers review findings CR-01, CR-12 and CR-16 (see ./source.md section 7, rows CR-01, CR-12, CR-16, and section 8 item 1).

In `tests/docs/test_branch_protection_rulesets.py` (it already reads the runbook as `_GUIDE`, `docs/developer-guide/branch-protection.md`) add tests that read the proof section, which runs from the heading `### The proof: a throwaway pull request into the staging branch` to the heading `## Other IronbellyOrg repos`, and the step table rows that start with `| R3 |`, `| R5 |` and `| R6 |`. The tests pin these exact phrases, which Task 2 and Task 3 then write into the runbook. All of them are defect cases, because the phrases are absent today:

- the proof command contains `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800`
- the proof section does not contain `proposes a fix`
- the proof section contains `does not lengthen the 300 second silence window`
- the proof section contains `level 3 draft path`
- the proof section contains `push the head branch`
- the R3 row contains `new proof pull request` and `fresh head`, and does not contain `run R6 again`
- the R5 row and the R6 row each contain `on the machine that runs the agents`

Run the new tests against the unmodified runbook and keep the output as `./artifacts/t1-before.log`.

Acceptance criteria (ids in source order):
T1.AC1: The new tests exist in `tests/docs/test_branch_protection_rulesets.py` and every one fails on the unmodified `docs/developer-guide/branch-protection.md`, with the failing output saved at `./artifacts/t1-before.log`; this task has no preservation case.
T1.AC2: The existing tests of that file (`test_guide_has_apply_and_check_commands`, `test_guide_has_other_repos_section`, `test_branch_rulesets`) are not edited and still pass, because they read the same guide text.
T1.AC3: The tests use only text from the runbook and no network, and contain no line, word or file-count assertion.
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
Start sha: fd12bfd5256496524d023655dbb14f0e58728cdf
Diff against the start snapshot: diff --git a/tests/docs/test_branch_protection_rulesets.py b/tests/docs/test_branch_protection_rulesets.py
index 63c110534..7ab1e249a 100644
--- a/tests/docs/test_branch_protection_rulesets.py
+++ b/tests/docs/test_branch_protection_rulesets.py
@@ -223,3 +223,53 @@ def test_guide_has_other_repos_section():
     for block in blocks:
         if "enforcement=active" in block:
             assert "--method DELETE" not in block
+
+
+# Staging proof (issue 1388, CR-01, CR-12, CR-16): the proof run must not be able to push a fix to its own head.
+_PROOF_HEADING = "### The proof: a throwaway pull request into the staging branch"
+
+
+def _proof_section():
+    text = _GUIDE.read_text(encoding="utf-8")
+    return text.split(_PROOF_HEADING, 1)[1].split("\n## Other IronbellyOrg repos", 1)[0]
+
+
+def _step_row(step):
+    lines = _GUIDE.read_text(encoding="utf-8").splitlines()
+    return next(ln for ln in lines if ln.startswith(f"| {step} |"))
+
+
+def test_proof_command_is_a_frozen_run_with_the_long_timeout():
+    section = _proof_section()
+    assert "/sc:pr-submit --monitor 3 --frozen-head --timeout 1800" in section
+
+
+def test_proof_no_longer_tells_the_runner_to_stop_a_proposed_fix():
+    # At level 3 the skill commits and pushes a fix with no operator step, so the sentence cannot be a guard.
+    assert "proposes a fix" not in _proof_section()
+
+
+def test_proof_says_the_timeout_leaves_the_silence_window_alone():
+    assert (
+        "does not lengthen the 300 second silence window" in _proof_section()
+    )
+
+
+def test_proof_names_the_level_3_draft_path_it_does_not_exercise():
+    assert "level 3 draft path" in _proof_section()
+
+
+def test_proof_tells_the_runner_to_push_the_head_branch():
+    assert "push the head branch" in _proof_section()
+
+
+def test_step_r3_opens_a_new_proof_pull_request_from_a_fresh_head():
+    row = _step_row("R3")
+    assert "new proof pull request" in row
+    assert "fresh head" in row
+    assert "run R6 again" not in row
+
+
+@pytest.mark.parametrize("step", ["R5", "R6"])
+def test_parity_runs_name_the_machine_that_runs_the_agents(step):
+    assert "on the machine that runs the agents" in _step_row(step)

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t1-before.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 21 items

tests/docs/test_branch_protection_rulesets.py ....s........FFFFFFFF      [100%]

=================================== FAILURES ===================================
E   assert '/sc:pr-submit --monitor 3 --frozen-head --timeout 1800' in "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n"
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:244: assert '/sc:pr-submit --monitor 3 --frozen-head --timeout 1800' in "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n"
E   AssertionError: assert 'proposes a fix' not in '\n\nOpen an...s nothing.\n'
      
      'proposes a fix' is contained here:
        onitor 3` proposes a fix for a comment line, stop the run and record why.
      ?           ++++++++++++++
        
        The proof passes only when all of this is observed and recorded:
        ...
      
      ...Full output truncated, use '-vv' to show
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:249: AssertionError: assert 'proposes a fix' not in '\n\nOpen an...s nothing.\n'
E   assert 'does not lengthen the 300 second silence window' in "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n"
     +  where "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n" = _proof_section()
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:253: assert 'does not lengthen the 300 second silence window' in "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n"
E   assert 'level 3 draft path' in "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n"
     +  where "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n" = _proof_section()
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:259: assert 'level 3 draft path' in "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n"
E   assert 'push the head branch' in "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n"
     +  where "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n" = _proof_section()
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:263: assert 'push the head branch' in "\n\nOpen and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value...IronbellyOrg --id <item id>`), and check that `git ls-remote --heads origin 'proof/staging-setup-*'` prints nothing.\n"
E   AssertionError: assert 'new proof pull request' in '| R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is...e app account) and run R6 again | the owner, only if needed | only the vendor settings, and those need the app owner |'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:268: AssertionError: assert 'new proof pull request' in '| R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is...e app account) and run R6 again | the owner, only if needed | only the vendor settings, and those need the app owner |'
E   AssertionError: assert 'on the machine that runs the agents' in '| R5 | As that admin account run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every ite...cks below | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |'
     +  where '| R5 | As that admin account run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every ite...cks below | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |' = _step_row('R5')
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:275: AssertionError: assert 'on the machine that runs the agents' in '| R5 | As that admin account run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every ite...cks below | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |'
E   AssertionError: assert 'on the machine that runs the agents' in '| R6 | Run the proof pull request (next section). Then, as the same admin account, `uv run python scripts/staging_par...must print `PARITY_OK items=21` | the agent for the pull request, the owner for the parity run | the parity run: yes |'
     +  where '| R6 | Run the proof pull request (next section). Then, as the same admin account, `uv run python scripts/staging_par...must print `PARITY_OK items=21` | the agent for the pull request, the owner for the parity run | the parity run: yes |' = _step_row('R6')
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:275: AssertionError: assert 'on the machine that runs the agents' in '| R6 | Run the proof pull request (next section). Then, as the same admin account, `uv run python scripts/staging_par...must print `PARITY_OK items=21` | the agent for the pull request, the owner for the parity run | the parity run: yes |'
=========================== short test summary info ============================
FAILED tests/docs/test_branch_protection_rulesets.py::test_proof_command_is_a_frozen_run_with_the_long_timeout
FAILED tests/docs/test_branch_protection_rulesets.py::test_proof_no_longer_tells_the_runner_to_stop_a_proposed_fix
FAILED tests/docs/test_branch_protection_rulesets.py::test_proof_says_the_timeout_leaves_the_silence_window_alone
FAILED tests/docs/test_branch_protection_rulesets.py::test_proof_names_the_level_3_draft_path_it_does_not_exercise
FAILED tests/docs/test_branch_protection_rulesets.py::test_proof_tells_the_runner_to_push_the_head_branch
FAILED tests/docs/test_branch_protection_rulesets.py::test_step_r3_opens_a_new_proof_pull_request_from_a_fresh_head
FAILED tests/docs/test_branch_protection_rulesets.py::test_parity_runs_name_the_machine_that_runs_the_agents[R5]
FAILED tests/docs/test_branch_protection_rulesets.py::test_parity_runs_name_the_machine_that_runs_the_agents[R6]
SKIPPED [1] tests/docs/test_branch_protection_rulesets.py:124: the plan package is not in this checkout
=================== 8 failed, 12 passed, 1 skipped in 1.11s ====================

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: none beyond the files in the diff (Grep/Read floor).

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
