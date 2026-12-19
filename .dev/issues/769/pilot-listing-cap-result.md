# Pilot result: pilot-listing-cap (issue 769)

Run 2026-11-25 by the pilot worker. Claude Code 2.1.332. Every run used `--model sonnet`; every transcript records the served model `claude-sonnet-5-5` (the gateway name is `claude-gw-tier1b[1m]`, which is `ANTHROPIC_DEFAULT_SONNET_MODEL`). No Opus anywhere. All sessions ran with working folder `/home/coder/workspaces/IronClaude` (the main checkout, because the 46 BMad skills live in its `.claude/skills`; this worktree has none). Nothing in that checkout or in `~/.claude` was edited. Scratch folder: `/home/coder/workspaces/worktrees/IronClaude/pilot-listing-cap/.dev/eval-workspaces/769-pilot-listing-cap/`.

## Outcome

| Criterion | Result |
|---|---|
| 1a. `skillListingBudgetFraction: 0.006` shrinks the listing block to 17,000-19,000 characters | PASS: 30,153 -> 18,155 characters (60.2 percent of baseline) |
| 1b. Every skill and command name still listed | PASS: 0 names lost (200 of 200 entries). `ccsession-tag` is not listed in the baseline either (it is `disable-model-invocation`) |
| 1c. 20 most-called entries still carry descriptions | PASS: 20 of 20 |
| 1d. `/sc:brainstorm` loads its protocol | PASS: the Skill call succeeded and the 25.8k-character protocol entered the conversation (25,781 characters capped vs 25,837 baseline) |
| 1e. One command-to-command Skill call works | PARTIAL: command -> protocol skill (`sc:brainstorm` -> `sc:brainstorm-protocol`) worked under the cap. A command calling another command was NOT tested |
| 1f. Start-up tokens fall by about 4,000 | PASS: -3,713 input tokens on the first request, the same in two independent pairs |
| 1g. Repeat with a corrected fraction / `SLASH_COMMAND_TOOL_CHAR_BUDGET` | NOT RUN: not needed, first try was in range |
| 2a. `skillOverrides` "name-only" accepted for the 46 exact `bmad-*` names | PASS (accepted, names stay listed) but it saves nothing, see below |
| 2b. Globs (`"bmad-*"`) supported | FAIL: no effect (literal names only) |
| 2c. Listing shrinks | FAIL: 30,153 -> 30,152 characters (no change) |
| 3. `user-invocable-only` lets the model call the skill by exact name | FAIL (it blocks the call), exact error below |
| Combined cap + name-only | Same as cap alone: 18,155 characters, -3,713 tokens |

## Evidence

Measured from the first request stored in each transcript (`measure.py`, sizes, names and counts only). First-turn input tokens = new + cache-written + cache-read.

| Run | Session id | Block characters | Entries | With description | First-request input tokens |
|---|---|---|---|---|---|
| baseline 1 | 36fd58d3-d32a-4b47-bdc7-fcf763a1fc5a | 30,153 | 200 | 83 | 100,471 |
| baseline 2 | 1abea346-073f-4833-a06a-344b6287b326 | 30,153 | 200 | 83 | 100,471 |
| cap 0.006 | bc6ceae6-a01c-4bfe-bc1a-cc51a77f3d2b | 18,155 | 200 | 35 | 96,758 (-3,713) |
| name-only, 2 names | 14ba9ea9-3ada-4266-80d3-44e58038ace1 | 30,153 | 200 | 83 | 100,471 (those 2 had no description already) |
| name-only, 46 names | 382d9e3a-c0b4-441c-bfd4-fe4ac2a37aea | 30,152 | 200 | 80 | 93,315 (cold cache, see Surprises) |
| name-only, glob `bmad-*` | 74b54307-e6b9-469c-a337-bfe38f592f77 | 30,153 | 200 | 83 | 93,274 |
| cap + name-only 46 | db4910a3-305c-4c39-9f29-47ee1bb5044a | 18,155 | 200 | 35 | 89,561 (-3,713 vs the glob run, which is the same as baseline for the listing) |

Transcripts: `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/<session id>.jsonl`. Per-run measurement files: `.../out/<session id>.measure.json`. Raw outputs: `.../raw/`.

