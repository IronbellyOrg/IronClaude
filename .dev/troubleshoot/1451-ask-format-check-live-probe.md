# ask-format-check.sh: one live run per registered event (issue 1451, item 2)

## In plain words

Background: the ask-format hook (`src/superclaude/hooks/scripts/ask-format-check.sh`) is registered for five events (PreToolUse on Bash, AskUserQuestion, Write and Edit; SubagentStop; Stop). Until now its routes were only tested with made-up input; `docs/testing/release/G16-guard-hooks.md` says they were "unproven against a live session". This record shows what a real headless Claude Code session sent to the hook for each event and what the hook did.
What each answer does: No answer needed. Five of the six rows were observed live. The sixth, PreToolUse on AskUserQuestion, was not observed: a headless session does not offer that tool, so it needs one interactive session (see "Not observed").
Risks: this is one session, one made-up sample, warn mode only. It does not show how the hook behaves in enforce mode, and it does not change any file of the hook.

Run date: 2026-12-22 (UTC 00:08 to 00:10). Claude Code 2.1.354. No source file was changed by this record.

## How the run was made

- Isolated home folder: `HOME=/tmp/ironclaude-probe.dscCw08P/home`, so the hook's log (`$HOME/.claude/state/ask-check/log.jsonl`) was empty before the run and no real user state was read or written. `SUPERCLAUDE_ASK_CHECK` was unset and no mode file existed, so the mode was the default (warn).
- One headless session (`claude -p`, stream-json with hook events, `--settings` with only the three registrations below, `--setting-sources user`). Beside each registration of the hook the settings put a recorder script that writes the field names (never the secrets, never the full text) of the payload it received. The recorder ran on the same event as the hook.
- The registrations copy `src/superclaude/hooks/hooks.json` for this hook: PreToolUse with matcher `^(Bash|AskUserQuestion|Write|Edit)$` (timeout 5), SubagentStop (timeout 5, async), Stop (timeout 5).
- The hook script in the run was a copy; its sha256 (first 16 characters, `5972e1b50cba62f7`) equals the repository script's.
- The sample text is made up ("Which rollout order should the probe sample use?", Category and Options only, so two required parts of the ask block are missing on purpose, which makes the checker answer `invalid`).
- The session did six steps in order: Write a file holding the sample block, Read it, Edit one line of it, run one Bash command that carries the sample block in an `orchestration ask --question` argument, start one general-purpose subagent that replies with the sample block, and end with the sample block as the final message.
- Preflight, before the model ran: `superclaude asks check --stdin --source write` on the same sample answered `invalid` in 0.51 s (the hook gives up at 4 s).

## Result per registered event

| Event (`hook_event_name` in the payload) | Seen live | Hook log row (event, mode, result, findings) | What the session got back |
|---|---|---|---|
| PreToolUse, tool `Write` | yes (00:08:52) | `pre-tool`, `warn`, `invalid`, `T2`, `T5` | exit 0; one `additionalContext` note from the hook |
| PreToolUse, tool `Edit` | yes (00:08:57) | `pre-tool`, `warn`, `invalid`, `T2`, `T5` | exit 0; one `additionalContext` note from the hook |
| PreToolUse, tool `Bash` | yes (00:08:59) | `pre-tool`, `warn`, `invalid`, `T2`, `T5` | exit 0; one `additionalContext` note from the hook |
| PreToolUse, tool `AskUserQuestion` | **not observed** | none | not applicable |
| SubagentStop | yes (00:09:02, async) | `subagent-stop`, `warn`, `invalid`, `T2`, `T5` | exit 0; no output (log only, by design) |
| Stop | yes (two Stop events, 00:09:02 and 00:09:04) | `stop`, `warn`, `invalid`, `T2`, `T5` (one row per Stop) | exit 0; no output (warn mode never blocks a stop) |

Every hook process, the recorder and the checker, ended with exit code 0 and outcome `success`. No `unavailable` row was written, no error text reached stderr, and nothing was denied or blocked. Every log row carries `mode: warn` and the first line of the sample, cut to 120 characters, and nothing else of the text.

## Input fields the hook received, per event

Real payload field names, recorded by the recorder from the same events:

- PreToolUse (all three tools): `context_window`, `cwd`, `effort`, `hook_event_name`, `model`, `permission_mode`, `prompt_id`, `session_id`, `tool_input`, `tool_name`, `tool_use_id`, `transcript_path`. `tool_input` keys: Write `content`, `file_path`; Edit `file_path`, `new_string`, `old_string`, `replace_all`; Bash `command`, `description`. `permission_mode` was `acceptEdits`. `agent_type` and `agent_id` were absent.
- SubagentStop: `agent_id`, `agent_transcript_path`, `agent_type` (`general-purpose`), `background_tasks`, `context_window`, `cwd`, `effort`, `hook_event_name`, `last_assistant_message`, `model`, `permission_mode`, `prompt_id`, `session_crons`, `session_id`, `stop_hook_active`, `transcript_path`. The last assistant message began with the sample marker line.
- Stop: `background_tasks`, `context_window`, `cwd`, `effort`, `hook_event_name`, `last_assistant_message`, `model`, `permission_mode`, `prompt_id`, `session_crons`, `session_id`, `stop_hook_active`, `transcript_path`. No `agent_type`. The last assistant message began with the sample marker line. The recorder printed `stop_hook_active` as null: it prints with `// null`, which also turns `false` into null, so the key was present and its value was falsy, and false and null were not told apart.

