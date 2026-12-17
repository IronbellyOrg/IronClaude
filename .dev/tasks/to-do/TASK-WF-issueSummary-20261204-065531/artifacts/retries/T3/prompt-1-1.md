0e985408a78e15f457ce93181ea38cd2c262608b
Review one task for spec compliance.

Task brief: ## Task 3: Add the `--check` gate to `contract keep`

Depends on: Task 2

In `src/superclaude/cli/contract.py` add the flag `--check` to `keep`. With `--check` the command takes `--dispatch` (required) and `--root`, prints `root: <resolved root>` first, treats `--run`, `--from` and `--task` as a usage error when given, and writes nothing. `--dispatch` must fullmatch `DISPATCH_ID_RE` before any path is built, else a usage error (so a value such as `..` never reaches the file system). It exits non-zero, with one fixed-word reason line each, when: the kept folder is missing or is a symlink or not a folder; `return-contract.yaml` or `receipt.yaml` is missing, a symlink or not a regular file; the receipt is not a mapping or lacks a key of `RECEIPT_KEYS`; the receipt's `dispatch_id` differs from `--dispatch`; the copy's sha256 differs from the receipt's `sha256`; the original at the receipt's `source_path` is missing; or the original's sha256 differs from the receipt's `sha256` (the original changed after admit). It prints one `ok` line and exits 0 only when all hold. The reasons are fixed words, never text copied from the files. `--check` cannot test the Orca-side checks (the run id match, that `source_path` is named in the brief, the window), so a pass is necessary and not sufficient for the sweep to accept the copy; Task 9 says so in the rule text.

Extend `tests/cli/test_contract_keep.py` with `--check` tests: pass after a keep; fail on a missing folder, a missing copy, a missing receipt, a symlinked copy, a symlinked kept folder, a regular file at the kept-folder path, a symlinked `receipt.yaml`, a receipt with a missing key, a receipt naming another dispatch, a changed copy byte, a changed original byte, a missing original; usage errors for `--run` with `--check` and for a bad dispatch id such as `..`; and proof that `--check` leaves the folder unchanged (same listing and hashes before and after).

