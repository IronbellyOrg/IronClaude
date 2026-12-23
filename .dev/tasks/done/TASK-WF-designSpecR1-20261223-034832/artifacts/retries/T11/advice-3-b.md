model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path on this install

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T11.AC1 | Met on wording (`review-2.md:5-5`). The blocker sits in the repair this AC names: it runs `--from` on the refused file itself and guesses ownership from the start snapshot (`attempt-2.diff:164-168`). Ignored files are never in that snapshot (`review-2.md:10-10`, `.gitignore:86-86`), and `--from` is a rename (`src/superclaude/cli/evidence/spool.py:193-204`). | Keep both check points and both command names. Run `capture --from` on a fresh copy, so the refused file is never moved. |
| T11.AC2 | Met (`review-2.md:6-6`). Its test takes the repair command from the worded line (`attempt-2.diff:274-275`), which changes now. | Keep the fixture. Call `capture --from <cited summary>` directly for the `cited-evidence` assertion. |
| T11.AC3 | Met (`review-2.md:7-7`). | Keep the citation assertions unchanged. |
| T11.AC4 | Met for the mirrors (`review-2.md:8-8`). The saved log shows only ruff and pytest, no `make verify-sync` (`extras-2.log:1-11`). | Copy the changed files again, run `make sync-dev` and `make verify-sync`, and record the output. |

differs-by: `capture --from` is never given a path because of who is thought to own it; it only gets a copy the repair step has just made, or a file inside a delegate folder that did not exist before that delegate call, so no git-based ownership test remains.

steps:
1. Restore these files from the failed attempt with `git show dbccf0c1f149548fe03a3702caa74b1a369472c2:<path>`: under `src/superclaude/skills/sc-implement-protocol/`, `SKILL.md`, `refs/evidence.md`, `refs/ledger.md` and `refs/managed-workspace.md`; and `tests/skills/test_implement_evidence.py`. Leave `refs/ledger.md` as restored.

2. In `SKILL.md`, change only the repair clauses.
   - Q1b: "repair a refusal at once with `superclaude evidence capture --from` on a fresh copy; the refused file itself is never moved, edited or deleted (`refs/evidence.md`)".
   - Q6b: "repair with `capture --from` on a fresh copy, so no `evidence=` or `notes@` token names a refused file".
   - Remove both "only for a file this task created" clauses.

3. In `refs/evidence.md`, replace the whole **Repair** section, from "Move only a refused file" through the paragraph that starts "From then on" (`attempt-2.diff:164-176`). Remove the `git cat-file -e` test and the `-- cat <file>` command. A `cat` capture records the exit code of `cat`, so an old log could read as `pass`. `--from` has no exit code and gives `not-run` (`src/superclaude/cli/evidence/summarize.py:734-741`). Use this one block for every refused file:

   ```
   copy=$(mktemp "<evidence folder>/extras-copy-XXXXXXXX") && cp -- "<file>" "$copy" && superclaude evidence capture --kind <k> --from "$copy" --out "<out.md>" --owner "<owner>"; code=$?
   rm -f -- "$copy"; (exit "$code")
   ```

   Keep the restored list of `<k>` values. Put these reasons in the text briefly:
   - The copy sits in the evidence folder because `--from` refuses another filesystem and refuses the spool as a source (`src/superclaude/cli/evidence/spool.py:197-208`).
   - Its unique name keeps citations of the original from matching it (`src/superclaude/cli/evidence/cli.py:167-186`).
   - The `extras-` prefix means a copy left by a crash is still caught by the size check (`src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:45-54`).

4. After the block, state these rules in plain sentences:
   - The refused file stays where it is, whoever wrote it, tracked, untracked or ignored. Never give its own path to `--from`, `mv` or `rm`.
   - Cite the summary instead, and put the summary on the check list in place of the file. Print one line naming the file left in place.
   - `files=` keeps its existing meaning. Do not drop a file the task touched, because the retry revert reads that field (`src/superclaude/skills/sc-implement-protocol/refs/retry.md:211-211`).
   - If the block fails, print its line, cite neither file, and produce the evidence again through `capture -- <command>` if the task needs it.
   - The summary says `result: not-run`. It shows content and never proves a pass.
   - The executor writes no raw output of its own outside `capture`, so its own runs leave no bulky file behind.

5. In the opening paragraph of `refs/evidence.md`, delete the clause telling the executor to Grep for citations when the owner name lost a leading character (`attempt-2.diff:146-146`). It only served moves of original files.

6. In `refs/managed-workspace.md`, keep the restored summary wording and fix the delegate move, which has the same weakness: it covers any file "left under `artifacts/`" (`attempt-2.diff:203-203`). Say instead:
   - Each delegate call gets a new folder below `<pkg>/artifacts/<name>/`. Confirm with `test ! -e` right before the call that it does not exist.
   - After the delegate returns, move raw files with `capture --from` only from inside that folder.
   - If the folder existed before the call, or `--from` refuses a file, use the copy block of `refs/evidence.md` and leave the file in place.
   - Keep the phrase "fresh dedicated per-run `--output` directory", which a test pins (`tests/skills/test_reflect_input_snapshot.py:64-64`).

7. Do not adopt the reviewer's suggested condition, "on this task's own list of written files, and the start snapshot does not hold it" (`review-2.md:10-10`). That list includes files the task only modified (`src/superclaude/skills/sc-implement-protocol/refs/retry.md:211-211`), so an old ignored log the task appended to would still be moved.

8. Update `tests/skills/test_implement_evidence.py`:
   - Make `_repair` read the bash block from `refs/evidence.md`, fill in the placeholders and run it with `bash -c`. Put a small `superclaude` script on `PATH` that runs the `CLI` command from `tests/evidence/cli_repo.py:18-19`.
   - In the managed-run test, call `repo.run("capture", "--kind", "command", "--from", summary, "--out", ..., "--owner", SLUG)` directly for the `cited-evidence` refusal.
   - Replace the last two tests (`attempt-2.diff:377-418`) with one test parametrized over four originals: committed; untracked; ignored and present before the task; ignored, present before the task and then appended to by it. For the ignored cases, commit a `.gitignore` holding `*.log`, use `.dev/analysis/old.log`, and assert that `git check-ignore` matches and that a Q0-style snapshot tree lacks the file.
   - In every case assert that: `check --files` refuses the original; the block exits 0; the original keeps its bytes and mode; the summary passes `check --files` and says `result: not-run`; and no `extras-copy-*` file remains.
   - Add a case where a notes file cites the original by bare name and line: the repair succeeds and the original stays.
   - Add a failure case where `--out` is a folder: non-zero exit, original unchanged, no copy left.
   - In the wording test, assert that `refs/evidence.md` holds `--from "$copy"`, and holds neither `--from <file>` nor `cat-file -e`. Assert the new-folder rule in `refs/managed-workspace.md`.

9. Copy the four protocol files byte for byte to `plugins/superclaude/skills/sc-implement-protocol/`. Run `make sync-dev`, `make verify-sync`, `uv run ruff check tests/skills/test_implement_evidence.py`, and `uv run pytest tests/skills tests/evidence`. Save the `verify-sync` output with the extras. Stage nothing under `.claude/`.

10. Record one known limit in the approach note. A bulky original left inside the package is safe, but the commit check added by Task 13 will refuse it until Task 14's commit-time repair handles it. Task 14 also plans to use `capture --from` on uncited paths, so it needs the same ownership care. Do not solve that here.
