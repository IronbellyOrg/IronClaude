7a85344884db182cd22f6242a650870693a07170
Review one task for spec compliance.

Task brief: ## Task 21: Add the decided command and the Decide consumer tests

Depends on: Task 15, Task 19, Task 20

In `src/superclaude/cli/asks/decision_commands.py` add `decided <ask id> --pipeline quick|standard|deep --config <name> --attempt <id> [--answer-file <path>] [--status succeeded|failed|cancelled|timed_out] [--tokens N] [--seconds S] [--result-ref <path>]` registered on `asks_group` with both command-list pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760: the final list is relay, retire-net, net-status, repair, retire-copy, outstanding, answer, decided) and the table in `docs/user-guide/cli-groups.md` (lines 133 to 137) updated, appending one idempotent `decided` annotation (event id `decided:<ask_id>:<pipeline>:<config>:<attempt>`; missing values are null, never zero; exit 0, 2 for `event_conflict` or `oversized`, 3). A `decided` event never closes an ask and never enters the fingerprint; results are hidden from `asks outstanding` while an ask is open unless `--with-decide` is given. Create `tests/asks/test_decision_consumers.py`: two Decide pipelines on one ask, a failure and a late result after the human answered, independent human time to answer, byte-identical mirrors, and Decide results hidden without `--with-decide`. The `decide-request/1`, `decide-card/1` and `decide-result/1` formats exist only in the issue 917 worktree, so make no compatibility claim beyond stable question identity, content hash and the versioned `decided` fields.

