pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 17: Route raw output of reflect, troubleshoot, review and post-release to the spool
Acceptance criteria:
- Wording tests for each edited skill show the raw output paths point into `.dev/evidence/` and the decision files stay where they were.
- Every tracked plugin copy that exists is byte-identical to its source and `make verify-sync` passes.
- No edited skill names a `src/superclaude/` path, shown by `grep -rn 'src/superclaude' ` over the edited files returning only allowed maintainer text.
Steps:
1. From the start snapshot, restore the nine paths in `attempt-2.diff` with `git show d99cf29a99c0317ecfc44ee42cd5275748da55e4:<path>`. Keep the reflect, evidence-validator, post-release template and `tests/cli/reflect/test_shadow_skill_contract.py` versions as they are. Do not touch the troubleshoot "Verdict source" bullet, because `tests/skills/test_worker_contract.py:4407-4414` pins it word for word.

2. In `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, replace the whole Wave 2 command block with the block below. Remove `mktemp`, `$raw`, `$err`, `$code`, every redirect and both `--from` calls.
   ```bash
   superclaude evidence capture --kind command \
          --out "<output-dir>/auggie-raw-<chunk>.md" --owner "<run>" \
          -- auggie --print \
          --output-format json \
          --ask \
          --wait-for-indexing \
          --workspace-root <repo-root> \
          --max-turns <8 quick | 16 standard | 24 deep> \
          --model "${AUGGIE_MODEL:-prism-b}" \
          --instruction-file <output-dir>/auggie-prompt-<chunk>.txt
   ```
   Why this is safe:
   - The child's output goes to a private staging file in the spool, and the child's exit code is returned (`src/superclaude/cli/evidence/cli.py:132-150`, `src/superclaude/cli/evidence/cli.py:295-295`, `src/superclaude/cli/evidence/cli.py:343-343`).
   - Interrupt, terminate and hang-up signals still run the cleanup (`src/superclaude/cli/evidence/cli.py:101-119`).
   - That cleanup deletes only the capture's own staging files (`src/superclaude/cli/evidence/spool.py:172-186`).
   - The folder is confirmed as git-ignored before anything runs (`src/superclaude/cli/evidence/spool.py:150-163`).

   Do not go back to `--from`. It refuses a source already in the spool, or on another filesystem (`src/superclaude/cli/evidence/spool.py:193-210`). Unredacted files would therefore have to sit in the review folder first.

3. Rewrite the paragraph before the block. Keep the `<run>` rule and the "own `<chunk>` name" rule. Say that:
   - `capture` runs Auggie and saves stdout and stderr together, with recognised secrets removed, as one file in `.dev/evidence/<run>/`;
   - nothing unredacted is written to `<output-dir>`;
   - a retry reuses its `<chunk>` name and replaces that summary.

4. Rewrite the paragraph after the block, and delete the old `rm -f` fallback. Say that:
   - The command exits with Auggie's exit code, which is also on the summary's `exit code:` line. Record it in the audit log.
   - Ignore the summary's `result:` line, because words quoted in a review can turn it to `fail`.
   - The reply is the file named on the `raw:` line. Record that path in the audit log.
   - With an `E-EVIDENCE-CAPTURE` line, the status belongs to the capture, not to Auggie. Treat the call as a failed chunk under the existing retry row. The exception is a message that names a spool copy: read that redacted copy instead of retrying.
   - A forced kill (`SIGKILL`) can leave a private unredacted file in `.dev/evidence/<run>/.staging/`, which git ignores. Do not claim otherwise.

5. In the same file, fix the text that depends on the old layout:
   - Change the unwrap command to `jq -Rr 'sub("^[^{]+"; "") | fromjson? | objects | select(.type == "result") | .result' "<raw copy>" | sed -n '/^```json$/,/^```$/p' | sed '1d;$d' | jq '.'`. Explain that the first part skips the preamble and stderr lines. If it prints nothing, Read the raw copy, parse what is possible and mark `partial`. The old `tail -n +2` form assumes a stdout-only file.
   - In the "Indexer cold-start" bullet, refer to Auggie's own messages in the raw copy.
   - Remove every mention of `auggie-stderr-<chunk>.md`.
   - Keep the attempt's wording for the exit criteria, Wave 3 parsing, `audit_log_path` and "Persist the full audit".

6. In the same file, handle a missing `superclaude` before any review call. Add `command -v superclaude` (STOP if missing) to the Wave 0 environment bullets, to the "STOP if" list and as one Error Handling row. Add `Bash(superclaude evidence capture * -- auggie *)` to `allowed-tools`. Do not use a wider pattern, because `capture` can run any command.

7. In `tests/commands/test_auggie_review_revagent.py`, change the line 50 pin to start at "```bash\nsuperclaude evidence capture". Leave its assertions unchanged.

8. In `tests/skills/test_raw_output_spool_wording.py`, replace the `--from "$raw"` and `--from "$err"` assertions. Assert that the block contains `-- auggie --print` and contains no `>`-style redirect to a file, `mktemp` or `$code`. Then extract the block, fill its placeholders as the attempt did, and run it in one `bash -c` with a stand-in `auggie`. Build the token at run time as `"gh" + "p_" + "a1B2" * 9`. In every case, assert that the token is in no file under the repository and not in the call's output, that no staging file remains, and that an unrelated file in the output folder is unchanged.
   - **Exit 0 and exit 3 (parametrized):** the call returns the same code, the summary has `exit code: <n>`, and there is one spool file. The only new file in the output folder is `auggie-raw-1.md`.
   - **Capture failure:** the stand-in prints the token, then creates a folder at the `--out` path. Expect a non-zero exit and an `E-EVIDENCE-CAPTURE` line.
   - **Missing `superclaude`:** set `PATH` to only the stand-in folder and start bash by its resolved path. Expect 127, and that Auggie never ran.
   - **Interrupt:** the stand-in prints about 200 KB holding the token, then sleeps. Start with `start_new_session=True`, wait until a staging file has a non-zero size, send `SIGTERM` to the process group, then call `communicate(timeout=20)`. Expect a non-zero exit. Follow the pattern in `tests/evidence/test_capture.py:112-130`.
   - **Parsing:** have the stand-in print the preamble, a stderr message with no line end, then the JSON envelope. Extract the documented unwrap command from the skill, run it on the spool file, and assert that the findings parse. Skip only this case when `jq` is absent.

9. Close the small notes in lines this task already changes:
   - **Troubleshoot "Job log to the spool" bullet:** say the copy goes to `.dev/evidence/<run>/`, and assert that in its test. Keep `capture --from --kind command`, which the brief requires.
   - **Hypothesis card:** say that with no summary, the supporting lines are quoted from the job log itself.
   - **Post-release fallback:** require a file name that nothing in the spool folder already has.

10. Run and record:
    - `uv run pytest tests/skills tests/commands tests/evidence tests/troubleshoot tests/cli/reflect tests/unit/test_cli_install.py`
    - `make lint`, `make sync-dev` and `make verify-sync`
    - `grep -rn 'src/superclaude'` over the edited skill, reference, template and agent files
differs-by: The capture command runs Auggie as its own child process (`-- auggie ...`). The skill no longer writes unredacted files and moves them in afterwards with `--from`.
