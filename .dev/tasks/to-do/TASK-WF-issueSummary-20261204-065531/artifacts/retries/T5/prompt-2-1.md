c3b151cdc42e0ccf9a1adc2a0cbcd5a79358304c
Review one task for spec compliance.

Task brief: ## Task 5: Read a kept copy in the sweep, with the trust checks

Depends on: Task 2

In `src/superclaude/cli/sweep/probes.py` add the kept-copy reader and call it from `_read_contracts` (line 2015) when the original is gone. Add an optional keyword parameter `root: Path | None = None` after `budget` (keep the positional signature) and pass `root.resolve()` from `collect` at line 1901. When `root` is None the fallback does not run.

Per Orca row: if any candidate path from `_contract_candidates(obs)` produced a record, use it, append its rows exactly as today, and never look for a copy (an existing original wins). Otherwise, only when a candidate's reason is `WORKTREE_GONE_REASON`, `root` is given and `<root>/.dev/run-contracts/<obs.dispatch>/` exists, run the kept-copy reader; if the folder does not exist, behave exactly as today (the `unscanned: worktree removed: contract gone` row is appended once). The ids used are `obs.dispatch` and `obs.run`, both from Orca; nothing from the contract file is an id. For such a row, collect the row's candidate source rows in a local list first and decide at the end: when a copy is accepted, the dispatch's source rows are exactly one `contract <dispatch>` row with coverage `read (kept copy)` and no `unscanned` text, and every other unscanned candidate row of that dispatch (the worktree-gone row, an outside-root row, a not-readable row) is dropped, because `_source_flags` in `src/superclaude/cli/sweep/classify.py` (lines 930 to 934) would otherwise force could not determine; when a copy is refused, the dispatch's rows are exactly one `contract <dispatch>` row, coverage `unscanned`, with the refusal reason, and the worktree-gone row is not appended.

