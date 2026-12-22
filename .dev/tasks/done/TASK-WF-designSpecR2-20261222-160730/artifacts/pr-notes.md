## In plain words

Background: issue 1301 reported that the issue templates name completion criteria and priority differently across filing routes. Part A (pull request 1627, merged) made all eight issue-body templates start with `## Priority` and carry one `## Acceptance Criteria`. This is Part B: `/sc:issue --create` now also writes the Priority issue field and the Project's Priority field from the level the draft chose, and prints one `priority check:` line that compares the issue field, the Project field, any priority label and the body line. The Priority issue field is the source and the body line is a copy.

What each answer does: no answer needed. This is a review request.

Risks: (1) the helper's call budget: `MAX_CALLS` is raised from 30 to 70 by the coordinator's ruling, because the Priority path reads the Project again and the old limit made a five-page setup stop before Status was written (details below); (2) the Project's Priority field was never read live, so its name and option names are unverified; a Project without that field gets a `not set` line, never a stop; (3) installed copies under `~/.claude/` keep the old text until users run `superclaude update`.

## What changed

- `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`: `--priority` now also sets the Project Priority field on the issue's live Project item (the existing move mutation, one field only), reads it back and prints a `priority check:` row (field, Project, labels, body: `agree` or `mismatch (<places>)`). Labels are compared, never written. A Project result that is not a confirmed absence (a failed read, an ambiguous Project, a Project other than the watcher's, more than one live item) prints `project unread` and `unchecked (project not checked)`, never `agree`. `MAX_CALLS` is raised from 30 to 70.
- `refs/create.md`: new create step `6d` (see the deviation below) and one sentence in the top paragraph; `refs/labels.md`: new section `## Priority field` and three output line shapes; `refs/prepare.md`: the `--priority` bullet and two line shapes.
- `src/superclaude/commands/issue.md` and `SKILL.md`: the Priority issue field is named next to Complexity; the Will Not line is now `- Write any issue field other than Complexity and Priority.` in both files.
- Tests: `tests/skills/test_issue_prepare.py` (22 new test functions and a Priority fake in the test world; 145 items pass, was 124), `tests/skills/test_issue_protocol.py` (pins moved to the new line and 4 new tests), `tests/commands/test_issue_command.py` (one pin), `tests/skills/test_worker_contract.py` (four write-verb classification keys only, same category and reason as before).
- Priority readers: the audit is in `.dev/tasks/done/TASK-WF-designSpecR2-20261222-160730/artifacts/priority-readers.md`. No reader in an edited file takes priority from the body alone.

## Files outside the issue's own allowed list

- The Priority write path needs `issue_prepare.py`, the three refs, `SKILL.md`, `commands/issue.md` and the four test files above. Owner direction, relayed by the coordinator (COORD-IronClaude), 2026-12-22, chat: "2a) priority stays at the top, this should be expressed via the issue Fields not only in the body itself ... You shouldn't be relying on the issue body to specify the priority of the issue".
- `tests/skills/test_worker_contract.py` is in scope because its write-verb audit pins the changed lines. Owner, relayed 2026-12-22, chat: "1454 and 1301 - yes the plans can change the extra files". The coordinator confirmed it for this file in the approval message of the plan.
- Readings R-1 to R-6 of the plan (top means the first heading; the four create templates also move; labels checked and not written; the files above are accepted; the two-part split; `## In plain words` goes right after `## Priority`): "yes to all, coordinator ruling" (coordinator, approval ap-1301-plan-d3afb7cbd5fb, 2026-12-22, chat).
- Owner decisions 1 to 3 of the plan (section 10 of the plan source): decision 1 is no, "2a) priority stays at the top" and "2b) if priority is at the top then it shouldn't come after anything"; decision 3, the extra files: "1454 and 1301 - yes the plans can change the extra files".

## Deviations and findings to know

