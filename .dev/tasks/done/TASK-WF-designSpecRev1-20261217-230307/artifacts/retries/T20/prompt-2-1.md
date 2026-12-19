9347f4ccdb5fe25fb092f423fd9ee5449e8431f4
Review one task for spec compliance.

Task brief: ## Task 20: Add the answer command for the owner's chat words

Depends on: Task 6, Task 7, Task 8, Task 10, Task 19

In `src/superclaude/cli/asks/decision_commands.py` add `answer <code or ask id> --channel chat --transcript <path> --record <uuid> [--withdraw | --corrects <event_id>]` following requirements sections 7.1, 7.5, 7.8, 7.9 and 10.1. The command reads the owner's record from the transcript itself (the answer text is never an argument), refuses a record the machine-marker constant matches (exit 2 `machine_record`), requires a bound code equal to the argument (else exit 2 `pointer_mismatch`) or, when the record names no code, closes the named entry only if it is the only open entry in the whole fold (`match: named_by_cli`, else exit 2 `ambiguous`), checks the saved `payload_hash` (exit 2 `hash_mismatch` and a `flagged hash_mismatch` line), and appends `answered`, `withdrawn` or `corrected` with `by: coordinator:<name>`, `channel: chat`, `evidence_at`, `evidence` and the verbatim answer to the source of the checkout it runs in (`Coordinator.jsonl`). Before it reads the transcript it checks that the transcript is the coordinator's own (M-8): the command runs in the checkout `coordinator_checkout()` returns (Task 3; found by comparing `Path.cwd().resolve()` with that path, never by a new `git rev-parse --show-toplevel` literal, which `tests/engine/test_callsite_static.py` lines 101 to 111 would fail; review M-3), the transcript is a regular non-symlink `.jsonl` file, the record's `cwd` resolves to that checkout and the record's `sessionId` equals the transcript file name; otherwise it exits 2 `not_coordinator_transcript` and writes nothing (UNVERIFIED: the fields `cwd` and `sessionId` of a live transcript record; read one record under `~/.claude/projects/` before relying on them). The token is not in requirements section 8.1: list it in `docs/reference/decision-ledger.md` in a short section on the exit tokens of the commands, and in the command help; the requirements file is not edited. Damage rule (M-6): when ledger damage hides neither the `asked` line of the named entry nor the open set, the answer succeeds; when it hides either, the command exits 3 and appends nothing; the no-code fallback (the only open entry in the whole fold) refuses when damage could hide an open entry. Register `answer` on `asks_group` and add it to both command-list pins in `tests/asks/test_asks.py` (lines 747 to 748 and 751 to 760) and to the table in `docs/user-guide/cli-groups.md` (lines 133 to 137). `--channel relay` exits 2 `relay_deferred` and `--channel dashboard` exits 2 `dashboard_not_released` while the flag constant is False; worker-session free text is never accepted here. Exit 0 applied or duplicate, 2 refused (tokens of requirements section 8.1 including `unmatched`, `context_request`, `event_conflict`, `oversized`), 3 failure. Extend `tests/asks/test_decision_authority.py` and `tests/asks/test_decision_matching.py`, and add the `answer` command's closing site to the static allowed list of Task 8.

Covers: REQ-989003, REQ-989004, REQ-989006

Acceptance criteria:
- `uv run pytest tests/asks/test_decision_authority.py tests/asks/test_decision_matching.py tests/asks/test_asks.py tests/engine/test_callsite_static.py -v` passes with checks B, G, K and L: one closure per answered ask with the exact answer bytes, evidence location and channel in separate resolved history, identical results after a restart; a withdrawal is recorded as `withdrawn` and never counted as an answer; a chat record naming no code while two entries are open exits 2 `ambiguous` and writes nothing.
- An owner answer typed in the coordinator's chat closes exactly the matched entry; the relay and dashboard channels exit 2 and write nothing; an answer typed in a worker session is not accepted by this command and is not a closing path (the closers and the matching of worker-session answers are fixed in version 1 as documented).
- The command writes only the one line and the ledger answer path never sends or edits anything else: no Orca call and no git stage, commit, push, stash or fetch; its only git calls are the three read-only shapes of Task 3's lookup, `git remote get-url origin`, `git -C <absolute checkout> remote get-url origin` and `git -C <absolute checkout> worktree list --porcelain` (review M-3). A test records argv by patching both the git runner given to `coordinator_checkout()` and `subprocess.run` as `relay.py` uses it (`origin_repo_name`, lines 214 to 221), and asserts that every recorded git argv has one of those shapes and that no Orca argv appears.
- A paired fixture holds identical valid answer text, bound code and question hash in a coordinator transcript (applied) and in a worker transcript (exit 2 `not_coordinator_transcript`, nothing written).
- An answer succeeds when unrelated lines of the ledger are damaged; it exits 3 and appends nothing when the `asked` line or the open set cannot be read; the no-code fallback refuses when damage could hide an open entry.

AC ids (source order): T20.AC1; T20.AC2; T20.AC3; T20.AC4; T20.AC5
T20.AC1 = `uv run pytest tests/asks/test_decision_authority.py tests/asks/test_decision_matching.py tests/asks/test_asks.py tests/engine/test_callsite_static.py -v` passes with checks B, G, K and L: one closure per answered ask with the exact answer bytes, evidence location and channel in separate resolved history, identical results after a restart; a withdrawal is recorded as `withdrawn` and never counted as an answer; a chat record naming no code while two entries are open exits 2 `ambiguous` and writes nothing.
T20.AC2 = An owner answer typed in the coordinator's chat closes exactly the matched entry; the relay and dashboard channels exit 2 and write nothing; an answer typed in a worker session is not accepted by this command and is not a closing path (the closers and the matching of worker-session answers are fixed in version 1 as documented).
T20.AC3 = The command writes only the one line and the ledger answer path never sends or edits anything else: no Orca call and no git stage, commit, push, stash or fetch; its only git calls are the three read-only shapes of Task 3's lookup, `git remote get-url origin`, `git -C <absolute checkout> remote get-url origin` and `git -C <absolute checkout> worktree list --porcelain` (review M-3). A test records argv by patching both the git runner given to `coordinator_checkout()` and `subprocess.run` as `relay.py` uses it (`origin_repo_name`, lines 214 to 221), and asserts that every recorded git argv has one of those shapes and that no Orca argv appears.
T20.AC4 = A paired fixture holds identical valid answer text, bound code and question hash in a coordinator transcript (applied) and in a worker transcript (exit 2 `not_coordinator_transcript`, nothing written).
T20.AC5 = An answer succeeds when unrelated lines of the ledger are damaged; it exits 3 and appends nothing when the `asked` line or the open set cannot be read; the no-code fallback refuses when damage could hide an open entry.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 9347f4ccdb5fe25fb092f423fd9ee5449e8431f4
Diff against the start snapshot: diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
index 2da98db51..58dbfdd8e 100644
--- a/docs/reference/decision-ledger.md
+++ b/docs/reference/decision-ledger.md
@@ -90,6 +90,40 @@ Under the lock the writer looks for the `event_id` in the file. The same id with
 
 A reader handles `v` up to the highest it knows. A line with a higher `v` is not valid: it is skipped and counted as a `newer_version` problem, it makes the view incomplete, and writers refuse to append to a source that holds one. Adding an annotation event or an optional key does not bump `v`. Adding or changing a status event, or changing the meaning of a key, does.
 
+## Exit tokens of the commands
+
+`superclaude asks answer <code or ask id> --channel chat --transcript <path> --record <uuid> [--withdraw | --corrects <event id>]` prints one JSON object with `status` (`applied`, `duplicate`, `refused` or `failed`) and `reason` (a token below). Exit `0` is applied or a duplicate of a line already there, `2` is refused (the closing line is not written), `3` is a failure. The answer text is read from the owner's record in the transcript and is never an argument. Three refusals also leave one `flagged` line: `hash_mismatch` and `context_request` (written by the command, holding the owner's words) and `event_conflict` (written by the ledger writer, holding the refused body in `refused`; the writer records that refusal once).
+
+| Exit | Token | Meaning |
+|---|---|---|
+| 2 | `machine_record` | The record is automated text (a machine marker, an Orca notice, a nudge, a tool result), or it holds the question text or ask id outside a bound code |
+| 2 | `unbound_code` | The record names the code only as a mention |
+| 2 | `ambiguous_code` | The code matches two open asks |
+| 2 | `ambiguous` | The record names no code and the named ask is not the only open entry of the whole fold |
+| 2 | `pointer_mismatch` | The record binds a code that is not the argument |
+| 2 | `hash_mismatch` | The saved `payload_hash` is not the hash of the saved question |
+| 2 | `context_request` | The words are empty, a nudge, or end with a question mark |
+| 2 | `relay_deferred` | `--channel relay` has no writer in version 1 |
+| 2 | `dashboard_not_released` | `--channel dashboard` while `DASHBOARD_ANSWERS_RELEASED` is False |
+| 2 | `unsupported_channel` | `--channel dashboard` after that constant is True: the dashboard answer is not written by this command |
+| 2 | `event_conflict` | The same `event_id` is already in the source with a different body |
+| 2 | `oversized` | The line would pass the event or source size limit |
+| 2 | `unmatched` | No ask has that code or ask id, or `--corrects` names no closing line of that ask |
+| 2 | `not_coordinator_transcript` | The transcript is not a regular `.jsonl` file that is not a symbolic link, or the record's `cwd` is not the Coordinator checkout, or its `sessionId` is not the file name |
+| 2 | `not_coordinator_checkout` | The command was not run in the Coordinator checkout |
+| 2 | `record_not_found` | The transcript holds no record with that uuid |
+| 3 | `lock_timeout` | The source stayed locked for ten seconds |
+| 3 | `damaged_source` | Damaged lines could hide the open entries (the no-code case) or the ask itself |
+| 3 | `newer_version` | A line of a newer format could hide them, or the target source holds one |
+| 3 | `missing_source` | A source cannot be read at all, so the open entries are unknown |
+| 3 | `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` | Zero or two Coordinator checkouts |
+| 3 | `origin_unreadable`, `worktree_list_failed` | The git reads of the checkout lookup failed |
+| 3 | `io_error`, `exception` | A write failed, or an unexpected error |
+
+Damage rule: lines that cannot be read in some other source do not stop an answer. It exits 3 and appends nothing when the `asked` line of the named ask cannot be read, when a whole source cannot be read, or, for a record that names no code, when any damage could hide a second open entry.
+
+The tokens of `outstanding` and `repair` are listed with their commands in the user guide.
+
 ## Examples
 
 Each line is a standalone example, not one consistent history. The hashes and short codes are real: `payload_hash` was computed with `superclaude.cli.asks.store.payload_hash` over each example's kind, question and options, and each code is `q-` plus the first 6 hexadecimal characters of the SHA-256 of its ask id. The example asks are:
diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index a253160e1..ab8fd7746 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -138,8 +138,9 @@ New since 6.1.0. Operator only. It relays the questions that worker terminals le
 | `repair` | Operator repair of a damaged decision-ledger source file (issue 989). Takes `SOURCE` (the `.dev/decisions/<worktree>.jsonl` file) and `EVIDENCE_DIR`. It keeps a private copy of the original bytes in `EVIDENCE_DIR`, rewrites the source to the lines before the first damaged one, puts the later valid lines back with their old event ids, and appends a `repaired` line. Nothing runs it automatically. | the two arguments only |
 | `retire-copy` | Copies a worktree's decision-ledger sources to their mirrors in the Coordinator checkout and says whether they are equal (issue 989). `scripts/worktree_cleanup.py` runs it before it removes a worktree, so a worktree whose source and mirror differ is never removed. Takes `WORKTREE` (an absolute path). | `--annotate` (after the removal: write one `source_retired` line per still-open ask of that worktree to `Coordinator.jsonl`, once each) |
 | `outstanding` | Prints the decisions the owner has not made yet (issue 989): one line per open question, oldest first, with its options, after a first line `scan: <time of the last complete scan> <coverage labels>`. With no option it always prints the current list, or `No outstanding decisions.`, and never reads or writes the last-shown state. | `--if-changed` (print the list only when it changed since the last time it was printed for this Coordinator checkout, else one line `outstanding: unchanged <8 hex>`; an empty list that just became empty, or is empty on the first run, prints `outstanding: empty <8 hex>`; it takes no other option), `--json` (print the `decisions-view/1` read model), `--all` (with `--json`: add answered and withdrawn entries), `--with-decide` (with `--json`: add the Decide results of open entries) |
