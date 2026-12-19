review: 1 of 4

# Reflect pre-execution review: plan TASK-WF-issue1470Release-20261219-151707

Mode: pre (UC-1), Tier 1 with one independent read-only `reflect-reviewer` (fresh context, did not write the plan). The reviewer had no shell, so git history checks were not run by it. No blind calibration pass and no evidence-validator pass were run: this is a lean advisory review, recorded as such (`degraded_components: [calibration, evidence-validator]`).

Spec: `./source.md`. Plan: `./TASK-WF-issue1470Release-20261219-151707.md`.

## Findings

### B1. Blocking (Missing): the pull-request deliverables are in no task

- The source says "Report the size. The pull request states the lines it added and removed, code and tests apart.", "the pull request names what was reused", and to rebase on integration before opening the pull request (source.md, "Route and order" and "Build small" items 7 and the Also paragraph).
- None of the five tasks and not the Constraints carry these three items; the plan ends at the changelog entry.
- Affected action: the final `/sc:pr-submit` body. If fixed: the plan names the size and reuse statement and the rebase as a closing step.

### B2. Blocking (Decision): a Task 4 reword breaks a test the plan itself names

- Task 4 says to reword the `version_format` leg of `refs/prep-items.md` as "the person chooses a higher version".
- `tests/skills/test_release_prep_recovery.py:315` pins the phrases "Not repairable by an edit" and "type a higher version" in that leg (current text at `refs/prep-items.md:37`), and Task 4's acceptance list runs that test.
- If fixed: Task 4 keeps both phrases in that leg, or drops the reword.

### M1. Medium: a failed read of the changelog is not a stop

- Task 1 refuses only on `CalledProcessError` from `_shipped`. `_show` returns None on failure (`scripts/release_prep.py:305-307`), so `_heads` gives no headings and `propose` could print a patch version for an unknown state. The script's own rule is "an unknown state is a stop" (`:242-243`).
- If fixed: refuse through `_git_failed` when the changelog at `origin/<base>` cannot be read.

### M2. Medium: the Will Not rewrite can drop a boundary

- The bullet at `SKILL.md:114` and `commands/release-prep.md:68` also says "or make a worktree or a checkout"; Task 4 says the bullet "becomes" one about the picked version, and no test pins the worktree clause.
- If fixed: Task 4 says to keep that clause.

### M3. Medium: the replay test is skipped in CI, and two of its facts are unconfirmed

- Only `boundary-guard.yml:43` fetches full history, so the skip-if-missing replay does not run in other CI jobs; the pull request should say so.
- The `[6.4.1]` section holds only `### Fixed:` headings (`CHANGELOG.md:123`), so "6.4.1 Y" needs an added or removed command, skill or agent name between v6.4.0 and v6.4.1; the executor must confirm it.

### Notes

- N1. Stale wording left alone: `SKILL.md:29` ("the facts of a no-version run"), `release-prep.md:4` ("choose the version"), `commands.md:479` and `flags.md:276` ("only proposes one").
- N2. `release-procedure.md:57` and `:272-274` cite `changelog_maintenance.md` by line number; Task 3 will move those lines.
- N3. Task 2's last bullet says "five small tests" and lists four; Task 1 says "no new git call" but `gen` runs `git ls-tree` outside `_run` (read-only; the docstring should say so).
- N4. The real-checkout smoke runs in Tasks 1 and 5 cannot reach the new path today (untagged `[6.5.0]` on integration), so they prove only the import.
- N5. For 5.0.0 the earlier tag `v3.9` is not `vN.N.N`, so the replay passes a made-up newest tuple and should assert the part and reason, not the version.

## Checked and fine

Every source requirement is covered except what B1 names; nothing forbidden is added; the import works (script folder first on the path, `release.sh:434` and `promote.sh:127` run the candidate's checkout with the generator beside the script); `test_script_rules.py:141` is the right line; the fixture edits listed are the full set; `test_release_prep_recovery.py:177` is safe; the six `[Unreleased]` headings are labelled; there is no plugin mirror.

Not checked: git history contents, a real run of the replay, pytest results.
