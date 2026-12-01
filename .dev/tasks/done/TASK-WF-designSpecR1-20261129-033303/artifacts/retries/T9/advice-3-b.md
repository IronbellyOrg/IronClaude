model: opus family: claude rung: top launch: opus family-fallback: no GPT T1 model is launchable on this install (GPT spawn path: none verified)
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T9.AC1 | **Commands not exact.** The "Commands run" lines are hand-written. Some are paraphrases: `grep -n over ... cycle.py for ...` (attempt-2.diff:107) and "`comm -12` against the snapshot issue numbers" (attempt-2.diff:126). One uses a `<file>` placeholder (attempt-2.diff:127). Others are not in the script at all (attempt-2.diff:93, 107, 108, 123). Yet the survey says every command is copied from the script (attempt-2.diff:77). Review: review-2.md:5. **Wrong history depth.** The folder-date pattern only accepts the `…T…Z` form (attempt-2.diff:52). The default folder name is `pr-<N>-<YYYYMMDDHHMMSS>` (src/superclaude/pr_submit/run_log.py:403, 413), so the end date at attempt-2.diff:119 and 83 is wrong, and the survey cites run_log.py:82-88 instead of 400-413 (attempt-2.diff:118). Review: review-2.md:8. **Wrong folder count.** It says all 30 worktree files are in `issue-<N>` folders (attempt-2.diff:118, 120), but only 27 are (review-2.md:9). **Orca coverage left out.** The Orca count ignores task text (attempt-2.diff:81, 90), although `task-list --run` can read it (review-2.md:7). **Scope breaches.** The script writes scratch files to /tmp, including non-public issue numbers (attempt-2.diff:11-12, 16-17, 19, 21, 28, 40, 48, 53; review-2.md:10). This breaks the private-data rule at TASK-WF-designSpecR1-20261129-033303.md:23. The output file has trailing spaces from the `tr '\n' ' '` joins (attempt-2.diff:24, 29, 31, 36, 39, 41, 42; review-2.md:11). This breaks TASK-WF-designSpecR1-20261129-033303.md:27. | Write one script that holds every command: the help calls, the source-file greps and the finds. Keep scratch data in pipes or in a private temporary folder under `.dev/estimation/local/` that a cleanup trap removes. Join lists with `paste -sd' ' -` so no line ends in a space. Make each "Commands run" bullet a character-for-character copy of a script line, with no placeholders. Add the Orca task-text counts. Read the folder dates with a pattern that accepts every date form present. Use 30 and 27 for the folder counts and cite run_log.py:400-413. |
| T9.AC2 | **Entry with no command or output.** The UNVERIFIED entry for the <non-public repository> and orca-port-evidence monitor logs has neither (attempt-2.diff:145), and those files can be read (review-2.md:6). **Two gaps not listed.** The ledger check of non-public records was skipped (attempt-2.diff:133). The `~/.local/state/pr-monitor/pr-12/` log was never counted (attempt-2.diff:118). Neither is under the heading (review-2.md:6). **False reason for Orca tasks.** The Orca task-text entry claims a run must be bound (attempt-2.diff:143), but `--run` reads tasks without binding (review-2.md:7). **Other-machines entry.** It gives a command but no output (attempt-2.diff:146). | Remove the Orca task entry. Read the non-public monitor logs, keeping counts only, and drop or rewrite that entry. Add the ledger gap and the pr-12 gap. Every entry left under `## UNVERIFIED sources` gets a literal `Command tried:` line and an `Output:` line captured from the script run. Keep the line naming the snapshot (`4af79006e845`, attempt-2.diff:75) and use the same id in the script. |

differs-by: The survey prose is written last, from one script run whose output file prints each command line before its result. Every command in the survey and every UNVERIFIED entry is copied from that output file, instead of being paraphrased by hand next to a script that writes scratch files to /tmp.

