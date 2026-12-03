b81096248a57c483831f9c93f58e5085e094036e
Review one task for spec compliance.

Task brief: 
## Task 1: Record which WC-4 keys a parsed contract holds

Add `keys_present: tuple[str, ...] | None = None` to `ContractRecord` in `src/superclaude/cli/sweep/models.py`; `None` means key presence was not observed, so every existing construction (`ContractRecord(path=..., worker_status=...)` in `tests/sweep/`) keeps working and is never flagged for missing keys. In `_contract_from_text` in `src/superclaude/cli/sweep/probes.py`, set it to the sorted names of the top-level keys of the parsed YAML that are among the seven WC-4 keys: `worker_contract_version`, `worker_status`, `command`, `report_path`, `artifacts`, `blocked_question`, `reason`. A file that is not valid YAML or not a mapping still returns a ContractRecord with an empty tuple, so it counts as a parsed contract with every key missing, not as an unread one. Define the seven names once as a module constant in `models.py` and import it where used. A key counts as present even when its value is empty or null.

Acceptance criteria:
- `_contract_from_text` on a full contract yields `keys_present` holding all seven names; on a contract without `reason` it holds six and lacks `reason`; on non-YAML text it yields `()`.
- `read_contract`, `_contract` and `_read_contracts` in `src/superclaude/cli/sweep/probes.py` still return the same records as before for every other field; the existing tests in `tests/sweep/test_probes_allowlist.py` pass unchanged.
- A new case in `tests/sweep/test_probes_allowlist.py` covers the three inputs above.

AC ids:
T1.AC1: `_contract_from_text` on a full contract yields `keys_present` holding all seven names; on a contract without `reason` it holds six and lacks `reason`; on non-YAML text it yields `()`.
T1.AC2: `read_contract`, `_contract` and `_read_contracts` in `src/superclaude/cli/sweep/probes.py` still return the same records as before for every other field; the existing tests in `tests/sweep/test_probes_allowlist.py` pass unchanged.
T1.AC3: A new case in `tests/sweep/test_probes_allowlist.py` covers the three inputs above.
Global constraints: 
## Constraints

- Issue 792 scope only: add no module, no worker_done receiver, no duplicate-finish or identity-quarantine check, no PR, branch or regression field, and no new owner-maintained file.
- Keep the safeguards of `_contract` in `src/superclaude/cli/sweep/probes.py`: safe YAML load, path check, size limit, stable read and project scope.
- An unread contract (no ContractRecord, the group added by issue 1036) stays distinct from a parsed invalid one.
- Contract preservation after a worktree is gone belongs to issue 954 and is not taken on here.
- No live Orca run; the work is reader evidence, classification, report wiring and tests.
Start sha: b81096248a57c483831f9c93f58e5085e094036e
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/sweep/models.py b/src/superclaude/cli/sweep/models.py
index d12385620..a8bbe49a3 100644
--- a/src/superclaude/cli/sweep/models.py
+++ b/src/superclaude/cli/sweep/models.py
@@ -22,6 +22,17 @@ JSON_SCHEMA_VERSION = 1
 # Shared by ``probes`` (which reads a contract through a row's report folder) and
 # ``classify`` (which attaches that contract to the row), so the two cannot drift.
 CONTRACT_FILE = "return-contract.yaml"
