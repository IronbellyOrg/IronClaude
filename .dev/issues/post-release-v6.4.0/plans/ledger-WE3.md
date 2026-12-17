# Ledger WE3 (v6.4.0, tag f06c16c61): new sysop guides E13, E14, E18, E19, E20

Status: DONE. All five guides written; every plain-host bash block was extracted (`/tmp/pr-640/work/WE3/extract.sh`) and run end to end in a throwaway HOME, and the printed output matches the "Expected result" text. Scratch and run outputs: `/tmp/pr-640/work/WE3/` (`e13-run.out`, `e14-run.out`, `e18-run.out`, `e19-run.out`, `e20-run.out`).

## Files created (all new; none existed in docs/testing/v6.4.0/sysop/)
- `/home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/sysop/E13-engine-coord-watch.md`: `engine tick|status`, the three modules (sweep, asks, coord_watch), root refusal, tick lock and overlap, retry rule, state files and the 600 s health rule. Steps 1-9 VERIFIED; steps 10 and 11 (live tick, coord_watch against a `COORD-<Repo>` Run) UNVERIFIED (needs Orca).
- `.../E14-estimate.md`: the 7 `estimate` subcommands; help, refusals, `collect` in a throwaway HOME; recorded defects with the result as observed. Live path UNVERIFIED (needs GitHub credentials and evidence files); `collect` with a real shadow record UNVERIFIED (no sample format).
- `.../E18-staging-parity.md`: `scripts/staging_parity.py`; offline run with no `gh` (22 lines, exit 1), the two local items (issue-watcher, installed-hooks) incl. stale stamp and floor line without staging. Live run and administrator reads UNVERIFIED (needs GitHub; the staging branch does not exist on origin).
- `.../E19-implement-unattended.md`: `unattended_report.py` parse / check-dir / gate / write on a plain host (including the written contract and the `--plan-only` preflight contract); real `/sc:implement --unattended` steps UNVERIFIED (needs a Claude session); a gate PASS needs a report the installed stoprule verifier accepts: UNVERIFIED.
- `.../E20-post-release-resolve.md`: `resolve.py` tag|lineage|baseline|stub|finish. Built an offline throwaway origin (bare repo) so every word is produced: 8 tag words, lineage PASSED/FAILED/UNVERIFIED, baseline FOUND/NONE reasons, stub/finish incl. the `.new` swap and the refusals. Step 9 runs `tag` and `baseline` in this checkout; step 10 (`/sc:post-release`) UNVERIFIED (needs Claude and GitHub).

No other file edited. No git add/commit/stash/checkout/make. The real ~/.claude was not written (it was only checked for the existence of `~/.claude/WORKER-CONTRACT.md`).

## Scan rows applied (S5 section d specs) and declined
- Applied: E13 (spec steps 1-5 re-run, plus lock/retry/state/health), E14 (steps 1-4 re-run, step 5 corrected), E18 (steps 1-2, extended with the offline run), E19 (steps 1-5 re-run, extended with `write`), E20 (steps 1-3 re-run, extended with an offline origin).
- Corrected scan details (re-run, not copied):
  - S5 E14 step 4 says `table <missing folder>` ends `IndexError: 1`. True only for a folder directly under `/` (e.g. `/nonexistent-folder`). For any deeper missing path the traceback ends `PolicyMismatch: <root>/policy.json is missing; the build refuses to run` (exit 1). Both recorded.
  - S5 E14 step 5 expects `collected 0 new, 0 unchanged, 0 kept, 1 skipped`. That holds when the cwd is not a git checkout; in a checkout with no origin it is `0 skipped`. `--root` is not created when nothing is copied.
  - S5 E13 step 4: the `--module asks` refusal was "FROM CODE"; now run: `Error: 'asks' is not a registered engine-tick module`, exit 2.
  - The catalogue row G08:90 (module count) already reads "three" in the working tree (another writer changed it; `git diff` shows one changed line); E13 says so.
- Declined: none.