steps:
1. Run `git status` and confirm the attempt-2 files are gone. Re-read the two prior survey files only through attempt-2.diff. Use `orca orchestration --help` and `orca orchestration task-list --help` to confirm the `--run` flag exists before you use it.
2. Rewrite `.dev/estimation/evidence/source-survey-commands.sh` with these settings:
   - `set -u -o pipefail` and `umask 077`.
   - `W=$(mktemp -d -p .dev/estimation/local)` with `trap 'rm -rf "$W"' EXIT`.
   - No `> /tmp/...` anywhere.
   - Count snapshot sizes directly, for example `wc -l < $E/local/$SID/dataset.jsonl`.
   - Join lists with `paste -sd' ' -`, never `tr '\n' ' '`.
   - Before each command, print `CMD: <the exact command text>`, written out as a literal string beside the command and kept identical to it, then the command's output.
3. Add to the script everything the survey cites:
   - `orca --help`, `orca orchestration --help` and `orca orchestration task-list --help`.
   - The exact `grep -n` lines over `src/superclaude/cli/issue_watch/audit.py`, `cycle.py`, `record.py`, `src/superclaude/pr_submit/run_log.py` and `models.py`.
   - The `find ~ -maxdepth 6 ...` for audit files.
4. Orca section: for each run id from `orca orchestration run-list --json`, run `orca orchestration task-list --run <id> --json`. In a pipe, pull issue numbers out of `task_title`, `display_name` and `spec`, sort them uniquely and match them against the public and non-public snapshot issue lists with `comm -12`. Store counts only, never task text. Add the result to the Orca coverage count in the table row and the section. Under the survey's own rule (free text, not a field), "Identifies an issue" stays "no".
5. Monitor-log section:
   - Count the files with `grep -c 'worktrees/IronClaude/'` and with `grep -cE 'worktrees/IronClaude/issue-[0-9]+/'` (expect 30 and 27).
   - List the folder-name shapes with something like `sed -E 's#.*/pr-[0-9]+-?([^/]*)/.*#\1#' | sed 's/[0-9]/9/g' | sort | uniq -c`. Then parse every shape that holds a date: 14 digits, `8T6Z`, 8 digits, and any dashed form found. Report "<k> of 46 folders carry a stamp" and the true first and last date (later folders such as pr-947-20261130 must be included).
   - Cite run_log.py:400-413 for the default folder.
   - Loop the event-time reads over the exact paths from the file list, with no `<file>` placeholder.
6. Non-public monitor logs (9 <non-public repository> files, 5 orca-port-evidence files): inside a pipe or `$W`, run `jq -r '.pr_number'` on each exact path and match against the pull-request links in `$E/local/$SID/dataset.jsonl`. Find the link field name first with `jq -r 'keys|join(" ")' ... | head -1`. Store only the count of the 7 non-public records covered. For pr-12, try to tell which repository it belongs to without storing record contents. If that fails, put it under UNVERIFIED with the literal command and its output.
7. Ledger section: run a counts-only check for the non-public records (references that name the repository together with the issue number, for example `<repo>#<N>` or `<repo>/issues/<N>`). Put it under UNVERIFIED with `Command tried:` and `Output:`, as review-2.md:6 asks. Keep the issue numbers in a pipe or `$W`.
8. Run the script once and save its output to the plan package's `./artifacts/t9-survey-commands.out`. Then check that file and both evidence files:
   - `grep -n ' $' <file>` returns nothing.
   - `tail -c 2 <file> | od -c` shows one `\n` with no blank line before it.
9. Write `.dev/estimation/evidence/source-survey.md` last:
   - Fill every number and every "Commands run" bullet by copying from the `CMD:` lines and outputs of that one run.
   - The line saying commands are copied from the script must now be true. Check each backticked command with `grep -F -- '<cmd>' source-survey-commands.sh`.
   - Every UNVERIFIED entry (Orca other hosts, monitor logs on other machines, ledger non-public coverage, pr-12 if still unresolved) has `Command tried:` and `Output:` copied from the run.
   - Remove the Orca task-text entry.
   - Keep the snapshot id line.
   - Run the same whitespace and newline check on the survey.
10. Touch nothing outside `.dev/estimation/` and the plan package. Confirm with `git status --porcelain` that `.dev/estimation/local/` is ignored and that the temporary folder is gone.

I could not read the text of F1.5 and F1.7: review-2.md:3-4 and 12-13 only say "open", and I was not allowed to read the earlier review files. Before you finish, check that this plan also closes them. I did not check the live host, so all counts (30/27, 46 folders, task counts) come from review-2.md and must be measured again in the new run.
