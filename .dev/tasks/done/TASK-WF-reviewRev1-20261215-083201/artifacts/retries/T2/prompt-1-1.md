3fc870778c7155e2fee088bb3a3e133518371eca
Review one task for spec compliance.

Task brief: ## Task 2: Rewrite the proof command and step R3 so the proof head cannot change

Depends on: Task 1

Covers review findings CR-01 and CR-16 (see ./source.md section 7 rows CR-01 and CR-16; section 8 item 1).

In `docs/developer-guide/branch-protection.md` change the proof paragraph that starts `Open and watch it with` (under the heading `### The proof: a throwaway pull request into the staging branch`) and the R3 row of the step table:

- The command becomes `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`. `--monitor 3` stays typed (the release-testing design names it for a frozen run).
- Delete the final sentence `If `--monitor 3` proposes a fix for a comment line, stop the run and record why.` and say in its place why the flag is there: at level 3 the skill applies, commits and pushes a fix with no operator step, and `--frozen-head` caps the run at level 1 and never changes the head.
- State that `--timeout` (default 600 seconds, raised here to 1800 to match the release script's frozen command in `src/superclaude/skills/sc-release-protocol/scripts/release.sh`) does not lengthen the 300 second silence window after which a quiet review bot counts as absent (`src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md`, the silence window bullet), using the words `does not lengthen the 300 second silence window`.
- Add one sentence for the cost: a frozen proof does not exercise the level 3 draft path (at level 3 the skill opens the pull request as a draft and holds it, as the Required Input row for `--merge-guard` in `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` says), which is the path fix pull requests into the staging branch take; a second proof that tests it is the owner's choice. Use the words `level 3 draft path`.
- Add the instruction to push the head branch before the command runs, with the words `push the head branch`: `gh pr create --head` pushes nothing and the skill expects a published branch (CR-16).
- Rewrite the R3 row: after fixing a vendor setting, close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request, because a frozen run cannot ask a bot to review again; the same pull request is never re-run. Use the words `new proof pull request` and `fresh head`. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open.

Acceptance criteria (ids in source order):
T2.AC1: Every test added in Task 1 for the proof section and the R3 row passes, with the passing run saved at `./artifacts/t2-after.log`.
T2.AC2: The proof paragraph still holds the exact heading line `## Generator-Constraint Considered` instruction, the trivial-commit instruction for `src/superclaude/cli/swarm/merge.py` and `src/superclaude/cli/pipeline/gates.py`, and the statements that the pull request cannot merge and the agent never merges.
T2.AC3: The evidence table rows P1 to P8 and the clean-up paragraph are unchanged; the other tests of `tests/docs/test_branch_protection_rulesets.py` that read the guide still pass.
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
Start sha: 3fc870778c7155e2fee088bb3a3e133518371eca
Diff against the start snapshot: diff --git a/docs/developer-guide/branch-protection.md b/docs/developer-guide/branch-protection.md
index 5cae71f92..ae331bbe4 100644
--- a/docs/developer-guide/branch-protection.md
+++ b/docs/developer-guide/branch-protection.md
@@ -90,7 +90,7 @@ Preconditions: the slices that add the roles file, the staging ruleset file `.gi
 | R0 | Confirm the preconditions: the development tip holds the roles file, the staging ruleset file, the workflow lists and the safety lists; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 6 and `~/.claude/hooks/launch-level-pre-push.sh` reads version 4 | agent, read-only | no |
 | R1 | Create the staging branch from the development tip (commands below) and keep the printed sha | a person in their own shell (a launched agent session cannot do it); any account with push access | no |
 | R2 | Apply the staging ruleset and read it back (commands below) | the owner | yes (creating a ruleset) |
-| R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a review bot silent, fix that vendor setting (it needs an owner of the app account) and run R6 again | the owner, only if needed | only the vendor settings, and those need the app owner |
+| R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a review bot silent, fix that vendor setting (it needs an owner of the app account), then close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request: a frozen run cannot ask a bot to review again, and the same pull request is never run twice. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open | the owner, only if needed | only the vendor settings, and those need the app owner |
 | R4 | Sign the GitHub CLI in as the owner's admin account (not the `maintain` account, whose role no scope can raise) and add the read scopes (`read:project` is for the `project-automations` item, which reads the organization project): `gh auth login -h github.com`, then `gh auth refresh -h github.com -s admin:org -s admin:repo_hook -s read:project` | the owner | yes (an admin login) |
 | R5 | As that admin account run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every item except `review-bots` and `ci-checks` must print `PASS`. Also run the two local checks below | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |
 | R6 | Run the proof pull request (next section). Then, as the same admin account, `uv run python scripts/staging_parity.py --cut-from <sha> --pr <N>` must print `PARITY_OK items=21` | the agent for the pull request, the owner for the parity run | the parity run: yes |
@@ -126,7 +126,7 @@ grep -n -i branch .pre-commit-config.yaml   # no hit
 
 ### The proof: a throwaway pull request into the staging branch
 
-Open and watch it with `/sc:pr-submit --monitor 3 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`. The body must hold the exact heading line `## Generator-Constraint Considered` followed by one sentence (for example "Proof pull request only: the comment line changes no behaviour"), because the proof commit touches a gate file and the Contract workflow fails a body without that heading; a red Contract check from a missing heading is a defect of the proof, not a result. Cut the head branch from the staging tip with one trivial commit: append the comment line `# staging-setup proof, do not merge` to `src/superclaude/cli/swarm/merge.py` (it matches the Boundary Guards path filter) and to `src/superclaude/cli/pipeline/gates.py` (it matches the Contract workflow's `**/gates.py` filter). The pull request cannot merge without a code-owner approval or the admin bypass; nobody gives or uses either, and the agent never merges. If `--monitor 3` proposes a fix for a comment line, stop the run and record why.
+First push the head branch (the cut described below): `gh pr create --head` pushes nothing, and the skill expects a published branch. Then open and watch the pull request with `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`. `--frozen-head` is there because at level 3 the skill applies, commits and pushes a fix with no operator step; the flag caps the run at level 1 and the proof head never changes. `--timeout` (default 600 seconds, raised here to 1800 to match the frozen command of the release script, `src/superclaude/skills/sc-release-protocol/scripts/release.sh`) does not lengthen the 300 second silence window after which a quiet review bot counts as absent (`src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md`). A frozen proof does not exercise the level 3 draft path (at level 3 the skill opens the pull request as a draft and holds it, as the `--merge-guard` row of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` says), which is the path fix pull requests into the staging branch take; a second proof that tests it is the owner's choice. The body must hold the exact heading line `## Generator-Constraint Considered` followed by one sentence (for example "Proof pull request only: the comment line changes no behaviour"), because the proof commit touches a gate file and the Contract workflow fails a body without that heading; a red Contract check from a missing heading is a defect of the proof, not a result. Cut the head branch from the staging tip with one trivial commit: append the comment line `# staging-setup proof, do not merge` to `src/superclaude/cli/swarm/merge.py` (it matches the Boundary Guards path filter) and to `src/superclaude/cli/pipeline/gates.py` (it matches the Contract workflow's `**/gates.py` filter). The pull request cannot merge without a code-owner approval or the admin bypass; nobody gives or uses either, and the agent never merges.
 
 The proof passes only when all of this is observed and recorded:
 

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t2-after.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 21 items

tests/docs/test_branch_protection_rulesets.py ....s..............FF      [100%]

=================================== FAILURES ===================================
E   AssertionError: assert 'on the machine that runs the agents' in '| R5 | As that admin account run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every ite...cks below | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |'
     +  where '| R5 | As that admin account run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every ite...cks below | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |' = _step_row('R5')
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:273: AssertionError: assert 'on the machine that runs the agents' in '| R5 | As that admin account run `uv run python scripts/staging_parity.py --cut-from <the sha R1 printed>`. Every ite...cks below | the owner | yes (admin reads: bypass actors, Actions settings, hooks, keys, apps, organization settings) |'
E   AssertionError: assert 'on the machine that runs the agents' in '| R6 | Run the proof pull request (next section). Then, as the same admin account, `uv run python scripts/staging_par...must print `PARITY_OK items=21` | the agent for the pull request, the owner for the parity run | the parity run: yes |'
     +  where '| R6 | Run the proof pull request (next section). Then, as the same admin account, `uv run python scripts/staging_par...must print `PARITY_OK items=21` | the agent for the pull request, the owner for the parity run | the parity run: yes |' = _step_row('R6')
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/docs/test_branch_protection_rulesets.py:273: AssertionError: assert 'on the machine that runs the agents' in '| R6 | Run the proof pull request (next section). Then, as the same admin account, `uv run python scripts/staging_par...must print `PARITY_OK items=21` | the agent for the pull request, the owner for the parity run | the parity run: yes |'
=========================== short test summary info ============================
FAILED tests/docs/test_branch_protection_rulesets.py::test_parity_runs_name_the_machine_that_runs_the_agents[R5]
FAILED tests/docs/test_branch_protection_rulesets.py::test_parity_runs_name_the_machine_that_runs_the_agents[R6]
SKIPPED [1] tests/docs/test_branch_protection_rulesets.py:124: the plan package is not in this checkout
=================== 2 failed, 18 passed, 1 skipped in 1.14s ====================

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
