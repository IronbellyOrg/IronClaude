## Summary for the reviewer

This change adds the layout (the skeleton) of the coordinator: the long-running session of one project that plans work, starts one worker per task and reads each worker's report. It builds the files, the tables that tie them together and the tests that keep them tied. It builds no wave logic except wave 0 (loading Orca's own guide), which issue 785 had already merged and which is joined in here. Item C1 of issue 716, issue 782.

## What was built, file by file

| File | What it is |
|---|---|
| `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` | The skill. A file table (14 rows), a Wave 0 step with the loader command, a wave table (waves 0 to 9: name, ref, commands, template, ending check), stub-first rules, an error table (4 stop codes, all `E-COORD-`), Will Do and Will Not Do lists. It has no Activation section. |
| `refs/orca-guide.md` | Wave 0 body from issue 785: exit codes of the loader, the refusal rule, the precedence rule. Renamed from 785's `wave-0-load-guide.md` to the name the wave table uses. |
| `refs/wake.md`, `start-worker.md`, `plan-approval.md`, `chain.md`, `watch.md`, `pull-request.md`, `merge-gate.md`, `closeout.md`, `return-contract.md` | Waves 1 to 9. Each is an 8 line scaffold that says so, names the issue that owns the body, and says which commands are planned. Commands that do not exist yet are marked "not built". |
| `scripts/load-guide.sh` | From issue 785, unchanged. Prints Orca's orchestration guide to standard output only. |
| `templates/entry.md`, `escalation.md`, `handoff.md` | Stubs for the three output files. First line `Status: incomplete`, every section header present, each followed by `<!-- fill -->`, last line says to flip the first line to `Status: complete`. |
| `src/superclaude/commands/coordinator.md` | The command `/sc:coordinator`. Triggers, usage (no flags), outputs, boundaries, an Activation section that loads the skill, then the usage stop. |
| `src/superclaude/core/WORKER-CONTRACT.md` | `/sc:coordinator` added to the never-as-worker list. |
| `src/superclaude/core/HOW-WE-WORK.md` and the plugin copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` | One routing table row. The plugin copy is byte identical. |
| `tests/skills/test_coordinator_protocol.py` (19 tests), `tests/commands/test_coordinator_command.py` (11) | New. See validation below. |
| `tests/skills/test_coordinator_startup_contract.py` (14), `test_primitive_dual_surface_lookup.py` (4), `test_worker_contract.py`, `tests/core/test_how_we_work_routing_table.py`, `tests/recommend/test_routing_refresh.py` | Edited so they match the new layout and name the new command. |

## Flow

How a session uses the skill (new in this change):

```mermaid
flowchart TD
    A["Person or script types /sc:coordinator"] --> B["Command Activation loads the skill first"]
    B --> C["Wave 0: run the installed loader"]
    C -->|exit 0| D["Guide text kept in context only"]
    C -->|exit 3 or 4| X["Stop: E-COORD-NO-GUIDE, no worker started"]
    D --> E["Waves 1 to 9, one at a time"]
    E --> F["Read that wave's ref only now"]
    F --> G{"Wave writes a file?"}
    G -->|yes: 5, 8, 9| H["Copy template as a stub, Status: incomplete, fill section by section, flip to complete last"]
    G -->|no| I["Run the wave's commands, check its ending rule"]
    H --> I
    I --> E
```

Before and after of the skill itself:

```mermaid
flowchart LR
    subgraph Before["Before: integration after issue 785"]
        B1["SKILL.md: Wave 0 and Wave 1 as headings"] --> B2["refs/wave-0-load-guide.md"]
        B1 --> B3["scripts/load-guide.sh"]
    end
    subgraph After["After: this change"]
        A1["SKILL.md: file table, Wave 0 step, wave table 0 to 9, error table"] --> A2["refs/orca-guide.md (wave 0, built)"]
        A1 --> A3["scripts/load-guide.sh"]
        A1 --> A4["9 scaffold refs"]
        A1 --> A5["3 stub-first templates"]
    end
