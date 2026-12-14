# Re-review 2 of TASK-WF-w10BSource-20261202-053034 (merged from two read-only reviewers, 2026-12-02)

Verdict: FAIL. Blocking: 2. Medium: 3. Note: 0. Prior blockers M1, M2, M4 resolved; M3 replaced by N1 and N2.

Plan path: .dev/tasks/to-do/TASK-WF-w10BSource-20261202-053034/TASK-WF-w10BSource-20261202-053034.md (line numbers below are in that file).

## Reviser brief (blocking ids only)

N1, N2

## Blocking findings

### N1 Blocking (Decision): the token-list acceptance check fails on an honest file
Location: plan lines 34 (the method section must quote the loop exactly) and 46 (the check), reused at line 86.
The check `grep -oE -- '--[A-Za-z-]*(dangerously-skip-permissions|settings)[^ ]*' docs/designs/issue-watcher-live-test.md | sort | uniq -c` keeps every non-space character after the flag. On the quoted loop it returns `--dangerously-skip-permissions')"` and the `--allow-dangerously-skip-permissions|bypassPermissions|acceptEdits|plan|dontAsk')";` text, and on backticked prose it returns forms such as a flag followed by a backtick. The bullet then says the list holds only the bare flag names without `=` or a value, so a correct file cannot pass.
What a correction must do: the check must drop `[^ ]*` so it lists only the flag names, and must test separately that no flag is followed by `=`; the `--settings` rule must test that no JSON content appears (a `{` followed by something other than `...`, or the keys of a settings object) without flagging plain prose that merely names `--settings`.

### N2 Blocking (Decision): the content check passes a file that holds a secret
Location: plan line 86 (and the Constraints at line 23).
The bullet says no raw argv, environment value, token value or `--settings` JSON content appears, "checked with the token commands of Task 1". Those commands only look at the two permission flags and `--settings`, so a file containing an API key line, an environment assignment or a raw argv line passes. `./source.md` section 8 requires that no secret, token value or environment value is printed in the file.
What a correction must do: add one acceptance check that can fail on such content, with a command whose printed result must be empty on a correct file (for example a `grep -nE` for common secret shapes such as `sk-`, `ghp_`, `gho_` followed by characters, `TOKEN=`, `SECRET=`, `PASSWORD=`, `API_KEY=`, `Bearer ` followed by characters, and for `ps -o args` output pasted as a result), and make plan line 86 refer to that check instead of the Task 1 token commands.

## Medium findings (not for the reviser; follow-up candidates)

- N3. The second count of the filtered loop (plan line 37) adds all other mode tokens into one number and counts any argv word equal to `plan`, and it misses `--permission-mode=<mode>`. It is context only and never a verdict source.
- N4. Row 2 of Task 2 (plan line 59) asks for a count of `claude` argv lines holding `[sc-launch:v1:` or `launch-prompt.md and follow it`, but that command is not among the Task 1 commands that plan line 23 allows, and the first pattern needs `grep -F` to be a literal.
- N5. Plan line 24 lets the executor use the 2026-12-01 planning-time figures when it cannot read, while plan line 83 and Revision 1 item M5 say not to freeze counts.
