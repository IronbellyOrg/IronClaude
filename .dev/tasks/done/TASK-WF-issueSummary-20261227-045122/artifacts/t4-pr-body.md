# Pull Request

## Scope in one line

`/sc:pr-submit` now builds the pull request description from the repository template and does not open the pull request when a template heading is missing.

## Look at first

`src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, the new Wave 0 PR body template bullet: it is the rule the agent follows before the create call.

## Changed areas

| Area | Files or directories | What changed |
|---|---|---|
| src | `skills/sc-pr-submit-protocol/SKILL.md`, `skills/sc-pr-submit-protocol/scripts/check-pr-body.sh`, `commands/pr-submit.md` | New Wave 0 step and error row, new heading check script, `--title` / `--body` row |
| tests | `pr_submit/test_pr_submit_template.py`, `skills/test_worker_contract.py` | New tests; one classification entry for the new skill line |

## Verification

| Check | Result | Label | Evidence or reason |
|---|---|---|---|
| New tests fail without the script and pass with it | ran | VERIFIED | Without the script, before the command file test was added: 4 failed, 1 passed (the passing test does not run the script) |
| `uv run pytest tests/pr_submit tests/skills/test_worker_contract.py tests/core/test_pr_template_headings.py tests/core/test_pr_template_launch_contexts.py tests/cli/test_verify_sync_hooks.py -q` | ran | VERIFIED | 4618 passed, 1 skipped, 6 xfailed (before the rebase) |
| `uv run pytest tests -k pr_submit -q` and `-k pr_submit_template` | ran | VERIFIED | 2864 passed, 2 skipped, 6 xfailed; 6 passed, 1 skipped |
| `make lint` | ran | VERIFIED | All checks passed |
| `make verify-sync` | ran | VERIFIED | All components in sync |
| Local full test suite (`make test`) | not run | UNVERIFIED | Skipped on a coordinator-relayed owner decision (decide run `20261227T080304Z-hosted-gate-1789-1854`); the hosted checks are the full test gate. A run stopped about two thirds through showed one failure each in `tests/hooks/test_launch_level_guard_speed.py` and `tests/review/test_review_handoff_eval_stages.py`, not examined |
| A live run of the new Wave 0 step | not run | UNVERIFIED | The step is prose the agent runs; only its text and the script are tested |

## How this meets the acceptance criteria

| Criterion | Met | Where shown, or why not |
|---|---|---|
| REQ-1576001: A pull request opened through `/sc:pr-submit` with a body that lacks the template headings is refused or repaired as D1 says: `uv run pytest tests -k pr_submit -q`. | yes | The `-k pr_submit` row: the script and skill text tests pass. No live submission was refused; the step is prose the agent runs |
| REQ-1576002: A test fails without the change and passes with it: `uv run pytest tests -k pr_submit_template -q`. | yes | Verification row 1, run on the new test file |
| REQ-1576003: Tests, lint and sync pass: `make lint && make verify-sync && uv run pytest tests -q`. Only the allowed files changed: `git diff --cached --name-only`. | partly | Lint and sync pass; the local full suite was skipped on the decision above, which replaces it; `tests/skills/test_worker_contract.py` is outside the allowed list (see Notes) |
| REQ-1576004: The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`. | partly | Opened with `/sc:pr-submit --monitor 3`; no typed go from the owner is recorded |

## Related Issues

Refs IronbellyOrg/IronClaude#1576

## Changes

- New `scripts/check-pr-body.sh`: every `## ` heading of `.github/PULL_REQUEST_TEMPLATE.md` must be a line of the description.
- New Wave 0 step in the skill: build the description from the template, check it, send the checked file with `--body-file`.
- A repository without the template keeps the supplied body; an existing pull request's description is never rewritten.

## Skill, command or agent changes (not available yet)

This pull request changes a skill and a command. The list below shows what such a pull request will need once contribution opens; none of it can be met today.

- Linked proposal issue.
- Before-and-after evidence that the change adds value, not bloat.
- Known callers listed and rechecked, or "not known".
- Reviewer approval, given before the evaluation.
- CI evaluation passed at the ROI threshold: not available yet (metric, threshold and approving role not set).

## Checklist

### Git Workflow

- [ ] Opened with `/sc:pr-submit --monitor 3` on `IronbellyOrg/IronClaude` (fallback: `gh pr create --repo IronbellyOrg/IronClaude`).
- [ ] For collaborators: Used a topic branch (not directly committed to main).
- [ ] Branch rebased onto `origin/integration` (no conflicts).
- [ ] Commit messages conform to Conventional Commits (`feat:`, `fix:`, `docs:`, etc.).

### Code Quality

- [ ] Changes are limited to a single purpose (not a large PR, guideline: ~200 lines of difference).
- [ ] Follows existing code conventions and patterns.
- [ ] Add appropriate tests for new features/fixes.
- [ ] Lint/Format/Typecheck all pass.
- [ ] Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable.
- [ ] Launch contexts: each LC- row of the design has a result (`works`, `not run` with an issue #N, or `not applicable`) and evidence in this PR description.
- [ ] Any changed command that reads live Orca or ledger data was run once read-only against the real host, output pasted, or not applicable.
- [ ] CI/CD pipeline successful (green status).
- [ ] One approving review requested from a second person (the author cannot approve; the code owner reviews a change to `.github/issue-watch-approvers/` or `.github/CODEOWNERS`).

### Security

- [ ] Secrets and authentication information not committed.
- [ ] Necessary files excluded with `.gitignore`.
- [ ] No breaking changes, or if there are, commit with `!` and include in MIGRATION.md.

### Documentation

- [ ] Update documentation as needed (README, CLAUDE.md, docs/, etc.).
- [ ] Add comments to complex logic.
- [ ] Properly document API changes.

Ledger: `.dev/tasks/` package `TASK-WF-issueSummary-20261227-045122`. Launch contexts: not applicable (no design with LC- rows). Live Orca or ledger read: not applicable.

## Screenshots (if applicable)

not applicable: no UI change

## Notes

- A fifth file is changed, `tests/skills/test_worker_contract.py`: that test classifies every skill line naming the create command, so the new line needed one entry. Rewording the line so the test no longer saw it would have dodged the check. The coordinator decided this and approved the revised plan; it is not the owner's own answer.
- Missing-heading policy (refuse when a heading is still missing) is a coordinator decision, not the owner's answer.
- The check compares heading lines only, not what is written under them.
- Known and left as is: `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `docs/developer-guide/contributing-code.md`, and the "identical to today" sentences in `commands/pr-submit.md`, `SKILL.md` and `refs/state-machine.md`.
