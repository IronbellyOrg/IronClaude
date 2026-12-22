## In plain words

Background: issue 1301 reported that the issue templates name completion criteria and priority differently across filing routes. Part A (pull request 1627, merged) made all eight issue-body templates start with `## Priority` and carry one `## Acceptance Criteria`. This is Part B: `/sc:issue --create` now also writes the Priority issue field and the Project's Priority field from the level the draft chose, and prints one `priority check:` line that compares the issue field, the Project field, any priority label and the body line. The Priority issue field is the source and the body line is a copy.

What each answer does: no answer needed. This is a review request.

Risks: (1) the helper's call budget: with `--priority` the worst case is above the `MAX_CALLS` limit of 30 (details below), so a run that hits the limit prints `not set` lines and `prepare: partial` instead of failing; (2) the Project's Priority field was never read live, so its name and option names are unverified; a Project without that field gets a `not set` line, never a stop; (3) installed copies under `~/.claude/` keep the old text until users run `superclaude update`.

## What changed

- `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`: `--priority` now also sets the Project Priority field on the issue's live Project item (the existing move mutation, one field only), reads it back and prints a `priority check:` row (field, Project, labels, body: `agree` or `mismatch (<places>)`). Labels are compared, never written. `MAX_CALLS` is unchanged.
- `refs/create.md`: new create step `6d` (see the deviation below) and one sentence in the top paragraph; `refs/labels.md`: new section `## Priority field` and three output line shapes; `refs/prepare.md`: the `--priority` bullet and two line shapes.
- `src/superclaude/commands/issue.md` and `SKILL.md`: the Priority issue field is named next to Complexity; the Will Not line is now `- Write any issue field other than Complexity and Priority.` in both files.
- Tests: `tests/skills/test_issue_prepare.py` (14 new tests and a Priority fake in the test world; 138 passed, was 124), `tests/skills/test_issue_protocol.py` (pins moved to the new line and 3 new tests), `tests/commands/test_issue_command.py` (one pin), `tests/skills/test_worker_contract.py` (two write-verb classification keys only, same category and reason as before).
- Priority readers: the audit is in `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/priority-readers.md`. No reader in an edited file takes priority from the body alone.

## Files outside the issue's own allowed list

- The Priority write path needs `issue_prepare.py`, the three refs, `SKILL.md`, `commands/issue.md` and the four test files above. Owner direction, relayed by the coordinator (COORD-IronClaude), 2026-12-22, chat: "2a) priority stays at the top, this should be expressed via the issue Fields not only in the body itself ... You shouldn't be relying on the issue body to specify the priority of the issue".
- `tests/skills/test_worker_contract.py` is in scope because its write-verb audit pins the changed lines. Owner, relayed 2026-12-22, chat: "1454 and 1301 - yes the plans can change the extra files". The coordinator confirmed it for this file in the approval message of the plan.
- Readings R-1 to R-6 of the plan (top means the first heading; the four create templates also move; labels checked and not written; the files above are accepted; the two-part split; `## In plain words` goes right after `## Priority`): "yes to all, coordinator ruling" (coordinator, approval ap-1301-plan-d3afb7cbd5fb, 2026-12-22, chat).
- Owner decisions 1 to 3 of the plan (section 10 of the plan source): decision 1 is no, "2a) priority stays at the top" and "2b) if priority is at the top then it shouldn't come after anything"; decision 3, the extra files: "1454 and 1301 - yes the plans can change the extra files".

## Deviations and findings to know