```

## Approach and why

- **Layout first, bodies later.** Each later item fills one wave and cannot change the layout, so ten items can land in parallel without touching each other's files. The alternative, one big skill written by one item, would be a single large review and would block on the slowest piece.
- **A wave table, not ten headings.** Each row names its ref, its commands, its template and its ending check, so a test can compare the table with the folder in both directions. Only wave 0 has its own heading, because it must run before anything else.
- **Refs read one at a time.** The session reads a wave's ref only when it reaches that wave, so a long run does not carry nine waves of text. The Activation section is in the command file, not the skill, so the skill loads before any output.
- **Stub-first output files.** A kill leaves a readable file whose first line says it is incomplete, and a re-run finishes the same file instead of starting a second one.
- **Join with issue 785 by renaming, not duplicating.** 785 said its file name and code were provisional until this layout landed. Its content is kept as it was; only the file name, the heading style and its startup test changed.

## How it fits the framework

- **Relies on:** the Skill tool (command Activation, repo rule that a `/sc:` command loads its skill first), `~/.claude/WORKER-CONTRACT.md` (the Run rule, WC-8, WC-13 are cited by the Wave 0 ref), Orca's own guide through the installed loader, and the dual-surface path rule (installed copy first, project `.claude/` copy second).
- **Touches:** the never-as-worker list, the HOW-WE-WORK routing table and its plugin copy, and the routing tests.
- **Hooks:** none are added or changed. The loader command itself is untested against the launch-level guard for a standing coordinator (open check carried over from 785).
- **Compatibility:** existing commands and skills behave as before. The new command takes no flags; any argument prints the usage block and stops. No installed file refers to a `src/superclaude/` path.

## Implications and risks

- **Users:** `/sc:coordinator` loads, runs wave 0 and then reaches scaffolds. It plans and starts nothing yet, so a person who runs it today gets the guide load and the layout, not a working coordinator.
- **Other workers:** the command and the skill are on the never-as-worker list; a worker that tries to run them is refused by the existing contract rules.
- **Wave 0 allowed tools:** the skill allows `Read, Write, Edit, Bash` as a whole. 785 had allowed only the loader command through Bash. This is wider, and a later item may narrow it.
- **Naming:** `E-COORD-NO-GUIDE` and the file names are provisional until the stop-code issue (783) names the final set; the error table and its test make a rename a one-place change.

## How it was checked

- **Plan review:** `/sc:reflect` before coding found 3 Medium problems in the plan; one surgical revision fixed them and the re-review passed.
- **Per task:** all 9 tasks passed their own fresh-reviewer check against their acceptance criteria.
- **Final review:** the first final review failed on one false claim (a command marked "built" that is not). I corrected three ref lines by hand and ran a second final review, which passed. This departs from the protocol's rule not to reopen finished tasks.
- **Tests added or changed:** 19 + 11 new tests plus negative cases that break one thing in a copy and expect the check to fail. After the merge with integration the six folders skills, commands, core, recommend, agents and issue_pipeline give 6455 passed, 4 skipped, 2 xfailed.
- **Other gates:** `make lint` passes, `make verify-sync` reports all in sync, and all 6 CI checks pass on the head.
- **Pull request review:** round 1 had 3 Augment findings. Two Medium findings were verified and fixed in `5e4d5aac8` (the skill must load before the usage stop; the Triggers text must allow a script-started session) and their threads are replied to and resolved. Codex re-reviewed the merged head and found nothing.

## Not done or unverified

- Waves 1 to 9 have no body, and the `superclaude coordinator` verbs do not exist yet.
- The command has no flags.
- The kill-and-restart behaviour of the stub-first files is checked only as text, not by a live run.
- Whether the launch-level guard accepts the guide command for a standing coordinator is unverified (needs one live run).
- One Low Augment finding is open and was not fixed: the developer guide's never-as-worker list (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, near line 982) does not name `/sc:coordinator`.
- Augment gave no result on the final merged head within 10 minutes, so its review of that head is unconfirmed.
- Plan-review Medium follow-ups, user guide and changelog entries are kept in `.dev/reflect/pre-issueSummary-20261203081345/REPORT.md`.
- One test in a wider run (`tests/skills/test_api_error_recovery_run.py`) failed once and passed alone; it is unrelated.
- Nothing is merged by this session.

Refs #782

🤖 Generated with [Claude Code](https://claude.com/claude-code)