Acceptance criteria:
T3.AC1: `superclaude contract keep --check --root <root> --dispatch <id>` exits 0 right after a successful keep and exits non-zero in each failure case above, each with a distinct reason line.
T3.AC2: The new `--check` tests pass with `uv run pytest tests/cli/test_contract_keep.py -q`.
Global constraints: - Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- Route: this plan was built through `/sc:workflow` from the issue summary. The summary's own route line names `/sc:design`, and the saved issue names `/sc:workflow`; no design document exists, so every design choice is stated inside a task, and the owner decisions below are listed for confirmation.
- Reading of "the sweep writes no file": the sweep writes no file except the reports it already publishes under `.dev/sweeps/` (the report, its JSON pair, `latest.json` and the history trim), and the new fallback writes nothing. The issue's acceptance wording is literally unmeetable by any sweep run, so this is the plan's reading and is flagged for the owner.
- The sweep stays read-only apart from that publication. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (the test `test_probes_source_holds_no_write_verb_even_as_a_string` checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file; the Run id is also taken from Orca. No kept copy is ever written under `.dev/issues/` or `.dev/tasks/`; files a plan task writes under its own `./artifacts/` folder are plan artifacts and are not kept copies.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`); a worktree-gone contract with no kept-copy folder still yields the source row `unscanned: worktree removed: contract gone`; a live original always wins over a copy; the guard-refused rule of `_rule_finished` is unchanged.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects. The sentence at line 292 and the guard sentence at line 293 stay byte-identical.
- Files under `.claude/` are generated copies and are never edited; edit only under `src/superclaude/`, `tests/`, `docs/memory/` if a skill writes there, and the repository root file `.gitignore`.
- Decisions this plan makes and flags for the owner: the slack between `dispatch_ended` and `kept_at` (Task 6 stops blocked until the owner states it); the reading of "writes no file" above; a kept `partial` copy with an Orca outcome of `partial` is treated as a conflict (the source is silent, Task 7); a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check` (Task 9); and a second Orca Run for the live check, which the executor never creates and only the owner decides in chat (Task 10; src/superclaude/core/WORKER-CONTRACT.md lines 95 to 99 allow one Run per project, B2).
Start sha: 0e985408a78e15f457ce93181ea38cd2c262608b
Diff against the start snapshot: 
--- src/superclaude/cli/contract.py: diff against the start snapshot (untracked file) ---
diff --git a/tmp/tmphjdupdox.old b/src/superclaude/cli/contract.py
index 43981e315..e8543015f 100644
--- a/tmp/tmphjdupdox.old
+++ b/src/superclaude/cli/contract.py
@@ -14,6 +14,7 @@ from __future__ import annotations
 import hashlib
 import os
 import re
+import stat
 import tempfile
 from datetime import datetime, timezone
 from pathlib import Path
@@ -86,6 +87,73 @@ def _check_destination(root: Path, dispatch: str) -> Path:
     return folder
 
 
+def _fail(reason: str) -> click.ClickException:
+    return click.ClickException(f"contract keep --check failed: {reason}")
+
+
+def _check_file(path: Path, name: str) -> None:
+    """The kept file must exist, not be a symlink, and be a regular file."""
+    try:
+        info = os.lstat(path)
+    except OSError:
+        raise _fail(f"{name} is missing") from None
+    if stat.S_ISLNK(info.st_mode):
+        raise _fail(f"{name} is a symlink")
+    if not stat.S_ISREG(info.st_mode):
+        raise _fail(f"{name} is not a regular file")
+
+
+def _check_kept(root: Path, dispatch: str) -> None:
+    """``--check``: read-only. Every reason is a fixed phrase, never text copied from a file.
+
+    Necessary and not sufficient for the sweep to accept the copy: the Orca-side checks (run id,
+    that ``source_path`` is named in the brief, the dispatch window) can only be made by the sweep.
+    """
+    probe = root
+    for part in Path(RUN_CONTRACTS_DIR).parts:
+        probe = probe / part
+        if probe.is_symlink():
+            raise _fail("a symlink above the kept folder")
+    folder = root / RUN_CONTRACTS_DIR / dispatch
+    try:
+        info = os.lstat(folder)
+    except OSError:
+        raise _fail("kept folder is missing") from None
+    if stat.S_ISLNK(info.st_mode):
+        raise _fail("kept folder is a symlink")
+    if not stat.S_ISDIR(info.st_mode):
+        raise _fail("kept folder is not a folder")
+    copy_path = folder / CONTRACT_FILE
+    receipt_path = folder / RECEIPT_FILE
+    _check_file(copy_path, CONTRACT_FILE)
+    _check_file(receipt_path, RECEIPT_FILE)
+    try:
+        receipt = yaml.safe_load(_read_bounded(receipt_path))
+    except (OSError, yaml.YAMLError, ValueError, RecursionError):
+        raise _fail("receipt is not readable") from None
+    if not isinstance(receipt, dict):
+        raise _fail("receipt is not a mapping")
+    if any(key not in receipt for key in RECEIPT_KEYS):
+        raise _fail("receipt lacks a key")
+    if receipt["dispatch_id"] != dispatch:
+        raise _fail("receipt names another dispatch")
+    try:
+        copy = _read_bounded(copy_path)
+    except OSError:
+        raise _fail(f"{CONTRACT_FILE} is missing") from None
+    if hashlib.sha256(copy).hexdigest() != receipt["sha256"]:
+        raise _fail("copy hash differs from the receipt")
+    original_path = receipt["source_path"]
+    if not isinstance(original_path, str):
+        raise _fail("receipt source_path is not a string")
+    try:
+        original = _read_bounded(Path(original_path))
+    except OSError:
+        raise _fail("original is missing") from None
+    if hashlib.sha256(original).hexdigest() != receipt["sha256"]:
+        raise _fail("original changed after admit")
+
+
 @click.group("contract")
 def contract_group() -> None:
     """Keep worker return contracts for the sweep."""
@@ -113,16 +181,33 @@ def contract_group() -> None:
     default=None,
     help="Orca task id, recorded in the receipt (optional).",
 )
+@click.option(
+    "--check",
+    "check",
+    is_flag=True,
+    help="Read-only gate for the coordinator: exit 0 only when the kept copy and its receipt are sound. Run it before removing the worktree. A pass is necessary and not sufficient for the sweep to accept the copy.",
+)
 def keep(
     dispatch: str | None,
     run: str | None,
     source: str | None,
     root: str | None,
     task: str | None,
+    check: bool,
 ) -> None:
     """Copy a worker's return contract and a receipt into .dev/run-contracts/<dispatch id>/."""
     root_path = _check_root(root)
     click.echo(f"root: {root_path}")
