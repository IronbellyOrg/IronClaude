001e04b44f452375d0b3d8d47f42651808d69b22
Review one task for spec compliance.

Task brief: ## Task 14: File the slice 2 issue and link it from the rename section of the runbook

Depends on: Task 3, Task 5

Covers review finding CR-07 (see ./source.md section 7 row CR-07; section 8 item 8).

Read slice 2 of the identity design with `git show origin/clayphi/release-identity-file:.dev/designs/20261210-identity-file/design.md` (the slice 2 text near its lines 160 to 195; the design file is not in this checkout). Write its description under `./artifacts/slice2-issue-description.md`: take the typed branch names out of installed text, hole 5 (`_DEFAULT_BASE_BRANCH = "integration"` in `src/superclaude/cli/reflect/config.py`), the review-rule sentence in `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` that still says `into `integration` or `master``, and test T1 `tests/identity/test_no_typed_names.py`. File it with `/sc:issue --create @./artifacts/slice2-issue-description.md --mode feature --type cli --depth standard` on `IronbellyOrg/IronClaude` (the finding's fix is the missing issue itself, so this is the one issue created besides issue 1388), and record its number and URL in `./artifacts/slice2-issue.md`.

In `docs/developer-guide/branch-protection.md`, section `## Rename a branch role`, add one sentence that typed branch names still in installed text are tracked in that issue, and add a pin in `tests/docs/test_branch_protection_rulesets.py` that the rename section names an issue number (a defect case, written first; output at `./artifacts/t14-before.log`).

Acceptance criteria (ids in source order):
T14.AC1: The issue exists on `IronbellyOrg/IronClaude` (its URL is read back with `gh issue view <N> --repo IronbellyOrg/IronClaude`), names the four parts above and does not repeat the review's full text.
T14.AC2: The runbook sentence and the pin pass, the pin failed before the sentence, and the other tests of the file still pass.
T14.AC3: No file of the slice 2 work (`reflect/config.py`, `merge-gate.md`, `test_no_typed_names.py`) is changed by this plan.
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
Start sha: 001e04b44f452375d0b3d8d47f42651808d69b22
Diff against the start snapshot: diff --git a/docs/developer-guide/branch-protection.md b/docs/developer-guide/branch-protection.md
index 06c8cd202..34231aee5 100644
--- a/docs/developer-guide/branch-protection.md
+++ b/docs/developer-guide/branch-protection.md
@@ -79,6 +79,8 @@ The roles file `.github/branch-roles.conf` names the development, staging and re
 5. Each branch holds its own copy of the roles file, so the rename reaches the staging and release branches through the normal promotions, and each branch's tests pass on its own copy.
 6. A later cleanup pull request drops the old names from the lists.
 
+These steps do not reach typed branch names that still sit in installed text (command and skill files, the worker brief, reflect's default base, the project instructions). Those are tracked in issue 1392 (use branch roles instead of typed branch names in installed text), which a rename should wait for or include.
+
 ## Set up the staging branch
 
 This is the owner's run sheet for creating the staging branch and proving it behaves like the development and release branches. Nothing in the repository runs it: a person with the right access does each step, and the agent only runs the read-only steps and the proof pull request. Role words are used throughout; read the real names with `git config -f .github/branch-roles.conf --get roles.<role>`.
diff --git a/tests/docs/test_branch_protection_rulesets.py b/tests/docs/test_branch_protection_rulesets.py
index 6500d6a92..222c2fd76 100644
--- a/tests/docs/test_branch_protection_rulesets.py
+++ b/tests/docs/test_branch_protection_rulesets.py
@@ -1,6 +1,7 @@
 """Pin the branch-protection ruleset JSON files (issue 702) and the guide that documents them."""
 
 import json
+import re
 from pathlib import Path
 
 import pytest
@@ -279,3 +280,17 @@ def test_evidence_p2_says_the_script_compares_the_tests_job_names_for_equality()
         "the script compares the job names of the `Tests` workflow for equality"
         in _step_row("P2")
     )
+
+
+def _rename_section():
+    text = _GUIDE.read_text(encoding="utf-8")
+    return text.split("## Rename a branch role", 1)[1].split(
+        "\n## Set up the staging branch", 1
+    )[0]
+
+
+def test_rename_section_says_where_typed_names_in_installed_text_are_tracked():
+    # CR-07: typed branch names still in installed text are tracked in a numbered issue, and the section says so.
+    section = _rename_section()
+    assert "typed branch names" in section
+    assert re.search(r"issue \d{3,5}", section)

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/slice2-issue.md
# Slice 2 issue (CR-07, Task 14)

- Issue: 1392, https://github.com/IronbellyOrg/IronClaude/issues/1392 (filed 2026-12-15 on `IronbellyOrg/IronClaude` through `/sc:issue --create`, mode feature, type cli, depth standard).
- Title: [FEATURE] Use branch roles, not typed branch names, in installed text and reflect's default base
- Read back after create: issue type Feature, label `enhancement`, Complexity field Medium.
- Related-issue check: 7 candidates shortlisted and ruled; #716, #992, #1388, #769, #1385 and #1386 Related, #1150 None; no Duplicate, Overlap or dependency, so no question was asked and nothing was posted on another issue.
- The issue names the four parts of slice 2: typed names in installed text (including the `CLAUDE.md` fallback line), reflect's `_DEFAULT_BASE_BRANCH` (`src/superclaude/cli/reflect/config.py:44`), the coordinator merge-gate sentence (`refs/merge-gate.md:5`), and the new `tests/identity/test_no_typed_names.py`.
- Draft files: `.dev/issues/1392/` (not staged by the skill).
- No file of slice 2 work was changed by Task 14.


--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t14-before.log
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 23 items

tests/docs/test_branch_protection_rulesets.py ....s.................F    [100%]

=================================== FAILURES ===================================
___ test_rename_section_says_where_typed_names_in_installed_text_are_tracked ___
tests/docs/test_branch_protection_rulesets.py:293: in test_rename_section_says_where_typed_names_in_installed_text_are_tracked
    assert "typed branch names" in section
E   assert 'typed branch names' in "\n\nThe roles file `.github/branch-roles.conf` names the development, staging and release branches. Old and new names..., and each branch's tests pass on its own copy.\n6. A later cleanup pull request drops the old names from the lists.\n"
=========================== short test summary info ============================
FAILED tests/docs/test_branch_protection_rulesets.py::test_rename_section_says_where_typed_names_in_installed_text_are_tracked
=================== 1 failed, 21 passed, 1 skipped in 1.38s ====================


--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t14-after.log
........................................................................ [ 95%]
........................................................................ [ 97%]
........................................................................ [ 98%]
............................................                             [100%]

================= 4360 passed, 27 skipped in 81.82s (0:01:21) ==================


--- new file (full contents): .dev/issues/1392/issue-body.md
<!-- /sc:issue feature template (simple). Evidence labels: VERIFIED means read in the current checkout; INFERRED means reasoned from that evidence; assumptions are labelled explicitly. -->

## Feature Summary

Complete slice 2 of the branch identity work: use branch roles instead of typed branch names in installed instructions, make reflect read its default base from those roles, and add a small test that prevents typed names from returning. Fix the coordinator's review-rule sentence first. This work does not create staging or block its creation.

## Problem Statement

VERIFIED: reflect's default-base constant, `_DEFAULT_BASE_BRANCH`, is still `"integration"` in `src/superclaude/cli/reflect/config.py:44`. Its base-selection helper uses that branch for `git merge-base` when neither an explicit base nor a task-start commit is supplied (`config.py:81-109`). INFERRED: a repository whose development role names another branch can fail base selection, or use the wrong history if the old branch still exists.

VERIFIED: the coordinator's review rule still names two concrete branches instead of the development, staging and release roles (`src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md:5`). Installed examples and worker instructions also carry typed names. These instructions must remain correct when a project renames its branches.

## User Story

As a project maintainer, I want installed commands and worker instructions to use branch roles, so that renaming a branch does not change which work gets reviewed or which base reflect compares against.

## Proposed Solution

Deliver all four parts, keeping the existing safety rules intact:

1. Replace typed branch names in the named installed text with role words or a value read from the roles file. Cover the auggie-review and impact examples, the claim launch prompt, the worker brief, the pr-submit default-base row and the project instructions. The Branch structure line in `CLAUDE.md` may state today's values once. Do not change runtime pr-submit behavior as part of this wording work.
2. Replace reflect's fixed default with a call-time read of the development role through the existing branch-role reader. Preserve the existing fallback and explicit-base precedence. Update the test that pins the default.
3. First change the coordinator merge-gate sentence to name branch roles, including staging, rather than two concrete names. Keep the approval requirement and merge permissions unchanged.
4. Add `tests/identity/test_no_typed_names.py`, a regression test for typed names in installed text. Use only a path allowlist: no counts, baseline file, stale-row check or docs scan. Include a test proving a new typed name outside the allowlist is rejected.

## Acceptance Criteria

- [ ] The installed-text scan finds no typed branch names outside its path allowlist: `uv run pytest tests/identity/test_no_typed_names.py -v`.
- [ ] Reflect selects the configured development branch in a repository without the old branch, and preserves explicit-base and task-start precedence: `uv run pytest tests/cli/reflect/test_base_precedence.py tests/core/test_default_branch_agreement.py -v`.
- [ ] The review-rule sentence names roles rather than two branch names, with the existing approval and merge permissions preserved.
- [ ] The new scan test passes on the real tree and rejects a typed name added outside the allowlist. It uses no counts, baseline file, stale-row check or docs scan.
- [ ] Tests that pin the changed launch prompt and worker brief are updated only where the required wording changes make them fail.
- [ ] Every changed file with a copy under `plugins/superclaude/` is mirrored. `make sync-dev` and `make verify-sync` pass; generated `.claude/` copies are not staged.
- [ ] The work remains independent of the GitHub-file and safety-floor slices and does not block creating staging.

## Out of Scope

- Slice 3, the general document conversion. Documents are converted by whoever next edits each file; the explicitly named `CLAUDE.md` changes remain in this issue.
- Slice 4, creating and proving staging, tracked by issue 1268, the branch identity work.
- Changes to `issue_watch/defaults.py` or the prompt fixture `evals.json`.
- Changes to GitHub files, branch roles themselves, safety floors, merge permissions or review requirements.
- Repeating the review text, implementing the coordinator merge commands, or changing unrelated pr-submit behavior.
- GitHub writes and changes to other sessions. The runbook's "Rename a branch role" section is tracking context, not permission for a document sweep.

## Components Affected (from `/sc:analyze`)

- VERIFIED: `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md:5`, the review-rule sentence to change first.
- VERIFIED: `src/superclaude/commands/auggie-review.md:37` and `src/superclaude/commands/impact.md:23`, installed examples naming a concrete comparison branch.
- VERIFIED: `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:20` and `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:30`, worker safety instructions naming concrete branches. Preserve the prohibitions while expressing them through roles.
- VERIFIED: `src/superclaude/commands/pr-submit.md:53`, the default-base row. It already describes the live repository default without a typed branch name; preserve that behavior.
- VERIFIED: `CLAUDE.md:67`, the fallback pull-request example; `CLAUDE.md:128-135`, branch structure and workflow wording in the same allowed file.
- VERIFIED: `src/superclaude/cli/reflect/config.py:44,259,312`, the fixed default and where it reaches base selection. `src/superclaude/cli/branch_roles.py:32-58` is the existing reader to reuse, not a requested edit.
- VERIFIED: `tests/core/test_default_branch_agreement.py:17-29`, the literal-name agreement test; `tests/cli/reflect/test_base_precedence.py:51-71`, existing precedence coverage; `tests/skills/test_launch_prompt_handoff.py`, launch-prompt wording tests; `tests/issue_pipeline/test_brief.py`, worker-brief tests. Add `tests/identity/test_no_typed_names.py`.

Static pass only: tests, lint and sync were not run. Codegraph: index_state=fresh, checked_at=2026-12-15T09:21:40Z; degraded: graph:unlisted. Access was CLI only, so the pass used Glob, Grep and Read. Augment search tools were unavailable. Same-name plugin searches found no copies of the named texts; differently named copies remain unchecked. The design named in the description is not present in this checkout and was not read from the other branch.

## Related Issues/PRs

- #716 (OPEN), coordinator merge-gate readiness work. Same gate, but shared readiness checks do not replace typed branch names.
- #992 (OPEN), review-panel unification. Same reflect configuration area, not the role-based default change.
- #1388 (OPEN), follow-up from the branch identity review. It leaves reflect's default and coordinator wording to this separate branch-name replacement work.
- #769 (CLOSED), trimming project startup instructions. Shares `CLAUDE.md`, but preserves rules rather than converting branch names.
- #1385 (OPEN), stale release guidance. It excludes `CLAUDE.md` from its repair; this issue changes branch naming, not release recovery or publication.
- #1386 (OPEN), post-release branch-selection checks. It preserves the live default-branch source while repairing tag and baseline checks, not role defaults or installed wording.

These are context links only. The validated rulings identify no duplicate, overlap or dependency.

## Priority

Medium: planned feature, the Medium trigger; reflect's explicit-base and task-start inputs provide a workaround for the fixed default.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: the development role, currently `integration` in `.github/branch-roles.conf:6`; read it again at claim time rather than carrying this value into installed text.

Allowed files, for implementation:

- `CLAUDE.md`
- `src/superclaude/commands/auggie-review.md`
- `src/superclaude/commands/impact.md`
- `src/superclaude/commands/pr-submit.md` (default-base row only)
- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`
- `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`
- `src/superclaude/cli/reflect/config.py`
- `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` (review-rule sentence only)
- `tests/core/test_default_branch_agreement.py`
- `tests/cli/reflect/test_base_precedence.py`
- `tests/skills/test_launch_prompt_handoff.py`
- `tests/issue_pipeline/test_brief.py`
- New `tests/identity/test_no_typed_names.py`
- Existing `plugins/superclaude/` copies of those exact source texts, if found; no new plugin surface is requested.

Assumption: keep the implementation diff under 300 changed lines, excluding generated development copies and workflow-owned plan files. Workflow commands may create their required `.dev/tasks/` package, which follows the repository's staging rule. `make sync-dev` may refresh generated `.claude/` copies; never stage them. Stop and ask first if the change needs other source files, a GitHub write, a broader scan exception, or changes to wording tests beyond the replacements explicitly requested here.

Commands, in order: `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`, using the preceding step's actual output path. These produce and execute the checked plan for this Medium feature; this issue body does not approve implementation or publication.

Steps, in order:

1. Fix the review-rule sentence in the coordinator merge-gate reference first, using all relevant roles and preserving the approval rule and existing merge permissions.
2. Convert the named examples, launch prompt, worker brief and project instructions. Check the already role-neutral pr-submit default-base row without changing its live-default behavior. Adjust only tests that pin the requested wording.
3. In reflect configuration, reuse the branch-role reader at call time, using the tasklist's repository root rather than assuming the tasklist sits at the root. Keep explicit base and task-start inputs ahead of default lookup. Update the default-agreement and precedence tests without modifying GitHub files or safety-floor hooks.
4. Add the small installed-text scan and its rejection test. Set its scan roots and path allowlist during design, keeping the explicitly excluded defaults and fixture unchanged. Mirror existing plugin copies, refresh development copies, then run the checks below. If unconverted text outside the allowed files prevents the scan passing, stop rather than adding a temporary baseline or broad exception.

Assumption: preserving the "existing fallback" includes preserving explicit-base and task-start precedence and the current unresolved-base error. The role reader itself raises errors for missing or invalid files, so design must establish and test the intended absent-file compatibility behavior before implementation; do not invent another fixed default or weaken validation.

Drawback: a path allowlist needs deliberate maintenance and does not convert the documents left out of this slice.

Rollback: revert only this issue's source, test and matching plugin changes, then regenerate development copies; do not rename branches or change remote settings.

## Test plan

- Tests to add or change:
  - [ ] `uv run pytest tests/cli/reflect/test_base_precedence.py -v`: add a case whose roles file names a different development branch and whose repository has no old branch. Assert the branch passed to merge-base, not just its returned commit. This case must fail before the fix. Preserve the explicit-base and task-start cases, including cases without a roles file, and test the compatibility behavior settled during design.
  - [ ] `uv run pytest tests/core/test_default_branch_agreement.py -v`: replace the literal-text agreement assertion with role-based behavior checks without requiring GitHub-file or hook edits.
  - [ ] `uv run pytest tests/identity/test_no_typed_names.py -v`: scan the installed-text tree, accept allowed paths and role wording, and reject a typed branch reference injected into a temporary scanned file outside the allowlist. Assumption: temporary files are sufficient to prove rejection without dirtying the checkout. Also check that excluded documents are not scanned. No count, baseline or stale-row checks.
  - [ ] `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/issue_pipeline/test_brief.py -v`: update the affected expected sentences while preserving push, commit, merge and force-push restrictions.
- Regression gate:
  - [ ] `uv run pytest tests/identity/ tests/cli/reflect/ tests/core/test_default_branch_agreement.py tests/skills/test_launch_prompt_handoff.py tests/issue_pipeline/test_brief.py -v` passes.
  - [ ] `make test` passes the full suite.
  - [ ] `make lint` passes.
  - [ ] `make sync-dev` succeeds, then `make verify-sync` passes.
- How a reviewer verifies:
  - [ ] `uv run pytest tests/identity/test_no_typed_names.py tests/cli/reflect/test_base_precedence.py -v` proves the real tree passes, an injected typed reference fails the scan, and a renamed development branch is selected without the old branch.
  - [ ] `git diff --check` passes; `git diff --cached` shows role wording without weaker safety rules, the four requested parts, and matching changes in any existing plugin copies.
  - [ ] `git diff --cached --name-only` lists only the implementation allowlist and required workflow-owned `.dev/tasks/` files, with no generated `.claude/` files, excluded fixture/defaults, general docs or unrelated session changes.

<!-- sc:issue:create template=issue-feature-simple -->

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor): the runbook sentence is read only by tests/docs/test_branch_protection_rulesets.py (new pin test_rename_section_says_where_typed_names_in_installed_text_are_tracked, failed before the sentence: ./artifacts/t14-before.log; after: ./artifacts/t14-after.log, tests/docs tests/identity tests/pr_submit tests/skills/test_worker_contract.py = 4360 passed, 27 skipped, ruff check clean, ruff format applied to the test file). The issue was filed through /sc:issue --create (repo IronbellyOrg/IronClaude, type Feature, label enhancement, Complexity Medium read back); the record is ./artifacts/slice2-issue.md; the issue body is .dev/issues/1392/issue-body.md. Read the live issue with `gh issue view 1392 --repo IronbellyOrg/IronClaude` is NOT available to you (read-only tools): check the body file and the record only. AC1 says the issue "names the four parts above": the four parts are (1) typed branch names in installed text including the CLAUDE.md fallback line, (2) reflect's _DEFAULT_BASE_BRANCH at src/superclaude/cli/reflect/config.py:44, (3) the coordinator merge-gate sentence at refs/merge-gate.md:5, (4) the new tests/identity/test_no_typed_names.py. No file of slice 2 work was changed (git diff names only the runbook, its test, artifacts).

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
