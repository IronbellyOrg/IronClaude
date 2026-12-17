# Draft notes

Leave a list empty (write "None") when there is nothing to report. "None" is the empty marker, never an item, and `- None` under both headings is the same state as empty notes. Items under New material cause no question: they are kept in the issue body and printed in the final output. One or more supported items under Contradictions cause exactly one question to the user.

## New material

<!-- Facts added to the issue body that the description did not contain, one per line, each with its source (path:line or command). List an assumption as `Assumption: <text>`. -->

- Wake handling logs each message before acknowledgment, forwards or answers questions, and sweeps on wake or timeout; source: `src/superclaude/core/WORKER-CONTRACT.md:106-117`.
- Sweep collects read-only observations and publishes a report and JSON; its separate Run ledger tracks Runs; sources: `src/superclaude/cli/sweep/probes.py:1-7`, `src/superclaude/cli/sweep/commands.py:241-291`, `src/superclaude/cli/sweep/ledger.py:1-4`.
- Pipeline state and approval components are relevant to inspect, without selecting their location for this ledger; source: `src/superclaude/cli/issue_pipeline/stage_predicates.py:82-103` and task-provided state path.
- Existing output style requires DONE/NEXT except for a narrowly defined sweep summary; source: `src/superclaude/output-styles/pragmatic.md:22-26`.
- Codegraph MCP and Auggie were unavailable; quick pass used Glob, Grep and Read, and guarded CLI status showed a fresh index at the stated time; source: tool availability and `codegraph status`.
- Possible related issues #590, #755 and #534; source: `scout.md:57-61,76`.
- Medium priority follows the planned feature trigger; source: `~/.claude/skills/sc-issue-protocol/refs/create.md:73-80`.
- Ordered planning, implementation and review commands, target repo and base, plus the regression gate, come from the task instructions.
- Tests cover duplicate observations, distinct asks, restart, authorized and ambiguous answers, source integrations, history and automated-event rejection; source: acceptance criteria and `tests/commands/test_sweep_command.py`.
- Preserve sweep inspection and report behavior unless the approved design explicitly changes it; source: `src/superclaude/cli/sweep/commands.py:245-291`.
- Assumption: the precise ledger implementation and integration boundaries will be chosen during the design rather than presupposing an existing state format.
- Assumption: use controlled fixtures for automated coverage of dashboard responses if the live dashboard integration is not yet available.

## Contradictions

<!-- Only a supported contradiction of the user's own description, instruction or flag, including category, the user's own words and conflicting evidence. -->

None