+# The seven worker-contract keys of WORKER-CONTRACT.md WC-4; ``probes`` records which a file
+# holds and ``classify`` reports the missing ones.
+WC4_KEYS = (
+    "worker_contract_version",
+    "worker_status",
+    "command",
+    "report_path",
+    "artifacts",
+    "blocked_question",
+    "reason",
+)
 REPORT_DIR_RE = re.compile(
     r"--(?:report-dir|output-dir|output)[ =]+"
     r"(?:\"([^\"]+)\"|'([^']+)'|([^\s'\"`]+))"  # a quoted value is taken whole
@@ -170,6 +181,8 @@ class ContractRecord:
     command: str | None = None
     # The contract file's st_mtime (aware UTC); the Waiting (a) age uses it (SP-15).
     mtime: datetime | None = None
+    # The WC4_KEYS the file holds, sorted; None = not observed (never flagged for a missing key).
+    keys_present: tuple[str, ...] | None = None
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/sweep/probes.py b/src/superclaude/cli/sweep/probes.py
index 58ea4c806..ebf4c7d9d 100644
--- a/src/superclaude/cli/sweep/probes.py
+++ b/src/superclaude/cli/sweep/probes.py
@@ -30,6 +30,7 @@ from .models import (
     END_OF_PATH,
     SHOW_CAP_REASON,
     TIME_BUDGET_REASON,
+    WC4_KEYS,
     ContractRecord,
     OrcaObservation,
     PackageRecord,
@@ -847,6 +848,9 @@ def _contract_from_text(
         else (),
         command=scalar("command"),
         mtime=mtime,
+        # A key counts as present even when its value is empty or null; a file that is not
+        # YAML or not a mapping holds none, so it is a parsed contract with every key missing.
+        keys_present=tuple(sorted(k for k in top if k in WC4_KEYS)),
     )
 
 
diff --git a/tests/sweep/test_probes_allowlist.py b/tests/sweep/test_probes_allowlist.py
index 0fac91690..60c611c3b 100644
--- a/tests/sweep/test_probes_allowlist.py
+++ b/tests/sweep/test_probes_allowlist.py
@@ -35,7 +35,7 @@ import pytest
 
 from superclaude.cli.sweep import probes, report
 from superclaude.cli.sweep.classify import classify_all
-from superclaude.cli.sweep.models import SweepContext
+from superclaude.cli.sweep.models import WC4_KEYS, SweepContext
 
 REPO = Path(__file__).resolve().parents[2]
 SWEEP_DIR = REPO / "src" / "superclaude" / "cli" / "sweep"
@@ -2917,6 +2917,38 @@ def test_contract_fields_are_read_by_yaml_safe_load(sweep_root, text, field, exp
         assert getattr(record, field) == expected
 
 
+_FULL_WC4 = (
+    "worker_contract_version: '1'\nworker_status: succeeded\ncommand: /sc:x --unattended\n"
+    "report_path: report.md\nartifacts: []\nblocked_question:\nreason: ''\n"
+)
+
+
+@pytest.mark.parametrize(
+    "text, expected",
+    [
+        pytest.param(  # empty and null values still count as present keys
+            _FULL_WC4, tuple(sorted(WC4_KEYS)), id="all-seven-keys"
+        ),
+        pytest.param(
+            _FULL_WC4.replace("reason: ''\n", ""),
+            tuple(sorted(set(WC4_KEYS) - {"reason"})),
+            id="one-key-missing",
+        ),
+        pytest.param(  # keys outside the seven are not recorded
+            "worker_status: succeeded\nextra_key: 1\n",
+            ("worker_status",),
+            id="other-keys-ignored",
+        ),
+        pytest.param("worker_status: [unclosed\n", (), id="invalid-yaml"),
+        pytest.param("- worker_status\n- blocked\n", (), id="not-a-mapping"),
+    ],
+)
+def test_contract_records_which_wc4_keys_the_file_holds(text, expected):
+    record = probes._contract_from_text(Path("return-contract.yaml"), text)
+
+    assert record.keys_present == expected
+
+
 @pytest.mark.parametrize("budget_spent", [False, True], ids=["budget-left", "spent"])
 def test_a_changed_contract_is_re_read_only_while_the_budget_allows(
     sweep_root, patch_orca, patch_git, clock, monkeypatch, budget_spent

Codegraph context
index_state: fresh
checked_at: 2026-12-03T12:30:39Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-792
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-792
call codegraph only when index_state: fresh, never to widen scope
Dependents of changed symbols not in the touched set (Q2b, codegraph_callers and codegraph_impact depth 1, confirmed by Grep): ContractRecord gains one field with a default of None, so every existing construction (src/superclaude/cli/sweep/classify.py, tests/sweep/conftest.py, test_classify.py, test_report.py) stays valid; _contract_from_text has one caller, _contract at src/superclaude/cli/sweep/probes.py:853, which is in the touched file.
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
