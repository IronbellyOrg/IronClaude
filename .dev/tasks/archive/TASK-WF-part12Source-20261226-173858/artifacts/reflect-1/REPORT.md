# Reflect report (mode pre): plan TASK-WF-part12Source-20261226-173858

```yaml
contract_version: 1.9.0
status: success   # the first-tier review finished and the evidence validator ran; the verdict on the plan is FAIL (one blocking finding)
mode: pre
tier_reached: 1
confidence_calibrated: 0.71   # blind calibration of the first-tier card (plain average of the five rubric scores; not capped)
citations_total: 41
citations_revalidated: 41
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread   # the evidence validator re-read the 12 citations of the findings block and the 29 inferred rows, and 27 more citations in the prose
coverage_degraded: parsed-sparse
```

Plan: `.dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/TASK-WF-part12Source-20261226-173858.md`
Source: `.dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md`

## In plain words

Background: This is the first review of the work plan for issue 1766, part 12, before any code is written. The plan makes two safety changes in the setup of MCP servers (helper programs that Claude Code starts), file `src/superclaude/cli/install_mcp.py`: when an older registration is replaced, the line that names it no longer prints a value that could be a key; and the function that asks "is this program installed" starts no program when the name holds an unusual character. A third task adds the missing lines to the changelog.
What each answer does: No answer needed. The verdict is FAIL with one blocking finding. The workflow repairs it on a copy of the plan and has the repaired plan reviewed again, without asking anyone; the three notes are recorded and change nothing.
Risks: The plan's rules hide a key only when a key-like name stands in front of it, or when it is a header value, or the user part or a query value of an address. A key typed as a plain argument with no name would still be printed, which is what the part is meant to stop (finding B1). The repair turns the rules around: a part of the older registration is shown only when the installer's own table holds the same text; two narrow cases stay (a key of at most 20 characters typed in place of the program name or of a package version). Nobody has run a test or the installer; every statement about the code comes from reading it.

## Verdict

FAIL (first-tier review only, because the workflow ran at quick depth and passed `--depth quick`). 1 blocking finding, 0 Medium findings, 3 notes. The first-tier card graded the finding Medium; the blind calibrator wrote "The verdict looks wrong" and that the finding "exposes a secret and misses a required behaviour" (`artifacts/calibrator-reply.md`), and the orchestrating session regraded it to blocking. WARN: without the quick-depth pin this review would have gone to a second tier with several reviewers, for three reasons: the source has no requirement ids the parser recognises (0 parsed, 29 inferred), the plan touches three kinds of file (code, tests, changelog), and the calibrated confidence 0.71 is below the 0.85 floor.

## Coverage

- Parsed requirements: none (the source has no requirement ids), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: 29; the text matcher mapped 24 (`coverage_pct_union` 0.8276). The five unmatched rows (INF-005, INF-024, INF-027, INF-028, INF-029) were read by hand: INF-005 is in the body of Task 1 (plan line 42) and the other four are in the plan's Constraints section (plan lines 20, 23, 24 and 25). No requirement line of the source is dropped. For B1: the source asks for the same wide result as the part text (source line 16), but its list of cases (source line 19) is narrower, and the plan copies that list.
- The source's Task 3 (the changelog lines) is the plan's Task 3. The source's Task 4 (the affected tests pass) has no task of its own; its check is an acceptance bullet of Task 2 (plan line 68), see note N2.

## Findings

### Blocking

- **B1. Blocking (Missing): a key typed as a plain argument, with no key-like name in front of it, is still printed.** The six rules of Task 1 (plan lines 35 to 40) hide a value after a key-like name, a header value, and the user part and query values of an address. A key that someone typed as a plain argument (for example a 40-character token as the last argument of the older command) matches none of the rules and stays on the screen and in saved install output. The part text requires that the two lines "never show a value that could be a key from that registration's command, arguments or headers" (`.dev/issues/1766/sub-issues/12-key-safe-reregister-and-binary-name.md` line 17). Plan line 33 states the same wide goal ("every value that could be a key"), and so does source line 16; the list of rules does not deliver it, because it copies the narrower list of cases of source line 19. Affected action: the print of the "Re-registering" line and of its dry-run form after this part ships. Correcting the text changes the required behaviour of the helper (from "hide what follows a key-like name" to "show only what the installer's own table also holds") and the first acceptance check of Task 1.

