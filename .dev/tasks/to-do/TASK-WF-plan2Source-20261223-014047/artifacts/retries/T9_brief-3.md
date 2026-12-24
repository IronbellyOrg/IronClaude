pick: advice-3-b.md; runner-up: advice-3-a.md; reason: 3 vs 2 review findings cited
## Task 9: Add the `decide` arm kind and its launch profile to the eval runner

Acceptance criteria:
- T9.AC1: `eval freeze` on a study with a `decide` arm writes `resolved/<arm_id>.json` and the arm hash; changing one byte of a frozen seat file makes `eval verify` exit 1 and `eval run`, `eval judge` and `eval score` refuse (a test for each command).
- T9.AC2: A `decide` arm whose configuration is `direct-t3` or `direct-t4` is accepted with its seat file (named by the Task 4 naming rule) and no panel file, writes no `resolved/` file, and its arm hash holds the seat-file digest (M01); any other configuration not defined in the skill's `panels/` folder is refused before any call; no arm file or request holds a model id.
- T9.AC3: The launch profile test shows the keys folder and the study key are not under the private HOME or the working folder, and that the environment passed to the process sets `HOME` and `CLAUDE_CONFIG_DIR` by override.
- T9.AC4: `eval run` opens a study that holds a direct arm and plans the units of a `decide` arm from its configuration (a test) (MF-03).
- T9.AC5: A test scores one `decide` arm cell: its pipeline rows in `decide-models/1` format are read by `calls.read_calls` and `wall_s` appears as `seconds` (MF-02).
- T9.AC6: Plan 1's runner and freeze tests in `tests/review/decide/` keep passing (the dependents of `runner.py` and `freeze.py`).

Steps:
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

differs-by: The session's `superclaude` becomes a small private launcher that checks every file the program opens or writes. Earlier attempts limited only the text of the Bash command.
