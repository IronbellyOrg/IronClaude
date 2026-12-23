model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T9.AC1 | Not missed: recorded as met (review-2.md:2). | Restore `freeze.py` and its tests unchanged (step 1). |
| T9.AC2 | Not missed: met (review-2.md:3). | Restore unchanged (step 1). |
| T9.AC3 | Met (review-2.md:4), but the profile around it leaks (F2.6, review-2.md:15). One rule allows every decide command (attempt-2.diff:119). The read denials (attempt-2.diff:264-268) bind Claude's own tools, not files that program opens (`src/superclaude/cli/review/decide/pipeline/models.py:624`, published at `:422`). The refusal list never tries this (attempt-2.diff:1627-1654). | Steps 2 to 4 and 6: check the files the program opens, and allow commands per configuration. |
| T9.AC4 | Met (review-2.md:5), but the run can crash on its second case (F2.5, review-2.md:14). The smoke folder name is fixed (attempt-2.diff:484, 534), and the real proxy refuses an existing log (`src/superclaude/cli/review/decide/eval/proxy.py:217`). The tests use one case (attempt-2.diff:1140) and a fake that overwrites the log (`tests/review/decide/eval/fixtures/runner_fakes.py:240`). | Steps 5 and 7: a new folder per preflight try, tested with a strict fake proxy. |
| T9.AC5 | Not missed: met (review-2.md:6). | Restore `calls.py` unchanged (step 1). |
| T9.AC6 | Met by reading (review-2.md:7), and the suite passed (extras-2.log:4). The module text still denies that any test checks the rules (attempt-2.diff:79-80), although attempt 2 added one (F2.7, review-2.md:16). | Restore the runner test edit (step 1), correct the text (step 8), rerun the suite (step 9). |

differs-by: The session's `superclaude` becomes a small private launcher that checks every file the program opens or writes. Earlier attempts limited only the text of the Bash command.

steps:
1. Restore these from `9ac99138d3fe5118e1c07f23813a0d56cd67434f` with `git show`: `calls.py`, `decide_arm.py`, `freeze.py` and `runner.py` in `src/superclaude/cli/review/decide/eval/`, plus `tests/review/decide/eval/test_runner.py`, `tests/review/decide/test_decide_arm.py` and `tests/review/decide/test_decide_permissions.py`. Only `decide_arm.py` and the last two tests change below. Do not edit `commands.py` or `pipeline/models.py`, which other tasks own.

2. In `decide_arm.py`, add the guard (import `errno`):
   ```python
   _WRITE = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND

   def guarded_cli(scratch: str, log: str, closed: list[str], home: str) -> None:
       """The session's `superclaude`: permission rules do not bind files a program opens itself."""
       from superclaude.cli.main import main

       def real(p: Any) -> Path:
           return Path(os.path.realpath(os.fsdecode(p)))

       def under(p: Path, roots: list[Path]) -> bool:
           return any(p.is_relative_to(r) for r in roots)

       mine, out = [real(scratch)], [real(Path(scratch) / "run")]
       logs = {real(log), real(log + ".1")}
       shut, own_home = [real(p) for p in closed], [real(home)]
       code = [real(p) for p in (*sys.path, sys.prefix, sys.base_prefix) if p]

       def check(event: str, args: tuple[Any, ...]) -> None:
           if event == "open":
               paths, write = args[:1], bool((args[2] or 0) & _WRITE)
           elif event in ("os.mkdir", "os.remove"):
               paths, write = args[:1], True
           elif event == "os.rename":
               paths, write = args[:2], True
           else:
               return
           for given in paths:
               if isinstance(given, int):  # already open
                   continue
               p = real(given)
               if write:
                   ok = under(p, out) or str(p) == os.devnull
               else:
                   ok = under(p, mine) or p in logs or not (
                       under(p, shut) or (under(p, own_home) and not under(p, code))
                   )
               if not ok:
                   raise PermissionError(errno.EACCES, "outside this session's folders")

       sys.dont_write_bytecode = True
       sys.addaudithook(check)
       main()
   ```
   The one private file it may read is the session's own proxy log, because `quick-run --finish` needs it (`src/superclaude/cli/review/decide/pipeline/quick.py:330-341`).