- **Call budget: settled by a ruling.** The plan asked that the helper's worst case stay at or under 30 calls. The one-page worst case is 27 calls, but with pagination the conservative bound is 63 (`.dev/tasks/done/TASK-WF-designSpecR2-20261222-160730/artifacts/t16-calls.txt`). Codex then showed a real regression: a setup that finished in 24 calls on the parent (five-page Project reads, Pipeline already set, Complexity, Priority, Iteration and Status requested) hit the limit of 30 and left Status at Backlog. Coordinator ruling, 2026-12-22: raise `MAX_CALLS` from 30 to 70 and do not restructure the reads. The test that pinned 30 now pins 70 with a comment, and a new test runs that five-page case with the real limit and checks that Status is written (the same run under a limit of 30 does not write it).
- **Step number.** The plan names the new create step `6c`, but `refs/create.md` already has a pinned step `6c` (split files, with a test that needs 6b < 6c < 7). The new step is `6d`, between 6c and 7.
- **Rulings on the three disclosed points** (coordinator, 2026-12-22): the call budget is settled by the raise to 70 (above); the two mode-755 test failures are local file modes, fixed by `chmod 755` on `src/superclaude/hooks/scripts/ask-format-check.sh`, and CI runs them; the one-line `docs/testing/release/a6-baseline.md` edit is accepted.
- **Archive status of the plan package: archived.** The first final review of the whole package returned `issues` on the three disclosed points and two defects that I fixed afterwards (`SKILL.md` still said the Project mutation runs only with `--prepare`; the helper docstring counted six writes). The second returned `issues` on stale figures in these notes only. The third returned `pass` with the coordinator's rulings applied (ledger line `FINAL: pass`), and the archive helper moved the package to `.dev/tasks/done/TASK-WF-designSpecR2-20261222-160730/`.
- **Labels are checked, not written,** because the repository has no priority label.
- **The Project Priority field was not read live.** Its name and options are unverified; the helper treats a missing field or option as `not set`.
- `## Fix approach` and `## Test plan` stay create-only sections by decision, so the issue's own re-check command still lists different heading sets for those two names; the shared sections are `## Priority` and `## Acceptance Criteria`.

## Checks

- Focused tests (the nine files named in the plan, including the 28-item `test_issue_template_consistency.py`): 2,555 passed at head 46f10f739 (all 28 items of the new test pass).
- `make sync-dev` and `make verify-sync`: exit 0 (a stale, ignored copy of the retired `skill_template.md` in the dev mirror, retired upstream in commit 5e4912bb1, was removed first; nothing under the dev mirror is staged). `make lint`: exit 0.
- Full `make test`: 46,790 passed, 3 failed, 93 skipped. One failure was caused by this change and is fixed: the edit of `refs/prepare.md` moved a `gh` line from 49 to 51, so `docs/testing/release/a6-baseline.md` now says 51. The other two (`tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755` and `tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755`) pass when run alone. The full-run log shows the check read mode 0o700 (448) on `src/superclaude/hooks/scripts/ask-format-check.sh` at that moment, while the file is tracked as 755; the cause is a local file-mode drift that this change does not touch (no hook file is in the diff), fixed locally by `chmod 755` (coordinator ruling), and CI runs both tests. Details in `.dev/tasks/done/TASK-WF-designSpecR2-20261222-160730/artifacts/t21-gates.txt`.
- One more file is touched outside the plan's list: `docs/testing/release/a6-baseline.md` (one line number, same kind of edit as in Part A); accepted by the coordinator's ruling.
- Checklist line: G01 is not selected by path for this change; run it by name in the next release test. No live call to GitHub was made for the Priority field.
- The four extra files named in the plan (`tests/cli/test_issue_body_templates.py`, `ISSUE-TIERS.md`, `ask_format.py`, `G01-routing-help.md`) were changed in Part A (pull request 1627, merged) under the same owner words.
- Diff size: 653 changed lines of source, tests and docs (611 added, 42 deleted, eleven files; `git diff --shortstat <merge-base with origin/integration> HEAD -- . ':!.dev'` at head 46f10f739, which includes the review-fix commits), above the 300-line limit. The coordinator approved the two-part split; Part B alone is still above the limit because of the new tests.

## Follow-ups (not done here)

- `docs/user-guide/flags.md` (the paragraph that says `--create` sets the issue type and the Complexity issue field) and `docs/designs/sc-issue-command.md` (the section on classifications) still name only Complexity.
- Iteration planning (`src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:118`) gives its card worker the issue body and comments and no Priority field value, so its `priority-change` has nothing to compare with; pass the field value into the card. The files that only consume the card's proposal follow from that. The release-testing templates keep their own Priority line.
- Issue 971 (front matter) may also touch these templates: whichever pull request merges second rebases on `origin/integration`, reruns `tests/skills/test_issue_template_consistency.py` and the heading, marker, extraction and install tests, and reconciles the layout rule.
- Users run `superclaude update` to refresh the installed copies under `~/.claude/`.
- The 15-issue template adherence audit is already appended to the issue body (`.dev/issues/1301/issue-summary.md`, section "What the issue asks for"). It reports a reproducible scoring method and results for the last 15 issues, so no audit work was done.
- `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh` (lines 179 to 181) is a second caller of the helper's `--priority`, and any `not set:` line there counts as UNSET. If the Project has no Priority field or option, release-test filing now reports UNSET lines; the Project field was never read live, so this is unverified. Check it in the next release test.
- The check-line shapes in `refs/labels.md` and `refs/prepare.md` list `agree` and `mismatch`; the helper can also print `project unread` and `unchecked (project not checked)`, described in the prose of `refs/labels.md`.
- Plan: `.dev/tasks/done/TASK-WF-designSpecR2-20261222-160730/` (ledger `progress.md`; archived).

Refs #1301

🤖 Generated with [Claude Code](https://claude.com/claude-code)
