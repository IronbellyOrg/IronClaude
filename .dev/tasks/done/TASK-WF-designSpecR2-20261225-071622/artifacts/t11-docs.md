# Task 11: documents read and what changed

Eight documents were read. Three were changed. No dated record (`docs/testing/v*`, `docs/testing/master-*`, `docs/reference/complexity-consumer-inventory.md`, `docs/releases/`) was touched.

## Changed

1. `docs/user-guide/commands.md`
   - Line 73 (table row): "Auggie code review of PRs and diffs" became "Grounded code review of PRs, diffs and snapshots".
   - Line 179 (heading): "Auggie-Powered Code Review" became "Grounded Code Review", the heading of the command file.
   - Line 181: "using Auggie's indexed codebase context" became "The session's own model reads the change, and code search gives background about pushed code."
   - Line 186 (syntax): now the `argument-hint` of `src/superclaude/commands/auggie-review.md` (`--force` and `--revagent` added; there never was a model option on this line).
   - Line 189: "**MCP servers:** codegraph" became "**MCP servers:** litellm, codegraph", the `mcp-servers` line of the command file.
2. `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`
   - Lines 1218-1219 (quoted rows of the Error Handling table of the skill): the row for the missing program and the row "Auggie chunk fails after retry" were replaced by two rows that exist in the skill today: the `gh` unauthed row and the `A pass fails` row, word for word.
3. `docs/testing/release/G03-review-reflect.md`
   - Line 388: the sentence "If the session says `auggie` is missing from `PATH`, write that in the Result: the stop for a missing target comes first." was removed. The new command never looks for the program, so that stop cannot happen.

## Read, not changed

4. `docs/user-guide/agents.md`: the only sentence that names the agent is line 636 (codegraph lookups for four agents). The new command does not make it false. It is listed below because it is about the agent's tools.
5. `docs/user-guide/codegraph.md`: line 124 says the command and the agent ask codegraph first and fall back to Grep and Read. Still true for the command (skill Wave 1 step 8, the readiness check, and Wave 3, the lookups). Line 126 says the command calls `/sc:impact` for context only; still true (skill Wave 1 step 9). No change.
6. `docs/reference/model-aliases.md`: lines 47 and 58 record the owner pin of the agent at `opus`. The pin is unchanged. No change.
7. `docs/developer-guide/agent-dispositions.md`: line 24 calls the agent the "Claude-side reviewer for /sc:auggie-review --depth deep" and lists its callers and tests. The command still starts it only at `--depth deep`. No change.
8. `docs/developer-guide/plugin-mirror.md`: line 24 does not describe the program, its model option or the agent's tools. No change.

## Waiting for the agent task

No entry is waiting. Task 15 finished every entry after the agent file was replaced; they are listed under the next heading.

## Done by Task 15

The `tools` line of `src/superclaude/agents/auggie-reviewer.md` (line 5), quoted:

    tools: [Read, Grep, Glob, mcp__litellm__augment_code-augment_code_search, mcp__codegraph__codegraph_search, mcp__codegraph__codegraph_node, mcp__codegraph__codegraph_callers]

The sentence at `docs/testing/release/G03-review-reflect.md` line 424, quoted:

    This agent lists `Read`, `Grep`, `Glob`, `mcp__litellm__augment_code-augment_code_search`, `mcp__codegraph__codegraph_search`, `mcp__codegraph__codegraph_node` and `mcp__codegraph__codegraph_callers`, and no shell, so it cannot run a command; a call to a tool outside that list is written in the Result. The agent reads a pull request only from numbered copies named in a manifest; this probe is a local read, so it reads `notes.txt` in place.

Read side by side: the sentence names the seven tools of the `tools` line, in the same order, and no shell.

| File | Line | Result | New wording, or why it stays |
|---|---|---|---|
| `docs/testing/release/G03-review-reflect.md` | 424 | rewritten | See the quote above. The old sentence said the agent lists `Bash`. The last sentence gives the agent's reading rule (numbered copies for a pull request; a local read in place). |
| `docs/testing/release/G03-review-reflect.md` | 415 | changed | `cut -c1-120` became `cut -c1-240`: the new `tools` line is 174 characters long and 120 would cut it. |
| `docs/testing/release/G03-review-reflect.md` | 412 | stays | "record the pinned model and tools" is still what the step does. |
| `docs/testing/release/G03-review-reflect.md` | 70 | stays | The file still exists under the same name. |
| `docs/testing/release/G03-review-reflect.md` | 419 | stays | The probe reads one local file with Read, which the agent lists; "Run no command." is harmless for an agent with no shell. |
| `docs/testing/release/G03-review-reflect.md` | 422 | stays | "calls only tools from its list" holds for the new list. |
| `docs/user-guide/agents.md` | 636 | stays | The new `tools` line holds the three codegraph tools for symbol and caller lookups, and the agent text falls back to Grep and Read. |
| `docs/user-guide/codegraph.md` | 124 | stays | Same reason: codegraph first, Grep and Read as fallback, per the agent's reading rules. |
| `docs/reference/model-aliases.md` | 47 | stays | `model: opus` is unchanged on line 6 of the agent file. |
| `docs/reference/model-aliases.md` | 58 | stays | The owner pin is unchanged. |
| `docs/developer-guide/agent-dispositions.md` | 24 | stays | The agent is still the reviewer for `--depth deep`; the four callers the row names (`commands/auggie-review.md`, `skills/ccsession-tag/MODEL-TIERS.md`, the review skill and its severity rubric) still name it. |
