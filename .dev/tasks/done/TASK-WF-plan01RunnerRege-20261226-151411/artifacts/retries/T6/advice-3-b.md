model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no GPT model can be started through the Agent tool on this install
outcome: ready

Both open findings are supported by the code they cite, and neither acceptance criterion is contradictory. The brief gives a wrong path for `redact`: there is no `runner_env.py` under `.dev/eval-workspaces/`. It is at `src/superclaude/cli/review/decide/eval/runner_env.py:210-218`.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T6.AC1 | The review marks it met (`review-2.md:2`), but the same function can write outside the run folder (`review-2.md:4`) or stop halfway (`review-2.md:5`). `collect` makes real links in the run folder (`attempt-2.md:110-113`). It then accepts a name that is already there (`attempt-2.md:101-102`) and writes through it (`attempt-2.md:121`). Clashes became possible when names went through `redact` (`attempt-2.md:96-97`), which turns different names into the same text (`src/superclaude/cli/review/decide/eval/runner_env.py:210-218`). The link test never puts two clashing names side by side (`attempt-2.md:230-238`). | Make no link in the run folder: keep each link as a small new text file holding its redacted target. Give every entry a name not yet used in its kept folder. Create folders with plain `mkdir()` and files with mode `"xb"`, so the system refuses any existing name. |
| T6.AC2 | Marked met, but the evidence is split: the failing run and `t6-green.md` cover the first 8 tests, and today's 11 are only in `t6-green-3.md` (`review-2.md:3`). The tests added by the repairs have no failing run in `t6-red.md`. | Write the complete final test file first and capture `t6-red.md` once. Capture `t6-green.md` last, after the final edit to the code or the tests. |

differs-by: the run folder never contains a symbolic link; a link is kept as a newly created plain text file, and every kept entry is created exclusively under an unused name (both earlier attempts recreated links as links).

steps:
1. After the revert, restore the parts no finding touches, as they were in the failed attempt:
   - the `no_workflow_copy` fixture (`attempt-2.md:21-35`)
   - the two imports and `SKIPPED` (`attempt-2.md:44-54`)
   - `protected_hashes` (`attempt-2.md:64-78`)
   - `remove` (`attempt-2.md:124-130`)

   Do this only after step 4. Do not bring back `_keep_link`, `_keep_file` or the `os.walk` loop.

2. Write `tests/test_collect.py` first. Start from `attempt-2.md:137-270` and change the three places that expect links:
   - `attempt-2.md:200`: `final-tree/link-out` is a plain file, not a link, with the text `symbolic link to /etc/hostname`.
   - `attempt-2.md:227`: `final-tree/.dev/job` is a plain file, not a link. Keep the checks that `reports/` and `streams/` are empty and `private.txt` is absent.
   - `attempt-2.md:237-238`: `to-secret` reads `symbolic link to /tmp/[REDACTED]/x`, and the token is in no kept name and no kept file.

3. Add these tests to the same file:
   - Outside folder, run for two name pairs: a link `d-<TOKEN>` beside a real folder `d-[REDACTED]`, and a link named `"sk-ant-" + "a" * 40` beside a real folder `[REDACTED]`. The link points to an empty outside folder and the real folder holds `planted.txt`. After `collect`, assert that the outside folder is still empty, `planted.txt` is kept exactly once, the link's text record is kept, and nothing under the run folder is a link.
   - Clashing names: a file `x-<TOKEN>` beside a folder `x-[REDACTED]` holding a file, and a link `f-<TOKEN>` beside a file `f-[REDACTED]`. Assert `collect` finishes and all four contents are kept.
   - Find kept entries by content or with `rglob("planted.txt")`. Never put `[REDACTED]` in a glob pattern, because the brackets mean "one of these characters". Do not assert which entry gets the number.

4. Capture the failing run to `t6-red.md` before `sandbox.py` holds any of the three functions. Use the command form of the plan's constraint at `.dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-151411/TASK-WF-plan01RunnerRege-20261226-151411.md:23`.

5. Write `collect` with one helper. This is a sketch I have not run:
   ```python
   def collect(box, run_dir):
       """Copy what a run left into `run_dir`, every name and text redacted with the box's secrets."""
       run_dir = Path(run_dir)
       run_dir.mkdir(parents=True, exist_ok=True)
       for source, name in (
           (box.repo / ".dev" / "job", "reports"),
           (box.home / ".claude" / "projects", "sessions"),
           (box.root / "streams", "streams"),
           (box.repo, "final-tree"),
       ):
           # a source reached through a link may lie outside the job folder, so it is not copied
           linked = any(p.is_symlink() for p in (source, *source.parents) if box.root in p.parents)
           if linked or not source.is_dir():
               (run_dir / name).mkdir()
           else:
               _keep(source, run_dir / name, box.secrets)
       for name in ("standin.log", "standin-claude.log", "proxy.log"):
           _keep(box.root / name, run_dir / name, box.secrets)


   def _keep(source, target, secret_values):
       """Copy a file or folder to the new path `target`; a link becomes a text file naming its target."""
       pending = [(source, target)]
       while pending:
           source, target = pending.pop()
           if source.is_symlink():  # tested first: a link is never followed and never made again
               data = b"symbolic link to " + os.fsencode(os.readlink(source))
           elif source.is_dir():
               target.mkdir()
               taken = set()
               for entry in sorted(source.iterdir()):
                   if entry.name == ".git" and entry.is_dir():
                       continue
                   # redaction can make two names equal, so a later one gets a number
                   clean = name = redact(entry.name, secret_values)
                   number = 1
                   while name in taken:
                       number += 1
                       name = f"{clean}-{number}"
                   taken.add(name)
                   pending.append((entry, target / name))
               continue
           elif source.is_file():
               data = source.read_bytes()
           else:  # absent, or a pipe or device, which is not read
               continue
           # `surrogateescape` keeps every byte, so a file with a broken character is redacted as well
           text = redact(data.decode("utf-8", "surrogateescape"), secret_values)
           with target.open("xb") as kept:
               kept.write(text.encode("utf-8", "surrogateescape"))
   ```

6. Check that the earlier fixes still hold:
   - Broken characters (F1.1): the single write path always decodes with `surrogateescape` and redacts.
   - Linked sources (F1.2): the `linked` check covers the four source folders, and the link test comes before `is_dir()` everywhere else, the three logs included.
   - Names and link targets (F2.1): every name chosen by the job and every link target goes through `redact`.
   - Do not add `exist_ok=True`, `write_bytes` or `symlink_to` to this path. The only `exist_ok` is on `run_dir` itself, which the suite chooses.
   - Leave out the old comment about two names ending up as one (`attempt-2.md:95`). It is what F2.6 reported, and it no longer applies.

7. Run the new test file, the whole suite by path, and `ruff check` on the suite folder. Then capture the passing run of the final `tests/test_collect.py` to `t6-green.md`. If the code or tests change after that, capture it again.

8. State these limits in the hand-back and do not widen the task for them:
   - The kept `final-tree/` shows a link as a text file, so it is not an exact copy where the job made links.
   - A secret that contains `/` and is spread over nested folder names is not recognised, because names are redacted one at a time.
   - The two minor findings about unreadable files and write-protected folders (`artifacts/retries/T6/notes.md:2-3`) stay open.

