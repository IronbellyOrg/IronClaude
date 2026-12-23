model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T9.AC1 | Not missed: met at `review-2.md:2`. | Restore `freeze.py` and its tests unchanged (step 1). |
| T9.AC2 | Not missed: met at `review-2.md:3`. | Restore unchanged (step 1). |
| T9.AC3 | Met at `review-2.md:4`, but the profile is unsafe (F2.6, `review-2.md:15`). It allows every decide subcommand (`attempt-2.diff:118-121`), and its read denials (`attempt-2.diff:263-271`) bind only Claude's own tools. The program opens any file it is given (`src/superclaude/cli/review/decide/pipeline/models.py:624`) and publishes it in the run folder (`models.py:421-422`). F2.7 is stale text at `attempt-2.diff:79-80`. | Put a guarded `superclaude` first on the session's PATH; it enforces the folder limits inside the program (steps 2 to 4). Correct the text (step 6). |
| T9.AC4 | Met at `review-2.md:5`, but a refused smoke call breaks the next case (F2.5, `review-2.md:14`). The log path is fixed per arm and repeat (`attempt-2.diff:484`, `attempt-2.diff:534`), and the real proxy refuses an existing log (`src/superclaude/cli/review/decide/eval/proxy.py:217-218`). The tests use one case (`attempt-2.diff:1140`) and a fake that overwrites the log (`tests/review/decide/eval/fixtures/runner_fakes.py:240`). | A new folder for each preflight try, tested with two cases and a refusing fake proxy (step 5). |
| T9.AC5 | Not missed: met at `review-2.md:6`. | Restore `calls.py` unchanged (step 1). |
| T9.AC6 | Not missed: met by reading at `review-2.md:7`; the suite passed at `extras-2.log:4`. | Restore, then rerun the suite (step 7). |

differs-by: The folder limits are enforced inside the `superclaude` process the session runs, by a Python audit hook that checks every file open. Earlier attempts relied only on Claude's permission rules, which cannot see what that program opens.

steps:
1. Restore these files with `git show 9ac99138d3fe5118e1c07f23813a0d56cd67434f:<path>`:
   - in `src/superclaude/cli/review/decide/eval/`: `calls.py`, `decide_arm.py`, `freeze.py`, `runner.py`
   - in `tests/review/decide/`: `eval/test_runner.py`, `test_decide_arm.py`, `test_decide_permissions.py`

   Steps 2 to 6 edit only `decide_arm.py` and the last two test files.

2. Do not fix F2.6 only by shortening the subcommand list, for two reasons.
   - `quick-run` has the same hole. The reply path is built from an attempt id in `quick-calls.json`, which the session can write (`src/superclaude/cli/review/decide/pipeline/quick.py:579`). The file is read at `quick.py:437` and published at `quick.py:444`. So `--finish <private>/keys` with a forged id `c01.key` copies a key.
   - Later standard-depth steps need more subcommands.

   Keep `BASH_ALLOW` and every deny rule as they are.

