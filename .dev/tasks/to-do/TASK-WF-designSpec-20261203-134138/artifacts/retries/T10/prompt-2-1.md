19e88f37f8e346cb74e0c0181b9902b12a4b78f6
Review one task for spec compliance.

Task brief: ## Task 10: Create the observer's sweep-file reader

Depends on: Task 8

Gate: the recorded owner ruling must say option (a) and that the observer may read one local file besides Orca (Q2 = yes); if the record says anything else, stop and report.

Create `src/superclaude/cli/observe/sweepfile.py` with the frozen `SweepRead` and `SweepRowFacts` types and the reader. Folder: `--sweep-dir` if given; otherwise, only when the caller allows the automatic search (the live run does, a fixture replay does not, see Task 11), the nearest ancestor of the current directory that holds `.dev/sweeps`, found by a filesystem check only, with no git. With neither a folder nor the automatic search the state is NOT_CONFIGURED. File: names matching `^\d{8}-\d{6}-sweep(-\d+)?\.json$` in that folder, found with `scandir` and `is_file(follow_symlinks=False)`, newest by `st_mtime_ns` with ties broken by the numeric suffix. The scan stops after `SWEEP_DIR_MAX_ENTRIES` entries (a named constant, chosen from the folder sizes the sweep can reach, because the sweep never deletes old reports and now leaves two files per run) and a folder over the bound gives state UNAVAILABLE with reason `too-many`. Open once with `O_RDONLY | O_NOFOLLOW | O_CLOEXEC`, check `S_ISREG` on the opened descriptor, read at most `SWEEP_FILE_MAX_BYTES + 1` bytes from it, parse with a hook that rejects duplicate object keys, require `schema_version == 1` and require `observed_at`, `collected`, `scope` and `rows` to be present with the right types (a miss gives reason `schema`), drop `asks` right after parsing, skip rows that are not objects or lack a string `row_id` and count them in `bad_rows`, and drop both copies of a repeated `row_id`. Rows are keyed by the text after `orca:` in `row_id`; a row whose `row_id` does not start with `orca:` (for example `transcript:<sid>`) is kept out of the join key map, counts in `sweep_rows` and not in `bad_rows`. `collected_end` is the epoch value converted from the ISO text of `collected.end` (`to_json` writes it as ISO text, `src/superclaude/cli/sweep/report.py` lines 818 to 821). `SweepRowFacts` carries `cls`, `rule`, `evidence`, `policy`, `safe_to_close_reason`, `lifecycle`, `health`, `result`, `summary`, `worktree_path`, `branch`, `issue_number`, `issue_url` and `duplicate_note`; the design's own type at `source.md` lines 175 to 178 lacks `policy` and `safe_to_close_reason` although its line 194 requires them, and this task overrides the design there. Every string kept passes `sanitize` from `src/superclaude/cli/observe/sanitize.py` (line 27). Failure reasons are fixed codes (`no-file`, `not-regular`, `too-large`, `too-many`, `parse`, `duplicate-key`, `schema`, `unreadable`) and never quote file content. Set `SWEEP_FILE_MAX_BYTES` from a measured file: build the 100-session fixture of the largest grid cell with person rows (`transcript:` ids), an `asks` list and the `detail` object on every row, measure its JSON, and set the limit at a stated multiple, recording the number in the test. A valid version-1 file whose rows lack `detail` (written by Task 6 before Task 8) is read as state OK: those rows give unknown facts and are not bad rows.

