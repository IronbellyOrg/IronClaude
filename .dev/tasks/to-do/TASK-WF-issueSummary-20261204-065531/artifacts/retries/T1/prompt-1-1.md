e0943f1c5240f5e621f3f1b182742f4a3c3c3761
Review one task for spec compliance.

Task brief: ## Task 1: Add the shared names, the kept-copy marker and the shared status helper

Edit `src/superclaude/cli/sweep/models.py` (the stdlib-only module that holds `CONTRACT_FILE` and `WC4_KEYS`, so the writer and the reader cannot drift): add the constants `RUN_CONTRACTS_DIR = ".dev/run-contracts"`, `RECEIPT_FILE = "receipt.yaml"` and `RECEIPT_KEYS`, the tuple `("dispatch_id", "run_id", "task_id", "source_path", "sha256", "source_mtime_ns", "kept_at", "admitted_status")`; add one field with a default as the last field of the frozen dataclass `ContractRecord`: `kept_dispatch: str | None = None`, the dispatch id a kept copy was read for, None for an original.

Edit `src/superclaude/cli/sweep/probes.py`: next to `_yaml_top` (line 824) add the public helper `contract_status(text: str) -> str | None`. It returns the stripped `worker_status` only when `_yaml_top(text)` is a mapping and `worker_status` is a non-empty string, and None for invalid YAML, a non-mapping, a missing, empty or non-string status. It never raises. Both the writer (Task 2) and the reader (Task 5) use this one helper, so they cannot disagree about what a usable status is. Leave `_contract_from_text` unchanged.

Dependents that must keep working unchanged: `_contract_from_text` in probes.py; `_contract_for`, `_rule_finished`, `_blocked_contract`, `_health`, `_result`, `policy_of` and `contract_problems` in `src/superclaude/cli/sweep/classify.py`; the contract read at `src/superclaude/cli/sweep/report.py` line 179; the `ContractRecord(...)` constructions in `tests/sweep/test_report.py` and the `contract(...)` helper at `tests/sweep/test_classify.py` line 157.

Add tests for `contract_status` to `tests/sweep/test_probes_allowlist.py`: valid mapping with a padded status returns the stripped string; invalid YAML, a list document, a scalar document, a missing key, an empty string and a non-string status each return None.