A copy is accepted only when every check holds; each refusal is its own fixed constant with the prefix `kept copy refused:` and none contains text copied from a file: the dispatch id fullmatches `DISPATCH_ID_RE`; the folder is a real directory (`lstat`, not a symlink) that resolves inside `root` (`_inside`), else "outside root"; `return-contract.yaml` and `receipt.yaml` are regular files and not symlinks, else "not a regular file" or "symlink"; both are at most `CONTRACT_LIMIT`; the receipt loads as a mapping holding every key of `RECEIPT_KEYS` with the right types (strings for the ids, hash, path and status, an int for `source_mtime_ns`, a string or None for `task_id`), else "receipt not readable"; `kept_at` is a string that `parse_time` accepts, else "kept_at is not a time"; the sha256 of the copy equals the receipt's `sha256` ("hash mismatch"); the receipt's `dispatch_id` equals `obs.dispatch` ("dispatch id mismatch", which also refuses a prior dispatch's copy placed in this folder) and its `run_id` equals `obs.run` ("run id mismatch"); `os.path.normpath` of the receipt's `source_path` equals `os.path.normpath` of one of `_contract_candidates(obs)` ("source path not named in the brief"); `contract_status(text)` of the copy is not None ("copy has no usable worker_status") and equals the receipt's `admitted_status` ("status differs from admitted status"). An accepted copy is returned as the `ContractRecord` built by `_contract_from_text` with `kept_dispatch=obs.dispatch` and with `mtime` set from the receipt's `source_mtime_ns` as an aware UTC time (the original file's time, not the keep time, so the wait age of a blocked contract in `report.py` lines 177 to 187 is not wrong). Reads go through `_stable` and the existing bounded readers. The reader catches `ReadFailed`, `OSError`, `ValueError`, `OverflowError` and `TypeError` and turns each into the refusal "kept copy refused: not readable"; it never raises and writes nothing.

Extend `tests/sweep/test_probes_allowlist.py` (next to the tests at lines 2540 to 2570, using the `sweep_root` fixture and `_read` helper style): a valid copy with the original gone returns a record with `kept_dispatch` set, the one `read (kept copy)` row, and `mtime` equal to the receipt's `source_mtime_ns`; one test per refusal (one changed byte, wrong dispatch id, wrong run id, a prior dispatch's copy under this dispatch's folder, `source_path` not named by the brief, a symlinked copy, a symlinked folder, a folder outside the root, invalid YAML, a list document, a missing status, a status that differs from `admitted_status`, a non-string `kept_at`, an oversize copy); a change between two reads that makes `_stable` raise `ReadFailed` gives the refusal and no exception; an accepted copy leaves no other unscanned row for its dispatch even when a second candidate path is outside the root; a live original beside a copy returns the original and no kept-copy row; two Runs sharing one worktree path each look up only their own dispatch's folder; a keep-then-read round trip using the writer of Task 2 is accepted; and the existing no-copy test `test_a_contract_in_a_removed_worktree_says_the_worktree_is_gone` passes unchanged.

Acceptance criteria:
T5.AC1: With a valid copy and the original's worktree gone, `_read_contracts(..., root=root)` returns one record with `kept_dispatch == obs.dispatch` and exactly one source row for that dispatch, with coverage `read (kept copy)` (except for a row with no `dispatch_ended` or no `dispatch_started`, which carries the Task 6 text instead; B1), and no `unscanned` row for that dispatch.
T5.AC2: Every refusal above returns no record and exactly one source row with its own distinct `kept copy refused:` reason; none of them raises.
T5.AC3: An existing original returns its record and no kept-copy row, and the existing no-copy test passes unchanged.
T5.AC4: `uv run pytest tests/sweep/test_probes_allowlist.py -q` passes, including `test_probes_source_holds_no_write_verb_even_as_a_string`.
Global constraints: - Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- Route: this plan was built through `/sc:workflow` from the issue summary. The summary's own route line names `/sc:design`, and the saved issue names `/sc:workflow`; no design document exists, so every design choice is stated inside a task, and the owner decisions below are listed for confirmation.
- Reading of "the sweep writes no file": the sweep writes no file except the reports it already publishes under `.dev/sweeps/` (the report, its JSON pair, `latest.json` and the history trim), and the new fallback writes nothing. The issue's acceptance wording is literally unmeetable by any sweep run, so this is the plan's reading and is flagged for the owner.
- The sweep stays read-only apart from that publication. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (the test `test_probes_source_holds_no_write_verb_even_as_a_string` checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file; the Run id is also taken from Orca. No kept copy is ever written under `.dev/issues/` or `.dev/tasks/`; files a plan task writes under its own `./artifacts/` folder are plan artifacts and are not kept copies.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`); a worktree-gone contract with no kept-copy folder still yields the source row `unscanned: worktree removed: contract gone`; a live original always wins over a copy; the guard-refused rule of `_rule_finished` is unchanged.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects. The sentence at line 292 and the guard sentence at line 293 stay byte-identical.
- Files under `.claude/` are generated copies and are never edited; edit only under `src/superclaude/`, `tests/`, `docs/memory/` if a skill writes there, and the repository root file `.gitignore`.
- Decisions this plan makes and flags for the owner: the slack between `dispatch_ended` and `kept_at` (Task 6 stops blocked until the owner states it); the reading of "writes no file" above; a kept `partial` copy with an Orca outcome of `partial` is treated as a conflict (the source is silent, Task 7); a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check` (Task 9); and a second Orca Run for the live check, which the executor never creates and only the owner decides in chat (Task 10; src/superclaude/core/WORKER-CONTRACT.md lines 95 to 99 allow one Run per project, B2).
Start sha: c3b151cdc42e0ccf9a1adc2a0cbcd5a79358304c
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index fdc50ff0e..b737c8de7 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -10,6 +10,7 @@ one allowlisted ``orca-ide`` read verb.
 
 from __future__ import annotations
 
+import hashlib
 import json
 import os
 import re
@@ -19,7 +20,7 @@ import time
 from collections.abc import Callable
 from concurrent.futures import ThreadPoolExecutor
 from dataclasses import dataclass, field, replace
-from datetime import datetime, timezone
+from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
 import yaml
@@ -28,6 +29,9 @@ from .asks import detect_asks, has_human_reply
 from .models import (
     CONTRACT_FILE,
     END_OF_PATH,
+    RECEIPT_FILE,
+    RECEIPT_KEYS,
+    RUN_CONTRACTS_DIR,
     SHOW_CAP_REASON,
     TIME_BUDGET_REASON,
     WC4_KEYS,
@@ -1912,7 +1916,9 @@ def collect(
         else o
         for o in orca_rows
     ]
-    contracts = _read_contracts(orca_rows, paths, started, sources, budget)
+    contracts = _read_contracts(
+        orca_rows, paths, started, sources, budget, root=root.resolve()
+    )
     transcripts = _read_transcripts(paths, sources, budget)
     state_dir = Path(
         os.environ.get("XDG_STATE_HOME") or (Path.home() / ".local" / "state")
@@ -2026,19 +2032,117 @@ def _outside_reason(candidate: Path, obs: OrcaObservation) -> str:
     return "outside root"
 
 
+KEPT_REFUSED = "kept copy refused: "
+KEPT_COVERAGE = "read (kept copy)"
+
+
+class _KeptRefused(Exception):
+    """A kept copy failed a trust check; ``reason`` is a fixed phrase, never text from a file."""
+
+    def __init__(self, reason: str) -> None:
+        super().__init__(reason)
+        self.reason = reason
+
+
+def _kept_time(ns: int) -> datetime:
+    """The original file's time (aware UTC) from the receipt's ``source_mtime_ns``."""
+    return datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(
+        microseconds=ns // 1000
+    )
+
+
+def _kept_file(path: Path, budget: Budget | None) -> bytes:
+    """The bytes of one kept file: a regular file, not a symlink, within the size limit."""
+    if os.path.islink(path):
+        raise _KeptRefused("symlink")
+    if not os.path.isfile(path):
+        raise _KeptRefused("not a regular file")
+    if os.stat(path).st_size > CONTRACT_LIMIT:
+        raise _KeptRefused("too large")
+    raw = _stable(path, lambda: path.read_bytes(), budget)
+    assert isinstance(raw, bytes)
+    return raw
+
+
+def _kept_receipt(raw: bytes) -> dict[str, object]:
+    """The receipt as a mapping with every key and the right types, else a refusal."""
+    try:
+        data = yaml.safe_load(raw.decode("utf-8"))
+    except (yaml.YAMLError, RecursionError, ValueError):
+        raise _KeptRefused("receipt not readable") from None
+    if not isinstance(data, dict) or any(key not in data for key in RECEIPT_KEYS):
+        raise _KeptRefused("receipt not readable")
+    texts = ("dispatch_id", "run_id", "source_path", "sha256", "admitted_status")
+    mtime_ns = data["source_mtime_ns"]
+    if (
+        any(not isinstance(data[key], str) for key in texts)
+        or not isinstance(mtime_ns, int)
+        or isinstance(mtime_ns, bool)
+        or not (data["task_id"] is None or isinstance(data["task_id"], str))
+    ):
+        raise _KeptRefused("receipt not readable")
+    if (
+        parse_time(data["kept_at"]) is None
+    ):  # also a YAML date or datetime, not a string
+        raise _KeptRefused("kept_at is not a time")
+    return data
+
+
+def _read_kept(
+    obs: OrcaObservation, root: Path, budget: Budget | None = None
+) -> ContractRecord:
+    """The kept copy of one dispatch as a ``ContractRecord``, or ``_KeptRefused``.
+
+    Read-only. The dispatch id and the Run id come from Orca (``obs``); nothing inside the
+    copy is an id. Every check below must hold, so a wrong, forged or stale copy never counts.
+    """
+    folder = root / RUN_CONTRACTS_DIR / obs.dispatch
+    if os.path.islink(folder) or not os.path.isdir(folder) or not _inside(folder, root):
+        raise _KeptRefused("outside root")
+    copy_path = folder / CONTRACT_FILE
+    copy_bytes = _kept_file(copy_path, budget)
+    receipt = _kept_receipt(_kept_file(folder / RECEIPT_FILE, budget))
+    if hashlib.sha256(copy_bytes).hexdigest() != receipt["sha256"]:
+        raise _KeptRefused("hash mismatch")
+    if receipt["dispatch_id"] != obs.dispatch:
+        raise _KeptRefused("dispatch id mismatch")
+    if receipt["run_id"] != obs.run:
+        raise _KeptRefused("run id mismatch")
+    named = {os.path.normpath(str(c)) for c in _contract_candidates(obs)}
+    if os.path.normpath(str(receipt["source_path"])) not in named:
+        raise _KeptRefused("source path not named in the brief")
+    text = copy_bytes.decode("utf-8", "replace")
+    status = contract_status(text)
+    if status is None:
+        raise _KeptRefused("copy has no usable worker_status")
+    if status != receipt["admitted_status"]:
+        raise _KeptRefused("status differs from admitted status")
+    record = _contract_from_text(
+        copy_path, text, _kept_time(int(str(receipt["source_mtime_ns"])))
+    )
+    return replace(record, kept_dispatch=obs.dispatch)
+
+
 def _read_contracts(
     rows: list[OrcaObservation],
     paths: tuple[Path, ...],
     now: datetime,
     sources: list[SourceCoverage],
     budget: Budget | None = None,
+    root: Path | None = None,
 ) -> tuple[ContractRecord, ...]:
     allowed = tuple(paths)
     loaded: dict[Path, tuple[ContractRecord | None, str | None]] = {}
     records: dict[Path, ContractRecord] = {}
     for obs in rows:
+        name = f"contract {obs.dispatch}"
+        # The rows of this dispatch are held back until the end: an accepted or refused kept
+        # copy replaces them, because ``_source_flags`` would force could not determine on any
+        # unscanned row that stays beside it.
+        held: list[SourceCoverage] = []
+        found = False
+        gone = False
         for candidate in _contract_candidates(obs):
-            name = f"contract {obs.dispatch}"
             try:
                 if candidate not in loaded:
                     if not any(_inside(candidate, base) for base in allowed):
@@ -2055,23 +2159,61 @@ def _read_contracts(
                     continue
                 if record is not None and record.mtime is not None:
                     records[candidate] = record
-                    sources.append(
+                    found = True
+                    held.append(
                         SourceCoverage(name, "read", _age(now, record.mtime), None)
                     )
                 else:
-                    sources.append(
+                    gone = gone or reason == WORKTREE_GONE_REASON
+                    held.append(
                         SourceCoverage(
                             name, "unscanned", None, reason or "contract not readable"
                         )
                     )
             except (OSError, ValueError, OverflowError):
                 # A contract that vanished or turned unreadable mid-sweep is one row.
-                sources.append(
+                held.append(
                     SourceCoverage(name, "unscanned", None, "contract not readable")
                 )
+        if not found and gone and root is not None:
+            kept = _kept_outcome(obs, root, now, budget)
+            if kept is not None:
+                copy, row = kept
+                if copy is not None:
+                    records[copy.path] = copy
+                sources.append(row)
+                continue
+        sources.extend(held)
     return tuple(records.values())
 
 
+def _kept_outcome(
+    obs: OrcaObservation, root: Path, now: datetime, budget: Budget | None
+) -> tuple[ContractRecord | None, SourceCoverage] | None:
+    """The kept-copy answer for one dispatch whose worktree is gone, or None when none was kept.
+
+    An accepted copy gives its record and the one ``read (kept copy)`` row; a refused copy gives
+    no record and the one ``unscanned`` row that names the refusal.
+    """
+    name = f"contract {obs.dispatch}"
+    if re.fullmatch(DISPATCH_ID_RE, obs.dispatch) is None:
+        return None  # no id, no folder to look for: the worktree-gone row stands (never join it into a path)
+    if not os.path.lexists(root / RUN_CONTRACTS_DIR / obs.dispatch):
+        return None  # nothing was kept: the worktree-gone row stands, as it always did
+    try:
+        record = _read_kept(obs, root, budget)
+    except _KeptRefused as refused:
+        return None, SourceCoverage(
+            name, "unscanned", None, KEPT_REFUSED + refused.reason
+        )
+    except (ReadFailed, OSError, ValueError, OverflowError, TypeError):
+        return None, SourceCoverage(
+            name, "unscanned", None, KEPT_REFUSED + "not readable"
+        )
+    assert record.mtime is not None
+    return record, SourceCoverage(name, KEPT_COVERAGE, _age(now, record.mtime), None)
+
+
 def _read_transcripts(
     paths: tuple[Path, ...],
     sources: list[SourceCoverage],
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index b263ae3df..83a91d4f3 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -3508,3 +3508,394 @@ def test_kept_copy_names_are_shared_and_a_record_defaults_to_an_original():
         "admitted_status",
     )
     assert models.ContractRecord(Path("x"), "succeeded").kept_dispatch is None
+
+
+# --- Issue 954, Task 5: the kept-copy fallback of ``_read_contracts`` -----------------------------------
+
+KEPT_NS = 1_700_000_000_123_456_789
+
+
+def _kept_world(sweep_root, tmp_path, name="gone"):
+    """A removed worktree path (never created) and the brief text naming a contract inside it."""
+    gone = tmp_path / name
+    original = f"{gone}/.dev/y/return-contract.yaml"
+    return gone, original, f"write {original}"
+
+
+def _write_kept(
+    sweep_root,
+    original,
+    *,
+    dispatch=None,
+    run=RUN1,
+    copy_text="worker_status: succeeded\nreason: done\n",
+    receipt=None,
+    omit=(),
+    folder_for=None,
+):
+    """Write ``.dev/run-contracts/<dispatch>/`` with a copy and a receipt that agree, then apply changes."""
+    import hashlib
+
+    import yaml
+
+    dispatch = dispatch or did(1)
+    folder = sweep_root.root / ".dev" / "run-contracts" / (folder_for or dispatch)
+    folder.mkdir(parents=True)
+    data = copy_text.encode("utf-8")
+    (folder / "return-contract.yaml").write_bytes(data)
+    body = {
+        "dispatch_id": dispatch,
+        "run_id": run,
+        "task_id": None,
+        "source_path": original,
+        "sha256": hashlib.sha256(data).hexdigest(),
+        "source_mtime_ns": KEPT_NS,
+        "kept_at": "2026-10-31T00:00:00Z",
+        "admitted_status": "succeeded",
+    }
+    body.update(receipt or {})
+    for key in omit:
+        body.pop(key)
+    (folder / "receipt.yaml").write_text(
+        yaml.safe_dump(body, sort_keys=False), encoding="utf-8"
+    )
+    return folder
+
+
+def _read_kept_rows(sweep_root, text, worktree, rows=None):
+    obs = rows or [
+        probes.OrcaObservation(
+            run=RUN1, dispatch=did(1), worktree_path=str(worktree), task_spec_text=text
+        )
+    ]
+    sources: list = []
+    records = probes._read_contracts(
+        obs, (sweep_root.root,), NOW_T, sources, root=sweep_root.root.resolve()
+    )
+    return records, sources
+
+
+def test_a_valid_kept_copy_is_read_when_the_worktree_is_gone(sweep_root, tmp_path):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    _write_kept(sweep_root, original)
+
+    records, sources = _read_kept_rows(sweep_root, text, gone)
+
+    assert len(records) == 1
+    assert records[0].kept_dispatch == did(1)
+    assert records[0].worker_status == "succeeded"
+    assert records[0].mtime == datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(
+        microseconds=KEPT_NS // 1000
+    )
+    assert [(s.name, s.coverage, s.unscanned) for s in sources] == [
+        (f"contract {did(1)}", "read (kept copy)", None)
+    ]
+
+
+def test_without_a_root_the_kept_copy_is_never_looked_for(sweep_root, tmp_path):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    _write_kept(sweep_root, original)
+    obs = [
+        probes.OrcaObservation(
+            run=RUN1, dispatch=did(1), worktree_path=str(gone), task_spec_text=text
+        )
+    ]
+    sources: list = []
+
+    records = probes._read_contracts(obs, (sweep_root.root,), NOW_T, sources)
+
+    assert records == ()
+    assert [s.unscanned for s in sources] == [probes.WORKTREE_GONE_REASON]
+
+
+def test_no_kept_folder_leaves_the_worktree_gone_row_as_before(sweep_root, tmp_path):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+
+    records, sources = _read_kept_rows(sweep_root, text, gone)
+
+    assert records == ()
+    assert [(s.coverage, s.unscanned) for s in sources] == [
+        ("unscanned", probes.WORKTREE_GONE_REASON)
+    ]
+
+
+REFUSALS = {
+    "hash-mismatch": (
+        {"receipt": {"sha256": "0" * 64}},
+        "kept copy refused: hash mismatch",
+    ),
+    "wrong-dispatch": (
+        {"receipt": {"dispatch_id": "ctx_00000000000f"}},
+        "kept copy refused: dispatch id mismatch",
+    ),
+    "wrong-run": (
+        {"run": "run_00000000000f"},
+        "kept copy refused: run id mismatch",
+    ),
+    "source-not-named": (
+        {"receipt": {"source_path": "/elsewhere/return-contract.yaml"}},
+        "kept copy refused: source path not named in the brief",
+    ),
+    "invalid-yaml": (
+        {"copy_text": "worker_status: [unclosed\n"},
+        "kept copy refused: copy has no usable worker_status",
+    ),
+    "list-document": (
+        {"copy_text": "- worker_status: succeeded\n"},
+        "kept copy refused: copy has no usable worker_status",
+    ),
+    "missing-status": (
+        {"copy_text": "reason: nothing\n"},
+        "kept copy refused: copy has no usable worker_status",
+    ),
+    "status-differs": (
+        {"receipt": {"admitted_status": "failed"}},
+        "kept copy refused: status differs from admitted status",
+    ),
+    "kept-at-not-a-string": (
+        {"receipt": {"kept_at": datetime(2026, 10, 31, tzinfo=timezone.utc)}},
+        "kept copy refused: kept_at is not a time",
+    ),
+    "kept-at-garbage": (
+        {"receipt": {"kept_at": "yesterday"}},
+        "kept copy refused: kept_at is not a time",
+    ),
+    "receipt-missing-key": (
+        {"omit": ("sha256",)},
+        "kept copy refused: receipt not readable",
+    ),
+    "receipt-bad-type": (
+        {"receipt": {"source_mtime_ns": "soon"}},
+        "kept copy refused: receipt not readable",
+    ),
+    "oversize-copy": (
+        {"copy_text": "worker_status: succeeded\n" + "#" * (1024 * 1024)},
+        "kept copy refused: too large",
+    ),
+}
+
+
+@pytest.mark.parametrize("case", list(REFUSALS), ids=list(REFUSALS))
+def test_a_kept_copy_that_fails_a_check_is_refused_with_its_own_reason(
+    sweep_root, tmp_path, case
+):
+    changes, reason = REFUSALS[case]
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    _write_kept(sweep_root, original, **changes)
+
+    records, sources = _read_kept_rows(sweep_root, text, gone)
+
+    assert records == ()
+    assert [(s.coverage, s.unscanned) for s in sources] == [("unscanned", reason)]
+
+
+def test_a_prior_dispatchs_copy_in_this_dispatchs_folder_is_refused(
+    sweep_root, tmp_path
+):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    # The copy and receipt of dispatch 2, placed in the folder of dispatch 1.
+    _write_kept(sweep_root, original, dispatch=did(2), folder_for=did(1))
+
+    records, sources = _read_kept_rows(sweep_root, text, gone)
+
+    assert records == ()
+    assert [s.unscanned for s in sources] == ["kept copy refused: dispatch id mismatch"]
+
+
+def test_a_symlinked_copy_a_symlinked_receipt_and_a_symlinked_folder_are_refused(
+    sweep_root, tmp_path
+):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    folder = _write_kept(sweep_root, original)
+    real = folder / "return-contract.yaml"
+    moved = folder / "real-copy"
+    real.rename(moved)
+    real.symlink_to(moved)
+    records, sources = _read_kept_rows(sweep_root, text, gone)
+    assert records == ()
+    assert [s.unscanned for s in sources] == ["kept copy refused: symlink"]
+
+    real.unlink()
+    moved.rename(real)
+    receipt = folder / "receipt.yaml"
+    receipt_real = folder / "receipt-real"
+    receipt.rename(receipt_real)
+    receipt.symlink_to(receipt_real)
+    _, sources = _read_kept_rows(sweep_root, text, gone)
+    assert [s.unscanned for s in sources] == ["kept copy refused: symlink"]
+
+    receipt.unlink()
+    receipt_real.rename(receipt)
+    aside = folder.with_name("aside")
+    folder.rename(aside)
+    folder.symlink_to(aside, target_is_directory=True)
+    _, sources = _read_kept_rows(sweep_root, text, gone)
+    # The task text fixes the reason of a folder that is not a real directory inside the root.
+    assert [s.unscanned for s in sources] == ["kept copy refused: outside root"]
+
+
+def test_a_dispatch_id_that_is_not_an_id_never_looks_for_a_kept_folder(
+    sweep_root, tmp_path
+):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    (sweep_root.root / ".dev" / "run-contracts").mkdir(parents=True)
+    rows = [
+        probes.OrcaObservation(
+            run=RUN1, dispatch="", worktree_path=str(gone), task_spec_text=text
+        )
+    ]
+
+    records, sources = _read_kept_rows(sweep_root, text, gone, rows)
+
+    assert records == ()
+    assert [(s.coverage, s.unscanned) for s in sources] == [
+        ("unscanned", probes.WORKTREE_GONE_REASON)
+    ]
+
+
+def test_a_kept_folder_outside_the_root_is_refused(sweep_root, tmp_path):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    outside = tmp_path / "outside"
+    (outside / did(1)).mkdir(parents=True)
+    (sweep_root.root / ".dev").mkdir()
+    (sweep_root.root / ".dev" / "run-contracts").symlink_to(
+        outside, target_is_directory=True
+    )
+
+    records, sources = _read_kept_rows(sweep_root, text, gone)
+
+    assert records == ()
+    assert [s.unscanned for s in sources] == ["kept copy refused: outside root"]
+
+
+def test_a_read_that_changes_midway_is_a_refusal_not_an_exception(
+    sweep_root, tmp_path, monkeypatch
+):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    _write_kept(sweep_root, original)
+
+    def unstable(path, read, budget=None):
+        raise probes.ReadFailed("conflict: inconsistent observation")
+
+    monkeypatch.setattr(probes, "_stable", unstable)
+
+    records, sources = _read_kept_rows(sweep_root, text, gone)
+
+    assert records == ()
+    assert [s.unscanned for s in sources] == ["kept copy refused: not readable"]
+
+
+def test_an_accepted_copy_leaves_no_other_unscanned_row_for_its_dispatch(
+    sweep_root, tmp_path
+):
+    gone, original, _ = _kept_world(sweep_root, tmp_path)
+    _write_kept(sweep_root, original)
+    # A second candidate path outside the root would add an "outside root" row of its own.
+    text = f"write {original} and /elsewhere/.dev/z/return-contract.yaml"
+
+    records, sources = _read_kept_rows(sweep_root, text, gone)
+
+    assert len(records) == 1
+    assert [(s.coverage, s.unscanned) for s in sources] == [("read (kept copy)", None)]
+
+
+def test_a_refused_copy_leaves_exactly_one_row_for_its_dispatch(sweep_root, tmp_path):
+    gone, original, _ = _kept_world(sweep_root, tmp_path)
+    _write_kept(sweep_root, original, receipt={"sha256": "0" * 64})
+    text = f"write {original} and /elsewhere/.dev/z/return-contract.yaml"
+
+    records, sources = _read_kept_rows(sweep_root, text, gone)
+
+    assert records == ()
+    assert len(sources) == 1
+
+
+def test_a_live_original_beside_a_kept_copy_wins(sweep_root, tmp_path):
+    original = sweep_root.root / ".dev" / "y" / "return-contract.yaml"
+    original.parent.mkdir(parents=True)
+    original.write_text("worker_status: succeeded\n", encoding="utf-8")
+    _write_kept(sweep_root, str(original))
+    text = f"write {original}"
+
+    records, sources = _read_kept_rows(sweep_root, text, sweep_root.root)
+
+    assert [r.kept_dispatch for r in records] == [None]
+    assert [(s.coverage, s.unscanned) for s in sources] == [("read", None)]
+
+
+def test_two_runs_sharing_one_worktree_path_look_up_only_their_own_dispatch(
+    sweep_root, tmp_path
+):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    _write_kept(sweep_root, original, dispatch=did(1))
+    run2 = "run_000000000002"
+    rows = [
+        probes.OrcaObservation(
+            run=RUN1, dispatch=did(1), worktree_path=str(gone), task_spec_text=text
+        ),
+        probes.OrcaObservation(
+            run=run2, dispatch=did(2), worktree_path=str(gone), task_spec_text=text
+        ),
+    ]
+
+    records, sources = _read_kept_rows(sweep_root, text, gone, rows)
+
+    assert [r.kept_dispatch for r in records] == [did(1)]
+    assert [(s.name, s.coverage, s.unscanned) for s in sources] == [
+        (f"contract {did(1)}", "read (kept copy)", None),
+        (f"contract {did(2)}", "unscanned", probes.WORKTREE_GONE_REASON),
+    ]
+
+
+def test_two_dispatches_with_copies_each_keep_their_own_record(sweep_root, tmp_path):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    _write_kept(sweep_root, original, dispatch=did(1))
+    _write_kept(sweep_root, original, dispatch=did(2), run="run_000000000002")
+    rows = [
+        probes.OrcaObservation(
+            run=RUN1, dispatch=did(1), worktree_path=str(gone), task_spec_text=text
+        ),
+        probes.OrcaObservation(
+            run="run_000000000002",
+            dispatch=did(2),
+            worktree_path=str(gone),
+            task_spec_text=text,
+        ),
+    ]
+
+    records, _ = _read_kept_rows(sweep_root, text, gone, rows)
+
+    assert sorted(r.kept_dispatch for r in records) == [did(1), did(2)]
+
+
+def test_keep_then_read_round_trip_with_the_real_writer(sweep_root, tmp_path):
+    from click.testing import CliRunner
+
+    from superclaude.cli.contract import contract_group
+
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    Path(original).parent.mkdir(parents=True)
+    Path(original).write_text(
+        "worker_status: succeeded\nreason: done\n", encoding="utf-8"
+    )
+    result = CliRunner().invoke(
+        contract_group,
+        [
+            "keep",
+            "--root",
+            str(sweep_root.root),
+            "--dispatch",
+            did(1),
+            "--run",
+            RUN1,
+            "--from",
+            original,
+        ],
+    )
+    assert result.exit_code == 0, result.output
+    shutil.rmtree(gone)  # the worktree is removed
+
+    records, sources = _read_kept_rows(sweep_root, text, gone)
+
+    assert [r.kept_dispatch for r in records] == [did(1)]
+    assert [(s.coverage, s.unscanned) for s in sources] == [("read (kept copy)", None)]


Codegraph context
index_state: fresh
checked_at: 2026-12-04T07:32:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-954
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-954
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the fix touches only _read_kept and _kept_outcome in src/superclaude/cli/sweep/probes.py and one test file; their callers (_read_contracts, collect) and consumers (classify.py, report.py) are unchanged. The full tests/sweep run passes (artifact t5-tests.log).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index c1a1a1a9e..b737c8de7 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -2097,9 +2097,7 @@ def _read_kept(
     copy is an id. Every check below must hold, so a wrong, forged or stale copy never counts.
     """
     folder = root / RUN_CONTRACTS_DIR / obs.dispatch
-    if os.path.islink(folder):
-        raise _KeptRefused("symlink")
-    if not os.path.isdir(folder) or not _inside(folder, root):
+    if os.path.islink(folder) or not os.path.isdir(folder) or not _inside(folder, root):
         raise _KeptRefused("outside root")
     copy_path = folder / CONTRACT_FILE
     copy_bytes = _kept_file(copy_path, budget)
@@ -2199,9 +2197,7 @@ def _kept_outcome(
     """
     name = f"contract {obs.dispatch}"
     if re.fullmatch(DISPATCH_ID_RE, obs.dispatch) is None:
-        return None, SourceCoverage(
-            name, "unscanned", None, KEPT_REFUSED + "dispatch id is not valid"
-        )
+        return None  # no id, no folder to look for: the worktree-gone row stands (never join it into a path)
     if not os.path.lexists(root / RUN_CONTRACTS_DIR / obs.dispatch):
         return None  # nothing was kept: the worktree-gone row stands, as it always did
     try:
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 2783737ee..83a91d4f3 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -3730,7 +3730,27 @@ def test_a_symlinked_copy_a_symlinked_receipt_and_a_symlinked_folder_are_refused
     folder.rename(aside)
     folder.symlink_to(aside, target_is_directory=True)
     _, sources = _read_kept_rows(sweep_root, text, gone)
-    assert [s.unscanned for s in sources] == ["kept copy refused: symlink"]
+    # The task text fixes the reason of a folder that is not a real directory inside the root.
+    assert [s.unscanned for s in sources] == ["kept copy refused: outside root"]
+
+
+def test_a_dispatch_id_that_is_not_an_id_never_looks_for_a_kept_folder(
+    sweep_root, tmp_path
+):
+    gone, original, text = _kept_world(sweep_root, tmp_path)
+    (sweep_root.root / ".dev" / "run-contracts").mkdir(parents=True)
+    rows = [
+        probes.OrcaObservation(
+            run=RUN1, dispatch="", worktree_path=str(gone), task_spec_text=text
+        )
+    ]
+
+    records, sources = _read_kept_rows(sweep_root, text, gone, rows)
+
+    assert records == ()
+    assert [(s.coverage, s.unscanned) for s in sources] == [
+        ("unscanned", probes.WORKTREE_GONE_REASON)
+    ]
 
 
 def test_a_kept_folder_outside_the_root_is_refused(sweep_root, tmp_path):

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/probes.py:2100 anchor="the folder is a real directory (`lstat`, not a symlink) that resolves inside `root` (`_inside`), else \"outside root\"" chk=n,n,n,y family=kept-folder-reason fix=raise `_KeptRefused("outside root")` when the folder is a symlink instead of "symlink", and change the symlinked-folder case of the test to expect `kept copy refused: outside root` covers="else \"outside root\"" first=A1 origin=new: A symlinked kept folder is refused with the reason `kept copy refused: symlink`. The brief fixes that reason as "outside root", and the test at tests/sweep/test_probes_allowlist.py:3705-3733 pins the deviating text. The refusal itself still happens.
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/probes.py:2201 anchor="if the folder does not exist, behave exactly as today (the `unscanned: worktree removed: contract gone` row is appended once)" chk=n,n,n,y family=invalid-dispatch-order fix=in `_kept_outcome`, return None when `obs.dispatch` does not fullmatch `DISPATCH_ID_RE`; add a test with `dispatch=""` and a gone worktree that expects the worktree-gone row covers="behave exactly as today" first=A1 origin=new: For a row with an invalid dispatch id and a gone worktree, `_kept_outcome` returns a `kept copy refused: dispatch id is not valid` row at probes.py:2201-2204. That row replaces the worktree-gone row even though no kept folder was looked up. No test covers this case.

Saved-probe re-check hit locations (may be empty): kept-folder-reason:
src/superclaude/cli/sweep/probes.py:688:        raise ReadFailed("outside root")
src/superclaude/cli/sweep/probes.py:772:                    f"package folder {folder}", "unscanned", None, "outside root"
src/superclaude/cli/sweep/probes.py:795:                        f"package {folder / name}", "unscanned", None, "outside root"
src/superclaude/cli/sweep/probes.py:1021:            problem = "outside root"
src/superclaude/cli/sweep/probes.py:2032:    return "outside root"
src/superclaude/cli/sweep/probes.py:2057:        raise _KeptRefused("symlink")
src/superclaude/cli/sweep/probes.py:2101:        raise _KeptRefused("outside root")
tests/sweep/test_probes_allowlist.py:2613:        ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2648:        ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2747:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2766:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2785:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:2803:    assert (row.coverage, row.unscanned) == ("unscanned", "outside root")
tests/sweep/test_probes_allowlist.py:3793:    # A second candidate path outside the root would add an "outside root" row of its own.
invalid-dispatch-order:
src/superclaude/cli/sweep/probes.py:59:DISPATCH_ID_RE = r"ctx_[0-9a-f]{12}"
src/superclaude/cli/sweep/probes.py:134:    "<dispatch>": DISPATCH_ID_RE,
src/superclaude/cli/sweep/probes.py:1601:        if isinstance(dispatch, str) and re.fullmatch(DISPATCH_ID_RE, dispatch):
src/superclaude/cli/sweep/probes.py:1623:        if not isinstance(dispatch, str) or not re.fullmatch(DISPATCH_ID_RE, dispatch):
src/superclaude/cli/sweep/probes.py:1700:            and re.fullmatch(DISPATCH_ID_RE, dispatch)
src/superclaude/cli/sweep/probes.py:2199:    if re.fullmatch(DISPATCH_ID_RE, obs.dispatch) is None:
tests/sweep/test_probes_allowlist.py:455:    assert probes.DISPATCH_ID_RE == r"ctx_[0-9a-f]{12}"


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