### Medium (warning)

None.

### Notes

- **N1. Note: the reused name pattern also refuses a path and a name that starts with a dot, an underscore or a hyphen, and the plan does not say so.** Task 2 reuses the server-name pattern (plan line 58; `src/superclaude/cli/install_mcp.py` line 609), whose first character must be a letter or a digit. The installer itself passes only `npx`, `npm` and the `auggie` binary name (`src/superclaude/cli/install_mcp.py` lines 229, 246 and 578 to 585), so none of the installer's own calls is affected; the plugin check of the recommend command reads the name from a file (plan line 60), and a path there is refused from now on. The docstring that Task 2 updates should say that a path is refused.
- **N2. Note: the source's Task 4 is an acceptance bullet, not a task.** Source lines 51 to 53 ask that the affected tests pass; the plan puts that check in an acceptance bullet of Task 2 (plan line 68). That follows the plan rule that forbids a task that only verifies.
- **N3. Note: the http test needs its own stand-in output for the older entry.** Plan lines 44 and 48 name the `litellm` server together with the existing `keyed` fixture and `install` helper. `litellm` is an http server with headers and no key variable (`src/superclaude/cli/install_mcp.py` lines 111 to 119), and the http branch that builds the printed text is at `src/superclaude/cli/install_mcp.py` lines 1233 to 1244; the existing helper of the test file builds only a stdio entry, so the builder has to write the older http entry by hand. The task leaves that to the builder.

## What each finding calls for

Line numbers below are those of the reviewed plan. Text between `>>>` and `<<<` is the exact text for the plan. Blocking finding ids: B1.

