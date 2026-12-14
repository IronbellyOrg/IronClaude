# Analyze: sc-closeout-protocol entry step (issue #1088)

- Depth: deep
- Scope: `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md`, their `plugins/superclaude/` copies, `docs/designs/sc-closeout.md`, user guides, and the two closeout test files
- Base: `origin/integration` at c7bc579e0 (read with `git grep` and `git show`; codegraph was not used, and nothing was run or edited)

## Findings

### 1. The entry step is one self-contained subcommand, and the probe is the cause of the noise

`settle.sh` `cmd_entry` (about lines 1133-1199) parses `--key`, `--pr`, `--issue-open` and `--match`, then: prints `escalated why=merge_differs` for `--match differs`; checks `mergedAt` (`why=not_merged`, `why=entry_command_failed`); prints `already_final how=issue_open` for `--issue-open`; probes `superclaude orchestrator report-entry --help` and prints `escalated why=surface_absent` (line 1174-1177); otherwise maps the first word of the command output (`moved`, `already_closed`, `no_entry`) or prints `why=entry_command_failed`. It is dispatched by `entry) cmd_entry "$@"` (about line 1334). Nothing else in the script calls it, so deleting the function and its dispatch line is a clean cut. The usage comment at line 17 must go too.

### 2. `cmd_check` is the one place where removing the entry changes behaviour, not only text

`cmd_check` (lines 129-160) loops over `ISSUE ENTRY TASK` and exits 2 with `CHECK_FAIL <item>` when a line is missing. After the change it must loop over `ISSUE TASK`. A caller that still sends an `ENTRY` line is not rejected by the loop (it only reads the lines it looks for), so no compatibility break, but the usage text and the tests must say two lines. It also builds the known `why` list from rows of `refs/settle.md` that start with `| issue |`, `| entry |`, `| task |`, `| all three |` or `| any |` (line 134 in the grep pattern). After the change the `entry` rows must be removed from that table, and `all three` rows must be reworded (the pattern still matches `all three`; renaming it to `both` means the pattern at line 134 and the second pattern in the tests at `tests/skills/test_closeout_protocol.py` lines 3246 and 3743 must change together).

### 3. `--issue-open` and "all three items" are the coupled parts

- `--issue-open` is parsed only by `cmd_entry`, and described in `SKILL.md` step (c), four error-table rows ("the entry gets `--issue-open`"), `refs/result.md` (the two-rules paragraph and the command list), `docs/designs/sc-closeout.md:180` and the tests (`test_entry_with_the_issue_open_runs_no_command`, the matrix cases at about lines 4031 and 4572).
- `--match differs` today gives all three items `escalated why=merge_differs` (SKILL.md error table, design D17 and line 235). It must give two. The `merge_differs` case in the tests that expects an `ENTRY` line (around lines 3299, 3537 and 4675) must go.
- A `--entry-key` that is given without `--dispatch` and with no issue lets the entry and task be reached even when no issue qualifies (SKILL.md error-table row for `E-NO-ISSUE`). With the entry gone, the `--entry-key` clause of that sentence goes; `--dispatch` stays the only reason to reach the task.

### 4. The command layer

`closeout.md` (source and plugin copy) names `--entry-key` at lines 9, 28, 38, 42 and 49. After the change, `--entry-key` is an unknown flag, so the usage-block rule at line 42 already covers it ("an unknown flag"); only the explicit key-character rule must be removed. `tests/commands/test_closeout_command.py` has `OPTION_ROWS` (line 14), the argument-hint equality (line 59) and a key-character usage rule (line 85); all three need updating, and the byte-copy test near line 135 compares every file under the skill folder, so every edit must be made in both trees.

### 5. Files the issue does not list

These name the entry step or `--entry-key` on `integration` and will fail a reader (or a test) if left alone:
- `docs/user-guide/commands.md` (lines 107, 393, 398, 408, 418, 429), `docs/user-guide/flags.md:257`, `docs/user-guide/orchestrator-mode.md` (lines 17, 111, 119, 125).
- `src/superclaude/core/HOW-WE-WORK.md:297` and the byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:297`; the repository rule is to copy it byte for byte after an edit, and routing tests check both.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:216`, `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` (lines 41, 56) and its plugin copy, `CHANGELOG.md:138` (history: probably leave, add a new entry), and `docs/testing/master-51f0c9a1/sysop/E10-coordinator-worker-contract-closeout.md` (a recorded test plan: decide whether to leave as history).
- `tests/worktree_cleanup/test_rules.py` has an `issue-open` case name that is unrelated.
- `src/superclaude/skills/sc-coordinator-protocol/` mentions `superclaude coordinator report-entry`, which is a different verb for a different work report file; out of scope.

### 6. The "Done when" grep needs care

The issue's `git grep -n 'report-entry\|orchestrator report' -- <skill> <command> plugins/superclaude` must find nothing. Two hits survive a plain edit of the listed files: `refs/settle.md:113` (the U1 paragraph) and `PROVENANCE.md`. U1 is a design-doc "unverified item", so removing the whole U1 row and paragraph is the intended result. Also note the grep covers `plugins/superclaude`, so the plugin copy of `HOW-WE-WORK.md` must not be missed.

### 7. Tests

`tests/skills/test_closeout_protocol.py` has about 46 lines that mention the entry: the `FAKE_SUPERCLAUDE` script (about lines 405-418, written for `report-entry`; check whether other tests use the same fake for something else before deleting it), the entry tests (about lines 3259-3300), the full-run tests that build three lines (about lines 3500-3540), the matrix tests (about lines 4031, 4187, 4560-4700) and the text-table checks (3246, 3743, 3933). The added test that the issue needs is the new end-to-end case: a merged PR, a done issue, a found task ends `status: complete` with no `ENTRY` line. #1053's "missing entry test" is moot.

## Risks

- Byte-identical copies: src and plugin trees (command, skill folder, HOW-WE-WORK pair) must change together; the mirror test and the routing parity tests are the guard.
- Table-driven `why` tokens: `settle.sh check` reads tokens from `refs/settle.md`, so deleting entry rows without updating the grep pattern and tests silently shrinks the known list.
- Conflict with #1053 on `docs/designs/sc-closeout.md` section 5.3: it is the section being deleted, so #1053's edit of it is moot, but the other parts of #1053 (not_merged sentences) stay.
- The `.claude/` copies are sync-dev output: edit `src/superclaude/` and `plugins/superclaude/`, run `make sync-dev`, never stage `.claude/`.

## Suggested checks for the change

- `git grep -n -i 'report-entry\|orchestrator report\|--entry-key\|--issue-open\|work report entry' -- src plugins docs/user-guide docs/designs tests` returns only intended history.
- `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py` and the routing parity tests pass.
- `make verify-sync` passes.