## New gaps found (workstream, gap, evidence, remedy)
1. E (product defect, already seeded) `estimate table <missing folder>` prints a traceback, exit 1. `src/superclaude/cli/estimate/cli.py:95` calls `table.run`; `table.py:676` does `folder.resolve().parents[1]` (IndexError for a folder under `/`) and `build_dataset.py:42` raises PolicyMismatch that `table_command` does not catch (`build-table` does: `cli.py:166-167`). Remedy: catch and print a one-line error; check the folder first.
2. E (new, same class) Four more `estimate` verbs end in a traceback with exit 1 when `.dev/estimation` is absent: `survey` (FileNotFoundError `.dev/estimation/policy.json`, `survey.py:63`), `acquire` (FileNotFoundError `.../dataset/pending/survey.json`, `acquire.py:511`), `build-dataset` (PolicyMismatch, `build_dataset.py:42`), `rebuild nosuch` (RebuildError, `rebuild.py:110`). Remedy: turn these into `click.ClickException` in the group. Recorded in E14 steps 4 and 5 as expected-as-observed.
3. E `engine tick` records only the token `exception` when the sweep module cannot reach Orca (no Orca on PATH): `engine status` shows `status=failed reason_code=exception`, so an operator cannot tell "no Orca" from a bug. `src/superclaude/cli/engine/worker.py:174-176` collapses every exception to `exception`. Remedy: a bounded token such as `orca_unavailable` for FileNotFoundError. Cosmetic: text `status` prints `reason_code=None` for a success (`cli.py:136`), JSON prints null.
4. E/D (run vs helper) `resolve.py baseline v6.4.0` returns `FOUND tag=v6.0.0` because the manifest of `docs/testing/master-51f0c9a1/` has no `tag` (`skipped_no_tag=1`). The 6.4.0 run used master-51f0c9a1 as its baseline (plan.md). The post-release report should state that the helper's own answer differs. Remedy: owner decision (add a tag to that manifest, or accept v6.0.0).
5. E `staging_parity.py` with no `gh` prints `FAIL <item>: FileNotFoundError ... 'gh'` for 17-19 items, not a plain "gh is missing" line (`scripts/staging_parity.py:704-705`). Acceptable by design (never a pass); remedy optional: one preflight line. A live run cannot reach `PARITY_OK` today: the staging branch does not exist on origin (known).
6. E `unattended_report.py gate`: a hand-made PASS report with `confirmed=1` and no installed verifier prints `verifier-missing`, not `tampered`, because the verifier lookup (`:411-413`) runs before the `confirmed != 0` check (`:414`). Both are refusals, but the reason depends on the host. Remedy: check `confirmed` first.
7. E Network note: `resolve.py tag` and `baseline` call `git ls-remote origin` (anonymous, throwaway HOME). In this checkout origin answered (`TAG_OK`) during my runs and in guide step E20-9; if origin is unreachable the word is `TAG_LOCAL_UNVERIFIED`, which the guide names as also correct. `lineage` was NOT run against this checkout (it fetches into it), only against the throwaway clone.

## Environment facts that shaped the guides
- The host has a real Orca (`/usr/bin/orca-ide`). Every `engine tick` ran with `PATH` holding only a `git` symlink, so no Orca call was possible; the guide tells the tester why.
- `uv run --no-project` cannot find an interpreter in a throwaway HOME; the guides pass `UV_PYTHON_INSTALL_DIR` (read only). `uv` writes its own cache under the throwaway HOME (6 files); E19 step 9 excludes it from the "nothing written" count.
- `timeout` must come before `env -i` (it is not found in a stripped PATH).

## Tests run
- `uv run pytest tests/skills/test_post_release_contract.py tests/skills/test_post_release_manifest.py tests/skills/test_model_alias_policy.py tests/docs/test_release_procedure.py -q` -> 420 passed (the only tests that mention docs/testing or post-release; none pins E13/E14/E18/E19/E20 by name).
- Guides' own bash blocks: E13, E14, E18 (steps 1-7), E19 (steps 1-9), E20 (steps 1-9) run end to end via `extract.sh`; all exited 0 after fixes (E20's first run exited 1 only because `grep -c` found no match; changed to `awk | wc -l`).
- Style: no em or en dashes in the five guides (grep returned nothing).