- **B1**:
  - Plan line 33: replace the last sentence "Rules of the helper:" with >>>The helper compares the older registration with the new one (`expected_command`, which comes from the installer's own table) and shows a part of the older registration only when a rule below says that it stays; every other part is printed as `***`, whatever it looks like. Rules of the helper:<<<
  - Replace the six list items at plan lines 35 to 40 with these six list items:
    - >>>- the first word of a stdio command (the program) stays when it equals the first word of the new registration, or when it is made only of letters, digits, `_`, `.` and `-` and is at most 20 characters long;<<<
    - >>>- any other word stays when the new registration holds the same word;<<<
    - >>>- a word stays when it differs from a word of the new registration only in the version after the last `@`, and that version starts with a digit, is made only of letters, digits, `.`, `+` and `-` and is at most 20 characters long (so `npx -y tavily-mcp@0.2.19` stays readable when the new registration holds `tavily-mcp@0.2.22`);<<<
    - >>>- a word that is exactly a reference `${NAME}` or `NAME=${NAME}`, with NAME made only of letters, digits and `_`, stays;<<<
    - >>>- for an http registration the address stays when it equals the address of the new registration, otherwise only its scheme, host and port stay; every header keeps its name, and its value stays only when it equals the value in the new registration or is a `${NAME}` reference, alone or after `Bearer `;<<<
    - >>>- known limit, which the helper's docstring states: a key of at most 20 characters typed in place of the program name, or in place of the version of a package the installer knows, is still shown.<<<
  - Plan line 47: replace "in both the `NAME=value` form and the flag-then-value form; the output of a real run and of a dry run does not contain that value, and both contain the program name and the package with its version of the older entry." with >>>in both the `NAME=value` form and the flag-then-value form, and a second made-up 40-character value as a plain argument with no name in front of it; the older entry holds the package of the installer's table with another version. The output of a real run and of a dry run contains neither made-up value, and both contain the program name and the package with its version of the older entry.<<< The rest of the line stays.
- **N1**: no change to the plan; while building Task 2, the docstring of `check_binary_available` says that a path is refused.
- **N2**: no change.
- **N3**: no change.

## Follow-up outside this plan

- Whether the error text of a failed remove or add call can repeat an older registration's command was not checked; it is outside the two lines this part names.
- An up-to-date registration that holds an old typed key is not rewritten; the source lists that as out of scope (source line 65).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | In `src/superclaude/cli/install_mcp.py`, the "Re-registering" line and the "[DRY RUN] Would re-register" line print the older registration through one small masking helper, so that no value that could be a key from the older registration's command, arguments or headers is printed. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:16 | Task 1 (best Task 1 0.77; constraints 0.46) |
| INF-002 | - The program name and the package with its version (for example `npx -y tavily-mcp@0.2.22`) MUST stay readable. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:18 | Task 1 (best Task 1 1.0; constraints 0.14) |
| INF-003 | - A value after a key-like name MUST be masked: `NAME=value` where NAME contains KEY, TOKEN, SECRET, PASSWORD, PASSWD, AUTH or BEARER in any letter case; the argument that follows a flag with such a name (for example `--api-key value`); a header value (the `name:` stays, the value is masked); and the user part and the query values of an address. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:19 | Task 1 (best Task 1 0.93; constraints 0.27) |
| INF-004 | - A reference of the form `${NAME}` is not a key and MUST stay readable. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:20 | Task 1 (best Task 1 1.0; constraints 0.17) |
| INF-005 | - The new registration text (`expected_command`) comes from the installer's own table and is printed as today. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:21 | none (best Task 1 0.55; constraints 0.18) |
| INF-006 | - The comparison that decides "up to date" keeps using the unmasked text; only the printed text is masked. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:22 | Task 1 (best Task 1 0.91; constraints 0.27) |
| INF-007 | - A new test in `tests/cli/test_mcp_honest_results.py` registers an older stdio entry whose arguments hold a made-up 40-character value after a key-like name; neither a real run nor a dry run prints that value, and both still print the program name and the package with its version. The test MUST fail before the change. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:25 | Task 1 (best Task 1 0.89; constraints 0.42) |
| INF-008 | - The same holds for an older http entry whose header holds a made-up 40-character value: the value is not printed, the address and the header name are. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:26 | Task 1 (best Task 1 1.0; constraints 0.33) |
| INF-009 | - A `${NAME}` reference in an older entry is printed unchanged. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:27 | Task 1 (best Task 1 1.0; constraints 0.0) |
| INF-010 | - Made-up values only; no real key in any test, command line or record. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:28 | Task 1 (best Task 1 0.64; constraints 1.0) |
| INF-011 | `check_binary_available` MUST return False, and start no program, for a name that is not a string or has any character outside letters, digits, `_`, `.` and `-`, in the same way as the server name check of commit 3409b7b73 (reuse that pattern; do not write a second one). | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:32 | Task 2 (best Task 2 0.67; constraints 0.12) |
| INF-012 | - A new test calls `check_binary_available` with `a&b`, `a\|b`, `%X%`, a name with a space, a name with a quote and the empty name; each returns False and the stand-in runner is never called. The test MUST fail before the change. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:35 | Task 2 (best Task 2 0.95; constraints 0.4) |
| INF-013 | - A test shows that every program name the installer itself passes still gets through: `npx`, `npm`, and the `binary` of every `requires_global_binary` entry of `MCP_SERVERS` (today `auggie`). | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:36 | Task 2 (best Task 2 0.79; constraints 0.21) |
| INF-014 | - `grep -n "shell=True" src/superclaude/cli/install_mcp.py` still prints nothing. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:37 | Task 2 (best Task 2 0.92; constraints 0.67) |
| INF-015 | In `CHANGELOG.md`, in the unreleased entry of part 05 (heading "### Changed: the MCP installer reports the gateway and installed servers honestly, ... (issue 1766, part 05)"), add the lines that entry lacks: | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:41 | Task 3 (best Task 3 0.95; constraints 0.25) |
| INF-016 | - on Windows the hint for a missing variable names the `cmd.exe` and PowerShell forms, not `export`; | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:43 | Task 3 (best Task 3 1.0; constraints 0.1) |
| INF-017 | - a server name with any character outside letters, digits, `_`, `.` and `-` is never put into a command and counts as not registered; | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:44 | Task 3 (best Task 3 1.0; constraints 0.31) |
| INF-018 | - a dry run with the variable unset reports only what a real run would do; | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:45 | Task 3 (best Task 3 0.88; constraints 0.38) |
| INF-019 | - (part 12) the re-register line no longer prints a value that could be a key from the older registration; | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:46 | Task 3 (best Task 3 0.82; constraints 0.45) |
| INF-020 | - (part 12) a program name with any character outside letters, digits, `_`, `.` and `-` is not run and counts as not available. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:47 | Task 3 (best Task 3 1.0; constraints 0.38) |
| INF-021 | AC: the five lines are in that entry; no other entry changes. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:49 | Task 3 (best Task 3 0.83; constraints 0.0) |
| INF-022 | AC: `uv run pytest tests/cli -k "mcp or gateway or codegraph" -q` passes, run with a temporary HOME; `make lint` and `make verify-sync` pass. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:53 | Task 2 (best Task 2 0.95; constraints 0.37) |
| INF-023 | - Tests fail first: each new test is written and seen failing before the code change. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:57 | Task 2 (best Task 2 0.92; constraints 1.0) |
| INF-024 | - Every test fakes every outside program (the stand-in `_run_command`); nothing is installed on this machine; `superclaude install`, `update`, `install --list`, `doctor` and `superclaude mcp` are never run by hand; never the real home folder. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:58 | none (best Task 1 0.55; constraints 1.0) |
| INF-025 | - No key or token value in any command line, log line, test fixture or record; made-up values only. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:59 | Task 1 (best Task 1 0.64; constraints 1.0) |
| INF-026 | - No `shell=True`. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:60 | Task 2 (best Task 2 1.0; constraints 1.0) |
| INF-027 | - The full test run is not part of this plan: it is run only after the coordinator says so. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:61 | none (best Task 1 0.44; constraints 0.78) |
| INF-028 | The hint that says where to get a key; the two old test documents under `docs/testing/`; the repeated gateway health address; rewriting an up-to-date registration that holds an old typed key; a change to `_run_command`; a change to `src/superclaude/cli/recommend/plugin_eval.py` (it is covered by the check inside `check_binary_available`). | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:65 | none (best Task 1 0.45; constraints 0.88) |
| INF-029 | No new option, no new file under `src/`, no GitHub issue, no merge. | .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md:69 | none (best Task 1 0.43; constraints 1.0) |

## Grounding notes

- This review ran at the first tier only: one reviewer (the session that wrote the plan, model `claude-fable-5-2`), then a blind calibration and the evidence validator. The quick-depth pin of the workflow overrode the rules that would have asked for a second tier with several reviewers (see the WARN under Verdict).
- The blind calibrator ran on the sonnet alias (session record `claude-sonnet-5-6`), not on the opus alias: the owner's word of 2026-12-25, as the coordinator quoted it, is "Opus 5.6 should be avoided in general with sonnet 5.6 being the go to". Its reply is saved in `artifacts/calibrator-reply.md`. Its scores for the first-tier card: citation grounding 0.82, coverage completeness 0.80, deviation-classification clarity 0.45, risk surface coverage 0.70, recommendation actionability 0.78; whole card 0.71, not capped. Per finding: F1 0.90 that the gap is real and 0.20 that Medium is the right grade, F2 0.80, F3 0.82, F4 0.75. It recommended to escalate.
- The grade of B1 was set by the orchestrating session after the calibration: the first-tier card (`reflection-card.yaml`, finding F1) says Medium.
- Evidence validator on the draft report (sonnet alias, session record `claude-sonnet-5-6`; reply saved in `artifacts/validator-reply.md`): 68 citations re-read (39 in the prose and the findings block, 29 inferred rows), 0 dropped, 1 citation corrected in two places (N1: line 246 added to the installer's calls). A result with no dropped citation is unusual and is stated as such. It also named nine statements outside the citations that were wrong or too broad (among them the citation count, "No caller of today is affected" in N1, and the reason given in N3); all were corrected before this report was published.
- The repair text of B1 was rewritten after the validator's reply. The validator found that the draft's repair (a list of shapes that may stay readable: a flag, a package, a short plain word) still let keys through, for example a key shaped like a flag or like a package, and hid harmless text. The published repair uses no shape rule for arguments: a word of the older registration is shown only when the new registration, built from the installer's own table, holds the same word or the same package with another version. The cost: an older registration that names another package than the one in the table is shown as `npx -y ***`, so its package name is not readable in that case. The validator has not seen this rewritten text; the re-review of the repaired plan checks it.
- The calibrator asked whether the new registration text, printed "as today", can hold a key. It is built from the installer's own table, and a server that needs a key is registered by a `${NAME}` reference since part 05 (`src/superclaude/cli/install_mcp.py` lines 1303 to 1314); the rest of the table was not re-read for this review.
- Codegraph (the code index of this checkout) was fresh; the three calling functions of `check_binary_available` (six calls in all, plan line 60) were each confirmed by a text search before the plan named them.
- Both gaps of the part are real on the code at commit eb9e8aec5: the re-register block prints the older registration unmasked (`src/superclaude/cli/install_mcp.py` lines 1263 to 1274), and `check_binary_available` runs the name with no check (`src/superclaude/cli/install_mcp.py` line 176).
- No command was run against the code in this review: no test, no installer, and the real Claude Code program was not started.
- Not verified: whether `claude mcp get` prints a typed key in its Command, Args or Headers lines exactly as the tests will fake them; that the tests named as failing on today's code do fail; what a user of the recommend command sees when a program name read from a file is refused (the function returns False, as for a program that is not installed).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 41` = 0.00

## Recommendations

### Recommendation R-001: Repair the blocking finding on a copy of the plan and review the repaired plan again

- **File:** .dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/TASK-WF-part12Source-20261226-173858.md
- **Change:** Surgical route of the workflow skill: the changes listed for B1 under "What each finding calls for" (one sentence at plan line 33, the list at plan lines 35 to 40 replaced, one passage at plan line 47), on a copy that replaces this package.
- **Verifier:** The re-review reports B1 resolved and no new blocking finding, and the plan gate of the workflow skill passes.
- **Linked deviation(s):** none (pre-execution review; finding B1)
- **Priority:** P0

## Findings block

```findings-v2
{"id": "B1", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "lens": "reflect-pre", "claim": "Blocking (Missing): The rules of Task 1 (plan lines 35 to 40) hide a value only after a key-like name, in a header or in the user part or a query value of an address, so a key typed as a plain argument with no name in front of it is still printed, although the part text requires that the two lines never show a value that could be a key from the registration's command, arguments or headers.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/TASK-WF-part12Source-20261226-173858.md", "line_start": 35, "line_end": 40}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md", "line_start": 19, "line_end": 19}, {"role": "spec", "path": ".dev/issues/1766/sub-issues/12-key-safe-reregister-and-binary-name.md", "line_start": 17, "line_end": 17}]}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: Task 2 reuses the server-name pattern (plan line 58), whose first character must be a letter or a digit, so a path and a name starting with a dot, an underscore or a hyphen are refused; the plan does not say so in words. None of the installer's own calls is affected.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/TASK-WF-part12Source-20261226-173858.md", "line_start": 58, "line_end": 58}, {"role": "code", "path": "src/superclaude/cli/install_mcp.py", "line_start": 609, "line_end": 609}, {"role": "code", "path": "src/superclaude/cli/install_mcp.py", "line_start": 578, "line_end": 585}, {"role": "code", "path": "src/superclaude/cli/install_mcp.py", "line_start": 229, "line_end": 246}]}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: The source's Task 4 (source lines 51 to 53, the affected tests pass) is not a task of its own; its check is an acceptance bullet of Task 2 (plan line 68).", "refs": [], "citations": [{"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/source.md", "line_start": 51, "line_end": 53}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/TASK-WF-part12Source-20261226-173858.md", "line_start": 68, "line_end": 68}]}
{"id": "N3", "severity": "MINOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Note: The http test of Task 1 names the litellm server and the existing keyed fixture and install helper (plan lines 44 and 48); the existing helper builds only a stdio entry, so the test needs its own stand-in output for the older http entry, which the task leaves to the builder.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-part12Source-20261226-173858/TASK-WF-part12Source-20261226-173858.md", "line_start": 44, "line_end": 48}, {"role": "code", "path": "src/superclaude/cli/install_mcp.py", "line_start": 111, "line_end": 119}, {"role": "code", "path": "src/superclaude/cli/install_mcp.py", "line_start": 1233, "line_end": 1244}]}
```
