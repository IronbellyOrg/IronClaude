ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: The repaired proof (finding C-002, leftover files) shows that the registration stores the text `${NAME}` and not the key when the installer runs the add command.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: plan:43-45 registers before the variable is exported, but the installer adds with it set (plan:148, plan:151); plan:49 ignores the stored text noted at plan:44, so a Claude Code that fills in the value at add time and stores the key can still end `proof: succeeded`. This is a missed Blocking defect (it changes the success rule, and the key could be stored in plain text). Change: export the made-up value before both `claude mcp add` commands, and add to plan:49 "and the stored value of `proof-a` is exactly `${SC_PROOF_VALUE}`".

ID: INV-002
CATEGORY: sufficiency_challenge
ASSUMPTION: The new test for the "stored key was replaced" message (findings C-003 and C-004) tells the definite sentence apart from the "if the older registration held a typed key" sentence.
STATUS: UNADDRESSED
SEVERITY: HIGH
EVIDENCE: The corrected plan:152 text's fallback sentence contains the asserted words "the stored key was replaced by a reference to", so a build that prints the hedged sentence for a known typed key passes both test cases and breaks source:68. Change: the typed-key case also asserts that the output does not hold "if the older registration held".

ID: INV-003
CATEGORY: collection_boundaries
ASSUMPTION: An older entry in project or local settings, or one that cannot be read, gets the hedged sentence.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: Neither case of the new test reaches the "unknown" answer, so a build that prints the definite sentence for a project entry (the false message of finding C-004) still passes; tests/cli/test_install_mcp_tavily.py:321-344 reaches that path but checks no message. Change: add a third case where `claude mcp get` reports `Scope: Project config` and the output must hold "if the older registration held a typed key".

ID: INV-004
CATEGORY: sufficiency_challenge
ASSUMPTION: Recording the second add's "exit code and error text" (finding C-009, stored form of the gateway entry) is enough to check the "already exists" match.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: src/superclaude/cli/install_mcp.py:470 looks only at the error stream; if the real program prints "already exists" on standard output and the log merges both streams, Task 2's fake puts it on the error stream, the tests pass and every real rerun reports failure. Change: record which stream carried the text, and have plan:72 read that stream.

ID: INV-005
CATEGORY: interaction_effects
ASSUMPTION: Task 1 always ends with a stored `proof-sse` entry whenever its first line is `succeeded` or `failed`.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The addition to plan:52 requires the entry, while the addition to plan:72 allows "no stored entry"; if the add is refused, or the proof stops as `failed` before this last step, plan:52 cannot be met. Change at plan:52: "holds the stored `proof-sse` entry or says why none was stored, and the second add's exit code and error text when it ran".

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: A variable that is set but empty counts as not ready.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: plan:148 says "set and not empty", but no case in plan:135-142 or the new test sets an empty value, so a build that only checks that the name exists passes and would remove a working entry and register a reference to nothing. Change: run `test_unset_variable_keeps_the_existing_server` (plan:136) with the variable unset and with it set to an empty string.

ID: INV-007
CATEGORY: state_variables
ASSUMPTION: Older entries never carry a key in their command or arguments, so the "old to new" line cannot print one.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: src/superclaude/cli/install_mcp.py:1184-1187 prints the old command and all its arguments (built at :614-621), so a hand-made entry with a key in an argument reaches the output; this is today's behaviour, not opened by a repair, but the plan and the consensus check stored variables only. Change: at plan:151, for keyed servers print the server name and new command only.

ID: INV-008
CATEGORY: interaction_effects
ASSUMPTION: The folder-wide test run (finding C-006) now has a result that someone must produce and report.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: The addition after plan:182 is met by a file that only says the log has not arrived, and the agreed text does not add `t6-acceptance.md` to the pull request list at plan:31, so source:128 can stay unproven without anyone seeing it. Change: name the file in plan:31 and have the pull request say "not run" when there is no log.

ID: INV-009
CATEGORY: collection_boundaries
ASSUMPTION: Every stored value that is not empty and not exactly `${NAME}` is a typed key, and `env` is always an object.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: A value such as `${OTHER}` or `${NAME:-x}` would be reported as a replaced typed key, and an `env` that is not an object would raise before the removal (src/superclaude/cli/install_mcp.py:757 checks only the entry; :1442 does not catch that error). Change at plan:152: a value starting with `${` is not a typed key; a non-object `env` is "unknown".

ID: INV-010
CATEGORY: guard_conditions
ASSUMPTION: The readiness check runs before both the removal and the dry-run return of an older entry.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: plan:148 states the order; plan:136 catches a check placed after the removal, and the repaired plan:140 ("is not set" in both cases) catches one placed after the dry-run return at src/superclaude/cli/install_mcp.py:1188-1193.

ID: INV-011
CATEGORY: sufficiency_challenge
ASSUMPTION: Searching only `src/` (finding C-001, the old prompting function) lets no wrong build through.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: plan:137 checks the attribute is gone and makes `click.prompt` and `click.confirm` fail; a leftover test fake raises because `monkeypatch.setattr` on a missing attribute errors (tests/cli/test_install_mcp_cli.py:153, :268; tests/cli/test_install_mcp_tavily.py:73, :193); today `src/` names it only at install_mcp.py:685 and :1231, so a correct build can pass.

ID: INV-012
CATEGORY: state_variables
ASSUMPTION: No file or setting left from one step can satisfy a later check, in the proof or in the tests.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The C-002 repair deletes `proof-a` and `proof-b` before each run and plan:40 makes a new scratch folder; plan:26 and the new Tavily fixture give each test its own settings folder, and a missing folder reads as empty (install_mcp.py:731-732). The only gap in the proof is INV-001.

ID: INV-013
CATEGORY: interaction_effects
ASSUMPTION: The Tavily test fixture and the unused-import note work both when the key change is built and when it is not.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The fixture sits in Task 5 (plan:161), so with a failed or unrun proof it is not added and `pytest` is left unused after Task 6; the wording "remove `os` and `pytest` when nothing else uses them" at plan:177 covers both paths, but only if that note is actually applied.

ID: INV-014
CATEGORY: count_divergence
ASSUMPTION: The counts in the repaired plan agree with each other.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: Eight tests at plan:135-142 plus one is nine; plan:64-70 is seven gateway tests, six failing with seven cases (plan:75); 15 call sites become 14 when Task 3 drops install_mcp.py:554; three tests are changed on purpose (plan:158-160). INV-003 adds a case, not a test, so nine holds.

## Checked with no finding

- No agreed repair needs a new command on the shared machine outside the plan's rules: the extra proof commands fall under the question at plan:23, and the folder-wide run already goes to the coordinator (plan:28).
- No agreed repair puts a real key into a command, log line, test fixture or record. All values are made up.
- The expected exit codes 127 (program missing) and 126 (program cannot start) match how Python starts programs on Linux without a shell. Windows was not examined beyond the existing note.
- By test name, the only test with "live" that the plan's folder-wide selection is meant to remove is the Tavily one. I searched names only and did not collect tests.

Short names used above:
- "plan": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md`
- "source": `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/source.md`
- Code and tests are under `/home/coder/workspaces/worktrees/IronClaude/issue-1766/`.

Not checked: I ran nothing, and did not observe how the real Claude Code program stores, fills in or reports registrations.