Acceptance criteria:
T1.AC1: `models.RUN_CONTRACTS_DIR`, `models.RECEIPT_FILE` and `models.RECEIPT_KEYS` exist with the values above, and `ContractRecord(Path("x"), "succeeded").kept_dispatch is None`.
T1.AC2: `probes.contract_status` returns the stripped status for a usable contract and None in each of the six listed cases.
T1.AC3: `uv run pytest tests/sweep/ -q` passes with no edit to any existing test, which shows every dependent above still constructs and reads `ContractRecord`; `models.py` still imports only the standard library and `.scope`.
Global constraints: - Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- Route: this plan was built through `/sc:workflow` from the issue summary. The summary's own route line names `/sc:design`, and the saved issue names `/sc:workflow`; no design document exists, so every design choice is stated inside a task, and the owner decisions below are listed for confirmation.
- Reading of "the sweep writes no file": the sweep writes no file except the reports it already publishes under `.dev/sweeps/` (the report, its JSON pair, `latest.json` and the history trim), and the new fallback writes nothing. The issue's acceptance wording is literally unmeetable by any sweep run, so this is the plan's reading and is flagged for the owner.
- The sweep stays read-only apart from that publication. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (the test `test_probes_source_holds_no_write_verb_even_as_a_string` checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file; the Run id is also taken from Orca. No kept copy is ever written under `.dev/issues/` or `.dev/tasks/`; files a plan task writes under its own `./artifacts/` folder are plan artifacts and are not kept copies.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`); a worktree-gone contract with no kept-copy folder still yields the source row `unscanned: worktree removed: contract gone`; a live original always wins over a copy; the guard-refused rule of `_rule_finished` is unchanged.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects. The sentence at line 292 and the guard sentence at line 293 stay byte-identical.
- Files under `.claude/` are generated copies and are never edited; edit only under `src/superclaude/`, `tests/`, `docs/memory/` if a skill writes there, and the repository root file `.gitignore`.
- Decisions this plan makes and flags for the owner: the slack between `dispatch_ended` and `kept_at` (Task 6 stops blocked until the owner states it); the reading of "writes no file" above; a kept `partial` copy with an Orca outcome of `partial` is treated as a conflict (the source is silent, Task 7); a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check` (Task 9); and a second Orca Run for the live check, which the executor never creates and only the owner decides in chat (Task 10; src/superclaude/core/WORKER-CONTRACT.md lines 95 to 99 allow one Run per project, B2).
Start sha: e0943f1c5240f5e621f3f1b182742f4a3c3c3761
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index 50e097184..b60cef6d0 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -33,6 +33,20 @@ WC4_KEYS = (
     "blocked_question",
     "reason",
 )
+# Kept return contracts (issue 954): the folder under the Coordinator checkout, the receipt file name
+# and the receipt keys. The writer (``cli/contract.py``) and the sweep reader share them, so they cannot drift.
+RUN_CONTRACTS_DIR = ".dev/run-contracts"
+RECEIPT_FILE = "receipt.yaml"
+RECEIPT_KEYS = (
+    "dispatch_id",
+    "run_id",
+    "task_id",
+    "source_path",
+    "sha256",
+    "source_mtime_ns",
+    "kept_at",
+    "admitted_status",
+)
 REPORT_DIR_RE = re.compile(
     r"--(?:report-dir|output-dir|output)[ =]+"
     r"(?:\"([^\"]+)\"|'([^']+)'|([^\s'\"`]+))"  # a quoted value is taken whole
@@ -183,6 +197,8 @@ class ContractRecord:
     mtime: datetime | None = None
     # The WC4_KEYS the file holds, sorted; None = not observed (never flagged for a missing key).
     keys_present: tuple[str, ...] | None = None
+    # The dispatch id a kept copy was read for; None for an original contract.
+    kept_dispatch: str | None = None
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 55b909b7a..fdc50ff0e 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -836,6 +836,20 @@ def _yaml_top(text: str) -> dict[str, object]:
     return data if isinstance(data, dict) else {}
 
 
+def contract_status(text: str) -> str | None:
+    """The stripped ``worker_status`` of a usable contract, else None.
+
+    Usable means a real mapping whose ``worker_status`` is a non-empty string. Invalid YAML, a
+    non-mapping, or a missing, empty or non-string status gives None. Never raises. The writer
+    (``cli/contract.py``) and the kept-copy reader both use this one helper, so they cannot
+    disagree about what a usable status is.
+    """
+    status = _yaml_top(text).get("worker_status")
+    if not isinstance(status, str):
+        return None
+    return status.strip() or None
+
+
 def _contract_from_text(
     path: Path, text: str, mtime: datetime | None = None
 ) -> ContractRecord:
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 2ad47e182..b263ae3df 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -3457,3 +3457,54 @@ def test_worker_show_dispatch_times_missing_or_bad(dispatch):
     assert obs.dispatch_started is None
     assert obs.dispatch_ended is None
     assert obs.dispatch == DISPATCH
+
+
+# --- Issue 954, Task 1: the shared status helper and the shared kept-copy names -------------------
+
+
+def test_contract_status_returns_the_stripped_status_of_a_usable_contract():
+    assert probes.contract_status("worker_status: '  succeeded  '\n") == "succeeded"
+    assert probes.contract_status("worker_status: blocked\nreason: x\n") == "blocked"
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "worker_status: [unclosed\n",  # invalid YAML
+        "- worker_status: succeeded\n",  # a list document
+        "just a scalar\n",  # a scalar document
+        "reason: no status here\n",  # a missing key
+        "worker_status: ''\n",  # an empty string
+        "worker_status: 7\n",  # a non-string status
+        "worker_status: '   '\n",  # blank after the strip
+    ],
+    ids=[
+        "invalid-yaml",
+        "list-document",
+        "scalar-document",
+        "missing-key",
+        "empty-string",
+        "non-string",
+        "blank-string",
+    ],
+)
+def test_contract_status_is_none_for_everything_else(text):
+    assert probes.contract_status(text) is None
+
+
+def test_kept_copy_names_are_shared_and_a_record_defaults_to_an_original():
+    from superclaude.cli.sweep import models
+
+    assert models.RUN_CONTRACTS_DIR == ".dev/run-contracts"
+    assert models.RECEIPT_FILE == "receipt.yaml"
+    assert models.RECEIPT_KEYS == (
+        "dispatch_id",
+        "run_id",
+        "task_id",
+        "source_path",
+        "sha256",
+        "source_mtime_ns",
+        "kept_at",
+        "admitted_status",
+    )
+    assert models.ContractRecord(Path("x"), "succeeded").kept_dispatch is None


Codegraph context
index_state: fresh
checked_at: 2026-12-04T07:32:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-954
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-954
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: ContractRecord is constructed in src/superclaude/cli/sweep/probes.py (_contract_from_text), tests/sweep/test_classify.py (contract helper at line 152) and tests/sweep/test_report.py; classify.py and report.py read ContractRecord fields. The new field has a default and is last, so every existing constructor call stays valid. contract_status is new; _yaml_top has one caller, _contract_from_text, which is unchanged.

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