3. In `decide_arm.py`, add a pure rule function and the guarded entry point.
   - `_may_open(path, writing, policy) -> bool` takes a real path (symlinks resolved).
     - Writing: true only inside `policy["run"]`, or for `/dev/null`.
     - Reading, first match wins:
       1. the exact `policy["log"]`: true (`quick-run` reads the proxy log, which is in the private root)
       2. inside `policy["scratch"]`: true
       3. inside any of `policy["private"]` (private root and case root): false
       4. inside `policy["code"]`: true
       5. inside `policy["home"]` (the real home, which also holds other studies' keys): false
       6. anything else: true
     - Compare whole path components, never a bare string prefix.
   - `guarded_main()` does this in order:
     1. Read the policy from `sys.argv[1]` and the arguments from `sys.argv[2:]`.
     2. Exit 1 unless the arguments start with `review decide`. Also exit 1 if any argument is `eval`, because a quoted `"eval"` may slip past the deny rule.
     3. Import `superclaude.cli.main.main`.
     4. Set `policy["code"]` to the real paths of `sys.prefix`, `sys.base_prefix`, the `superclaude` package folder and the non-empty `sys.path` entries.
     5. Call `sys.addaudithook(hook)`, then `main(args=args, prog_name="superclaude")`.
   - The hook handles three events and raises `PermissionError` on a refusal. The ledger and quick commands already turn that into a non-zero exit (`models.py:658-660`, `quick.py:783-785`).
     - `open`: skip integer descriptors. It is a write when the flags hold any of `O_WRONLY`, `O_RDWR`, `O_CREAT`, `O_APPEND`, `O_TRUNC`.
     - `os.mkdir`: a write.
     - `subprocess.Popen`: refuse when an argument or the working folder names a `private` or `home` folder that `_may_open` would refuse. The hook does not follow a child process; say so in a one-line `shortcut:` comment.

4. In `build_profile`, write `scratch/bin/superclaude` (mode 0700) and put `scratch/bin` first in `env["PATH"]`, before the current entries (`attempt-2.diff:242-244`).
   - Its content is a `#!/bin/sh` line, then `exec <sys.executable> -I -B -c "from superclaude.cli.review.decide.eval.decide_arm import guarded_main; guarded_main()" <policy JSON> "$@"`. Quote each inserted value with `shlex.quote`.
   - `-I` stops a planted `json.py` in the current folder from being imported. The session cannot change the wrapper, because it may write only in `scratch/run`.
   - Tests in `test_decide_arm.py` that run in CI, with no `claude` needed. Build the profile, then run the wrapper with `subprocess.run`:
     - `intake`, `preflight` and `quick-run --prepare` on a `direct-t3` request in the run folder exit 0. This shows the guard does not break the pipeline.
     - `models-ledger reserve`, then `finish --output <key>`: non-zero, and no file under the run folder holds the key marker.
     - The forged-id `quick-run --finish <private>/keys` of step 2: the same two assertions.
     - `models-ledger reserve --dir <scratch>/elsewhere`: non-zero, and the folder is not created.
     - `review decide eval score`: non-zero.
     - A parametrized test of `_may_open`, including a key of another study under the real home (refused) and package code under the real home (allowed).
   - In `test_decide_permissions.py`, add the ledger `reserve` in the run folder to `allowed`. Add `finish --attempt-id a0001 --outcome ok --output <key>` to `refused`, and assert that `outputs/` holds no file. The existing marker check then covers the model side.

5. Fix F2.5 in `preflight_record`.
   - Before the smoke calls, create `folder / f"try-{n}"` with `n = len(list(folder.glob("try-*"))) + 1`, and pass `that / f"smoke-{i}"` to `_smoke`. `_SERIAL` already makes this one at a time. `preflight-record.json` stays in `folder`.
   - Tests: give `build` an `n_cases` argument and write a request for every case. In the `world` fixture, wrap `deps.proxy_start` so it raises `proxy.ProxyError` when the log file exists.
     - Two cases with a wrong served model: both `complete.json` files say `preflight refused`, no decide session starts, and two `try-*` folders exist.
     - A leftover `try-1/smoke-1/proxy.log` from a crashed run, with good serving: the run exits 0.

6. Fix F2.7. Replace the docstring paragraph at `attempt-2.diff:79-80` with these facts:
   - `test_decide_permissions.py` checks the rules against the installed `claude` command with a local stub, and is skipped where none is installed (CI).
   - `test_decide_arm.py` checks the command guard everywhere.
   - Task 11 still checks the profile live.

   Also state that the permission rules limit Claude's tools and the guard limits the `superclaude` program.

7. Run `uv run pytest tests/review/decide tests/skills/test_model_alias_policy.py tests/skills/test_decide_dispatch.py -q` and `uv run ruff check src/superclaude/cli/review/decide tests/review/decide`. Run the permission test on a machine that has `claude`, and record that it was not skipped.

8. Leave the minor findings F2.8 and F2.9 as logged follow-ups. I had read-only tools, so none of this has been run. Two things to confirm:
   - The `direct-t3` run in step 4 proves the allowed code folders are complete.
   - `-I` ignores `PYTHONPATH` and per-user installs, so the eval must run from a normal virtual environment or tool install.