- **Call budget not met.** The plan asked that the helper's worst case stay at or under 30 calls. The one-page worst case is 27 calls, but with pagination the conservative bound is 63 calls (at least 33 before the other Project fields). The acceptance wording "does not exceed 30" is therefore not met; per the plan I did not raise the constant. In production the runner stops at 30 and the items it did not reach print `not set` with `prepare: partial`. Evidence: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t16-calls.txt`. The coordinator decides whether to raise `MAX_CALLS` in a follow-up.
- **Step number.** The plan names the new create step `6c`, but `refs/create.md` already has a pinned step `6c` (split files, with a test that needs 6b < 6c < 7). The new step is `6d`, between 6c and 7.
- **The package is not archived.** The final review of the whole plan package returned `issues` (ledger line `FINAL: issues`), so `/sc:implement` stops at `E-ARCHIVE-BLOCKED` and the package stays in `.dev/tasks/to-do/`. Its findings: three disclosed unmet points (the call budget above, the clean-copy clause for the two mode-755 tests, and the one-line `docs/testing/release/a6-baseline.md` edit that is outside the plan's Scope list) and two real defects that I fixed afterwards: `SKILL.md` still said the Project mutation runs only with `--prepare` (now names create step 6d and `--priority`; the matching write-verb keys in `tests/skills/test_worker_contract.py` were updated) and the helper docstring counted six writes (now seven). The coordinator decides whether to archive by hand-off after ruling on the three disclosed points.
- **Labels are checked, not written,** because the repository has no priority label.
- **The Project Priority field was not read live.** Its name and options are unverified; the helper treats a missing field or option as `not set`.
- `## Fix approach` and `## Test plan` stay create-only sections by decision, so the issue's own re-check command still lists different heading sets for those two names; the shared sections are `## Priority` and `## Acceptance Criteria`.

## Checks

- Focused tests (the nine files named in the plan, including the 28-item `test_issue_template_consistency.py`): 2,540 passed (all 28 items of the new test pass).
- `make sync-dev` and `make verify-sync`: exit 0 (a stale, ignored copy of the retired `skill_template.md` in the dev mirror, retired upstream in commit 5e4912bb1, was removed first; nothing under the dev mirror is staged). `make lint`: exit 0.
- Full `make test`: 46,790 passed, 3 failed, 93 skipped. One failure was caused by this change and is fixed: the edit of `refs/prepare.md` moved a `gh` line from 49 to 51, so `docs/testing/release/a6-baseline.md` now says 51. The other two (`tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755` and `tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755`) pass when run alone. The full-run log shows the check read mode 0o700 (448) on `src/superclaude/hooks/scripts/ask-format-check.sh` at that moment, while the file is tracked as 755 and reads 755 now, so the cause is a local file-mode drift that this change does not touch (no hook file is in the diff). I did not run the full suite on a clean copy of `origin/integration`, so the plan's "fails the same way on a clean copy" clause is not met; please run those two tests in CI. Details in `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/artifacts/t21-gates.txt`.
- One more file is touched outside the plan's list: `docs/testing/release/a6-baseline.md` (one line number, same kind of edit as in Part A).
- Checklist line: G01 is not selected by path for this change; run it by name in the next release test. No live call to GitHub was made for the Priority field.
- The four extra files named in the plan (`tests/cli/test_issue_body_templates.py`, `ISSUE-TIERS.md`, `ask_format.py`, `G01-routing-help.md`) were changed in Part A (pull request 1627, merged) under the same owner words.
- Diff size: 451 changed lines of source, tests and docs (424 added, 27 deleted, eleven files, measured with `git diff --shortstat` against the branch base 7959bdb7a), above the 300-line limit. The coordinator approved the two-part split; Part B alone is still above the limit because of the new tests.

## Follow-ups (not done here)

- `docs/user-guide/flags.md` (the paragraph that says `--create` sets the issue type and the Complexity issue field) and `docs/designs/sc-issue-command.md` (the section on classifications) still name only Complexity.
- Iteration planning (`src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:118`) gives its card worker the issue body and comments and no Priority field value, so its `priority-change` has nothing to compare with; pass the field value into the card. The files that only consume the card's proposal follow from that. The release-testing templates keep their own Priority line.
- Issue 971 (front matter) may also touch these templates: whichever pull request merges second rebases on `origin/integration`, reruns `tests/skills/test_issue_template_consistency.py` and the heading, marker, extraction and install tests, and reconciles the layout rule.
- Users run `superclaude update` to refresh the installed copies under `~/.claude/`.
- The 15-issue template adherence audit is already appended to the issue body (`.dev/issues/1301/issue-summary.md`, section "What the issue asks for"). It reports a reproducible scoring method and results for the last 15 issues, so no audit work was done.
- Plan: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261222-160730/` (ledger `progress.md`).

Refs #1301

🤖 Generated with [Claude Code](https://claude.com/claude-code)
