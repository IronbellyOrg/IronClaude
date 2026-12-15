16bc7a23208e71d626e9cdfbc2e6387ee3b40cd8
Review one task for spec compliance.

Task brief: ## Task 3: Name the machine that runs the agents in steps R5 and R6

Depends on: Task 2

Covers review finding CR-12 (see ./source.md section 7 row CR-12).

In `docs/developer-guide/branch-protection.md` edit the R5 row and the R6 row of the step table so each parity run is run `on the machine that runs the agents`, and add one sentence to the paragraph that starts `**The parity script.**` saying that the `installed-hooks` item reads the hooks of the machine that runs the script (default folder `~/.claude/hooks`, another folder through `--hooks-dir`, an option defined in `scripts/staging_parity.py`).

Acceptance criteria (ids in source order):
T3.AC1: The R5 and R6 tests of Task 1 pass.
T3.AC2: The script paragraph names `--hooks-dir` and `~/.claude/hooks`, and both appear in `scripts/staging_parity.py` (checked with a search before the sentence is written).
T3.AC3: Steps R4 and R8 (the admin sign-in and sign-back) are unchanged.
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
Start sha: 16bc7a23208e71d626e9cdfbc2e6387ee3b40cd8
Diff against the start snapshot: diff --git a/docs/developer-guide/branch-protection.md b/docs/developer-guide/branch-protection.md
index ae331bbe4..3605426cc 100644
--- a/docs/developer-guide/branch-protection.md
+++ b/docs/developer-guide/branch-protection.md
@@ -92,8 +92,8 @@ Preconditions: the slices that add the roles file, the staging ruleset file `.gi
 | R2 | Apply the staging ruleset and read it back (commands below) | the owner | yes (creating a ruleset) |
 | R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a review bot silent, fix that vendor setting (it needs an owner of the app account), then close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request: a frozen run cannot ask a bot to review again, and the same pull request is never run twice. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open | the owner, only if needed | only the vendor settings, and those need the app owner |
 | R4 | Sign the GitHub CLI in as the owner's admin account (not the `maintain` account, whose role no scope can raise) and add the read scopes (`read:project` is for the `project-automations` item, which reads the organization project): `gh auth login -h github.com`, then `gh auth refresh -h github.com -s admin:org -s admin:repo_hook -s read:project` | the owner | yes (an admin login) |
-| R5 | As that admin account run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every item except `review-bots` and `ci-checks` must print `PASS`. Also run the two local checks below | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |
-| R6 | Run the proof pull request (next section). Then, as the same admin account, `uv run python scripts/staging_parity.py --cut-from <sha> --pr <N>` must print `PARITY_OK items=21` | the agent for the pull request, the owner for the parity run | the parity run: yes |
+| R5 | As that admin account, on the machine that runs the agents, run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every item except `review-bots` and `ci-checks` must print `PASS`. Also run the two local checks below | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |
+| R6 | Run the proof pull request (next section). Then, as the same admin account, on the machine that runs the agents, `uv run python scripts/staging_parity.py --cut-from <sha> --pr <N>` must print `PARITY_OK items=21` | the agent for the pull request, the owner for the parity run | the parity run: yes |
 | R7 | Close the proof pull request, delete its branch, remove its project item, and paste the final parity output into the tracking issue | the agent (the owner if the guard refuses) | no |
 | R8 | Take the scopes R4 added back off the CLI: `gh auth refresh -h github.com -r admin:org -r admin:repo_hook -r read:project` (leave `read:project` out if the login already had it before R4), and sign in as the `maintain` account again | the owner | yes (the admin login) |
 
@@ -115,7 +115,7 @@ gh api "repos/IronbellyOrg/IronClaude/rules/branches/$stg" --jq '.[].type'
 
 To roll back: `gh api --method DELETE repos/IronbellyOrg/IronClaude/rulesets/<id>`, and, if nothing was built on the branch, `gh api --method DELETE repos/IronbellyOrg/IronClaude/git/refs/heads/$stg`.
 
-**The parity script.** `scripts/staging_parity.py` only reads GitHub; it refuses any call that carries a method, field or input flag. It prints one line per item (21 in all): `PASS`, `FAIL`, `NEEDS-ADMIN` (the endpoint answered 403, or showed `null` where an admin would see data) or `NEEDS-PR` (the item needs `--pr`). The last line is `PARITY_OK items=21` with exit 0 only when every item is `PASS`; otherwise it is `PARITY_FAIL fail=<a> needs_admin=<b> needs_pr=<c>` with exit 1. A `NEEDS-ADMIN` is never a pass. The `installed-apps` item lists every organization app with `contents: write` that is not one of the four expected ones, including an app installed only on other repositories (the read cannot tell which repositories an installation reaches), so a `FAIL` there is a list for the owner to review by hand, as under "Apply" above. `--cut-from <sha>` compares the staging branch with the fixed sha R1 printed, so a merge into the development branch during the run cannot make it fail; without it the staging tip and file-equality checks are reduced to "the files exist on the staging branch". `--pr <N>` is the proof pull request and enables `review-bots` and `ci-checks`.
+**The parity script.** `scripts/staging_parity.py` only reads GitHub; it refuses any call that carries a method, field or input flag. It prints one line per item (21 in all): `PASS`, `FAIL`, `NEEDS-ADMIN` (the endpoint answered 403, or showed `null` where an admin would see data) or `NEEDS-PR` (the item needs `--pr`). The last line is `PARITY_OK items=21` with exit 0 only when every item is `PASS`; otherwise it is `PARITY_FAIL fail=<a> needs_admin=<b> needs_pr=<c>` with exit 1. A `NEEDS-ADMIN` is never a pass. The `installed-hooks` item reads the hooks of the machine that runs the script (default folder `~/.claude/hooks`, another folder through `--hooks-dir`), so run the script on the machine that runs the agents. The `installed-apps` item lists every organization app with `contents: write` that is not one of the four expected ones, including an app installed only on other repositories (the read cannot tell which repositories an installation reaches), so a `FAIL` there is a list for the owner to review by hand, as under "Apply" above. `--cut-from <sha>` compares the staging branch with the fixed sha R1 printed, so a merge into the development branch during the run cannot make it fail; without it the staging tip and file-equality checks are reduced to "the files exist on the staging branch". `--pr <N>` is the proof pull request and enables `review-bots` and `ci-checks`.
 
 **Two local checks for R5** (they read this machine, not GitHub):
 

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t3-after.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 256 items

tests/docs/test_branch_protection_rulesets.py ....s................      [  8%]
tests/org_rulesets/test_apply.py ...................................     [ 21%]
tests/org_rulesets/test_checks.py ...............................        [ 33%]
tests/org_rulesets/test_cli.py ...........................               [ 44%]
tests/org_rulesets/test_page.py ........s..                              [ 48%]
tests/org_rulesets/test_render.py .....................................  [ 63%]
tests/org_rulesets/test_runner.py ......................                 [ 71%]
tests/identity/test_github_files_and_floors.py ..................        [ 78%]
tests/identity/test_roles_file.py ...............................        [ 91%]
tests/identity/test_staging_parity.py .......................            [100%]

=========================== short test summary info ============================
SKIPPED [1] tests/docs/test_branch_protection_rulesets.py:124: the plan package is not in this checkout
SKIPPED [1] tests/org_rulesets/test_page.py:137: the untracked issue summary is absent
======================== 254 passed, 2 skipped in 3.76s ========================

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
