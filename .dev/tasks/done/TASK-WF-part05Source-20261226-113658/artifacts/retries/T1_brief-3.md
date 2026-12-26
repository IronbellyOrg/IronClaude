pick: advice-3-a.md; runner-up: none; reason: only passing answer
## Task 1: Prove that Claude Code expands a `${NAME}` reference for a server in the user's settings, and record the result
Acceptance criteria:
T1.AC1
- `./artifacts/t1-proof.md` exists and its first line is exactly `proof: succeeded`, `proof: failed` or `proof: not run`. With `succeeded` or `failed` it holds the Claude Code version, the stored text of the `proof-a` entry, what `proof-a` wrote in each of the two runs, whether `proof-b` was started with the variable unset, and each command that was run. With `not run` it holds the reason and the coordinator's answer in the coordinator's own words. With `succeeded` or `failed` it also holds the stored `proof-sse` entry, or says why none was stored, and, when the second add ran, its exit code and its two outputs.
T1.AC2
- The record holds no value other than the made-up one, and nothing was written outside the scratch folder and `./artifacts/`; `git status` shows no changed file of the repository outside this package.
T1.AC3
- With `proof: failed` or `proof: not run`, the record ends with the question that goes back to the coordinator (how keyed servers are to be registered without the key on a command line), and the task's notes say that Task 5 and the key parts of Tasks 7 and 8 are not built.
Steps:
1. Do not run the proof again. No finding disputes its results, and a new run would only create more files.
2. Recreate the four raw files under `./artifacts/` as exact copies, then compare each pair with `cmp`:
   - `.dev/issues/1766/worker-spec/part05-proof.sh` to `t1-proof-step1.sh`
   - `.dev/issues/1766/worker-spec/part05-proof2.sh` to `t1-proof-step2.sh`
   - `/tmp/sc-proof.3g7dHCyJ/sc-proof-run.log` to `t1-proof-step1.log`
   - `/tmp/sc-proof.3g7dHCyJ/sc-proof-run2.log` to `t1-proof-step2.log`

   Leave the originals where they are. Moving the scripts would be a new change outside the package.
3. Rebuild `./artifacts/t1-proof.md` from attempt-2.md:420-478 (drop the leading `+`). Keep the 11:54 start time and the disclosure section. Change only what steps 4 to 6 name.
4. In the sentence at attempt-2.md:459, replace the part that starts "What shows the expansion is" with: "In the two runs of `proof-a`, the server received the literal text `${SC_PROOF_VALUE}` with the variable unset and the value with it set. That fits Claude Code replacing the reference. The runs do not rule out that an inherited variable of the same name simply wins over the stored pair when it is set; the server gets the value in either case."
5. Just before writing the location section, take three readings and write from their output:
   - List `/tmp/sc-part05-prompt-T1-*`. I saw two files: `/tmp/sc-part05-prompt-T1-1-1.md` and `/tmp/sc-part05-prompt-T1-2-1.md`.
   - Confirm that `/tmp/sc-proof-run.log` and `/tmp/sc-proof-run2.log` no longer exist.
   - Run `git status --porcelain --untracked-files=no` and `git status --porcelain -- .dev/issues/1766`.
6. Replace the whole paragraph at attempt-2.md:472 with the two sections below. Correct any line that the readings of step 5 contradict.

   ```
   ## Real home check

   After step 7 and again after step 10, `/home/coder/.claude.json` and `/home/coder/.claude/settings.json` were searched for `proof-a`, `proof-b` and `proof-sse`: 0 lines in each, both times. `/home/coder/.claude/settings.local.json` and `/home/coder/.claude/.claude.json` did not exist. Every call of the real program ran with `HOME` and `CLAUDE_CONFIG_DIR` inside the scratch folder, and the only file its output named as modified was `/tmp/sc-proof.3g7dHCyJ/config/.claude.json`. No wider search of the disk was made.

   ## Where the files are

   Files of the proof:
   - The stand-in server, the settings, the server output files and the program's own logs are in the scratch folder `/tmp/sc-proof.3g7dHCyJ`.
   - The two scripts were first written outside the scratch folder and `./artifacts/`, as `.dev/issues/1766/worker-spec/part05-proof.sh` and `.dev/issues/1766/worker-spec/part05-proof2.sh`. They are still there, in a folder that is untracked in git. Exact copies are in `./artifacts/`.
   - The two run logs were first written outside both places, as `/tmp/sc-proof-run.log` and `/tmp/sc-proof-run2.log`. They were copied into `./artifacts/` and moved into the scratch folder, so neither log is left at its first path.

   Files of the review of this task, not written by the proof:
   - The executor's script `.dev/issues/1766/worker-spec/part05_review_prompt.py` writes a full copy of each review prompt to `/tmp/sc-part05-prompt-T1-<attempt>-<round>.md`. When this record was written, `/tmp/sc-part05-prompt-T1-1-1.md` and `/tmp/sc-part05-prompt-T1-2-1.md` were there, and they remain. Each later review of this task adds one more file with that name pattern.
   - Raw copies of saved review files are in `.dev/evidence/TASK-WF-part05Source-20261226-113658/`, which git ignores.

   This list holds the files the executor knows of. It is not the result of a search of the disk.
   ```

   The sentence about later reviews is needed: the next review writes its own `/tmp` copy after this record is finished, so a fixed list of two would be out of date at once.
7. Under the real home check, add one line with the exact `git status --porcelain --untracked-files=no` command and what it printed. If it lists a tracked file outside this package, name that file and stop to find its cause. Do not write "none".
8. Search the finished record for `nothing`, `only`, `three places` and `elsewhere`. Keep a hit only when a log line or a reading from step 5 proves it. The sentences about the made-up value, about `--scope user` and about the second add's empty standard output may stay.
9. Check that line 1 is exactly `proof: succeeded` and that the only value in the record is `made-up-proof-value`. Change no file outside `./artifacts/`.
differs-by: The record no longer says where all files of the task are or that nothing is left. It lists the known files by writer (proof run, or review tooling), checked on disk just before writing, and says that the list is not a search of the disk.
