---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-reviewRev1-20261215-065846
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Repair every finding of the conformance review of --frozen-head and the branch-names and staging set-up (issue 1388), revision 1

Source: ./source.md
Goal: Every finding of the review (the Blocking CR-01, the Medium CR-02 to CR-09, the Notes CR-10 to CR-16 and the open item OI-1) ends in the repository with a repaired text, script or test whose check failed before the change, or with a recorded owner gate or evidence of no change; the staging proof run can no longer push a fix to its own head; and staging is not called ready. The source also holds a `Revision 1` section listing the defects of the first plan; this plan repairs them.

## Constraints

- Add no size, line-count or file-count limit anywhere: no new test, constant or sentence that caps a skill, command, reference, plan or diff. Existing assertions and guidance of that kind are for issue 1379 and pull request 1381 to remove or keep; this plan edits none of them and does not remove the developer guide's real size guidance (group C of the review's section 6). Judge the pr-submit skill against the practice of the eight top skills (issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot, reflect) and the developer guide checklist, not against figures.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and confirm with `make verify-sync`. Stage no path of the project's `.claude` mirror except `.claude/settings.json`. Do not edit `CLAUDE.md` (guard tests tied to issue 769 refuse it); any patch it needs goes under `./artifacts/` and is listed in the pull request body as waiting for the issue 769 owner.
- Use `uv run` for every Python and test command. Use no `rm` command: scratch folders come from `mktemp -d` and stay; a test may remove its own temporary files with Python code inside `tmp_path`.
- Shared files (`tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`) are edited by other workers at the same time: keep every addition on a conflict and merge `origin/integration` before each push.
- Phases 1, 2 and 5 touch the runbook, the parity script, their tests and the disposition records. Phases 3 and 4 touch the pr-submit skill, command, references, user guides and `tests/pr_submit`. The two groups share no file, so they may go out as separate pull requests, each cut from `origin/integration` and never stacked on another pull request's branch, each opened through `/sc:pr-submit --monitor 3`. Nothing is merged. The only writes to GitHub that the tasks make themselves are the one issue filed in Task 14 and the one comment posted in Task 15; every other GitHub write goes through the pull requests.
- Create nothing on GitHub for OI-1: the staging branch, its ruleset, the hook install, the vendor bot settings and the parity run are owner-run admin work and stay OWNER-GATED. Issue 1268 stays open and no text says staging is ready.
- Owner choices taken without asking, on the authority of the launch prompt of issue 1388 and rule 4 of the brief (take the review's recommendation, or the safer option, and record it with what flipping it would change): they are recorded under "Answered by the builder" in `.dev/issues/1388/progress.md`. CR-02 records the freeze by reusing the existing `run_started` event (a lost flag fails open to level 3, so recording is the safer option); CR-03 gives the fallback review the level `L1+` and a frozen run passes `--no-remediation-offer`; CR-04 appends one clause to the Wave 4 bullet and leaves the plan gate line and its registry key alone; CR-05 rejects an empty reference instead of picking another merged pull request; CR-09 adds the pattern test and leaves the three loaders as they are.
- Tests are split by what they guard. A defect case guards a behaviour that is wrong today: it fails before the change and passes after it. A preservation case guards a behaviour that already works and must keep working: it passes before and after the change. Each task that adds tests names its preservation cases in its acceptance criteria and saves the run taken before the fix as `./artifacts/t<N>-before.log` (N is the task number; the log shows the defect cases failing and the preservation cases passing); the fix saves the passing run as `./artifacts/t<N>-after.log`. A task whose tests are all preservation cases says so and gives its own proof that the tests can fail.
- The final whole-plan checks belong to the executor: the full repository suite, lint (`make lint`), the format check and `make verify-sync`, with the actual command output saved under `./artifacts/`.

## Phase 1: The staging proof cannot push a fix

## Task 1: Add the failing runbook tests for the proof step, steps R3, R5 and R6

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

Acceptance criteria:
- The new tests exist in `tests/docs/test_branch_protection_rulesets.py` and every one fails on the unmodified `docs/developer-guide/branch-protection.md`, with the failing output saved at `./artifacts/t1-before.log`; this task has no preservation case.
- The existing tests of that file (`test_guide_has_apply_and_check_commands`, `test_guide_has_other_repos_section`, `test_branch_rulesets`) are not edited and still pass, because they read the same guide text.
- The tests use only text from the runbook and no network, and contain no line, word or file-count assertion.

## Task 2: Rewrite the proof command and step R3 so the proof head cannot change

Depends on: Task 1

Covers review findings CR-01 and CR-16 (see ./source.md section 7 rows CR-01 and CR-16; section 8 item 1).

In `docs/developer-guide/branch-protection.md` change the proof paragraph that starts `Open and watch it with` (under the heading `### The proof: a throwaway pull request into the staging branch`) and the R3 row of the step table:

- The command becomes `/sc:pr-submit --monitor 3 --frozen-head --timeout 1800 --head proof/staging-setup-<yyyymmdd> --base <the staging value> --title "proof: staging setup, do not merge" --body "<text>"`. `--monitor 3` stays typed (the release-testing design names it for a frozen run).
- Delete the final sentence `If `--monitor 3` proposes a fix for a comment line, stop the run and record why.` and say in its place why the flag is there: at level 3 the skill applies, commits and pushes a fix with no operator step, and `--frozen-head` caps the run at level 1 and never changes the head.
- State that `--timeout` (default 600 seconds, raised here to 1800 to match the release script's frozen command in `src/superclaude/skills/sc-release-protocol/scripts/release.sh`) does not lengthen the 300 second silence window after which a quiet review bot counts as absent (`src/superclaude/skills/sc-pr-submit-protocol/refs/augment-poll.md`, the silence window bullet), using the words `does not lengthen the 300 second silence window`.
- Add one sentence for the cost: a frozen proof does not exercise the level 3 draft path (at level 3 the skill opens the pull request as a draft and holds it, as the Required Input row for `--merge-guard` in `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` says), which is the path fix pull requests into the staging branch take; a second proof that tests it is the owner's choice. Use the words `level 3 draft path`.
- Add the instruction to push the head branch before the command runs, with the words `push the head branch`: `gh pr create --head` pushes nothing and the skill expects a published branch (CR-16).
- Rewrite the R3 row: after fixing a vendor setting, close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request, because a frozen run cannot ask a bot to review again; the same pull request is never re-run. Use the words `new proof pull request` and `fresh head`. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open.

Acceptance criteria:
- Every test added in Task 1 for the proof section and the R3 row passes, with the passing run saved at `./artifacts/t2-after.log`.
- The proof paragraph still holds the exact heading line `## Generator-Constraint Considered` instruction, the trivial-commit instruction for `src/superclaude/cli/swarm/merge.py` and `src/superclaude/cli/pipeline/gates.py`, and the statements that the pull request cannot merge and the agent never merges.
- The evidence table rows P1 to P8 and the clean-up paragraph are unchanged; the other tests of `tests/docs/test_branch_protection_rulesets.py` that read the guide still pass.

## Task 3: Name the machine that runs the agents in steps R5 and R6

Depends on: Task 2

Covers review finding CR-12 (see ./source.md section 7 row CR-12).

In `docs/developer-guide/branch-protection.md` edit the R5 row and the R6 row of the step table so each parity run is run `on the machine that runs the agents`, and add one sentence to the paragraph that starts `**The parity script.**` saying that the `installed-hooks` item reads the hooks of the machine that runs the script (default folder `~/.claude/hooks`, another folder through `--hooks-dir`, an option defined in `scripts/staging_parity.py`).

Acceptance criteria:
- The R5 and R6 tests of Task 1 pass.
- The script paragraph names `--hooks-dir` and `~/.claude/hooks`, and both appear in `scripts/staging_parity.py` (checked with a search before the sentence is written).
- Steps R4 and R8 (the admin sign-in and sign-back) are unchanged.

## Phase 2: The parity script compares what it claims to compare

## Task 4: Make the real GitHub reader treat a cut or failed answer as no answer

Covers review finding CR-06 (see ./source.md section 7 row CR-06; section 8 item 2).

Add the tests first in `tests/identity/test_staging_parity.py`. They call the real `gh_read` from `scripts/staging_parity.py` (the `parity` fixture of `tests/identity/conftest.py` loads the module) with `subprocess.run` replaced by a fake that returns a `CompletedProcess` with a chosen `returncode` and `stdout`.

Defect cases (they fail before the fix): a 200 status line with a body cut off and exit code 1 (expected `(0, None)`); a 200 status line with an unparsable body and exit code 0 (expected `(0, None)`). Also through `run_parity`, the override `{"orgs/IronbellyOrg/actions/secrets": (200, None)}` must make the `secrets-and-environments` item not `PASS`.

Preservation cases (they pass before and after): a 404 with a JSON message body and exit code 1 (expected `(404, {...})`, because items such as `branch_exists`, the protection reads and `codeowners` treat a 404 as an ordinary answer); a 500 with an unparsable body (the status stays 500); empty output with exit code 1 (status 0); and a healthy 200 with a JSON body (expected `(200, body)`).

Run them first and save the output as `./artifacts/t4-before.log`.

Then in `scripts/staging_parity.py` change `gh_read` so that a non-zero exit code, or a body that does not parse, is a failed read (status 0, body None) only when the reported status is a 2xx or is missing; a 4xx or 5xx keeps its status and body. Change `secrets_and_environments` at the organization secrets read (`status, _ = gh_read(f"orgs/{ORG}/actions/secrets")`) to keep the body and to treat a 200 whose body is not a dict as unreadable (`_bad`), so a cut 200 can no longer pass. Do not copy `gh_graphql`'s `200 if returncode == 0 else 0` rule (it is a separate reader and is not changed).

Acceptance criteria:
- The defect cases fail before the change and pass after it; the preservation cases (the 404 with a JSON body, the 500 with an unparsable body, the empty output with exit code 1, the healthy 200) pass before and after it; the before-run and after-run are saved under `./artifacts/`.
- The 23 callers of `gh_read` in `scripts/staging_parity.py` (`_effective`, `_check_names`, `ci_checks`, `classic_protection`, `_workflow_names`, `ruleset_file`, `secrets_and_environments`, `required_checks`, `codeowners`, `branch_exists`, `coder_monitor`, `default_branch`, `_rulesets`, `repo_wide_settings`, `hooks_and_keys`, `workflows`, `_listing`, `ruleset_bypass`, `actions_settings`, `_is_admin`, `dependency_bots`, `review_bots`, `installed_apps`) keep working: every test in `tests/identity/test_staging_parity.py` that passed before still passes, and `test_the_real_gh_read_refuses_a_call_that_carries_a_method` still passes.
- The script still never lets an item that raises, or an unreadable answer, count as `PASS`, and `PARITY_OK items=21` is still printed only when all 21 items pass.

## Task 5: Make the ci-checks item compare the job names of the Tests workflow for equality

Depends on: Task 3, Task 4

Covers review finding CR-05 (see ./source.md section 7 row CR-05; section 8 item 3).

In `scripts/staging_parity.py` the `ci_checks` item (with its helper `_check_names`) checks only that the reference names are present (`lacking = sorted(want - got)`) and prints "the same names" even when the proof head has more. Proof evidence P2 in `docs/developer-guide/branch-protection.md` asks for the same names of the workflow `Tests` (defined in `.github/workflows/test.yml`, `name: Tests`).

Add the tests first in `tests/identity/test_staging_parity.py` and extend the shared fake in `tests/identity/conftest.py` (`fake_world`). Today the healthy `actions/runs?head_sha=<sha>` answer returns the same runs for every head sha (`conftest.py` lines 157 to 158) and gives the runs no `id`. The extended fake gives each run an `id` that depends on the sha (or each case overrides the runs answer keyed on the head sha through the existing substring override of `fake_world`, lines 161 to 164), and a new answer for `actions/runs/<id>/jobs` lists the job names of that run, so the proof head and the reference head can have different job names.

Defect cases (they fail before the fix): an extra job name on the proof head only (expected `FAIL`, naming the extra name); an empty reference set on the latest merged pull request (expected `FAIL`, saying the reference has no `Tests` jobs); an empty set on the proof head (expected `FAIL`); unreadable job answers (expected a failure through `_bad`, never `PASS`). Preservation cases (they pass before and after): equal sets (expected `PASS`, and the PASS text says how many job names of the `Tests` workflow were equal on both heads and that every workflow ran); a job name missing from the proof head (expected `FAIL`, naming it, which the one-way check already did); the choice of the latest merge by `merged_at`; the cut-from cut-off. Save the run as `./artifacts/t5-before.log`.

Then change `ci_checks`: read the runs of each head, keep the runs named `Tests`, read their jobs and compare the two sets of names for equality (union over the runs of that head); keep the existing selection of the latest merged pull request by `merged_at`, the cut-from cut-off and the check that every workflow has a run; replace the PASS text with what is compared. The existing cases that override `check-runs` (`test_the_latest_merge_is_chosen_by_merge_time_not_by_list_order`, `test_a_check_added_to_development_after_the_cut_does_not_fail_a_cut_from_run`) keep their intent and have their overrides moved to the new job answers. If no other caller of `_check_names` remains, remove it.

Update the evidence row P2 of the runbook (`docs/developer-guide/branch-protection.md`) to say the script compares the job names of the `Tests` workflow for equality, and add one pin for that sentence in `tests/docs/test_branch_protection_rulesets.py` (a defect case).

Acceptance criteria:
- The defect cases fail before the change and pass after it; the preservation cases pass before and after it (the two moved cases keep their intent); both runs are saved under `./artifacts/`.
- `test_every_item_passes_in_a_healthy_world` passes, and the healthy fake world still ends `PARITY_OK items=21`.
- An extra `Tests` job on the proof head and an empty reference are no longer a `PASS`.
- The P2 row of the runbook and the PASS text of the script say the same thing, and the other 20 items are unchanged.

## Task 6: Add the stale and missing installed-hook cases to the parity tests

Depends on: Task 5

Covers review finding CR-08 (see ./source.md section 7 row CR-08; section 8 item 4).

The `hooks_dir` fixture in `tests/identity/conftest.py` always copies the current source hooks, so `installed_hooks` in `scripts/staging_parity.py` is never tested on a bad folder. In `tests/identity/test_staging_parity.py` add cases that change the `hooks_dir` folder before calling `run_parity(*_FULL)`: a hook file removed (Python `Path.unlink` on the copy inside the temporary folder) expecting `installed-hooks` `FAIL` and the message naming that file; a version stamp lowered to an older number (the stamp line matches `# launch-level-guard-version: <n>` or `# launch-level-pre-push-version: <n>`, see `_STAMP`) expecting `FAIL` with both stamps in the message; and a line tagged `identity-floor` with the staging branch name removed expecting `FAIL` with `an identity-floor line lacks staging`. The healthy case stays as it is.

Acceptance criteria:
- All three new cases are preservation cases: they pass against the current script, because they test behaviour that exists. Their own proof that they can fail: each one fails when the matching check in `installed_hooks` is temporarily weakened; the weakened-run output is saved as `./artifacts/t6-mutation.log` and the script itself is left unchanged.
- `tests/identity/conftest.py` fixtures other than test-local edits are unchanged, and every other test in the file still passes.

## Task 7: Pin the branch-name pattern to the pre-push hook's copy

Depends on: Task 6

Covers review finding CR-09 (see ./source.md section 7 row CR-09; section 8 item 9).

In `tests/identity/test_roles_file.py` add a test that the pattern `BRANCH_NAME.pattern` of `src/superclaude/cli/branch_roles.py` equals the value of `L2_RE_BR` in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and in its plugin copy `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. Read the value through one small helper in the test file that takes the hook text, so a second test can hand it a copy whose pattern is changed and assert the comparison then fails. Do not merge the three loaders of `apply_org_rulesets` (`scripts/staging_parity.py`, `tests/identity/test_github_files_and_floors.py`, `tests/org_rulesets/conftest.py`): the review calls that optional and the recorded choice is to leave them.

Acceptance criteria:
- Both new tests are preservation cases (the real files agree today, so they pass before and after any change); the changed-copy test is the proof that the comparison can fail.
- No file outside `tests/identity/test_roles_file.py` changes in this task.

## Phase 3: The frozen-run text of the pr-submit skill agrees with itself

## Task 8: Add the failing wording pins for the skill and its fallback reference

Covers review findings CR-03, CR-04, CR-10, CR-11 and CR-14 (see ./source.md section 7 rows CR-03, CR-04, CR-10, CR-11, CR-14).

In `tests/pr_submit/test_static_grep.py` (it reads `SKILL.md` of `src/superclaude/skills/sc-pr-submit-protocol/` through `SKILL_DIR`) add tests that pin these exact phrases, which Task 9 writes. The command file is not pinned here: its pins are written inside Task 10, test first. All of these are defect cases, because the phrases are absent today:

- the wave map line for Wave 6b says `Wave 6b: (L1+) decline`, and the Wave 6b bullet starts `- **Wave 6b (L1+ decline fallback`; neither `(L3) decline` nor `L2+ decline fallback` remains
- the Wave 6b bullet contains `At L1 the fallback review's verified findings are only proposed` and `a frozen run passes `--no-remediation-offer` instead of `--remediation-offer``
- `refs/auggie-fallback.md` contains `a frozen run passes `--no-remediation-offer`` as well as the byte-exact `--depth quick --remediation-offer`
- the Wave 4 bullet (it starts `- **Wave 4:**`) contains `With `--frozen-head` the Wave 0 frozen head bullet's report replaces this offer`, and still contains the existing substring that the current test at about line 728 pins
- the Wave 0 frozen head bullet contains `pr_conflicting` and does not contain `item PS-1b of the design`
- the Will Not line that starts `- With `--frozen-head`, at any `--monitor` value` contains `the local checkout may be rebased at level 0; the pull request head is not`

Run them against the unmodified files and save the output as `./artifacts/t8-before.log`.

Acceptance criteria:
- Every new pin fails on the unmodified skill and reference, for the stated reason, with the output saved; this task has no preservation case.
- The existing pins in the same file (the frozen bullet test at about lines 900 to 927, the Wave 4 substring test at about lines 728 to 733, and the auggie-review presence check at about lines 275 to 279) are not edited in this task.
- No new test asserts a line count, word count or file count.

## Task 9: Make the frozen-run text of the skill consistent

Depends on: Task 8

Covers review findings CR-03, CR-04, CR-10 (skill half), CR-11 and CR-14 (see ./source.md section 7 rows CR-03, CR-04, CR-10, CR-11, CR-14; section 8 items 5, 6 and 10).

Edit only `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and, for the fallback invocation, `src/superclaude/skills/sc-pr-submit-protocol/refs/auggie-fallback.md`:

- The wave map line `Wave 6b: (L3) decline → auggie fallback` becomes `Wave 6b: (L1+) decline → auggie fallback`; the bullet heading `Wave 6b (L2+ decline fallback, FR-9/FR-10)` becomes `Wave 6b (L1+ decline fallback, FR-9/FR-10)`. The reference model already runs the fallback at any armed level (`_run_fallback` in `src/superclaude/pr_submit/fsm.py`, entered from `run_skill` on `declined`), and at level 1 it ends in the proposed state with `applied_edits` 0.
- In the Wave 6b bullet say what a level 1 run reports after a decline, with the words `At L1 the fallback review's verified findings are only proposed`, and say `a frozen run passes `--no-remediation-offer` instead of `--remediation-offer``. Both flags are declared in `src/superclaude/commands/auggie-review.md` (lines 8, 53 and 54); the reference model already calls the review with `no_remediation_offer=True`. Keep the existing `--depth quick --remediation-offer` text present, because the pin at about lines 275 to 279 of `tests/pr_submit/test_static_grep.py` checks it.
- In `refs/auggie-fallback.md` (section 2, the invocation block and its flag table) add that a frozen run passes `--no-remediation-offer` in place of `--remediation-offer`. Keep the byte-exact string `--depth quick --remediation-offer` present in the ref and in `SKILL.md`: `tests/pr_submit/test_static_grep.py` (about lines 272 to 290) checks both, and checks that each flag the ref uses is a declared option of `src/superclaude/commands/auggie-review.md`.
- Append one clause to the Wave 4 bullet: `With `--frozen-head` the Wave 0 frozen head bullet's report replaces this offer.` Leave the substring the Wave 4 test pins unchanged. Leave the Wave 0 plan gate bullet (it is a whole-line key in `tests/skills/test_worker_contract.py`) unchanged and rely on the frozen bullet's skip, as the review recommends.
- In the Wave 0 frozen head bullet: add that a conflicting pull request skips the CI wait with `pr_conflicting` (the CI sentence names the arming outcomes and now also this skip, matching `should_arm_ci_wait` in `src/superclaude/pr_submit/ci.py`, the skip rule in `src/superclaude/skills/sc-pr-submit-protocol/refs/ci-poll.md` and the Wave 8a bullet), replace the words `(item PS-1b of the design, separable)` with a plain reason that the commits of a promotion were gated when they entered the development branch, and make the Wave 6b sentence agree with the Wave 6b bullet (level `L1+`, one review comment, `--no-remediation-offer`). Keep the phrases that the existing frozen bullet test pins: `the clamp applies before any wave`, `The plan gate bullet above is skipped`, `plan_gate_refused`, `replaces the level-1 "fix these? y/n" offer` and `the head does not change`, and keep exactly one bullet that starts `- **Wave 0 frozen head`.
- In the Will Not line `- With `--frozen-head`, at any `--monitor` value: ...` add that at level 0 the local checkout may be rebased and the pull request head is not (`gh pr create --head` pushes nothing); use the words `the local checkout may be rebased at level 0; the pull request head is not`. Do not edit the Error Handling row `Behind base branch (create path at L1+, or --pr)`: it is pinned whole as fragment E12 (`tests/pr_submit/test_conflict_sync_protocol.py` lines 444 to 445, asserted at lines 509 to 513), and the review's change for CR-11 names only the Will Not lines.

Acceptance criteria:
- Every pin added in Task 8 passes; the passing run is saved as `./artifacts/t9-after.log`.
- The whole `tests/pr_submit` folder and `tests/skills/test_worker_contract.py` pass (no command pin exists yet at this point, because the command pins are written in Task 10), and `git diff` shows the plan gate bullet line and the Error Handling row unchanged.
- No sentence of `SKILL.md` says Wave 6b is `L3` or `L2+`, and the three places that name the Wave 6b level (wave map, bullet, frozen bullet) agree.
- Dependents kept working: the user-guide pins in `tests/pr_submit/test_merge_guard_protocol.py` (the test `test_the_user_guides_document_the_frozen_head_flag`) still pass.

## Task 10: Add the missing words to the command's Will Not line, test first

Depends on: Task 9

Covers review findings CR-11 and CR-13 (see ./source.md section 7 rows CR-11 and CR-13).

First add the command pins in `tests/pr_submit/test_static_grep.py` (find how that file reads command files such as `src/superclaude/commands/auggie-review.md` and read `src/superclaude/commands/pr-submit.md` the same way). Both are defect cases: the command's Will Not line for `--frozen-head` contains `merge the base into the PR head`, and the same line contains `the local checkout may be rebased at level 0; the pull request head is not`. Run them against the unmodified command and save the output as `./artifacts/t10-before.log`.

Then in `src/superclaude/commands/pr-submit.md` edit that Will Not line (the line that lists edit, commit, push, reply, resolve, re-trigger and draft changes) to add `merge the base into the PR head` and the rebase sentence.

Acceptance criteria:
- The two pins fail before the edit and pass after it, with both runs saved under `./artifacts/`.
- The whole `tests/pr_submit` folder passes after this task.
- The command holds no protocol logic added by this task (the thin-command rule of the developer guide): it carries two clauses, not a rule.

## Phase 4: A resumed run keeps the freeze

## Task 11: Fold the freeze out of the run log, one way

Covers review finding CR-02 (see ./source.md section 7 row CR-02; section 8 item 7; the choice to record the freeze is listed under Constraints).

In `src/superclaude/pr_submit/run_log.py` make `RunLog.rebuild_state` return a new key `frozen_head` (default `False`) that becomes `True` when any event of type `run_started` carries `frozen_head: true`, and never goes back to `False` (the same one-way pattern as the `effective_max_rounds` clamp fold, the `MAX_ROUNDS_CLAMPED` branch). Add no event type: `len(EventType)` stays 45 (the pin is in `tests/pr_submit/test_codex_reviews.py`), and `run_started` already exists as `EventType.RUN_STARTED` in `src/superclaude/pr_submit/models.py`. `RunLog.append` validates only the event type and redacts, so an extra field on `run_started` is written and read back.

Name `frozen_head` among the defaults in the legacy-log sentence of the `rebuild_state` docstring (`run_log.py` lines 214 to 217).

The new key breaks an exact pin that this task must edit. In `tests/pr_submit/test_run_log.py` the dict `_NEW_KEY_DEFAULTS` (lines 350 to 356) lists the keys a legacy log rebuilds, and `test_fold_old_log_without_kind_rebuilds_identically` asserts the exact key set and whole-dict equality (lines 442 to 443; its docstring at lines 438 to 439 says no other key is added). Add `"frozen_head": False` to `_NEW_KEY_DEFAULTS` and reword that docstring so it says a legacy log also rebuilds `frozen_head` as `False`. These are the only edits to an existing test of that file.

Add new tests first in `tests/pr_submit/test_run_log.py`. Defect cases (they fail before the fix): a log with no `run_started` gives `frozen_head` `False` (the key is missing today); a `run_started` with `frozen_head: true` gives `True`; a later `run_started` without the field after one with it keeps `True`. Preservation cases (they pass before and after): a log written by `append` with the field reads back the same field through `read_events`; every key that existed before is rebuilt exactly as before. Save the before-run as `./artifacts/t11-before.log`.

Acceptance criteria:
- The defect cases fail before the change and pass after it; the two preservation cases pass before and after; both runs are saved under `./artifacts/`.
- The 50 callers of `rebuild_state` keep working: all of `tests/pr_submit/test_run_log.py` (with the one pin edit above), `test_crash_recovery.py`, `test_idempotency.py`, `test_conflict_e2e.py`, `test_codex_reviews.py`, `test_merge_guard_scenarios.py` and `test_edge_cases.py` pass, and the callers in `src/superclaude/pr_submit/recovery.py` (`resume` and `resolve_crash_window_plan`) are unchanged.

## Task 12: Make the reference model of a resumed run read the recorded freeze

Depends on: Task 11

Covers review finding CR-02 (see ./source.md section 7 row CR-02; section 8 item 7).

`src/superclaude/pr_submit/fsm.py` is a pure core: it imports neither `run_log` nor `recovery`, the `RunConfig` docstring (near line 976) says it keeps the core pure and testable, `RunConfig.resume` (line 983) is an unused string, and `run_skill` reads no log. So the recorded freeze reaches the model as one new input. Add to `RunConfig` one field `recorded_frozen_head: bool = False`, which the caller (the skill's resume step, and the new tests) fills from `rebuild_state()["frozen_head"]`, and make `_effective_ordinal` and `_proposal` (lines 1023 to 1032, the only two reads of `config.frozen_head`) treat the run as frozen when `config.frozen_head` or `config.recorded_frozen_head` is true. Do not add a public clamp helper for the skill to call, and do not read a log inside `run_skill`.

In `tests/pr_submit/test_autonomy_gates.py` (next to `test_frozen_head_requested_at_l3_never_edits_pushes_or_replies`) add tests first. They build `RunConfig` directly; they do not use the `_resume` helper of `tests/pr_submit/test_crash_recovery.py`, which drives `conflict_resume_plan` and not `run_skill`. Defect cases (they fail before the fix, because the field does not exist): a run with the default `monitor_ordinal` 3, no `frozen_head` and `recorded_frozen_head=True` ends in the proposed state with the frozen report and zero edits, pushes, replies, resolves, re-triggers and draft calls; a `RunConfig` built from the `rebuild_state()` of a log that records the freeze (using Task 11) behaves the same. Preservation cases (they pass before and after): a run with neither input behaves exactly as before (the level 3 path); the typed `frozen_head=True` still freezes a run whose recorded input is false. Save the before-run as `./artifacts/t12-before.log`.

Acceptance criteria:
- The defect cases fail before the change and pass after it; the preservation cases pass before and after it; both runs are saved under `./artifacts/`.
- `_effective_ordinal`'s dependents (`_run_fallback` and `run_skill` in `src/superclaude/pr_submit/fsm.py`) behave as before for a run that is not frozen: all of `tests/pr_submit/test_autonomy_gates.py`, `test_skill_parse.py` and `test_merge_guard.py` pass.
- No text produced by this plan describes a reference-model result as proof of a live model run: Task 17 states in its comparison that no live run of a frozen pull request exists, and `grep` of `./artifacts/` and the pull request body text finds no sentence that calls the reference-model tests a live run.

## Task 13: Say in the skill, the command, the references and the guides that the freeze is recorded

Depends on: Task 10, Task 12

Covers review finding CR-02 (see ./source.md section 7 row CR-02; section 8 item 7).

Write the pins first. In `tests/pr_submit/test_static_grep.py` and `tests/pr_submit/test_merge_guard_protocol.py` (the existing test `test_the_user_guides_document_the_frozen_head_flag` pins phrases of both user guides; update the pins that name the removed `again with --resume` wording and keep the others) add checks. Defect cases (they fail before the edit):

- the Required Input row for `--frozen-head` in `SKILL.md` no longer contains `Type it again with `--resume`: nothing in the run log records it` and says the freeze is recorded in the run log by the `run_started` event field `frozen_head`
- the Wave 0 frozen head bullet no longer ends with `Type `--frozen-head` again with `--resume`.`
- the Wave 0 frozen head bullet contains `appends `run_started` with `frozen_head: true` as its first event` (the recording instruction)
- the Wave 0 frozen head bullet contains `reads `rebuild_state()["frozen_head"]` before Wave 0` and says the run is frozen when that value or the typed flag says so (the resume instruction)
- the Output Contract table has a `frozen_head` row
- the same removal of the retype instruction holds in `src/superclaude/commands/pr-submit.md`, `docs/user-guide/commands.md` and `docs/user-guide/flags.md`

Preservation case (it passes before and after): the `flags.md` row for `--frozen-head` still contains `--resume`, `--monitor 3` and `no value`, as `test_the_user_guides_document_the_frozen_head_flag` requires. Save the before-run as `./artifacts/t13-before.log`.

Then edit:
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: in the Wave 0 frozen head bullet add the recording step (when the run log is opened, the run `appends `run_started` with `frozen_head: true` as its first event`; a frozen run at `--monitor 0` opens no log and has nothing to resume) and the resume rule (on `--resume` the run `reads `rebuild_state()["frozen_head"]` before Wave 0` and treats the run as frozen when that value or the typed flag says so); reword the Required Input row for `--frozen-head`; add the Output Contract row `frozen_head` (bool, whether the run was frozen) and update the paragraph that starts `A `--frozen-head` run reports`.
- `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` (the paragraph that starts `**Frozen head (`--frozen-head`, issue 1276).**`): say the freeze adds no state or event type and rides on the `run_started` field read by `rebuild_state`; keep it free of shell tokens (the test `test_tn50` stays green).
- `src/superclaude/skills/sc-pr-submit-protocol/refs/loop-guard.md` (the event list near `run_started`): one sentence that `run_started` may carry `frozen_head: true`.
- `src/superclaude/commands/pr-submit.md` (the Options row for `--resume` and the Activation line for `--frozen-head`), `docs/user-guide/commands.md` (the `--frozen-head` row) and `docs/user-guide/flags.md` (the `--frozen-head` row): remove the instruction to type the flag again with `--resume`; keep the one for `--worktree`, which still has no record. The `flags.md` row keeps the token `--resume` (it now says the freeze survives `--resume`).

Acceptance criteria:
- The defect cases fail before the edit and pass after it; the preservation case passes before and after it; both runs are saved under `./artifacts/`.
- `make sync-dev` and `make verify-sync` pass, and `git status` shows no staged `.claude` path other than `.claude/settings.json`.
- The whole `tests/pr_submit` folder, `tests/skills/test_worker_contract.py` and the guide tests that read `docs/user-guide/commands.md` and `docs/user-guide/flags.md` pass; the line of `test_the_user_guides_document_the_frozen_head_flag` that pins `type `--frozen-head` again with `--resume`` in `docs/user-guide/commands.md` is replaced by a pin of the new sentence.
- No sentence of the six edited non-test files (`SKILL.md`, `state-machine.md`, `loop-guard.md`, `pr-submit.md`, `commands.md`, `flags.md`) still tells a person to retype `--frozen-head` for a resume, and the `--worktree` sentences are unchanged.

## Phase 5: Findings that live elsewhere get a recorded, linked disposition

## Task 14: File the slice 2 issue and link it from the rename section of the runbook

Depends on: Task 3, Task 5

Covers review finding CR-07 (see ./source.md section 7 row CR-07; section 8 item 8).

Read slice 2 of the identity design with `git show origin/clayphi/release-identity-file:.dev/designs/20261210-identity-file/design.md` (the slice 2 text near its lines 160 to 195; the design file is not in this checkout). Write its description under `./artifacts/slice2-issue-description.md`: take the typed branch names out of installed text, hole 5 (`_DEFAULT_BASE_BRANCH = "integration"` in `src/superclaude/cli/reflect/config.py`), the review-rule sentence in `src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md` that still says `into `integration` or `master``, and test T1 `tests/identity/test_no_typed_names.py`. File it with `/sc:issue --create @./artifacts/slice2-issue-description.md --mode feature --type cli --depth standard` on `IronbellyOrg/IronClaude` (the finding's fix is the missing issue itself, so this is the one issue created besides issue 1388), and record its number and URL in `./artifacts/slice2-issue.md`.

In `docs/developer-guide/branch-protection.md`, section `## Rename a branch role`, add one sentence that typed branch names still in installed text are tracked in that issue, and add a pin in `tests/docs/test_branch_protection_rulesets.py` that the rename section names an issue number (a defect case, written first; output at `./artifacts/t14-before.log`).

Acceptance criteria:
- The issue exists on `IronbellyOrg/IronClaude` (its URL is read back with `gh issue view <N> --repo IronbellyOrg/IronClaude`), names the four parts above and does not repeat the review's full text.
- The runbook sentence and the pin pass, the pin failed before the sentence, and the other tests of the file still pass.
- No file of the slice 2 work (`reflect/config.py`, `merge-gate.md`, `test_no_typed_names.py`) is changed by this plan.

## Task 15: Route the identity design's size words to issue 1379

Covers review finding CR-15 (see ./source.md section 7 row CR-15 and section 6 table group A).

The identity design (`git show origin/clayphi/release-identity-file:.dev/designs/20261210-identity-file/design.md`) still carries size words near its lines 19, 34, 38, 210, 212 and 323 ("about 12", "about 160", "about 50", "Nothing here comes near that ceiling"). Read issue 1379 with `gh issue view 1379 --repo IronbellyOrg/IronClaude` (it must be open). Post one comment on it with `gh issue comment 1379 --repo IronbellyOrg/IronClaude --body-file <file>`, the file made under a `mktemp -d` folder, quoting those lines and asking the owner whether the identity design text is covered by that issue. Save the comment text and its URL as `./artifacts/cr15-comment.md`.

Acceptance criteria:
- The comment exists on issue 1379 (URL read back with `gh api repos/IronbellyOrg/IronClaude/issues/1379/comments`), names the six places and quotes only design text, no personal data.
- No design file is edited by this task (the design lives on another branch, so the correction is the issue owner's decision).

## Task 16: Hand the design-side patches and the owner steps to the people who own them

Depends on: Task 15

Covers review findings CR-01 (design copy), CR-10 (design half), CR-02 (the reversal note) and the open item OI-1 (see ./source.md section 7 rows CR-01, CR-02, CR-10, OI-1; section 8 items 1, 7, 10, 11).

Write `./artifacts/owner-handoff.md` with these parts, each quoting the exact old text and the exact new text:
- Identity design, the proof line near its line 337 and the sentence near its line 352 (`if it would push one`): the new proof command with `--frozen-head --timeout 1800` and the restored clause. Also the proof command in the body of issue 1268, item 9.
- Release-testing design (`git show origin/clayphi/release-testing-skill:.dev/designs/20261210-release-testing/design.md`), decision D19.2 near its line 540: the sentence that says level 1 `waits for CI` gains the arming condition (the wait is armed only after a clean review, report-only, max rounds or no response, and a conflicting pull request skips it with `pr_conflicting`).
- Issue 1276: the line `No new state or rebase guard is needed` is reversed for the freeze by the choice to record it through `run_started` (CR-02); say what flipping that choice back to the documented limit would change (the text in six files and the tests of Tasks 11 to 13).
- OI-1, in plain English, one line each: the hook install on the agents' machines, creating the staging branch (a person in their own shell), applying its ruleset (admin), the parity run to `PARITY_OK items=21` (admin), the proof pull request and the vendor settings (app owner); who does each and why code cannot.

Acceptance criteria:
- The file has all four parts, each patch part quotes real old text (checked against the output of the `git show` commands above) and the new text, and no absolute path appears in it.
- Nothing is created on GitHub or in a design branch by this task.

## Phase 6: Comparison with the top skills and the ledger

## Task 17: Compare the repaired pr-submit skill with the eight top skills

Depends on: Task 13, Task 16

Covers the review's guideline-fit conclusion (see ./source.md section 2, the pr-submit part table, and section 3) and the criterion that no size or file-count limit is added.

Read `SKILL.md` of each of `sc-issue-protocol`, `sc-brainstorm-protocol`, `sc-workflow-protocol`, `sc-implement-protocol`, `sc-pr-submit-protocol`, `sc-post-release-protocol`, `sc-troubleshoot-protocol` and `sc-reflect-protocol` under `src/superclaude/skills/`, and the checklist of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`. Write `./artifacts/top-skills-comparison.md`: for the pr-submit skill after this plan, one row per practice (explicit load points, stop and resume behaviour, the result record and its fields, error rows per scenario, a place that owns a cross-cutting option, proof on a real install) saying where the top skills do it, where pr-submit does it with the file and line, and any gap that remains (for example that no live model run of a frozen pull request exists yet, which issue 1276 leaves to the rehearsal in issue 1267).

Acceptance criteria:
- The comparison names a real file and line for every claim, and contains no line-count, word-count or file-count figure used as a standard.
- A remaining gap is stated plainly as a gap with its owner, not described as fixed.

## Task 18: Write the findings ledger and the answered points

Depends on: Task 17

Covers every finding (see ./source.md section 7 and section 8, and the owner brief that every finding gets a ledger line).

Write `.dev/issues/1388/findings-ledger.md` as a table with columns finding ID, grade, status, evidence, with exactly one row for each of CR-01 to CR-16 and OI-1 (17 rows). Status is `FIXED` (name the file and the test that fails without the fix, or the read with its line), `OWNER-GATED` (say exactly what a person or live system must do and why code cannot) or `NO-CHANGE` (only with evidence that the finding is wrong). Use these outcomes unless the work showed otherwise: CR-01 FIXED (Tasks 1 and 2, the design copy and issue 1268 body wording OWNER-GATED in the hand-off file); CR-02 FIXED (Tasks 11 to 13) with the reversal of the issue 1276 line stated; CR-03 and CR-04 FIXED (Tasks 8 and 9); CR-05 FIXED (Task 5); CR-06 FIXED (Task 4); CR-07 FIXED (Task 14: the issue and the link); CR-08 FIXED (Task 6); CR-09 FIXED for the pattern (Task 7) with the optional loader merge stated as not done; CR-10 FIXED for the skill half (Task 9) with the design half OWNER-GATED (Task 16); CR-11 FIXED (Tasks 9 and 10); CR-12 FIXED (Task 3); CR-13 FIXED (Task 10); CR-14 FIXED (Task 9); CR-15 FIXED as a linked disposition (Task 15, the comment URL); CR-16 FIXED (Task 2); OI-1 OWNER-GATED. End the file with the counts of FIXED, OWNER-GATED and NO-CHANGE.

Also fill the heading `Answered by the builder` of `.dev/issues/1388/progress.md` with every choice listed under Constraints plus the others made during the work (the choice to file the slice 2 issue, the reading of the `Tests` run for CR-05), each with what flipping it would change, and add one dated line per milestone.

Acceptance criteria:
- The ledger has exactly 17 rows, none blank, every FIXED row names a file and a test (or a read with its line) that exists in the diff, and every OWNER-GATED row names who and why.
- The three counts at the end equal the number of rows of each status and add up to 17.
- `progress.md` has the heading `Answered by the builder` with at least the five choices of the Constraints section.
