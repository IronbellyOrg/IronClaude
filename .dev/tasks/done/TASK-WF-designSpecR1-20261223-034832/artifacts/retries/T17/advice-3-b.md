model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path on this install

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T17.AC1 | The review marked the wording met (`review-2.md:6-6`). The attempt failed on the code-review recipe those tests cover. It never reports Auggie's exit code (`review-2.md:10-10`, `attempt-2.diff:45-47`). Its cleanup needs shell variables that are gone by then (`review-2.md:11-11`, `attempt-2.diff:50-50`), because a failed capture puts the unredacted file back (`src/superclaude/cli/evidence/spool.py:172-182`). The only recipe test covers the success path (`attempt-2.diff:269-305`). The troubleshoot rule never names `.dev/evidence/` (`attempt-2.diff:162-162`). | Replace the recipe with one self-cleaning subshell. Test success, Auggie failure, capture failure, missing `superclaude` and interrupts. Name `.dev/evidence/<run>/` in the troubleshoot rule and assert it. |
| T17.AC2 | The review marked it met (`review-2.md:7-7`), but the log holds only two test files and a lint run, with no `make verify-sync` (`extras-2.log:1-8`). | Run `make sync-dev` and `make verify-sync`, list the tracked plugin copies of the edited files, and keep the output. |
| T17.AC3 | The review marked it met (`review-2.md:8-8`), but the log has no run of the required grep (`extras-2.log:1-8`). | Run the grep over every edited file and keep the output. The new text names no `src/superclaude/` path. |

differs-by: The recipe itself owns cleanup and exit-code reporting. It is one subshell whose exit trap deletes a private temporary folder that git ignores, so nothing depends on a later tool call.

steps:
1. From the start snapshot, restore the nine files listed in `attempt-2.diff` with `git show d99cf29a99c0317ecfc44ee42cd5275748da55e4:<path>`. Keep them as they are except for the changes below.

