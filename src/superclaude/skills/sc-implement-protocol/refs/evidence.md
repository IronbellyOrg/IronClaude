# Evidence: capture, check, repair

Loaded for Q1b, Q6 and Q6b of the loop in `SKILL.md`.

Run these commands from the repository root with repo-relative paths. `<owner>` is the name of the folder that holds the ledger (managed: the package id). `--owner` must start with a letter or digit, so drop any leading `-` or `_`; `--from` then does not see that folder's citations: Grep it for the file name first and treat a hit like `cited-evidence` (below). The evidence folder is `<pkg>/artifacts/` (managed) or `.dev/implement/<slug>/` (legacy). Every `<out.md>` is a new name in it, such as `t<id>-test-<n>.md` with the next unused `<n>`: look first, because `capture` silently replaces any file at `--out`, a summary or the original of a copy included. Quote every path.

**Extras (Q6).** Run each lint, typecheck and test command as:

```
superclaude evidence capture --kind <k> --out <out.md> --owner <owner> -- <command>
```

`<k>` is `pytest` for a pytest run, `lint` for a linter that prints a result line (ruff, mypy), else `command`. `<command>` runs without a shell: set variables before `superclaude`, and use `bash -c '...'` for `&&` or a pipe. `capture` exits with the command's exit code. Record `pass` only when it exits 0 and the summary says `result: pass`, `skip` when it says `result: not-run`, else `fail` (or `unrelated-red`, per `SKILL.md`, Extras). An `E-EVIDENCE-CAPTURE` line, or no `superclaude` command, is a failed capture, not a test result: run the command directly, record from that run, and save and cite none of its output.

**Check (Q1b, Q6b).**

```
superclaude evidence check --files <path>...
```

"The files the task wrote" are the Q1 `Touched files =` paths and the evidence files and delegate reports it saved; a file in `<retries>` is listed only when a verdict line will name it. List those that exist now, or that git tracks and the task deleted. Leave out `.dev/evidence/` (the ignored spool, never committed or cited). With nothing to list, skip the check. It reads the work tree, so nothing has to be staged for it: the executor adds nothing to the user index for the Q2 snapshot. Exit 0 allows. Each refused file gets one `EVIDENCE-<rule>: <path> ...` line (exit 1). Refused are spool files, generated artifacts over the limit under `.dev/` (logs, test output, transcripts, saved prompts, raw captures) and, as `EVIDENCE-H1`, a summary with a missing or wrong header in a package `artifacts` folder or `.dev/implement/`, where only a retry `extras` or `attempt` file, or a file with a line outside a code fence that starts `raw: .dev/evidence/`, `summary: kind=` or `@@ raw `, counts as a summary; never code, files outside `.dev/` or planning documents. Exit 2 means it could not decide about something, and it may still print refusal lines, which are repaired the same way: take a `no such file` path off the list and run it again; for any other cause, or no `superclaude` command, print the line and continue (no stop code).

**Repair.** Copying is the default: a refused file stays where it is unless git proves that this task created it. Move it only when every point below holds. When a point fails, cannot be run or is in doubt, copy.

The one exception: an `EVIDENCE-H1` file is never repaired. Do not move it with `--from`, copy it, or write another capture over it, because a new summary around a broken one passes the check and loses the real result. Leave the file, name it in no `evidence=` or `notes@` token and report it in one line.

- It is in the evidence folder, and this task or a delegate it started wrote it there as new raw output. It is not an older file that was edited, renamed or copied, and not something the task has to deliver.
- `<file>` is the plain repo-relative path, as a refusal line prints it: no leading `/`, no `//`, `.` or `..` part. Another spelling makes an old file look absent from `$start`.
- The git commands of these points run through the checked helper (`refs/retry.md`, Checked git calls), defined first: `h="<skill base>/scripts/checked_git.sh"; sc_top() { bash "$h" sc_top "$@"; }; sc_git() { bash "$h" sc_git "$@"; }; top=$(sc_top "$PWD")`.
- `sc_git "$top" . cat-file -t "$start"` prints `tree`, and `sc_git "$top" . cat-file -e "$start:<file>"` fails.
- `sc_git "$top" . ls-tree -r "$start" | grep -F "$(sc_git "$top" . hash-object -- "<file>")"` prints nothing, so no file at the start had these bytes under another name.
- `sc_git "$top" . check-ignore -q --no-index -- "<file>"` exits 1, and this task changed no ignore rule. The start snapshot leaves out every file that git ignores, so for an ignored file its absence there proves nothing. Ordinary staging skips such a file too, so it has no need to move.

Move:

```
superclaude evidence capture --kind <k> --from <file> --out <out.md> --owner <owner>
```

`<k>` is `pytest`, `lint`, `diff`, `prompt` (a saved reviewer prompt), `review` or `transcript` when the file is one, else `command`.

Copy: the original is never moved, edited or deleted. Take it off the check list and name it in no `evidence=` or `notes@` token. Run the copy command only if the task needs the file as evidence, and cite the summary it writes. That summary's `result:` and `exit code:` lines describe the copying, so never cite them as the result of the run that wrote the file. If the task wrote the kept file and git does not ignore it, print one line naming it, because a commit that includes it can be refused.

```
superclaude evidence capture --kind <k> --out <out.md> --owner <owner> -- cat <file>
```

From then on the check list and `evidence=` name the summary instead of the file, and `files=` gains the summary and loses only a moved file that `$start` did not hold; then check again. `--from` refuses a file that a record already cites (`E-EVIDENCE-CAPTURE cited-evidence: ...`) and can fail for other reasons; the file stays where it was (a message that names a spool copy means it is there instead). Then print that line and never edit the citing record to get round it. Do not try the move again: while the file is still in place, use the copy command, else, if the task needs that evidence, produce it again through `capture` and cite that summary. Never name the refused file in an `evidence=` or `notes@` token.

**Reading a cited summary.** Its `raw:` line names the full copy in the spool. When that file is gone the evidence is `unavailable`, and when its SHA-256 differs it is `mismatch`; neither is ever read as a pass, whatever the `result:` line says.
