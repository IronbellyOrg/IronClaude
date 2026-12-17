<!-- /sc:issue bug template (simple) -->

## Bug Summary

Coordinators mistake Claude Code's grey, Tab-accepted autocomplete suggestion in a worker terminal for a half-written user prompt and consequently hold back worker prompts.

## Environment (OS, version)

- OS: Not known yet
- Version: Not known yet

## Current Behavior

In one observed case the input box showed the ghost text “close it by hand”; the coordinator treated it as typed text and withheld a message.

## Expected Behavior

Distinguish an unaccepted autocomplete suggestion from actual user input without sending over a real draft or interrupting a busy session. If the distinction cannot be established safely, retain the input veto.

## Steps to Reproduce

1. In a worker's Claude Code terminal, observe a grey autocomplete suggestion in the input box that can be accepted with Tab.
2. Have the coordinator inspect the terminal before sending a worker prompt; observe it mistake the suggestion for user-typed text and hold the message back. The precise conditions needed to reproduce the suggestion are not known yet.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium — worker prompting is degraded, with manual line clearing as a workaround.
- Blast Radius: coordinators sending prompts to affected worker terminals; frequency beyond the observed case is not known yet.

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

- `src/superclaude/core/WORKER-CONTRACT.md:128` identifies an idle worker in part by an empty screen prompt; `:136` prohibits typed input in an unknown state.
- `src/superclaude/core/WORKER-CONTRACT.md:141-144` requires positive identification of an idle, empty prompt before a terminal copy and forbids typing into busy or person-prompt sessions. The quick pass does not establish how Orca represents suggestion styling or prove a particular detection mechanism.
- Codegraph: index_state=fresh, checked_at=2026-11-29T21:32:27Z; degraded: graph:unlisted. MCP lookup tools and Auggie were unavailable; used Grep, Glob and Read. The requested installed Orca and orchestration skill directories were unavailable.

## Related Issues

Not known yet

## Priority

Medium: degraded behaviour with a workaround — the line can be cleared by hand.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Inspect the actual Orca terminal read output for an unaccepted suggestion and real typed input; determine whether its representation provides a reliable distinction. Assumption: a safe distinction may require a different observation method rather than plain screen text.
- Step 2: Update the coordinator's idle-prompt guidance in `src/superclaude/core/WORKER-CONTRACT.md` and any affected coordinator read/send component identified by step 1. Preserve the veto for real drafts, unknown state, busy sessions and person prompts; if evidence is ambiguous, do not send. Assumption: the shared worker contract is an appropriate place for the guidance.

## Test plan

- Tests to add or change: extend `tests/skills/test_worker_contract.py` with checks for the clarified safety guidance; add a regression test for any changed detector if one is found. Assumption: contract-level tests can enforce the written guidance; detector tests depend on the implementation selected.
- Regression gate: run the full suite, lint and sync checks with `uv run pytest`, `make lint`, and `make verify-sync`.
- How a reviewer verifies: run those checks and manually inspect an idle worker with ghost text, one with actual typed input, a busy worker and a person prompt. Verify a safe, positively identified suggestion does not block a permitted message, while the other cases are not overwritten or interrupted; ambiguous cases remain blocked. Assumption: a suitable isolated worker terminal is available for this manual check.

<!-- sc:issue:create template=issue-bug-simple -->
