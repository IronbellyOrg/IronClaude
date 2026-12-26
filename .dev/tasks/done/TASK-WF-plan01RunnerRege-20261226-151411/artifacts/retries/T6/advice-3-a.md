model: claude-opus-5-6 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T6.AC1 | The review marks it met (review-2.md:2), but `collect` can write outside the run folder (review-2.md:4) or stop halfway (review-2.md:5). It makes real links in the run folder (attempt-2.md:110-113). It also works out each destination again from redacted names (attempt-2.md:97), so two different entries can get the same path. `mkdir(exist_ok=True)` then accepts an earlier link as a folder (attempt-2.md:101-102), and `write_bytes` writes through it (attempt-2.md:121). `redact` turns any `sk-` text into the same `[REDACTED]` (src/superclaude/cli/review/decide/eval/runner_env.py:70-77 and :210-218), so this needs no known token. | Never make a link in the run folder: list each link, redacted, in `links.json`. Give every kept folder and file a free name, create it exclusively, and remember which source folder went to which kept folder. |
| T6.AC2 | Marked met (review-2.md:3), but at risk: `t6-green.md` holds the 8 tests of the first version, while the later 11-test run is only in `t6-green-3.md` (review-2.md:3). Attempt 3 changes the tests again, so both files would be out of date. | Capture `t6-red.md` again after the new tests are written and before any code. Capture `t6-green.md` again as the last action, from the final test file. |

differs-by: the run folder never contains a link; `collect` records links as text in `links.json`, so no write can pass through one.

steps:
1. Restore these unchanged from the failed attempt; no blocking finding touches them:
   - the `conftest.py` fixture (attempt-2.md:21-35)
   - the `redact` and `sha256_file` imports and `SKIPPED` (attempt-2.md:44-54)
   - `protected_hashes` (attempt-2.md:64-78) and `remove` (attempt-2.md:124-130), but only after step 4
2. Write `tests/test_collect.py` first, starting from attempt-2.md:137-270. Change the three places that expect a kept link:
   - attempt-2.md:200: `final-tree/link-out` does not exist, and `links.json` lists it with the target `/etc/hostname`.
   - attempt-2.md:227: `final-tree/.dev/job` does not exist, and `links.json` lists it.
   - attempt-2.md:237-238: `/tmp/[REDACTED]/x` is a target in `links.json`, and `TOKEN` is in no kept name and not in the text of `links.json`.

   Keep the broken-character test (F1.1, attempt-2.md:208-213), the linked-source test (F1.2) and the name test (F2.1).
3. Add these tests. In each, also assert that no path under the run folder is a link.
   - Write-through, run for two name pairs: `d-<TOKEN>` with `d-[REDACTED]`, and `"sk-ant-" + "a1B2" * 10` with `[REDACTED]`. The first name is a link to an empty outside folder; the second is a real folder holding `planted.txt`. Assert that the outside folder stays empty and `planted.txt` is kept under the real folder's own name.
   - Same cleaned name: file `x-<TOKEN>` next to folder `x-[REDACTED]` with a file in it; folders `y-<TOKEN>` and `y-[REDACTED]`, each holding `a.txt` with different text; link `f-<TOKEN>` next to file `f-[REDACTED]`. Assert that `collect` finishes and every file's text is kept. The redacted entries are named `x-[REDACTED]~2` and `y-[REDACTED]~2`.
4. Capture the failing run into `./artifacts/t6-red.md` before adding any function to `sandbox.py`. Use the owner id ending in `-151411`, as the earlier captures did.
5. Write `collect` with this loop, and add `import json`. Keep the four sources, the plain `mkdir(parents=True)` and the linked-source check (attempt-2.md:84-92). Drop `_keep_link`, the `clean` lambda and the "end up as one" comment (attempt-2.md:95), which is F2.6.
   ```python
   links = []  # set once, before the loop over the four sources
   ...
   kept = {str(source): run_dir / name}
   for folder, folders, names in os.walk(source):  # does not enter linked folders
       target = kept[folder]
       folders[:] = [f for f in folders if f != ".git"]
       # names that redaction leaves alone go first, so they keep their own name
       for entry in sorted(folders + names, key=lambda n: (redact(n, box.secrets) != n, n)):
           path, clean = Path(folder) / entry, redact(entry, box.secrets)
           if path.is_symlink():
               link = (target / clean).relative_to(run_dir).as_posix()
               links.append({"path": link, "target": redact(os.readlink(path), box.secrets)})
           elif entry in folders:
               kept[os.path.join(folder, entry)] = new = _free_name(target, clean)
               new.mkdir()
           elif path.is_file():  # a pipe or a device is not read
               _keep_file(path, _free_name(target, clean), box.secrets)
   ```
   Keep `os.walk`: it passes over a folder it cannot read, while a hand-written `os.scandir` loop would stop there.
6. Add the two helpers:
   - `_free_name(folder, name)` returns `folder / name`, or the first of `name~2`, `name~3` and so on for which `os.path.lexists` is false. Do not use `exists()`: it misses a broken link.
   - `_keep_file` keeps the `surrogateescape` decode, redact and encode (attempt-2.md:119-121), but writes with `open(target, "xb")`, which refuses any existing name.
7. For the three log files (attempt-2.md:105-107), add a link to `links` and pass a regular file to `_keep_file`. At the end, write `run_dir / "links.json"` with `json.dumps(links, indent=2)`. Do not use `write_json_atomic`: it writes raw characters (runner_env.py:175-178) and would fail on a name that is not valid UTF-8.
8. State in the docstring of `collect` that links are listed in `links.json` and not recreated, and that entries whose names become equal after redaction get a number. Claim nothing wider.
9. Run the whole suite and `ruff check` as in extras-2.md:1 and extras-2-2.md:1. Then capture the final run of `tests/test_collect.py` into `./artifacts/t6-green.md`.
10. Leave the two minor findings of the earlier review alone and keep them listed for follow-up: `collect` stops at a file it may not read, and `remove` stops at a folder without write permission.

Notes for the parent:
- The `runner_env.py` path in your prompt (under `shadow-model-combos/`) does not exist. The real file is /home/coder/workspaces/worktrees/IronClaude/issue-1667/src/superclaude/cli/review/decide/eval/runner_env.py, as the task brief says.
- I ran nothing: the code above is untested.
- One limit remains: a secret that contains `/` and is spread over nested folder names is not redacted in those names.