+| `answer` | Records the owner's words from the coordinator's chat as the one closing line of a decision (issue 989). Takes `TARGET` (a short code such as `q-ab12cd`, or an ask id). The answer text is never an argument: the command reads the record `--record` from the coordinator's own transcript `--transcript` and appends `answered` (or `withdrawn`, or `corrected`) to `Coordinator.jsonl`. Run it in the Coordinator checkout. | `--channel chat` (required; `relay` exits 2 `relay_deferred`, `dashboard` exits 2 `dashboard_not_released`), `--transcript PATH`, `--record UUID`, `--withdraw` (record a withdrawal), `--corrects EVENT_ID` (correct an earlier closing line; it excludes `--withdraw`) |
 
-Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. `repair` and `retire-copy` print one JSON object with a `status` and a `reason` token. `repair` exits `0` when it repaired the source, `2` when it refused and changed nothing (the source is not damaged or does not exist, holds a line of a newer format, or is a symlink; the exit code is the refusal's, not a usage error), and `3` when it failed (an evidence directory that cannot be written, a lock held past ten seconds, or an error after the source was replaced, in which case `changed` is `true` and `evidence_copy` names the file that holds the original bytes). `retire-copy` exits `0` when every source of the worktree equals its mirror (every byte through the source's last line feed; an unfinished last line is neither copied nor compared) or the worktree has no source, `2` when a source and its mirror differ, and `3` when it could not tell (no single Coordinator checkout, a busy lock, an I/O error). `outstanding --if-changed` exits `0` in three cases only: it printed a changed nonempty list (and then stored its fingerprint), it printed `outstanding: unchanged <8 hex>`, or it printed `outstanding: empty <8 hex>` (and stored it). Every other outcome exits `3` and prints one line `outstanding: failed <reason>`, where the reason is `exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source` (a registered source, or `Coordinator.jsonl`, absent or unreadable), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` or `state_write_failed` (a failed write of the stored fingerprint, also after the list was printed). A damaged source never advances the stored fingerprint. Without `--if-changed`, `outstanding` uses the same exit `3` on any failure; on damage it first prints `ledger damaged: <n> unreadable lines in <path>`, then the list built from the readable lines. Exit `1` is never produced on purpose, and a process killed by a signal prints no sentinel. The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
+Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. `repair` and `retire-copy` print one JSON object with a `status` and a `reason` token. `repair` exits `0` when it repaired the source, `2` when it refused and changed nothing (the source is not damaged or does not exist, holds a line of a newer format, or is a symlink; the exit code is the refusal's, not a usage error), and `3` when it failed (an evidence directory that cannot be written, a lock held past ten seconds, or an error after the source was replaced, in which case `changed` is `true` and `evidence_copy` names the file that holds the original bytes). `retire-copy` exits `0` when every source of the worktree equals its mirror (every byte through the source's last line feed; an unfinished last line is neither copied nor compared) or the worktree has no source, `2` when a source and its mirror differ, and `3` when it could not tell (no single Coordinator checkout, a busy lock, an I/O error). `outstanding --if-changed` exits `0` in three cases only: it printed a changed nonempty list (and then stored its fingerprint), it printed `outstanding: unchanged <8 hex>`, or it printed `outstanding: empty <8 hex>` (and stored it). Every other outcome exits `3` and prints one line `outstanding: failed <reason>`, where the reason is `exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source` (a registered source, or `Coordinator.jsonl`, absent or unreadable), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` or `state_write_failed` (a failed write of the stored fingerprint, also after the list was printed). A damaged source never advances the stored fingerprint. Without `--if-changed`, `outstanding` uses the same exit `3` on any failure; on damage it first prints `ledger damaged: <n> unreadable lines in <path>`, then the list built from the readable lines. Exit `1` is never produced on purpose, and a process killed by a signal prints no sentinel. `answer` prints one JSON object with a `status` and a `reason` token and exits `0` when it applied the line or the same line was already there, `2` when it refused and wrote nothing (or only a `flagged` line, for `hash_mismatch`, `context_request` and `event_conflict`), and `3` when it failed (a busy lock, a damaged or missing source that hides the question or the open entries, no single Coordinator checkout). The tokens are listed in [Exit tokens of the commands](../reference/decision-ledger.md#exit-tokens-of-the-commands). The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
 
 ## `superclaude contract`
 
diff --git a/src/superclaude/cli/asks/commands.py b/src/superclaude/cli/asks/commands.py
index 77982836d..dadb4abc7 100644
--- a/src/superclaude/cli/asks/commands.py
+++ b/src/superclaude/cli/asks/commands.py
@@ -18,6 +18,7 @@ from superclaude.cli.sweep import probes
 from . import module as ask_module
 from . import net, relay, store
 from .decision_commands import (
+    answer_command,
     outstanding_command,
     repair_command,
     retire_copy_command,
@@ -175,5 +176,6 @@ def net_status_command() -> None:
 
 # The decision ledger's commands (issue 989) live in ``decision_commands.py``.
 asks_group.add_command(outstanding_command)
+asks_group.add_command(answer_command)
 asks_group.add_command(repair_command)
 asks_group.add_command(retire_copy_command)
diff --git a/src/superclaude/cli/asks/decision_commands.py b/src/superclaude/cli/asks/decision_commands.py
index 5d30abe02..324449af0 100644
--- a/src/superclaude/cli/asks/decision_commands.py
+++ b/src/superclaude/cli/asks/decision_commands.py
@@ -4,19 +4,22 @@
 ``--annotate``, after it); ``repair`` is the operator repair of a damaged source. Both are thin
 wrappers: the work is in ``decision_store`` and its result maps to an exit code here. ``outstanding``
 (requirements 8) reads every source, folds them and prints the list the owner still has to decide,
-only when it changed if ``--if-changed`` is given. They are registered on ``asks_group`` by
+only when it changed if ``--if-changed`` is given. ``answer`` records the owner's chat words as the
+one closing line (requirements 7 and 10.1). They are registered on ``asks_group`` by
 ``commands.py``.
 """
 
 from __future__ import annotations
 
+import errno
 import json
 import os
+import stat
 import sys
 from dataclasses import dataclass, field
 from datetime import datetime
 from pathlib import Path
-from typing import NoReturn
+from typing import Any, NoReturn
 
 import click
 
@@ -29,12 +32,25 @@ from superclaude.cli.engine.state import (
     root_key,
 )
 from superclaude.cli.sweep import ledger as run_ledger
+from superclaude.cli.sweep.asks import _is_human_reply, _text_of
 
-from . import decision_store
+from . import decision_match as dm
+from . import decision_record, decision_store, relay
 from . import decision_view as view_mod
-from .decision_fold import fold
-from .decision_record import MAX_EVENT_BYTES, Problem
-from .decision_store import COORDINATOR_SOURCE, FILE_LEVEL, Failure, ReadResult
+from .decision_fold import CLOSING_EVENTS, Fold, Row, fold
+from .decision_ingest import _flag, _record_time
+from .decision_record import MAX_EVENT_BYTES, Problem, build_event_id
+from .decision_store import (
+    COORDINATOR_SOURCE,
+    FILE_LEVEL,
+    AppendResult,
+    Failure,
+    ReadResult,
+    _origin_name,
+    append,
+    coordinator_checkout,
+)
+from .store import payload_hash
 
 # Read when a command runs, so a test can shorten the wait for a busy lock.
 LOCK_TIMEOUT_S: float = LOCK_TIMEOUT_SECONDS
@@ -382,3 +398,395 @@ def outstanding_command(
             _fail(reason)
         click.echo(view_mod.render_outstanding(view))
     sys.exit(0 if reason is None else 3)
+
+
+# ------------------------------------------------------------------ answer (requirements 7, 10.1)
+
+
+class _Stop(Exception):
+    """The answer ends here: exit 2 (refused, nothing closed) or 3 (failed), with its token."""
+
+    def __init__(self, code: int, reason: str, detail: str | None = None):
+        super().__init__(reason)
+        self.code, self.reason, self.detail = code, reason, detail
+
+
+def _stop_for(result: AppendResult) -> _Stop:
+    """The stop of a refused append: ``event_conflict`` and ``oversized`` are refusals, the rest failures."""
+    code = 2 if result.reason in ("event_conflict", "oversized") else 3
+    return _Stop(code, result.reason or "refused", result.detail)
+
+
+def _owner_record(transcript: Path, uuid: str, checkout: Path) -> tuple[dict, Path]:
+    """The record ``uuid`` of the coordinator's own transcript, and that transcript's absolute path.
+
+    M-8: the transcript is a regular, non-symlink ``.jsonl`` file, the record's ``cwd`` is the
+    Coordinator checkout and its ``sessionId`` is the file name without ``.jsonl``. Else exit 2
+    ``not_coordinator_transcript`` and nothing is written.
+
+    Read from a live Claude Code transcript (``~/.claude/projects/<project folder>/<session id>.jsonl``)
+    on 2026-12-18: every ``user`` and ``assistant`` record carries ``cwd`` (the absolute working
+    folder) and ``sessionId`` (equal to the file name without ``.jsonl``), plus ``uuid``,
+    ``timestamp``, ``type``, ``message``, ``parentUuid``, ``isSidechain`` and ``gitBranch``. Other
+    record types (``attachment``, ``system``, ``queue-operation``) exist; a record with no ``cwd``
+    or no ``sessionId`` fails this check.
+    """
+    shown = Path(os.path.abspath(transcript))
+
+    def refuse(why: str) -> _Stop:
+        return _Stop(2, "not_coordinator_transcript", why)
+
+    if shown.suffix != ".jsonl":
+        raise refuse("not a .jsonl file")
+    try:
+        fd = os.open(shown, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
+    except OSError as exc:
+        if exc.errno in (errno.ENOENT, errno.ELOOP, errno.ENOTDIR):
+            raise refuse("missing, or a symbolic link") from exc
+        raise
+    try:
+        if not stat.S_ISREG(os.fstat(fd).st_mode):
+            raise refuse("not a regular file")
+    except BaseException:
+        os.close(fd)
+        raise
+    found: dict | None = None
+    with os.fdopen(fd, "rb") as handle:
+        needle = uuid.encode("utf-8")
+        for raw in handle:
+            if needle not in raw:
+                continue
+            try:
+                parsed = json.loads(raw)
+            except ValueError:
+                continue
+            if isinstance(parsed, dict) and parsed.get("uuid") == uuid:
+                found = parsed
+                break
+    if found is None:
+        raise _Stop(2, "record_not_found", str(shown))
+    cwd, session = found.get("cwd"), found.get("sessionId")
+    if not (
+        isinstance(cwd, str)
+        and os.path.isabs(cwd)
+        and Path(cwd).resolve() == checkout.resolve()
+        and session == shown.stem
+    ):
+        raise refuse("the record's cwd or sessionId is not this coordinator's")
+    return found, shown
+
+
+def _ask_of(row: Row) -> dict[str, Any]:
+    return {
+        "ask_id": row.ask_id,
+        "code": row.code,
+        "kind": row.kind,
+        "question": row.question,
+        "options": row.options,
+        "payload_hash": row.payload_hash,
+    }
+
+
+def _hash_cited(row: Row) -> str:
+    """The hash of the question as the ledger holds it, which is what the owner was shown.
+
+    A chat record cites no hash, so the answer points at the saved question text: it is hashed again
+    and compared with the saved ``payload_hash`` (``check_hash``). The relay stores ``options`` as
+    ``[]`` while the delivery store may have hashed a missing key, so an empty list is tried both ways.
+    """
+    forms = [row.options] if row.options else [row.options, None]
+    hashes = {
+        payload_hash({"kind": row.kind, "question": row.question, "options": o})
+        for o in forms
+    }
+    return row.payload_hash if row.payload_hash in hashes else min(hashes)
+
+
+def _closing_event(
+    kind: str,
+    row: Row,
+    *,
+    at: str,
+    answer: str,
+    text: str,
+    how: str,
+    shared: bool,
+    evidence: dict[str, str],
+    evidence_at: str | None,
+    corrects: str | None,
+) -> dict[str, Any]:
+    """The one closing event of ``asks answer``: ``answered``, ``withdrawn`` or ``corrected``.
+
+    The only place in the ledger commands that builds one (the static check of
+    ``tests/asks/test_decision_authority.py`` allows this function and no other here). ``answer`` is
+    the verbatim bound span (or the whole record when it names no code); ``text`` is the whole
+    record, kept as the ``reason`` of a withdrawal.
+    """
+    ref = evidence["record_uuid"]
+    parts = {"ref": ref} if kind == "answered" else {"record_uuid": ref}
+    event: dict[str, Any] = {
+        "event": kind,
+        "event_id": build_event_id(kind, ask_id=row.ask_id, **parts),
+        "ask_id": row.ask_id,
+        "at": at,
+        "answer": answer,
+        "channel": "chat",
+        "evidence_at": evidence_at,
+        "match": how,
+        "payload_hash": row.payload_hash,
+        "evidence": evidence,
+    }
+    if kind == "withdrawn":
+        event["reason"] = text
+    if kind == "corrected":
+        event["corrects"] = corrects
+        event["status"] = "answered"
+    elif shared:
+        event["shared_span"] = True
+    return event
+
+
+def _damage(result: Fold, own_source: Path) -> str | None:
+    """The token of line-level damage that could hide an entry, or None; whole-source loss stops here.
+
+    A source that cannot be read at all (a file-level problem) hides the open set: exit 3
+    ``missing_source`` whatever the argument is. The Coordinator's own source that does not exist
+    yet is an empty ledger for this command, because this command is what creates it. Damaged lines
+    and lines of a newer format are returned for the caller to weigh (M-6).
+    """
+    problems = [
+        p
+        for p in result.problems
+        if not (
+            p.offset == FILE_LEVEL
+            and p.reason == "missing_source"
+            and p.source == str(own_source)
+        )
+    ]
+    if any(p.offset == FILE_LEVEL for p in problems):
+        raise _Stop(3, "missing_source")
+    if problems:
+        return "damaged_source"
+    return "newer_version" if result.skipped_newer else None
+
+
+def _answer(
+    target: str,
+    channel: str,
+    transcript: Path,
+    uuid: str,
+    mode: str,
+    corrects: str | None,
+    git_runner: decision_store.GitRunner,
+    now: datetime,
+) -> dict[str, Any]:
+    """Run ``asks answer``; return what happened, or raise ``_Stop`` (refused or failed)."""
+    if channel == "relay":
+        raise _Stop(2, "relay_deferred")
+    if channel == "dashboard":
+        # the dashboard answer arrives through the adapter's ledger-answer/1, never this command
+        if not decision_record.DASHBOARD_ANSWERS_RELEASED:
+            raise _Stop(2, "dashboard_not_released")
+        raise _Stop(2, "unsupported_channel")
+
+    cwd = Path.cwd()
+    checkout = coordinator_checkout(git_runner, cwd)
+    if isinstance(checkout, Failure):
+        raise _Stop(3, checkout.reason)
+    if cwd.resolve() != checkout.root.resolve():
+        raise _Stop(2, "not_coordinator_checkout", str(checkout.root))
+    repo = _origin_name(git_runner, checkout.root)
+    if repo is None:
+        raise _Stop(3, "origin_unreadable")
+    by = f"coordinator:{relay.OBJECTIVE_PREFIX}{repo}"
+
+    record, shown = _owner_record(transcript, uuid, checkout.root)
+    text = _text_of(record)
+    if not _is_human_reply(record) or dm.refuse_machine_record(text):
+        raise _Stop(2, dm.MACHINE_RECORD)
+    evidence = {"record_uuid": uuid, "transcript": str(shown)}
+    stamp = iso_utc(now)
+    dest = checkout.source_path
+
+    try:
+        world = _read_world(git_runner, cwd)
+    except _Failed as exc:
+        raise _Stop(3, exc.reason) from exc
+    ledger = fold(world.pairs)
+    line_damage = _damage(ledger, dest)
+
+    rows = [r for r in ledger.rows if r.code is not None]
+    hits = [r for r in rows if target in (r.ask_id, r.code)]
+    named = [r for r in hits if r.status == "open"] or hits
+    if not named:  # a damaged line may be the ask's own asked line: then it cannot be said to be absent
+        raise _Stop(3, line_damage) if line_damage else _Stop(2, "unmatched")
+    if len(named) > 1:
+        raise _Stop(2, "ambiguous_code")
+    row = named[0]
+    ask = _ask_of(row)
+    if dm.refuse_machine_record(text, ask):
+        raise _Stop(2, dm.MACHINE_RECORD)
+
+    events = [e for _, r in world.pairs for e in r.events]
+    kind = {"answer": "answered", "withdraw": "withdrawn", "correct": "corrected"}[mode]
+    # the line of this very record is already in the ledger: a retry, which is a no-op
+    again = any(
+        e["ask_id"] == row.ask_id
+        and e["event"] == kind
+        and (e.get("evidence") or {}).get("record_uuid") == uuid
+        for e in events
+    )
+    if mode == "correct" and not any(
+        e["event_id"] == corrects
+        and e["ask_id"] == row.ask_id
+        and e["event"] in CLOSING_EVENTS
+        for e in events
+    ):
+        raise _Stop(2, "unmatched", "no closing event of that ask has that event id")
+
+    def note(reason: str, words: str) -> None:
+        flag = _flag(reason, row.ask_id, uuid, stamp, words=words, evidence=evidence)
+        result = append(dest, flag, by=by, lock_timeout=LOCK_TIMEOUT_S)
+        if not result.ok:
+            raise _stop_for(result)
+
+    open_asks = [_ask_of(r) for r in ledger.outstanding if r.code is not None]
+    asks = open_asks if row.status == "open" else [*open_asks, ask]
+    mine = [b for b in dm.bind_codes(text, asks) if b.code == row.code]
+    if mine:
+        bound = mine[0]
+        if bound.result == dm.AMBIGUOUS_CODE:
+            raise _Stop(2, "ambiguous_code")
+        if bound.result == dm.CONTEXT_REQUEST:
+            note("context_request", bound.answer)
+            raise _Stop(2, dm.CONTEXT_REQUEST)
+        words, how, shared = bound.answer, "bound_code", bound.shared_span
+    elif dm._bound_tokens(text):  # a bound code, but not the argument's
+        raise _Stop(2, "pointer_mismatch")
+    elif row.code in text:  # the argument's code, named only as a mention
+        raise _Stop(2, "unbound_code")
+    else:
+        words, how, shared = text, "named_by_cli", False
+        if text.strip().endswith("?"):
+            note("context_request", text)
+            raise _Stop(2, dm.CONTEXT_REQUEST)
+        # No code in the record: only the one open entry of the whole fold may be named (7.5). A
+        # correction names its entry by the event id it corrects, and a retry of a recorded line
+        # is a no-op; neither needs the entry to be open.
+        if mode != "correct" and not again:
+            only = [r.ask_id for r in ledger.outstanding]
+            if only != [row.ask_id]:
+                raise _Stop(2, "ambiguous" if len(only) > 1 else "unmatched")
+            if line_damage:  # damage could hide a second open entry
+                raise _Stop(3, line_damage)
+
+    binding = dm.Binding(row.code or "", row.ask_id, dm.ANSWER, words)
+    if dm.check_hash(binding, ask, _hash_cited(row)).result == dm.HASH_MISMATCH:
+        note(dm.HASH_MISMATCH, words)
+        raise _Stop(2, dm.HASH_MISMATCH)
+
+    event = _closing_event(
+        kind,
+        row,
+        at=stamp,
+        answer=words,
+        text=text,
+        how=how,
+        shared=shared,
+        evidence=evidence,
+        evidence_at=_record_time(record),
+        corrects=corrects,
+    )
+    result = append(dest, event, by=by, lock_timeout=LOCK_TIMEOUT_S)
+    if not result.ok:
+        raise _stop_for(result)
+    return {
+        "status": "applied" if result.status == "appended" else "duplicate",
+        "reason": None,
+        "detail": None,
+        "ask_id": row.ask_id,
+        "event_id": event["event_id"],
+        "match": how,
+        "by": by,
+        "source": str(dest),
+    }
+
+
+@click.command("answer")
+@click.argument("target")
+@click.option(
+    "--channel",
+    type=click.Choice(["chat", "relay", "dashboard"]),
+    required=True,
+    help="chat is the only channel this command writes; relay and dashboard are refused.",
+)
+@click.option(
+    "--transcript",
+    type=click.Path(path_type=Path),
+    required=True,
+    help="The coordinator's own transcript (.jsonl) that holds the owner's record.",
+)
+@click.option(
+    "--record", "record_uuid", required=True, help="The uuid of the owner's record."
+)
+@click.option(
+    "--withdraw", is_flag=True, help="Record the owner's words as a withdrawal."
+)
+@click.option(
+    "--corrects",
+    default=None,
+    help="The event id of the closing event this record corrects.",
+)
+def answer_command(
+    target: str,
+    channel: str,
+    transcript: Path,
+    record_uuid: str,
+    withdraw: bool,
+    corrects: str | None,
+) -> None:
+    """Record the owner's chat words as the answer to TARGET (a short code or an ask id).
+
+    The answer text is never an argument: the command reads the record --record from the
+    coordinator's own --transcript and writes one line to Coordinator.jsonl. Run it in the Coordinator
+    checkout. Exit 0: applied, or the same line was already there. Exit 2: refused, nothing closed;
+    the reason is one of machine_record, unbound_code, ambiguous_code, ambiguous, pointer_mismatch,
+    hash_mismatch, context_request, relay_deferred, dashboard_not_released, unsupported_channel,
+    event_conflict, oversized, unmatched, not_coordinator_transcript, not_coordinator_checkout or
+    record_not_found. Exit 3: failed (lock_timeout, damaged_source, newer_version, missing_source,
+    coordinator_checkout_missing, coordinator_checkout_ambiguous, origin_unreadable,
+    worktree_list_failed, io_error, exception).
+    """
+    if withdraw and corrects is not None:
+        raise click.UsageError("--withdraw and --corrects exclude each other")
+    mode = "withdraw" if withdraw else "correct" if corrects is not None else "answer"
+    try:
+        out = _answer(
+            target,
+            channel,
+            transcript,
+            record_uuid,
+            mode,
+            corrects,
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
index e7d0d6ddd..69d2d177e 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -993,7 +993,7 @@ def test_the_retire_command_exits_1_when_the_job_cannot_be_removed(monkeypatch):
     assert result.exit_code == 1 and json.loads(result.output)["status"] == "failed"
 
 
-def test_the_asks_group_has_the_relay_retire_status_repair_retire_copy_and_outstanding_commands_only():
+def test_the_asks_group_has_the_relay_retire_status_repair_retire_copy_outstanding_and_answer_commands_only():
     assert set(commands.asks_group.commands) == {
         "relay",
         "retire-net",
@@ -1001,6 +1001,7 @@ def test_the_asks_group_has_the_relay_retire_status_repair_retire_copy_and_outst
         "repair",
         "retire-copy",
         "outstanding",
+        "answer",
     }
 
 
@@ -1014,6 +1015,7 @@ def test_superclaude_asks_help_lists_exactly_the_commands_the_user_guide_names()
     block = result.output.split("Commands:", 1)[1]
     names = sorted(ln.split()[0] for ln in block.splitlines() if ln.startswith("  "))
     assert names == [
+        "answer",
         "net-status",
         "outstanding",
         "relay",
diff --git a/tests/asks/test_decision_authority.py b/tests/asks/test_decision_authority.py
index 443a4439c..65faf3a05 100644
--- a/tests/asks/test_decision_authority.py
+++ b/tests/asks/test_decision_authority.py
@@ -5,13 +5,14 @@ Three layers, then the authority table:
 1. Static: the source of every ``decision_*.py`` module is parsed, and a closing event
    (``answered``, ``withdrawn``, ``corrected``) may be built only at an allowed site. The allowed
    sites are the selection path of ``decision_ingest.py`` (``selection_answer``, added by Task 10)
-   and the ``answer`` command of ``decision_commands.py`` (Task 20 adds it; that module does not
-   exist yet). Any other construction site fails. The checker is itself tested on fake module
-   sources, so a passing run proves it can fail.
+   and the closing event of the ``answer`` command in ``decision_commands.py``
+   (``_closing_event``, added by Task 20). Any other construction site fails. The checker is
+   itself tested on fake module sources, so a passing run proves it can fail.
 2. Property: random transcripts of automated records and no owner record, run through the real
    ``decision_ingest.settle_records`` (the selection path and the worker-session flags), find zero
    closing events and no machine record passed off as a person's words. The ``asks answer`` closer
-   of Task 20 is not part of the tick path and is tested there.
+   of Task 20 is not part of the tick path; its tests are at the end of this file and in
+   ``test_decision_matching.py``.
 3. Fold: every annotation kind, every unknown event name and every ``asks.json`` resolution value
    leave an open entry open.
 
@@ -22,21 +23,32 @@ from __future__ import annotations
 
 import ast
 import itertools
+import json
 import random
+import subprocess
 from collections.abc import Iterable
 from dataclasses import dataclass
 from pathlib import Path
 
 import pytest
 
+from superclaude.cli.asks import commands as asks_commands
+from superclaude.cli.asks import decision_commands as dc
 from superclaude.cli.asks import decision_fold as df
 from superclaude.cli.asks import decision_ingest as di
 from superclaude.cli.asks import decision_match as dm
 from superclaude.cli.asks import decision_record as rec
 from superclaude.cli.asks.decision_record import Problem, build_event_id, validate_line
-from superclaude.cli.asks.decision_store import ReadResult, Source, append, read_source
+from superclaude.cli.asks.decision_store import (
+    AppendResult,
+    ReadResult,
+    Source,
+    append,
+    read_source,
+)
 from superclaude.cli.asks.relay import format_body
 from superclaude.cli.asks.store import payload_hash
+from tests.asks import test_decision_matching as tm
 from tests.asks.test_decision_matching import block, require_stand_in
 from tests.asks.test_decision_store import (
     ASK,
@@ -57,9 +69,11 @@ CLOSING = ("answered", "withdrawn", "corrected")
 
 # The two code paths that may build a closing event (design section 3), each as
 # ``(module file name, qualified function name)``. Task 10 added the selection path of
-# ``decision_ingest.py``; Task 20 adds the ``answer`` command of ``decision_commands.py``.
+# ``decision_ingest.py``; Task 20 adds the closing event of the ``answer`` command of
+# ``decision_commands.py``.
 ALLOWED_SITES: tuple[tuple[str, str], ...] = (
     ("decision_ingest.py", "selection_answer"),
+    ("decision_commands.py", "_closing_event"),
 )
 ALLOWED_MODULES = ("decision_ingest.py", "decision_commands.py")
 
@@ -259,12 +273,14 @@ def assert_only_allowed(
 
 def test_no_ledger_module_builds_a_closing_event_outside_the_allowed_sites() -> None:
     sources = load_sources()
-    # The four modules of Tasks 1 to 7 exist; a loader that found nothing would pass vacuously.
+    # The modules of Tasks 1 to 20 exist; a loader that found nothing would pass vacuously.
     assert {
         "decision_record.py",
         "decision_store.py",
         "decision_fold.py",
         "decision_match.py",
+        "decision_ingest.py",
+        "decision_commands.py",
     } <= set(sources)
     assert_only_allowed(sources)
 
@@ -326,6 +342,27 @@ def test_the_selection_path_is_the_only_closing_site_of_the_ingest_module() -> N
     assert forbidden_reads(text, "selection_answer") == []
 
 
+def test_the_closing_event_builder_is_the_only_closing_site_of_the_commands_module() -> (
+    None
+):
+    text = load_sources()["decision_commands.py"]
+    sites = closing_sites(text, "decision_commands.py")
+    assert sites and {s.function for s in sites} == {"_closing_event"}
+    assert forbidden_reads(text, "_closing_event") == []
+    # a second builder next to it fails the check, and so does a read of an automated source in it
+    extra = 'def sneaky(a):\n    return {"event": "withdrawn", "ask_id": a}\n'
+    found = violations({**load_sources(), "decision_commands.py": text + "\n" + extra})
+    assert len(found) == 1 and found[0].startswith("decision_commands.py:"), found
+    reading = text.replace(
+        '    ref = evidence["record_uuid"]\n',
+        '    ref = evidence["record_uuid"]\n    worker_done = ref\n',
+        1,
+    )
+    assert reading != text
+    found = violations({**load_sources(), "decision_commands.py": reading})
+    assert [f for f in found if "reads an automated source" in f], found
+
+
 def test_a_second_closing_site_in_the_ingest_module_fails_the_check() -> None:
     """The allowed site is one function, not the module: any other builder there fails."""
     text = load_sources()["decision_ingest.py"]
@@ -1204,3 +1241,475 @@ def test_a_machine_close_on_one_ask_never_closes_it_while_a_real_close_counts(
     out = fold_of(root, [ask_event(), other, good, fake])
     assert [r.ask_id for r in out.outstanding] == [other["ask_id"]]
     assert [r.ask_id for r in out.resolved] == [ASK]
+
+
+# ========================== Task 20: the `asks answer` closer (checks B, G, K, M-6, M-8, M-3)
+#
+# The real command, the real fold, real files under ``tmp_path`` (``tm.AnswerWorld`` asserts every
+# writable root is temporary). The transcripts are stand-ins built with the fields of a live record
+# (``cwd``, ``sessionId``, ...); no test here builds a tool result, so none carries ``stand_in``.
+
+
+@pytest.fixture
+def aw(tmp_path: Path, monkeypatch) -> tm.AnswerWorld:
+    return tm.AnswerWorld(tmp_path, monkeypatch)
+
+
+def snapshot(world: tm.AnswerWorld) -> dict[str, bytes]:
+    """Every file under the worktrees and the transcripts: a refused answer changes none of them."""
+    return {str(p): p.read_bytes() for p in world.base.rglob("*") if p.is_file()} | {
+        str(p): p.read_bytes() for p in world.projects.rglob("*") if p.is_file()
+    }
+
+
+def test_check_b_one_closure_per_answered_ask_with_exact_bytes_evidence_and_channel(aw):
+    aw.write_asks(tm.real_ask(1), tm.real_ask(2), tm.real_ask(3))
+    words = {1: "main \u2014 \u00fcber alles", 2: "skip it,\nbut keep the log"}
+    for n, text in words.items():
+        code, out = aw.say(f"q-{n:06x}", f"q-{n:06x}: {text}", f"rec-{n}")
+        assert (code, out["status"]) == (0, "applied")
+    assert [(e["event"], e["ask_id"]) for e in aw.lines()] == [
+        ("answered", tm.ask_id(1)),
+        ("answered", tm.ask_id(2)),
+    ]
+    out = aw.folded()
+    assert [r.ask_id for r in out.outstanding] == [tm.ask_id(3)]
+    done = {r.ask_id: r for r in out.resolved}
+    assert set(done) == {tm.ask_id(1), tm.ask_id(2)}
+    shown = str(aw.projects / "folder" / f"{tm.COORD_SESSION}.jsonl")
+    for n, text in words.items():
+        r = done[tm.ask_id(n)]
+        assert r.answer == text  # the exact bytes of the bound span
+        assert (r.channel, r.by, r.match, r.via, r.status) == (
+            "chat",
+            tm.COORD_BY,
+            "bound_code",
+            "answered",
+            "answered",
+        )
+        assert r.evidence == {"record_uuid": f"rec-{n}", "transcript": shown}
+        assert (r.evidence_at, r.source) == (tm.OWNER_TIME, "Coordinator.jsonl")
+        assert r.seconds is not None and r.seconds_reason is None
+    # the answer lives in the resolved history only, never in a row of the outstanding list
+    assert not any(hasattr(row, "answer") for row in out.rows)
+
+
+def test_check_b_the_same_result_after_a_restart_and_a_second_run_writes_nothing(aw):
+    aw.write_asks(tm.real_ask(1), tm.real_ask(2))
+    aw.say("q-000001", "q-000001: approved")
+    first, held = aw.folded().to_json(), aw.coord_source.read_bytes()
+    assert (
+        aw.folded().to_json() == first
+    )  # a restart: the files read again by a new fold
+    again = aw.say("q-000001", "q-000001: approved")
+    assert (again[0], again[1]["status"]) == (0, "duplicate")
+    assert aw.coord_source.read_bytes() == held and aw.folded().to_json() == first
+
+
+def test_check_g_a_withdrawal_is_recorded_as_withdrawn_and_never_counted_as_an_answer(
+    aw,
+):
+    aw.write_asks(tm.real_ask(1), tm.real_ask(2))
+    text = "q-000001: drop this one, it is not needed"
+    code, out = aw.say("q-000001", text, "rec-w", "--withdraw")
+    assert (code, out["status"]) == (0, "applied")
+    (line,) = aw.lines()
+    assert (line["event"], line["channel"], line["match"]) == (
+        "withdrawn",
+        "chat",
+        "bound_code",
+    )
+    assert (line["answer"], line["reason"]) == ("drop this one, it is not needed", text)
+    out_fold = aw.folded()
+    (done,) = out_fold.resolved
+    assert (done.status, done.via, done.seconds, done.seconds_reason) == (
+        "withdrawn",
+        "withdrawn",
+        None,
+        None,
+    )
+    assert [r.ask_id for r in out_fold.outstanding] == [tm.ask_id(2)]
+    assert not any(e["event"] == "answered" for e in aw.lines())
+
+    # an answer after a withdrawal is not refused: the fold shows double_close until a correction
+    assert aw.say("q-000001", "q-000001: no, approve it after all", "rec-a")[0] == 0
+    names = [f.name for f in aw.folded().flags if f.ask_id == tm.ask_id(1)]
+    assert names == ["double_close"]
+    fixed = aw.say(
+        "q-000001", "q-000001: approved, final", "rec-c", "--corrects", line["event_id"]
+    )
+    assert (fixed[0], fixed[1]["status"]) == (0, "applied")
+    after = aw.folded()
+    assert [f.name for f in after.flags if f.ask_id == tm.ask_id(1)] == []
+    (settled,) = [r for r in after.resolved if r.ask_id == tm.ask_id(1)]
+    assert (settled.status, settled.via, settled.answer) == (
+        "answered",
+        "corrected",
+        "approved, final",
+    )
+
+
+def test_a_correction_must_name_a_closing_line_of_that_ask_and_excludes_withdraw(aw):
+    aw.write_asks(tm.real_ask(1), tm.real_ask(2))
+    assert aw.say("q-000002", "q-000002: yes", "rec-2")[0] == 0
+    held = snapshot(aw)
+    other = aw.lines()[0]["event_id"]  # a closing line of ask 2, named for ask 1
+    code, out = aw.say("q-000001", "q-000001: yes", "rec-x", "--corrects", other)
+    assert (code, out["reason"]) == (2, "unmatched")
+    code, out = aw.say("q-000001", "q-000001: yes", "rec-x", "--corrects", "answered:x")
+    assert (code, out["reason"]) == (2, "unmatched")
+    path = aw.transcript(aw.owner("rec-y", "q-000001: yes"))
+    both = aw.run("q-000001", path, "rec-y", "--withdraw", "--corrects", other)
+    assert both.exit_code == 2 and "exclude each other" in both.output
+    assert {k: v for k, v in snapshot(aw).items() if "folder" not in k} == {
+        k: v for k, v in held.items() if "folder" not in k
+    }
+
+
+def test_check_k_the_owner_answer_in_the_coordinator_chat_closes_exactly_the_matched_entry(
+    aw,
+):
+    aw.write_asks(tm.real_ask(1), tm.real_ask(2), tm.real_ask(3))
+    before = {r.ask_id: r for r in aw.folded().rows}
+    assert aw.say("q-000002", "q-000002: use master")[0] == 0
+    after = {r.ask_id: r for r in aw.folded().rows}
+    assert after[tm.ask_id(2)].status == "answered"
+    for n in (1, 3):
+        assert after[tm.ask_id(n)] == before[tm.ask_id(n)]
+    (line,) = aw.lines()
+    assert line["ask_id"] == tm.ask_id(2)
+
+
+WORKER_SESSION = tm.SESSION
+
+
+def test_check_k_the_paired_fixture_applies_from_the_coordinator_and_not_from_a_worker(
+    aw,
+):
+    """Identical valid answer text, bound code and question hash in two transcripts."""
+    aw.write_asks(tm.real_ask(1))
+    words = "q-000001: approved"
+    coordinator = aw.transcript(aw.assistant(), aw.owner("rec-1", words))
+    worker = aw.transcript(
+        aw.assistant("w-0", cwd=aw.wt, session=WORKER_SESSION),
+        aw.owner("rec-1", words, cwd=aw.wt, session=WORKER_SESSION),
+        session=WORKER_SESSION,
+    )
+    held = snapshot(aw)
+    refused = aw.run("q-000001", worker, "rec-1")
+    assert refused.exit_code == 2
+    assert json.loads(refused.output)["reason"] == "not_coordinator_transcript"
+    assert snapshot(aw) == held and aw.coord_source.read_bytes() == b""
+    assert tm.status_of(aw) == {tm.ask_id(1): "open"}
+
+    applied = aw.run("q-000001", coordinator, "rec-1")
+    assert (applied.exit_code, json.loads(applied.output)["status"]) == (0, "applied")
+    (line,) = aw.lines()
+    assert line["payload_hash"] == tm.real_ask(1)["payload_hash"]
+    assert tm.status_of(aw) == {tm.ask_id(1): "answered"}
+
+
+def build_untrusted(aw: tm.AnswerWorld, name: str) -> tuple[Path, str]:
+    """A transcript path that is not the coordinator's own, and the token it must give."""
+    words = "q-000001: approved"
+    good = aw.owner("rec-1", words)
+    if name == "worker cwd":
+        record = aw.owner("rec-1", words, cwd=aw.wt)
+    elif name == "other session id":
+        record = aw.owner("rec-1", words, session="not-the-file-name")
+    elif name == "no cwd":
+        record = {k: v for k, v in good.items() if k != "cwd"}
+    elif name == "no session id":
+        record = {k: v for k, v in good.items() if k != "sessionId"}
+    elif name == "relative cwd":
+        record = aw.owner("rec-1", words, cwd="Coordinator")
+    else:
+        record = good
+    path = aw.transcript(aw.assistant(), record)
+    if name == "symbolic link":
+        link = path.with_name("link.jsonl")
+        link.symlink_to(path)
+        return link, "not_coordinator_transcript"
+    if name == "wrong suffix":
+        return path.rename(path.with_suffix(".json")), "not_coordinator_transcript"
+    if name == "missing file":
+        return path.with_name("gone.jsonl"), "not_coordinator_transcript"
+    if name == "directory":
+        folder = path.with_name("dir.jsonl")
+        folder.mkdir()
+        return folder, "not_coordinator_transcript"
+    if name == "record not in the file":
+        return path.with_name(path.name), "record_not_found"
+    return path, "not_coordinator_transcript"
+
+
+UNTRUSTED = (
+    "worker cwd",
+    "other session id",
+    "no cwd",
+    "no session id",
+    "relative cwd",
+    "symbolic link",
+    "wrong suffix",
+    "missing file",
+    "directory",
+    "record not in the file",
+)
+
+
+@pytest.mark.parametrize("name", UNTRUSTED)
+def test_a_transcript_that_is_not_the_coordinator_s_own_is_refused_and_writes_nothing(
+    aw, name
+):
+    aw.write_asks(tm.real_ask(1))
+    path, token = build_untrusted(aw, name)
+    held = snapshot(aw)
+    uuid = "rec-2" if name == "record not in the file" else "rec-1"
+    result = aw.run("q-000001", path, uuid)
+    assert (result.exit_code, json.loads(result.output)["reason"]) == (2, token)
+    assert snapshot(aw) == held
+    assert tm.status_of(aw) == {tm.ask_id(1): "open"}
+
+
+@pytest.mark.parametrize(
+    ("channel", "reason"),
+    [("relay", "relay_deferred"), ("dashboard", "dashboard_not_released")],
+)
+def test_the_relay_and_dashboard_channels_exit_2_and_write_nothing(aw, channel, reason):
+    aw.write_asks(tm.real_ask(1))
+    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
+    held = snapshot(aw)
+    result = aw.run("q-000001", path, "rec-1", channel=channel)
+    assert (result.exit_code, json.loads(result.output)["reason"]) == (2, reason)
+    assert snapshot(aw) == held
+
+
+def test_the_dashboard_channel_is_not_taken_here_even_after_its_constant_is_released(
+    aw,
+):
+    aw.write_asks(tm.real_ask(1))
+    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
+    aw.monkeypatch.setattr(rec, "DASHBOARD_ANSWERS_RELEASED", True)
+    held = snapshot(aw)
+    result = aw.run("q-000001", path, "rec-1", channel="dashboard")
+    assert (result.exit_code, json.loads(result.output)["reason"]) == (
+        2,
+        "unsupported_channel",
+    )
+    assert snapshot(aw) == held
+
+
+def test_a_worker_session_channel_is_not_a_channel_of_this_command(aw):
+    aw.write_asks(tm.real_ask(1))
+    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
+    held = snapshot(aw)
+    result = aw.run("q-000001", path, "rec-1", channel="worker_session")
+    assert result.exit_code == 2 and "worker_session" in result.output
+    assert snapshot(aw) == held
+
+
+@pytest.mark.parametrize("where", ["wt", "main"])
+def test_the_command_run_outside_the_coordinator_checkout_is_refused(aw, where):
+    aw.write_asks(tm.real_ask(1))
+    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
+    aw.monkeypatch.chdir(getattr(aw, where))
+    held = snapshot(aw)
+    result = aw.run("q-000001", path, "rec-1")
+    assert (result.exit_code, json.loads(result.output)["reason"]) == (
+        2,
+        "not_coordinator_checkout",
+    )
+    assert snapshot(aw) == held
+
+
+@pytest.mark.parametrize(
+    ("kept", "token"),
+    [
+        (("main", "wt"), "coordinator_checkout_missing"),
+        (("main", "coord", "coord"), "coordinator_checkout_ambiguous"),
+    ],
+)
+def test_no_single_coordinator_checkout_is_a_failure_that_writes_nothing(
+    aw, kept, token
+):
+    aw.write_asks(tm.real_ask(1))
+    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
+    where = {"main": aw.main, "wt": aw.wt, "coord": aw.coord}
+    branch = {"main": "master", "wt": "ironbelly/issue-989", "coord": "Coordinator"}
+    entries = []
+    for i, name in enumerate(kept):
+        folder = where[name] if kept.count(name) == 1 else aw.base / f"extra{i}"
+        entries.append((folder, branch[name]))
+    aw.git.listing = tm.porcelain(*entries)
+    held = snapshot(aw)
+    result = aw.run("q-000001", path, "rec-1")
+    assert (result.exit_code, json.loads(result.output)["reason"]) == (3, token)
+    assert snapshot(aw) == held
+
+
+def is_read_only_git(argv: list[str]) -> bool:
+    """The three shapes of the Coordinator lookup (design 5, requirements 6.2)."""
+    if argv == ["git", "remote", "get-url", "origin"]:
+        return True
+    return (
+        argv[:2] == ["git", "-C"]
+        and argv[2].startswith("/")
+        and argv[3:]
+        in (["remote", "get-url", "origin"], ["worktree", "list", "--porcelain"])
+    )
+
+
+def test_the_answer_makes_only_the_three_read_only_git_calls_and_no_orca_call(aw):
+    aw.write_asks(tm.real_ask(1))
+    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
+    started: list[list[str]] = []
+
+    def recorder(
+        argv, *args, **kwargs
+    ):  # ``subprocess.run`` as ``relay.origin_repo_name`` uses it
+        started.append(list(argv))
+        return subprocess.CompletedProcess(
+            argv,
+            0,
+            stdout="https://github.com/IronbellyOrg/IronClaude.git\n",
+            stderr="",
+        )
+
+    def no_orca(*args, **kwargs):
+        raise AssertionError("an Orca call")
+
+    aw.monkeypatch.setattr(subprocess, "run", recorder)
+    aw.monkeypatch.setattr(asks_commands, "orca_runner", no_orca)
+    result = aw.run("q-000001", path, "rec-1")
+    assert result.exit_code == 0, result.output
+    seen = [["git", *argv] for argv in aw.git.seen] + started
+    assert seen and all(is_read_only_git(argv) for argv in seen), seen
+    assert not any("orca" in part for argv in seen for part in argv)
+    assert not any(
+        word in argv
+        for argv in seen
+        for word in ("commit", "push", "add", "stash", "fetch")
+    )
+    assert (
+        len(aw.lines()) == 1
+    )  # the one ledger line, and nothing else was written there
+
+
+def test_the_read_only_shape_check_fails_on_a_write_shape():
+    for bad in (
+        ["git", "add", "-A"],
+        ["git", "-C", "/x", "stash"],
+        ["git", "-C", "relative", "remote", "get-url", "origin"],
+        ["orca", "worktree", "list"],
+    ):
+        assert not is_read_only_git(bad)
+
+
+# ----------------------------------------------- damage (M-6): what an answer may and may not need
+
+
+def damage_mirror(world: tm.AnswerWorld, line: bytes = b"{not json\n") -> Path:
+    """A retired worktree's mirror in the Coordinator folder holding one unreadable line."""
+    mirror = world.coord / ".dev" / "decisions" / "issue-5.jsonl"
+    mirror.write_bytes(line)
+    return mirror
+
+
+def test_m6_an_answer_succeeds_when_unrelated_lines_of_the_ledger_are_damaged(aw):
+    aw.write_asks(tm.real_ask(1), tm.real_ask(2))
+    damage_mirror(aw)
+    aw.coord_source.write_bytes(b"a damaged line in the target source\n")
+    code, out = aw.say("q-000001", "q-000001: approved")
+    assert (code, out["status"]) == (0, "applied")
+    assert [e["event"] for e in read_source(aw.coord_source).events] == ["answered"]
+    assert tm.status_of(aw) == {tm.ask_id(1): "answered", tm.ask_id(2): "open"}
+
+
+def test_m6_an_answer_exits_3_and_appends_nothing_when_the_asked_line_cannot_be_read(
+    aw,
+):
+    path = aw.write_asks(tm.real_ask(1))
+    path.write_bytes(b"{the asked line is damaged\n")
+    held = snapshot(aw)
+    code, out = aw.say("q-000001", "q-000001: approved")
+    assert (code, out["status"], out["reason"]) == (3, "failed", "damaged_source")
+    assert aw.coord_source.read_bytes() == b""
+    assert {k: v for k, v in snapshot(aw).items() if "folder" not in k} == {
+        k: v for k, v in held.items() if "folder" not in k
+    }
+
+
+def test_m6_an_answer_exits_3_and_appends_nothing_when_a_source_cannot_be_read_at_all(
+    aw,
+):
+    aw.write_asks(tm.real_ask(1))
+    (aw.wt2 / ".dev" / "decisions" / "issue-7.jsonl").mkdir(parents=True)  # unreadable
+    code, out = aw.say("q-000001", "q-000001: approved")
+    assert (code, out["status"], out["reason"]) == (3, "failed", "missing_source")
+    assert aw.coord_source.read_bytes() == b""
+
+
+@pytest.mark.parametrize(
+    ("line", "token"),
+    [
+        (b"{not json\n", "damaged_source"),
+        (b'{"v":2,"event":"asked"}\n', "newer_version"),
+    ],
+)
+def test_m6_the_no_code_fallback_refuses_when_damage_could_hide_an_open_entry(
+    aw, line, token
+):
+    aw.write_asks(tm.real_ask(1))
+    damage_mirror(aw, line)
+    code, out = aw.say("q-000001", "go ahead with master")
+    assert (code, out["status"], out["reason"]) == (3, "failed", token)
+    assert aw.coord_source.read_bytes() == b""
+    # the same words with the bound code do not need the open set: they apply
+    assert aw.say("q-000001", "q-000001: go ahead with master", "rec-2")[0] == 0
+
+
+def test_m6_two_open_entries_and_no_code_stay_ambiguous_whatever_the_damage(aw):
+    aw.write_asks(tm.real_ask(1), tm.real_ask(2))
+    damage_mirror(aw)
+    code, out = aw.say("q-000001", "go ahead with master")
+    assert (code, out["reason"]) == (2, "ambiguous")
+    assert aw.coord_source.read_bytes() == b""
+
+
+def test_a_newer_format_line_in_the_target_source_fails_the_append_with_nothing_written(
+    aw,
+):
+    aw.write_asks(tm.real_ask(1))
+    aw.coord_source.write_bytes(b'{"v":2,"event":"asked"}\n')
+    held = aw.coord_source.read_bytes()
+    code, out = aw.say("q-000001", "q-000001: approved")
+    assert (code, out["reason"]) == (3, "newer_version")
+    assert aw.coord_source.read_bytes() == held
+
+
+def test_the_first_answer_creates_a_missing_coordinator_source(aw):
+    aw.write_asks(tm.real_ask(1))
+    aw.coord_source.unlink()
+    code, out = aw.say("q-000001", "q-000001: approved")
+    assert (code, out["status"]) == (0, "applied")
+    assert [e["event"] for e in aw.lines()] == ["answered"]
+
+
+def test_a_busy_lock_and_an_unexpected_error_are_exit_3_failures(aw):
+    aw.write_asks(tm.real_ask(1))
+    path = aw.transcript(aw.assistant(), aw.owner("rec-1", "q-000001: approved"))
+    aw.monkeypatch.setattr(
+        dc, "append", lambda *a, **k: AppendResult("refused", "lock_timeout")
+    )
+    busy = aw.run("q-000001", path, "rec-1")
+    assert (busy.exit_code, json.loads(busy.output)["reason"]) == (3, "lock_timeout")
+
+    def boom(*args, **kwargs):
+        raise RuntimeError("disk gone")
+
+    aw.monkeypatch.setattr(dc, "_read_world", boom)
+    broke = aw.run("q-000001", path, "rec-1")
+    out = json.loads(broke.output)
+    assert (broke.exit_code, out["reason"]) == (3, "exception")
+    assert "RuntimeError" in out["detail"]
+    assert aw.coord_source.read_bytes() == b""
diff --git a/tests/asks/test_decision_matching.py b/tests/asks/test_decision_matching.py
index a55b033d3..096cdd9da 100644
--- a/tests/asks/test_decision_matching.py
+++ b/tests/asks/test_decision_matching.py
@@ -9,13 +9,19 @@ flags (check C).
 from __future__ import annotations
 
 import hashlib
+import json
 import os
+from datetime import datetime, timezone
 from pathlib import Path
 
 import pytest
+from click.testing import CliRunner
 
+from superclaude.cli.asks import decision_commands as dc
 from superclaude.cli.asks import decision_ingest as di
 from superclaude.cli.asks import decision_match as dm
+from superclaude.cli.asks import decision_store as ds
+from superclaude.cli.asks.commands import asks_group
 from superclaude.cli.asks.decision_fold import fold
 from superclaude.cli.asks.decision_match import (
     Binding,
@@ -28,7 +34,8 @@ from superclaude.cli.asks.decision_store import read_source
 from superclaude.cli.asks.relay import format_body
 from superclaude.cli.asks.store import payload_hash
 from superclaude.cli.sweep import asks as detector
-from tests.asks.test_decision_store import ask_event, write_source
+from tests.asks.test_decision_rollup import FakeGit, porcelain
+from tests.asks.test_decision_store import ask_event, close_event, write_source
 
 ID_A = "ask1:6f1c2d40:rec:9a2e7b10-0c4d-4e8a-9b1f-2d3c4b5a6f70#0"
 ID_B = "ask1:6f1c2d40:rec:11112222-3333-4444-5555-666677778888#0"
@@ -907,3 +914,353 @@ def test_an_unmarked_test_cannot_build_a_successful_result() -> None:
 @pytest.mark.stand_in
 def test_a_marked_test_can_build_a_successful_result() -> None:
     assert block("integration")["content"] == "integration"
+
+
+# ============================= Task 20: `asks answer`, the owner's chat words (checks L, K, G, B)
+#
+# The real command, the real fold and real files under ``tmp_path``; only the git reads are a canned
+# ``FakeGit``, the working folder is the Coordinator checkout, and the clock is fixed. The
+# transcripts are STAND-INS: built here with the fields read from a live Claude Code record
+# (``cwd``, ``sessionId``, ``uuid``, ``timestamp``, ``type``, ``message``, ``parentUuid``,
+# ``isSidechain``, ``gitBranch``), never read from ``~/.claude/projects``. No test here builds a
+# tool result, so none carries ``stand_in``.
+
+NOW = datetime(2026, 12, 18, 10, 0, 0, tzinfo=timezone.utc)
+COORD_SESSION = "0b7e3a91-5c2d-4f8e-9a1b-2c3d4e5f6a7b"
+OWNER_TIME = "2026-12-18T09:30:00Z"
+COORD_BY = (
+    "coordinator:COORD-IronClaude"  # the repo name of the canned origin (FakeGit)
+)
+
+
+def ask_id(n: int) -> str:
+    return ID_A if n == 1 else f"ask1:6f1c2d40:rec:{n:08d}#0"
+
+
+def real_ask(
+    n: int, question: str | None = None, options=None, kind: str = "marker", **over
+) -> dict:
+    """An ``asked`` event whose saved ``payload_hash`` really is the hash of its question."""
+    question = question or f"Question {n}?"
+    options = options or []
+    fields = {
+        "kind": kind,
+        "question": question,
+        "options": options,
+        "payload_hash": payload_hash(
+            {"kind": kind, "question": question, "options": options}
+        ),
+        **over,
+    }
+    return ask_event(n, **fields)
+
+
+class AnswerWorld:
+    """A main checkout, the Coordinator checkout, two registered worktrees and a transcript folder."""
+
+    def __init__(self, tmp_path: Path, monkeypatch) -> None:
+        self.monkeypatch = monkeypatch
+        self.base = tmp_path / "repo"
+        self.main = self.base / "main"
+        self.coord = self.base / "Coordinator"
+        self.wt = self.base / "issue-989"
+        self.wt2 = self.base / "issue-7"
+        self.projects = tmp_path / "projects"
+        for folder in (self.main, self.coord, self.wt, self.wt2, self.projects):
+            folder.mkdir(parents=True)
+            assert (
+                tmp_path.resolve() in folder.resolve().parents
+            )  # M-7: temporary roots
+        self.git = FakeGit(
+            porcelain(
+                (self.main, "master"),
+                (self.coord, "Coordinator"),
+                (self.wt, "ironbelly/issue-989"),
+                (self.wt2, "ironbelly/issue-7"),
+            )
+        )
+        monkeypatch.setattr(ds, "default_git_runner", self.git)
+        monkeypatch.setattr(dc, "utc_now", lambda: NOW)
+        monkeypatch.chdir(self.coord)
+        self.coord_source.parent.mkdir(parents=True)
+        self.coord_source.touch()  # Coordinator.jsonl exists; a test of its absence removes it
+
+    @property
+    def coord_source(self) -> Path:
+        return self.coord / ".dev" / "decisions" / "Coordinator.jsonl"
+
+    @property
+    def source(self) -> Path:
+        return self.wt / ".dev" / "decisions" / "issue-989.jsonl"
+
+    def write_asks(self, *events: dict, root: Path | None = None) -> Path:
+        base = (root or self.wt) / ".dev" / "decisions"
+        name = (
+            "Coordinator.jsonl"
+            if root == self.coord
+            else f"{(root or self.wt).name}.jsonl"
+        )
+        return write_source(base, name, list(events))
+
+    def owner(self, uuid: str, text: str, *, cwd=None, session=COORD_SESSION) -> dict:
+        return {
+            "type": "user",
+            "uuid": uuid,
+            "timestamp": OWNER_TIME,
+            "cwd": str(cwd or self.coord),
+            "sessionId": session,
+            "parentUuid": None,
+            "isSidechain": False,
+            "gitBranch": "Coordinator",
+            "message": {"role": "user", "content": text},
+        }
+
+    def assistant(self, uuid: str = "asst-0", *, cwd=None, session=COORD_SESSION):
+        return {
+            "type": "assistant",
+            "uuid": uuid,
+            "timestamp": "2026-12-18T09:29:00Z",
+            "cwd": str(cwd or self.coord),
+            "sessionId": session,
+            "message": {"content": [{"type": "text", "text": "Which one?"}]},
+        }
+
+    def transcript(self, *records: dict, session: str = COORD_SESSION) -> Path:
+        path = self.projects / "folder" / f"{session}.jsonl"
+        path.parent.mkdir(parents=True, exist_ok=True)
+        path.write_text(
+            "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records),
+            encoding="utf-8",
+        )
+        return path
+
+    def run(self, target: str, path: Path, uuid: str, *flags: str, channel="chat"):
+        argv = ["answer", target, "--channel", channel]
+        argv += ["--transcript", str(path), "--record", uuid, *flags]
+        return CliRunner().invoke(asks_group, argv)
+
+    def say(self, target: str, text: str, uuid: str = "rec-1", *flags: str):
+        """The owner's ``text`` typed in the coordinator's chat, then ``asks answer`` run on it."""
+        path = self.transcript(self.assistant(), self.owner(uuid, text))
+        result = self.run(target, path, uuid, *flags)
+        return result.exit_code, json.loads(result.output)
+
+    def lines(self) -> list[dict]:
+        text = self.coord_source.read_text(encoding="utf-8")
+        return [json.loads(line) for line in text.splitlines()]
+
+    def folded(self):
+        return fold(
+            [
+                ("issue-989.jsonl", read_source(self.source)),
+                ("Coordinator.jsonl", read_source(self.coord_source)),
+            ]
+        )
+
+
+@pytest.fixture
+def world(tmp_path: Path, monkeypatch) -> AnswerWorld:
+    return AnswerWorld(tmp_path, monkeypatch)
+
+
+def status_of(world: AnswerWorld) -> dict[str, str]:
+    return {row.ask_id: row.status for row in world.folded().rows}
+
+
+def test_check_l_a_bound_code_closes_exactly_its_own_ask_with_the_verbatim_span(world):
+    world.write_asks(real_ask(1), real_ask(2))
+    text = "q-000001: main, then retest \u2014 \u00fcber ok\nsecond line"
+    code, out = world.say("q-000001", text)
+    assert (code, out["status"], out["match"], out["by"]) == (
+        0,
+        "applied",
+        "bound_code",
+        COORD_BY,
+    )
+    (line,) = world.lines()
+    assert line["event"] == "answered" and line["ask_id"] == ask_id(1)
+    assert line["answer"] == "main, then retest \u2014 \u00fcber ok\nsecond line"
+    assert (line["channel"], line["match"]) == ("chat", "bound_code")
+    assert status_of(world) == {ask_id(1): "answered", ask_id(2): "open"}
+
+
+def test_an_ask_id_argument_closes_the_ask_whose_code_the_record_binds(world):
+    world.write_asks(real_ask(1), real_ask(2))
+    code, out = world.say(ask_id(2), "q-000002: skip it")
+    assert (code, out["match"]) == (0, "bound_code")
+    assert status_of(world) == {ask_id(1): "open", ask_id(2): "answered"}
+
+
+def test_codes_listed_together_close_only_the_named_ask_and_carry_shared_span(world):
+    world.write_asks(real_ask(1), real_ask(2))
+    code, _ = world.say("q-000001", "q-000001 and q-000002: approved")
+    (line,) = world.lines()
+    assert code == 0 and line["answer"] == "approved" and line["shared_span"] is True
+    assert status_of(world) == {ask_id(1): "answered", ask_id(2): "open"}
+
+
+def test_a_record_naming_no_code_closes_the_only_open_entry_as_named_by_cli(world):
+    world.write_asks(real_ask(1))
+    text = "go ahead with master "
+    code, out = world.say("q-000001", text)
+    (line,) = world.lines()
+    assert (code, out["match"], line["match"]) == (0, "named_by_cli", "named_by_cli")
+    assert line["answer"] == text  # the whole record, verbatim
+    assert status_of(world) == {ask_id(1): "answered"}
+
+
+def test_check_l_a_record_naming_no_code_while_two_are_open_is_ambiguous_and_writes_nothing(
+    world,
+):
+    world.write_asks(real_ask(1), real_ask(2))
+    code, out = world.say("q-000001", "go ahead with master")
+    assert (code, out["status"], out["reason"]) == (2, "refused", "ambiguous")
+    assert world.coord_source.read_bytes() == b""
+    assert status_of(world) == {ask_id(1): "open", ask_id(2): "open"}
+
+
+def test_a_bound_code_that_is_not_the_argument_is_a_pointer_mismatch(world):
+    world.write_asks(real_ask(1), real_ask(2))
+    code, out = world.say("q-000001", "q-000002: yes")
+    assert (code, out["reason"]) == (2, "pointer_mismatch")
+    assert world.coord_source.read_bytes() == b""
+
+
+def test_a_bound_code_of_a_closed_ask_is_still_not_the_argument(world):
+    world.write_asks(real_ask(1), real_ask(2))
+    world.write_asks(
+        close_event("answered", ask_id(2), "rec-old", by=COORD_BY), root=world.coord
+    )
+    before = world.coord_source.read_bytes()
+    code, out = world.say("q-000001", "q-000002: yes")
+    assert (code, out["reason"]) == (2, "pointer_mismatch")
+    assert world.coord_source.read_bytes() == before
+
+
+def test_a_code_named_only_as_a_mention_is_an_unbound_code(world):
+    world.write_asks(real_ask(1))
+    code, out = world.say("q-000001", "about q-000001 I agree with the plan")
+    assert (code, out["reason"]) == (2, "unbound_code")
+    assert world.coord_source.read_bytes() == b""
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "[ASK-RELAY] q-000001: approved",
+        "<system-reminder>q-000001: approved</system-reminder>",
+        "You have 3 orchestration messages. Run `orca orchestration check`",
+        "see the relay below\n[SWEEP-CHANGE] q-000001: approved",
+        "Question 1? approved",  # the stored question text, outside a bound span
+        "continue",  # a nudge is not the owner's answer
+    ],
+)
+def test_a_machine_record_is_refused_and_writes_nothing(world, text):
+    world.write_asks(real_ask(1))
+    code, out = world.say("q-000001", text)
+    assert (code, out["reason"]) == (2, "machine_record")
+    assert world.coord_source.read_bytes() == b""
+    assert status_of(world) == {ask_id(1): "open"}
+
+
+def test_a_context_request_closes_nothing_and_flags_the_owner_s_words(world):
+    world.write_asks(real_ask(1))
+    code, out = world.say("q-000001", "q-000001: which branch do you mean?")
+    assert (code, out["reason"]) == (2, "context_request")
+    (flag,) = world.lines()
+    assert (flag["event"], flag["reason"], flag["ask_id"]) == (
+        "flagged",
+        "context_request",
+        ask_id(1),
+    )
+    assert flag["words"] == "which branch do you mean?"
+    assert flag["evidence"]["record_uuid"] == "rec-1"
+    assert status_of(world) == {ask_id(1): "open"}
+    again, _ = world.say("q-000001", "q-000001: which branch do you mean?")
+    assert again == 2 and len(world.lines()) == 1  # the flag is written once
+
+
+def test_a_no_code_question_is_a_context_request_too(world):
+    world.write_asks(real_ask(1))
+    code, out = world.say("q-000001", "what are my options?")
+    assert (code, out["reason"]) == (2, "context_request")
+    assert [e["reason"] for e in world.lines()] == ["context_request"]
+    assert status_of(world) == {ask_id(1): "open"}
+
+
+def test_a_stale_saved_hash_is_a_hash_mismatch_flag_and_no_closing(world):
+    world.write_asks(real_ask(1, payload_hash="b" * 64))
+    code, out = world.say("q-000001", "q-000001: approved")
+    assert (code, out["reason"]) == (2, "hash_mismatch")
+    (flag,) = world.lines()
+    assert (flag["event"], flag["reason"], flag["words"]) == (
+        "flagged",
+        "hash_mismatch",
+        "approved",
+    )
+    assert flag["evidence"]["record_uuid"] == "rec-1"
+    assert status_of(world) == {ask_id(1): "open"}
+
+
+def test_an_ask_with_a_missing_options_key_in_its_hash_is_not_a_mismatch(world):
+    stale = payload_hash({"kind": "marker", "question": "Question 1?", "options": None})
+    world.write_asks(real_ask(1, payload_hash=stale))
+    code, _ = world.say("q-000001", "q-000001: approved")
+    assert code == 0 and status_of(world) == {ask_id(1): "answered"}
+
+
+def test_an_unknown_code_is_unmatched_and_writes_nothing(world):
+    world.write_asks(real_ask(1))
+    code, out = world.say("q-ffffff", "q-ffffff: yes")
+    assert (code, out["reason"]) == (2, "unmatched")
+    assert world.coord_source.read_bytes() == b""
+
+
+def test_a_code_held_by_two_open_asks_is_ambiguous_code(world):
+    world.write_asks(real_ask(1), real_ask(2, code="q-000001"))
+    code, out = world.say("q-000001", "q-000001: yes")
+    assert (code, out["reason"]) == (2, "ambiguous_code")
+    code, out = world.say(
+        ask_id(1), "q-000001: yes"
+    )  # the ask id names one, the code two
+    assert (code, out["reason"]) == (2, "ambiguous_code")
+    assert world.coord_source.read_bytes() == b""
+
+
+def test_the_same_event_id_with_another_body_is_an_event_conflict(world):
+    world.write_asks(real_ask(1))
+    held = close_event("answered", ask_id(1), "rec-1", answer="other", by=COORD_BY)
+    world.write_asks(held, root=world.coord)
+    code, out = world.say("q-000001", "q-000001: approved")
+    assert (code, out["reason"]) == (2, "event_conflict")
+    assert [e["event"] for e in world.lines()] == ["answered", "flagged"]
+    assert world.lines()[0]["answer"] == "other"
+
+
+def test_an_answer_over_the_event_limit_is_oversized_and_never_truncated(world):
+    world.write_asks(real_ask(1))
+    code, out = world.say("q-000001", "q-000001: " + "x" * 300_000)
+    assert (code, out["reason"]) == (2, "oversized")
+    assert world.coord_source.read_bytes() == b""
+
+
+def test_the_same_record_again_is_a_duplicate_and_adds_no_line(world):
+    world.write_asks(real_ask(1), real_ask(2))
+    first = world.say("q-000001", "q-000001: approved")
+    held = world.coord_source.read_bytes()
+    again = world.say("q-000001", "q-000001: approved")
+    assert (first[0], first[1]["status"]) == (0, "applied")
+    assert (again[0], again[1]["status"]) == (0, "duplicate")
+    assert world.coord_source.read_bytes() == held
+    # a no-code record closes the one entry left open; its retry is a duplicate too, although the
+    # entry is no longer open and so no longer "the only open entry"
+    other = world.say("q-000002", "approved by me", "rec-2")
+    assert (other[0], other[1]["match"]) == (0, "named_by_cli")
+    held = world.coord_source.read_bytes()
+    retry = world.say("q-000002", "approved by me", "rec-2")
+    assert (retry[0], retry[1]["status"]) == (0, "duplicate")
+    assert world.coord_source.read_bytes() == held
+    # a different no-code record for the closed entry is refused: nothing is open to name
+    late = world.say("q-000002", "no, the other one", "rec-3")
+    assert (late[0], late[1]["reason"]) == (2, "unmatched")
+    assert world.coord_source.read_bytes() == held


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- src/superclaude/cli/asks/decision_commands.py gained the `answer` command (registered in src/superclaude/cli/asks/commands.py) and the function _closing_event, which builds the closing event in one place. This is a closing path for the ledger: the Task 8 static check tests/asks/test_decision_authority.py (ALLOWED_SITES, ALLOWED_MODULES) now lists ("decision_commands.py", "_closing_event"). The dashboard constant DASHBOARD_ANSWERS_RELEASED is in decision_record.py:35 (Task 1).
- Requirements contract: merged-requirements.md sections 7.1, 7.5, 7.8, 7.9, 8.1 and 10.1 (~lines 447-505 and ~610). The plan text of Task 20 is the acceptance contract.
- Safety-relevant (the command decides what counts as the owner's answer): check that a worker-session transcript, a record that fails the cwd/sessionId/regular-file/non-symlink checks, the relay and dashboard channels and a machine record each exit 2 and write nothing; that the answer text is never an argument; that the command's only git calls are the three read-only shapes and no Orca call occurs; that the command appends only to the Coordinator source.
- The finding about the live transcript fields (parent read one live record): every user and assistant record has cwd and sessionId, sessionId equals the file name stem. Tests use stand-in transcripts built in tmp_path.
- Implementer's choices and risks to judge (blocking only if a plan criterion or the requirements are not met): `by` is coordinator:COORD-<origin repo name> (prefix relay.OBJECTIVE_PREFIX, name from the Coordinator checkout's origin through the git runner), matching the example line in the format doc; a chat record cites no hash and the command takes no hash option, so hash_mismatch compares the saved payload_hash with a fresh hash of the saved question, kind and options (options tried as [] and as a missing key); a source unreadable as a whole exits 3 missing_source, damaged lines matter only if they hide the named asked line or, for a no-code record, a second open entry (that no-code case exits 3, not 2); a missing Coordinator.jsonl does not block the first answer; extra exit-2 tokens not_coordinator_checkout, record_not_found, unsupported_channel, and exit-3 tokens origin_unreadable, worktree_list_failed, io_error, exception, all listed in the new "Exit tokens of the commands" section of docs/reference/decision-ledger.md (tests/asks/test_spec_examples.py still passes) and in the command help; context_request also writes a flagged line (requirements 7.5); --corrects writes status answered and, without a code in the record, names its entry by the event id; no lock-timeout race test (the exit-3 path is covered by patching the append result).
- Evidence: .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t20-test.log (408 passed in the acceptance command; 1376 passed in tests/asks plus tests/engine; ruff check and format pass). The package gate runs after Task 21.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
index 51e0baa74..58dbfdd8e 100644
--- a/docs/reference/decision-ledger.md
+++ b/docs/reference/decision-ledger.md
@@ -92,7 +92,7 @@ A reader handles `v` up to the highest it knows. A line with a higher `v` is not
 
 ## Exit tokens of the commands
 
