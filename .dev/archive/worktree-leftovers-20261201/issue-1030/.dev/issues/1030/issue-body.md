<!-- /sc:issue bug template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Bug Summary

Make every `settle.sh` step refuse a pull request that has not merged. A hand-run of `audit` can otherwise report `AUDIT flagged` for an open pull request, and other steps also lack their own merge guard.

## Environment (OS, version)

- OS: Not known yet
- Version: Pull request #1029 branch `ironbelly/issue-790-brief`, before merge.

## Current Behavior

The normal closeout wave checks the merge first, but a hand-run can bypass that check. `load_pr` fetches `mergedAt` without checking it, and `audit` can report a result for an open pull request (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:759`, `:848`; `src/superclaude/skills/sc-closeout-protocol/SKILL.md:62`). The audit only reports and writes nothing (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:67`).

## Expected Behavior

Every applicable step refuses an unmerged pull request with a closed `why` token and matching escalation sentence, before producing a success-like result or making a write. Merged pull requests continue through the existing behavior. Keep the wave 1 `branch-landed.sh` check unchanged.

## Steps to Reproduce

1. On the #1029 branch, hand-run `settle.sh audit` against an open pull request with a closing issue link and a usable verdict listing remaining criteria; it can print `AUDIT flagged`.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium; bypassing the normal merge check can produce a misleading closeout result.
- Blast Radius: direct invocations of closeout steps; the normal skill checks the merge first (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:62`).

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

Line numbers are from the open #1029 branch `ironbelly/issue-790-brief` and may change when it merges.

- `load_pr` reads `mergedAt` but does not test it; both `cmd_issue` and `cmd_audit` call it (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:759`, `:801`, `:875`).
- `cmd_entry` has no pull-request argument, and `cmd_task` does not call `load_pr` in its entry path; guarding only current `load_pr` callers would not cover every step (`src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1084`, `:1158`). Decide how to provide the pull request to every applicable step and update callers without weakening the existing `--match differs` ordering (`src/superclaude/skills/sc-closeout-protocol/refs/settle.md:36`; `src/superclaude/skills/sc-closeout-protocol/SKILL.md:63`).
- The closed reason tokens and fixed sentences are defined in `src/superclaude/skills/sc-closeout-protocol/refs/settle.md:32` and `:40`; the result contract consumes them (`src/superclaude/skills/sc-closeout-protocol/refs/result.md:29`).
- Existing audit tests and the script source scan are in `tests/skills/test_closeout_protocol.py:3915` and `:1231`.
- Codegraph and Auggie tools were unavailable to this worker; the quick pass used Grep and Read instead.

## Related Issues

- #790; pull request #1029.
- Possible search matches, not established duplicates: #771 and #718.

## Priority

Medium: degraded behaviour with a workaround; the normal closeout flow checks merge status in wave 1 before running the steps.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3.

Steps, in order:

- Step 1: In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, choose one shared merge guard, using the existing `load_pr` read where appropriate, and ensure every applicable step reaches it before success or writes. Account for entry's missing pull-request argument and update skill callers and contracts as needed. Preserve the existing merge-mismatch precedence and leave `branch-landed.sh` unchanged.
- Step 2: Add the closed reason and matching sentence in `refs/settle.md`, update `refs/result.md` and any affected skill contracts, and extend `tests/skills/test_closeout_protocol.py`. Edit `src/superclaude/`, run `make sync-dev`, and never stage `.claude`.

## Test plan

- Tests to add or change: Extend `tests/skills/test_closeout_protocol.py` to exercise each applicable step with an open pull request and verify refusal before writes, and a merged pull request to verify normal behavior; retain the source scan, write-verb classification and Will and Will Not bullet tests. Include existing `--match differs` precedence.
- Regression gate: Assumption: run the full test suite, lint, and sync checks using `make test`, `make lint`, and `make verify-sync` after `make sync-dev`.
- How a reviewer verifies: Assumption: run `uv run pytest tests/skills/test_closeout_protocol.py -v` and the regression gate above; all checks pass and open-pull-request cases show the documented refusal without writes.

<!-- sc:issue:create template=issue-bug-simple -->