Covers: REQ-989004

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_consumers.py tests/asks/test_asks.py -v` passes: a Decide recommendation is recorded beside the human answer and never in its place, a late `decided` result never reopens or settles an entry, and the human's time to answer is computable from one record without the Decide data.
- A repeated `decided` call with the same attempt adds zero lines; one with a changed body is refused with `event_conflict`.
- `asks outstanding --json --all` returns the resolved history and the `decided` list for the scoring reader, and `asks outstanding` alone never shows them.
- Package gate (package 5, Tasks 18 to 21): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).

AC ids (source order): T21.AC1; T21.AC2; T21.AC3; T21.AC4
T21.AC1 = `uv run pytest tests/asks/test_decision_consumers.py tests/asks/test_asks.py -v` passes: a Decide recommendation is recorded beside the human answer and never in its place, a late `decided` result never reopens or settles an entry, and the human's time to answer is computable from one record without the Decide data.
T21.AC2 = A repeated `decided` call with the same attempt adds zero lines; one with a changed body is refused with `event_conflict`.
T21.AC3 = `asks outstanding --json --all` returns the resolved history and the `decided` list for the scoring reader, and `asks outstanding` alone never shows them.
T21.AC4 = Package gate (package 5, Tasks 18 to 21): `make test`, `make lint`, `make sync-dev` and then `make verify-sync` all pass after this task, before the next package starts (design section 11; M-10).
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 7a85344884db182cd22f6242a650870693a07170
Diff against the start snapshot: diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
index 58dbfdd8e..d7df9822b 100644
--- a/docs/reference/decision-ledger.md
+++ b/docs/reference/decision-ledger.md
@@ -122,6 +122,14 @@ A reader handles `v` up to the highest it knows. A line with a higher `v` is not
 
 Damage rule: lines that cannot be read in some other source do not stop an answer. It exits 3 and appends nothing when the `asked` line of the named ask cannot be read, when a whole source cannot be read, or, for a record that names no code, when any damage could hide a second open entry.
 
+`superclaude asks decided <ask id> --pipeline quick|standard|deep --config <name> --attempt <id> [--answer-file <path>] [--status succeeded|failed|cancelled|timed_out] [--tokens N] [--seconds S] [--result-ref <path>]` appends one `decided` annotation to `Coordinator.jsonl` and prints the same JSON object. Exit `0` is applied or a duplicate of a line already there, `2` is refused (no `decided` line is written), `3` is a failure. It uses the tokens above (`unmatched` means no ask has that ask id) and one more:
+
+| Exit | Token | Meaning |
+|---|---|---|
+| 2 | `answer_file_invalid` | `--answer-file` is missing, a symbolic link, not a regular file or not UTF-8 (a file over 262144 bytes is `oversized`) |
+
+A `decided` line never closes an ask. A call with a changed body under one `decided:<ask id>:<pipeline>:<config>:<attempt>` event id exits 2 `event_conflict`, and the ledger writer then records one `flagged` line `event_conflict` for the ask (a flag is shown like any other). A value that was not given is null, never zero.
+
 The tokens of `outstanding` and `repair` are listed with their commands in the user guide.
 
 ## Examples
diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index ab8fd7746..32cc5e42a 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -139,8 +139,9 @@ New since 6.1.0. Operator only. It relays the questions that worker terminals le
 | `retire-copy` | Copies a worktree's decision-ledger sources to their mirrors in the Coordinator checkout and says whether they are equal (issue 989). `scripts/worktree_cleanup.py` runs it before it removes a worktree, so a worktree whose source and mirror differ is never removed. Takes `WORKTREE` (an absolute path). | `--annotate` (after the removal: write one `source_retired` line per still-open ask of that worktree to `Coordinator.jsonl`, once each) |
 | `outstanding` | Prints the decisions the owner has not made yet (issue 989): one line per open question, oldest first, with its options, after a first line `scan: <time of the last complete scan> <coverage labels>`. With no option it always prints the current list, or `No outstanding decisions.`, and never reads or writes the last-shown state. | `--if-changed` (print the list only when it changed since the last time it was printed for this Coordinator checkout, else one line `outstanding: unchanged <8 hex>`; an empty list that just became empty, or is empty on the first run, prints `outstanding: empty <8 hex>`; it takes no other option), `--json` (print the `decisions-view/1` read model), `--all` (with `--json`: add answered and withdrawn entries), `--with-decide` (with `--json`: add the Decide results of open entries) |
 | `answer` | Records the owner's words from the coordinator's chat as the one closing line of a decision (issue 989). Takes `TARGET` (a short code such as `q-ab12cd`, or an ask id). The answer text is never an argument: the command reads the record `--record` from the coordinator's own transcript `--transcript` and appends `answered` (or `withdrawn`, or `corrected`) to `Coordinator.jsonl`. Run it in the Coordinator checkout. | `--channel chat` (required; `relay` exits 2 `relay_deferred`, `dashboard` exits 2 `dashboard_not_released`), `--transcript PATH`, `--record UUID`, `--withdraw` (record a withdrawal), `--corrects EVENT_ID` (correct an earlier closing line; it excludes `--withdraw`) |
+| `decided` | Records one Decide recommendation for a decision as a `decided` line in `Coordinator.jsonl` (issue 989). Takes `ASK_ID` (the full ask id). It is only an annotation: it never closes the decision, never changes the owner's time to answer and never changes the `outstanding --if-changed` list or its stored fingerprint, so it may arrive after the owner has answered. The same pipeline, config and attempt again adds nothing; the same attempt with a different body is refused, and the ledger writer then records one `flagged` line `event_conflict` for the ask (a flag is shown like any other). A value you leave out is stored as null, never zero. `outstanding --json` shows the result of an open decision only with `--with-decide`, and always for an answered one; plain `outstanding` never shows it. | `--pipeline quick\|standard\|deep` (required), `--config NAME` (required), `--attempt ID` (required), `--answer-file PATH` (the recommendation text, a regular file of at most 262144 bytes of UTF-8; never printed), `--status succeeded\|failed\|cancelled\|timed_out`, `--tokens N`, `--seconds S`, `--result-ref PATH` |
 
-Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. `repair` and `retire-copy` print one JSON object with a `status` and a `reason` token. `repair` exits `0` when it repaired the source, `2` when it refused and changed nothing (the source is not damaged or does not exist, holds a line of a newer format, or is a symlink; the exit code is the refusal's, not a usage error), and `3` when it failed (an evidence directory that cannot be written, a lock held past ten seconds, or an error after the source was replaced, in which case `changed` is `true` and `evidence_copy` names the file that holds the original bytes). `retire-copy` exits `0` when every source of the worktree equals its mirror (every byte through the source's last line feed; an unfinished last line is neither copied nor compared) or the worktree has no source, `2` when a source and its mirror differ, and `3` when it could not tell (no single Coordinator checkout, a busy lock, an I/O error). `outstanding --if-changed` exits `0` in three cases only: it printed a changed nonempty list (and then stored its fingerprint), it printed `outstanding: unchanged <8 hex>`, or it printed `outstanding: empty <8 hex>` (and stored it). Every other outcome exits `3` and prints one line `outstanding: failed <reason>`, where the reason is `exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source` (a registered source, or `Coordinator.jsonl`, absent or unreadable), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` or `state_write_failed` (a failed write of the stored fingerprint, also after the list was printed). A damaged source never advances the stored fingerprint. Without `--if-changed`, `outstanding` uses the same exit `3` on any failure; on damage it first prints `ledger damaged: <n> unreadable lines in <path>`, then the list built from the readable lines. Exit `1` is never produced on purpose, and a process killed by a signal prints no sentinel. `answer` prints one JSON object with a `status` and a `reason` token and exits `0` when it applied the line or the same line was already there, `2` when it refused and wrote nothing (or only a `flagged` line, for `hash_mismatch`, `context_request` and `event_conflict`), and `3` when it failed (a busy lock, a damaged or missing source that hides the question or the open entries, no single Coordinator checkout). The tokens are listed in [Exit tokens of the commands](../reference/decision-ledger.md#exit-tokens-of-the-commands). The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
+Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. `repair` and `retire-copy` print one JSON object with a `status` and a `reason` token. `repair` exits `0` when it repaired the source, `2` when it refused and changed nothing (the source is not damaged or does not exist, holds a line of a newer format, or is a symlink; the exit code is the refusal's, not a usage error), and `3` when it failed (an evidence directory that cannot be written, a lock held past ten seconds, or an error after the source was replaced, in which case `changed` is `true` and `evidence_copy` names the file that holds the original bytes). `retire-copy` exits `0` when every source of the worktree equals its mirror (every byte through the source's last line feed; an unfinished last line is neither copied nor compared) or the worktree has no source, `2` when a source and its mirror differ, and `3` when it could not tell (no single Coordinator checkout, a busy lock, an I/O error). `outstanding --if-changed` exits `0` in three cases only: it printed a changed nonempty list (and then stored its fingerprint), it printed `outstanding: unchanged <8 hex>`, or it printed `outstanding: empty <8 hex>` (and stored it). Every other outcome exits `3` and prints one line `outstanding: failed <reason>`, where the reason is `exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source` (a registered source, or `Coordinator.jsonl`, absent or unreadable), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` or `state_write_failed` (a failed write of the stored fingerprint, also after the list was printed). A damaged source never advances the stored fingerprint. Without `--if-changed`, `outstanding` uses the same exit `3` on any failure; on damage it first prints `ledger damaged: <n> unreadable lines in <path>`, then the list built from the readable lines. Exit `1` is never produced on purpose, and a process killed by a signal prints no sentinel. `answer` prints one JSON object with a `status` and a `reason` token and exits `0` when it applied the line or the same line was already there, `2` when it refused and wrote nothing (or only a `flagged` line, for `hash_mismatch`, `context_request` and `event_conflict`), and `3` when it failed (a busy lock, a damaged or missing source that hides the question or the open entries, no single Coordinator checkout). `decided` prints one JSON object with a `status` and a `reason` token too and exits `0` when it applied the line or the same line was already there, `2` when it refused and wrote no `decided` line (an `event_conflict` leaves the one `flagged` line described above; `unmatched` for an ask id the ledger does not hold, `answer_file_invalid`, `event_conflict`, `oversized`; a usage error such as a missing `--pipeline` also exits `2`), and `3` when it failed (the same tokens as `answer`). The tokens are listed in [Exit tokens of the commands](../reference/decision-ledger.md#exit-tokens-of-the-commands). The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
 
 ## `superclaude contract`
 
diff --git a/src/superclaude/cli/asks/commands.py b/src/superclaude/cli/asks/commands.py
index dadb4abc7..f981c0c25 100644
--- a/src/superclaude/cli/asks/commands.py
+++ b/src/superclaude/cli/asks/commands.py
@@ -19,6 +19,7 @@ from . import module as ask_module
 from . import net, relay, store
 from .decision_commands import (
     answer_command,
+    decided_command,
     outstanding_command,
     repair_command,
     retire_copy_command,
@@ -177,5 +178,6 @@ def net_status_command() -> None:
 # The decision ledger's commands (issue 989) live in ``decision_commands.py``.
 asks_group.add_command(outstanding_command)
 asks_group.add_command(answer_command)
+asks_group.add_command(decided_command)
 asks_group.add_command(repair_command)
 asks_group.add_command(retire_copy_command)
diff --git a/src/superclaude/cli/asks/decision_commands.py b/src/superclaude/cli/asks/decision_commands.py
index 74eda76f5..1f0429905 100644
--- a/src/superclaude/cli/asks/decision_commands.py
+++ b/src/superclaude/cli/asks/decision_commands.py
@@ -5,7 +5,8 @@
 wrappers: the work is in ``decision_store`` and its result maps to an exit code here. ``outstanding``
 (requirements 8) reads every source, folds them and prints the list the owner still has to decide,
 only when it changed if ``--if-changed`` is given. ``answer`` records the owner's chat words as the
-one closing line (requirements 7 and 10.1). They are registered on ``asks_group`` by
+one closing line (requirements 7 and 10.1). ``decided`` appends one Decide recommendation as an
+annotation that never closes anything (requirements 10.4). They are registered on ``asks_group`` by
 ``commands.py``.
 """
 
@@ -13,6 +14,7 @@ from __future__ import annotations
 
 import errno
 import json
+import math
 import os
 import stat
 import sys
@@ -792,3 +794,202 @@ def answer_command(
         }
     _say(**out)
     sys.exit(code)
+
+
+# ------------------------------------------------------------------ decided (requirements 10.1, 10.4)
+
+
+def _read_answer_file(path: Path) -> str:
+    """The Decide recommendation text of ``--answer-file``, read once and bounded.
+
+    The file is a regular, non-symlink file of at most ``MAX_EVENT_BYTES`` bytes of UTF-8. Anything
+    else is exit 2: ``answer_file_invalid`` (missing, a symbolic link, not a regular file, not
+    UTF-8) or ``oversized``. The text is kept verbatim and is never printed.
+    """
+    try:
+        # O_NONBLOCK: a named pipe is refused below instead of blocking this open
+        flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK
+        fd = os.open(path, flags)
+    except OSError as exc:
+        raise _Stop(
+            2, "answer_file_invalid", errno.errorcode.get(exc.errno or 0)
+        ) from exc
+    try:
+        if not stat.S_ISREG(
+            os.fstat(fd).st_mode
+        ):  # before fdopen: it fails on a folder
+            raise _Stop(2, "answer_file_invalid", "not a regular file")
+    except BaseException:
+        os.close(fd)
+        raise
+    with os.fdopen(fd, "rb") as handle:
+        data = handle.read(MAX_EVENT_BYTES + 1)
+    if len(data) > MAX_EVENT_BYTES:
+        raise _Stop(2, "oversized", "answer file")
+    try:
+        return data.decode("utf-8")
+    except UnicodeDecodeError as exc:
+        raise _Stop(2, "answer_file_invalid", "not UTF-8") from exc
+
+
+def _decided(
+    target: str,
+    fields: dict[str, Any],
+    answer_file: Path | None,
+    git_runner: decision_store.GitRunner,
+    now: datetime,
+) -> dict[str, Any]:
+    """Run ``asks decided``; return what happened, or raise ``_Stop`` (refused or failed).
+
+    One ``decided`` annotation goes to ``Coordinator.jsonl``, found the way ``answer`` finds it. It
+    is only an annotation: the fold never lets it change a status and the fingerprint never reads
+    it (requirements 5.3, 10.4), so it may arrive after the owner has answered. Missing values are
+    null, never zero (requirements 5.3).
+    """
+    answer = None if answer_file is None else _read_answer_file(answer_file)
+    cwd = Path.cwd()
+    checkout = coordinator_checkout(git_runner, cwd)
+    if isinstance(checkout, Failure):
+        raise _Stop(3, checkout.reason)
+    try:
+        world = _read_world(git_runner, cwd)
+    except _Failed as exc:
+        raise _Stop(3, exc.reason) from exc
+    ledger = fold(world.pairs)
+    line_damage = _damage(ledger, checkout.source_path)
+    row = next((r for r in ledger.rows if r.ask_id == target), None)
+    if row is None:  # a damaged line may be the ask's own asked line
+        raise _Stop(3, line_damage) if line_damage else _Stop(2, "unmatched")
+    event = {
+        "event": "decided",
+        "event_id": build_event_id(
+            "decided",
+            ask_id=row.ask_id,
+            pipeline=fields["pipeline"],
+            config=fields["config"],
+            attempt=fields["attempt"],
+        ),
+        "ask_id": row.ask_id,
+        "at": iso_utc(now),
+        **fields,
+        "answer": answer,
+    }
+    by = f"decide:{fields['config']}"
+    result = append(checkout.source_path, event, by=by, lock_timeout=LOCK_TIMEOUT_S)
+    if not result.ok:
+        raise _stop_for(result)
+    return {
+        "status": "applied" if result.status == "appended" else "duplicate",
+        "reason": None,
+        "detail": None,
+        "ask_id": row.ask_id,
+        "event_id": event["event_id"],
+        "by": by,
+        "source": str(checkout.source_path),
+    }
+
+
+@click.command("decided")
+@click.argument("ask_id")
+@click.option(
+    "--pipeline",
+    type=click.Choice(list(decision_record.PIPELINES)),
+    required=True,
+    help="The Decide pipeline that produced the result.",
+)
+@click.option("--config", required=True, help="The name of the pipeline configuration.")
+@click.option(
+    "--attempt", required=True, help="The attempt id; one attempt gives one line."
+)
+@click.option(
+    "--answer-file",
+    type=click.Path(path_type=Path),
+    default=None,
+    help="A file with the recommendation text (at most 262144 bytes of UTF-8); it is never printed.",
+)
+@click.option(
+    "--status",
+    type=click.Choice(list(decision_record.DECIDED_STATUSES)),
+    default=None,
+    help="How the attempt ended; left out is recorded as null.",
+)
+@click.option(
+    "--tokens",
+    type=click.IntRange(min=0),
+    default=None,
+    help="Tokens used; left out is null, never zero.",
+)
+@click.option(
+    "--seconds",
+    type=click.FloatRange(min=0),
+    default=None,
+    help="Run time of the pipeline in seconds; left out is null, never zero.",
+)
+@click.option(
+    "--result-ref",
+    default=None,
+    help="Path of the pipeline's own result file; left out is null.",
+)
+def decided_command(
+    ask_id: str,
+    pipeline: str,
+    config: str,
+    attempt: str,
+    answer_file: Path | None,
+    status: str | None,
+    tokens: int | None,
+    seconds: float | None,
+    result_ref: str | None,
+) -> None:
+    """Record one Decide result for ASK_ID as a ``decided`` annotation (requirements 10.4).
+
+    The line goes to Coordinator.jsonl and is idempotent by pipeline, config and attempt: the same
+    call again adds nothing, and a call that changes the body is refused. A ``decided`` line never
+    closes an ask, never changes its status or the human's time to answer, and never moves the
+    outstanding fingerprint; ``asks outstanding --json --with-decide`` shows it while the ask is
+    open. Prints one JSON object with a ``status`` and a ``reason`` token. Exit 0: applied, or the
+    same line was already there. Exit 2: refused, nothing written (unmatched, answer_file_invalid,
+    event_conflict or oversized). Exit 3: failed (lock_timeout, damaged_source, newer_version,
+    missing_source, coordinator_checkout_missing, coordinator_checkout_ambiguous,
+    origin_unreadable, worktree_list_failed, io_error, exception).
+    """
+    if not config or not attempt:
+        raise click.UsageError("--config and --attempt must not be empty")
+    if seconds is not None and not math.isfinite(seconds):
+        raise click.UsageError("--seconds must be a finite number")
+    fields = {
+        "pipeline": pipeline,
+        "config": config,
+        "attempt": attempt,
+        "status": status,
+        "tokens": tokens,
+        "seconds": seconds,
+        "result_ref": result_ref,
+    }
+    try:
+        out = _decided(
+            ask_id,
+            fields,
+            answer_file,
+            decision_store.default_git_runner,  # looked up now, so a test can replace it
+            utc_now(),
+        )
+        code = 0
+    except _Stop as stop:
+        code = stop.code
+        out = {
+            "status": "refused" if stop.code == 2 else "failed",
+            "reason": stop.reason,
+            "detail": stop.detail,
+        }
+    except LockTimeout:
+        code, out = 3, {"status": "failed", "reason": "lock_timeout", "detail": None}
+    except Exception as exc:  # a signal (BaseException) must still kill the process
+        code = 3
+        out = {
+            "status": "failed",
+            "reason": "exception",
+            "detail": f"{type(exc).__name__}: {exc}",
+        }
+    _say(**out)
+    sys.exit(code)
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 69d2d177e..e879fd6ae 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -993,7 +993,7 @@ def test_the_retire_command_exits_1_when_the_job_cannot_be_removed(monkeypatch):
     assert result.exit_code == 1 and json.loads(result.output)["status"] == "failed"
 
 
-def test_the_asks_group_has_the_relay_retire_status_repair_retire_copy_outstanding_and_answer_commands_only():
+def test_the_asks_group_has_the_relay_retire_status_repair_retire_copy_outstanding_answer_and_decided_commands_only():
     assert set(commands.asks_group.commands) == {
         "relay",
         "retire-net",
@@ -1002,6 +1002,7 @@ def test_the_asks_group_has_the_relay_retire_status_repair_retire_copy_outstandi
         "retire-copy",
         "outstanding",
         "answer",
+        "decided",
     }
 
 
@@ -1016,6 +1017,7 @@ def test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names()
     names = sorted(ln.split()[0] for ln in block.splitlines() if ln.startswith("  "))
     assert names == [
         "answer",
+        "decided",
         "net-status",
         "outstanding",
         "relay",
diff --git a/tests/asks/test_decision_consumers.py b/tests/asks/test_decision_consumers.py
new file mode 100644
index 000000000..05f5db2e1
--- /dev/null
+++ b/tests/asks/test_decision_consumers.py
@@ -0,0 +1,612 @@
+"""The Decide consumer of the outstanding-decision ledger: ``asks decided`` (issue 989, Task 21).
+
+Requirements 10.1 and 10.4 and the "Recommendation after answer" row of section 13: a Decide
+pipeline appends ``decided`` annotations beside the owner's answer, never in its place. The real
+command, the real fold, the real view and real files under ``tmp_path``; only the git reads are the
+canned ``FakeGit`` of the ``answer`` tests, whose fixture (``AnswerWorld``) is imported here. The
+state home and the Run ledger are moved under ``tmp_path`` too. No test here builds a tool result, so
+none carries ``stand_in``.
+
+No claim is made about ``decide-request/1``, ``decide-card/1`` or ``decide-result/1``: they exist
+only in the issue 917 worktree (requirements open item O-7). Only stable question identity, the
+content hash and the versioned ``decided`` fields are used.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.asks import decision_store as ds
+from superclaude.cli.asks import decision_view as dv
+from superclaude.cli.asks.commands import asks_group
+from superclaude.cli.asks.decision_fold import fold
+from superclaude.cli.asks.decision_record import MAX_EVENT_BYTES
+from superclaude.cli.asks.decision_store import Checkout, Source, read_source
+from tests.asks.test_decision_matching import (
+    NOW,
+    AnswerWorld,
+    ask_id,
+    real_ask,
+)
+from tests.asks.test_decision_rollup import porcelain
+from tests.asks.test_decision_view import decided as decided_line
+
+
+def time_left() -> float:  # the seconds left of a mirror copy's time budget
+    return 1000.0
+
+
+@pytest.fixture
+def world(tmp_path: Path, monkeypatch) -> AnswerWorld:
+    """The Coordinator checkout of the ``answer`` tests, with the state home and Run ledger moved."""
+    xdg, run_ledger = tmp_path / "xdg", tmp_path / "run-ledger.json"
+    for writable in (xdg, run_ledger):
+        assert tmp_path.resolve() in writable.resolve().parents  # M-7: temporary roots
+    monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
+    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(run_ledger))
+    return AnswerWorld(tmp_path, monkeypatch)
+
+
+# ------------------------------------------------------------------------------------ helpers
+
+
+def recommendation(world: AnswerWorld, text: str, name: str = "rec.txt") -> Path:
+    """A Decide recommendation file under ``tmp_path``."""
+    path = world.projects / "decide" / name
+    path.parent.mkdir(parents=True, exist_ok=True)
+    assert world.projects.parent.resolve() in path.resolve().parents
+    path.write_bytes(text.encode("utf-8"))
+    return path
+
+
+def run_decide(world: AnswerWorld, *flags: str, ask: str | None = None):
+    """``asks decided <ask>`` in the Coordinator checkout (ask 1 by default): exit code and JSON."""
+    result = CliRunner().invoke(asks_group, ["decided", ask or ask_id(1), *flags])
+    try:
+        out = json.loads(result.output)
+    except ValueError:  # a usage error prints text, not JSON
+        out = {}
+    return result.exit_code, out
+
+
+def quick(world: AnswerWorld, text: str = "integration", *flags: str):
+    """One succeeded ``quick`` result of ask 1 from config ``q1``, attempt ``a1``."""
+    path = recommendation(world, text, "quick.txt")
+    return run_decide(
+        world,
+        "--pipeline",
+        "quick",
+        "--config",
+        "q1",
+        "--attempt",
+        "a1",
+        "--answer-file",
+        str(path),
+        "--status",
+        "succeeded",
+        "--tokens",
+        "18234",
+        "--seconds",
+        "95.2",
+        *flags,
+    )
+
+
+def deep(world: AnswerWorld, text: str = "master", *flags: str):
+    path = recommendation(world, text, "deep.txt")
+    return run_decide(
+        world,
+        "--pipeline",
+        "deep",
+        "--config",
+        "d1",
+        "--attempt",
+        "a1",
+        "--answer-file",
+        str(path),
+        "--status",
+        "succeeded",
+        *flags,
+    )
+
+
+def decided_lines(world: AnswerWorld) -> list[dict]:
+    return [line for line in world.lines() if line["event"] == "decided"]
+
+
+def view(world: AnswerWorld, *flags: str) -> dict:
+    result = CliRunner().invoke(asks_group, ["outstanding", "--json", *flags])
+    assert result.exit_code == 0, result.output
+    return json.loads(result.output)
+
+
+def item(world: AnswerWorld, ask: str, *flags: str) -> dict:
+    return {i["ask_id"]: i for i in view(world, "--all", *flags)["items"]}[ask]
+
+
+# ------------------------------------------------- two pipelines, a failure, a late result
+
+
+def test_two_pipelines_on_one_ask_are_two_annotations_and_the_ask_stays_open(world):
+    world.write_asks(real_ask(1))
+    first, second = quick(world), deep(world)
+    assert [(c, o["status"]) for c, o in (first, second)] == [
+        (0, "applied"),
+        (0, "applied"),
+    ]
+    one, two = decided_lines(world)
+    assert one["event_id"] == f"decided:{ask_id(1)}:quick:q1:a1"
+    assert two["event_id"] == f"decided:{ask_id(1)}:deep:d1:a1"
+    assert (one["by"], two["by"]) == ("decide:q1", "decide:d1")
+    assert (one["answer"], two["answer"]) == ("integration", "master")
+    assert (one["status"], one["tokens"], one["seconds"]) == ("succeeded", 18234, 95.2)
+    # a recommendation closes nothing: the entry is open and the owner's list still holds it
+    assert world.folded().rows[0].status == "open"
+    assert item(world, ask_id(1), "--with-decide")["answer"] is None
+    listed = CliRunner().invoke(asks_group, ["outstanding"]).output
+    assert "Question 1?" in listed and "No outstanding decisions." not in listed
+
+
+def test_the_same_pipeline_with_another_config_or_attempt_is_a_line_of_its_own(world):
+    world.write_asks(real_ask(1))
+    assert quick(world)[0] == 0
+    other = recommendation(world, "master", "other.txt")
+    for config, attempt in (("q2", "a1"), ("q1", "a2")):
+        code, out = run_decide(
+            world,
+            "--pipeline",
+            "quick",
+            "--config",
+            config,
+            "--attempt",
+            attempt,
+            "--answer-file",
+            str(other),
+        )
+        assert (code, out["status"]) == (0, "applied")
+    assert [d["event_id"] for d in decided_lines(world)] == [
+        f"decided:{ask_id(1)}:quick:q1:a1",
+        f"decided:{ask_id(1)}:quick:q2:a1",
+        f"decided:{ask_id(1)}:quick:q1:a2",
+    ]
+
+
+def test_a_recommendation_is_recorded_beside_the_human_answer_never_in_its_place(world):
+    world.write_asks(real_ask(1))
+    assert (quick(world)[0], deep(world)[0]) == (0, 0)
+    code, out = world.say("q-000001", "q-000001: master, then retest")
+    assert (code, out["status"]) == (0, "applied")
+
+    got = item(world, ask_id(1))
+    assert got["status"] == "answered"
+    assert (
+        got["answer"]["answer"] == "master, then retest"
+    )  # the owner's words, verbatim
+    assert got["answer"]["channel"] == "chat"
+    assert got["answer"]["by"] == "coordinator:COORD-IronClaude"
+    assert [(d["pipeline"], d["answer"]) for d in got["decided"]] == [
+        ("quick", "integration"),
+        ("deep", "master"),
+    ]  # carried for a closed entry without --with-decide, beside the answer
+    assert all(d["by"].startswith("decide:") for d in got["decided"])
+    # the closing line is the owner's; neither recommendation is a closing event
+    closing = [e for e in world.lines() if e["event"] == "answered"]
+    assert [e["answer"] for e in closing] == ["master, then retest"]
+
+
+def test_a_failure_result_is_recorded_with_null_values_never_zero(world):
+    world.write_asks(real_ask(1))
+    code, out = run_decide(
+        world,
+        "--pipeline",
+        "standard",
+        "--config",
+        "s1",
+        "--attempt",
+        "a1",
+        "--status",
+        "failed",
+    )
+    assert (code, out["status"]) == (0, "applied")
+    (line,) = decided_lines(world)
+    assert line["status"] == "failed"
+    for key in ("answer", "tokens", "seconds", "result_ref"):
+        assert key in line and line[key] is None, key  # present, and null
+    # nothing was given for tokens or seconds, so none is zero; an explicit zero stays zero
+    code, _ = run_decide(
+        world,
+        "--pipeline",
+        "standard",
+        "--config",
+        "s1",
+        "--attempt",
+        "a2",
+        "--status",
+        "timed_out",
+        "--tokens",
+        "0",
+        "--seconds",
+        "0",
+        "--result-ref",
+        "/tmp/decide-result.json",
+    )
+    zero = decided_lines(world)[1]
+    assert code == 0 and (zero["tokens"], zero["seconds"]) == (0, 0)
+    assert zero["result_ref"] == "/tmp/decide-result.json" and zero["answer"] is None
+    # the failed attempt does not stop another pipeline from landing its result
+    assert deep(world)[0] == 0
+    assert item(world, ask_id(1), "--with-decide")["status"] == "open"
+
+
+def test_a_late_result_after_the_human_answered_never_reopens_or_settles_the_entry(
+    world,
+):
+    world.write_asks(real_ask(1), real_ask(2))
+    assert world.say("q-000001", "q-000001: master")[0] == 0
+    before = item(world, ask_id(1))
+    held = world.coord_source.read_bytes()
+
+    code, out = quick(world, "integration")  # the pipeline lands after the owner spoke
+    assert (code, out["status"]) == (0, "applied")
+    after = item(world, ask_id(1))
+
+    assert after["status"] == "answered" and after["flags"] == before["flags"]
+    assert after["answer"] == before["answer"]  # nothing of the owner's answer moved
+    assert [d["answer"] for d in after["decided"]] == [
+        "integration"
+    ]  # it disagrees: still there
+    assert world.coord_source.read_bytes().startswith(held)  # append only
+    assert len(world.coord_source.read_bytes()) > len(held)
+    # it did not reopen the entry nor settle another one
+    states = {r.ask_id: r.status for r in world.folded().rows}
+    assert states == {ask_id(1): "answered", ask_id(2): "open"}
+    assert not [f for f in world.folded().flags if f.name == "double_close"]
+
+
+def test_a_decided_line_for_an_open_ask_changes_neither_the_list_nor_the_fingerprint(
+    world,
+):
+    world.write_asks(real_ask(1))
+    runner = CliRunner()
+    first = runner.invoke(asks_group, ["outstanding", "--if-changed"])
+    assert first.exit_code == 0 and "Question 1?" in first.output
+    fingerprint = dv.fingerprint(view(world))
+
+    assert (quick(world)[0], deep(world)[0]) == (0, 0)
+    assert dv.fingerprint(view(world, "--all", "--with-decide")) == fingerprint
+    again = runner.invoke(asks_group, ["outstanding", "--if-changed"])
+    assert (again.exit_code, again.output) == (
+        0,
+        f"outstanding: unchanged {fingerprint[:8]}\n",
+    )
+
+
+# ------------------------------------------------------------ the human's time to answer
+
+
+def test_the_humans_time_to_answer_is_computable_from_one_record_without_decide(world):
+    world.write_asks(real_ask(1))
+    assert world.say("q-000001", "q-000001: master")[0] == 0
+    plain = item(world, ask_id(1))["answer"]
+    # asked_at 2026-12-17T19:00:00Z to the owner's record time 2026-12-18T09:30:00Z
+    assert plain["time_to_answer_s"] == 14 * 3600 + 30 * 60
+    assert plain["evidence_at"] == "2026-12-18T09:30:00Z"
+
+    assert (quick(world)[0], deep(world)[0]) == (0, 0)
+    with_decide = item(world, ask_id(1), "--with-decide")
+    assert with_decide["answer"] == plain  # the whole answer record, byte for byte
+    assert json.dumps(with_decide["answer"], sort_keys=True) == json.dumps(
+        plain, sort_keys=True
+    )
+    # Decide's own time is its own field, and never a proxy for the human's
+    assert [d["seconds"] for d in with_decide["decided"]] == [95.2, None]
+    assert plain["time_to_answer_s"] not in (95.2, None)
+    assert plain["time_to_answer_reason"] is None
+
+
+def test_the_human_time_does_not_wait_for_or_depend_on_the_decide_lines(world):
+    world.write_asks(real_ask(1))
+    first = world.say("q-000001", "q-000001: master")
+    assert first[0] == 0
+    only_human = item(world, ask_id(1))["answer"]["time_to_answer_s"]
+    assert quick(world)[0] == 0 and deep(world)[0] == 0
+    assert item(world, ask_id(1))["answer"]["time_to_answer_s"] == only_human
+
+
+# ----------------------------------------------------------------------- byte-identical mirrors
+
+
+def test_the_decided_command_never_touches_a_worktree_source_or_its_mirror(world):
+    world.write_asks(real_ask(1))
+    source, coordinator = Source("issue-989", world.wt), Checkout(world.coord)
+    assert ds.copy_mirror(source, coordinator, time_left).status == "copied"
+    mirror = coordinator.folder / "issue-989.jsonl"
+    held = world.source.read_bytes()
+    assert mirror.read_bytes() == held
+
+    assert (quick(world)[0], deep(world)[0]) == (0, 0)
+    assert (
+        world.source.read_bytes() == held
+    )  # the writes went to Coordinator.jsonl only
+    assert mirror.read_bytes() == held
+    assert ds.copy_mirror(source, coordinator, time_left).status == "current"
+
+
+def test_a_source_that_holds_decided_lines_has_a_byte_identical_mirror(world):
+    ask = real_ask(1)
+    world.write_asks(
+        ask,
+        decided_line(1, "quick", "integration"),
+        decided_line(1, "deep", "master", attempt="a2"),
+    )
+    source, coordinator = Source("issue-989", world.wt), Checkout(world.coord)
+    result = ds.copy_mirror(source, coordinator, time_left)
+    mirror = coordinator.folder / "issue-989.jsonl"
+    assert (result.status, result.mirror) == ("copied", mirror)
+    assert mirror.read_bytes() == world.source.read_bytes()  # byte for byte
+    assert os.stat(mirror).st_mode & 0o777 == 0o600
+
+    # the same view comes from the source and from its mirror, Decide results included
+    def shown(path: Path) -> list[dict]:
+        pairs = [("issue-989.jsonl", read_source(path))]
+        built = dv.build_view(
+            fold(pairs),
+            NOW,
+            history=True,
+            decided=True,
+            annotations=dv.annotations_of(pairs),
+        )
+        return built["items"]
+
+    assert shown(mirror) == shown(world.source)
+    assert [d["pipeline"] for d in shown(mirror)[0]["decided"]] == ["quick", "deep"]
+
+
+# ------------------------------------------------------ hidden unless --with-decide is given
+
+
+def test_decide_results_are_hidden_from_an_open_ask_without_with_decide(world):
+    world.write_asks(real_ask(1), real_ask(2))
+    plain_text = CliRunner().invoke(asks_group, ["outstanding"]).output
+    assert (quick(world)[0], deep(world)[0]) == (0, 0)
+
+    assert CliRunner().invoke(asks_group, ["outstanding"]).output == plain_text
+    for word in ("integration", "master", "decide", "quick", "deep"):
+        assert word not in plain_text.lower()
+    assert item(world, ask_id(1))["decided"] == []  # --json --all, but no --with-decide
+    plain = {i["ask_id"]: i for i in view(world)["items"]}
+    assert plain[ask_id(1)]["decided"] == []
+    asked_for = {i["ask_id"]: i for i in view(world, "--with-decide")["items"]}
+    assert [d["pipeline"] for d in asked_for[ask_id(1)]["decided"]] == ["quick", "deep"]
+    assert asked_for[ask_id(2)]["decided"] == []
+    # the flag changes nothing but the carried list
+    for key in ("status", "flags", "question", "options", "answer"):
+        assert asked_for[ask_id(1)][key] == plain[ask_id(1)][key]
+
+
+def test_json_all_gives_the_resolved_history_and_the_decided_list_and_plain_outstanding_neither(
+    world,
+):
+    world.write_asks(real_ask(1), real_ask(2))
+    assert quick(world)[0] == 0 and deep(world)[0] == 0
+    assert world.say("q-000001", "q-000001: master")[0] == 0
+    assert (
+        run_decide(
+            world,
+            "--pipeline",
+            "quick",
+            "--config",
+            "q1",
+            "--attempt",
+            "a1",
+            "--status",
+            "failed",
+            ask=ask_id(2),
+        )[0]
+        == 0
+    )
+
+    everything = {i["ask_id"]: i for i in view(world, "--all")["items"]}
+    assert {a: i["status"] for a, i in everything.items()} == {
+        ask_id(1): "answered",
+        ask_id(2): "open",
+    }
+    assert everything[ask_id(1)]["answer"]["answer"] == "master"
+    assert [d["pipeline"] for d in everything[ask_id(1)]["decided"]] == [
+        "quick",
+        "deep",
+    ]
+    assert everything[ask_id(2)]["decided"] == []  # open: hidden without --with-decide
+
+    open_only = view(world)["items"]  # no --all: no resolved history, no Decide result
+    assert [i["ask_id"] for i in open_only] == [ask_id(2)]
+    assert open_only[0]["decided"] == [] and open_only[0]["answer"] is None
+    text = CliRunner().invoke(asks_group, ["outstanding"]).output
+    assert "Question 2?" in text and "Question 1?" not in text
+    assert "failed" not in text and "integration" not in text
+
+
+# ------------------------------------------------ idempotent by attempt, conflict on a changed body
+
+
+def test_a_repeated_call_with_the_same_attempt_adds_zero_lines(world):
+    world.write_asks(real_ask(1))
+    code, out = quick(world)
+    assert (code, out["status"]) == (0, "applied")
+    held = world.coord_source.read_bytes()
+
+    for _ in range(2):
+        code, again = quick(world)
+        assert (code, again["status"], again["event_id"]) == (
+            0,
+            "duplicate",
+            out["event_id"],
+        )
+        assert world.coord_source.read_bytes() == held  # zero lines added
+    assert len(decided_lines(world)) == 1
+
+
+def test_a_changed_body_under_one_event_id_is_refused_with_event_conflict(world):
+    world.write_asks(real_ask(1))
+    assert quick(world)[0] == 0
+    original = world.coord_source.read_bytes()
+
+    for text, extra in (("master", ()), ("integration", ("--tokens", "7"))):
+        code, out = quick(world, text, *extra)
+        assert (code, out["status"], out["reason"]) == (2, "refused", "event_conflict")
+    kept = decided_lines(world)
+    assert (
+        len(kept) == 1 and kept[0]["answer"] == "integration"
+    )  # the first line stands
+    assert world.coord_source.read_bytes().startswith(original)
+    # the ledger writer records each refused body once, as a flag, and never as a second decided
+    flags = [
+        e
+        for e in world.lines()
+        if e["event"] == "flagged" and e["reason"] == "event_conflict"
+    ]
+    assert len(flags) == 2 and all(f["ask_id"] == ask_id(1) for f in flags)
+    held = world.coord_source.read_bytes()
+    assert quick(world, "master")[0] == 2
+    assert (
+        world.coord_source.read_bytes() == held
+    )  # the same refusal again adds nothing
+
+
+# ----------------------------------------------------------------------------- refusals
+
+
+def test_an_unknown_ask_id_is_unmatched_and_writes_nothing(world):
+    world.write_asks(real_ask(1))
+    code, out = run_decide(
+        world,
+        "--pipeline",
+        "quick",
+        "--config",
+        "q1",
+        "--attempt",
+        "a1",
+        ask="ask1:0000:rec:nothing#0",
+    )
+    assert (code, out["reason"]) == (2, "unmatched")
+    assert world.coord_source.read_bytes() == b""
+
+
+def test_an_answer_file_is_read_whole_verbatim_and_never_printed(world):
+    world.write_asks(real_ask(1))
+    text = "master \u2014 \u00fcber ok\nsecond line\n  "
+    code, out = quick(world, text)
+    assert code == 0
+    assert decided_lines(world)[0]["answer"] == text  # exact bytes, newlines included
+    assert "\u00fcber" not in json.dumps(out)  # the text is never echoed back
+
+
+def test_an_answer_file_that_is_missing_a_link_a_folder_a_pipe_or_not_text_is_refused(
+    world,
+):
+    world.write_asks(real_ask(1))
+    good = recommendation(world, "master", "good.txt")
+    link = world.projects / "decide" / "link.txt"
+    link.symlink_to(good)
+    not_text = world.projects / "decide" / "binary.bin"
+    not_text.write_bytes(b"\xff\xfe\x00 not utf-8 \xc3\x28")
+    pipe = world.projects / "decide" / "pipe"
+    os.mkfifo(pipe)  # opened without blocking, then refused: it is not a regular file
+    absent = world.projects / "decide" / "absent.txt"
+    for path in (absent, link, good.parent, not_text, pipe):
+        code, out = run_decide(
+            world,
+            "--pipeline",
+            "quick",
+            "--config",
+            "q1",
+            "--attempt",
+            "a1",
+            "--answer-file",
+            str(path),
+        )
+        assert (code, out["status"], out["reason"]) == (
+            2,
+            "refused",
+            "answer_file_invalid",
+        ), path
+    assert world.coord_source.read_bytes() == b""
+
+
+def test_an_answer_file_over_the_event_limit_is_oversized_and_never_truncated(world):
+    world.write_asks(real_ask(1))
+    for size in (
+        MAX_EVENT_BYTES + 1,
+        MAX_EVENT_BYTES,
+    ):  # the whole line would pass the cap
+        path = recommendation(world, "x" * size, "big.txt")
+        code, out = run_decide(
+            world,
+            "--pipeline",
+            "deep",
+            "--config",
+            "d1",
+            "--attempt",
+            "a1",
+            "--answer-file",
+            str(path),
+        )
+        assert (code, out["reason"]) == (2, "oversized")
+    assert world.coord_source.read_bytes() == b""
+
+
+@pytest.mark.parametrize(
+    "flags",
+    [
+        ["--pipeline", "slow", "--config", "c", "--attempt", "a"],
+        ["--pipeline", "quick", "--config", "c", "--attempt", "a", "--status", "done"],
+        ["--pipeline", "quick", "--config", "c", "--attempt", "a", "--tokens", "-1"],
+        ["--pipeline", "quick", "--config", "c", "--attempt", "a", "--seconds", "nan"],
+        ["--pipeline", "quick", "--config", "", "--attempt", "a"],
+        ["--pipeline", "quick", "--config", "c", "--attempt", ""],
+        ["--pipeline", "quick", "--config", "c"],
+        ["--config", "c", "--attempt", "a"],
+    ],
+)
+def test_a_bad_option_is_a_usage_error_that_writes_nothing(world, flags):
+    world.write_asks(real_ask(1))
+    result = CliRunner().invoke(asks_group, ["decided", ask_id(1), *flags])
+    assert result.exit_code == 2
+    assert world.coord_source.read_bytes() == b""
+
+
+def test_a_missing_coordinator_checkout_is_a_failure_that_writes_nothing(world):
+    world.write_asks(real_ask(1))
+    world.git.listing = porcelain(
+        (world.main, "master"), (world.wt, "ironbelly/issue-989")
+    )
+    code, out = quick(world)
+    assert (code, out["status"], out["reason"]) == (
+        3,
+        "failed",
+        "coordinator_checkout_missing",
+    )
+    assert world.coord_source.read_bytes() == b""
+
+
+def test_damage_that_could_hide_the_ask_is_exit_3_and_other_damage_does_not_stop_it(
+    world,
+):
+    world.write_asks(real_ask(1))
+    with open(world.source, "ab") as handle:
+        handle.write(b"{not json\n")
+    code, out = run_decide(
+        world, "--pipeline", "quick", "--config", "q1", "--attempt", "a1", ask=ask_id(2)
+    )
+    assert (code, out["reason"]) == (
+        3,
+        "damaged_source",
+    )  # ask 2 may be on the damaged line
+    assert world.coord_source.read_bytes() == b""
+    code, out = quick(world)  # ask 1 is read, so the damage hides nothing it needs
+    assert (code, out["status"]) == (0, "applied")


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- src/superclaude/cli/asks/decision_commands.py gained decided_command (registered in src/superclaude/cli/asks/commands.py), _decided and _read_answer_file. It appends one idempotent `decided` annotation to the Coordinator source through the existing append path and the helpers that `answer` and `outstanding` use (coordinator_checkout, registered sources). A `decided` event must never close an ask and never enter the fingerprint (decision_view.fingerprint is unchanged by this task); the Task 8 static check tests/asks/test_decision_authority.py still passes unchanged, so decided is not a closing site.
- Pins and docs edited: tests/asks/test_asks.py (both command-list pins: relay, retire-net, net-status, repair, retire-copy, outstanding, answer, decided), docs/user-guide/cli-groups.md (table row and exit-code sentence), docs/reference/decision-ledger.md (a `decided` paragraph and the new token answer_file_invalid in "Exit tokens of the commands"; tests/asks/test_spec_examples.py parses this doc).
- Requirements contract: merged-requirements.md 10.1 and 10.4 (~lines 610 and 650) and the decided annotation fields; the plan text of Task 21 is the acceptance contract.
- Lesson from Task 20: a doc sentence about exit tokens or about which refusals leave a `flagged` line must be checked against the code (the ledger writer records `flagged event_conflict` for a changed body under one event id). Check every doc claim this task added (the decided paragraph, the token rows, the exit-code sentence) against the live code.
- Implementer's choices and risks to judge (blocking only if an acceptance criterion or the stated requirements are not met): `decided` does not require the current directory to be the Coordinator checkout (unlike `answer`); it finds that checkout with coordinator_checkout() and appends to Coordinator.jsonl from any registered checkout; a changed-body call makes the ledger writer add one `flagged event_conflict` line, which shows in the list of an open ask like any flag, while the decided line itself never moves the fingerprint; a new exit-2 token answer_file_invalid (missing, symlink, folder, pipe or non-UTF-8 answer file; an over-limit file gives `oversized`); `--seconds` rejects non-finite values; `--with-decide` without `--json` has no visible effect on the text list (Task 19 wiring, left alone); ruff format was run on four files including tests/asks/test_asks.py (check the diff of that file for unrelated reformatting).
- Evidence: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t21-test.log (consumers plus asks 136 passed; authority, spec examples, view, matching, callsite_static 407 passed; tests/asks plus tests/engine 1405 passed; ruff check and format pass). The package 5 gate (make test, lint, sync-dev, verify-sync) was started by the parent just before this review; its log will be .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t21-gate.log. Do not run make targets and do not run the gate; the parent checks it.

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
