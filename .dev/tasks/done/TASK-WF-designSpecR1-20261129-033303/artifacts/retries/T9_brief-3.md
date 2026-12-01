pick: advice-3-b.md; runner-up: none; reason: only passing answer
## Task 9: Survey the other possible time sources

Acceptance criteria:
- T9.AC1: `.dev/estimation/evidence/source-survey.md` has one section per source with the fields reachable, history depth, issue coverage count, identifies an issue (yes or no), and the exact commands run; no section is empty.
- T9.AC2: The file lists every source it could not read under a heading `UNVERIFIED sources` with the reason, and names the snapshot identifier its coverage counts were taken from.

Steps:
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

differs-by: The survey prose is written last, from one script run whose output file prints each command line before its result. Every command in the survey and every UNVERIFIED entry is copied from that output file, instead of being paraphrased by hand next to a script that writes scratch files to /tmp.