- Baseline block 30,153 characters matches the FINAL.md figure (about 30,025). The cap landed at 60.2 percent, so the "corrected fraction" step was not needed.
- Under the cap, the 35 entries that keep a description are mostly the most-called ones (`top20-cap006.txt`: all 20 of the 20 most-called keep theirs). Entries that lose their description include `sc:recommend`, `sc:task`, `task`, `task-builder`, `tech-research`, `sc-task-protocol`, `sc-sweep-protocol`, `sc-closeout-protocol`, `sc:closeout`, `sc:sweep`, `sc:graph`, `sc:impact`, all `sc:spec-panel-*` variants, `operational-guide`, and the plugin skills `ponytail:*` and `typesafe:typesafe-ai`. Names stay. `sc:recommend` lost its description although its twin `sc-recommend` kept one.
- Name-only on BMad: in the baseline, only 10 of the 47 BMad entries (46 `bmad-*` plus `setup-bmad`) carried a description (36 already had none). Name-only removed those 10 (only `setup-bmad` still has one) but the harness spent the freed room on 7 other entries (`computer-use`, `prd`, `sc-fix-audit`, `sc-init-lite-protocol`, `sc:agent`, `sc:cleanup-audit`, `sc:spawn`), so the block is the same size. At the default budget the listing is a fixed budget, not a sum of what is wanted: shrinking one entry just lets another grow. Under the cap, name-only changes nothing at all (identical to cap alone).
- `user-invocable-only` and `off`, same harmless skill `confidence-check` (loads text only):
  - no override: Skill call OK ("Launching skill: confidence-check"), session dcac0f24-932e-4561-b880-68cdfa4ed0d9
  - `name-only`: Skill call OK, session bad2f70c-f14d-497a-af81-475061175583
  - `user-invocable-only`: Skill call FAILED, session e55d2a18-ae1f-432d-a412-0c612020014f. Exact error: `Skill confidence-check is disabled for model invocation in skillOverrides settings`. The skill is also removed from the listing (199 entries, `confidence-check` absent).
  - `off`: same failure, session 51ac249b-4029-4086-ba5c-f9e92a6d5638.
  - Command -> skill: with `sc-brainstorm-protocol` set to `user-invocable-only` (and again to `off`), `/sc:brainstorm` ran, but its Skill call to `sc:brainstorm-protocol` failed with the same error (transcripts `raw/brainstorm-user-invocable-only.jsonl`, `raw/brainstorm-off.jsonl`). So another skill or command cannot call it either, and the command cannot load its own protocol.
  - So, answer to the owner: there is no lazy "callable by name but not listed" mode. `user-invocable-only` hides the skill AND blocks the model's call by exact name. Only `name-only` keeps both, and it does not shrink the listing meaningfully.

## Commands

All in `/home/coder/workspaces/worktrees/IronClaude/pilot-listing-cap/.dev/eval-workspaces/769-pilot-listing-cap/` (run from `/home/coder/workspaces/IronClaude`):

```
claude -p "Reply with the single word OK. Do not use any tool." --model sonnet --output-format json [--settings '<json>']
claude -p '/sc:brainstorm "pilot test topic" --dry-run' --model sonnet --tools Skill --allowedTools Skill --max-turns 3 --output-format stream-json --verbose [--settings '<json>']
claude -p "Call the Skill tool exactly once with skill set to 'confidence-check' ..." --model sonnet --tools Skill --allowedTools Skill --max-turns 3 --output-format stream-json --verbose --settings '{"skillOverrides":{"confidence-check":"user-invocable-only"}}'
```

Settings used: `{"skillListingBudgetFraction":0.006}`; `settings-names46.json` (46 exact `bmad-*` names set to `name-only`, list in `bmad46.txt`); `settings-glob.json` (`{"skillOverrides":{"bmad-*":"name-only"}}`); `settings-names46-cap.json` (46 names plus the cap). Measurement: `uv run python ../measure.py <session id>` and `uv run python ../top20.py <baseline measure> <variant measure>`. Helper filters: `skillcalls.jq`, `results.jq`.

## Surprises

- `--model sonnet` works and the transcript shows `claude-sonnet-5-5`. `claude -p` works.
- In print mode a Skill call without `--allowedTools Skill` is refused with a permission message; my first brainstorm run failed for that reason and is not counted (`raw/brainstorm-cap006.jsonl`). Reruns used `--allowedTools Skill`.
- Absolute start-up tokens drift between runs (100,471 early, about 93,300 later with the same listing). The codegraph MCP server disconnected between those runs (Claude Code announced it), which would remove its instructions; this cause is UNVERIFIED. Compare only adjacent pairs: the cap saves exactly 3,713 tokens in both pairs (96,758 vs 100,471, and 89,561 vs 93,274). Cache state also moves tokens between "written" and "read" but not the total. Runs with `--tools Skill` have fewer tool definitions and are not comparable.
- The baseline already shows only 83 of 200 entries with a description, so the "cost" the cap removes is mainly descriptions of the mid-used entries (48 fewer described entries).
- The brainstorm runs also made four failing codegraph MCP calls (server was disconnected); they are unrelated to the listing.

## Recommendation

1. Ship the cap `"skillListingBudgetFraction": 0.006`: the pilot passes on a Sonnet-served session (block 60.2 percent of baseline, no names lost, top 20 keep descriptions, -3,713 tokens). Before the installer writes it, add the one untested item: a command calling another command through the Skill tool under the cap (not run here).
2. Drop the BMad `name-only` step: it saves nothing at the default budget (the freed room goes to other entries) and nothing under the cap, and globs are not supported so 46 exact names would have to be maintained. Plugin skills are unaffected, as the docs say.
3. Tell the owner: there is no lazy-load-by-name mode. `user-invocable-only` and `off` both block the model's exact-name call, including a command calling its own protocol skill. Skill bodies are already lazy; only the listing costs tokens, and the cap is the lever.
