# Transcript and screen evidence for the three UNVERIFIED items (read 2026-12-02)

Method: keys and shapes only were read; no conversation content was copied.

## 1. Record shape of a pending AskUserQuestion (SETTLED)

Real transcript: /home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-ci-self-hosted-runners/db98a45a-f9ef-4f8d-ae2e-d87f7412d1c9.jsonl, lines 2604-2609 (1-indexed 2605-2610), written 2026-11-04.

- Line 2604: `type: assistant`, `message.stop_reason: tool_use`, content block `tool_use` named `AskUserQuestion`, `input.questions[0]` keys `header, multiSelect, options, question`; each option has keys `label, description`. Record `uuid` is the stable record id; its `timestamp` is the record time.
- Lines 2605-2606: `type: api-request-blob` records that carry a COPY of the same `tool_use` and later the `tool_result`. They have no uuid. A detector must read only `type: assistant` and `type: user` records, or it will count the copy as a second ask.
- Line 2609: `type: user`, content block `tool_result` with `tool_use_id` equal to the ask's tool_use id, `parentUuid` equal to the assistant record's uuid, and `toolUseResult` keys `annotations, answers, questions`. This is the only record that settles the selection. Here it came 94 minutes after the question (17:09:12Z to 18:43:55Z), so a selection can stay pending for a long time.
- While pending: the assistant record is the last assistant record, and no user record holds a `tool_result` with that `tool_use_id`.
- Other records that appear between (attachment, last-prompt, mode, permission-mode, atis-latch, tools-used) are neither answers nor asks.

Other transcripts with a real AskUserQuestion: .../-home-coder-workspaces-worktrees-IronClaude-issue-330-ponytail-plugin/aeed9574-5824-4173-83b1-f4c5a27a1fd1.jsonl (line 4154) and .../daff4c64-1fb2-49d0-b9f5-7ee8cd0b8890.jsonl (line 1750).

## 2. Do grey suggestions land in `draft` of `orca terminal read`? (SETTLED: NO, for Claude Code terminals)

`orca terminal read --terminal <handle> --json --limit 40` and the same with `--screen`, run on 12 open Claude Code terminals. In 12 of 12 reads the `draft` key was absent and `source` was `screen`. In 6 of the 12 the last `❯` line held text (lengths 13 to 299), so prompt text (typed input, startup placeholder or a grey suggestion) appears inline as `❯ <text>` in the rows and cannot be told apart from them. `orca terminal read --help` says `draft` is "UI-only composer text", which Claude Code's own prompt box does not use. Result: the screen can never be the trigger of an ask; this matches the decision to match only the transcript marker.

## 3. Do transcripts carry cost fields? (SETTLED: YES, with limits)

Same file family, /home/coder/.claude/projects/-home-coder-workspaces-worktrees-Coder-dashboard-bmad/e3f1170a-ed57-41a9-8879-1e928e5b6859.jsonl (2483 records):

- `cost-state` records (4) carry `totalCostUSD`, `modelUsage`, `hasUnknownModelCost`, `totalAPIDuration`.
- Every `type: assistant` record has `message.model` (here `claude-opus-5-5`) and `message.usage` (`input_tokens`, `output_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens`, ...), so the model id check (no "opus") and a call count can be taken from assistant records; a cost can be taken from the last `cost-state` record (`hasUnknownModelCost` says when it is partial).
- `api-request` records exist (160 here) and give the call count as an independent check.
