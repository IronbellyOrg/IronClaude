# Summary: #1774 part 5 of 5: low findings in the shell scripts and one reference file

Plan ONLY part 5, the last part of the approved five-part split of issue 1774 (pull request submit audit clean-up). Parts 1 to 4 are merged (pull requests 2039, 2047, 2053 and 2061), and this branch (`ironbelly/issue-1774-p5`) starts from the integration branch that holds them.

## Rules

- One pull request for this part, against `integration`, in repository `IronbellyOrg/IronClaude`. As the last part it may say it fixes issue 1774; name the issue on one line only. A person does the merge.
- File no follow-up issues and no sub-issues. Fix medium and high review findings in the same pull request; leave the rest as known notes.
- Do not weaken any guard or check, including those parts 1 to 4 added. Where a change could make a check accept something it refuses today, keep the refusal and say so.
- Do not run the whole test suite locally. Run `uv run pytest tests/pr_submit -q` plus any other test file a task names, `make lint`, `make sync-dev && make verify-sync` and `scripts/ruff.sh format --check src/ tests/`.
- Edit under `src/superclaude/` and `tests/`, never under `.claude/`. Keep the diff of code, tests and skill text under 1,500 changed lines; plan records under `.dev/tasks/` are not counted.
- Tests must not need Linux-only paths such as `/proc`, and must not reach GitHub: they use a stub `gh`.
- The pull request body lists each C-number below with its outcome and commit; a file outside `tests/` and `src/superclaude/` needs one body line with its reason. It also holds one complete list of all 39 C-numbers across the five pull request bodies, each with one outcome.
- Line numbers may have moved; find each place by its text. Check every statement below against the current code.

The three tasks below are copied from Phase 5 of the approved plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261227-172334/TASK-WF-issueSummary-20261227-172334.md`.

## Task 15: Require an explicit or origin repository in the five review scripts (C-0834, C-0831)

In the scripts folder of `src/superclaude/skills/sc-pr-submit-protocol/`, remove the `gh repo view` fallback from `poll-augment-review.sh`, `poll-ci-checks.sh`, `reply-resolve-thread.sh`, `retrigger-review.sh` and `set-draft-state.sh`; reject a resolved value that is not `owner/name` with exit 2 and a request for `--repo`. In `poll-ci-checks.sh`, reject a `--pr` that is not a positive integer, including a missing value, with exit 2 and a message. Update the tests in `tests/pr_submit/test_static_grep.py` that require the fallback, and `refs/ci-poll.md`. In the Wave 0 bullet of `SKILL.md`, replace the `gh repo view --json nameWithOwner` fallback with a halt when origin has no URL, and update any `tests/skills/test_worker_contract.py` entry that quotes that line.

Acceptance criteria:
- With no origin remote and a stub `gh`, each script exits 2 and writes nothing; `--pr None` exits 2 with a message. These tests fail before the change.
- `tests/pr_submit/test_codex_reviews.py`, `test_conflict_sync_protocol.py` and `tests/skills/test_worker_contract.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:36

## Task 16: Fetch the real base tip and never post a reply twice (C-0832, C-0833)

In `probe-merge.sh`, fetch `+refs/heads/$BASE:refs/remotes/origin/$BASE`. In `reply-resolve-thread.sh`, extend the existing thread query with an aliased field for the last 20 comments (`body`, `viewerDidAuthor`); when a comment by the caller equals the body file's text with trailing whitespace removed from both, skip the post. Then resolve, unless `--no-resolve` was given (then exit 0 without posting). A response without that field fails closed like the other missing fields, so update the query stubs in `tests/pr_submit/test_codex_reviews.py` and `test_cosmos_poll.py`. The latter is outside the allowed list; the pull request body line says it fakes the thread query this script reads (A3). Update `refs/thread-reply.md`.

Acceptance criteria:
- In a clone with a narrowed fetch rule the probe reports against the new base tip; this test in `test_conflict_scripts.py` fails before the change.
- A retry after a failed resolve posts no second reply; this test in `test_cosmos_poll.py` (A3) fails before the change.
- `test_codex_reviews.py`, `test_cosmos_poll.py` (A3), `test_worktree_scripts.py` under `tests/pr_submit/` and `tests/skills/test_worker_contract.py` pass.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/scripts/reply-resolve-thread.sh:131

## Task 17: Replace the stale line-number citations (C-0943)

In `src/superclaude/skills/sc-pr-submit-protocol/refs/troubleshoot-dispatch.md`, cite the troubleshoot skill's sections by name with the installed path `~/.claude/skills/sc-troubleshoot-protocol/`, and remove both line ranges.

Covers: REQ-1774001, REQ-1774003, REQ-1774004, REQ-1774005

Acceptance criteria:
- Every cited section name exists in the troubleshoot skill files.
- `tests/commands/test_impact_command.py` and `tests/unit/test_cli_install.py` pass.
- Across the five pull request bodies each of the 39 C-numbers has one outcome (fixed with its commit, not a defect with the line, or a known note), written in this part's body as one complete list.
- No file was removed, moved or merged; if one was, its body shows the reference search run before the change.
- `uv run pytest tests/pr_submit -q`, `make lint` and `make sync-dev && make verify-sync` pass, the staged files are within the allowed list or explained, and the pull request URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Revision 1: faults of the first plan that the new plan must fix

- The new repository-name rule must not break `tests/pr_submit/test_conflict_e2e.py`, whose evidence check passes a local folder path as `--repo`: change that test caller, not the rule.
- A folder path such as `../widgets` must be refused: a part that is `.` or `..` is not a repository name.
- The complete list of 39 findings must record the fixing commit of each fixed finding.
- The pull request body must hold the line explaining the change to `test_cosmos_poll.py`.

Do not repeat: "four places" for the line citations (there are six citations in five places); leaving out the pull request address and staged-files checks.

## Revision 2

- Replaces package: TASK-WF-part5Source-20261228-000057 (archived under .dev/tasks/archive/TASK-WF-part5Source-20261228-000057/)
- Review report: .dev/reflect/pre-part5Source-20261228-000200/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-part5Source-20261228-000432 (archived under .dev/tasks/archive/TASK-WF-part5Source-20261228-000432/)
- Review report: .dev/reflect/re-review-20261228-000700/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium

## Revision 4

- Replaces package: TASK-WF-part5Source-20261228-000803 (archived under .dev/tasks/archive/TASK-WF-part5Source-20261228-000803/)
- Review report: .dev/reflect/coordinator-review-20261228-001823/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 5

- Replaces package: TASK-WF-part5Source-20261228-001855 (archived under .dev/tasks/archive/TASK-WF-part5Source-20261228-001855/)
- Review report: .dev/reflect/re-review-20261228-002300/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 6

- Replaces package: TASK-WF-part5Source-20261228-002310 (archived under .dev/tasks/archive/TASK-WF-part5Source-20261228-002310/)
- Review report: .dev/reflect/re-review-20261228-002600/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 7

- Replaces package: TASK-WF-part5Source-20261228-002622 (archived under .dev/tasks/archive/TASK-WF-part5Source-20261228-002622/)
- Review report: .dev/reflect/coordinator-review-20261228-003224/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