## Checker output (warn mode)

For each of the three PreToolUse events the hook printed exactly one JSON line on stdout: `{"hookSpecificOutput":{"hookEventName":"PreToolUse","additionalContext":"ask-format: this question does not match the ask block. Failed checks: T2: required lines are missing (Category, Context, Options, Recommend or Evidence); T5: no recommendation, or it names no option and authority. Write it as one block, last in the message: ..."}}` followed by the template of the ask block. The session stream shows this line as the output of the second hook on the event and exit code 0. For SubagentStop and Stop the hook printed nothing and wrote its log row, which matches the script's rules (`stop` only blocks in enforce mode; `subagent-stop` is log only).

## Not observed

PreToolUse on AskUserQuestion. Two further headless sessions were started for this row alone: the first with `--allowedTools "AskUserQuestion"`, the second with `--tools "AskUserQuestion" --allowedTools "AskUserQuestion"`. In both, the model answered "tool unavailable" and the stream holds no tool call, so the PreToolUse hook for that tool never fired; only a Stop event was recorded (no ask block in that message, so no log row, which agrees with "a clean pass with no block logs nothing"). The cause is that `claude -p` does not offer AskUserQuestion; no guard or permission refusal was involved. The row needs one interactive Claude Code session (type a prompt that makes the model use AskUserQuestion, with the same three registrations and an isolated home folder), then a read of the same log file. Its result stays "not observed" until then.

## Other observations

- For the Edit event the hook logged the first line of the sample, although the edit's `old_string` and `new_string` hold no ask block: the script reads the target file when the edit carries no block and the file is inside the session's working directory (script comment at its Edit case). The result row therefore describes the file's block, not the edit text.
- The Stop hook ran twice in the one session (00:09:02 and 00:09:04) and logged a row each time. The first came in the same second as the SubagentStop. This record does not explain the second Stop.
- The SubagentStop row was written by the async hook within the same second as the event.

## Raw hook log rows (the six rows of the isolated log, in order)

```json
{"ts":"2026-12-22T00:08:52Z","event":"pre-tool","session_id":"eb7808d7-b4a1-44e8-b370-ec145add4704","agent_type":"","mode":"warn","result":"invalid","findings":["T2","T5"],"first_line":"DECISION NEEDED: Which rollout order should the probe sample use?"}
{"ts":"2026-12-22T00:08:57Z","event":"pre-tool","session_id":"eb7808d7-b4a1-44e8-b370-ec145add4704","agent_type":"","mode":"warn","result":"invalid","findings":["T2","T5"],"first_line":"DECISION NEEDED: Which rollout order should the probe sample use?"}
{"ts":"2026-12-22T00:08:59Z","event":"pre-tool","session_id":"eb7808d7-b4a1-44e8-b370-ec145add4704","agent_type":"","mode":"warn","result":"invalid","findings":["T2","T5"],"first_line":"DECISION NEEDED: Which rollout order should the probe sample use?"}
{"ts":"2026-12-22T00:09:02Z","event":"subagent-stop","session_id":"eb7808d7-b4a1-44e8-b370-ec145add4704","agent_type":"general-purpose","mode":"warn","result":"invalid","findings":["T2","T5"],"first_line":"DECISION NEEDED: Which rollout order should the probe sample use?"}
{"ts":"2026-12-22T00:09:02Z","event":"stop","session_id":"eb7808d7-b4a1-44e8-b370-ec145add4704","agent_type":"","mode":"warn","result":"invalid","findings":["T2","T5"],"first_line":"DECISION NEEDED: Which rollout order should the probe sample use?"}
{"ts":"2026-12-22T00:09:04Z","event":"stop","session_id":"eb7808d7-b4a1-44e8-b370-ec145add4704","agent_type":"","mode":"warn","result":"invalid","findings":["T2","T5"],"first_line":"DECISION NEEDED: Which rollout order should the probe sample use?"}
```

The three `pre-tool` rows are, in time order, the Write, the Edit and the Bash call (the row carries no tool name; the recorder rows at the same seconds name the tools).

## Limits

One session, one sample, warn mode only. Enforce mode, the `log` and `off` modes, a real Orca coordinator session and a payload with `stop_hook_active` true were not exercised. The settings of the run held the recorder and the hook copy only, so interplay with other hooks of a real installation was not tested. The statement in `docs/testing/release/G16-guard-hooks.md` (line 160) that the hook routes are unproven was not edited here; changing that wording is left to the owner.
