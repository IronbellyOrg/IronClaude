pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 1: Prove that Claude Code expands a `${NAME}` reference for a server in the user's settings, and record the result
Acceptance criteria:
T1.AC1
- `./artifacts/t1-proof.md` exists and its first line is exactly `proof: succeeded`, `proof: failed` or `proof: not run`. With `succeeded` or `failed` it holds the Claude Code version, the stored text of the `proof-a` entry, what `proof-a` wrote in each of the two runs, whether `proof-b` was started with the variable unset, and each command that was run. With `not run` it holds the reason and the coordinator's answer in the coordinator's own words. With `succeeded` or `failed` it also holds the stored `proof-sse` entry, or says why none was stored, and, when the second add ran, its exit code and its two outputs.
T1.AC2
- The record holds no value other than the made-up one, and nothing was written outside the scratch folder and `./artifacts/`; `git status` shows no changed file of the repository outside this package.
T1.AC3
- With `proof: failed` or `proof: not run`, the record ends with the question that goes back to the coordinator (how keyed servers are to be registered without the key on a command line), and the task's notes say that Task 5 and the key parts of Tasks 7 and 8 are not built.
Steps:
1. Write one script straight to `./artifacts/t1-proof-run.sh`. Put no draft, helper or log for this task in `/tmp` or `.dev/issues/`. Leave the old worker-spec files and the old scratch folder alone, and copy nothing from them. Take the stand-in server and the helper functions from attempt-3.md:221-265 and the trust edit from attempt-3.md:370-379. Check the script with `bash -n`.
2. Start the script like this, with `A` as the absolute path of `./artifacts/`:
   ```
   set -u -o pipefail; umask 077
   S=$(mktemp -d /tmp/sc-proof.XXXXXXXX)
   mkdir "$S/home" "$S/config" "$S/work" "$S/tmp"
   export TMPDIR="$S/tmp"
   exec >"$A/t1-proof-run.log" 2>&1
   cd "$S/work" || exit 1
   ```
   Start the real program only through `timeout 90 env -u XDG_CONFIG_HOME -u XDG_CACHE_HOME -u XDG_DATA_HOME -u XDG_STATE_HOME -u CLAUDE_CODE_TMPDIR HOME="$S/home" CLAUDE_CONFIG_DIR="$S/config" ...`. This keeps temporary and cache files inside the scratch folder too. Keep `out.txt` and `err.txt` in `$S`. Print the start and end times with `date -u`.
3. Give the script this order:
   - Save a "before" list of `git status --porcelain --untracked-files=all` and of the top-level names in `/tmp`, both into `$S`. Run git with `GIT_OPTIONAL_LOCKS=0`, so that the status call does not rewrite the git index.
   - Run `claude --version`.
   - With the made-up value exported, add `proof-a` and print its stored entry at once. Then add `proof-b` and print the entries.
   - Set the trust field for `$S/work` in `$S/config/.claude.json` and print what was set.
   - Delete the files `proof-a` and `proof-b`, run `claude mcp list` with the variable exported, and print what each server wrote.
   - If neither file exists, print that and exit before any `proof-sse` command. The first run broke this stop rule (attempt-3.md:470).
   - Delete both files again, run the list with the variable unset, and print what each server wrote.
   - Run the `proof-sse` add twice. Print the exit code, standard output and error output of each call separately, and the stored entry after each.
   - Search the real settings files for the three names, as at attempt-3.md:291-299.
   - Take the two "after" lists and print only the differences. Then print every file in `$S`, leaving none out. The old listing skipped the `.txt` files (attempt-3.md:289).
4. Before running it, ask the coordinator and wait, as the plan requires (TASK-WF-part05Source-20261226-113658.md:23). The earlier answers were for the earlier run (attempt-3.md:424). Send the script's path and name these points: a second run, the trust field set by hand before the first list call, the two `proof-sse` adds, and the stop rule. If the answer is no, or none comes, go to step 8.
5. Run the script once in the foreground with `bash <absolute path of the script>`. Add no redirect and no `tee`. Do not wrap it in `superclaude evidence capture`, because that tool puts its raw copy under `.dev/evidence/`. If the script breaks partway, fix it in place, run it again in a new scratch folder, and name both runs in the record.
6. Read the log before writing anything. In the git comparison, the only new path the run may cause is its own log. For each new name in `/tmp`, find out what made it. If the run wrote anything outside the two places, stop and tell the coordinator, because the criterion is not met.
7. Write `./artifacts/t1-proof.md` from the new log only:
   - Take the first line from the success rule at TASK-WF-part05Source-20261226-113658.md:51, not from the old record.
   - Quote the coordinator's new answer with its time.
   - Give the start and end times, the version, the scratch path, the environment prefix, each command in order including the trust edit, and all results that T1.AC1 names.
   - If the results are the same, keep the limits stated at attempt-3.md:459-461, including that an inherited variable may simply win over the stored pair. Keep the facts for Task 2.
   - List the files this run wrote: the script and log in `./artifacts/`, and the scratch files from the log's listing. State what the before-and-after comparison showed and its limit: it compares names, so it would not show a change inside a file that was already untracked.
   - Add one short paragraph saying that an earlier run was replaced, that its scripts and logs were first written outside the two places, and that no result here comes from it. Do not list review-tool files as files of the proof.
   - Do not write a general sentence such as "nothing of this task is anywhere else". Such sentences failed attempts 1 and 2 (attempt-3.md:474-489 is the later file list that replaced them).
8. If the first line is `proof: not run`, give the reason and the coordinator's answer word for word, or say that no answer came. For `proof: not run` or `proof: failed`, end the record with the question that T1.AC3 names, and write the task's note about Task 5 and the key parts of Tasks 7 and 8.
9. Final checks: line 1 is exactly one of the three allowed lines. The record and the log hold no value except `made-up-proof-value`. Every number and quote in the record matches the log. `GIT_OPTIONAL_LOCKS=0 git status --porcelain --untracked-files=no` lists no file outside the package; put the command and its output in the record.
10. Tell the next reviewer that the record describes the new run only, and that this is the second route named in review-3.md:8. One risk remains: a reviewer could still count the first run's leftover files against the clause. If that happens, the coordinator must rule on what the clause covers, because no further run can change those files.
differs-by: The proof is run again, with every file it writes created in the scratch folder or `./artifacts/` from the start. Every earlier attempt kept the first run and only corrected its record.