2. In `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, replace the whole Auggie command block with this one:

   ```bash
   (
     tmp= raw= err=
     clean() {
       trap '' HUP INT TERM
       [ -z "$tmp" ] || { rm -f -- "$raw" "$err" "$tmp/.gitignore" && rmdir -- "$tmp"; } ||
         echo "temporary folder not removed: $tmp"
     }
     trap clean EXIT
     trap 'exit 129' HUP
     trap 'exit 130' INT
     trap 'exit 143' TERM
     help=$(superclaude evidence capture --help 2>&1) ||
       { echo "superclaude evidence capture is not available; auggie was not run"; exit 127; }
     root=$(git rev-parse --show-toplevel) && mkdir -p -- "$root/.dev" || exit 1
     tmp=$(mktemp -d "$root/.dev/.auggie-XXXXXXXX") || exit 1
     raw="$tmp/raw-${tmp##*-}"
     err="$tmp/stderr-${tmp##*-}"
     printf '*\n' > "$tmp/.gitignore" || exit 1
     auggie --print \
            --output-format json \
            --ask \
            --wait-for-indexing \
            --workspace-root <repo-root> \
            --max-turns <8 quick | 16 standard | 24 deep> \
            --model "${AUGGIE_MODEL:-prism-b}" \
            --instruction-file "<output-dir>/auggie-prompt-<chunk>.txt" \
            > "$raw" 2> "$err"
     code=$?
     kept=yes
     superclaude evidence capture --kind command --from "$raw" --out "<output-dir>/auggie-raw-<chunk>.md" --owner "<run>" || kept=no
     superclaude evidence capture --kind command --from "$err" --out "<output-dir>/auggie-stderr-<chunk>.md" --owner "<run>" || echo "auggie stderr was not kept"
     echo "auggie exit code: $code; raw JSON kept: $kept"
     [ "$code" -ne 0 ] || [ "$kept" = yes ] || exit 1
     exit "$code"
   )
   ```

   Keep these choices, which follow from what `capture --from` refuses:
   - The temporary folder is in the repository's `.dev/`, because a file on another filesystem is refused (`src/superclaude/cli/evidence/spool.py:203-208`).
   - It is not under `.dev/evidence/`, because a source already in the spool is refused (`src/superclaude/cli/evidence/spool.py:197-198`).
   - The file names carry the random suffix, because a file whose name is cited in a review or notes file of the same owner is refused (`src/superclaude/cli/evidence/cli.py:190-211`).
   - The three variables start empty, so an inherited `raw` or `err` can never be deleted.

3. Rewrite the prose around that block, with no numbered lines, so that it says:
   - Run the block unchanged as one Bash call.
   - The last printed line gives Auggie's exit code. The call exits with that code, with 1 when Auggie succeeded but its reply was not kept, or with 127 and the "not available" line when Auggie was never run.
   - With `raw JSON kept: no`, the unredacted reply is already deleted. Use the redacted copy if the `E-EVIDENCE-CAPTURE` line names one. Otherwise treat the call as a failed chunk: retry once, then log `chunk_skipped` with status `partial`.
   - A forced kill (SIGKILL) runs no cleanup. The leftover `.dev/.auggie-*` folder is ignored by git through its own `.gitignore`; report its path.
   - Every call, retries included, gets a new `<chunk>` name, so an old summary is never read as the new reply.

   Delete the old fallback sentence with `rm -f -- "$raw" "$err"`, and the sentences that say the temporary files are in `<output-dir>`.

4. In the same file, add two rows to the Wave 2 failure table: `superclaude evidence capture` not available (STOP with a clear message), and raw JSON not kept (as in step 3). In the JSON unwrapping example, replace `auggie-raw.json` with `"<raw copy>"`, meaning the file on the summary's `raw:` line.

5. Update `tests/commands/test_auggie_review_revagent.py`. It looks for a code block that starts with `auggie --print` when the file is imported (`tests/commands/test_auggie_review_revagent.py:50-50`). Attempt 2 moved that line (`attempt-2.diff:33-36`), so the whole file would fail to load, and the log shows it was not run (`extras-2.log:1-4`). Set `AUGGIE_FENCE = _between(WAVE2, "```bash\n(", "\n```")` and leave its assertions alone.

6. In `tests/skills/test_raw_output_spool_wording.py`, turn the recipe test into a helper. It extracts the block starting at "```bash\n(", fills the placeholders and puts the stand-in programs first on `PATH`. It also sets the environment variables `tmp`, `raw` and `err` to an existing `keep.txt`. After every case assert that:
   - `keep.txt` still exists and no `.dev/.auggie-*` folder is left;
   - the token is in no file of the repository outside `.git`, and not in the printed output.

7. Cover these cases with that helper:
   - Auggie exits 0: exit code 0, `raw JSON kept: yes`, two spool files, two summaries.
   - Auggie exits 7: exit code 7, `auggie exit code: 7` printed, both summaries present.
   - Capture fails: create a folder at `auggie-raw-1.md`, which the real command refuses (`src/superclaude/cli/evidence/cli.py:245-247`). Expect exit code 1 and `raw JSON kept: no`.
   - `superclaude` missing: a stand-in that exits 127. Expect exit code 127, and that a marker file written by the stand-in `auggie` does not exist.
   - Interrupt with SIGINT, SIGTERM and SIGHUP: the stand-in `auggie` prints the token, then runs `exec sleep 30`. Start with `start_new_session=True` and wait until the `raw-*` file has content. Check that `git status --porcelain -uall` does not list the folder, send the signal with `os.killpg`, then call `communicate(timeout=20)`. Expect a nonzero exit code.

8. Close the smaller gaps on lines already being changed:
   - Troubleshoot job-log rule: say the log moves into the ignored spool `.dev/evidence/<run>/`, and assert that text in its test.
   - Hypothesis card: when no summary exists because the capture failed, quote the supporting lines from the log itself and give its path.
   - Post-release fallback: move the transcript under a name that no file in that folder has.

9. Run `make sync-dev`, `make verify-sync` and `make lint`. Then run `uv run pytest tests/skills tests/commands tests/agents tests/evidence tests/cli/reflect tests/pr_submit`, and `make test`, because this task is in the last slice.

10. Run `git ls-files plugins/superclaude` filtered to the edited files, and `grep -rn 'src/superclaude'` over the edited files. Keep the output of steps 9 and 10 as evidence for T17.AC2 and T17.AC3.

Not checked: I had no shell, so neither the recipe nor the tests have been run.

Left out:
- The skill's pre-approved tool list (its line 4) still lacks `mktemp`, `rm`, `rmdir` and `superclaude evidence`, so the block may trigger a permission prompt.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1591/src/superclaude/commands/auggie-review.md` (lines 55 and 160) still says the raw JSON is written to `--output-dir`. That becomes untrue and needs a follow-up. I kept it out because the file has two example `src/superclaude/` paths that would then fall under the T17.AC3 grep.
