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

