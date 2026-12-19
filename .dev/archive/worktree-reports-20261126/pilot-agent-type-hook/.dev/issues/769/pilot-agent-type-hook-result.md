# Pilot result: pilot-agent-type-hook (issue 769)

Scratch folder: /home/coder/workspaces/worktrees/IronClaude/pilot-agent-type-hook/.dev/eval-workspaces/769-pilot-agent-type-hook/
Claude Code version: 2.1.332. Model served to every request: `claude-sonnet-5-5` (read from the transcripts: 7 assistant turns in the main session, 5 in the subagents). No Opus anywhere.

## Outcome

| Criterion | Result |
|---|---|
| A. A general-purpose subagent arrives as `general-purpose` | PASS (observed) |
| B. Explore, Plan and two custom agents arrive with their own names | PASS (`Explore`, `Plan`, `confidence-calibrator`, `rf-qa`) |
| C. Any missing, empty or odd `agent_type` in the live run | None seen (5 of 5 present, plain strings). Absent/empty/odd values are covered only by fixtures, not observed live |
| D. Payload carries the other fields the policy needs | PASS: `session_id`, `transcript_path`, `cwd`, `prompt_id`, `agent_id`, `agent_type`, `hook_event_name` |
| E. Real script printed today for each payload | PASS: the full policy copy (5,008 bytes of JSON, 4,836 characters of text) for all five types |
| F. Proposed script and test matrix written and run | PASS: 35 of 35 tests pass on the proposed script; the same tests against today's script fail exactly the 5 "skip" cases (30 pass), so the tests do tell the two scripts apart |
| G. Safe to skip the duplicate copy | PASS for the stated rule (see Surprises 1 and 2 for what it does not protect) |

## Evidence

- Live payloads, one JSON per line: `raw/subagent-start-payloads.jsonl` (5 lines). `agent_type` values: `general-purpose`, `Plan`, `Explore`, `confidence-calibrator`, `rf-qa`. Keys of every payload: agent_id, agent_type, cwd, hook_event_name, prompt_id, session_id, transcript_path.
- Session transcript: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-pilot-agent-type-hook/589ab41c-f46e-46fe-a531-7cbc63e71960.jsonl`; subagent transcripts in the `589ab41c-.../subagents/` folder next to it. Raw run output: `raw/live-run.json`, `raw/live-run.err`.
- Today's script output per payload: `baseline/today-*.out`, summary `baseline/today-summary.txt` (same hash `f5745a2d2f50` for all five types, counter 1 each).
- Policy copies actually seen by each live subagent (`raw/subagent-copies-count.txt`): general-purpose, confidence-calibrator and rf-qa carry the policy title 7 times in their stored transcript and the CLAUDE.md block twice (import copy plus hook copy, as the earlier measurement said). Explore and Plan carry 0 (see Surprises 1).
- Patch: `subagent-start-skip-duplicate-policy.patch` (checked with `patch --dry-run` against a copy of the committed file; the real file is untouched). Full proposed script: `freshness-subagent-start.new.sh`; original: `freshness-subagent-start.orig.sh`.
- Tests: `test_subagent_start_skip_policy.py`. Results: `raw/pytest-new-final.txt` (35 passed in 1.16 s), `raw/pytest-orig-final.txt` (5 failed, 30 passed, as intended). Matrix: general-purpose with import (silent) and without import or without CLAUDE.md (full copy); import word inside a sentence (full copy); custom agent with file and no omit (silent); `omitClaudeMd: true` (full copy); values false (silent) and "true", yes, empty (full copy); omit text only in the body (ignored, silent); no or unclosed frontmatter (full copy); Explore and Plan (full copy, even with an agent file); unknown type; odd types (empty, null, number, list, `../CLAUDE`, `a/b`, `.hidden`, `plug:rev`, `a b`); missing `agent_type`; malformed or non-object input (`not json`, empty, `[]`, `null`, a string; counter lands under `unknown`); missing policy file (silent, counter still counts); counter increments on every call; the 5 recorded live payloads.

## Commands

- Live run: `run-live.sh` in the scratch folder: `claude -p --model sonnet --permission-mode bypassPermissions --output-format json --settings '{"hooks":{"SubagentStart":[{"hooks":[{"type":"command","command":"<scratch>/log-hook.sh","timeout":5}]}]}}' "<launch five subagents ... general-purpose, Explore, Plan, confidence-calibrator, rf-qa>"`. The logger `log-hook.sh` only runs `jq -c .` on stdin and appends it to the raw file.
- Today's script: `run-today.sh` (throwaway HOME under /tmp holding a copy of the policy; real script run unmodified).
- Tests: `uv run pytest -c /dev/null --rootdir . -p no:cacheprovider test_subagent_start_skip_policy.py -q` from the scratch folder; against today's script with `HOOK_UNDER_TEST=<scratch>/freshness-subagent-start.orig.sh`.

## Surprises

1. **The real hook was cancelled for Explore and Plan in the live run.** Their transcripts hold a `hook_cancelled` entry for `SubagentStart:Explore` / `SubagentStart:Plan` running `~/.claude/hooks/freshness-subagent-start.sh` (`raw/hook-cancelled.txt`), so those two subagents got no policy at all. Registered timeout is 1 second and the host load average was 272 (`uptime` at 04:51). So the "hook copy always arrives" assumption does not hold under load. This does not change the proposed rule (Explore and Plan keep the hook copy), but it means the hook is the only, and fragile, source for them.
2. The same load made 3 of 4 early pytest runs hit my 5-second per-test limit (timeouts, not logic errors); I raised the limit to 60 s and the final runs were clean. Earlier failed runs are kept: `raw/pytest-new.txt`, `raw/pytest-new-rerun*.txt`.
3. `--settings` hooks are added to the user's existing hooks, so the real policy hook also fired and its counter files under `~/.claude/state/bg-agents/` were updated by my live session. No config file was edited.
4. `claude -p` printed `unrecognized_model` for the gateway name `claude-gw-tier1b[1m]` as the session's own model label, but all billed requests in the transcripts show `claude-sonnet-5-5`.
5. `uv run` created a `.venv` in the worktree root (ignored by git; `git status` shows only my scratch folder as new).
6. The docs page was read only to character 100,000 of 293,608; the fields above are confirmed by the live payload, not by the docs.
7. Not tested: project-level agents in `<cwd>/.claude/agents/`, plugin agents (`plugin:name`), agents started with `--agent`. The proposed script prints the full copy for all of them (no matching file in `~/.claude/agents/`), so they lose nothing, but they also save nothing.

## Recommendation

Adopt the patch (`subagent-start-skip-duplicate-policy.patch`) as the design in the hook pull request: the live payload confirms the key assumption (`general-purpose` arrives as written), the rule fails safe in every doubtful case, and the tests would break if the rule changed. Before shipping, (a) copy the test file into `tests/hooks/` with the existing two tests kept and a pgrep-warning test added, and (b) decide separately whether the 1-second hook timeout should be raised, since Explore and Plan lost the copy entirely under load.
