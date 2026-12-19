5bf3d48eddd49483979b1aa84f21efd3b250c369
Review one task for spec compliance.

Task brief: ## Task 17: Add the retire copy, the retire refusal, source_retired and the first `asks` commands

Depends on: Task 3, Task 15, Task 16

Read `scripts/worktree_cleanup.py` fully (its internals were not read when this plan was made; anchors found since: `RefusedCommand` at line 134, `Runner.check_allowed` at line 427, `_apply_removal` at line 4843, called by the `prune --apply` path at line 4962 and by `retire` at line 5094; its docstring at line 32 says it runs under `uv run --no-project` and its imports at lines 37 to 56 are standard library only) and `src/superclaude/commands/worktrees.md` (line 15 names the script for retire, line 93 says `/sc:closeout` does not touch worktrees). The script cannot import the package, so the retire copy is a command (M-5). Create `src/superclaude/cli/asks/decision_commands.py` with two Click commands: `retire-copy <worktree> [--annotate]` (calls `retire_copy` from `decision_store.py`, which Task 15's `copy_mirror` supports: exit 0 when source and mirror are equal, 2 when they differ, 3 on failure; `--annotate` appends one `source_retired` annotation to `Coordinator.jsonl` for each still-open ask of that source, which the view later shows as one counted line, and only the owner's words close them) and `repair <source> <evidence-dir>` (a wrapper over `repair()` of Task 16, M-2; exit 0 repaired, 2 refused because the source is not damaged, 3 failure; review M-2). Register both on `asks_group` (`src/superclaude/cli/asks/commands.py:72`), edit both command-list pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760: the group becomes relay, retire-net, net-status, repair, retire-copy) and the `superclaude asks` table in `docs/user-guide/cli-groups.md` (lines 133 to 137), and add `tests/asks/test_asks.py` to the acceptance command (M-1). Later tasks add `outstanding`, `answer` and `decided` to this module and edit the same pins. In `scripts/worktree_cleanup.py` add one entry in `Runner.check_allowed` allowing exactly `uv run --project <the script's own checkout> --no-sync superclaude asks retire-copy <absolute worktree path> [--annotate]` (find the checkout from `Path(__file__)`, as `default_landed_paths` at line 121 finds its files, so an older installed `superclaude` is never used) and put one hook into `_apply_removal`, before `remove_worktree`: when `<worktree>/.dev/decisions/` holds a `.jsonl` file (checked with the standard library) the script runs `retire-copy`, and a nonzero exit returns `failed` and removes nothing; a worktree with no ledger source is unchanged and calls nothing; `--annotate` runs only after a confirmed removal. `retire --apply` and `prune --apply` both go through `_apply_removal`, so both get the copy and the refusal. That first call is a pre-check only: it refuses before the save and before the Orca terminals close (lines 4143 to 4188), but the save digests whatever the source holds later and the clear at step 4 (lines 4352 to 4368) deletes the source before step 5, so the final compare sits inside `remove_worktree` (review M-1; this departs from design section 14.1 M-5, "before `remove_worktree`", and the requirements win on behavior). `_apply_removal` passes `remove_worktree` an optional `before_removal(worktree path, save digests)` callable (its one production caller is at line 4862), and `remove_worktree` calls it right after `steps.append("checked again")` (line 4278), before the tracked edits are restored and before the clear. The callable first runs `retire-copy` again, so a line appended after the pre-check reaches the mirror; then, with that process finished (each open of a lock file takes its own `flock`, `src/superclaude/cli/engine/state.py:47-51`), it takes an exclusive `fcntl.flock` on each existing `<worktree>/.dev/decisions/decisions.lock`, the lock `append` takes, and refuses unless every `.dev/decisions/*.jsonl` file has a save digest that its current sha equals. A nonzero exit or a refusal returns `kept` before any deletion, as the other re-check refusals do (lines 4256 to 4262); `_apply_removal` releases the locks after `remove_worktree` returns. A writer that needs the lock waits ten seconds and gets `lock_timeout` without acknowledgement, so no line reaches the source between the lock check and the removal. Equality means committed bytes: the mirror equals every source byte through the source's last LF, and an unterminated final fragment is neither copied nor compared and stays in the verified save. Residual: only the lock covers the last moments before `git worktree remove`; a writer that takes no lock cannot be stopped by plan wording. Add `tests/worktree_cleanup/test_retire_copy.py`, extend `tests/asks/test_decision_rollup.py`, and keep the script's existing tests passing: `tests/worktree_cleanup/test_runner.py`, `tests/worktree_cleanup/test_automation_definition.py`, `tests/commands/test_worktrees_command.py` and `tests/core/test_how_we_work_worktree_policy.py`. For readers: design section 3 lists four new commands; this plan adds `retire-copy` as the fifth (design section 14.1), which makes eight `asks` command names in all.

