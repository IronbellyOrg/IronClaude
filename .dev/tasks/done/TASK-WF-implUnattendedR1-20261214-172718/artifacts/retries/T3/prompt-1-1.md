e1e70ca62669126c0ddac1d1c5fa93f20396c45b
Review one task for spec compliance.

Task brief: ## Task 3: Add the write subcommand core: read the ledger, write the contract atomically

Depends on: Task 2

Extend `unattended_report.py`, its test file and the plugin copy. Requirements UI-06, UI-07, UI-09, UI-10, UI-30(b) to (e) and UI-27 (re-run of finished work). Read `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py` first (ledger regexes `_HEADER`, `_PLAN`, `_START`, `_VERDICT`, `_RULING`, `_RETRY`, `_HALT`, `_FINAL`, `_ARCH`, `_TASK_HEADING` at lines 42 to 68, and `_parse_ledger` at line 181) and the `ledger-grammar-block` examples in `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` (lines 92 to 100). Reuse the helper's compiled patterns by loading `archive_workspace.py` by file path with `importlib.util.spec_from_file_location` from the script's own folder (the precedent is `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `HELPER_PATH` defined at lines 40 to 44 and the load at line 178); do not copy the patterns. Where `_parse_ledger` accepts only managed ledgers, parse legacy ledgers line by line with the same patterns.

`write --report-dir <d> [--root <d>] [--ledger <f>] [--plan <f>] [--tasks-total <n>] --stop <code|none> [--reason ..] [--halt-reason ..] --command <line> [--mode <managed|legacy-file>] [--final-review <v>] [--archive <v>] [--question-file <f>] [--followups-json <f>] [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>]` writes `<report-dir>/return-contract.yaml` once, atomically (a temporary file in the same directory, then rename), and refuses to overwrite an existing contract. `write` refuses (exit 2, nothing written) when `--plan`, `--tasks-total`, `--mode`, `--final-review` or `--archive` is missing (the executor passes `n/a` for `--final-review` and `--archive` where none applies), except for a `--stop` of `E-NO-SOURCE`, `E-SOURCE-MISSING`, `E-LEGACY`, `E-NO-RULING` or `E-PLAN-NOT-REVIEWED` with `--reason waiver-conflict` when no `--ledger` is given; `--ledger` without `--plan` is always refused (F2; OD-3 and OD-4 item 5). For those pre-plan stops there is no plan and no task count (MF-1): the five options are omitted, the contract has `plan_sha256` null, `plan_path` null, `tasks_total` 0 and `tasks_complete` 0 and, in `implement:`, `mode`, `ledger_path`, `plan_review`, `halted_task` and `halt_reason` null, `stop_code` the code, `final_review` and `archive` `n/a`, `followups` empty (`notes_files: []`, `minor_count: 0`, `safety_scan: not-run`) and `unresolved: []`, with `report_path: null` and `artifacts: []` (OD-4 items 1, 2 and 5); its status and reason (the bare code) come from the Task 4 mapping, and no substitute source file is created. The helper creates the report directory when it does not exist, runs no git command and reads only the named files. The executor writes the optional input files into a private directory made with `mktemp -d` under `/tmp`, never into the report directory, the ledger directory or the package, because only the helper writes the report directory; the helper never executes any input. The top-level keys are `worker_contract_version: "1"`, `worker_status`, `command`, `report_path`, `artifacts`, `blocked_question` (a string when blocked, otherwise null, so all seven WC-4 keys are always present; OD-4 item 2) and `reason` (always written: a string carrying the STOP code when failed or blocked, null otherwise, so a succeeded or partial record also holds it; N4); every implement-specific fact sits in one `implement:` mapping with exactly the keys of the issue's UI-07 block (`mode`, `ledger_path`, `plan_path`, `plan_sha256`, `plan_review`, `tasks_total`, `tasks_complete`, `halted_task`, `halt_reason`, `stop_code`, `final_review`, `archive`, `followups`, `unresolved`, `staging: deferred`); `plan_path` and `mode` may be null before a plan is read (OD-4 item 2). The task facts: `tasks_total` is the number the executor passes (counted by the protocol's own enumeration in `SKILL.md` Wave 0 step 4, because the ledger lists only tasks that have records and `_TASK_HEADING` matches only `## Task N` or `T..` headings); `tasks_complete` is the number of tasks whose latest verdict line in the ledger is complete (not the number of complete lines); `halted_task` is the first task whose latest record is a halt or a blocked line. `plan_sha256` is the sha256 of the bytes of `--plan`, as the ledger pins it; it is not the 12-hex `spec=` value of the stoprule report, and the contract's `plan_review.spec12` keeps that other value. An absent `--ledger`, or a ledger with only a header, gives counts of 0 for `tasks_complete`; an empty or truncated ledger gives a `failed` contract with `E-LEDGER-CORRUPT` and counts of 0, and is never repaired. `report_path` is the ledger path (null when there is none). `artifacts` lists the product files in the ledger `files=` fields, each task notes file, `codegraph.md` and every `<report-dir>/nested/*/return-contract.yaml`, minus paths outside the checkout (the `--root` directory, defaulting to the working directory as in `check-dir`; MF-5) and minus the paths in `--exclude-json` (the executor lists there the paths `git check-ignore` reports, because the helper runs no git command). Every string is written as a double-quoted YAML scalar (escaped newlines and colons; the question text capped at 4000 characters), so no executor text can add a key. The contract holds paths, counts, codes and the command line only, no environment value.

Acceptance criteria:
T3.AC1: Tests on managed and legacy ledger fixtures show correct `tasks_complete` and `halted_task`, and `tasks_total` equal to the number passed, for a halt at the third of 14 tasks, for a header-only ledger and for no ledger; and that the compiled patterns used are the same objects as those in `archive_workspace.py`.
T3.AC2: A test parses every example line of the `ledger-grammar-block` sections of `refs/ledger.md` with the helper's patterns, so a drift between the grammar examples and the patterns fails.
T3.AC3: A test checks the written file parses as YAML, has the `implement:` keys exactly (for a contract that is not a `--plan-only` preflight; Task 5 adds its own keys, MF-8), `staging: deferred`, no environment variable value, and that a question text containing newlines, `key: value` lines and quotes yields no extra key and round-trips as one string.
T3.AC4: Tests prove atomicity (a failed rename leaves no partial `return-contract.yaml` and no temporary file) and that a second `write` into the same directory is refused with a non-zero exit and leaves the first file byte-identical.
T3.AC5: (MF-5) A `write` test from a linked-worktree layout (a `.git` file) with `--root` given drops an `artifacts` path outside that root and keeps one inside it.
T3.AC6: (F2, OD-4) Tests: a forgotten `--plan` on a normal stop (for example `--stop E-HALT-QA`) is refused with exit 2 and writes nothing, and so is each of `--tasks-total`, `--mode`, `--final-review` and `--archive` missing; `--ledger` without `--plan` is refused even for a pre-plan code; each of the five pre-plan stops without those options and without `--ledger` writes a contract with `blocked_question` present (null unless the stop is `E-NO-RULING`), `report_path: null` and `artifacts: []`.
T3.AC7: (N4) A test writes a succeeded and a partial fixture and checks that each has all seven WC-4 keys (`reason` null) and passes the sweep's `contract_problems` check, imported as described in the Task 4 fixture criterion (N5).
T3.AC8: A test proves `write` leaves the ledger bytes unchanged and creates no file other than the contract and the report directory itself.
T3.AC9: A test proves a truncated last ledger line gives `E-LEDGER-CORRUPT` and the ledger is not repaired.
T3.AC10: The plugin copy of the script is byte-identical to the source script.
Global constraints: - Python and tests run through uv only: `uv run pytest ...`, `uv run --no-project python "<skill base>/scripts/unattended_report.py" <subcommand>`. No `python -m`, no bare `pip`.
- Edit `src/superclaude/` (source of truth). The `.claude/` copies come only from `make sync-dev`; nothing under `.claude/` is ever staged, and `git add -f` is never used.
- Mirror rule (the existing tests compare source and plugin copies byte for byte at every task, for example `tests/skills/test_implement_commit_option.py` lines 136 to 138 and `tests/skills/test_implement_saved_prompt_rule.py` lines 91 to 93): every task that creates or edits a file that has a counterpart under `plugins/superclaude/` copies that file to the same relative path under `plugins/superclaude/` in the same task. The files are `commands/implement.md`, `skills/sc-implement-protocol/SKILL.md`, `skills/sc-implement-protocol/refs/unattended.md`, `skills/sc-implement-protocol/scripts/unattended_report.py` and `skills/sc-recommend/refs/HOW-WE-WORK.md`. `WORKER-CONTRACT.md` has no plugin copy.
- The mode never commits, pushes, merges, opens a pull request, writes to GitHub, stages anything, writes a `Ruling:` line, clears an archive marker or calls Orca. The session that builds this plan also commits nothing and pushes nothing; the coordinator does every commit, push and pull request and stages `.dev/tasks`.
- Text added to installed primitives (the `## Unattended mode` section, `SKILL.md`, `refs/unattended.md`, `WORKER-CONTRACT.md`) names other primitives only by installed paths (`~/.claude/...`), never a `src/superclaude/` path, and names no Orca command (`orca worktree`, `orca terminal`, `orca agent`, `orca orchestration`). It contains no `AskUserQuestion`, `STOP AND WAIT` or `[yes / no]`, no line pointer (MF-7: `SKILL.md`, `qa.md`, `ledger.md`, `retry.md` or `managed-workspace.md` followed by `:NN`), and no git or gh write verb phrase (write "stage nothing" and "the coordinator stages").
- Budget and classification rules found in the existing tests: `SKILL.md` stays at or under 230 lines (`SKILL_LINE_CAP`, today 221 lines), so all detail of the unattended run lives in the new on-demand reference `refs/unattended.md` and `SKILL.md` grows by at most 9 lines; no line of `SKILL.md`, `refs/ledger.md`, `refs/managed-workspace.md`, `refs/qa.md` or `refs/retry.md` that this plan adds contains the words `halt`, `halted`, `halting`, `E-HALT-QA`, `E-ARCHIVE-BLOCKED` or `Ruling` (`tests/skills/test_implement_severity_static.py`, `_SITE` at line 296, requires every such line to have a classification entry); `refs/qa.md`, `refs/ledger.md` and `refs/managed-workspace.md` are not edited; `refs/unattended.md` does not mention `/sc:git` or `sc:git-protocol` (`tests/skills/test_implement_commit_rules.py` lines 216 to 253).
- Attended behaviour stays byte-identical: add paragraphs, clauses and one reference file, do not reword existing lines. Three audited lines stay byte-identical: the `SKILL.md` Q2 paragraph line that starts "Untracked files in the touched set are part of the review package", line 3 of `refs/ledger.md`, and line 36 of `refs/managed-workspace.md`; `tests/skills/test_worker_contract.py` keys its write-verb audit (`deferred:P4` entries) on their exact text.
- Out of scope, do not touch: `src/superclaude/commands/spec-panel-stoprule.md` and `stoprule.py` (issue 734 owns the stoprule unattended mode), the launch-level guard, `src/superclaude/cli/issue_watch/` (including `implement_level_none`), the pipeline worker brief, the retry ladder, severity model, ledger grammar, `archive_workspace.py` and `RETRY_BUDGET`, `/sc:workflow --handoff implement` behaviour, and the documents that still say implement has no unattended mode (`docs/designs/*`, `docs/architecture/*`).
- Verified facts that differ from the issue text: the verifier `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` exists in source and in `plugins/superclaude/`; `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is `True` now (the issue says `False`), so no text added by this plan may claim governed launches are blocked; `UNATTENDED_EXPECT` has 23 entries today.
- Plan decisions taken as defaults and listed for the owner's confirmation in the review report, not as questions to the builder: the resume `Command:` line of a relayed or written Ruling carries `--unattended` (Task 9); the `gate` output keys, check order and the mapping of `E-COMMIT-PRECONDITION` and `E-COMMIT-REFUSED` to `failed` stated in Tasks 2 and 4, the `--exclude-json` input (Task 3) and the helper-only stop token `index-locked` (Task 4) (OD-2).
- Confirmed by the owner on 2026-12-14 (OD-1, OD-2): the owner's decision of 2026-11-23 on issue 733 (a review-panel report with verdict PASS and no blocker replaces a person's plan approval; at most 3 reviews, then the owner decides; the owner's approval authorizes `--unattended` on `/sc:implement` briefs) stands (OD-1; Task 9); the gate runs `stoprule.py check --report <report>` without `--spec` and binds the report to the plan by the helper's own hash test (OD-2; Task 2). The owner also confirmed on 2026-12-14 that a waiver of the review-panel gate exists and that the flag `--waive-plan-review` ships as written in this plan (OD-3; C-1); the waiver text is carried by Tasks 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 and 11 (N6).
- Owner-confirmation list for the debate verdict on pre-plan refusals (OD-4, items 1 to 7, ONE package; the owner ordered the winning verdict used as written, so `--force` gives `blocked`, and on 2026-12-14 confirmed it with "keep the debate's narrower YES"; C-1): the plan departs from `source.md`, which is not edited, in four places: the freeze exemption of `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY` (Task 9), `plan_path` and `mode` allowing null before a plan is read, with a null `plan_sha256` and `tasks_total` 0 (UI-07; Tasks 3, 4 and 7), the fixed `--force` question (it departs from UI-10; Task 4), and the refusal of an inline prompt under `--unattended`, which moved from `parse` (the issue acceptance item at `source.md` line 173 said `parse` refuses it) to the clause that `refs/unattended.md` substitutes for the inline-prompt bullet of Wave 0 step 3 (Tasks 1, 4, 7 and 11; N1). Stated limits (OD-4 items 4 and 7): a missing, duplicate or unusable report directory, the flags `--report-dir`, `--plan-review`, `--plan-only` or `--waive-plan-review` without `--unattended`, and a line the scanner cannot finish stay chat-only, so the sweep still sees a silent worker for them and the record does not remove that problem everywhere; the sweep (`src/superclaude/cli/sweep/classify.py`, lines 184 to 190 and 533 to 539) still marks the new `failed` and `blocked` rows as frozen. The coordinator files a follow-up issue for the sweep gap before the pull request merges; the plan builder files nothing, edits no sweep file and writes to GitHub nowhere; there is no Task 9b.
- The issue's live check (a real worker run in a throwaway repository, recorded in the pull request) needs a model run and a coordinator brief. It is not a task of this plan and is run by the coordinator or owner after the build. Until it runs, the model-run acceptance lines (tasks in source order without batches, no review started on a halted plan, `E-NO-AC` before any `start` line) are proved only by text pins and helper fixtures.
Start sha: e1e70ca62669126c0ddac1d1c5fa93f20396c45b
Diff against the start snapshot: diff --git aa/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index d82606e2f..c73e1bb26 100644
--- aa/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -26,10 +26,19 @@ Subcommands (stdout and exit codes):
       Exit 0 when ``ok`` is true, else 2. The output holds counts, codes and the
       report path only, never finding text. See ``gate`` for the closed list of
       reasons. ``--stoprule-script`` overrides the verifier lookup (tests only).
+  write --report-dir <d> --stop <code|none> --command <line> [--root <d>] [--ledger <f>]
+        [--plan <f>] [--tasks-total <n>] [--mode <m>] [--final-review <v>] [--archive <v>]
+        [--reason <r>] [--halt-reason <r>] [--question-file <f>] [--followups-json <f>]
+        [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>]
+      Read the ledger, derive the facts and the worker status from it, and write
+      ``<report-dir>/return-contract.yaml`` once, atomically. Prints one JSON object
+      (``contract``, ``worker_status``, ``reason``, ``tasks_total``, ``tasks_complete``)
+      and exits 0, or prints the refusal on stderr, writes nothing and exits 2.
 
 The only program this script runs is the stoprule verifier (``gate``), as a fixed
 argument list with no shell. It reads no environment value except the home
-directory used to find that verifier, and it writes nothing.
+directory used to find that verifier. Its only write is the one contract file of
+``write`` (and the report directory that holds it).
 """
 
 from __future__ import annotations
@@ -37,6 +46,7 @@ from __future__ import annotations
 import argparse
 import copy
 import hashlib
+import importlib.util
 import json
 import os
 import re
@@ -421,6 +431,476 @@ def gate(report, plan, stoprule_script=None, waive=False, home=None, cwd=None) -
     return _result(True, "ok", "ok", **seen)
 
 
+# --- write -----------------------------------------------------------------------
+CONTRACT_FILE = "return-contract.yaml"
+QUESTION_CAP = 4000  # characters of blocked_question
+INPUT_CAP = 1 << 20  # bytes of any input file
+MODES = ("managed", "legacy-file")
+FINAL_VALUES = ("pass", "issues", "skipped", "not-run", "n/a")
+ARCHIVE_VALUES = ("archived", "already-archived", "blocked", "n/a")
+SAFETY_VALUES = ("clean", "hit", "unavailable", "not-run")
+FAIL_REVIEW = ("fail-review-1", "fail-review-2", "fail-review-3")
+# Stops that happen before any plan is read: no plan, no task count, no ledger.
+PRE_PLAN_STOPS = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-NO-RULING")
+BLOCKED_STOPS = ("E-HALT-QA", "E-NO-RULING", "index-locked")
+FAILED_STOPS = (
+    "E-ARCHIVE-MARKER", "E-RESUME-NEEDED", "E-NO-SOURCE", "E-SOURCE-MISSING",
+    "E-NO-TASKS", "E-NO-AC", "E-LEGACY", "E-LEDGER-CORRUPT", "E-LEDGER-PATH",
+    "E-MANAGED-INVALID", "E-MANAGED-CONFLICT", "E-MANAGED-REVIEW-FAIL",
+    "E-PLAN-CHANGED", "E-COMMIT-PRECONDITION", "E-COMMIT-REFUSED",
+)  # fmt: skip
+NO_RULING_QUESTION = (
+    "The brief passed --force. /sc:implement never continues past a non-compliant "
+    "verdict because of a flag, so the run did not start. Remove --force from the "
+    "Command: line. Next: fix"
+)
+WAIVED_LINE = "plan review waived by the brief (--waive-plan-review)"
+HELPER_PATH = Path(__file__).resolve().parent / "archive_workspace.py"
+_ARCHIVE_HELPER = None
+
+
+class Refuse(Exception):
+    """An input the writer will not use. Nothing has been written."""
+
+
+class LedgerCorrupt(Exception):
+    """The ledger is empty, cut short or not in the ledger grammar."""
+
+
+def archive_helper():
+    """The sibling archive_workspace.py, loaded by file path (its compiled ledger
+    patterns are reused, not copied). Bytecode is not written next to it."""
+    global _ARCHIVE_HELPER
+    if _ARCHIVE_HELPER is None:
+        keep = sys.dont_write_bytecode
+        sys.dont_write_bytecode = True
+        try:
+            spec = importlib.util.spec_from_file_location(
+                "archive_workspace_helper", HELPER_PATH
+            )
+            mod = importlib.util.module_from_spec(spec)
+            spec.loader.exec_module(mod)
+        except Exception as exc:  # fail closed on any load problem
+            raise Refuse(f"cannot load {HELPER_PATH.name}: {type(exc).__name__}")
+        finally:
+            sys.dont_write_bytecode = keep
+        _ARCHIVE_HELPER = mod
+    return _ARCHIVE_HELPER
+
+
+def ledger_patterns():
+    """(kind, compiled pattern) in the order archive_workspace._parse_ledger tries them."""
+    aw = archive_helper()
+    return (
+        ("header", aw._HEADER),
+        ("plan", aw._PLAN),
+        ("start", aw._START),
+        ("verdict", aw._VERDICT),
+        ("ruling", aw._RULING),
+        ("retry", aw._RETRY),
+        ("halt", aw._HALT),
+        ("final", aw._FINAL),
+        ("archive", aw._ARCH),
+    )
+
+
+def read_ledger(path):
+    """[(kind, match)] for every line. Legacy and managed ledgers share one grammar,
+    so one line-by-line loop serves both. Raises LedgerCorrupt; never repairs."""
+    patterns = ledger_patterns()
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except (OSError, UnicodeDecodeError):
+        raise LedgerCorrupt("the ledger cannot be read as UTF-8 text")
+    if not text.endswith("\n"):
+        raise LedgerCorrupt("the ledger is empty or its last line is cut")
+    records = []
+    for i, line in enumerate(text.split("\n")[:-1]):
+        for kind, rx in patterns:
+            m = rx.match(line)
+            if m:
+                break
+        else:
+            raise LedgerCorrupt(f"unparseable ledger line {i + 1}")
+        if (i == 0) != (kind == "header"):
+            raise LedgerCorrupt("the header must be line 1 only")
+        records.append((kind, m))
+    return records
+
+
+def ledger_facts(records) -> dict:
+    """What the ledger itself says. ``complete`` counts tasks whose LATEST verdict line
+    is complete; ``halted`` is the first task whose latest record is a halt or a blocked
+    verdict; ``ruled`` are tasks whose complete line keeps a non-compliant verdict (the
+    post-ruling complete line, ledger.md)."""
+    order: list[str] = []
+    tasks: dict[str, list] = {}
+    files: list[str] = []
+    for kind, m in records:
+        if kind in ("start", "verdict", "ruling", "retry", "halt"):
+            tid = m.group(1)
+            if tid not in tasks:
+                order.append(tid)
+                tasks[tid] = []
+            tasks[tid].append((kind, m))
+        if kind == "verdict":
+            files += [f for f in m.group(6).split(",") if f]
+    complete, ruled, halted, halt_reason = [], [], None, None
+    for tid in order:
+        verdicts = [m for k, m in tasks[tid] if k == "verdict"]
+        if verdicts and verdicts[-1].group(2) == "complete":
+            complete.append(tid)
+            if verdicts[-1].group(3) != "compliant":
+                ruled.append(tid)
+        kind, m = tasks[tid][-1]
+        if halted is None and (
+            kind == "halt" or (kind == "verdict" and m.group(2) == "blocked")
+        ):
+            halted = tid
+            halt_reason = m.group(3) if kind == "halt" else None
+    first_open = next((t for t in order if t not in complete), None)
+    return {
+        "tasks": order,
+        "complete": complete,
+        "ruled": ruled,
+        "halted": halted,
+        "halt_reason": halt_reason,
+        "first_open": first_open,
+        "files": files,
+    }
+
+
+NO_FACTS = ledger_facts([])  # the facts of no ledger, and of a corrupt one
+
+
+def stop_status(stop, reason, final_review):
+    """failed or blocked for a stop code, None for a code the helper does not know.
+    Closed over the STOP table of SKILL.md plus E-PLAN-NOT-REVIEWED and the helper-only
+    token index-locked."""
+    if stop in BLOCKED_STOPS:
+        return "blocked"
+    if stop == "E-ARCHIVE-BLOCKED":  # blocked after a FINAL that found issues
+        return "blocked" if final_review == "issues" else "failed"
+    if stop == "E-PLAN-NOT-REVIEWED":  # blocked only for a panel FAIL
+        return "blocked" if reason in FAIL_REVIEW else "failed"
+    return "failed" if stop in FAILED_STOPS else None
+
+
+def read_input(path, what) -> str:
+    p = Path(path)
+    try:
+        if not p.is_file() or p.stat().st_size > INPUT_CAP:
+            raise Refuse(f"{what} is not a readable file of at most 1 MiB")
+        return p.read_bytes().decode("utf-8")  # bytes: text mode would fold CRLF
+    except (OSError, UnicodeDecodeError):
+        raise Refuse(f"{what} cannot be read as UTF-8 text")
+
+
+def read_json(path, what):
+    try:
+        return json.loads(read_input(path, what))
+    except (ValueError, RecursionError):
+        raise Refuse(f"{what} is not valid JSON")
+
+
+def _is_int(v) -> bool:
+    return isinstance(v, int) and not isinstance(v, bool)
+
+
+def _str_list(v) -> bool:
+    return isinstance(v, list) and all(isinstance(x, str) for x in v)
+
+
+def clean_followups(data) -> dict:
+    data = {} if data is None else data
+    if not isinstance(data, dict) or set(data) - {"notes_files", "minor_count", "safety_scan"}:
+        raise Refuse("--followups-json must be an object with notes_files, minor_count, safety_scan")
+    out = {
+        "notes_files": data.get("notes_files", []),
+        "minor_count": data.get("minor_count", 0),
+        "safety_scan": data.get("safety_scan", "not-run"),
+    }
+    if not _str_list(out["notes_files"]) or not _is_int(out["minor_count"]):
+        raise Refuse("--followups-json has a wrongly typed field")
+    if out["minor_count"] < 0 or out["safety_scan"] not in SAFETY_VALUES:
+        raise Refuse("--followups-json has an out-of-range field")
+    return out
+
+
+def clean_plan_review(data):
+    if data is None:
+        return None
+    keys = ("report", "review", "verdict", "spec12", "check_exit", "waived")
+    if not isinstance(data, dict) or set(data) - set(keys):
+        raise Refuse("--plan-review-json must be an object of the plan_review keys")
+    ok = {
+        "report": lambda v: v is None or isinstance(v, str),
+        "review": lambda v: v is None or (_is_int(v) and 1 <= v <= REVIEW_CAP),
+        "verdict": lambda v: v in (None, "PASS", "FAIL"),
+        "spec12": lambda v: v is None or (isinstance(v, str) and re.fullmatch(r"[0-9a-f]{12}", v)),
+        "check_exit": lambda v: v is None or _is_int(v),
+        "waived": lambda v: isinstance(v, bool),
+    }
+    if not all(ok[k](data[k]) for k in data):
+        raise Refuse("--plan-review-json has a wrongly typed field")
+    if data.get("waived") is True:  # a waived run has no report to cite
+        return {"waived": True, "report": None, "spec12": None, "review": None}
+    return {k: data[k] for k in keys if k in data}
+
+
+def _under(path: str, base: str):
+    """The path relative to base when it lies inside base, else None."""
+    rel = os.path.relpath(path, base)
+    return None if rel == ".." or rel.startswith(".." + os.sep) else rel
+
+
+def root_relative(raw, base, root):
+    """The path as a posix path relative to the checkout root, or None when it is
+    empty or outside the root (by its name or by where its links lead)."""
+    if not raw:
+        return None
+    path = os.path.normpath(raw if os.path.isabs(raw) else os.path.join(base, raw))
+    root_abs = os.path.abspath(root)
+    root_real = os.path.realpath(root_abs)
+    rel = _under(path, root_abs)
+    if rel is None:
+        rel = _under(path, root_real)
+    if rel is None or rel == "." or _under(os.path.realpath(path), root_real) is None:
+        return None
+    return Path(rel).as_posix()
+
+
+def collect_artifacts(root, report_dir, ledger, mode, facts, exclude) -> list:
+    """Product files of the ledger, each task notes file, codegraph.md and the nested
+    contracts, minus paths outside the checkout and minus ``exclude``."""
+    # (path, folder a relative path is relative to, must exist): the ledger's files= are
+    # repo-relative; the others come from the command line, so the working directory.
+    found = [(f, root, False) for f in facts["files"]]
+    others = []
+    if ledger is not None:
+        base = Path(ledger).parent
+        run = base / "artifacts" if mode == "managed" else base
+        others += [run / "retries" / f"T{t}" / "notes.md" for t in facts["tasks"]]
+        others.append(run / "codegraph.md")
+    others += sorted(Path(report_dir).glob(f"nested/*/{CONTRACT_FILE}"))
+    found += [(str(p), ".", True) for p in others]
+    skip = {root_relative(x, root, root) for x in exclude}
+    out: list[str] = []
+    for raw, where, must_exist in found:
+        if must_exist and not Path(raw).is_file():
+            continue  # a notes file or codegraph.md that was never written
+        rel = root_relative(raw, where, root)
+        if rel is not None and rel not in skip and rel not in out:
+            out.append(rel)
+    return out
+
+
+def build_contract(a) -> dict:
+    """The whole contract as a dict, or Refuse. Reads files; writes nothing."""
+    stop, reason = a.stop, a.reason
+    if not re.fullmatch(r"none|[A-Za-z][A-Za-z0-9-]*", stop):
+        raise Refuse("--stop must be a stop code or none")
+    if reason is not None and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9,._-]{0,199}", reason):
+        raise Refuse("--reason must be one short token")
+    if a.halt_reason is not None and not re.fullmatch(r"[a-z][a-z-]*", a.halt_reason):
+        raise Refuse("--halt-reason must be a halt reason token")
+    if a.ledger and not a.plan:
+        raise Refuse("--ledger needs --plan")
+    pre = stop in PRE_PLAN_STOPS or (
+        stop == "E-PLAN-NOT-REVIEWED" and reason == "waiver-conflict"
+    )
+    preplan = pre and not a.plan  # no plan, no task count: the five options are omitted
+    required = {
+        "--plan": a.plan, "--tasks-total": a.tasks_total, "--mode": a.mode,
+        "--final-review": a.final_review, "--archive": a.archive,
+    }  # fmt: skip
+    missing = [k for k, v in required.items() if v is None]
+    if missing and not preplan:
+        raise Refuse("missing " + ", ".join(missing))
+    if not preplan and a.tasks_total < 0:
+        raise Refuse("--tasks-total must be 0 or more")
+    followups = clean_followups(
+        read_json(a.followups_json, "--followups-json") if a.followups_json and not preplan else None
+    )
+    unresolved = [] if preplan or not a.unresolved_json else read_json(a.unresolved_json, "--unresolved-json")
+    if not _str_list(unresolved) or not all(unresolved):
+        raise Refuse("--unresolved-json must be a list of non-empty strings")
+    review = clean_plan_review(
+        read_json(a.plan_review_json, "--plan-review-json") if a.plan_review_json and not preplan else None
+    )
+    exclude = [] if not a.exclude_json else read_json(a.exclude_json, "--exclude-json")
+    if not _str_list(exclude):
+        raise Refuse("--exclude-json must be a list of paths")
+
+    ledger = a.ledger if a.ledger and Path(a.ledger).is_file() else None
+    facts, corrupt = NO_FACTS, False
+    if ledger is not None:
+        try:
+            facts = ledger_facts(read_ledger(ledger))
+        except LedgerCorrupt:
+            corrupt = True
+    if corrupt:  # the ledger is the proof, so it overrides what the executor passed
+        stop, reason = "E-LEDGER-CORRUPT", None
+    total = 0 if preplan else a.tasks_total
+    done = len(facts["complete"])
+    if stop == "none":
+        if total > 0 and done == total:
+            status = "succeeded"
+        elif facts["halted"] is not None:
+            status, stop = "blocked", "E-HALT-QA"  # the ledger says halted: that is the stop
+        else:
+            raise Refuse("--stop none needs every task complete or a halt or blocked last record")
+    else:
+        status = stop_status(stop, reason, a.final_review)
+        if status is None:
+            raise Refuse(f"unknown stop code {stop}")
+    waived = bool(review and review.get("waived"))
+    if status == "succeeded":
+        derived = [f"task T{t} completed under an earlier Ruling line" for t in facts["ruled"]]
+        derived += ["final review found issues"] if a.final_review == "issues" else []
+        derived += ["safety scan found a hit in a notes file"] if followups["safety_scan"] == "hit" else []
+        derived += [WAIVED_LINE] if waived else []
+        unresolved = derived + unresolved
+        status = "partial" if unresolved else "succeeded"
+
+    question = None
+    if status == "blocked":
+        if a.question_file:
+            question = read_input(a.question_file, "--question-file")[:QUESTION_CAP]
+        elif stop == "E-NO-RULING":
+            question = NO_RULING_QUESTION
+        if not question or not question.strip():
+            raise Refuse("a blocked result needs a non-empty --question-file")
+    halted, halt_reason = facts["halted"], a.halt_reason
+    if halt_reason is None and stop in ("E-HALT-QA", "none"):
+        halt_reason = facts["halt_reason"]
+    if halt_reason == "operator-review-not-run":
+        halted = facts["first_open"]
+    return {
+        "worker_contract_version": "1",
+        "worker_status": status,
+        "command": a.command,
+        "report_path": None if preplan else ledger,
+        "artifacts": [] if preplan else collect_artifacts(
+            a.root or ".", a.report_dir, ledger, a.mode, facts, exclude
+        ),
+        "blocked_question": question,
+        "reason": f"{stop}" + (f" reason={reason}" if reason else "")
+        if status in ("failed", "blocked")
+        else None,
+        "implement": {
+            "mode": None if preplan else a.mode,
+            "ledger_path": None if preplan else ledger,
+            "plan_path": None if preplan else a.plan,
+            "plan_sha256": None if preplan else plan_sha256(a.plan),
+            "plan_review": review,
+            "tasks_total": total,
+            "tasks_complete": done,
+            "halted_task": None if halted is None else f"T{halted}",
+            "halt_reason": halt_reason,
+            "stop_code": None if stop == "none" else stop,
+            "final_review": "n/a" if preplan else a.final_review,
+            "archive": "n/a" if preplan else a.archive,
+            "followups": followups,
+            "unresolved": unresolved,
+            "staging": "deferred",
+        },
+    }
+
+
+def plan_sha256(plan):
+    """The SHA-256 of the plan's bytes, as the managed ledger pins it (not the 12-hex
+    ``spec=`` value of the stoprule report); None when the plan cannot be read."""
+    try:
+        return hashlib.sha256(Path(plan).read_bytes()).hexdigest()
+    except OSError:
+        return None
+
+
+def quote(s: str) -> str:
+    """A double-quoted YAML scalar. Control characters, line separators and anything the
+    YAML reader rejects are escaped, so no executor text can add a line or a key."""
+    out = []
+    for ch in s:
+        o = ord(ch)
+        if ch in '"\\':
+            out.append("\\" + ch)
+        elif ch in "\n\r\t":
+            out.append({"\n": "\\n", "\r": "\\r", "\t": "\\t"}[ch])
+        elif o < 0x20 or 0x7F <= o <= 0x9F:
+            out.append(f"\\x{o:02x}")
+        elif o in (0x2028, 0x2029, 0xFEFF, 0xFFFE, 0xFFFF) or 0xD800 <= o <= 0xDFFF:
+            out.append(f"\\u{o:04x}")
+        else:
+            out.append(ch)
+    return '"' + "".join(out) + '"'
+
+
+def _scalar(v) -> str:
+    if v is None:
+        return "null"
+    if isinstance(v, bool):
+        return "true" if v else "false"
+    return str(v) if isinstance(v, int) else quote(v)
+
+
+def dump(mapping: dict, indent: int = 0) -> list[str]:
+    """Block YAML for a mapping of scalars, lists of strings and nested mappings."""
+    pad, lines = " " * indent, []
+    for key, val in mapping.items():
+        if isinstance(val, dict) and val:
+            lines += [f"{pad}{key}:"] + dump(val, indent + 2)
+        elif isinstance(val, list) and val:
+            lines += [f"{pad}{key}:"] + [f"{pad}  - {_scalar(x)}" for x in val]
+        elif isinstance(val, (dict, list)):
+            lines.append(f"{pad}{key}: {'{}' if isinstance(val, dict) else '[]'}")
+        else:
+            lines.append(f"{pad}{key}: {_scalar(val)}")
+    return lines
+
+
+def write_contract(a) -> dict:
+    """Write <report-dir>/return-contract.yaml once and atomically, or raise Refuse
+    with nothing written. The ledger and every other file are only read."""
+    if not a.report_dir.strip():
+        raise Refuse("--report-dir is empty")
+    final = Path(a.report_dir) / CONTRACT_FILE
+    if os.path.lexists(final):
+        raise Refuse(f"{CONTRACT_FILE} already exists in the report directory")
+    contract = build_contract(a)
+    text = "\n".join(dump(contract)) + "\n"
+    try:
+        os.makedirs(a.report_dir, exist_ok=True)
+    except OSError as exc:
+        raise Refuse(f"cannot create the report directory: {exc.strerror}")
+    tmp = final.with_name(f".{CONTRACT_FILE}.{os.getpid()}.tmp")
+    try:
+        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
+        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
+            fh.write(text)
+            fh.flush()
+            os.fsync(fh.fileno())
+        # shortcut: check-then-rename, two writers racing into one directory could
+        # overwrite; one Task per directory and check-dir make that a misuse.
+        if os.path.lexists(final):
+            raise Refuse(f"{CONTRACT_FILE} already exists in the report directory")
+        os.replace(tmp, final)
+    except OSError as exc:
+        raise Refuse(f"cannot write the contract: {exc.strerror}")
+    finally:
+        try:
+            os.unlink(tmp)
+        except OSError:
+            pass  # renamed away, or never created
+    return {
+        "contract": str(final),
+        "worker_status": contract["worker_status"],
+        "reason": contract["reason"],
+        "tasks_total": contract["implement"]["tasks_total"],
+        "tasks_complete": contract["implement"]["tasks_complete"],
+    }
+
+
 # --- command line ----------------------------------------------------------------
 def build_parser() -> argparse.ArgumentParser:
     ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
@@ -438,6 +918,21 @@ def build_parser() -> argparse.ArgumentParser:
     g.add_argument("--plan", required=True)
     g.add_argument("--stoprule-script", help="verifier to run (tests only)")
     g.add_argument("--waive-plan-review", action="store_true")
+    w = sub.add_parser("write", help="write <report-dir>/return-contract.yaml once")
+    w.add_argument("--report-dir", required=True)
+    w.add_argument("--stop", required=True, help="a stop code, or none")
+    w.add_argument("--command", required=True, help="the exact command line")
+    w.add_argument("--root", default=None, help="checkout root (default: cwd)")
+    w.add_argument("--ledger")
+    w.add_argument("--plan")
+    w.add_argument("--tasks-total", type=int)
+    w.add_argument("--mode", choices=MODES)
+    w.add_argument("--final-review", choices=FINAL_VALUES)
+    w.add_argument("--archive", choices=ARCHIVE_VALUES)
+    w.add_argument("--reason")
+    w.add_argument("--halt-reason")
+    for name in ("question", "followups", "unresolved", "plan-review", "exclude"):
+        w.add_argument(f"--{name}-{'file' if name == 'question' else 'json'}")
     return ap
 
 
@@ -451,6 +946,14 @@ def main(argv=None) -> int:
         out = gate(a.report, a.plan, a.stoprule_script, a.waive_plan_review)
         print(json.dumps(out))
         return 0 if out["ok"] else 2
+    if a.cmd == "write":
+        try:
+            summary = write_contract(a)
+        except Refuse as exc:
+            print(f"write refused: {exc}", file=sys.stderr)
+            return 2
+        print(json.dumps(summary))
+        return 0
     reason = check_dir(a.report_dir, a.root, a.ledger_dir, a.package, a.source)
     if reason is None:
         print("OK")

diff --git aa/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
index d82606e2f..c73e1bb26 100644
--- aa/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
+++ b/plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py
@@ -26,10 +26,19 @@ Subcommands (stdout and exit codes):
       Exit 0 when ``ok`` is true, else 2. The output holds counts, codes and the
       report path only, never finding text. See ``gate`` for the closed list of
       reasons. ``--stoprule-script`` overrides the verifier lookup (tests only).
+  write --report-dir <d> --stop <code|none> --command <line> [--root <d>] [--ledger <f>]
+        [--plan <f>] [--tasks-total <n>] [--mode <m>] [--final-review <v>] [--archive <v>]
+        [--reason <r>] [--halt-reason <r>] [--question-file <f>] [--followups-json <f>]
+        [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>]
+      Read the ledger, derive the facts and the worker status from it, and write
+      ``<report-dir>/return-contract.yaml`` once, atomically. Prints one JSON object
+      (``contract``, ``worker_status``, ``reason``, ``tasks_total``, ``tasks_complete``)
+      and exits 0, or prints the refusal on stderr, writes nothing and exits 2.
 
 The only program this script runs is the stoprule verifier (``gate``), as a fixed
 argument list with no shell. It reads no environment value except the home
-directory used to find that verifier, and it writes nothing.
+directory used to find that verifier. Its only write is the one contract file of
+``write`` (and the report directory that holds it).
 """
 
 from __future__ import annotations
@@ -37,6 +46,7 @@ from __future__ import annotations
 import argparse
 import copy
 import hashlib
+import importlib.util
 import json
 import os
 import re
@@ -421,6 +431,476 @@ def gate(report, plan, stoprule_script=None, waive=False, home=None, cwd=None) -
     return _result(True, "ok", "ok", **seen)
 
 
+# --- write -----------------------------------------------------------------------
+CONTRACT_FILE = "return-contract.yaml"
+QUESTION_CAP = 4000  # characters of blocked_question
+INPUT_CAP = 1 << 20  # bytes of any input file
+MODES = ("managed", "legacy-file")
+FINAL_VALUES = ("pass", "issues", "skipped", "not-run", "n/a")
+ARCHIVE_VALUES = ("archived", "already-archived", "blocked", "n/a")
+SAFETY_VALUES = ("clean", "hit", "unavailable", "not-run")
+FAIL_REVIEW = ("fail-review-1", "fail-review-2", "fail-review-3")
+# Stops that happen before any plan is read: no plan, no task count, no ledger.
+PRE_PLAN_STOPS = ("E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-NO-RULING")
+BLOCKED_STOPS = ("E-HALT-QA", "E-NO-RULING", "index-locked")
+FAILED_STOPS = (
+    "E-ARCHIVE-MARKER", "E-RESUME-NEEDED", "E-NO-SOURCE", "E-SOURCE-MISSING",
+    "E-NO-TASKS", "E-NO-AC", "E-LEGACY", "E-LEDGER-CORRUPT", "E-LEDGER-PATH",
+    "E-MANAGED-INVALID", "E-MANAGED-CONFLICT", "E-MANAGED-REVIEW-FAIL",
+    "E-PLAN-CHANGED", "E-COMMIT-PRECONDITION", "E-COMMIT-REFUSED",
+)  # fmt: skip
+NO_RULING_QUESTION = (
+    "The brief passed --force. /sc:implement never continues past a non-compliant "
+    "verdict because of a flag, so the run did not start. Remove --force from the "
+    "Command: line. Next: fix"
+)
+WAIVED_LINE = "plan review waived by the brief (--waive-plan-review)"
+HELPER_PATH = Path(__file__).resolve().parent / "archive_workspace.py"
+_ARCHIVE_HELPER = None
+
+
+class Refuse(Exception):
+    """An input the writer will not use. Nothing has been written."""
+
+
+class LedgerCorrupt(Exception):
+    """The ledger is empty, cut short or not in the ledger grammar."""
+
+
+def archive_helper():
+    """The sibling archive_workspace.py, loaded by file path (its compiled ledger
+    patterns are reused, not copied). Bytecode is not written next to it."""
+    global _ARCHIVE_HELPER
+    if _ARCHIVE_HELPER is None:
+        keep = sys.dont_write_bytecode
+        sys.dont_write_bytecode = True
+        try:
+            spec = importlib.util.spec_from_file_location(
+                "archive_workspace_helper", HELPER_PATH
+            )
+            mod = importlib.util.module_from_spec(spec)
+            spec.loader.exec_module(mod)
+        except Exception as exc:  # fail closed on any load problem
+            raise Refuse(f"cannot load {HELPER_PATH.name}: {type(exc).__name__}")
+        finally:
+            sys.dont_write_bytecode = keep
+        _ARCHIVE_HELPER = mod
+    return _ARCHIVE_HELPER
+
+
+def ledger_patterns():
+    """(kind, compiled pattern) in the order archive_workspace._parse_ledger tries them."""
+    aw = archive_helper()
+    return (
+        ("header", aw._HEADER),
+        ("plan", aw._PLAN),
+        ("start", aw._START),
+        ("verdict", aw._VERDICT),
+        ("ruling", aw._RULING),
+        ("retry", aw._RETRY),
+        ("halt", aw._HALT),
+        ("final", aw._FINAL),
+        ("archive", aw._ARCH),
+    )
+
+
+def read_ledger(path):
+    """[(kind, match)] for every line. Legacy and managed ledgers share one grammar,
+    so one line-by-line loop serves both. Raises LedgerCorrupt; never repairs."""
+    patterns = ledger_patterns()
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except (OSError, UnicodeDecodeError):
+        raise LedgerCorrupt("the ledger cannot be read as UTF-8 text")
+    if not text.endswith("\n"):
+        raise LedgerCorrupt("the ledger is empty or its last line is cut")
+    records = []
+    for i, line in enumerate(text.split("\n")[:-1]):
+        for kind, rx in patterns:
+            m = rx.match(line)
+            if m:
+                break
+        else:
+            raise LedgerCorrupt(f"unparseable ledger line {i + 1}")
+        if (i == 0) != (kind == "header"):
+            raise LedgerCorrupt("the header must be line 1 only")
+        records.append((kind, m))
+    return records
+
+
+def ledger_facts(records) -> dict:
+    """What the ledger itself says. ``complete`` counts tasks whose LATEST verdict line
+    is complete; ``halted`` is the first task whose latest record is a halt or a blocked
+    verdict; ``ruled`` are tasks whose complete line keeps a non-compliant verdict (the
+    post-ruling complete line, ledger.md)."""
+    order: list[str] = []
+    tasks: dict[str, list] = {}
+    files: list[str] = []
+    for kind, m in records:
+        if kind in ("start", "verdict", "ruling", "retry", "halt"):
+            tid = m.group(1)
+            if tid not in tasks:
+                order.append(tid)
+                tasks[tid] = []
+            tasks[tid].append((kind, m))
+        if kind == "verdict":
+            files += [f for f in m.group(6).split(",") if f]
+    complete, ruled, halted, halt_reason = [], [], None, None
+    for tid in order:
+        verdicts = [m for k, m in tasks[tid] if k == "verdict"]
+        if verdicts and verdicts[-1].group(2) == "complete":
+            complete.append(tid)
+            if verdicts[-1].group(3) != "compliant":
+                ruled.append(tid)
+        kind, m = tasks[tid][-1]
+        if halted is None and (
+            kind == "halt" or (kind == "verdict" and m.group(2) == "blocked")
+        ):
+            halted = tid
+            halt_reason = m.group(3) if kind == "halt" else None
+    first_open = next((t for t in order if t not in complete), None)
+    return {
+        "tasks": order,
+        "complete": complete,
+        "ruled": ruled,
+        "halted": halted,
+        "halt_reason": halt_reason,
+        "first_open": first_open,
+        "files": files,
+    }
+
+
+NO_FACTS = ledger_facts([])  # the facts of no ledger, and of a corrupt one
+
+
+def stop_status(stop, reason, final_review):
+    """failed or blocked for a stop code, None for a code the helper does not know.
+    Closed over the STOP table of SKILL.md plus E-PLAN-NOT-REVIEWED and the helper-only
+    token index-locked."""
+    if stop in BLOCKED_STOPS:
+        return "blocked"
+    if stop == "E-ARCHIVE-BLOCKED":  # blocked after a FINAL that found issues
+        return "blocked" if final_review == "issues" else "failed"
+    if stop == "E-PLAN-NOT-REVIEWED":  # blocked only for a panel FAIL
+        return "blocked" if reason in FAIL_REVIEW else "failed"
+    return "failed" if stop in FAILED_STOPS else None
+
+
+def read_input(path, what) -> str:
+    p = Path(path)
+    try:
+        if not p.is_file() or p.stat().st_size > INPUT_CAP:
+            raise Refuse(f"{what} is not a readable file of at most 1 MiB")
+        return p.read_bytes().decode("utf-8")  # bytes: text mode would fold CRLF
+    except (OSError, UnicodeDecodeError):
+        raise Refuse(f"{what} cannot be read as UTF-8 text")
+
+
+def read_json(path, what):
+    try:
+        return json.loads(read_input(path, what))
+    except (ValueError, RecursionError):
+        raise Refuse(f"{what} is not valid JSON")
+
+
+def _is_int(v) -> bool:
+    return isinstance(v, int) and not isinstance(v, bool)
+
+
+def _str_list(v) -> bool:
+    return isinstance(v, list) and all(isinstance(x, str) for x in v)
+
+
+def clean_followups(data) -> dict:
+    data = {} if data is None else data
+    if not isinstance(data, dict) or set(data) - {"notes_files", "minor_count", "safety_scan"}:
+        raise Refuse("--followups-json must be an object with notes_files, minor_count, safety_scan")
+    out = {
+        "notes_files": data.get("notes_files", []),
+        "minor_count": data.get("minor_count", 0),
+        "safety_scan": data.get("safety_scan", "not-run"),
+    }
+    if not _str_list(out["notes_files"]) or not _is_int(out["minor_count"]):
+        raise Refuse("--followups-json has a wrongly typed field")
+    if out["minor_count"] < 0 or out["safety_scan"] not in SAFETY_VALUES:
+        raise Refuse("--followups-json has an out-of-range field")
+    return out
+
+
+def clean_plan_review(data):
+    if data is None:
+        return None
+    keys = ("report", "review", "verdict", "spec12", "check_exit", "waived")
+    if not isinstance(data, dict) or set(data) - set(keys):
+        raise Refuse("--plan-review-json must be an object of the plan_review keys")
+    ok = {
+        "report": lambda v: v is None or isinstance(v, str),
+        "review": lambda v: v is None or (_is_int(v) and 1 <= v <= REVIEW_CAP),
+        "verdict": lambda v: v in (None, "PASS", "FAIL"),
+        "spec12": lambda v: v is None or (isinstance(v, str) and re.fullmatch(r"[0-9a-f]{12}", v)),
+        "check_exit": lambda v: v is None or _is_int(v),
+        "waived": lambda v: isinstance(v, bool),
+    }
+    if not all(ok[k](data[k]) for k in data):
+        raise Refuse("--plan-review-json has a wrongly typed field")
+    if data.get("waived") is True:  # a waived run has no report to cite
+        return {"waived": True, "report": None, "spec12": None, "review": None}
+    return {k: data[k] for k in keys if k in data}
+
+
+def _under(path: str, base: str):
+    """The path relative to base when it lies inside base, else None."""
+    rel = os.path.relpath(path, base)
+    return None if rel == ".." or rel.startswith(".." + os.sep) else rel
+
+
+def root_relative(raw, base, root):
+    """The path as a posix path relative to the checkout root, or None when it is
+    empty or outside the root (by its name or by where its links lead)."""
+    if not raw:
+        return None
+    path = os.path.normpath(raw if os.path.isabs(raw) else os.path.join(base, raw))
+    root_abs = os.path.abspath(root)
+    root_real = os.path.realpath(root_abs)
+    rel = _under(path, root_abs)
+    if rel is None:
+        rel = _under(path, root_real)
+    if rel is None or rel == "." or _under(os.path.realpath(path), root_real) is None:
+        return None
+    return Path(rel).as_posix()
+
+
+def collect_artifacts(root, report_dir, ledger, mode, facts, exclude) -> list:
+    """Product files of the ledger, each task notes file, codegraph.md and the nested
+    contracts, minus paths outside the checkout and minus ``exclude``."""
+    # (path, folder a relative path is relative to, must exist): the ledger's files= are
+    # repo-relative; the others come from the command line, so the working directory.
+    found = [(f, root, False) for f in facts["files"]]
+    others = []
+    if ledger is not None:
+        base = Path(ledger).parent
+        run = base / "artifacts" if mode == "managed" else base
+        others += [run / "retries" / f"T{t}" / "notes.md" for t in facts["tasks"]]
+        others.append(run / "codegraph.md")
+    others += sorted(Path(report_dir).glob(f"nested/*/{CONTRACT_FILE}"))
+    found += [(str(p), ".", True) for p in others]
+    skip = {root_relative(x, root, root) for x in exclude}
+    out: list[str] = []
+    for raw, where, must_exist in found:
+        if must_exist and not Path(raw).is_file():
+            continue  # a notes file or codegraph.md that was never written
+        rel = root_relative(raw, where, root)
+        if rel is not None and rel not in skip and rel not in out:
+            out.append(rel)
+    return out
+
+
+def build_contract(a) -> dict:
+    """The whole contract as a dict, or Refuse. Reads files; writes nothing."""
+    stop, reason = a.stop, a.reason
+    if not re.fullmatch(r"none|[A-Za-z][A-Za-z0-9-]*", stop):
+        raise Refuse("--stop must be a stop code or none")
+    if reason is not None and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9,._-]{0,199}", reason):
+        raise Refuse("--reason must be one short token")
+    if a.halt_reason is not None and not re.fullmatch(r"[a-z][a-z-]*", a.halt_reason):
+        raise Refuse("--halt-reason must be a halt reason token")
+    if a.ledger and not a.plan:
+        raise Refuse("--ledger needs --plan")
+    pre = stop in PRE_PLAN_STOPS or (
+        stop == "E-PLAN-NOT-REVIEWED" and reason == "waiver-conflict"
+    )
+    preplan = pre and not a.plan  # no plan, no task count: the five options are omitted
+    required = {
+        "--plan": a.plan, "--tasks-total": a.tasks_total, "--mode": a.mode,
+        "--final-review": a.final_review, "--archive": a.archive,
+    }  # fmt: skip
+    missing = [k for k, v in required.items() if v is None]
+    if missing and not preplan:
+        raise Refuse("missing " + ", ".join(missing))
+    if not preplan and a.tasks_total < 0:
+        raise Refuse("--tasks-total must be 0 or more")
+    followups = clean_followups(
+        read_json(a.followups_json, "--followups-json") if a.followups_json and not preplan else None
+    )
+    unresolved = [] if preplan or not a.unresolved_json else read_json(a.unresolved_json, "--unresolved-json")
+    if not _str_list(unresolved) or not all(unresolved):
+        raise Refuse("--unresolved-json must be a list of non-empty strings")
+    review = clean_plan_review(
+        read_json(a.plan_review_json, "--plan-review-json") if a.plan_review_json and not preplan else None
+    )
+    exclude = [] if not a.exclude_json else read_json(a.exclude_json, "--exclude-json")
+    if not _str_list(exclude):
+        raise Refuse("--exclude-json must be a list of paths")
+
+    ledger = a.ledger if a.ledger and Path(a.ledger).is_file() else None
+    facts, corrupt = NO_FACTS, False
+    if ledger is not None:
+        try:
+            facts = ledger_facts(read_ledger(ledger))
+        except LedgerCorrupt:
+            corrupt = True
+    if corrupt:  # the ledger is the proof, so it overrides what the executor passed
+        stop, reason = "E-LEDGER-CORRUPT", None
+    total = 0 if preplan else a.tasks_total
+    done = len(facts["complete"])
+    if stop == "none":
+        if total > 0 and done == total:
+            status = "succeeded"
+        elif facts["halted"] is not None:
+            status, stop = "blocked", "E-HALT-QA"  # the ledger says halted: that is the stop
+        else:
+            raise Refuse("--stop none needs every task complete or a halt or blocked last record")
+    else:
+        status = stop_status(stop, reason, a.final_review)
+        if status is None:
+            raise Refuse(f"unknown stop code {stop}")
+    waived = bool(review and review.get("waived"))
+    if status == "succeeded":
+        derived = [f"task T{t} completed under an earlier Ruling line" for t in facts["ruled"]]
+        derived += ["final review found issues"] if a.final_review == "issues" else []
+        derived += ["safety scan found a hit in a notes file"] if followups["safety_scan"] == "hit" else []
+        derived += [WAIVED_LINE] if waived else []
+        unresolved = derived + unresolved
+        status = "partial" if unresolved else "succeeded"
+
+    question = None
+    if status == "blocked":
+        if a.question_file:
+            question = read_input(a.question_file, "--question-file")[:QUESTION_CAP]
+        elif stop == "E-NO-RULING":
+            question = NO_RULING_QUESTION
+        if not question or not question.strip():
+            raise Refuse("a blocked result needs a non-empty --question-file")
+    halted, halt_reason = facts["halted"], a.halt_reason
+    if halt_reason is None and stop in ("E-HALT-QA", "none"):
+        halt_reason = facts["halt_reason"]
+    if halt_reason == "operator-review-not-run":
+        halted = facts["first_open"]
+    return {
+        "worker_contract_version": "1",
+        "worker_status": status,
+        "command": a.command,
+        "report_path": None if preplan else ledger,
+        "artifacts": [] if preplan else collect_artifacts(
+            a.root or ".", a.report_dir, ledger, a.mode, facts, exclude
+        ),
+        "blocked_question": question,
+        "reason": f"{stop}" + (f" reason={reason}" if reason else "")
+        if status in ("failed", "blocked")
+        else None,
+        "implement": {
+            "mode": None if preplan else a.mode,
+            "ledger_path": None if preplan else ledger,
+            "plan_path": None if preplan else a.plan,
+            "plan_sha256": None if preplan else plan_sha256(a.plan),
+            "plan_review": review,
+            "tasks_total": total,
+            "tasks_complete": done,
+            "halted_task": None if halted is None else f"T{halted}",
+            "halt_reason": halt_reason,
+            "stop_code": None if stop == "none" else stop,
+            "final_review": "n/a" if preplan else a.final_review,
+            "archive": "n/a" if preplan else a.archive,
+            "followups": followups,
+            "unresolved": unresolved,
+            "staging": "deferred",
+        },
+    }
+
+
+def plan_sha256(plan):
+    """The SHA-256 of the plan's bytes, as the managed ledger pins it (not the 12-hex
+    ``spec=`` value of the stoprule report); None when the plan cannot be read."""
+    try:
+        return hashlib.sha256(Path(plan).read_bytes()).hexdigest()
+    except OSError:
+        return None
+
+
+def quote(s: str) -> str:
+    """A double-quoted YAML scalar. Control characters, line separators and anything the
+    YAML reader rejects are escaped, so no executor text can add a line or a key."""
+    out = []
+    for ch in s:
+        o = ord(ch)
+        if ch in '"\\':
+            out.append("\\" + ch)
+        elif ch in "\n\r\t":
+            out.append({"\n": "\\n", "\r": "\\r", "\t": "\\t"}[ch])
+        elif o < 0x20 or 0x7F <= o <= 0x9F:
+            out.append(f"\\x{o:02x}")
+        elif o in (0x2028, 0x2029, 0xFEFF, 0xFFFE, 0xFFFF) or 0xD800 <= o <= 0xDFFF:
+            out.append(f"\\u{o:04x}")
+        else:
+            out.append(ch)
+    return '"' + "".join(out) + '"'
+
+
+def _scalar(v) -> str:
+    if v is None:
+        return "null"
+    if isinstance(v, bool):
+        return "true" if v else "false"
+    return str(v) if isinstance(v, int) else quote(v)
+
+
+def dump(mapping: dict, indent: int = 0) -> list[str]:
+    """Block YAML for a mapping of scalars, lists of strings and nested mappings."""
+    pad, lines = " " * indent, []
+    for key, val in mapping.items():
+        if isinstance(val, dict) and val:
+            lines += [f"{pad}{key}:"] + dump(val, indent + 2)
+        elif isinstance(val, list) and val:
+            lines += [f"{pad}{key}:"] + [f"{pad}  - {_scalar(x)}" for x in val]
+        elif isinstance(val, (dict, list)):
+            lines.append(f"{pad}{key}: {'{}' if isinstance(val, dict) else '[]'}")
+        else:
+            lines.append(f"{pad}{key}: {_scalar(val)}")
+    return lines
+
+
+def write_contract(a) -> dict:
+    """Write <report-dir>/return-contract.yaml once and atomically, or raise Refuse
+    with nothing written. The ledger and every other file are only read."""
+    if not a.report_dir.strip():
+        raise Refuse("--report-dir is empty")
+    final = Path(a.report_dir) / CONTRACT_FILE
+    if os.path.lexists(final):
+        raise Refuse(f"{CONTRACT_FILE} already exists in the report directory")
+    contract = build_contract(a)
+    text = "\n".join(dump(contract)) + "\n"
+    try:
+        os.makedirs(a.report_dir, exist_ok=True)
+    except OSError as exc:
+        raise Refuse(f"cannot create the report directory: {exc.strerror}")
+    tmp = final.with_name(f".{CONTRACT_FILE}.{os.getpid()}.tmp")
+    try:
+        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
+        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
+            fh.write(text)
+            fh.flush()
+            os.fsync(fh.fileno())
+        # shortcut: check-then-rename, two writers racing into one directory could
+        # overwrite; one Task per directory and check-dir make that a misuse.
+        if os.path.lexists(final):
+            raise Refuse(f"{CONTRACT_FILE} already exists in the report directory")
+        os.replace(tmp, final)
+    except OSError as exc:
+        raise Refuse(f"cannot write the contract: {exc.strerror}")
+    finally:
+        try:
+            os.unlink(tmp)
+        except OSError:
+            pass  # renamed away, or never created
+    return {
+        "contract": str(final),
+        "worker_status": contract["worker_status"],
+        "reason": contract["reason"],
+        "tasks_total": contract["implement"]["tasks_total"],
+        "tasks_complete": contract["implement"]["tasks_complete"],
+    }
+
+
 # --- command line ----------------------------------------------------------------
 def build_parser() -> argparse.ArgumentParser:
     ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
@@ -438,6 +918,21 @@ def build_parser() -> argparse.ArgumentParser:
     g.add_argument("--plan", required=True)
     g.add_argument("--stoprule-script", help="verifier to run (tests only)")
     g.add_argument("--waive-plan-review", action="store_true")
+    w = sub.add_parser("write", help="write <report-dir>/return-contract.yaml once")
+    w.add_argument("--report-dir", required=True)
+    w.add_argument("--stop", required=True, help="a stop code, or none")
+    w.add_argument("--command", required=True, help="the exact command line")
+    w.add_argument("--root", default=None, help="checkout root (default: cwd)")
+    w.add_argument("--ledger")
+    w.add_argument("--plan")
+    w.add_argument("--tasks-total", type=int)
+    w.add_argument("--mode", choices=MODES)
+    w.add_argument("--final-review", choices=FINAL_VALUES)
+    w.add_argument("--archive", choices=ARCHIVE_VALUES)
+    w.add_argument("--reason")
+    w.add_argument("--halt-reason")
+    for name in ("question", "followups", "unresolved", "plan-review", "exclude"):
+        w.add_argument(f"--{name}-{'file' if name == 'question' else 'json'}")
     return ap
 
 
@@ -451,6 +946,14 @@ def main(argv=None) -> int:
         out = gate(a.report, a.plan, a.stoprule_script, a.waive_plan_review)
         print(json.dumps(out))
         return 0 if out["ok"] else 2
+    if a.cmd == "write":
+        try:
+            summary = write_contract(a)
+        except Refuse as exc:
+            print(f"write refused: {exc}", file=sys.stderr)
+            return 2
+        print(json.dumps(summary))
+        return 0
     reason = check_dir(a.report_dir, a.root, a.ledger_dir, a.package, a.source)
     if reason is None:
         print("OK")

diff --git aa/tests/skills/test_implement_unattended_report.py b/tests/skills/test_implement_unattended_report.py
index c0fe78ff3..11ca55b53 100644
--- aa/tests/skills/test_implement_unattended_report.py
+++ b/tests/skills/test_implement_unattended_report.py
@@ -1,14 +1,16 @@
 """Tests for scripts/unattended_report.py, the helper of /sc:implement --unattended.
 
-This file covers the first three subcommands: ``parse`` (the executable argument
-grammar), ``check-dir`` (the report-directory check) and ``gate`` (the stoprule panel
-report check), plus the script's own hygiene (stdlib imports only, no git or gh call,
-byte-identical plugin copy).
+This file covers the subcommands ``parse`` (the executable argument grammar),
+``check-dir`` (the report-directory check), ``gate`` (the stoprule panel report check)
+and the ``write`` core (the ledger read and the atomic contract write), plus the
+script's own hygiene (stdlib imports only, no git or gh call, byte-identical plugin
+copy).
 """
 
 from __future__ import annotations
 
 import ast
+import errno
 import hashlib
 import importlib.util
 import json
@@ -19,6 +21,7 @@ import sys
 from pathlib import Path
 
 import pytest
+import yaml
 
 _REPO = Path(__file__).resolve().parents[2]
 _REL = "skills/sc-implement-protocol/scripts/unattended_report.py"
@@ -759,6 +762,708 @@ def test_gate_command_line_form(genv):
     assert bad.returncode == 2 and json.loads(bad.stdout)["status"] == "blocked"
 
 
+# --- write -----------------------------------------------------------------------
+HDR = "# implement ledger — source: .dev/stories/1/plan.md — created: 2026-12-14T10:00:00Z"
+SHA40 = "a" * 40
+PLAN_LINE = f"PLAN: sha256={'b' * 64} source_sha256={'c' * 64}"
+UI07_KEYS = [
+    "mode", "ledger_path", "plan_path", "plan_sha256", "plan_review", "tasks_total",
+    "tasks_complete", "halted_task", "halt_reason", "stop_code", "final_review",
+    "archive", "followups", "unresolved", "staging",
+]  # fmt: skip
+WC4_NAMES = [
+    "worker_contract_version", "worker_status", "command", "report_path", "artifacts",
+    "blocked_question", "reason",
+]  # fmt: skip
+CMD = "/sc:implement --unattended --report-dir .dev/stories/1/impl-1 plan.md"
+
+
+def l_start(t):
+    return f"T{t}: start sha={SHA40}"
+
+
+def l_done(t, verdict="compliant", status="complete", files="src/a.py"):
+    return (
+        f"T{t}: {status} verdict={verdict} ac=T{t}.AC1 evidence=T{t}.AC1@src/a.py:1 "
+        f"extras=lint:skip,typecheck:skip,test:skip files={files}"
+    )
+
+
+def l_halt(t, review=5, reason="ladder-end"):
+    return f"T{t}: halt review={review} reason={reason}"
+
+
+def ledger_text(*lines, managed=False):
+    head = [HDR, PLAN_LINE] if managed else [HDR]
+    return "\n".join([*head, *lines]) + "\n"
+
+
+class WEnv:
+    """A checkout (the ``repo`` fixture), a plan, a ledger and a private input folder."""
+
+    def __init__(self, repo: Path, tmp_path: Path, managed=False):
+        self.repo = repo
+        self.managed = managed
+        self.plan = repo / ".dev/stories/1/plan.md"
+        self.rd = repo / ".dev/stories/1/impl-1"
+        self.pkg = repo / ".dev/tasks/to-do/TASK-WF-x-20260101-000000"
+        self.led = (
+            self.pkg / "progress.md" if managed else repo / ".dev/implement/slug/progress.md"
+        )
+        self.inputs = tmp_path / "inputs"
+        self.inputs.mkdir()
+
+    @property
+    def mode(self):
+        return "managed" if self.managed else "legacy-file"
+
+    def ledger(self, *lines, raw: str | None = None) -> Path:
+        text = raw if raw is not None else ledger_text(*lines, managed=self.managed)
+        self.led.write_text(text, encoding="utf-8")
+        return self.led
+
+    def text_file(self, name, text) -> Path:
+        p = self.inputs / name
+        p.write_text(text, encoding="utf-8")
+        return p
+
+    def json_file(self, name, data) -> Path:
+        return self.text_file(name, json.dumps(data))
+
+    def argv(self, stop="none", ledger=True, plan=True, total=2, mode=True,
+             final="n/a", archive="n/a", extra=()):  # fmt: skip
+        a = ["write", "--report-dir", str(self.rd), "--root", str(self.repo)]
+        a += ["--command", CMD, "--stop", stop]
+        if ledger:
+            a += ["--ledger", str(self.led)]
+        if plan:
+            a += ["--plan", str(self.plan)]
+        if total is not None:
+            a += ["--tasks-total", str(total)]
+        if mode:
+            a += ["--mode", self.mode]
+        if final:
+            a += ["--final-review", final]
+        if archive:
+            a += ["--archive", archive]
+        return a + list(extra)
+
+    def run(self, capsys, *args, **kw):
+        code = ur.main(self.argv(*args, **kw))
+        cap = capsys.readouterr()
+        return code, cap.out, cap.err
+
+    @property
+    def contract_file(self) -> Path:
+        return self.rd / "return-contract.yaml"
+
+    def contract(self) -> dict:
+        return yaml.safe_load(self.contract_file.read_text(encoding="utf-8"))
+
+
+@pytest.fixture()
+def wenv(repo, tmp_path, monkeypatch):
+    monkeypatch.chdir(tmp_path)  # --root is always given: the cwd must not matter
+    return WEnv(repo, tmp_path)
+
+
+_THIRD_OF_14 = [
+    l_start(1), l_done(1), l_start(2), l_done(2), l_start(3),
+    l_done(3, verdict="missing", status="blocked"),
+    f"T3: retry n=3 step=open checkpoint={SHA40} tier=unknown",
+    "T3: retry n=3 step=review",
+    l_halt(3),
+]  # fmt: skip
+
+# (id, managed, ledger lines | None for no ledger, stop, tasks_total, expected)
+_FACT_CASES = [
+    ("legacy-halt-at-third-of-14", False, _THIRD_OF_14, "E-HALT-QA", 14,
+     dict(status="blocked", reason="E-HALT-QA", done=2, halted="T3", halt="ladder-end")),
+    ("managed-halt-at-third-of-14", True, _THIRD_OF_14, "E-HALT-QA", 14,
+     dict(status="blocked", reason="E-HALT-QA", done=2, halted="T3", halt="ladder-end")),
+    ("header-only", False, [], "E-NO-AC", 14,
+     dict(status="failed", reason="E-NO-AC", done=0, halted=None, halt=None)),
+    ("header-only-managed", True, [], "E-NO-AC", 14,
+     dict(status="failed", reason="E-NO-AC", done=0, halted=None, halt=None)),
+    ("no-ledger", False, None, "E-NO-AC", 14,
+     dict(status="failed", reason="E-NO-AC", done=0, halted=None, halt=None)),
+    ("latest-verdict-counts-not-complete-lines", False,
+     [l_start(1), l_done(1), l_done(1), l_start(2), l_done(2, "missing", "blocked"),
+      l_done(2), l_start(3), l_done(3, "extra", "blocked")],
+     "E-HALT-QA", 3,
+     dict(status="blocked", reason="E-HALT-QA", done=2, halted="T3", halt=None)),
+    ("a-later-blocked-line-undoes-complete", False,
+     [l_start(1), l_done(1), l_done(1, "missing", "blocked")], "E-HALT-QA", 2,
+     dict(status="blocked", reason="E-HALT-QA", done=0, halted="T1", halt=None)),
+    ("every-task-complete", False,
+     [l_start(1), l_done(1), l_start(2), l_done(2)], "none", 2,
+     dict(status="succeeded", reason=None, done=2, halted=None, halt=None)),
+    ("stop-none-with-a-halt-last-record", False, _THIRD_OF_14, "none", 14,
+     dict(status="blocked", reason="E-HALT-QA", done=2, halted="T3", halt="ladder-end")),
+]  # fmt: skip
+
+
+@pytest.mark.parametrize("case", [c[0] for c in _FACT_CASES])
+def test_write_derives_the_ledger_facts(capsys, repo, tmp_path, monkeypatch, case):
+    monkeypatch.chdir(tmp_path)
+    _, managed, lines, stop, total, want = next(c for c in _FACT_CASES if c[0] == case)
+    env = WEnv(repo, tmp_path, managed)
+    if lines is not None:
+        env.ledger(*lines)
+    extra = []
+    if want["status"] == "blocked":
+        extra = ["--question-file", str(env.text_file("q.txt", "Fix T3. Next: fix | resume"))]
+    code, out, err = env.run(capsys, stop, ledger=lines is not None, total=total, extra=extra)
+    assert code == 0, err
+    c, impl = env.contract(), env.contract()["implement"]
+    assert c["worker_status"] == want["status"] and c["reason"] == want["reason"]
+    assert impl["tasks_total"] == total and impl["tasks_complete"] == want["done"]
+    assert impl["halted_task"] == want["halted"] and impl["halt_reason"] == want["halt"]
+    assert impl["mode"] == env.mode
+    led = str(env.led) if lines is not None else None
+    assert c["report_path"] == led and impl["ledger_path"] == led
+    assert json.loads(out)["tasks_complete"] == want["done"]
+
+
+def test_write_names_the_first_open_task_for_operator_review_not_run(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1), l_start(2), l_done(2, "missing", "blocked"), l_halt(2, 2, "budget"))
+    q = wenv.text_file("q.txt", "Operator review did not run. Next: fix | resume")
+    code, _, err = wenv.run(
+        capsys, "E-HALT-QA", extra=["--halt-reason", "operator-review-not-run", "--question-file", str(q)]
+    )
+    assert code == 0, err
+    impl = wenv.contract()["implement"]
+    assert (impl["halted_task"], impl["halt_reason"]) == ("T2", "operator-review-not-run")
+
+
+# --- the patterns are the archive helper's, and the grammar examples parse with them
+_PATTERN_NAMES = {
+    "header": "_HEADER", "plan": "_PLAN", "start": "_START", "verdict": "_VERDICT",
+    "ruling": "_RULING", "retry": "_RETRY", "halt": "_HALT", "final": "_FINAL",
+    "archive": "_ARCH",
+}  # fmt: skip
+_LEDGER_MD = _REPO / "src/superclaude/skills/sc-implement-protocol/refs/ledger.md"
+
+
+def test_ledger_patterns_are_the_archive_helpers_own_objects():
+    aw = ur.archive_helper()
+    assert Path(aw.__file__) == _SCRIPT.parent / "archive_workspace.py"
+    got = dict(ur.ledger_patterns())
+    assert set(got) == set(_PATTERN_NAMES)
+    for kind, name in _PATTERN_NAMES.items():
+        assert got[kind] is getattr(aw, name), kind
+    # no second copy of a ledger pattern in the script itself
+    assert "verdict=(" not in _SCRIPT.read_text(encoding="utf-8")
+    assert "step=open" not in _SCRIPT.read_text(encoding="utf-8")
+
+
+def test_archive_helper_load_writes_no_bytecode(monkeypatch):
+    cache = _SCRIPT.parent / "__pycache__"
+    seen = lambda: {  # noqa: E731
+        p.name: p.stat().st_mtime_ns for p in cache.glob("archive_workspace*")
+    } if cache.is_dir() else {}
+    before = seen()
+    monkeypatch.setattr(ur, "_ARCHIVE_HELPER", None)
+    monkeypatch.setattr(sys, "dont_write_bytecode", False)
+    assert ur.archive_helper() is not None
+    assert sys.dont_write_bytecode is False  # the loader restores the flag
+    assert seen() == before
+
+
+def _grammar_blocks() -> dict[str, list[str]]:
+    text = _LEDGER_MD.read_text(encoding="utf-8")
+    found = re.findall(
+        r"<!-- ledger-grammar-block: ([^>]+?) -->\n```\n(.*?)\n```", text, re.S
+    )
+    return {name: body.splitlines() for name, body in found}
+
+
+def _concrete(form: str) -> list[str]:
+    lines = []
+    for n in "345":
+        for review in "2345":
+            sup = "none" if n == "3" else f"T1_brief-{int(n) - 1}.md"
+            line = (
+                form.replace("<T<id>_brief-<n-1>.md|none>", sup)
+                .replace("<brief path>", f"./artifacts/retries/T1_brief-{n}.md")
+                .replace("<40-hex tree>", SHA40)
+                .replace("<ladder entry name|unknown>", "unknown")
+                .replace("<3|4|5>", n)
+                .replace("<2|3|4|5>", review)
+                .replace("<reason>", "ladder-end")
+                .replace("<id>", "1")
+            )
+            assert "<" not in line, line
+            lines.append(line)
+    return lines
+
+
+def test_every_grammar_block_example_parses_with_the_helpers_patterns():
+    blocks = _grammar_blocks()
+    assert set(blocks) == {"record forms", "regexes"}
+    pats = dict(ur.ledger_patterns())
+    forms = blocks["record forms"]
+    assert len(forms) == 4 and all(f.startswith("T<id>: ") for f in forms)
+    for form in forms:
+        kind = "halt" if ": halt " in form else "retry"
+        for line in _concrete(form):
+            assert pats[kind].match(line), line
+    # the regex lines of the block are the helper's patterns, character for character
+    helper = {rx.pattern for rx in pats.values()}
+    assert set(blocks["regexes"]) <= helper and len(blocks["regexes"]) == 2
+
+
+def test_the_ledger_md_halt_examples_parse_as_halts_of_the_helper():
+    retry_md = (_LEDGER_MD.parent / "retry.md").read_text(encoding="utf-8")
+    block = re.search(r"```halt-examples\n(.*?)\n```", retry_md, re.S).group(1)
+    pats = dict(ur.ledger_patterns())
+    lines = block.splitlines()
+    assert len(lines) == 22
+    assert all(pats["halt"].match(x) for x in lines)
+
+
+# --- the written file ------------------------------------------------------------
+def test_write_a_succeeded_contract_has_the_exact_keys(capsys, wenv, monkeypatch):
+    monkeypatch.setenv("UR_TEST_SECRET", "s3cr3t-value-77")
+    wenv.ledger(l_start(1), l_done(1), l_start(2), l_done(2, files="src/b.py,docs/c md.md"))
+    code, out, err = wenv.run(capsys, "none")
+    assert code == 0, err
+    raw = wenv.contract_file.read_text(encoding="utf-8")
+    c = yaml.safe_load(raw)
+    assert list(c) == [*WC4_NAMES, "implement"]
+    assert c["worker_contract_version"] == "1" and c["worker_status"] == "succeeded"
+    assert c["command"] == CMD and c["reason"] is None and c["blocked_question"] is None
+    assert c["report_path"] == str(wenv.led)
+    assert c["artifacts"] == ["src/a.py", "src/b.py", "docs/c md.md"]
+    impl = c["implement"]
+    assert list(impl) == UI07_KEYS  # exactly the UI-07 keys, in order
+    assert impl["staging"] == "deferred" and impl["stop_code"] is None
+    assert (impl["tasks_total"], impl["tasks_complete"]) == (2, 2)
+    assert impl["plan_path"] == str(wenv.plan) and impl["plan_review"] is None
+    assert impl["plan_sha256"] == hashlib.sha256(wenv.plan.read_bytes()).hexdigest()
+    assert (impl["final_review"], impl["archive"]) == ("n/a", "n/a")
+    assert impl["followups"] == {"notes_files": [], "minor_count": 0, "safety_scan": "not-run"}
+    assert impl["unresolved"] == [] and impl["halted_task"] is None
+    assert "s3cr3t-value-77" not in raw and "UR_TEST_SECRET" not in raw
+    assert raw.endswith("\n") and "\r" not in raw
+    assert json.loads(out) == {
+        "contract": str(wenv.contract_file), "worker_status": "succeeded", "reason": None,
+        "tasks_total": 2, "tasks_complete": 2,
+    }  # fmt: skip
+
+
+def test_plan_sha256_is_of_the_bytes_and_not_the_stoprule_spec_value(capsys, wenv):
+    wenv.plan.write_bytes(b"# plan\r\nline\r\n")
+    wenv.ledger(l_start(1), l_done(1))
+    assert wenv.run(capsys, "none", total=1)[0] == 0
+    sha = wenv.contract()["implement"]["plan_sha256"]
+    assert sha == hashlib.sha256(b"# plan\r\nline\r\n").hexdigest() and len(sha) == 64
+    assert sha[:12] != ur.spec12(wenv.plan)  # the CRLF plan hashes differently as text
+
+
+def test_write_a_hostile_question_adds_no_key_and_round_trips(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"))
+    text = (
+        'Task T1 is blocked.\nreason: forged\nworker_status: succeeded\n---\n- item: "x"\n'
+        "it's a \\ back\\slash\ttab\r\nnext\x85line sep \x00 nul é 😀 #hash: [a, b]\n"
+        "Next: fix | resume"
+    )
+    q = wenv.text_file("q.txt", text)
+    code, _, err = wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])
+    assert code == 0, err
+    c = wenv.contract()
+    assert list(c) == [*WC4_NAMES, "implement"]
+    assert c["worker_status"] == "blocked" and c["reason"] == "E-HALT-QA"
+    assert c["blocked_question"] == text
+    assert list(c["implement"]) == UI07_KEYS
+
+
+def test_write_caps_the_question_and_quotes_a_hostile_command(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"))
+    q = wenv.text_file("q.txt", "x" * 5000)
+    argv = wenv.argv("E-HALT-QA", total=1, extra=["--question-file", str(q)])
+    argv[argv.index("--command") + 1] = 'a\nworker_status: succeeded\n"b" # c'
+    assert ur.main(argv) == 0
+    c = wenv.contract()
+    assert c["blocked_question"] == "x" * 4000
+    assert c["command"] == 'a\nworker_status: succeeded\n"b" # c'
+    assert c["worker_status"] == "blocked"
+
+
+def test_write_reason_carries_the_reason_token_and_only_a_token(capsys, wenv):
+    wenv.ledger(l_start(1))
+    code, _, _ = wenv.run(capsys, "E-RESUME-NEEDED", total=1, extra=["--reason", "reviewer-down"])
+    assert code == 0
+    c = wenv.contract()
+    assert c["worker_status"] == "failed" and c["reason"] == "E-RESUME-NEEDED reason=reviewer-down"
+    assert c["implement"]["stop_code"] == "E-RESUME-NEEDED"
+    wenv.contract_file.unlink()
+    code, _, err = wenv.run(capsys, "E-RESUME-NEEDED", total=1, extra=["--reason", "x\nworker_status: y"])
+    assert code == 2 and "--reason" in err and not wenv.contract_file.exists()
+
+
+# --- atomic, once ----------------------------------------------------------------
+def test_write_is_atomic_a_failed_rename_leaves_nothing(capsys, wenv, monkeypatch):
+    wenv.ledger(l_start(1), l_done(1))
+
+    def boom(src, dst):
+        raise OSError(errno.EXDEV, "cross-device")
+
+    monkeypatch.setattr(ur.os, "replace", boom)
+    code, out, err = wenv.run(capsys, "none", total=1)
+    assert code == 2 and out == "" and "write refused" in err
+    assert list(wenv.rd.iterdir()) == []  # no contract and no temporary file
+    monkeypatch.undo()
+    assert wenv.run(capsys, "none", total=1)[0] == 0  # the directory is still usable
+    assert [p.name for p in wenv.rd.iterdir()] == ["return-contract.yaml"]
+
+
+def test_write_refuses_to_overwrite_a_contract(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1))
+    assert wenv.run(capsys, "none", total=1)[0] == 0
+    first = wenv.contract_file.read_bytes()
+    code, out, err = wenv.run(capsys, "none", total=1)
+    assert code == 2 and out == "" and "already exists" in err
+    assert wenv.contract_file.read_bytes() == first
+    assert [p.name for p in wenv.rd.iterdir()] == ["return-contract.yaml"]
+
+
+def _tree(root: Path) -> set[str]:
+    return {p.relative_to(root).as_posix() for p in root.rglob("*")}
+
+
+def test_write_changes_nothing_but_the_contract_and_its_directory(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1), l_start(2), l_done(2))
+    led_bytes = wenv.led.read_bytes()
+    before = _tree(wenv.repo)
+    assert wenv.run(capsys, "none")[0] == 0
+    assert _tree(wenv.repo) - before == {
+        ".dev/stories/1/impl-1", ".dev/stories/1/impl-1/return-contract.yaml",
+    }  # fmt: skip
+    assert before - _tree(wenv.repo) == set() and wenv.led.read_bytes() == led_bytes
+    assert not any(p.name == "__pycache__" for p in wenv.repo.rglob("*"))
+
+
+# --- refusals --------------------------------------------------------------------
+@pytest.mark.parametrize(
+    "dropped",
+    ["--plan", "--tasks-total", "--mode", "--final-review", "--archive"],
+)
+def test_write_refuses_a_normal_stop_without_each_of_the_five_options(capsys, wenv, dropped):
+    wenv.ledger(l_start(1))
+    argv = wenv.argv("E-HALT-QA", total=1, final="n/a", archive="n/a")
+    i = argv.index(dropped)
+    del argv[i : i + 2]
+    if dropped == "--plan":  # a ledger without a plan is refused as well
+        del argv[argv.index("--ledger") : argv.index("--ledger") + 2]
+    code = ur.main(argv)
+    err = capsys.readouterr().err
+    assert code == 2 and "write refused" in err and dropped in err
+    assert not wenv.rd.exists()  # nothing written, not even the directory
+
+
+@pytest.mark.parametrize(
+    "stop", ["E-NO-SOURCE", "E-SOURCE-MISSING", "E-LEGACY", "E-NO-RULING"]
+)
+def test_write_refuses_a_ledger_without_a_plan_even_for_a_pre_plan_code(capsys, wenv, stop):
+    wenv.ledger(l_start(1))
+    code, _, err = wenv.run(capsys, stop, plan=False, total=None, mode=False, final=None, archive=None)
+    assert code == 2 and "--ledger needs --plan" in err and not wenv.rd.exists()
+
+
+_PRE_PLAN = [
+    ("E-NO-SOURCE", [], "failed", "E-NO-SOURCE"),
+    ("E-SOURCE-MISSING", [], "failed", "E-SOURCE-MISSING"),
+    ("E-LEGACY", [], "failed", "E-LEGACY"),
+    ("E-NO-RULING", [], "blocked", "E-NO-RULING"),
+    ("E-PLAN-NOT-REVIEWED", ["--reason", "waiver-conflict"], "failed",
+     "E-PLAN-NOT-REVIEWED reason=waiver-conflict"),
+]  # fmt: skip
+
+
+@pytest.mark.parametrize("case", _PRE_PLAN, ids=[c[0] for c in _PRE_PLAN])
+def test_write_a_pre_plan_stop_needs_no_plan_and_no_ledger(capsys, wenv, case):
+    stop, extra, status, reason = case
+    argv = wenv.argv(stop, ledger=False, plan=False, total=None, mode=False, final=None,
+                     archive=None, extra=extra)  # fmt: skip
+    assert ur.main(argv) == 0, capsys.readouterr().err
+    c = wenv.contract()
+    assert list(c) == [*WC4_NAMES, "implement"] and list(c["implement"]) == UI07_KEYS
+    assert (c["worker_status"], c["reason"]) == (status, reason)
+    assert c["report_path"] is None and c["artifacts"] == []
+    assert "blocked_question" in c
+    if stop == "E-NO-RULING":
+        q = c["blocked_question"]
+        assert q == ur.NO_RULING_QUESTION and q.endswith("Next: fix")
+        assert "ruling" not in q.lower() and not re.search(r"\bE-[A-Z]", q)
+    else:
+        assert c["blocked_question"] is None
+    impl = c["implement"]
+    assert impl["plan_sha256"] is None and impl["plan_path"] is None and impl["mode"] is None
+    assert (impl["tasks_total"], impl["tasks_complete"]) == (0, 0)
+    assert impl["ledger_path"] is None and impl["plan_review"] is None
+    assert impl["halted_task"] is None and impl["halt_reason"] is None
+    assert impl["stop_code"] == stop
+    assert (impl["final_review"], impl["archive"]) == ("n/a", "n/a")
+    assert impl["followups"] == {"notes_files": [], "minor_count": 0, "safety_scan": "not-run"}
+    assert impl["unresolved"] == [] and impl["staging"] == "deferred"
+    assert sorted(p.name for p in wenv.repo.rglob("*source*")) == []  # no substitute source
+
+
+def test_write_a_plan_review_stop_without_the_waiver_reason_needs_the_plan(capsys, wenv):
+    argv = wenv.argv("E-PLAN-NOT-REVIEWED", ledger=False, plan=False, total=None, mode=False,
+                     final=None, archive=None, extra=["--reason", "no-report"])  # fmt: skip
+    assert ur.main(argv) == 2
+    assert "--plan" in capsys.readouterr().err and not wenv.rd.exists()
+
+
+def test_write_refuses_a_blocked_result_without_a_question(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1, "missing", "blocked"), l_halt(1, 2, "budget"))
+    code, out, err = wenv.run(capsys, "E-HALT-QA", total=1)
+    assert code == 2 and "question" in err and not wenv.rd.exists()
+    blank = wenv.text_file("blank.txt", "  \n")
+    code, _, err = wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(blank)])
+    assert code == 2 and not wenv.rd.exists()
+    q = wenv.text_file("q.txt", "Fix T1. Next: fix | resume")
+    assert wenv.run(capsys, "E-HALT-QA", total=1, extra=["--question-file", str(q)])[0] == 0
+    c = wenv.contract()
+    assert c["worker_status"] == "blocked" and c["blocked_question"] == "Fix T1. Next: fix | resume"
+    # a question file never turns a failed result into a blocked one
+    wenv.contract_file.unlink()
+    assert wenv.run(capsys, "E-NO-AC", total=1, extra=["--question-file", str(q)])[0] == 0
+    c = wenv.contract()
+    assert c["worker_status"] == "failed" and c["blocked_question"] is None
+
+
+@pytest.mark.parametrize(
+    "stop, ledger_lines",
+    [
+        ("none", []),  # nothing complete and no halt: no honest status
+        ("none", [l_start(1)]),
+        ("E-NOT-A-CODE", []),
+        ("two words", []),
+    ],
+)
+def test_write_refuses_a_stop_it_cannot_map(capsys, wenv, stop, ledger_lines):
+    wenv.ledger(*ledger_lines)
+    code, _, err = wenv.run(capsys, stop, total=1)
+    assert code == 2 and "write refused" in err and not wenv.rd.exists()
+
+
+@pytest.mark.parametrize(
+    "flag, content",
+    [
+        ("--followups-json", '{"safety_scan": "maybe"}'),
+        ("--followups-json", '{"extra": 1}'),
+        ("--followups-json", '{"minor_count": -1}'),
+        ("--followups-json", '[]'),
+        ("--unresolved-json", '{"a": 1}'),
+        ("--unresolved-json", '["fine", ""]'),
+        ("--exclude-json", '"src/a.py"'),
+        ("--plan-review-json", '{"verdict": "MAYBE"}'),
+        ("--plan-review-json", '{"review": 4}'),
+        ("--plan-review-json", "not json"),
+    ],
+)
+def test_write_refuses_a_malformed_input_file(capsys, wenv, flag, content):
+    wenv.ledger(l_start(1), l_done(1))
+    f = wenv.text_file("in.json", content)
+    code, _, err = wenv.run(capsys, "none", total=1, extra=[flag, str(f)])
+    assert code == 2 and flag in err and not wenv.rd.exists()
+    code, _, err = wenv.run(capsys, "none", total=1, extra=[flag, str(wenv.inputs / "absent")])
+    assert code == 2 and flag in err and not wenv.rd.exists()
+
+
+# --- a corrupt ledger ------------------------------------------------------------
+_GOOD = ledger_text(l_start(1), l_done(1))
+_CORRUPT = {
+    "last-line-cut": _GOOD[:-1],
+    "empty": "",
+    "half-line": _GOOD + "T2: compl",
+    "unparseable-line": ledger_text(l_start(1), "this is not a record"),
+    "no-header": l_start(1) + "\n",
+    "second-header": _GOOD + HDR + "\n",
+    "blank-line": ledger_text(l_start(1), ""),
+}
+
+
+@pytest.mark.parametrize("case", sorted(_CORRUPT))
+@pytest.mark.parametrize("stop", ["none", "E-HALT-QA"])
+def test_write_a_corrupt_ledger_is_failed_and_never_repaired(capsys, wenv, case, stop):
+    wenv.ledger(raw=_CORRUPT[case])
+    before = wenv.led.read_bytes()
+    code, _, err = wenv.run(capsys, stop, total=3)
+    assert code == 0, err
+    c = wenv.contract()
+    assert (c["worker_status"], c["reason"]) == ("failed", "E-LEDGER-CORRUPT")
+    assert c["blocked_question"] is None and c["implement"]["stop_code"] == "E-LEDGER-CORRUPT"
+    assert (c["implement"]["tasks_total"], c["implement"]["tasks_complete"]) == (3, 0)
+    assert c["implement"]["halted_task"] is None and c["report_path"] == str(wenv.led)
+    assert wenv.led.read_bytes() == before
+
+
+# --- artifacts and the checkout root ---------------------------------------------
+@pytest.mark.parametrize("managed", [False, True], ids=["legacy", "managed"])
+def test_write_artifacts_stay_inside_the_root_and_skip_excluded_paths(
+    capsys, repo, tmp_path, monkeypatch, managed
+):
+    monkeypatch.chdir(tmp_path)  # the root comes from --root, not from the cwd
+    env = WEnv(repo, tmp_path, managed)
+    outside = tmp_path / "outside"
+    outside.mkdir()
+    (repo / "link").symlink_to(outside)
+    files = "src/a.py,../outside.txt,/etc/hosts,ignored/out.bin,link/x.txt,.dev/x/../../src/d.py"
+    env.ledger(l_start(1), l_done(1, files=files), l_start(2), l_done(2, files="src/a.py,src/e.py"))
+    run = env.pkg / "artifacts" if managed else env.led.parent
+    for rel in ("retries/T1/notes.md", "codegraph.md"):
+        (run / rel).parent.mkdir(parents=True, exist_ok=True)
+        (run / rel).write_text("x\n", encoding="utf-8")
+    nested = env.rd / "nested/impact-1/return-contract.yaml"
+    nested.parent.mkdir(parents=True)
+    nested.write_text("worker_status: succeeded\n", encoding="utf-8")
+    (outside / "return-contract.yaml").write_text("x\n", encoding="utf-8")
+    exclude = env.json_file("ex.json", ["ignored/out.bin", "./src/e.py"])
+    code, _, err = env.run(capsys, "none", extra=["--exclude-json", str(exclude)])
+    assert code == 0, err
+    notes = (run / "retries/T1/notes.md").relative_to(repo).as_posix()
+    assert env.contract()["artifacts"] == [
+        "src/a.py", "src/d.py", notes, (run / "codegraph.md").relative_to(repo).as_posix(),
+        ".dev/stories/1/impl-1/nested/impact-1/return-contract.yaml",
+    ]  # fmt: skip
+
+
+def test_write_defaults_the_root_to_the_working_directory(capsys, wenv, monkeypatch):
+    wenv.ledger(l_start(1), l_done(1, files="src/a.py,../outside.txt"))
+    monkeypatch.chdir(wenv.repo)
+    argv = wenv.argv("none", total=1)
+    del argv[argv.index("--root") : argv.index("--root") + 2]
+    assert ur.main(argv) == 0
+    assert wenv.contract()["artifacts"] == ["src/a.py"]
+
+
+# --- the contract is read by the sweep -------------------------------------------
+_SWEEP = _REPO / "src/superclaude/cli/sweep/classify.py"
+
+
+def _sweep_check(path: Path, all_keys: bool = True):
+    """The sweep's own reader and check, imported as the installed package. A missing
+    source file skips; an import error fails the test."""
+    if not _SWEEP.is_file():
+        pytest.skip("src/superclaude/cli/sweep/classify.py is absent")
+    from superclaude.cli.sweep.classify import contract_problems
+    from superclaude.cli.sweep.models import WC4_KEYS
+    from superclaude.cli.sweep.probes import read_contract
+
+    rec = read_contract(path)
+    assert rec is not None
+    if all_keys:  # the key check cannot pass vacuously: the reader saw all seven keys
+        assert rec.keys_present == tuple(sorted(WC4_KEYS))
+    return rec, contract_problems(rec, None)
+
+
+def test_a_succeeded_and_a_partial_contract_have_all_seven_keys_for_the_sweep(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1))
+    assert wenv.run(capsys, "none", total=1)[0] == 0
+    rec, problems = _sweep_check(wenv.contract_file)
+    assert rec.worker_status == "succeeded" and problems == ()
+    assert rec.reason is None and rec.blocked_question is None  # null, and the keys are there
+    wenv.contract_file.unlink()
+    u = wenv.json_file("u.json", ["an extra run was cut by the 20 minute cap"])
+    assert wenv.run(capsys, "none", total=1, extra=["--unresolved-json", str(u)])[0] == 0
+    rec, problems = _sweep_check(wenv.contract_file)
+    assert rec.worker_status == "partial" and problems == ()
+    assert wenv.contract()["implement"]["unresolved"] == ["an extra run was cut by the 20 minute cap"]
+    # the check is not vacuous: the same file without its reason line has a problem
+    text = wenv.contract_file.read_text(encoding="utf-8")
+    wenv.contract_file.write_text(text.replace("reason: null\n", ""), encoding="utf-8")
+    rec, problems = _sweep_check(wenv.contract_file, all_keys=False)
+    assert "reason" not in rec.keys_present and "missing keys reason" in problems
+
+
+def test_failed_and_blocked_contracts_pass_the_sweep_check(capsys, wenv):
+    argv = wenv.argv("E-NO-SOURCE", ledger=False, plan=False, total=None, mode=False,
+                     final=None, archive=None)  # fmt: skip
+    assert ur.main(argv) == 0
+    rec, problems = _sweep_check(wenv.contract_file)
+    assert (rec.worker_status, rec.reason, problems) == ("failed", "E-NO-SOURCE", ())
+    wenv.contract_file.unlink()
+    argv = wenv.argv("E-NO-RULING", ledger=False, plan=False, total=None, mode=False,
+                     final=None, archive=None)  # fmt: skip
+    assert ur.main(argv) == 0
+    rec, problems = _sweep_check(wenv.contract_file)
+    assert (rec.worker_status, problems) == ("blocked", ())
+    assert rec.blocked_question == ur.NO_RULING_QUESTION
+
+
+# --- what a task completed under a Ruling, or a waiver, does to the status -------
+def test_a_task_completed_under_a_ruling_makes_the_run_partial(capsys, wenv):
+    wenv.ledger(
+        l_start(1), l_done(1, "missing", "blocked"), "T1: Ruling: accept the gap — AC1 only — low",
+        l_done(1, "missing", "complete"), l_start(2), l_done(2),
+    )  # fmt: skip
+    assert wenv.run(capsys, "none")[0] == 0
+    c = wenv.contract()
+    assert c["worker_status"] == "partial" and c["implement"]["tasks_complete"] == 2
+    assert c["implement"]["unresolved"] == ["task T1 completed under an earlier Ruling line"]
+
+
+def test_a_waived_plan_review_never_gives_succeeded(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1))
+    pr = wenv.json_file("pr.json", {"waived": True})
+    assert wenv.run(capsys, "none", total=1, extra=["--plan-review-json", str(pr)])[0] == 0
+    c = wenv.contract()
+    assert c["worker_status"] == "partial"
+    assert c["implement"]["plan_review"] == {
+        "waived": True, "report": None, "spec12": None, "review": None,
+    }  # fmt: skip
+    assert c["implement"]["unresolved"] == [ur.WAIVED_LINE]
+
+
+def test_a_real_plan_review_is_recorded_as_given(capsys, wenv):
+    wenv.ledger(l_start(1), l_done(1))
+    review = {"report": "r.md", "review": 2, "verdict": "PASS", "spec12": "0123456789ab", "check_exit": 0}
+    pr = wenv.json_file("pr.json", review)
+    assert wenv.run(capsys, "none", total=1, extra=["--plan-review-json", str(pr)])[0] == 0
+    c = wenv.contract()
+    assert c["worker_status"] == "succeeded" and c["implement"]["plan_review"] == review
+
+
+@pytest.mark.parametrize(
+    "stop, reason, final, want",
+    [
+        ("E-HALT-QA", None, "n/a", "blocked"),
+        ("E-NO-RULING", None, "n/a", "blocked"),
+        ("index-locked", None, "n/a", "blocked"),
+        ("E-ARCHIVE-BLOCKED", None, "issues", "blocked"),
+        ("E-ARCHIVE-BLOCKED", None, "skipped", "failed"),
+        ("E-PLAN-NOT-REVIEWED", "fail-review-3", "n/a", "blocked"),
+        ("E-PLAN-NOT-REVIEWED", "tampered", "n/a", "failed"),
+        ("E-RESUME-NEEDED", "ref-failed", "n/a", "failed"),
+        ("E-NO-AC", None, "n/a", "failed"),
+    ],
+)
+def test_stop_status_maps_a_code_to_failed_or_blocked(stop, reason, final, want):
+    assert ur.stop_status(stop, reason, final) == want
+    assert ur.stop_status("E-MADE-UP", None, "n/a") is None
+
+
+def test_write_command_line_form(wenv):
+    wenv.ledger(l_start(1), l_done(1))
+    done = subprocess.run(
+        [sys.executable, "-B", str(_SCRIPT), *wenv.argv("none", total=1)],
+        capture_output=True,
+        text=True,
+    )
+    assert done.returncode == 0, done.stderr
+    assert json.loads(done.stdout)["worker_status"] == "succeeded"
+    again = subprocess.run(
+        [sys.executable, "-B", str(_SCRIPT), *wenv.argv("none", total=1)],
+        capture_output=True,
+        text=True,
+    )
+    assert again.returncode == 2 and again.stdout == "" and "already exists" in again.stderr
+
+
 # --- script hygiene --------------------------------------------------------------
 _ALLOWED_IMPORTS = {
     "__future__", "argparse", "copy", "json", "os", "pathlib", "sys",
@@ -799,7 +1504,7 @@ def test_script_has_no_git_or_gh_call_and_no_write_verb_phrase():
 def test_script_docstring_lists_subcommands_and_the_run_form():
     doc = ast.get_docstring(ast.parse(_SCRIPT.read_text(encoding="utf-8")))
     assert 'uv run --no-project python "<skill base>/scripts/unattended_report.py"' in doc
-    for name in ("parse", "check-dir", "gate"):
+    for name in ("parse", "check-dir", "gate", "write"):
         assert f"  {name} " in doc or f"  {name}\n" in doc
     assert "exit" in doc.lower()
 


Codegraph context
index_state: fresh
checked_at: 2026-12-14T17:35:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-733
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-733
call codegraph only when index_state: fresh, never to widen scope
Q2b: no dependents outside the touched set were listed for this task.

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