3. Add `_write_cli(scratch, log, closed, home) -> Path`. It writes `scratch/bin/superclaude`, mode 0755:
   - Line 1: `#!{sys.executable} -B`.
   - Then an import of `guarded_cli` and a call with the four values written by `repr`.

   In `build_profile`, call it with `closed=[private, case_root]` and the real home. Put `scratch/bin` first in `PATH`, before the interpreter's folder. Build the read-deny rules from the same three folders, so the two lists cannot drift.

4. Replace `BASH_ALLOW` with `bash_allow(config)`, because `source.md:352` asks for only the subcommands the pipeline needs.
   - Always: `Bash(superclaude review decide --help*)`, `Bash(test *)`, and `Bash(superclaude review decide <name> *)` for `intake` and `preflight`.
   - Quick and direct configurations add `quick-run`.
   - `rs.FULL_PIPELINE` configurations add `contract`, `legend`, `evidence`, `deps`, `claims`, `pack`, `render`, `blind-score`, `finalize` and `models-ledger`. The guard keeps these safe for the later standard-depth tasks.
   - Keep the `eval` deny rule and the accepted departures. Update the assertion at attempt-2.diff:1302-1304 to `bash_allow("quick-t3")`.

5. In `preflight_record`, once smoke calls are needed, set `tries = folder / f"try-{len(list(folder.glob('try-*'))) + 1}"` and pass `tries / f"smoke-{i}"`. In `_smoke`, create the folder with `exist_ok=False`. `run_cell` already holds `_SERIAL`, so the count is safe. A later case or a rerun then makes a fresh call, and a refusal still returns None.

6. Test the key copy in two places.
   - `test_decide_arm.py` (runs in CI, no `claude` needed): call `_write_cli` on temporary folders and run the launcher with `subprocess.run` from `scratch/cwd`.
     - Must pass: `review decide --help`, two `models-ledger reserve` calls, `finish` of the first with an output file from the run folder, and a finish that reads the session's own proxy log.
     - Must fail with "outside this session's folders": `finish --output` on a private key, a case-folder key, the study key, a file in the real home, and a relative `../../` path to a key; also `reserve --dir` outside the run folder. Assert that no key marker is in the output or under `scratch`, and that the outside folder was not created.
     - Run `--help` once more with `home=Path(sys.prefix).parent`, to prove the program still loads when its code sits under the real home.
   - `test_decide_permissions.py` (real `claude`): add to `refused` the ledger `reserve`, the ledger `finish --output <key>`, and the same command with a `PATH=` prefix. Add an `intake` on a valid request in the run folder to `allowed`. Keep the final marker check.

7. Test the smoke log. In `test_decide_arm.py`, wrap `deps.proxy_start` in the `world` fixture so it raises `ProxyError` when the log exists. Give `build` an `n_cases` argument and rewrite every case's request.
   - Two cases with a wrongly served model: exit 1, both cells `complete-invalid`, two different smoke logs, no session started.
   - A leftover `preflight/x/run-1/try-1/smoke-1/proxy.log` from a stopped run: the next run exits 0.

8. Replace the module sentence at attempt-2.diff:79-80. Say that `test_decide_permissions.py` checks these rules against the installed `claude` command with a local stub and is skipped where none is installed (CI). Say that `test_decide_arm.py` checks the launcher's file guard everywhere, and that Task 11 still checks the profile live.

9. Run `uv run pytest tests/review/decide tests/skills/test_model_alias_policy.py tests/skills/test_decide_dispatch.py -q` and `uv run ruff check src/superclaude/cli/review/decide tests/review/decide`. Confirm that `test_decide_permissions.py` ran and was not skipped. I had read-only tools, so none of this code has been run. If a legitimate command is refused, add its exact path to the guard and do not loosen the closed folders. The guard does not follow child processes. The minor findings F2.8 and F2.9 are left out on purpose.