Covers: REQ-989001

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_rollup.py tests/asks/test_asks.py tests/worktree_cleanup tests/commands/test_worktrees_command.py tests/core/test_how_we_work_worktree_policy.py -v` passes: `retire --apply` and `prune --apply` both refuse while source and mirror differ and succeed when they are equal; `source_retired` is written once per still-open ask and only after the removal; a failed removal annotates nothing; retiring a worktree with no ledger source is unchanged.
- The final compare (review M-1), in `tests/worktree_cleanup/test_retire_copy.py`: `test_append_after_precheck_reaches_mirror` (a canned `uv` handler appends a line to the source after the first `retire-copy` call, and the second call carries it into the mirror; the recording runner answers 127 to a program with no canned reply, `tests/worktree_cleanup/conftest.py:78-88`); `test_writer_locked_out_until_removal` (the canned `xargs` reply for the clear step calls `append` on the source and gets `lock_timeout`, and the source's sha still equals the save digest; a second case changes the source before the lock check and gets `kept` with nothing deleted); `test_second_compare_exit_2_deletes_nothing` (exit 2 on the second call leaves the worktree, the source and the saved files untouched); `test_unterminated_fragment_retires` (a source that ends in a fragment retires with exit 0 and the fragment is in the save); and the failed-removal test asserts that a removal refused at step 5 after the clear leaves a registered worktree with no source and a mirror, reported as missing evidence (Task 3).
- A test launches the script by absolute path under `uv run --no-project` from an empty directory outside the checkout and shows that `retire-copy` runs from the script's own checkout and that a missing command or a nonzero exit refuses the removal.
- Three isolated `superclaude asks repair <source> <dir>` command tests (review M-2): exit 0 for a source with a damaged line (an unacknowledged reader problem) built as raw bytes ending in LF, which becomes the valid prefix plus the `repaired` event while the evidence copy holds the original bytes; exit 2 for a source that is not damaged, refused by `repair()` with the source and the evidence directory unchanged (the exit 2 comes from that refusal, not from a Click usage error); exit 3 for an unwritable evidence directory and, separately, for a lock held past its timeout, each without acknowledging success and with the source byte-identical. Both pins and the user guide table list relay, retire-net, net-status, repair and retire-copy.
- After retire the mirror is still read as complete history and its open asks stay open; `/sc:closeout` code and docs are not changed.
- Package gate (package 4, Tasks 15 to 17): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

AC ids (source order): T17.AC1; T17.AC2; T17.AC3; T17.AC4; T17.AC5; T17.AC6
T17.AC1 = `uv run pytest tests/asks/test_decision_rollup.py tests/asks/test_asks.py tests/worktree_cleanup tests/commands/test_worktrees_command.py tests/core/test_how_we_work_worktree_policy.py -v` passes: `retire --apply` and `prune --apply` both refuse while source and mirror differ and succeed when they are equal; `source_retired` is written once per still-open ask and only after the removal; a failed removal annotates nothing; retiring a worktree with no ledger source is unchanged.
T17.AC2 = The final compare (review M-1), in `tests/worktree_cleanup/test_retire_copy.py`: `test_append_after_precheck_reaches_mirror` (a canned `uv` handler appends a line to the source after the first `retire-copy` call, and the second call carries it into the mirror; the recording runner answers 127 to a program with no canned reply, `tests/worktree_cleanup/conftest.py:78-88`); `test_writer_locked_out_until_removal` (the canned `xargs` reply for the clear step calls `append` on the source and gets `lock_timeout`, and the source's sha still equals the save digest; a second case changes the source before the lock check and gets `kept` with nothing deleted); `test_second_compare_exit_2_deletes_nothing` (exit 2 on the second call leaves the worktree, the source and the saved files untouched); `test_unterminated_fragment_retires` (a source that ends in a fragment retires with exit 0 and the fragment is in the save); and the failed-removal test asserts that a removal refused at step 5 after the clear leaves a registered worktree with no source and a mirror, reported as missing evidence (Task 3).
T17.AC3 = A test launches the script by absolute path under `uv run --no-project` from an empty directory outside the checkout and shows that `retire-copy` runs from the script's own checkout and that a missing command or a nonzero exit refuses the removal.
T17.AC4 = Three isolated `superclaude asks repair <source> <dir>` command tests (review M-2): exit 0 for a source with a damaged line (an unacknowledged reader problem) built as raw bytes ending in LF, which becomes the valid prefix plus the `repaired` event while the evidence copy holds the original bytes; exit 2 for a source that is not damaged, refused by `repair()` with the source and the evidence directory unchanged (the exit 2 comes from that refusal, not from a Click usage error); exit 3 for an unwritable evidence directory and, separately, for a lock held past its timeout, each without acknowledging success and with the source byte-identical. Both pins and the user guide table list relay, retire-net, net-status, repair and retire-copy.
T17.AC5 = After retire the mirror is still read as complete history and its open asks stay open; `/sc:closeout` code and docs are not changed.
T17.AC6 = Package gate (package 4, Tasks 15 to 17): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 5bf3d48eddd49483979b1aa84f21efd3b250c369
Diff against the start snapshot: diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index c26f44d01..fca0d810d 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -135,8 +135,10 @@ New since 6.1.0. Operator only. It relays the questions that worker terminals le
 | `relay` | Scans the sweep for open asks. `--check` is a manual precheck; `--send` relays each unrelayed ask once. Pass one of the two, or it is a usage error. | `--check`, `--send`, `--ledger TEXT` (ask ledger file), `--run TEXT` (Orca Run id to scan and send to. Default: the Run bound to this terminal, else the one Run whose objective starts with `COORD-<repo>` (the repo name from the origin remote); with none or several, nothing is sent) |
 | `retire-net` | Removes the old recurring Orca automation (`ironclaude-ask-net`) if it is still listed. Safe to run again. Run it only after the engine build that holds the relay is installed and `engine status` shows `asks` with a recent complete scan. | `--dry-run` (list what it would remove, remove nothing) |
 | `net-status` | Says whether an old job is still listed, whether it is enabled, and when the last complete scan was. | none |
+| `repair` | Operator repair of a damaged decision-ledger source file (issue 989). Takes `SOURCE` (the `.dev/decisions/<worktree>.jsonl` file) and `EVIDENCE_DIR`. It keeps a private copy of the original bytes in `EVIDENCE_DIR`, rewrites the source to the lines before the first damaged one, puts the later valid lines back with their old event ids, and appends a `repaired` line. Nothing runs it automatically. | the two arguments only |
+| `retire-copy` | Copies a worktree's decision-ledger sources to their mirrors in the Coordinator checkout and says whether they are equal (issue 989). `scripts/worktree_cleanup.py` runs it before it removes a worktree, so a worktree whose source and mirror differ is never removed. Takes `WORKTREE` (an absolute path). | `--annotate` (after the removal: write one `source_retired` line per still-open ask of that worktree to `Coordinator.jsonl`, once each) |
 
-Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
+Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. `repair` and `retire-copy` print one JSON object with a `status` and a `reason` token. `repair` exits `0` when it repaired the source, `2` when it refused and changed nothing (the source is not damaged or does not exist, holds a line of a newer format, or is a symlink; the exit code is the refusal's, not a usage error), and `3` when it failed (an evidence directory that cannot be written, a lock held past ten seconds, or an error after the source was replaced, in which case `changed` is `true` and `evidence_copy` names the file that holds the original bytes). `retire-copy` exits `0` when every source of the worktree equals its mirror (every byte through the source's last line feed; an unfinished last line is neither copied nor compared) or the worktree has no source, `2` when a source and its mirror differ, and `3` when it could not tell (no single Coordinator checkout, a busy lock, an I/O error). The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
 
 ## `superclaude contract`
 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 59c78d0b7..72cc8d32c 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -14,6 +14,12 @@ Untracked and ignored files under ``.dev/`` are first saved to the evidence repo
 checked against GitHub. Every step fails closed: if anything cannot be read or
 completed, the worktree is kept and the reason is shown.
 
+A worktree whose ``.dev/decisions`` folder holds a ``.jsonl`` file (the decision ledger, issue
+989) is removed only after ``superclaude asks retire-copy`` (run by ``uv`` from this checkout)
+has copied it to the Coordinator checkout and found the copy equal: once before the save, once
+more right before the clear, with the ledger's lock held until the removal is over. The
+``source_retired`` lines are written after the removal.
+
 Verbs (list, retire and prune are dry runs unless --apply is given; archive saves to the
 evidence repo with or without it, and never removes anything):
   list                 table of every worktree of every repo of ours, never removes
@@ -36,6 +42,7 @@ from __future__ import annotations
 
 import argparse
 import dataclasses
+import functools
 import hashlib
 import json
 import os
@@ -128,6 +135,27 @@ def default_landed_paths() -> tuple[str, ...]:
     )
 
 
+def own_checkout() -> str:
+    """The checkout this script file sits in (found like ``default_landed_paths`` finds its files)."""
+    return str(Path(__file__).resolve().parents[1])
+
+
+# The decision ledger (issue 989): the one folder of a worktree whose files are copied to the
+# Coordinator checkout before the worktree goes, and the lock its writers take.
+LEDGER_DIR = os.path.join(".dev", "decisions")
+LEDGER_LOCK = "decisions.lock"
+# The wait of a ledger writer for the lock; ours too, for a writer that holds it.
+LEDGER_LOCK_WAIT_S = 10.0
+RETIRE_COPY_WORDS = ("--no-sync", "superclaude", "asks", "retire-copy")
+
+
+def retire_copy_argv(worktree: str, annotate: bool = False) -> list[str]:
+    """The one command that runs the ledger's retire copy: this checkout's own ``superclaude``,
+    so an older installed one is never used."""
+    argv = ["uv", "run", "--project", own_checkout(), *RETIRE_COPY_WORDS, worktree]
+    return [*argv, "--annotate"] if annotate else argv
+
+
 # --- the one runner --------------------------------------------------------
 
 
@@ -446,6 +474,8 @@ class Runner:
                 raise RefusedCommand("tar is allowed only as: tar -tzf <archive>")
         elif prog == "xargs":
             self._check_xargs(argv[1:], cwd, stdin)
+        elif prog == "uv":
+            self._check_uv(argv[1:])
         elif prog == "bash" and len(argv) == 3 and self._is_landed_check(argv[1]):
             self._check_landed_arg(argv[2])
         elif prog != "bash" and len(argv) == 2 and self._is_landed_check(argv[0]):
@@ -740,6 +770,24 @@ class Runner:
             )
         raise RefusedCommand(f"orca {' '.join(args)} is not on the allowlist")
 
+    # uv: the ledger's retire copy -----------------------------------------------
+
+    @staticmethod
+    def _check_uv(args: list[str]) -> None:
+        """Only ``uv run --project <this checkout> --no-sync superclaude asks retire-copy
+        <absolute worktree path> [--annotate]``, nothing broader."""
+        shape = len(args) in (8, 9) and args[:2] == ["run", "--project"]
+        shape = shape and tuple(args[3:7]) == RETIRE_COPY_WORDS
+        shape = shape and (len(args) == 8 or args[8] == "--annotate")
+        if not shape or os.path.realpath(args[2]) != os.path.realpath(own_checkout()):
+            raise RefusedCommand(
+                "uv is allowed only as: uv run --project <this checkout> --no-sync "
+                "superclaude asks retire-copy <worktree> [--annotate]"
+            )
+        path = args[7]
+        if not os.path.isabs(path) or ".." in path.split(os.sep):
+            raise RefusedCommand("retire-copy takes an absolute worktree path")
+
     # xargs git clean ------------------------------------------------------------
 
     def _check_xargs(
@@ -4107,6 +4155,7 @@ def remove_worktree(
     proc_root: str = "/proc",
     log: Callable[[str], None] | None = None,
     reason: str | None = None,
+    before_removal: Callable[[str, Mapping[str, str]], str | None] | None = None,
 ) -> RemovalResult:
     """Remove one removable worktree, step by step; every step fails closed (apply only).
 
@@ -4114,6 +4163,11 @@ def remove_worktree(
     rules is refused here too, so a tracked edit or a commit after the pull request is never
     archived, never has terminals closed and is never cleared.
 
+    ``before_removal(worktree path, save digests)`` is the one last check of a caller that has
+    something to settle before the worktree goes (the decision ledger's final copy and compare). It
+    runs right after the re-check, before the tracked edits are restored and before the clear, and
+    returns None to go on or the reason to keep the worktree.
+
     ``reason`` is the --as label (``retire`` only; ``prune`` never passes one). With it no
     merged pull request is needed: the save always runs and holds the tracked edits as
     patches and the local-only commits as a bundle, the re-check compares HEAD, the changed
@@ -4276,6 +4330,10 @@ def remove_worktree(
             verified=verified,
         )
     steps.append("checked again")
+    if before_removal is not None:
+        refused = before_removal(wt.path, digests)
+        if refused:
+            return RemovalResult("kept", refused, tuple(steps), verified=verified)
 
     # restore the tracked edits, so the worktree can go without --force. Only the verified
     # saved copy is allowed to stand in for them: the live patches must equal it.
@@ -4840,6 +4898,79 @@ def _command_log(runner: Runner) -> list[dict[str, Any]]:
     ]
 
 
+def _has_ledger(worktree: str) -> bool:
+    """True when ``<worktree>/.dev/decisions`` holds a ``.jsonl`` file (the decision ledger)."""
+    try:
+        names = os.listdir(os.path.join(worktree, LEDGER_DIR))
+    except OSError:
+        return False
+    return any(n.endswith(".jsonl") for n in names)
+
+
+def _retire_copy(
+    runner: Runner, worktree: str, cwd: str, annotate: bool = False
+) -> str | None:
+    """None when ``superclaude asks retire-copy`` exits 0, else why it did not. A missing ``uv``
+    (exit 127), a refusal of the runner and every nonzero exit are the same answer: not proven."""
+    try:
+        res = runner.run(retire_copy_argv(worktree, annotate), cwd=cwd)
+    except RefusedCommand as exc:
+        return f"refused: {exc}"
+    if res.returncode == 0:
+        return None
+    try:
+        said = json.loads(res.stdout).get("reason")
+    except (ValueError, TypeError, AttributeError):
+        said = None
+    return f"retire-copy exit {res.returncode}: {said or _first_line(res.stderr) or 'no reason given'}"
+
+
+def _ledger_guard(
+    runner: Runner,
+    cwd: str,
+    held: list[Any],
+    worktree: str,
+    digests: Mapping[str, str],
+) -> str | None:
+    """The final compare of the decision ledger, called by ``remove_worktree`` after its re-check.
+
+    Runs the retire copy again (a line appended after the first call reaches the mirror), and then,
+    with that process finished, takes an exclusive ``flock`` on the ledger's lock file, which every
+    writer takes: a writer now waits ten seconds and gets ``lock_timeout``, so no line reaches a
+    source before the removal. The locks go into ``held`` for the caller to release after the
+    removal. Refuses (returns the reason) unless every ``.jsonl`` file of the folder was saved and is
+    still what was saved. Standard library only; this script cannot import the package.
+    """
+    import fcntl
+
+    why = _retire_copy(runner, worktree, cwd)
+    if why:
+        return f"ledger not copied: {why}"
+    folder = os.path.join(worktree, LEDGER_DIR)
+    lock_path = os.path.join(folder, LEDGER_LOCK)
+    if os.path.lexists(lock_path):
+        handle = open(lock_path, "a")
+        held.append(handle)  # closed by the caller even when the lock is not taken
+        deadline = time.monotonic() + LEDGER_LOCK_WAIT_S
+        while True:
+            try:
+                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
+                break
+            except OSError:
+                if time.monotonic() >= deadline:
+                    return f"ledger lock {lock_path} is held by a writer"
+                time.sleep(0.05)
+    for name in sorted(os.listdir(folder)):
+        if not name.endswith(".jsonl"):
+            continue
+        rel = os.path.join(LEDGER_DIR, name)
+        if rel not in digests:
+            return f"{rel} was not in the saved copy"
+        if _safe_sha(os.path.join(worktree, rel)) != digests[rel]:
+            return f"{rel} changed after the save"
+    return None
+
+
 def _apply_removal(
     runner: Runner,
     cfg: Mapping[str, object],
@@ -4851,22 +4982,46 @@ def _apply_removal(
 ) -> tuple[str, str, str]:
     """(status, reason, saved copy cell) for one removable worktree under --apply.
 
-    ``reason`` is the --as label of ``retire``; ``prune`` never passes one."""
+    ``reason`` is the --as label of ``retire``; ``prune`` never passes one.
+
+    A worktree whose ``.dev/decisions`` holds a ledger source first has it copied to its mirror
+    in the Coordinator checkout (``superclaude asks retire-copy``); a nonzero exit fails the removal
+    before the save. ``remove_worktree`` makes the final copy and compare (``_ledger_guard``) just
+    before it clears anything, and the ``source_retired`` lines are written after a confirmed removal."""
     if entry.pr is None and reason is None:
         return "failed", "no merged pull request to remove it under", ""
-    if not locks.acquire(entry.inp.facts.worktree.repo_path):
+    wt = entry.inp.facts.worktree
+    if not locks.acquire(wt.repo_path):
         if locks.error:
             return "failed", locks.error, ""
         return "kept", "another run holds the lock", ""
+    ledger = _has_ledger(wt.path)
+    # the ledger locks, kept from the final compare to the end of the removal
+    held: list[Any] = []
+    if ledger:
+        why = _retire_copy(runner, wt.path, wt.repo_path)
+        if why:
+            return "failed", f"ledger not copied: {why}", ""
+    guard = (
+        functools.partial(_ledger_guard, runner, wt.repo_path, held) if ledger else None
+    )
     try:
         done = remove_worktree(
             runner, entry.inp, entry.pr, str(cfg["evidence_dir"]),
-            str(cfg["evidence_repo"]), proc_root, note, reason,
+            str(cfg["evidence_repo"]), proc_root, note, reason, guard,
         )  # fmt: skip
     except (OSError, RefusedCommand) as exc:
         return "failed", f"{type(exc).__name__} while removing", ""
+    finally:
+        for handle in held:
+            handle.close()  # closing drops the lock
     cell = "saved and checked" if done.verified else ""
     reason = done.reason or f"branch {done.branch}"
+    if ledger and done.status == "removed":
+        # the worktree is gone and cannot be put back, so a failed annotation is said, not undone
+        why = _retire_copy(runner, wt.path, wt.repo_path, annotate=True)
+        if why:
+            reason += f"; source_retired lines not written ({why})"
     return done.status, reason, cell
 
 
diff --git a/src/superclaude/cli/asks/commands.py b/src/superclaude/cli/asks/commands.py
index a339a0e58..1f05ed27b 100644
--- a/src/superclaude/cli/asks/commands.py
+++ b/src/superclaude/cli/asks/commands.py
@@ -17,6 +17,7 @@ from superclaude.cli.sweep import probes
 
 from . import module as ask_module
 from . import net, relay, store
+from .decision_commands import repair_command, retire_copy_command
 from .policy import ASK_CONTROL, checked_runner
 
 # The control-plane runner: checks the argv against ``ASK_CONTROL``, then calls ``orca_runner`` as
@@ -166,3 +167,8 @@ def net_status_command() -> None:
         listed == "absent" or (listed == "present" and result["enabled"] is False)
     ) and result["lapsed"] is False
     sys.exit(0 if healthy else 1)
+
+
+# The decision ledger's commands (issue 989) live in ``decision_commands.py``.
+asks_group.add_command(repair_command)
+asks_group.add_command(retire_copy_command)
diff --git a/src/superclaude/cli/asks/decision_commands.py b/src/superclaude/cli/asks/decision_commands.py
new file mode 100644
index 000000000..64dcb0205
--- /dev/null
+++ b/src/superclaude/cli/asks/decision_commands.py
@@ -0,0 +1,83 @@
+"""The ``superclaude asks`` commands of the outstanding-decision ledger (issue 989).
+
+``retire-copy`` is run by ``scripts/worktree_cleanup.py`` before a worktree is removed (and, with
+``--annotate``, after it); ``repair`` is the operator repair of a damaged source. Both are thin
+wrappers: the work is in ``decision_store`` and its result maps to an exit code here. They are
+registered on ``asks_group`` by ``commands.py``.
+"""
+
+from __future__ import annotations
+
+import json
+import sys
+from pathlib import Path
+
+import click
+
+from superclaude.cli.engine.state import LOCK_TIMEOUT_SECONDS
+
+from . import decision_store
+
+# Read when a command runs, so a test can shorten the wait for a busy lock.
+LOCK_TIMEOUT_S: float = LOCK_TIMEOUT_SECONDS
+
+
+def _say(**fields: object) -> None:
+    click.echo(json.dumps(fields, indent=1, default=str))
+
+
+@click.command("retire-copy")
+@click.argument("worktree", type=click.Path(path_type=Path))
+@click.option(
+    "--annotate",
+    is_flag=True,
+    help="After the removal: append one source_retired line per still-open ask of that worktree.",
+)
+def retire_copy_command(worktree: Path, annotate: bool) -> None:
+    """Copy a worktree's ledger sources to their mirrors and say whether they are equal.
+
+    Run by scripts/worktree_cleanup.py before it removes WORKTREE. Exit 0: every source equals its
+    mirror (or there is no source). Exit 2: a source and its mirror differ. Exit 3: it could not tell
+    (no single Coordinator checkout, a busy lock, an I/O error); nothing is proven, so nothing may
+    be removed on the strength of it.
+    """
+    result = decision_store.retire_copy(
+        worktree,
+        annotate=annotate,
+        git_runner=decision_store.default_git_runner,  # looked up now, so a test can replace it
+        lock_timeout=LOCK_TIMEOUT_S,
+    )
+    _say(
+        status={0: "equal", 2: "differs", 3: "failed"}[result.code],
+        reason=result.reason,
+        detail=result.detail,
+        annotated=result.annotated,
+    )
+    sys.exit(result.code)
+
+
+@click.command("repair")
+@click.argument("source", type=click.Path(path_type=Path))
+@click.argument("evidence_dir", type=click.Path(path_type=Path))
+def repair_command(source: Path, evidence_dir: Path) -> None:
+    """Repair a damaged ledger SOURCE and keep the original bytes in EVIDENCE_DIR.
+
+    Never runs by itself. Exit 0: repaired. Exit 2: refused, nothing changed (the source is not
+    damaged or does not exist, holds a line of a newer format, or is a symlink or on a network disk).
+    Exit 3: failed, not acknowledged; when "changed" is true the source was already replaced and
+    "evidence_copy" holds the original bytes.
+    """
+    result = decision_store.repair(
+        source, original_copy_dir=evidence_dir, lock_timeout=LOCK_TIMEOUT_S
+    )
+    _say(
+        status=result.status,
+        reason=result.reason,
+        detail=result.detail,
+        evidence_copy=result.evidence_copy,
+        valid_bytes=result.valid_bytes,
+        replayed=result.replayed,
+        skipped=list(result.skipped),
+        changed=result.changed,
+    )
+    sys.exit({"repaired": 0, "refused": 2}.get(result.status, 3))
diff --git a/src/superclaude/cli/asks/decision_store.py b/src/superclaude/cli/asks/decision_store.py
index 37979a4b6..f7f998b97 100644
--- a/src/superclaude/cli/asks/decision_store.py
+++ b/src/superclaude/cli/asks/decision_store.py
@@ -8,6 +8,8 @@ rewrites a byte: a source only grows. ``read_source`` streams a source and repor
 the Coordinator checkout from ``git worktree list`` (requirements 6.1, 6.2). ``copy_mirror`` keeps
 each worktree source's byte mirror in the Coordinator folder (requirements 6.7 steps 1, 2 and 5).
 ``repair`` is the one operator-run function that replaces a source (requirements 6.8); no tick calls it.
+``retire_copy`` is the last copy before ``scripts/worktree_cleanup.py`` removes a worktree, and the
+writer of the ``source_retired`` lines (requirements 6.7 steps 3 and 4).
 """
 
 from __future__ import annotations
@@ -1140,3 +1142,156 @@ def repair(
         return RepairResult("failed", "lock_timeout")
     except OSError as exc:
         return RepairResult("failed", "io_error", f"{type(exc).__name__}: {exc}")
+
+
+# ----------------------------------------------------------------- retire copy
+
+RETIRE_BY = "retire"  # the ``by`` of a ``source_retired`` line
+# The exit codes of ``asks retire-copy``.
+RETIRE_EQUAL = 0
+RETIRE_DIFFERS = 2
+RETIRE_FAILED = 3
+_NO_BUDGET = 86400.0  # the retire path is not under the engine tick's time budget
+
+
+@dataclass(frozen=True)
+class RetireResult:
+    """What ``retire_copy`` found, for the ``asks retire-copy`` command to map to an exit code.
+
+    ``code`` is ``RETIRE_EQUAL`` (0: every ledger source of the worktree equals its mirror, meaning
+    every source byte through its last LF; an unterminated final fragment is neither copied nor
+    compared), ``RETIRE_DIFFERS`` (2: a source and its mirror differ, ``reason`` ``mirror_diverged``,
+    for example a diverged mirror) or ``RETIRE_FAILED`` (3: nothing was proven; ``reason`` is the
+    Coordinator lookup token, ``lock_timeout``, ``io_error`` or another ``CopyResult`` token, or the
+    refusal of an annotation line). ``annotated`` counts the ``source_retired`` lines this call wrote.
+    """
+
+    code: int
+    reason: str | None = None
+    detail: str | None = None
+    annotated: int = 0
+
+    @property
+    def ok(self) -> bool:
+        return self.code == RETIRE_EQUAL
+
+
+def _ledger_names(worktree: Path) -> list[str]:
+    """The names of the ``.jsonl`` files in ``<worktree>/.dev/decisions`` (a missing folder has none)."""
+    try:
+        found = os.listdir(worktree / DECISIONS_DIR)
+    except OSError:
+        return []
+    return sorted(n[: -len(".jsonl")] for n in found if n.endswith(".jsonl"))
+
+
+def _annotate_retired(
+    worktree: Path,
+    coordinator: Checkout,
+    git_runner: GitRunner,
+    lookup_root: Path,
+    now: datetime | None,
+) -> RetireResult:
+    """Append one ``source_retired`` line to ``Coordinator.jsonl`` for each still-open ask whose
+    ``asked`` line is in a mirror of this worktree (requirements 6.7 step 4).
+
+    The fold reads the mirrors of the worktree (its own folder may be gone), the other registered
+    sources and ``Coordinator.jsonl``. The ``event_id`` is ``source_retired:<ask_id>:<source>``, so a
+    second call finds the line and writes nothing; ``retired_at`` is taken only for a line not yet there.
+    """
+    # decision_fold imports this module, so it cannot be imported at module level.
+    from .decision_fold import fold
+
+    registered = registered_sources(git_runner, lookup_root)
+    if isinstance(registered, Failure):
+        return RetireResult(RETIRE_FAILED, registered.reason)
+    mirrors = coordinator.mirrors_of(worktree.name)
+    pairs = [(m.name, read_source(m)) for m in mirrors]
+    pairs += [
+        (s.name, read_registered(s, coordinator))
+        for s in registered
+        if s.root != coordinator.root and s.root != worktree
+    ]
+    pairs.append((COORDINATOR_SOURCE, read_source(coordinator.source_path)))
+    names = {m.name for m in mirrors}
+    rows = [r for r in fold(pairs).outstanding if r.source in names]
+    have = {e["event_id"] for e in read_source(coordinator.source_path).events}
+    stamp = iso_utc(now or utc_now())
+    written = 0
+    for row in rows:
+        event_id = build_event_id(
+            "source_retired", ask_id=row.ask_id, source=row.source
+        )
+        if event_id in have:
+            continue
+        done = append(
+            coordinator.source_path,
+            {
+                "event": "source_retired",
+                "event_id": event_id,
+                "ask_id": row.ask_id,
+                "at": stamp,
+                "source": row.source,
+                "retired_at": stamp,
+            },
+            by=RETIRE_BY,
+        )
+        if not done.ok:
+            return RetireResult(
+                RETIRE_FAILED, done.reason or "append_failed", done.detail, written
+            )
+        written += done.status == "appended"
+    return RetireResult(RETIRE_EQUAL, annotated=written)
+
+
+def retire_copy(
+    worktree: Path | str,
+    *,
+    annotate: bool = False,
+    git_runner: GitRunner = default_git_runner,
+    root: Path | str | None = None,
+    lock_timeout: float = LOCK_TIMEOUT_SECONDS,
+    now: datetime | None = None,
+) -> RetireResult:
+    """The last copy before a worktree is retired, and the check that its mirrors are equal
+    (requirements 6.7 steps 3 and 4).
+
+    Runs ``copy_mirror`` for every ``<worktree>/.dev/decisions/*.jsonl`` against the Coordinator
+    checkout (found as the tick finds it, through ``git worktree list``) with a time argument that
+    never runs out: the retire path is not under the tick's budget. A copy that is ``copied`` or
+    ``current`` leaves the mirror equal to the committed bytes of its source; a mirror that is kept
+    because it is not a byte prefix gives ``RETIRE_DIFFERS``; a failed lookup, a busy lock, an I/O
+    error or a refused copy gives ``RETIRE_FAILED``. A worktree with no ledger source is equal and
+    needs no lookup. With ``annotate`` (after the removal, so the worktree folder may be gone) one
+    ``source_retired`` line per still-open ask of the worktree's mirrors is appended, once each.
+    ``root`` is where the git reads run when the worktree folder no longer exists.
+    """
+    wt = Path(worktree).absolute()
+    names = _ledger_names(wt)
+    if not names and not annotate:
+        return RetireResult(RETIRE_EQUAL)
+    lookup_root = wt if wt.is_dir() else Path(root) if root else Path.cwd()
+    coordinator = coordinator_checkout(git_runner, lookup_root)
+    if isinstance(coordinator, Failure):
+        return RetireResult(RETIRE_FAILED, coordinator.reason)
+    if names and wt.resolve() == coordinator.root.resolve():
+        # the Coordinator checkout's folder is the roll-up itself, never a source to retire
+        return RetireResult(RETIRE_FAILED, "coordinator_checkout")
+    copies = [
+        copy_mirror(
+            Source(name, wt),
+            coordinator,
+            lambda: _NO_BUDGET,
+            lock_timeout=lock_timeout,
+            now=now,
+        )
+        for name in names
+    ]
+    failed = [c for c in copies if c.status in ("failed", "pending")]
+    if failed:
+        return RetireResult(RETIRE_FAILED, failed[0].reason or "io_error")
+    if any(c.status == "diverged" for c in copies):
+        return RetireResult(RETIRE_DIFFERS, MIRROR_DIVERGED)
+    if annotate:
+        return _annotate_retired(wt, coordinator, git_runner, lookup_root, now)
+    return RetireResult(RETIRE_EQUAL)
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 9ff999946..92cf45d9f 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -993,20 +993,26 @@ def test_the_retire_command_exits_1_when_the_job_cannot_be_removed(monkeypatch):
     assert result.exit_code == 1 and json.loads(result.output)["status"] == "failed"
 
 
-def test_the_asks_group_has_the_relay_retire_and_status_commands_only():
-    assert set(commands.asks_group.commands) == {"relay", "retire-net", "net-status"}
+def test_the_asks_group_has_the_relay_retire_status_repair_and_retire_copy_commands_only():
+    assert set(commands.asks_group.commands) == {
+        "relay",
+        "retire-net",
+        "net-status",
+        "repair",
+        "retire-copy",
+    }
 
 
 def test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names():
-    """Issue 1399: `superclaude asks --help` (through the real main group) lists the three commands the
-    user guides name, and no `install-net`."""
+    """Issue 1399, extended by issue 989: `superclaude asks --help` (through the real main group) lists
+    the commands the user guides name, and no `install-net`."""
     from superclaude.cli.main import main
 
     result = CliRunner().invoke(main, ["asks", "--help"])
     assert result.exit_code == 0, result.output
     block = result.output.split("Commands:", 1)[1]
     names = sorted(ln.split()[0] for ln in block.splitlines() if ln.startswith("  "))
-    assert names == ["net-status", "relay", "retire-net"]
+    assert names == ["net-status", "relay", "repair", "retire-copy", "retire-net"]
 
 
 def test_net_status_reports_a_leftover_job_and_a_lapsed_scan():
diff --git a/tests/asks/test_decision_rollup.py b/tests/asks/test_decision_rollup.py
index fe1f20e53..2b1f3f0aa 100644
--- a/tests/asks/test_decision_rollup.py
+++ b/tests/asks/test_decision_rollup.py
@@ -1,5 +1,5 @@
-"""The streaming reader, the source lookups, the mirror copy and the operator repair of the decision
-ledger (issue 989, Tasks 3, 15 and 16).
+"""The streaming reader, the source lookups, the mirror copy, the operator repair, the retire copy
+and the ``source_retired`` lines of the decision ledger (issue 989, Tasks 3, 15, 16 and 17).
 
 Every test writes under ``tmp_path``; the ``root`` fixture asserts it (M-7). The git reads are
 made by a fake runner, except one test that runs the real runner on a throwaway repository. The
@@ -13,6 +13,7 @@ import errno
 import hashlib
 import json
 import os
+import shutil
 import stat
 import subprocess
 import time
@@ -20,10 +21,12 @@ from datetime import datetime, timezone
 from pathlib import Path
 
 import pytest
+from click.testing import CliRunner
 
-from superclaude.cli.asks import decision_ingest
+from superclaude.cli.asks import decision_commands, decision_ingest
 from superclaude.cli.asks import decision_store as ds
 from superclaude.cli.asks import module as ask_module
+from superclaude.cli.asks.commands import asks_group
 from superclaude.cli.asks.decision_fold import fold
 from superclaude.cli.asks.decision_record import (
     MAX_EVENT_BYTES,
@@ -1569,3 +1572,378 @@ def test_nothing_in_the_module_or_the_tick_calls_the_repair():
         and call.search(path.read_text(encoding="utf-8"))
     ]
     assert callers == []
+
+
+# ---- the retire copy and the source_retired lines (requirements 6.7 steps 3 and 4, Task 17)
+
+
+def retire_git(world: World, *, listed: bool = True) -> FakeGit:
+    """The git reads of the retire copy: the Coordinator checkout, and the worktree while it exists."""
+    entries = [(world.coord.root, "Coordinator")]
+    if listed:
+        entries.append((world.src.root, "ironbelly/issue-989"))
+    return FakeGit(porcelain(*entries))
+
+
+def diverged_mirror(world: World) -> bytes:
+    """Bytes for the mirror of ``world.src`` that keep its first line and are not a prefix of it."""
+    first = world.src.path.read_bytes().split(b"\n", 1)[0] + b"\n"
+    return first + b'{"not":"in the source"}\n'
+
+
+def test_a_worktree_with_no_ledger_source_is_equal_and_nothing_is_looked_up(world):
+    git = retire_git(world)
+
+    got = ds.retire_copy(world.src.root, git_runner=git)
+
+    assert (got.code, got.ok, got.reason, got.annotated) == (0, True, None, 0)
+    assert git.seen == [] and not world.coord.folder.exists()
+    world.src.path.parent.mkdir(parents=True)  # a folder with no .jsonl file in it
+    (world.src.path.parent / "notes.txt").write_text("not a ledger\n")
+    assert ds.retire_copy(world.src.root, git_runner=git).code == 0 and git.seen == []
+
+
+def test_retire_copy_copies_every_source_and_is_equal_when_the_mirror_equals_the_committed_bytes(
+    world,
+):
+    world.grow(0, 1)
+    second = Source(
+        "issue-7", world.src.root
+    ).path  # a second source in the same worktree
+    assert append(second, asked(5), by=BY).ok
+    git = retire_git(world)
+
+    got = ds.retire_copy(world.src.root, git_runner=git)
+
+    assert (got.code, got.reason) == (0, None)
+    assert world.mirror.read_bytes() == world.src.path.read_bytes()
+    assert (world.coord.folder / "issue-7.jsonl").read_bytes() == second.read_bytes()
+    # the lookup used the worktree as its root
+    assert git.seen[0][:2] == ["-C", str(world.src.root)]
+    held = world.mirror.stat().st_mtime_ns
+    assert ds.retire_copy(world.src.root, git_runner=git).code == 0
+    assert world.mirror.stat().st_mtime_ns == held  # equal: nothing is written again
+
+
+def test_retire_copy_equality_is_committed_bytes_and_an_unterminated_fragment_is_not_compared(
+    world,
+):
+    world.grow(0)
+    committed = world.src.path.read_bytes()
+    with open(world.src.path, "ab") as handle:
+        handle.write(b'{"v":1,"event":"ask')  # a crash in the middle of a line
+
+    got = ds.retire_copy(world.src.root, git_runner=retire_git(world))
+
+    assert got.code == 0 and world.mirror.read_bytes() == committed
+    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 0
+
+
+def test_retire_copy_refuses_while_source_and_mirror_differ_and_succeeds_when_equal(
+    world,
+):
+    world.grow(0, 1)
+    world.coord.folder.mkdir(parents=True)
+    world.mirror.write_bytes(diverged_mirror(world))
+    held = world.mirror.read_bytes()
+
+    got = ds.retire_copy(world.src.root, git_runner=retire_git(world))
+
+    assert (got.code, got.reason, got.ok) == (2, "mirror_diverged", False)
+    assert (
+        world.mirror.read_bytes() == held
+    )  # a mirror that is not a byte prefix is kept
+    # a mirror longer than its source differs too
+    world.mirror.write_bytes(world.src.path.read_bytes() + b'{"extra":"line"}\n')
+    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 2
+    world.mirror.unlink()
+    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 0
+    assert world.mirror.read_bytes() == world.src.path.read_bytes()
+
+
+def test_retire_copy_fails_when_it_cannot_tell(world, monkeypatch):
+    world.grow(0)
+    no_coordinator = FakeGit(porcelain((world.src.root, "ironbelly/issue-989")))
+    assert ds.retire_copy(world.src.root, git_runner=no_coordinator).reason == (
+        "coordinator_checkout_missing"
+    )
+    assert ds.retire_copy(world.src.root, git_runner=FakeGit(1)) == ds.RetireResult(
+        3, "worktree_list_failed"
+    )
+    with ds.locked(world.src.path, ds.LOCK_NAME):  # a writer holds the source lock
+        busy = ds.retire_copy(
+            world.src.root, git_runner=retire_git(world), lock_timeout=0.2
+        )
+    assert (busy.code, busy.reason) == (3, "lock_timeout")
+    world.coord.folder.mkdir(parents=True)
+    with ds.locked(
+        world.coord.source_path, ds.LOCK_NAME
+    ):  # the destination folder is busy
+        busy = ds.retire_copy(
+            world.src.root, git_runner=retire_git(world), lock_timeout=0.2
+        )
+    assert (busy.code, busy.reason) == (3, "lock_timeout")
+    assert not world.mirror.exists()  # nothing was proven, nothing was written
+    # a symlinked mirror is refused, never written through
+    target = world.coord.folder / "elsewhere"
+    target.write_text("x")
+    world.mirror.symlink_to(target)
+    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 3
+    assert target.read_text() == "x"
+    # a disk fault is a failure, not a "differs"
+    world.mirror.unlink()
+
+    def fault(*args, **kw):
+        raise OSError(errno.EIO, "disk gone")
+
+    monkeypatch.setattr(ds, "_replace", fault)
+    failed = ds.retire_copy(world.src.root, git_runner=retire_git(world))
+    assert (failed.code, failed.reason) == (3, "io_error")
+
+
+def test_the_coordinator_checkout_itself_is_never_retired(world):
+    assert append(world.coord.source_path, asked(0), by=BY).ok
+    git = FakeGit(porcelain((world.coord.root, "Coordinator")))
+
+    got = ds.retire_copy(world.coord.root, git_runner=git)
+
+    assert (got.code, got.reason) == (3, "coordinator_checkout")
+
+
+def test_source_retired_is_written_once_per_still_open_ask_and_only_after_the_removal(
+    world,
+):
+    world.grow(0, 1, 2, 3)
+    assert append(world.src.path, answer_for(1), by="coordinator:main").ok
+    # ask 2 is answered by the owner in the Coordinator's own source, not in the worktree's
+    assert append(world.coord.source_path, answer_for(2), by="coordinator:main").ok
+    held_before = world.coord.source_path.read_bytes()
+
+    first = ds.retire_copy(world.src.root, git_runner=retire_git(world), now=STAMP_NOW)
+
+    assert (first.code, first.annotated) == (
+        0,
+        0,
+    )  # the copy before the removal writes none
+    assert world.coord.source_path.read_bytes() == held_before
+    shutil.rmtree(world.src.root)  # the removal
+
+    got = ds.retire_copy(
+        world.src.root,
+        annotate=True,
+        git_runner=retire_git(world, listed=False),
+        root=world.coord.root,
+        now=STAMP_NOW,
+    )
+
+    assert (got.code, got.annotated) == (0, 2)
+    events = [
+        e for e in read_source(world.coord.source_path).events
+        if e["event"] == "source_retired"
+    ]  # fmt: skip
+    assert [e["ask_id"] for e in events] == [asked(n)["ask_id"] for n in (0, 3)]
+    stamp = "2026-12-18T10:15:00Z"
+    for e in events:
+        assert (e["by"], e["source"], e["at"], e["retired_at"]) == (
+            "retire",
+            "issue-989.jsonl",
+            stamp,
+            stamp,
+        )
+        assert e["event_id"] == f"source_retired:{e['ask_id']}:issue-989.jsonl"
+    # a second call finds the same event ids and writes nothing new, whatever the time is
+    held = world.coord.source_path.read_bytes()
+    later = datetime(2026, 12, 19, 8, 0, 0, tzinfo=timezone.utc)
+    again = ds.retire_copy(
+        world.src.root,
+        annotate=True,
+        git_runner=retire_git(world, listed=False),
+        root=world.coord.root,
+        now=later,
+    )
+    assert (again.code, again.annotated) == (0, 0)
+    assert world.coord.source_path.read_bytes() == held
+    # the mirror is still read as complete history, and the open asks stay open (only the owner closes)
+    after = fold(
+        [
+            ("issue-989.jsonl", read_source(world.mirror)),
+            ("Coordinator", read_source(world.coord.source_path)),
+        ]
+    )
+    assert after.complete and after.problems == []
+    assert [r.ask_id for r in after.outstanding] == [asked(n)["ask_id"] for n in (0, 3)]
+    assert sorted(r.ask_id for r in after.resolved) == sorted(
+        asked(n)["ask_id"] for n in (1, 2)
+    )
+
+
+def test_source_retired_is_not_written_when_the_mirror_differs_or_nothing_can_be_read(
+    world,
+):
+    world.grow(0)
+    world.coord.folder.mkdir(parents=True)
+    world.mirror.write_bytes(diverged_mirror(world))
+
+    got = ds.retire_copy(
+        world.src.root, annotate=True, git_runner=retire_git(world), now=STAMP_NOW
+    )
+
+    assert got.code == 2 and got.annotated == 0 and not world.coord.source_path.exists()
+    world.mirror.unlink()
+    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 0
+    shutil.rmtree(world.src.root)
+    lost = ds.retire_copy(
+        world.src.root, annotate=True, git_runner=FakeGit(1), root=world.coord.root
+    )
+    assert (lost.code, lost.reason) == (3, "worktree_list_failed")
+    assert not world.coord.source_path.exists()
+
+
+def test_a_refused_source_retired_line_is_a_failure(world, root):
+    world.grow(0)
+    assert ds.retire_copy(world.src.root, git_runner=retire_git(world)).code == 0
+    shutil.rmtree(world.src.root)
+    elsewhere = root / "elsewhere.jsonl"
+    elsewhere.write_text("")
+    world.coord.source_path.symlink_to(
+        elsewhere
+    )  # the roll-up file may not be a symlink
+
+    got = ds.retire_copy(
+        world.src.root,
+        annotate=True,
+        git_runner=retire_git(world, listed=False),
+        root=world.coord.root,
+    )
+
+    assert (got.code, got.reason, got.annotated) == (3, "symlink", 0)
+    assert elsewhere.read_bytes() == b""
+
+
+# ---- the two commands (Task 17)
+
+
+def run_repair(source: Path, evidence: Path):
+    return CliRunner().invoke(asks_group, ["repair", str(source), str(evidence)])
+
+
+def test_asks_repair_exits_0_for_a_damaged_source_and_keeps_the_original_bytes(
+    world, evidence_dir
+):
+    build_ledger(
+        world.src.path, damaged_items(2)
+    )  # a damaged line, raw bytes ending in LF
+    original = world.src.path.read_bytes()
+    prefix = b"".join(original.splitlines(keepends=True)[:2])
+    assert original.endswith(b"\n") and read_source(world.src.path).damage != []
+
+    result = run_repair(world.src.path, evidence_dir)
+
+    assert result.exit_code == 0, result.output
+    said = json.loads(result.output)
+    assert (said["status"], said["reason"], said["changed"]) == ("repaired", None, True)
+    assert said["valid_bytes"] == len(prefix) and said["replayed"] == 3
+    [kept] = evidence_dir.iterdir()
+    assert said["evidence_copy"] == str(kept) and kept.read_bytes() == original
+    assert world.src.path.read_bytes().startswith(prefix)
+    events = events_of(world.src.path)
+    assert events[-1]["event"] == "repaired" and events[-1]["by"] == "repair"
+    assert events[-1]["evidence_copy"] == str(kept)
+    assert open_ids(world.src.path) == [asked(n)["ask_id"] for n in (0, 2, 3)]
+
+
+def test_asks_repair_exit_2_is_the_refusal_of_repair_not_a_usage_error(
+    world, evidence_dir, root
+):
+    build_ledger(world.src.path, [("ok", e) for e in good_events()])
+    held = world.src.path.read_bytes()
+    folder = sorted(p.name for p in world.src.path.parent.iterdir())
+
+    result = run_repair(world.src.path, evidence_dir)
+
+    assert result.exit_code == 2
+    said = json.loads(
+        result.output
+    )  # the JSON of the refusal, which a usage error never prints
+    assert (said["status"], said["reason"], said["changed"]) == (
+        "refused",
+        "not_damaged",
+        False,
+    )
+    assert "Usage:" not in result.output and said["evidence_copy"] is None
+    assert world.src.path.read_bytes() == held and not evidence_dir.exists()
+    assert sorted(p.name for p in world.src.path.parent.iterdir()) == folder
+    # a source that does not exist is the same refusal, not a Click error
+    missing = run_repair(root / "no-such-folder" / "x.jsonl", evidence_dir)
+    assert (
+        missing.exit_code == 2 and json.loads(missing.output)["reason"] == "not_damaged"
+    )
+    assert not evidence_dir.exists()
+    # a real usage error is also 2, and is told apart by what it prints
+    usage = CliRunner().invoke(asks_group, ["repair", str(world.src.path)])
+    assert usage.exit_code == 2 and "Usage:" in usage.output
+
+
+def test_asks_repair_exit_3_for_an_unwritable_evidence_directory_and_for_a_busy_lock(
+    world, root, monkeypatch
+):
+    build_ledger(world.src.path, damaged_items(2))
+    held = world.src.path.read_bytes()
+    folder = sorted(p.name for p in world.src.path.parent.iterdir())
+    blocker = root / "not-a-folder"
+    blocker.write_text("a file where the evidence folder would go")
+
+    result = run_repair(world.src.path, blocker / "evidence")
+
+    assert result.exit_code == 3
+    said = json.loads(result.output)
+    assert (said["status"], said["reason"], said["changed"]) == (
+        "failed",
+        "evidence_unwritable",
+        False,
+    )  # no success was acknowledged
+    assert world.src.path.read_bytes() == held  # byte-identical
+    assert sorted(p.name for p in world.src.path.parent.iterdir()) == folder
+    assert blocker.read_text() == "a file where the evidence folder would go"
+    # separately: a lock held past its timeout
+    monkeypatch.setattr(decision_commands, "LOCK_TIMEOUT_S", 0.2)
+    evidence = root / "evidence"
+    with ds.locked(world.src.path, ds.LOCK_NAME):
+        busy = run_repair(world.src.path, evidence)
+    assert busy.exit_code == 3
+    said = json.loads(busy.output)
+    assert (said["status"], said["reason"], said["changed"]) == (
+        "failed",
+        "lock_timeout",
+        False,
+    )
+    assert world.src.path.read_bytes() == held and not evidence.exists()
+
+
+def test_asks_retire_copy_exit_codes_and_its_output(world, root, monkeypatch):
+    # no ledger source: equal, and no git is read (the folder is not even a repository)
+    plain = root / "plain"
+    plain.mkdir()
+    result = CliRunner().invoke(asks_group, ["retire-copy", str(plain)])
+    assert result.exit_code == 0
+    assert json.loads(result.output) == {
+        "status": "equal",
+        "reason": None,
+        "detail": None,
+        "annotated": 0,
+    }
+    # a source that no git can place: it could not be told, which is not "equal" (exit 3)
+    assert append(world.src.path, asked(0), by=BY).ok
+    result = CliRunner().invoke(asks_group, ["retire-copy", str(world.src.root)])
+    assert result.exit_code == 3 and json.loads(result.output)["status"] == "failed"
+    assert not world.coord.folder.exists()  # nothing was copied
+    # the mirror differs: exit 2; equal after it is gone: exit 0
+    monkeypatch.setattr(ds, "default_git_runner", retire_git(world))
+    world.coord.folder.mkdir(parents=True)
+    world.mirror.write_bytes(diverged_mirror(world))
+    differs = CliRunner().invoke(asks_group, ["retire-copy", str(world.src.root)])
+    assert differs.exit_code == 2
+    assert json.loads(differs.output)["reason"] == "mirror_diverged"
+    world.mirror.unlink()
+    equal = CliRunner().invoke(asks_group, ["retire-copy", str(world.src.root)])
+    assert equal.exit_code == 0 and json.loads(equal.output)["status"] == "equal"
diff --git a/tests/worktree_cleanup/test_retire_copy.py b/tests/worktree_cleanup/test_retire_copy.py
new file mode 100644
index 000000000..67a650894
--- /dev/null
+++ b/tests/worktree_cleanup/test_retire_copy.py
@@ -0,0 +1,634 @@
+"""The ledger's retire copy in scripts/worktree_cleanup.py (issue 989, Task 17).
+
+``retire`` and ``prune --apply`` copy a worktree's decision-ledger sources to their mirrors in the
+Coordinator checkout before anything is saved, copy and compare again right before the clear (review
+M-1), and write the ``source_retired`` lines only after the removal. The real script runs on
+throwaway repositories under ``tmp_path``; ``gh`` and ``orca`` answer from canned replies, and the
+canned ``uv`` reply runs the real ``asks retire-copy`` command in this process, in the folder the
+script gave it. Nothing here touches a real worktree.
+"""
+
+from __future__ import annotations
+
+import contextlib
+import json
+import os
+import shutil
+import stat
+import subprocess
+import sys
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.asks import decision_store as ds
+from superclaude.cli.asks.commands import asks_group
+from superclaude.cli.asks.decision_fold import fold
+from superclaude.cli.asks.decision_store import Checkout, Source, append, read_source
+from tests.asks.test_decision_append import BY, asked
+
+from .conftest import ROOT, SCRIPT, git_in, make_fake_proc
+from .test_facts import write
+from .test_verbs import World
+
+
+@pytest.fixture
+def world(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
+    for root in (throwaway_repo.root, tmp_path / "evidence-clone", tmp_path / "out"):
+        assert (
+            tmp_path.resolve() in root.resolve().parents
+        )  # every writable root is temporary (M-7)
+    return World(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)
+
+
+@contextlib.contextmanager
+def chdir(path):
+    old = os.getcwd()
+    os.chdir(path)
+    try:
+        yield
+    finally:
+        os.chdir(old)
+
+
+class Uv:
+    """The canned ``uv`` reply: the real ``asks retire-copy`` command, run in this process.
+
+    ``before[n]`` and ``after[n]`` are called around the n-th call (counted from 1); ``exits[n]``
+    replaces the exit code of the n-th call without running the command.
+    """
+
+    def __init__(self, wc, before=None, after=None, exits=None):
+        self.wc, self.calls, self.cwds = wc, [], []
+        self.before, self.after, self.exits = before or {}, after or {}, exits or {}
+
+    def __call__(self, argv, cwd):
+        self.calls.append(list(argv))
+        self.cwds.append(cwd)
+        n = len(self.calls)
+        if n in self.before:
+            self.before[n]()
+        if n in self.exits:
+            return self.wc.Result(self.exits[n], "", "canned failure")
+        with chdir(cwd):
+            ran = CliRunner().invoke(asks_group, argv[argv.index("retire-copy") :])
+        if n in self.after:
+            self.after[n]()
+        crashed = ran.exception if not isinstance(ran.exception, SystemExit) else None
+        return self.wc.Result(
+            ran.exit_code, ran.output, repr(crashed) if crashed else ""
+        )
+
+
+class Scene:
+    """A World plus a registered Coordinator checkout, a canned ``uv`` and ledger helpers."""
+
+    def __init__(self, world, tmp_path, **uv):
+        self.world, self.wc, self.tmp = world, world.wc, tmp_path
+        self.coord = world.repo.add_worktree(
+            "Coordinator"
+        )  # branch Coordinator, same origin
+        assert tmp_path.resolve() in self.coord.resolve().parents
+        self.uv = Uv(world.wc, **uv)
+        world.runner.replies["uv"] = self.uv
+
+    def worktree(self, name, *asks, state="MERGED"):
+        path = self.world.add(name, state=state)
+        for n in asks:
+            assert append(self.source(name), asked(n), by=BY).ok
+        return path
+
+    def source(self, name):
+        return self.world.paths[name] / ".dev" / "decisions" / f"{name}.jsonl"
+
+    def mirror(self, name):
+        return self.coord / ".dev" / "decisions" / f"{name}.jsonl"
+
+    @property
+    def coordinator_file(self):
+        return self.coord / ".dev" / "decisions" / "Coordinator.jsonl"
+
+    def retired(self):
+        return [
+            e for e in read_source(self.coordinator_file).events
+            if e["event"] == "source_retired"
+        ]  # fmt: skip
+
+    def saved(self, name):
+        found = list(Path(self.world.clone).rglob(f"files/.dev/decisions/{name}.jsonl"))
+        assert len(found) == 1, found
+        return found[0]
+
+    def diverge(self, name):
+        """A mirror that keeps its source's first line (so it is still that source's mirror) and then
+        holds bytes the source does not: it is not a byte prefix of the source."""
+        first = self.source(name).read_bytes().split(b"\n", 1)[0] + b"\n"
+        self.mirror(name).parent.mkdir(parents=True, exist_ok=True)
+        self.mirror(name).write_bytes(first + b'{"not":"in the source"}\n')
+
+    def commands(self, *words):
+        return [
+            i for i, c in enumerate(self.world.runner.commands)
+            if all(w in c.argv for w in words)
+        ]  # fmt: skip
+
+    def removed_nothing(self):
+        argvs = [c.argv for c in self.world.runner.commands]
+        return not any(
+            a[:2] == ["xargs", "-0"]
+            or a[1:3] == ["worktree", "remove"]
+            or a[1:3] == ["branch", "-d"]
+            or a[:3] == ["orca", "worktree", "rm"]
+            for a in argvs
+        )
+
+
+@pytest.fixture
+def scene(world, tmp_path):
+    return Scene(world, tmp_path)
+
+
+def run_verb(scene, verb, name):
+    if verb == "prune":
+        return scene.world.run("prune", "--apply")
+    return scene.world.run("retire", name, "--apply")
+
+
+# -- the allowlist ------------------------------------------------------------------------------------
+
+
+def test_the_runner_allows_exactly_the_retire_copy_command_of_its_own_checkout(
+    wc, never_run_runner, tmp_path
+):
+    own, wt = wc.own_checkout(), str(tmp_path / "wt")
+    assert own == str(ROOT) and Path(wc.__file__).resolve() == SCRIPT.resolve()
+    ok = ["uv", "run", "--project", own, "--no-sync", "superclaude", "asks", "retire-copy", wt]  # fmt: skip
+    assert wc.retire_copy_argv(wt) == ok
+    assert wc.retire_copy_argv(wt, True) == [*ok, "--annotate"]
+    never_run_runner.check_allowed(ok)
+    never_run_runner.check_allowed([*ok, "--annotate"])
+    other = str(tmp_path / "some-other-checkout")
+    refused = [
+        [*ok[:3], other, *ok[4:]],  # an installed or other checkout's superclaude
+        [*ok[:4], *ok[5:]],  # no --no-sync: uv could change the environment
+        [*ok, "--force"],
+        [*ok, "--annotate", "--annotate"],
+        [*ok[:8], "relative/path"],
+        [*ok[:8], str(tmp_path / ".." / "x")],
+        [*ok[:8], "--annotate"],
+        ["uv", "run", "python", "scripts/x.py"],
+        ["uv", "pip", "install", "x"],
+        ["uv", "run", "--project", own, "--no-sync", "superclaude", "asks", "repair", wt],
+        ["uv", "run", "--project", own, "--no-sync", "superclaude", "engine", "tick"],
+        ["uv"],
+    ]  # fmt: skip
+    for argv in refused:
+        with pytest.raises(wc.RefusedCommand):
+            never_run_runner.check_allowed(argv)
+
+
+# -- a worktree with no ledger source -------------------------------------------------------------
+
+
+@pytest.mark.parametrize("verb", ["retire", "prune"])
+def test_a_worktree_with_no_ledger_source_calls_nothing_and_is_unchanged(scene, verb):
+    path = scene.worktree("done")  # .dev/tasks/note.md only
+    assert not (path / ".dev" / "decisions").exists()
+
+    assert run_verb(scene, verb, "done") == 0
+
+    assert not path.exists() and scene.uv.calls == []
+    assert not any(c.argv[0] == "uv" for c in scene.world.runner.commands)
+    assert not scene.coordinator_file.exists() and not scene.mirror("done").exists()
+    assert (
+        not scene.removed_nothing()
+    )  # it was removed, with the same commands as before
+
+
+def test_a_decisions_folder_without_a_jsonl_file_calls_nothing(scene):
+    path = scene.worktree("done")
+    write(path / ".dev" / "decisions" / "notes.txt", "not a ledger\n")
+
+    assert scene.world.run("retire", "done", "--apply") == 0
+
+    assert not path.exists() and scene.uv.calls == []
+
+
+# -- retire and prune: refuse while they differ, succeed when equal --------------------------------
+
+
+@pytest.mark.parametrize("verb", ["retire", "prune"])
+def test_apply_refuses_while_source_and_mirror_differ(scene, verb, capsys):
+    path = scene.worktree("done", 0, 1)
+    scene.diverge("done")
+    held = scene.mirror("done").read_bytes()
+    before = scene.world.snapshot()
+
+    code = run_verb(scene, verb, "done")
+
+    assert code == 69  # a failed removal
+    shown = capsys.readouterr().out
+    assert "ledger not copied: retire-copy exit 2: mirror_diverged" in shown
+    assert path.exists() and scene.world.snapshot() == before
+    assert (
+        scene.mirror("done").read_bytes() == held
+    )  # a mirror that is not a prefix is kept
+    assert len(scene.uv.calls) == 1 and scene.uv.cwds == [str(scene.world.repo.main)]
+    # refused before the save and before anything is cleared
+    assert not any("push" in c.argv for c in scene.world.runner.commands)
+    assert scene.removed_nothing() and not scene.coordinator_file.exists()
+
+
+@pytest.mark.parametrize("verb", ["retire", "prune"])
+def test_apply_succeeds_when_equal_and_writes_source_retired_once_per_open_ask_after_the_removal(
+    wc, scene, verb, capsys
+):
+    path = scene.worktree("done", 0, 1, 2)
+    assert scene.world.run("list", out=False) == 0  # a dry run copies nothing
+    assert scene.uv.calls == [] and not scene.mirror("done").exists()
+    capsys.readouterr()
+
+    assert run_verb(scene, verb, "done") == 0
+
+    assert not path.exists()
+    own, wt = wc.own_checkout(), str(path)
+    assert scene.uv.calls == [
+        wc.retire_copy_argv(wt),  # before the save
+        wc.retire_copy_argv(wt),  # the final compare, inside the removal
+        wc.retire_copy_argv(wt, annotate=True),  # after the removal
+    ]
+    assert all(call[3] == own for call in scene.uv.calls)
+    main = str(scene.world.repo.main)
+    assert scene.uv.cwds == [main, main, main]
+    # the mirror is the committed copy of the source that was saved
+    assert scene.mirror("done").read_bytes() == scene.saved("done").read_bytes()
+    # source_retired only after the removal, one per still-open ask
+    verbs = [c.argv for c in scene.world.runner.commands]
+    removal = next(i for i, a in enumerate(verbs) if a[1:3] == ["worktree", "remove"])
+    annotate = max(scene.commands("--annotate"))
+    assert annotate > removal and scene.commands("--annotate") == [annotate]
+    events = scene.retired()
+    assert len(events) == 3 and {e["by"] for e in events} == {"retire"}
+    assert {e["source"] for e in events} == {"done.jsonl"}
+    assert sorted(e["ask_id"] for e in events) == sorted(
+        asked(n)["ask_id"] for n in (0, 1, 2)
+    )
+    assert all(
+        e["event_id"] == f"source_retired:{e['ask_id']}:done.jsonl" for e in events
+    )
+    assert {e["retired_at"] for e in events} == {e["at"] for e in events}
+    # a second annotation writes nothing new: the event ids are the same
+    held = scene.coordinator_file.read_bytes()
+    again = ds.retire_copy(path, annotate=True, root=scene.coord)
+    assert (again.code, again.annotated) == (0, 0)
+    assert scene.coordinator_file.read_bytes() == held
+    # the retired source is read as complete history and its asks stay open
+    after = fold(
+        [
+            ("done", read_source(scene.mirror("done"))),
+            ("Coordinator", read_source(scene.coordinator_file)),
+        ]
+    )
+    assert after.complete and len(after.outstanding) == 3
+    assert stat.S_IMODE(scene.coordinator_file.stat().st_mode) == 0o600
+
+
+# -- the final compare (review M-1) ------------------------------------------------------------------
+
+
+def test_append_after_precheck_reaches_mirror(scene):
+    path = scene.worktree("done", 0, 1)
+    late = asked(7)
+    scene.uv.after[1] = lambda: append(
+        scene.source("done"), late, by=BY
+    )  # after the pre-check
+
+    assert scene.world.run("retire", "done", "--apply") == 0
+
+    assert not path.exists()
+    mirror = read_source(scene.mirror("done"))
+    assert [e["ask_id"] for e in mirror.events] == [
+        asked(n)["ask_id"] for n in (0, 1, 7)
+    ]
+    # the second call carried it into the mirror, and the save holds the same bytes
+    assert scene.mirror("done").read_bytes() == scene.saved("done").read_bytes()
+    assert len(scene.uv.calls) == 3 and "--annotate" in scene.uv.calls[2]
+    assert len(scene.retired()) == 3  # the late ask is annotated too
+
+
+def test_writer_locked_out_until_removal(wc, scene):
+    assert (
+        wc.LEDGER_LOCK_WAIT_S == ds.LOCK_TIMEOUT_SECONDS == 10
+    )  # the writer's wait, and ours
+    path = scene.worktree("done", 0, 1)
+    held: dict = {}
+
+    def writer_during_the_clear(argv, cwd):
+        if argv[:2] == ["xargs", "-0"] and cwd == str(path):
+            held["before"] = wc.digest_of(str(scene.source("done")))
+            held["result"] = append(
+                scene.source("done"), asked(9), by=BY, lock_timeout=0.2
+            )
+            held["after"] = wc.digest_of(str(scene.source("done")))
+        return None  # the real clear runs
+
+    scene.world.runner.replies["xargs"] = writer_during_the_clear
+
+    assert scene.world.run("retire", "done", "--apply") == 0
+
+    assert not path.exists()
+    result = held["result"]
+    assert (result.status, result.reason, result.ok) == (
+        "refused",
+        "lock_timeout",
+        False,
+    )
+    assert result.retryable  # no acknowledgement, and the writer may try again
+    assert held["before"] == held["after"] == wc.digest_of(str(scene.saved("done")))
+    assert asked(9)["ask_id"] not in [
+        e["ask_id"] for e in read_source(scene.mirror("done")).events
+    ]
+    # a second case: the source changes after the copy and before the lock check
+    other = scene.worktree("other", 0)
+    count = len(scene.uv.calls)
+    scene.uv.after[count + 2] = lambda: append(scene.source("other"), asked(8), by=BY)
+
+    assert scene.world.run("retire", "other", "--apply") == 64  # kept
+
+    assert other.exists() and scene.source("other").exists()
+    assert (other / ".dev" / "tasks" / "note.md").exists()
+    assert len(scene.uv.calls) == count + 2  # no annotation
+    xargs = [c for c in scene.world.runner.commands if c.argv[:2] == ["xargs", "-0"]]
+    assert (
+        xargs == []
+    )  # scene.world.run clears the record each run: nothing was cleared
+    assert scene.removed_nothing()
+    assert [e["source"] for e in scene.retired()] == ["done.jsonl", "done.jsonl"]
+    # the lock was released: a writer is not locked out of a worktree that stays
+    assert append(scene.source("other"), asked(10), by=BY, lock_timeout=0.2).ok
+
+
+def test_second_compare_exit_2_deletes_nothing(scene, capsys):
+    path = scene.worktree("done", 0, 1)
+
+    scene.uv.after[1] = lambda: scene.diverge("done")  # after the pre-check
+    held = scene.source("done").read_bytes()
+    before = scene.world.snapshot()
+
+    assert (
+        scene.world.run("retire", "done", "--apply") == 64
+    )  # kept, as the other re-checks
+
+    shown = capsys.readouterr().out
+    assert "kept: ledger not copied: retire-copy exit 2: mirror_diverged" in shown
+    assert path.exists() and scene.source("done").read_bytes() == held
+    assert (
+        scene.world.snapshot() == before
+    )  # the source and every saved file are untouched
+    assert len(scene.uv.calls) == 2  # no annotation
+    assert scene.removed_nothing() and not scene.coordinator_file.exists()
+    assert append(
+        scene.source("done"), asked(5), by=BY, lock_timeout=0.2
+    ).ok  # no lock is kept
+
+
+@pytest.mark.parametrize("which", [1, 2])
+def test_a_missing_command_or_a_nonzero_exit_refuses_the_removal(scene, which, capsys):
+    path = scene.worktree("done", 0)
+    if which == 2:
+        scene.uv.exits[2] = 3  # the final copy fails; the pre-check passed
+    else:
+        del scene.world.runner.replies["uv"]  # no uv at all: the runner answers 127
+    before = scene.world.snapshot()
+
+    code = scene.world.run("retire", "done", "--apply")
+
+    assert code == (69 if which == 1 else 64)
+    shown = capsys.readouterr().out
+    assert ("exit 127" if which == 1 else "retire-copy exit 3") in shown
+    assert (
+        path.exists() and scene.world.snapshot() == before and scene.removed_nothing()
+    )
+    assert not scene.coordinator_file.exists()
+
+
+def test_a_coordinator_that_cannot_be_found_refuses_the_removal(
+    world, tmp_path, capsys
+):
+    scene = Scene(world, tmp_path)
+    git_in(
+        world.repo.main, "worktree", "remove", str(scene.coord)
+    )  # no Coordinator checkout
+    path = scene.worktree("done", 0)
+
+    assert world.run("retire", "done", "--apply") == 69
+
+    assert "coordinator_checkout_missing" in capsys.readouterr().out
+    assert path.exists() and scene.removed_nothing()
+
+
+def test_the_final_compare_refuses_a_ledger_file_that_was_not_saved(wc, scene):
+    path = scene.worktree("done", 0)
+    runner, cwd = scene.world.runner, str(path.parent)
+    rel = ".dev/decisions/done.jsonl"
+    sha = wc.digest_of(str(scene.source("done")))
+
+    def guard(digests):
+        held: list = []
+        try:
+            return wc._ledger_guard(runner, cwd, held, str(path), digests)
+        finally:
+            for handle in held:
+                handle.close()
+
+    assert guard({rel: sha, ".dev/decisions/decisions.lock": "x"}) is None
+    assert "was not in the saved copy" in guard({})
+    assert "changed after the save" in guard({rel: "0" * 64})
+    assert len(scene.uv.calls) == 3  # each call ran the retire copy first
+
+
+def test_unterminated_fragment_retires(scene):
+    path = scene.worktree("done", 0, 1)
+    with open(scene.source("done"), "ab") as handle:
+        handle.write(b'{"v":1,"event":"ask')  # a crash in the middle of a line
+    full = scene.source("done").read_bytes()
+    committed = full[: full.rfind(b"\n") + 1]
+    assert committed != full
+
+    assert scene.world.run("retire", "done", "--apply") == 0
+
+    assert not path.exists()
+    assert (
+        scene.saved("done").read_bytes() == full
+    )  # the fragment stays in the verified save
+    assert (
+        scene.mirror("done").read_bytes() == committed
+    )  # and is neither copied nor compared
+    assert len(scene.uv.calls) == 3 and len(scene.retired()) == 2
+
+
+def test_a_removal_refused_after_the_clear_leaves_missing_evidence_and_annotates_nothing(
+    wc, scene, capsys
+):
+    path = scene.worktree("done", 0, 1)
+
+    def refuse_removal(argv, cwd):
+        if argv[1:3] == ["worktree", "remove"]:
+            return wc.Result(1, "", "fatal: refused")
+        return None
+
+    scene.world.runner.replies["git"] = refuse_removal
+
+    assert scene.world.run("retire", "done", "--apply") == 69
+
+    assert "removal refused" in capsys.readouterr().out
+    # step 5 failed after step 4 cleared the saved files: still registered, no source, a mirror
+    assert str(path) in git_in(scene.world.repo.main, "worktree", "list", "--porcelain")
+    assert not scene.source("done").exists() and scene.mirror("done").exists()
+    assert len(read_source(scene.mirror("done")).events) == 2
+    source = Source("done", path)
+    got = ds.read_registered(source, Checkout(scene.coord))
+    assert [p.reason for p in got.file_problems] == [
+        "missing_source"
+    ]  # missing evidence (Task 3)
+    assert fold([("done", got)]).complete is False
+    # nothing was annotated: the worktree is not retired
+    assert not scene.coordinator_file.exists() and len(scene.uv.calls) == 2
+
+
+# -- launched by absolute path under uv run --no-project ---------------------------------------------
+
+
+# Loads the script by its absolute path (so its ``__file__`` is that path and its checkout is found
+# from it) and calls ``main`` with a fake /proc: on a real one, a process of this user whose folder
+# cannot be read counts as "inside" every worktree, and keeps it.
+DRIVER = (
+    "import runpy, sys\n"
+    "ns = runpy.run_path(sys.argv[1], run_name='worktree_cleanup_launched')\n"
+    "sys.exit(ns['main'](sys.argv[3:], proc_root=sys.argv[2]))\n"
+)
+
+
+def write_stub(path: Path, body: str) -> Path:
+    path.write_text("#!/bin/sh\n" + body, encoding="utf-8")
+    path.chmod(0o755)
+    return path
+
+
+def test_the_script_launched_by_absolute_path_runs_retire_copy_from_its_own_checkout(
+    tmp_path, throwaway_repo, evidence_bare
+):
+    """Runs the script itself, from an empty folder outside the checkout, the way ``/sc:worktrees``
+    runs it, with stand-ins for ``orca``, ``gh``, ``git fetch`` and a recording ``uv`` shim."""
+    uv = shutil.which("uv")
+    assert uv and tmp_path.resolve() in throwaway_repo.root.resolve().parents
+    repo = throwaway_repo
+    coord = repo.add_worktree("Coordinator")
+    gone = repo.add_worktree("gone")
+    write(gone / ".dev" / "tasks" / "note.md", "note\n")
+    source = gone / ".dev" / "decisions" / "gone.jsonl"
+    for n in (0, 1):
+        assert append(source, asked(n), by=BY).ok
+    launch = tmp_path / "empty-launch-folder"
+    launch.mkdir()
+    assert ROOT.resolve() not in launch.resolve().parents
+    bin_dir, log = tmp_path / "bin", tmp_path / "uv-calls.log"
+    bin_dir.mkdir()
+    listed = {"id": "r1", "path": str(repo.main), "displayName": "example"}
+    replies = {
+        "repo list": {"repos": [listed]},
+        "worktree ps": {"worktrees": []},
+        "worktree list": {"worktrees": []},
+        "reference list": {"references": []},
+    }
+    arms = "".join(
+        f"  '{key}') echo '{json.dumps({'ok': True, 'result': result})}';;\n"
+        for key, result in replies.items()
+    )
+    write_stub(bin_dir / "orca", f'case "$1 $2" in\n{arms}esac\n')
+    write_stub(
+        bin_dir / "gh",
+        'case "$1 $2" in\n  "pr list") echo "[]";;\n  *) exit 1;;\nesac\n',
+    )
+    real_git = shutil.which("git")
+    write_stub(  # no network: the fetch of the stand-in origin does nothing
+        bin_dir / "git",
+        'for a in "$@"; do if [ "$a" = fetch ]; then exit 0; fi; done\n'
+        f'exec "{real_git}" "$@"\n',
+    )
+    for tool in ("tar", "xargs"):
+        (bin_dir / tool).symlink_to(shutil.which(tool))
+
+    def shim(mode: str) -> None:
+        """``uv`` on the script's PATH: log the call and its folder, then run the real uv or fail."""
+        body = f'echo "$(pwd -P)|$*" >> "{log}"\n'
+        body += f'exec "{uv}" "$@"\n' if mode == "real" else "exit 3\n"
+        write_stub(bin_dir / "uv", body)
+
+    env = {
+        **os.environ,
+        "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}",
+        "RUN_EVIDENCE_REPO": str(evidence_bare),
+        "RUN_EVIDENCE_DIR": str(tmp_path / "evidence-clone"),
+        "WORKTREE_CLEANUP_IDLE_DAYS": "0",
+        "GIT_TERMINAL_PROMPT": "0",
+    }
+    env.pop("VIRTUAL_ENV", None)
+
+    proc = str(
+        make_fake_proc(tmp_path / "proc", {})
+    )  # no process is "inside": see DRIVER
+
+    def launch_script(*args, path=None):
+        return subprocess.run(
+            [uv, "run", "--no-project", "--python", sys.executable, "python", "-c", DRIVER,
+             str(SCRIPT), proc, *args, "--out", str(tmp_path / "out")],
+            cwd=launch, env={**env, "PATH": path or env["PATH"]},
+            capture_output=True, text=True, timeout=240, check=False,
+        )  # fmt: skip
+
+    # a nonzero exit refuses the removal, before the save
+    shim("fail")
+    refused = launch_script("retire", "gone", "--as", "abandoned", "--apply")
+    assert refused.returncode == 69, refused.stdout + refused.stderr
+    assert "ledger not copied: retire-copy exit 3" in refused.stdout
+    assert gone.exists() and source.exists()
+    # a missing command refuses it too: a PATH without uv (the launcher is started by absolute path)
+    (bin_dir / "uv").unlink()
+    absent = launch_script(
+        "retire", "gone", "--as", "abandoned", "--apply", path=str(bin_dir)
+    )
+    assert absent.returncode == 69, absent.stdout + absent.stderr
+    assert "ledger not copied: retire-copy exit 127" in absent.stdout
+    assert gone.exists() and source.exists()
+    # with this checkout's own uv the retire copy runs, and the worktree goes
+    shim("real")
+    log.write_text("")
+    done = launch_script("retire", "gone", "--as", "abandoned", "--apply")
+    assert done.returncode == 0, done.stdout + done.stderr
+    assert not gone.exists()
+    calls = [line.split("|", 1) for line in log.read_text().splitlines()]
+    assert (
+        len(calls) == 3
+    )  # the pre-check, the final compare, and the annotation after the removal
+    wt = str(gone)
+    for folder, args in calls:
+        assert args.startswith(
+            f"run --project {ROOT} --no-sync superclaude asks retire-copy {wt}"
+        )
+        assert (
+            Path(folder) == repo.main.resolve()
+        )  # the main checkout, not the empty start folder
+        assert Path(folder) != launch.resolve()
+    assert calls[2][1].endswith(" --annotate") and not calls[0][1].endswith(
+        "--annotate"
+    )
+    mirror = coord / ".dev" / "decisions" / "gone.jsonl"
+    assert read_source(mirror).events and len(read_source(mirror).events) == 2
+    retired = [
+        e for e in read_source(coord / ".dev" / "decisions" / "Coordinator.jsonl").events
+        if e["event"] == "source_retired"
+    ]  # fmt: skip
+    assert len(retired) == 2
+    assert not launch.joinpath(".dev").exists() and not list(launch.iterdir())


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- scripts/worktree_cleanup.py: new retire_copy_argv (~152), new before_removal argument of remove_worktree (~4158, called at ~4334), new _retire_copy (~4910), changes in _apply_removal (~4974-5022). _apply_removal is called by the prune --apply path (~5117) and by retire (~5249). Safety-relevant: this is the code that decides whether a worktree is removed. Check that a refusal or failure removes nothing, that a worktree with no .dev/decisions/*.jsonl calls nothing and behaves as before, and that --annotate runs only after a confirmed removal. The script must stay standard-library only.
- src/superclaude/cli/asks/decision_store.py: new retire_copy (~1247), RetireResult (~1159) and the source_retired writer; src/superclaude/cli/asks/decision_commands.py (new, two Click commands retire_copy_command and repair_command); registered at src/superclaude/cli/asks/commands.py:173-174.
- Pins and docs edited: tests/asks/test_asks.py (both command-list pins, ~996), docs/user-guide/cli-groups.md (asks table, plus one paragraph on exit codes). Engine pin tests needed no change per the implementer; tests/asks/test_decision_authority.py already lists decision_commands.py as an allowed module for Task 20.
- Implementer's departure from the plan to judge: the "launch by absolute path under uv run --no-project from an empty directory" test starts a small driver under uv run --no-project from an empty folder outside the checkout, and the driver loads the script by absolute path with runpy and passes a fake /proc to main() (on this sandbox's real /proc an unreadable process of this user counts as inside every worktree and keeps it). The script then runs for real, including the real `uv run --project <checkout> --no-sync superclaude asks retire-copy`. Judge whether the acceptance sentence ("launches the script by absolute path under uv run --no-project from an empty directory outside the checkout and shows that retire-copy runs from the script's own checkout and that a missing command or a nonzero exit refuses the removal") is still met in substance.
- Implementer's residuals to judge: a ledger source with no decisions.lock makes the pre-check create the lock file, so the later facts differ and the removal is kept as "changed since the terminals were closed" (real sources always have the lock); a tracked ledger .jsonl has no save digest so the final compare refuses it (as the plan words it); if --annotate fails after a confirmed removal the status stays removed with a reason that the source_retired lines were not written; a first pre-check failure returns failed (exit 69), the second compare returns kept (exit 64).
- Save digests: held as ArchiveResult.digests, a mapping of worktree-relative path to digest_of(path) (sha-256 over a "file\0" or "symlink\0" prefix plus content), {} when no save ran; the compare keys on .dev/decisions/<name> and compares against _safe_sha.
- Evidence: implementer's log .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t17-test.log (acceptance command 1272 passed; tests/asks plus tests/engine 1250 passed; ruff check and format pass). The package 4 gate (make test, lint, sync-dev, verify-sync) was started by the parent just before this review; its log will be .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t17-gate.log. Do not run it, and do not run `make` targets at all; the parent checks the gate. Do not run tests that start `uv run` or git worktree operations concurrently with the gate if you can judge them by reading; running the focused acceptance pytest command once is fine.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