+    if check:
+        if run is not None or source is not None or task is not None:
+            raise click.UsageError("--check takes only --dispatch and --root")
+        if dispatch is None:
+            raise click.UsageError("--dispatch is required")
+        if re.fullmatch(probes.DISPATCH_ID_RE, dispatch) is None:
+            raise click.UsageError("--dispatch is not a dispatch id")
+        _check_kept(root_path, dispatch)
+        click.echo("ok")
+        return
     if dispatch is None or run is None or source is None:
         raise click.UsageError("--dispatch, --run and --from are required")
     if re.fullmatch(probes.DISPATCH_ID_RE, dispatch) is None:

--- tests/cli/test_contract_keep.py: diff against the start snapshot (untracked file) ---
diff --git a/tmp/tmp0fjeshkm.old b/tests/cli/test_contract_keep.py
index 16348d956..9e479d429 100644
--- a/tmp/tmp0fjeshkm.old
+++ b/tests/cli/test_contract_keep.py
@@ -4,6 +4,7 @@ from __future__ import annotations
 
 import hashlib
 import os
+import shutil
 from pathlib import Path
 
 import pytest
@@ -240,3 +241,189 @@ def test_refuses_a_kept_path_that_is_a_symlink(root, source, tmp_path):
     assert result.exit_code != 0
     assert "symlink" in result.output
     assert list(outside.iterdir()) == []  # nothing written through the link