-`superclaude asks answer <code or ask id> --channel chat --transcript <path> --record <uuid> [--withdraw | --corrects <event id>]` prints one JSON object with `status` (`applied`, `duplicate`, `refused` or `failed`) and `reason` (a token below). Exit `0` is applied or a duplicate of a line already there, `2` is refused (the closing line is not written), `3` is a failure. The answer text is read from the owner's record in the transcript and is never an argument. Two refusals also write one `flagged` line holding the owner's words: `hash_mismatch` and `context_request`.
+`superclaude asks answer <code or ask id> --channel chat --transcript <path> --record <uuid> [--withdraw | --corrects <event id>]` prints one JSON object with `status` (`applied`, `duplicate`, `refused` or `failed`) and `reason` (a token below). Exit `0` is applied or a duplicate of a line already there, `2` is refused (the closing line is not written), `3` is a failure. The answer text is read from the owner's record in the transcript and is never an argument. Three refusals also leave one `flagged` line: `hash_mismatch` and `context_request` (written by the command, holding the owner's words) and `event_conflict` (written by the ledger writer, holding the refused body in `refused`; the writer records that refusal once).
 
 | Exit | Token | Meaning |
 |---|---|---|
diff --git a/docs/user-guide/cli-groups.md b/docs/user-guide/cli-groups.md
index 217523173..ab8fd7746 100644
--- a/docs/user-guide/cli-groups.md
+++ b/docs/user-guide/cli-groups.md
@@ -140,7 +140,7 @@ New since 6.1.0. Operator only. It relays the questions that worker terminals le
 | `outstanding` | Prints the decisions the owner has not made yet (issue 989): one line per open question, oldest first, with its options, after a first line `scan: <time of the last complete scan> <coverage labels>`. With no option it always prints the current list, or `No outstanding decisions.`, and never reads or writes the last-shown state. | `--if-changed` (print the list only when it changed since the last time it was printed for this Coordinator checkout, else one line `outstanding: unchanged <8 hex>`; an empty list that just became empty, or is empty on the first run, prints `outstanding: empty <8 hex>`; it takes no other option), `--json` (print the `decisions-view/1` read model), `--all` (with `--json`: add answered and withdrawn entries), `--with-decide` (with `--json`: add the Decide results of open entries) |
 | `answer` | Records the owner's words from the coordinator's chat as the one closing line of a decision (issue 989). Takes `TARGET` (a short code such as `q-ab12cd`, or an ask id). The answer text is never an argument: the command reads the record `--record` from the coordinator's own transcript `--transcript` and appends `answered` (or `withdrawn`, or `corrected`) to `Coordinator.jsonl`. Run it in the Coordinator checkout. | `--channel chat` (required; `relay` exits 2 `relay_deferred`, `dashboard` exits 2 `dashboard_not_released`), `--transcript PATH`, `--record UUID`, `--withdraw` (record a withdrawal), `--corrects EVENT_ID` (correct an earlier closing line; it excludes `--withdraw`) |
 
-Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. `repair` and `retire-copy` print one JSON object with a `status` and a `reason` token. `repair` exits `0` when it repaired the source, `2` when it refused and changed nothing (the source is not damaged or does not exist, holds a line of a newer format, or is a symlink; the exit code is the refusal's, not a usage error), and `3` when it failed (an evidence directory that cannot be written, a lock held past ten seconds, or an error after the source was replaced, in which case `changed` is `true` and `evidence_copy` names the file that holds the original bytes). `retire-copy` exits `0` when every source of the worktree equals its mirror (every byte through the source's last line feed; an unfinished last line is neither copied nor compared) or the worktree has no source, `2` when a source and its mirror differ, and `3` when it could not tell (no single Coordinator checkout, a busy lock, an I/O error). `outstanding --if-changed` exits `0` in three cases only: it printed a changed nonempty list (and then stored its fingerprint), it printed `outstanding: unchanged <8 hex>`, or it printed `outstanding: empty <8 hex>` (and stored it). Every other outcome exits `3` and prints one line `outstanding: failed <reason>`, where the reason is `exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source` (a registered source, or `Coordinator.jsonl`, absent or unreadable), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` or `state_write_failed` (a failed write of the stored fingerprint, also after the list was printed). A damaged source never advances the stored fingerprint. Without `--if-changed`, `outstanding` uses the same exit `3` on any failure; on damage it first prints `ledger damaged: <n> unreadable lines in <path>`, then the list built from the readable lines. Exit `1` is never produced on purpose, and a process killed by a signal prints no sentinel. `answer` prints one JSON object with a `status` and a `reason` token and exits `0` when it applied the line or the same line was already there, `2` when it refused and wrote nothing (or only a `flagged` line for `hash_mismatch` and `context_request`), and `3` when it failed (a busy lock, a damaged or missing source that hides the question or the open entries, no single Coordinator checkout). The tokens are listed in [Exit tokens of the commands](../reference/decision-ledger.md#exit-tokens-of-the-commands). The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
+Exit codes, read from the code: `relay --check` exits `0` when something may need relaying (there is an unrelayed ask, coverage is unknown, or the scan failed) and `1` only when a complete scan found nothing. `relay --send` prints a JSON summary and exits `0`, or `1` when the scan or a send failed, or `3` when the ledger lock timed out. When no Run can be chosen (none is bound and there are zero or several `COORD-<repo>` Runs, or the binding could not be read), `relay --check` prints the reason on standard error and exits `0`, and `relay --send` prints a JSON summary with `scan` set to `failed` and a `reason`, and exits `1`. The precheck gives its sweep child the smaller of 110 seconds and what is left of a 90 second budget (never less than 30 seconds); `--send` keeps 110 seconds. A scan closes only the ledger rows of the Claude project folders it could see, and an ask whose session was left out of ask coverage (a transcript that was cut, is idle past the window and joins no Orca worker) is resolved as `coverage_excluded`, which is not an answer. `retire-net` exits `1` only when its status is `failed` (its statuses are `absent`, `would-remove`, `removed` and `failed`). `net-status` prints `engine_module`, `legacy_job` (`present`, `absent`, or null when the Orca list cannot be read), `enabled`, `last_scan_at`, `lapsed` and, only for an unreadable list, `problem`. It exits `0` only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded in the Run ledger that is not older than 600 seconds; otherwise `1` (so a missing record, an enabled old job and an unreadable list also exit `1`). A missing old job is the normal state. `repair` and `retire-copy` print one JSON object with a `status` and a `reason` token. `repair` exits `0` when it repaired the source, `2` when it refused and changed nothing (the source is not damaged or does not exist, holds a line of a newer format, or is a symlink; the exit code is the refusal's, not a usage error), and `3` when it failed (an evidence directory that cannot be written, a lock held past ten seconds, or an error after the source was replaced, in which case `changed` is `true` and `evidence_copy` names the file that holds the original bytes). `retire-copy` exits `0` when every source of the worktree equals its mirror (every byte through the source's last line feed; an unfinished last line is neither copied nor compared) or the worktree has no source, `2` when a source and its mirror differ, and `3` when it could not tell (no single Coordinator checkout, a busy lock, an I/O error). `outstanding --if-changed` exits `0` in three cases only: it printed a changed nonempty list (and then stored its fingerprint), it printed `outstanding: unchanged <8 hex>`, or it printed `outstanding: empty <8 hex>` (and stored it). Every other outcome exits `3` and prints one line `outstanding: failed <reason>`, where the reason is `exception`, `lock_timeout`, `damaged_source`, `newer_version`, `missing_source` (a registered source, or `Coordinator.jsonl`, absent or unreadable), `coordinator_checkout_missing`, `coordinator_checkout_ambiguous` or `state_write_failed` (a failed write of the stored fingerprint, also after the list was printed). A damaged source never advances the stored fingerprint. Without `--if-changed`, `outstanding` uses the same exit `3` on any failure; on damage it first prints `ledger damaged: <n> unreadable lines in <path>`, then the list built from the readable lines. Exit `1` is never produced on purpose, and a process killed by a signal prints no sentinel. `answer` prints one JSON object with a `status` and a `reason` token and exits `0` when it applied the line or the same line was already there, `2` when it refused and wrote nothing (or only a `flagged` line, for `hash_mismatch`, `context_request` and `event_conflict`), and `3` when it failed (a busy lock, a damaged or missing source that hides the question or the open entries, no single Coordinator checkout). The tokens are listed in [Exit tokens of the commands](../reference/decision-ledger.md#exit-tokens-of-the-commands). The behaviour of `relay --send` against a live Orca was not run for this page: UNVERIFIED.
 
 ## `superclaude contract`
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=docs/reference/decision-ledger.md:95 anchor=src/superclaude/cli/asks/decision_store.py:302-305 chk=n,y,n,n family=docs-flag-claim fix=Say that `event_conflict` also writes one `flagged event_conflict` line (written by `append`, not by the command's own words) in `docs/reference/decision-ledger.md:95` and in the `docs/user-guide/cli-groups.md:143` sentence first=start origin=new: the document says only `hash_mismatch` and `context_request` leave a `flagged` line, and the user guide says every other refusal wrote nothing; the live `append` writes a conflict flag when the same `event_id` has a different body, and a test asserts the file then holds `["answered", "flagged"]`.

Saved-probe re-check hit locations (may be empty): 93:## Exit tokens of the commands
95:`superclaude asks answer <code or ask id> --channel chat --transcript <path> --record <uuid> [--withdraw | --corrects <event id>]` prints one JSON object with `status` (`applied`, `duplicate`, `refused` or `failed`) and `reason` (a token below). Exit `0` is applied or a duplicate of a line already there, `2` is refused (the closing line is not written), `3` is a failure. The answer text is read from the owner's record in the transcript and is never an argument. Three refusals also leave one `flagged` line: `hash_mismatch` and `context_request` (written by the command, holding the owner's words) and `event_conflict` (written by the ledger writer, holding the refused body in `refused`; the writer records that refusal once).
(docs/user-guide/cli-groups.md:143, the `answer` sentence now reads "(or only a `flagged` line, for `hash_mismatch`, `context_request` and `event_conflict`)")
src/superclaude/cli/asks/decision_store.py:302:            if flag is not None and not scan.seen:  # the refusal is recorded once
src/superclaude/cli/asks/decision_store.py:303:                flag_line = _dump(flag)
src/superclaude/cli/asks/decision_store.py:305:                    _commit(fd, scan, source, flag_line, by, stored["at"])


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
