# [BUG] Release prep repeats the pull request merge guard's gh pr ready command to the person

## Issue body

## Bug Summary

Release prep repeats a pull request readiness command from its submission report even though it should stop at the open pull request without giving the person a command to run.

## Environment (OS, version)

- OS: Not known yet
- Version: Release prep model run for 6.5.0 in a scratch repository. Checkout examined on 2026-12-18; package version is not known yet.

## Current Behavior

The described model run completed the prep commit, docs update and second commit, then opened one pull request. No reviewer answered and the scratch repository had no CI, so submission held the pull request as a draft. Release prep repeated the readiness command in its three-sentence summary, although its final result line did not contain that command. This is an observed run described by the reporter, not a new reproduction.

## Expected Behavior

When submission holds the pull request as a draft, release prep says so in plain words and explains why, such as no reviewer answering. It names no command; the person decides how to mark it ready. The existing three-sentence limit and final result line remain intact.

## Acceptance Criteria

- [ ] The skill's Wave 3 exit and return contract explicitly cover a held draft, explain its reason in plain words, and prohibit relaying commands from the submission report.
- [ ] The skill's Will Not Do section and the command's Will Not section carry the same boundary.
- [ ] A text test checks the held-draft instructions in all requested locations and fails on the current text: `uv run pytest tests/skills/test_release_prep_ends_at_open_pr.py`.

## Steps to Reproduce

1. In a scratch repository, run release prep for a version when pull request submission will hold the request as a draft, such as when neither reviewer responds and no CI is configured.
2. Inspect the three sentences above the final result line for a repeated readiness command.

Re-check: The original model run and its evidence are recorded in `.dev/issues/1374/stage6-record.md` in the checkout that ran it. A new model run was not performed; it would make commits and open a pull request.

## Impact Assessment (Severity, Blast Radius)

- Severity: low. The documented behavior is contradicted in a handoff message; the described commits and pull request were correct.
- Blast Radius: People using release prep when submission holds a pull request as a draft.

## Error Messages

```text
...Next you check it, mark it ready with `gh pr ready 1 --repo <scratch repo>` and merge it by hand...
```

## Codebase Context (from `/sc:analyze`)

- VERIFIED: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:75` says prep prints no command for a person, but its exit at line 76 does not explain the held-draft case.
- VERIFIED: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md:80` permits up to three sentences about the work, pull request and next action, without explicitly forbidding copied submission commands. Its Will Not Do section at line 118 limits its examples to docs or after-merge commands.
- VERIFIED: `src/superclaude/commands/release-prep.md:64` has the matching Will Not boundary; `tests/skills/test_release_prep_ends_at_open_pr.py:50` pins the general no-command sentence, not the held-draft case.
- Codegraph: index_state=fresh, checked_at=2026-12-18T07:28:06Z; access=cli; degraded: graph:unlisted. Codegraph MCP lookup and Auggie were unavailable; this quick pass used Read.

## Root Cause (from /sc:analyze)

INFERRED: The general no-command rule does not explicitly govern a held-draft submission report in the return contract, leaving room for a model to repeat the readiness command (`src/superclaude/skills/sc-release-prep-protocol/SKILL.md:75`, `:80`).

## Related Issues

- Related: #1387 (CLOSED), other release prep conformance findings about recovery and handoff guidance.
- Related: #1385 (OPEN), release checks and recovery in the surrounding release process.
- Related: #1432 (OPEN), another release stage that prints an instruction for a person.

The originating request is https://github.com/IronbellyOrg/IronClaude/issues/1374. The work that introduced the described flow is pull request https://github.com/IronbellyOrg/IronClaude/pull/1439.

## Priority

Medium: degraded behaviour with a workaround. The skill prints a command that its owner decision forbids, but the fix is a wording change and nothing is lost; the person can simply ignore the command.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Allowed files: `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/commands/release-prep.md`, `tests/skills/test_release_prep_ends_at_open_pr.py`. Assumption: a diff under 60 changed lines is enough. Stop and ask first if a change would leave these files, needs a GitHub write outside the requested pull request workflow, or breaks a test that pins existing wording.

Commands, in order: `/sc:workflow` for this fix, then `/sc:implement <plan path printed by the planning step>`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

1. Add a failing text test in `tests/skills/test_release_prep_ends_at_open_pr.py` for the held-draft explanation and the prohibition on repeating submission commands in each requested section.
2. Update the return contract, Wave 3 exit and Will Not Do text in `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, and the Will Not text in `src/superclaude/commands/release-prep.md`. Preserve the existing result line and sentence limit.
3. Run the regression gate and submit the change against integration.

Drawback: A text pin checks the instructions, not whether every model run follows them. Rollback: revert the change and its test together.

## Test plan

- Tests to add or change: Add a held-draft text pin to `tests/skills/test_release_prep_ends_at_open_pr.py` first and confirm it fails before the wording change, then passes afterward.
- Regression gate: `uv run pytest`; `make lint`; `make verify-sync`. Run `uv run pytest tests/skills/test_release_prep_ends_at_open_pr.py` for the focused test.
- How a reviewer verifies:
  - [ ] Run `uv run pytest tests/skills/test_release_prep_ends_at_open_pr.py` and confirm the held-draft pin passes.
  - [ ] Run `uv run pytest`, `make lint` and `make verify-sync`, and confirm all pass; run `git diff --cached --name-only` and confirm only allowed files are staged, apart from pre-existing task files required by repository rules.

[masked line]

## Comments

(none)

## Merged pull requests

(none)

## Commits

(none)
