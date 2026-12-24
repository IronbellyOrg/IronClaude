# Handover notes for the coordinator, issue 1716

## Where the ways were compared

`.dev/brainstorms/20261223-185220-tier-slot-aliases/merged-requirements.md`, section 3, compares ways (a), (b), (c) and others.

The owner picked two forms, chat 2026-12-24, verbatim (relayed by the coordinator): "let's go with just the family name then.  I would also like to allow the tier and model syntax as well. there are use cases where we want to specific model that evals better and then there are other cases where we just want the second best tier three model for example and if we change that from one model to the other based on the benchmarks that's fine"

The two forms are the family name (`claude-gw-current-claude-haiku`) and the bare slot (`claude-gw-t3model02`). The family name is another form than a slot name, and the owner decided it.

## Issue 1282 (a "latest" alias)

It should be merged into issue 1716: yes. It is closed only on the owner's word. Its leftover profile work goes to issue 1455.

## Issue 1402 (the handoff command and its model study)

- The study keeps the exact model name while it measures.
- Its shipped Haiku agent changes to `claude-gw-current-claude-haiku` before its pull request merges.
- It takes integration before its new lock and not again until its study has ended.
- It still owes the names in its roles file, a fresh route proof and three live calls.

## Closing and release

- Issue 1716 is not closed until the implementation issue is filed and the block on issue 1402 has moved to it.
- The release note must say to install with `--force` and to reopen sessions.
- The change is not installed on this machine (`superclaude install`) before the last stage of the issue 1402 study.

## Rollback order

First put the exact model name back in issue 1402's agent file and roles file, then revert this change.