Acceptance criteria:
- T10.AC1: `tests/observe/test_sweepfile.py` covers absent folder, empty folder, `-10` against `-2` names, a `.tmp` file, a symlink, a directory with a `.json` name, an oversize file, a folder with more entries than `SWEEP_DIR_MAX_ENTRIES`, malformed JSON, duplicate keys, a wrong `schema_version`, and a version-1 file with `rows` as a string, with `collected` missing and with `scope` of the wrong type, and each gives the stated state and reason without raising.
- T10.AC2: A test with an `asks` entry holding a marker string shows the marker appears in no `SweepRead` field and no reason code.
- T10.AC3: A test with control sequences in `report_path`, a worktree path and `evidence` shows they are sanitized in the returned values.
- T10.AC4: A test shows a `transcript:` row counts in `sweep_rows`, is absent from the join key map and does not count in `bad_rows`, and a non-object row counts in `bad_rows`.
- T10.AC5: A test shows `policy` and `safe_to_close_reason` are present and sanitized in `SweepRowFacts`, and `collected_end` equals the epoch of the ISO text.
- T10.AC6: A test shows a version-1 file whose rows have no `detail` reads as state OK with unknown facts for those rows and nothing in `bad_rows`.
- T10.AC7: A test shows a missing `observed_at` and an `observed_at` of the wrong type each give reason `schema`.
- T10.AC8: A test shows that with the automatic search switched off and no `--sweep-dir` the state is NOT_CONFIGURED even when an ancestor holds `.dev/sweeps`.
- T10.AC9: `src/superclaude/cli/observe/` has no new `subprocess` import and no git, Orca or `sweep run` call other than the file reader, shown by a test that checks imports and call sites against a stored baseline (the check does not search for the bare text `git` or `transcript`, which already match unrelated words such as "digit" in `render.py`, `terminal.py` and `view.py`).
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The two owner points below (Q4; Q5 to Q7) are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.
- An owner answer counts as recorded only when the executor can read it in the run's brief or in a file the brief names. An answer that this plan quotes but the executor cannot find is unrecorded. When two recorded answers conflict, stop and report; never pick one.
- The quoted owner answers about items 5 and 7 ("2) B", "3) B and c" in the owner's comment of 2026-12-03 09:08Z on issue 706) were relayed to the planner by the coordinator. The planner could not find them in a file in the repository, so they are unverified here.
- OWNER RULING RECORDED (2026-12-03, final, relayed by the coordinator and written to `./artifacts/owner-answers.md` in this package): the dashboard does not read Orca directly; it reads the sweep report. Q1 is answered with option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 is answered yes: the observer may read that one local file besides Orca. Q3 is answered yes: the four dimensions become JSON keys (`detail.dimensions`). This reverses the ruling D1 on issue 409. The gates of Tasks 6, 8 and 10 are met by this record; a task still stops and reports if the record names anything other than (a), yes and yes.

DECISION NEEDED: Who runs the sweep, and how often (question Q4 of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be given a number until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). The limit option and the stale label are built anyway (Tasks 11 and 12) and are only active when `--sweep-max-age` is passed; until a number exists the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Items 5 and 7 and the read-only boundary (questions Q5, Q6 and Q7). Item 7 (recommendation text and watcher state): the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment of 2026-12-03 09:08Z on issue 706 answered "3) B and c", which is read-only recommendation text and showing watcher state. Item 5 (opening a session) follows the owner's relayed answer "2) B": disclose that the view cannot open sessions. The read-only boundary (Q7, "read-only here; stable ids only") has no recorded answer. Task 15 needs Q5 and Q7 recorded for the open-session line, and builds the ask-relay line only when Q6 is also recorded as facts only; Task 13 needs Q7 recorded as "read-only here; stable ids only" and stops and reports on any other answer, and Task 16 needs Q6 recorded.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 reaches users. No task here can verify it without running an Orca command. The join is built behind one constant `JOIN_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when V-8 is recorded as verified; until then, or when V-8 is recorded as failed, every row reads "unknown (no sweep row)" and everything else in Tasks 13 to 18 ships normally. The merge hold covers only the change that sets `JOIN_ENABLED` to True.
Start sha: 19e88f37f8e346cb74e0c0181b9902b12a4b78f6
Diff against the start snapshot: diff --git a/src/superclaude/cli/observe/sweepfile.py b/src/superclaude/cli/observe/sweepfile.py
new file mode 100644
index 000000000..1f05b0707
--- /dev/null
+++ b/src/superclaude/cli/observe/sweepfile.py
@@ -0,0 +1,337 @@
+"""The observer's reader of the sweep's JSON file (issue 706, design 5.1 to 5.3).
+
+A library function only: it reads one local file next to Orca, runs no process and calls no
+git. Every string it keeps passes ``sanitize``; every failure is a fixed reason code that never
+quotes the file; the ``asks`` list (question text) is dropped right after parsing.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import re
+import stat
+from dataclasses import dataclass, field
+from datetime import datetime, timezone
+from pathlib import Path
+from types import MappingProxyType
+from typing import Any, Mapping
+
+from superclaude.cli.observe.sanitize import sanitize
+
+# A report is 100 sessions (the largest grid cell: 100 sessions over 10 Runs) with person rows,
+# `detail` on every row and an `asks` list; test_sweepfile measures that file and asserts the
+# limit is at least SWEEP_FILE_FACTOR times its size (measured: 224,719 bytes; 8 times is
+# 1,797,752 bytes, so 2 MiB).
+SWEEP_FILE_MAX_BYTES = 2 * 1024 * 1024
+SWEEP_FILE_FACTOR = 8
+# The sweep never deletes reports and leaves two files (.md and .json) per run. Basis: about 4
+# runs a day for a year is 2 * 4 * 365 = 2920 files; the bound leaves room above that, and a
+# folder over it is reported as `too-many` instead of being scanned for ever.
+SWEEP_DIR_MAX_ENTRIES = 5000
+SWEEP_DIR_YEARLY_FILES = 2 * 4 * 365
+
+NOT_CONFIGURED = "NOT_CONFIGURED"
+ABSENT = "ABSENT"
+OK = "OK"
+UNAVAILABLE = "UNAVAILABLE"
+
+_NAME = re.compile(r"^\d{8}-\d{6}-sweep(-(\d+))?\.json$")
+# Same text as NOTE_DUPLICATE_DISPATCH in superclaude.cli.sweep.classify (a test pins it).
+_DUPLICATE_NOTE = "conflict: duplicate Dispatch rows disagree"
+_ORCA = "orca:"
+
+
+@dataclass(frozen=True)
+class SweepRowFacts:
+    """The facts of one sweep row, all strings sanitized; None means unknown."""
+
+    cls: str | None = None
+    rule: str | None = None
+    evidence: str | None = None
+    policy: str | None = None
+    safe_to_close_reason: str | None = None
+    lifecycle: str | None = None
+    health: str | None = None
+    result: str | None = None
+    summary: str | None = None
+    worktree_path: str | None = None
+    branch: str | None = None
+    issue_number: int | None = None
+    issue_url: str | None = None
+    duplicate_note: str | None = None
+
+
+@dataclass(frozen=True)
+class SweepRead:
+    """One read of the sweep file. Age, skew and stale are derived later by the view."""
+
+    state: str
+    reason: str | None = None
+    file_name: str | None = None
+    report_path: str | None = None
+    collected_end: float | None = None
+    scope_runs: tuple[str, ...] = ()
+    scope_root: str = ""
+    # key: the text after "orca:" in row_id (a dispatch id)
+    rows: Mapping[str, SweepRowFacts] = field(
+        default_factory=lambda: MappingProxyType({})
+    )
+    sweep_rows: int = 0
+    bad_rows: int = 0
+    cut: bool = False
+    ask_relay_scan: str | None = None
+    ask_relay_lapsed: bool | None = None
+
+
+class _DuplicateKey(Exception):
+    pass
+
+
+def _no_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
+    out: dict[str, Any] = {}
+    for key, value in pairs:
+        if key in out:
+            raise _DuplicateKey
+        out[key] = value
+    return out
+
+
+def _reject_constant(_name: str) -> Any:
+    raise ValueError("non-finite number")
+
+
+def _fail(state: str, reason: str, file_name: str | None = None) -> SweepRead:
+    return SweepRead(state=state, reason=reason, file_name=file_name)
+
+
+def find_sweep_dir(
+    sweep_dir: str | os.PathLike[str] | None, auto_search: bool, cwd: str | None = None
+) -> Path | None:
+    """``--sweep-dir`` if given; else, only when allowed, the nearest ancestor of ``cwd``
+    holding ``.dev/sweeps`` (a filesystem check, no git); else None."""
+    if sweep_dir is not None and str(sweep_dir) != "":
+        return Path(sweep_dir)
+    if not auto_search:
+        return None
+    try:
+        start = Path(cwd if cwd is not None else os.getcwd()).absolute()
+    except OSError:
+        return None
+    for folder in (start, *start.parents):
+        candidate = folder / ".dev" / "sweeps"
+        if candidate.is_dir():
+            return candidate
+    return None
+
+
+def _newest(folder: Path) -> tuple[str | None, str | None]:
+    """(file name, failure reason). Name is None when nothing matched or the scan failed."""
+    best: tuple[int, int] | None = None
+    best_name: str | None = None
+    seen = 0
+    try:
+        with os.scandir(folder) as it:
+            for entry in it:
+                seen += 1
+                if seen > SWEEP_DIR_MAX_ENTRIES:
+                    return None, "too-many"
+                match = _NAME.match(entry.name)
+                if match is None:
+                    continue
+                try:
+                    if not entry.is_file(follow_symlinks=False):
+                        continue
+                    mtime = entry.stat(follow_symlinks=False).st_mtime_ns
+                except OSError:
+                    continue
+                key = (mtime, int(match.group(2)) if match.group(2) else 1)
+                if best is None or key > best:
+                    best, best_name = key, entry.name
+    except FileNotFoundError:
+        return None, "no-file"
+    except NotADirectoryError:
+        return None, "no-file"
+    except OSError:
+        return None, "unreadable"
+    return (best_name, None) if best_name else (None, "no-file")
+
+
+def _read_bytes(path: Path) -> tuple[bytes | None, str | None]:
+    flags = os.O_RDONLY | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0)
+    try:
+        fd = os.open(path, flags)
+    except FileNotFoundError:
+        return None, "no-file"
+    except OSError as exc:
+        # A symlink swapped in after the scan fails with ELOOP (or EMLINK on some systems).
+        if exc.errno in (40, 31):
+            return None, "not-regular"
+        return None, "unreadable"
+    try:
+        if not stat.S_ISREG(os.fstat(fd).st_mode):
+            return None, "not-regular"
+        limit = SWEEP_FILE_MAX_BYTES + 1
+        chunks: list[bytes] = []
+        total = 0
+        while total < limit:
+            chunk = os.read(fd, min(65536, limit - total))
+            if not chunk:
+                break
+            chunks.append(chunk)
+            total += len(chunk)
+    except OSError:
+        return None, "unreadable"
+    finally:
+        os.close(fd)
+    if total > SWEEP_FILE_MAX_BYTES:
+        return None, "too-large"
+    return b"".join(chunks), None
+
+
+def _text(value: object) -> str | None:
+    return sanitize(value) if isinstance(value, str) else None
+
+
+def _epoch(value: object) -> float | None:
+    if not isinstance(value, str):
+        return None
+    text = value[:-1] + "+00:00" if value.endswith("Z") else value  # 3.10 rejects "Z"
+    try:
+        when = datetime.fromisoformat(text)
+    except ValueError:
+        return None
+    if when.tzinfo is None:
+        when = when.replace(tzinfo=timezone.utc)
+    return when.timestamp()
+
+
+def _dict(value: object) -> dict[str, Any]:
+    return value if isinstance(value, dict) else {}
+
+
+def _facts(row: dict[str, Any]) -> SweepRowFacts:
+    detail = _dict(row.get("detail"))
+    dims = _dict(detail.get("dimensions"))
+    issue = _dict(_dict(detail.get("links")).get("issue"))
+    number = issue.get("number")
+    notes = row.get("notes")
+    return SweepRowFacts(
+        cls=_text(row.get("class")),
+        rule=_text(row.get("rule")),
+        evidence=_text(row.get("evidence")),
+        policy=_text(row.get("policy")),
+        safe_to_close_reason=_text(_dict(row.get("safe_to_close")).get("reason")),
+        lifecycle=_text(dims.get("lifecycle")),
+        health=_text(dims.get("health")),
+        result=_text(dims.get("result")),
+        summary=_text(detail.get("summary")),
+        worktree_path=_text(detail.get("worktree_path")),
+        branch=_text(detail.get("branch")),
+        issue_number=number
+        if isinstance(number, int) and not isinstance(number, bool)
+        else None,
+        issue_url=_text(issue.get("url")),
+        duplicate_note=_DUPLICATE_NOTE
+        if isinstance(notes, list) and _DUPLICATE_NOTE in notes
+        else None,
+    )
+
+
+def _rows(raw_rows: list[Any]) -> tuple[dict[str, SweepRowFacts], int, int]:
+    """(orca rows by dispatch id, sweep_rows, bad_rows). A row_id seen twice is dropped for
+    both copies and counted nowhere."""
+    seen: dict[str, dict[str, Any]] = {}
+    repeated: set[str] = set()
+    bad = 0
+    for row in raw_rows:
+        row_id = row.get("row_id") if isinstance(row, dict) else None
+        if not isinstance(row_id, str):
+            bad += 1
+        elif row_id in seen:
+            repeated.add(row_id)
+        else:
+            seen[row_id] = row
+    kept = {rid: row for rid, row in seen.items() if rid not in repeated}
+    keyed: dict[str, SweepRowFacts] = {}
+    for rid, row in kept.items():
+        if rid.startswith(_ORCA) and len(rid) > len(_ORCA):
+            keyed[sanitize(rid[len(_ORCA) :])] = _facts(row)
+    return keyed, len(kept), bad
+
+
+def parse_sweep(data: bytes, file_name: str | None = None) -> SweepRead:
+    """Validate and reduce the bytes of one sweep file; never raises."""
+    try:
+        doc = json.loads(
+            data, object_pairs_hook=_no_duplicates, parse_constant=_reject_constant
+        )
+    except _DuplicateKey:
+        return _fail(UNAVAILABLE, "duplicate-key", file_name)
+    except (ValueError, RecursionError):
+        return _fail(UNAVAILABLE, "parse", file_name)
+    if not isinstance(doc, dict):
+        return _fail(UNAVAILABLE, "schema", file_name)
+    version = doc.get("schema_version")
+    if (
+        isinstance(version, bool)
+        or not isinstance(version, int)
+        or version != 1
+        or not isinstance(doc.get("observed_at"), str)
+        or not isinstance(doc.get("collected"), dict)
+        or not isinstance(doc.get("scope"), dict)
+        or not isinstance(doc.get("rows"), list)
+    ):
+        return _fail(UNAVAILABLE, "schema", file_name)
+    doc.pop("asks", None)  # question text is never held past this line
+    scope = doc["scope"]
+    runs = scope.get("runs")
+    summary = _dict(doc.get("summary"))
+    net = _dict(doc.get("safety_net"))
+    lapsed = net.get("lapsed")
+    rows, sweep_rows, bad_rows = _rows(doc["rows"])
+    return SweepRead(
+        state=OK,
+        file_name=file_name,
+        report_path=_text(doc.get("report_path")),
+        collected_end=_epoch(doc["collected"].get("end")),
+        scope_runs=tuple(sanitize(r) for r in runs if isinstance(r, str))
+        if isinstance(runs, list)
+        else (),
+        scope_root=_text(scope.get("root")) or "",
+        rows=MappingProxyType(rows),
+        sweep_rows=sweep_rows,
+        bad_rows=bad_rows,
+        cut=bool(summary.get("bound_reached"))
+        or summary.get("total_is_lower_bound") is True,
+        ask_relay_scan=_text(net.get("last_scan_at")),
+        ask_relay_lapsed=lapsed if isinstance(lapsed, bool) else None,
+    )
+
+
+def read_sweep(
+    sweep_dir: str | os.PathLike[str] | None,
+    auto_search: bool = False,
+    cwd: str | None = None,
+) -> SweepRead:
+    """Find and read the newest sweep JSON file; never raises."""
+    try:
+        folder = find_sweep_dir(sweep_dir, auto_search, cwd)
+        if folder is None:
+            return SweepRead(state=NOT_CONFIGURED)
+        name, reason = _newest(folder)
+        if name is None:
+            return _fail(
+                ABSENT if reason == "no-file" else UNAVAILABLE, reason or "no-file"
+            )
+        data, reason = _read_bytes(folder / name)
+        shown = sanitize(name)
+        if data is None:
+            return _fail(
+                UNAVAILABLE if reason != "no-file" else ABSENT,
+                reason or "unreadable",
+                shown,
+            )
+        return parse_sweep(data, shown)
+    except Exception:  # noqa: BLE001 - the observer never stops on this reader
+        return _fail(UNAVAILABLE, "unreadable")
diff --git a/tests/observe/test_sweepfile.py b/tests/observe/test_sweepfile.py
new file mode 100644
index 000000000..11c679344
--- /dev/null
+++ b/tests/observe/test_sweepfile.py
@@ -0,0 +1,664 @@
+"""Tests of the sweep-file reader (issue 706, Task 10, T10.AC1 to AC9)."""
+
+from __future__ import annotations
+
+import ast
+import json
+import os
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.observe import sweepfile
+from superclaude.cli.observe.sweepfile import (
+    ABSENT,
+    NOT_CONFIGURED,
+    OK,
+    SWEEP_DIR_MAX_ENTRIES,
+    SWEEP_FILE_FACTOR,
+    SWEEP_FILE_MAX_BYTES,
+    UNAVAILABLE,
+    SweepRead,
+    SweepRowFacts,
+    read_sweep,
+)
+
+NAME = "20261203-120000-sweep.json"
+END_ISO = "2026-12-03T12:00:05Z"
+END_EPOCH = datetime(2026, 12, 3, 12, 0, 5, tzinfo=timezone.utc).timestamp()
+MARKER = "ASK-MARKER-9f3a"
+ESC = "\x1b[31m"
+OSC = "\x1b]0;title\x07"
+
+
+def orca_row(i: int, **over) -> dict:
+    row = {
+        "row_id": f"orca:disp_{i:04d}",
+        "class": "working",
+        "waiting_kind": None,
+        "rule": "R3",
+        "evidence": f"worker {i} active, last output 30s ago",
+        "notes": [],
+        "policy": "leave-running",
+        "person_started": False,
+        "safe_to_close": {
+            "terminal": False,
+            "worktree": False,
+            "reason": "the worker is still running",
+        },
+        "detail": {
+            "worktree_path": f"/home/coder/workspaces/worktrees/IronClaude/issue-{i}",
+            "branch": f"ironbelly/issue-{i}-words",
+            "origin_repo": "ironbellyorg/ironclaude",
+            "links": {
+                "issue": {
+                    "number": i,
+                    "url": f"https://github.com/IronbellyOrg/IronClaude/issues/{i}",
+                    "basis": "branch name",
+                },
+                "pull_request": None,
+            },
+            "dimensions": {
+                "lifecycle": "running",
+                "health": "ok",
+                "result": "none",
+                "freshness": "fresh",
+            },
+            "summary": f"working: worker {i} active, last output 30s ago",
+            "source": {"summary": "derived"},
+        },
+    }
+    row.update(over)
+    return row
+
+
+def person_row(i: int) -> dict:
+    row = orca_row(i, row_id=f"transcript:{i:08x}-aaaa-bbbb-cccc-dddddddddddd")
+    row["person_started"] = True
+    return row
+
+
+def doc(rows=None, **over) -> dict:
+    out = {
+        "schema_version": 1,
+        "observed_at": "2026-12-03T12:00:06Z",
+        "collected": {"start": "2026-12-03T12:00:00Z", "end": END_ISO},
+        "scope": {"runs": ["run_a", "run_b"], "root": "/repo", "worktrees": 2},
+        "rows": [orca_row(1), orca_row(2)] if rows is None else rows,
+        "asks": [],
+        "summary": {"bound_reached": 0, "total_is_lower_bound": False},
+        "safety_net": {
+            "last_scan_at": "2026-12-03T11:59:00Z",
+            "limit_seconds": 600,
+            "lapsed": False,
+        },
+        "report_path": "/repo/.dev/sweeps/20261203-120000-sweep.md",
+    }
+    out.update(over)
+    return out
+
+
+def put(folder: Path, name: str, content, mtime_ns: int | None = None) -> Path:
+    path = folder / name
+    path.write_bytes(
+        content if isinstance(content, bytes) else json.dumps(content).encode()
+    )
+    if mtime_ns is not None:
+        os.utime(path, ns=(mtime_ns, mtime_ns))
+    return path
+
+
+def reasons(read: SweepRead) -> tuple[str, str | None]:
+    return read.state, read.reason
+
+
+# -- AC1: states and reasons ---------------------------------------------------------------
+
+
+def test_absent_folder(tmp_path):
+    assert reasons(read_sweep(tmp_path / "nope")) == (ABSENT, "no-file")
+
+
+def test_empty_folder(tmp_path):
+    assert reasons(read_sweep(tmp_path)) == (ABSENT, "no-file")
+
+
+def test_folder_given_is_a_file(tmp_path):
+    f = tmp_path / "plain"
+    f.write_text("x")
+    assert reasons(read_sweep(f)) == (ABSENT, "no-file")
+
+
+def test_newest_by_mtime_and_numeric_suffix(tmp_path):
+    t = 1_700_000_000_000_000_000
+    put(tmp_path, "20261203-120000-sweep-2.json", doc(report_path="two"), t)
+    put(tmp_path, "20261203-120000-sweep-10.json", doc(report_path="ten"), t)
+    put(tmp_path, "20261203-120000-sweep.json", doc(report_path="one"), t)
+    got = read_sweep(tmp_path)
+    assert got.state == OK and got.report_path == "ten"  # -10 beats -2, not text order
+    put(tmp_path, "20261203-120000-sweep-2.json", doc(report_path="two"), t + 5)
+    assert read_sweep(tmp_path).report_path == "two"  # mtime wins first
+
+
+def test_tmp_file_is_ignored(tmp_path):
+    put(tmp_path, ".20261203-120000-sweep.json.tmp", doc())
+    put(tmp_path, "20261203-120000-sweep.json.tmp", doc())
+    put(tmp_path, "20261203-120000-sweep.md", b"# report")
+    assert reasons(read_sweep(tmp_path)) == (ABSENT, "no-file")
+
+
+def test_symlink_is_not_read(tmp_path):
+    target = tmp_path / "elsewhere.json"
+    target.write_text(json.dumps(doc()))
+    folder = tmp_path / "sweeps"
+    folder.mkdir()
+    (folder / NAME).symlink_to(target)
+    assert reasons(read_sweep(folder)) == (ABSENT, "no-file")
+
+
+def test_directory_named_like_a_report_is_not_read(tmp_path):
+    (tmp_path / NAME).mkdir()
+    assert reasons(read_sweep(tmp_path)) == (ABSENT, "no-file")
+
+
+def test_symlink_swapped_in_after_scan_is_refused(tmp_path, monkeypatch):
+    target = tmp_path / "elsewhere.json"
+    target.write_text(json.dumps(doc()))
+    folder = tmp_path / "sweeps"
+    folder.mkdir()
+    (folder / NAME).symlink_to(target)
+    monkeypatch.setattr(sweepfile, "_newest", lambda _f: (NAME, None))
+    assert reasons(read_sweep(folder)) == (UNAVAILABLE, "not-regular")
+
+
+def test_opened_descriptor_must_be_regular(tmp_path, monkeypatch):
+    put(tmp_path, NAME, doc())
+    monkeypatch.setattr(sweepfile.stat, "S_ISREG", lambda _mode: False)
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "not-regular")
+
+
+def test_open_flags(tmp_path, monkeypatch):
+    put(tmp_path, NAME, doc())
+    seen = []
+    real = os.open
+    monkeypatch.setattr(
+        sweepfile.os, "open", lambda p, fl, *a: (seen.append(fl), real(p, fl, *a))[1]
+    )
+    assert read_sweep(tmp_path).state == OK
+    assert seen == [os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC]
+
+
+def test_oversize_file(tmp_path, monkeypatch):
+    monkeypatch.setattr(sweepfile, "SWEEP_FILE_MAX_BYTES", 100)
+    put(tmp_path, NAME, b" " * 101)
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "too-large")
+    put(
+        tmp_path, NAME, b" " * 100
+    )  # exactly the limit is read (and then fails to parse)
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")
+
+
+def test_read_never_goes_past_the_limit_plus_one(tmp_path, monkeypatch):
+    monkeypatch.setattr(sweepfile, "SWEEP_FILE_MAX_BYTES", 100)
+    put(tmp_path, NAME, b"x" * 1000)
+    asked = []
+    real = os.read
+    monkeypatch.setattr(
+        sweepfile.os, "read", lambda fd, n: (asked.append(n), real(fd, n))[1]
+    )
+    read_sweep(tmp_path)
+    assert sum(asked) <= 101
+
+
+def test_too_many_entries(tmp_path, monkeypatch):
+    monkeypatch.setattr(sweepfile, "SWEEP_DIR_MAX_ENTRIES", 5)
+    for i in range(6):
+        (tmp_path / f"other-{i}.txt").write_text("x")
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "too-many")
+    (tmp_path / "other-5.txt").unlink()
+    (tmp_path / "other-4.txt").unlink()
+    put(tmp_path, NAME, doc())
+    assert (
+        read_sweep(tmp_path).state == OK
+    )  # four others and the report: the bound exactly
+
+
+def test_dir_unreadable(tmp_path, monkeypatch):
+    def boom(_p):
+        raise PermissionError
+
+    monkeypatch.setattr(sweepfile.os, "scandir", boom)
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "unreadable")
+
+
+def test_malformed_json(tmp_path):
+    put(tmp_path, NAME, b"{not json")
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")
+    put(tmp_path, NAME, b"\xff\xfe\x00")
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")
+    put(tmp_path, NAME, b'{"schema_version": NaN}')
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")
+    put(tmp_path, NAME, b"[" * 100000)
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")
+
+
+def test_duplicate_keys(tmp_path):
+    good = json.dumps(doc())
+    put(
+        tmp_path,
+        NAME,
+        ('{"schema_version": 1, "schema_version": 1, ' + good[1:]).encode(),
+    )
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "duplicate-key")
+    nested = good.replace('"lapsed": false', '"lapsed": false, "lapsed": true')
+    put(tmp_path, NAME, nested.encode())
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "duplicate-key")
+
+
+@pytest.mark.parametrize(
+    "bad",
+    [
+        {"schema_version": 2},
+        {"schema_version": "1"},
+        {"schema_version": True},
+        {"schema_version": 1.0 + 0.5},
+        {"rows": "orca:disp"},
+        {"rows": {"a": 1}},
+        {"collected": None},
+        {"collected": "2026"},
+        {"scope": ["run_a"]},
+        {"scope": 3},
+        {"observed_at": 5},
+        {"observed_at": None},
+    ],
+)
+def test_schema_type_errors(tmp_path, bad):
+    put(tmp_path, NAME, doc(**bad))
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "schema")
+
+
+@pytest.mark.parametrize(
+    "key", ["schema_version", "observed_at", "collected", "scope", "rows"]
+)
+def test_missing_required_key(tmp_path, key):
+    d = doc()
+    del d[key]
+    put(tmp_path, NAME, d)
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "schema")
+
+
+def test_top_level_not_an_object(tmp_path):
+    put(tmp_path, NAME, b"[1, 2]")
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "schema")
+
+
+def test_reason_never_quotes_the_file(tmp_path):
+    put(tmp_path, NAME, ('{"schema_version": 1, "' + MARKER + '": ').encode())
+    got = read_sweep(tmp_path)
+    assert got.state == UNAVAILABLE
+    assert MARKER not in repr(got)
+
+
+# -- AC2: asks are dropped ------------------------------------------------------------------
+
+
+def test_asks_never_held(tmp_path):
+    asks = [
+        {
+            "ask_id": MARKER,
+            "question": MARKER,
+            "options": [{"label": MARKER, "description": MARKER}],
+            "row_id": "orca:disp_0001",
+        }
+    ]
+    put(tmp_path, NAME, doc(asks=asks))
+    got = read_sweep(tmp_path)
+    assert got.state == OK
+    assert MARKER not in repr(got)
+    assert not any(MARKER in str(v) for v in vars(got).values())
+
+
+# -- AC3: sanitizing ---------------------------------------------------------------------------
+
+
+def test_strings_are_sanitized(tmp_path):
+    row = orca_row(
+        1,
+        evidence=f"ev{ESC}idence{OSC}",
+        policy=f"po{ESC}licy",
+        safe_to_close={"terminal": False, "worktree": False, "reason": f"re{OSC}ason"},
+    )
+    row["detail"]["worktree_path"] = f"/wt{ESC}/path{OSC}"
+    row["detail"]["summary"] = f"sum{ESC}mary"
+    row["detail"]["branch"] = f"br{ESC}anch"
+    put(
+        tmp_path,
+        NAME,
+        doc(
+            rows=[row],
+            report_path=f"/repo/{ESC}rep{OSC}ort.md",
+            scope={"runs": [f"run{ESC}1"], "root": f"/r{OSC}oot"},
+        ),
+    )
+    got = read_sweep(tmp_path)
+    facts = got.rows["disp_0001"]
+    assert got.report_path == "/repo/report.md"
+    assert facts.worktree_path == "/wt/path"
+    assert facts.evidence == "evidence"
+    assert facts.policy == "policy"
+    assert facts.safe_to_close_reason == "reason"
+    assert facts.summary == "summary"
+    assert facts.branch == "branch"
+    assert got.scope_runs == ("run1",) and got.scope_root == "/root"
+    blob = repr(got)
+    assert "\x1b" not in blob and "\\x1b" not in blob and "\\x07" not in blob
+
+
+# -- AC4: row accounting ----------------------------------------------------------------------
+
+
+def test_row_counts(tmp_path):
+    rows = [
+        orca_row(1),
+        person_row(2),
+        "text",
+        5,
+        None,
+        {"no": "row_id"},
+        {"row_id": 7},
+    ]
+    put(tmp_path, NAME, doc(rows=rows))
+    got = read_sweep(tmp_path)
+    assert got.state == OK
+    assert got.sweep_rows == 2  # the orca row and the transcript row
+    assert got.bad_rows == 5
+    assert set(got.rows) == {"disp_0001"}  # the transcript row is not in the join map
+
+
+def test_repeated_row_id_is_dropped_for_both(tmp_path):
+    rows = [orca_row(1), orca_row(2), orca_row(1, evidence="other")]
+    put(tmp_path, NAME, doc(rows=rows))
+    got = read_sweep(tmp_path)
+    assert set(got.rows) == {"disp_0002"}
+    assert (got.sweep_rows, got.bad_rows) == (1, 0)
+
+
+# -- AC5: facts and collected_end ----------------------------------------------------------------
+
+
+def test_facts_and_collected_end(tmp_path):
+    row = orca_row(7)
+    row["notes"] = [sweepfile._DUPLICATE_NOTE]
+    put(tmp_path, NAME, doc(rows=[row]))
+    got = read_sweep(tmp_path)
+    assert got.collected_end == END_EPOCH
+    assert got.file_name == NAME
+    assert got.scope_runs == ("run_a", "run_b") and got.scope_root == "/repo"
+    assert got.ask_relay_scan == "2026-12-03T11:59:00Z"
+    assert got.ask_relay_lapsed is False
+    assert got.cut is False
+    assert got.rows["disp_0007"] == SweepRowFacts(
+        cls="working",
+        rule="R3",
+        evidence="worker 7 active, last output 30s ago",
+        policy="leave-running",
+        safe_to_close_reason="the worker is still running",
+        lifecycle="running",
+        health="ok",
+        result="none",
+        summary="working: worker 7 active, last output 30s ago",
+        worktree_path="/home/coder/workspaces/worktrees/IronClaude/issue-7",
+        branch="ironbelly/issue-7-words",
+        issue_number=7,
+        issue_url="https://github.com/IronbellyOrg/IronClaude/issues/7",
+        duplicate_note=sweepfile._DUPLICATE_NOTE,
+    )
+
+
+@pytest.mark.parametrize(
+    ("text", "expected"),
+    [
+        ("2026-12-03T12:00:05Z", END_EPOCH),
+        ("2026-12-03T12:00:05+00:00", END_EPOCH),
+        ("2026-12-03T14:00:05+02:00", END_EPOCH),
+        ("2026-12-03T12:00:05", END_EPOCH),  # no zone: read as UTC
+        ("not a time", None),
+        ("", None),
+        (None, None),
+    ],
+)
+def test_epoch_reads_the_sweep_time_forms_without_the_python_311_z_support(
+    text, expected
+):
+    # Python 3.10's fromisoformat rejects a trailing "Z"; the sweep writes "Z" (issue 706).
+    assert sweepfile._epoch(text) == expected
+
+
+def test_duplicate_note_text_matches_the_sweep():
+    from superclaude.cli.sweep.classify import NOTE_DUPLICATE_DISPATCH
+
+    assert sweepfile._DUPLICATE_NOTE == NOTE_DUPLICATE_DISPATCH
+
+
+@pytest.mark.parametrize(
+    "summary",
+    [{"bound_reached": 2}, {"total_is_lower_bound": True}],
+)
+def test_cut(tmp_path, summary):
+    put(tmp_path, NAME, doc(summary=summary))
+    assert read_sweep(tmp_path).cut is True
+
+
+def test_bad_end_text_gives_no_epoch(tmp_path):
+    put(tmp_path, NAME, doc(collected={"end": "yesterday"}))
+    got = read_sweep(tmp_path)
+    assert got.state == OK and got.collected_end is None
+
+
+def test_read_is_frozen(tmp_path):
+    put(tmp_path, NAME, doc())
+    got = read_sweep(tmp_path)
+    with pytest.raises(Exception):
+        got.state = "X"  # type: ignore[misc]
+    with pytest.raises(TypeError):
+        got.rows["x"] = SweepRowFacts()  # type: ignore[index]
+
+
+# -- AC6: rows without detail --------------------------------------------------------------------
+
+
+def test_rows_without_detail_are_unknown_not_bad(tmp_path):
+    rows = []
+    for i in (1, 2):
+        row = orca_row(i)
+        del row["detail"]
+        rows.append(row)
+    put(tmp_path, NAME, doc(rows=rows))
+    got = read_sweep(tmp_path)
+    assert got.state == OK and got.bad_rows == 0 and got.sweep_rows == 2
+    facts = got.rows["disp_0001"]
+    assert facts.cls == "working" and facts.policy == "leave-running"
+    for name in (
+        "lifecycle",
+        "health",
+        "result",
+        "summary",
+        "worktree_path",
+        "branch",
+        "issue_number",
+        "issue_url",
+        "duplicate_note",
+    ):
+        assert getattr(facts, name) is None, name
+
+
+# -- AC7: observed_at ------------------------------------------------------------------------------
+
+
+def test_observed_at_missing_or_wrong_type(tmp_path):
+    d = doc()
+    del d["observed_at"]
+    put(tmp_path, NAME, d)
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "schema")
+    put(tmp_path, NAME, doc(observed_at=["2026-12-03"]))
+    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "schema")
+
+
+# -- AC8: folder choice -------------------------------------------------------------------------------
+
+
+def test_no_folder_and_no_search_is_not_configured_even_with_an_ancestor(tmp_path):
+    sweeps = tmp_path / ".dev" / "sweeps"
+    sweeps.mkdir(parents=True)
+    put(sweeps, NAME, doc())
+    deep = tmp_path / "a" / "b"
+    deep.mkdir(parents=True)
+    got = read_sweep(None, auto_search=False, cwd=str(deep))
+    assert got.state == NOT_CONFIGURED and got.reason is None
+    assert read_sweep(None, auto_search=True, cwd=str(deep)).state == OK
+
+
+def test_search_finds_nearest_ancestor_and_none_gives_not_configured(tmp_path):
+    outer = tmp_path / ".dev" / "sweeps"
+    inner = tmp_path / "proj" / ".dev" / "sweeps"
+    outer.mkdir(parents=True)
+    inner.mkdir(parents=True)
+    put(outer, NAME, doc(report_path="outer"))
+    put(inner, NAME, doc(report_path="inner"))
+    deep = tmp_path / "proj" / "x"
+    deep.mkdir()
+    assert read_sweep(None, True, str(deep)).report_path == "inner"
+    assert sweepfile.find_sweep_dir(None, True, "/proc/self/fdinfo") is None
+
+
+def test_explicit_folder_wins_over_search(tmp_path):
+    sweeps = tmp_path / ".dev" / "sweeps"
+    sweeps.mkdir(parents=True)
+    put(sweeps, NAME, doc(report_path="auto"))
+    mine = tmp_path / "mine"
+    mine.mkdir()
+    put(mine, NAME, doc(report_path="mine"))
+    assert read_sweep(mine, True, str(tmp_path)).report_path == "mine"
+
+
+# -- size constants -----------------------------------------------------------------------------------
+
+
+def _largest_cell_fixture() -> bytes:
+    """100 sessions over 10 Runs: 60 worker rows with `detail`, 40 person rows with
+    `transcript:` ids, 30 open asks with long question text, and the other top-level keys."""
+    rows = []
+    for i in range(60):
+        row = orca_row(i)
+        row["evidence"] = "e" * 300
+        row["detail"]["summary"] = "s" * 340
+        rows.append(row)
+    rows += [person_row(i) for i in range(40)]
+    asks = [
+        {
+            "ask_id": f"ask_{i}",
+            "kind": "question",
+            "row_id": f"orca:disp_{i:04d}",
+            "question": "q" * 2000,
+            "options": [
+                {"label": "yes", "description": "d" * 200},
+                {"label": "no", "description": "d" * 200},
+            ],
+            "record_time": END_ISO,
+            "age_seconds": 12,
+            "past_limit": False,
+            "past_degraded_limit": False,
+            "moved_on": False,
+            "multi_select": False,
+            "alias": None,
+            "project_key": "-home-coder-workspaces-IronClaude",
+        }
+        for i in range(30)
+    ]
+    runs = [f"run_{i:012x}" for i in range(10)]
+    worktrees = [
+        {
+            "path": f"/home/coder/workspaces/worktrees/IronClaude/issue-{i}",
+            "status_read": True,
+            "uncommitted": 0,
+            "unpushed": 0,
+            "dev_tasks_unsaved": False,
+            "frozen": False,
+            "packages": [],
+            "shared_package_ids": [],
+            "removable": False,
+            "removable_reason": "r" * 100,
+            "branch": f"ironbelly/issue-{i}",
+            "origin_repo": "ironbellyorg/ironclaude",
+        }
+        for i in range(60)
+    ]
+    d = doc(rows=rows, asks=asks, worktrees=worktrees)
+    d["scope"] = {"runs": runs, "root": "/repo", "worktrees": 60}
+    return json.dumps(d).encode()
+
+
+def test_file_limit_is_a_stated_multiple_of_the_measured_fixture(tmp_path):
+    data = _largest_cell_fixture()
+    measured = len(data)
+    # Recorded measure of the 100-session, 10-Run fixture with asks and detail on every row:
+    # 224,719 bytes. 8 x 224,719 = 1,797,752 <= 2 MiB (2,097,152) = SWEEP_FILE_MAX_BYTES.
+    assert abs(measured - 224_719) < 2_000, measured
+    assert SWEEP_FILE_MAX_BYTES >= measured * SWEEP_FILE_FACTOR
+    assert SWEEP_FILE_FACTOR == 8
+    put(tmp_path, NAME, data)
+    got = read_sweep(tmp_path)
+    assert got.state == OK and got.sweep_rows == 100 and got.bad_rows == 0
+    assert len(got.rows) == 60
+
+
+def test_dir_limit_covers_a_year_of_two_files_per_run():
+    assert sweepfile.SWEEP_DIR_YEARLY_FILES == 2920
+    assert SWEEP_DIR_MAX_ENTRIES >= sweepfile.SWEEP_DIR_YEARLY_FILES
+
+
+# -- AC9: no process calls -----------------------------------------------------------------------------
+
+# Every import of `subprocess` and every call of `subprocess.*`, `os.system`, `os.popen` in
+# src/superclaude/cli/observe/ when this task was written. The adapter is the one place that
+# runs Orca; the sweep-file reader adds nothing.
+PROCESS_BASELINE = frozenset(
+    {
+        "adapter.py:import subprocess",
+        "adapter.py:call subprocess.Popen",
+    }
+)
+
+
+def _process_uses() -> set[str]:
+    folder = Path(sweepfile.__file__).parent
+    found: set[str] = set()
+    for path in sorted(folder.glob("*.py")):
+        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
+            if isinstance(node, ast.Import):
+                found.update(
+                    f"{path.name}:import {a.name}"
+                    for a in node.names
+                    if a.name.split(".")[0] == "subprocess"
+                )
+            elif isinstance(node, ast.ImportFrom):
+                if (node.module or "").split(".")[0] == "subprocess":
+                    names = ",".join(a.name for a in node.names)
+                    found.add(f"{path.name}:from {node.module} import {names}")
+            elif isinstance(node, ast.Call):
+                f = node.func
+                if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name):
+                    if f.value.id == "subprocess" or (
+                        f.value.id == "os" and f.attr in ("system", "popen")
+                    ):
+                        found.add(f"{path.name}:call {f.value.id}.{f.attr}")
+    return found
+
+
+def test_no_new_process_use_in_the_observer_package():
+    assert _process_uses() == set(PROCESS_BASELINE)
+
+
+def test_sweepfile_itself_runs_nothing():
+    assert not [u for u in _process_uses() if u.startswith("sweepfile.py")]

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/observe/sweepfile.py b/src/superclaude/cli/observe/sweepfile.py
index f7ab0c6f3..1f05b0707 100644
--- a/src/superclaude/cli/observe/sweepfile.py
+++ b/src/superclaude/cli/observe/sweepfile.py
@@ -196,8 +196,9 @@ def _text(value: object) -> str | None:
 def _epoch(value: object) -> float | None:
     if not isinstance(value, str):
         return None
+    text = value[:-1] + "+00:00" if value.endswith("Z") else value  # 3.10 rejects "Z"
     try:
-        when = datetime.fromisoformat(value)
+        when = datetime.fromisoformat(text)
     except ValueError:
         return None
     if when.tzinfo is None:
diff --git a/tests/observe/test_sweepfile.py b/tests/observe/test_sweepfile.py
index 8c135662d..11c679344 100644
--- a/tests/observe/test_sweepfile.py
+++ b/tests/observe/test_sweepfile.py
@@ -416,6 +416,25 @@ def test_facts_and_collected_end(tmp_path):
     )
 
 
+@pytest.mark.parametrize(
+    ("text", "expected"),
+    [
+        ("2026-12-03T12:00:05Z", END_EPOCH),
+        ("2026-12-03T12:00:05+00:00", END_EPOCH),
+        ("2026-12-03T14:00:05+02:00", END_EPOCH),
+        ("2026-12-03T12:00:05", END_EPOCH),  # no zone: read as UTC
+        ("not a time", None),
+        ("", None),
+        (None, None),
+    ],
+)
+def test_epoch_reads_the_sweep_time_forms_without_the_python_311_z_support(
+    text, expected
+):
+    # Python 3.10's fromisoformat rejects a trailing "Z"; the sweep writes "Z" (issue 706).
+    assert sweepfile._epoch(text) == expected
+
+
 def test_duplicate_note_text_matches_the_sweep():
     from superclaude.cli.sweep.classify import NOTE_DUPLICATE_DISPATCH
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T10.AC5 at=src/superclaude/cli/observe/sweepfile.py:200 anchor=collected_end equals the epoch of the ISO text chk=y,n,n,n family=iso-z-py310 fix=turn a trailing Z into +00:00 before fromisoformat first=A1 origin=new: on Python 3.10 (pyproject requires-python >=3.10) datetime.fromisoformat rejects a Z suffix, so collected_end is None for every real sweep file, which writes Z.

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