+
+
+# --- ``--check``: the read-only gate before a worktree is removed ---------------------------------------
+
+
+def _check(root: Path, *extra: str, dispatch: str = DISPATCH):
+    args = ["keep", "--check", "--root", str(root), "--dispatch", dispatch, *extra]
+    return CliRunner().invoke(contract_group, args)
+
+
+def _snapshot(root: Path) -> dict[str, bytes]:
+    return {
+        str(p.relative_to(root)): p.read_bytes()
+        for p in sorted((root / ".dev").rglob("*"))
+        if p.is_file()
+    }
+
+
+def test_check_passes_right_after_a_keep_and_names_the_root_first(root, source):
+    _keep(root, source)
+
+    result = _check(root)
+
+    assert result.exit_code == 0, result.output
+    lines = result.output.splitlines()
+    assert lines[0] == f"root: {root.resolve()}"
+    assert lines[-1] == "ok"
+
+
+def test_check_leaves_the_kept_folder_unchanged(root, source):
+    _keep(root, source)
+    before = _snapshot(root)
+    listing = sorted(p.name for p in _kept(root).iterdir())
+
+    _check(root)
+
+    assert _snapshot(root) == before
+    assert sorted(p.name for p in _kept(root).iterdir()) == listing
+
+
+def _drop_copy(root, source):
+    (_kept(root) / "return-contract.yaml").unlink()
+
+
+def _drop_receipt(root, source):
+    (_kept(root) / "receipt.yaml").unlink()
+
+
+def _symlink_copy(root, source):
+    copy = _kept(root) / "return-contract.yaml"
+    copy.unlink()
+    copy.symlink_to(source)
+
+
+def _symlink_receipt(root, source):
+    receipt = _kept(root) / "receipt.yaml"
+    moved = receipt.with_name("receipt.real")
+    receipt.rename(moved)
+    receipt.symlink_to(moved)
+
+
+def _symlink_folder(root, source):
+    folder = _kept(root)
+    moved = folder.with_name("ctx_aside")
+    folder.rename(moved)
+    folder.symlink_to(moved, target_is_directory=True)
+
+
+def _file_at_folder(root, source):
+    shutil.rmtree(_kept(root))
+    _kept(root).write_text("not a folder", encoding="utf-8")
+
+
+def _symlink_above(root, source):
+    runs = root / ".dev" / "run-contracts"
+    moved = root / ".dev" / "run-contracts-real"
+    shutil.move(str(runs), str(moved))
+    runs.symlink_to(moved, target_is_directory=True)
+
+
+def _receipt_without_key(root, source):
+    path = _kept(root) / "receipt.yaml"
+    data = yaml.safe_load(path.read_text(encoding="utf-8"))
+    del data["sha256"]
+    path.write_text(yaml.safe_dump(data), encoding="utf-8")
+
+
+def _receipt_other_dispatch(root, source):
+    path = _kept(root) / "receipt.yaml"
+    data = yaml.safe_load(path.read_text(encoding="utf-8"))
+    data["dispatch_id"] = "ctx_000000000002"
+    path.write_text(yaml.safe_dump(data), encoding="utf-8")
+
+
+def _change_copy(root, source):
+    copy = _kept(root) / "return-contract.yaml"
+    copy.write_bytes(copy.read_bytes() + b"# changed\n")
+
+
+def _change_original(root, source):
+    source.write_text(CONTRACT + "command: changed\n", encoding="utf-8")
+
+
+def _drop_original(root, source):
+    source.unlink()
+
+
+@pytest.mark.parametrize(
+    ("mutate", "reason"),
+    [
+        (_drop_copy, "return-contract.yaml is missing"),
+        (_drop_receipt, "receipt.yaml is missing"),
+        (_symlink_copy, "return-contract.yaml is a symlink"),
+        (_symlink_receipt, "receipt.yaml is a symlink"),
+        (_symlink_folder, "kept folder is a symlink"),
+        (_file_at_folder, "kept folder is not a folder"),
+        (_symlink_above, "a symlink above the kept folder"),
+        (_receipt_without_key, "receipt lacks a key"),
+        (_receipt_other_dispatch, "receipt names another dispatch"),
+        (_change_copy, "copy hash differs from the receipt"),
+        (_change_original, "original changed after admit"),
+        (_drop_original, "original is missing"),
+    ],
+    ids=[
+        "missing-copy",
+        "missing-receipt",
+        "symlinked-copy",
+        "symlinked-receipt",
+        "symlinked-folder",
+        "file-at-folder-path",
+        "symlink-above",
+        "receipt-missing-key",
+        "receipt-other-dispatch",
+        "changed-copy",
+        "changed-original",
+        "missing-original",
+    ],
+)
+def test_check_fails_with_its_own_reason(root, source, mutate, reason):
+    _keep(root, source)
+    mutate(root, source)
+
+    result = _check(root)
+
+    assert result.exit_code != 0
+    assert f"contract keep --check failed: {reason}" in result.output
+
+
+def test_check_fails_when_the_kept_folder_is_missing(root):
+    result = _check(root)
+
+    assert result.exit_code != 0
+    assert "kept folder is missing" in result.output
+
+
+def test_check_with_a_run_option_is_a_usage_error(root, source):
+    _keep(root, source)
+
+    result = _check(root, "--run", RUN)
+
+    assert result.exit_code == 2
+    assert "--check takes only --dispatch and --root" in result.output
+
+
+@pytest.mark.parametrize("flag", ["--from", "--task"])
+def test_check_with_from_or_task_is_a_usage_error(root, source, flag):
+    result = _check(root, flag, str(source))
+
+    assert result.exit_code == 2
+
+
+@pytest.mark.parametrize("bad", ["..", "ctx_zzz", "../ctx_000000000001"])
+def test_check_validates_the_dispatch_id_before_building_a_path(root, bad):
+    result = _check(root, dispatch=bad)
+
+    assert result.exit_code == 2
+    assert "not a dispatch id" in result.output
+
+
+def test_check_needs_a_dispatch(root):
+    result = CliRunner().invoke(
+        contract_group, ["keep", "--check", "--root", str(root)]
+    )
+
+    assert result.exit_code == 2
+    assert "--dispatch is required" in result.output


Codegraph context
index_state: fresh
checked_at: 2026-12-04T07:32:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-954
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-954
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the --check mode is inside the existing keep command of src/superclaude/cli/contract.py (Task 2); it reads RECEIPT_KEYS, RUN_CONTRACTS_DIR, CONTRACT_FILE and RECEIPT_FILE from src/superclaude/cli/sweep/models.py and DISPATCH_ID_RE and CONTRACT_LIMIT from src/superclaude/cli/sweep/probes.py. Nothing else calls it; the main CLI registration is Task 4 and the coordinator rule text is Task 9, so neither belongs to this task.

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
