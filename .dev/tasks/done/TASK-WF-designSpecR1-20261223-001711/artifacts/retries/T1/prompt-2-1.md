bcc8f8f32b58abe114cc8347907ab7dad25389ef
Review one task for spec compliance.

Task brief: 
## Task 1: Add the progress JSON Schema file

Create `src/superclaude/contracts/progress.schema.json` (the folder `src/superclaude/contracts/` holds only `__init__.py` today) and its schema tests in a new file `tests/test_progress.py`. The schema is JSON Schema draft-07, the dialect that `tests/observe/test_snapshot_schema.py` already validates with `Draft7Validator` from the installed `jsonschema` package. Its description carries the words "PROPOSED, not an Orca contract". Define the fields exactly as the table in section 3.2 of `./source.md`: root `schemaVersion` (const 1), `producer {name, version}`, `projectKey`, `revision`, `generatedAt`, `observedAt`, `coverage`; `project` with the worktree counts, `tasks {total, complete, open, blocked, ruled}` and `stageCounts`; `worktrees[]` with `worktreeKey`, `label`, `active` (boolean or null), `stage {word, index, of}`, `basis`, `signals {retries, lastChangeAt}`, `steps[]`, `packages[]` and a `reason` (D-007: a closed enum of exactly `unread`, `no-evidence`, `unscanned-budget`, `worktree-not-readable`, `git-filter-blocked`, and the two stage reasons `package-unbound` and `stage-unreadable` (R1:F3), or null; the first five are set only on an unknown row, the two stage reasons on a row whose stage index is null (R1:F3), and no free text is published; the existing unscanned texts map as `worktree not readable` to `worktree-not-readable`, the time-budget text to `unscanned-budget` and the git filter text to `git-filter-blocked`); `packages[]` with `tasks` (object or null) and `spec` (object or null). Producer objects are closed (`additionalProperties: false`); `state`, `phase`, `reason` and `stage.index` are closed enums as listed in the section; no percent field exists.

Covers: REQ-1099006

Acceptance criteria:
- T1.AC1: `src/superclaude/contracts/progress.schema.json` parses as JSON and is itself a valid draft-07 schema (`Draft7Validator.check_schema` passes).
- T1.AC2: A minimal valid document built by hand in `tests/test_progress.py` validates; the same document with an unknown top-level key, with `schemaVersion` 2, with an unknown `state` value, and with a stored `percent` field each fail validation.
- T1.AC3: A package with `tasks` null and a `reason` validates, so unknown is null plus a reason and never a guessed number; a `worktrees[]` entry with `reason` `unread` validates and one with a free text reason fails (D-007).
- T1.AC4: The schema file names no report entry, no work report skill and no Orca session id anywhere in its text (a test greps its text for those words).
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: bcc8f8f32b58abe114cc8347907ab7dad25389ef
Diff against the start snapshot: 
diff --git a/src/superclaude/contracts/progress.schema.json b/src/superclaude/contracts/progress.schema.json
new file mode 100644
index 000000000..bc4a2936b
--- /dev/null
+++ b/src/superclaude/contracts/progress.schema.json
@@ -0,0 +1,158 @@
+{
+  "$schema": "http://json-schema.org/draft-07/schema#",
+  "title": "Progress document (worktree and project task progress)",
+  "description": "PROPOSED, not an Orca contract. One versioned, source-agnostic progress object that the sweep publishes beside its session rows. It carries facts (counts, states, reasons), never a percent, a glyph or a file path. Unknown is JSON null plus a reason. Producer objects are closed; a consumer validates only the fields it knows. Within schemaVersion 1 a reviewed edit may add an optional field; removing, renaming or retyping a field, adding a required field or adding a value to a closed enum needs schemaVersion 2.",
+  "type": "object",
+  "additionalProperties": false,
+  "required": ["schemaVersion", "producer", "projectKey", "revision", "generatedAt", "observedAt", "coverage", "project", "worktrees"],
+  "properties": {
+    "schemaVersion": {"const": 1},
+    "producer": {
+      "type": "object",
+      "additionalProperties": false,
+      "required": ["name", "version"],
+      "properties": {
+        "name": {"type": "string"},
+        "version": {"type": "string"}
+      }
+    },
+    "projectKey": {"type": "string"},
+    "revision": {"type": "string"},
+    "generatedAt": {"type": "string"},
+    "observedAt": {"type": "string"},
+    "coverage": {"enum": ["complete", "partial"]},
+    "project": {
+      "type": "object",
+      "additionalProperties": false,
+      "required": ["activeWorktrees", "unknownWorktrees", "omittedWorktrees", "finishedOrIdleWorktrees", "tasks", "stageCounts"],
+      "properties": {
+        "activeWorktrees": {"type": "integer", "minimum": 0},
+        "unknownWorktrees": {"type": "integer", "minimum": 0},
+        "omittedWorktrees": {"type": "integer", "minimum": 0},
+        "finishedOrIdleWorktrees": {"type": "integer", "minimum": 0},
+        "tasks": {
+          "type": "object",
+          "additionalProperties": false,
+          "required": ["total", "complete", "open", "blocked", "ruled"],
+          "properties": {
+            "total": {"type": "integer", "minimum": 0},
+            "complete": {"type": "integer", "minimum": 0},
+            "open": {"type": "integer", "minimum": 0},
+            "blocked": {"type": "integer", "minimum": 0},
+            "ruled": {"type": "integer", "minimum": 0}
+          }
+        },
+        "stageCounts": {
+          "type": "object",
+          "additionalProperties": {"type": "integer", "minimum": 0}
+        }
+      }
+    },
+    "worktrees": {
+      "type": "array",
+      "items": {
+        "type": "object",
+        "additionalProperties": false,
+        "required": ["worktreeKey", "label", "active", "stage", "basis", "signals", "steps", "packages"],
+        "properties": {
+          "worktreeKey": {"type": "string"},
+          "label": {"type": "string"},
+          "active": {"type": ["boolean", "null"]},
+          "stage": {
+            "type": "object",
+            "additionalProperties": false,
+            "required": ["word", "index", "of"],
+            "properties": {
+              "word": {"type": ["string", "null"]},
+              "index": {"enum": [1, 2, 3, null]},
+              "of": {"const": 3}
+            }
+          },
+          "basis": {"type": "string"},
+          "signals": {
+            "type": "object",
+            "additionalProperties": false,
+            "required": ["retries", "lastChangeAt"],
+            "properties": {
+              "retries": {"type": "integer", "minimum": 0},
+              "lastChangeAt": {"type": ["string", "null"]}
+            }
+          },
+          "steps": {
+            "type": "array",
+            "items": {
+              "type": "object",
+              "additionalProperties": false,
+              "required": ["name", "state"],
+              "properties": {
+                "name": {"type": "string"},
+                "state": {"enum": ["present", "absent"]}
+              }
+            }
+          },
+          "packages": {
+            "type": "array",
+            "items": {
+              "type": "object",
+              "additionalProperties": false,
+              "required": ["packageKey", "planRevision", "sourceRevision", "inputRevision", "stage", "phase", "state", "reason", "tasks", "spec"],
+              "properties": {
+                "packageKey": {"type": "string"},
+                "planRevision": {"type": ["string", "null"]},
+                "sourceRevision": {"type": ["string", "null"]},
+                "inputRevision": {"type": ["string", "null"]},
+                "stage": {
+                  "type": "object",
+                  "additionalProperties": false,
+                  "required": ["index", "of"],
+                  "properties": {
+                    "index": {"enum": [1, 2, 3, null]},
+                    "of": {"const": 3}
+                  }
+                },
+                "phase": {"enum": ["not-started", "running", "blocked", "awaiting-final", "complete", "archived"]},
+                "state": {"enum": ["ok", "unknown", "conflict", "error"]},
+                "reason": {
+                  "enum": [
+                    "plan-changed", "source-changed", "ledger-over-bound", "ledger-truncated", "ledger-nonconforming",
+                    "orphan-complete", "package-unbound", "stage-unreadable", "duplicate-task-id", "unknown-task-id",
+                    "unsupported-plan", null
+                  ]
+                },
+                "tasks": {
+                  "type": ["object", "null"],
+                  "additionalProperties": false,
+                  "required": ["total", "complete", "open", "blocked", "ruled", "retrying", "unstarted"],
+                  "properties": {
+                    "total": {"type": "integer", "minimum": 0},
+                    "complete": {"type": "integer", "minimum": 0},
+                    "open": {"type": "integer", "minimum": 0},
+                    "blocked": {"type": "integer", "minimum": 0},
+                    "ruled": {"type": "integer", "minimum": 0},
+                    "retrying": {"type": "integer", "minimum": 0},
+                    "unstarted": {"type": "integer", "minimum": 0}
+                  }
+                },
+                "spec": {
+                  "type": ["object", "null"],
+                  "additionalProperties": false,
+                  "required": ["completed", "total"],
+                  "properties": {
+                    "completed": {"type": "integer", "minimum": 0},
+                    "total": {"type": "integer", "minimum": 0}
+                  }
+                }
+              }
+            }
+          },
+          "reason": {
+            "enum": [
+              "unread", "no-evidence", "unscanned-budget", "worktree-not-readable", "git-filter-blocked",
+              "package-unbound", "stage-unreadable", null
+            ]
+          }
+        }
+      }
+    }
+  }
+}

diff --git a/tests/test_progress.py b/tests/test_progress.py
new file mode 100644
index 000000000..d62fd0b4d
--- /dev/null
+++ b/tests/test_progress.py
@@ -0,0 +1,171 @@
+"""Tests for the progress contract: schema file and pure producer (issue 1099)."""
+
+from __future__ import annotations
+
+import copy
+import json
+from pathlib import Path
+
+import pytest
+from jsonschema import Draft7Validator
+
+REPO = Path(__file__).resolve().parents[1]
+SCHEMA_PATH = REPO / "src" / "superclaude" / "contracts" / "progress.schema.json"
+
+
+# --------------------------------------------------------------------------- Task 1: schema
+
+
+def _schema() -> dict:
+    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
+
+
+def _example() -> dict:
+    """A minimal valid document, built by hand."""
+    return {
+        "schemaVersion": 1,
+        "producer": {"name": "superclaude sweep", "version": "example"},
+        "projectKey": "example-project",
+        "revision": "facts-7",
+        "generatedAt": "2026-12-22T20:00:01Z",
+        "observedAt": "2026-12-22T20:00:00Z",
+        "coverage": "complete",
+        "project": {
+            "activeWorktrees": 2,
+            "unknownWorktrees": 0,
+            "omittedWorktrees": 0,
+            "finishedOrIdleWorktrees": 0,
+            "tasks": {"total": 4, "complete": 2, "open": 2, "blocked": 1, "ruled": 0},
+            "stageCounts": {"spec": 1, "implement": 1},
+        },
+        "worktrees": [
+            {
+                "worktreeKey": "example-spec",
+                "label": "example-spec",
+                "active": True,
+                "stage": {"word": "spec", "index": 1, "of": 3},
+                "basis": "artifact-presence",
+                "signals": {"retries": 0, "lastChangeAt": None},
+                "steps": [
+                    {"name": "seed-brief", "state": "present"},
+                    {"name": "merged-requirements", "state": "absent"},
+                ],
+                "packages": [],
+            },
+            {
+                "worktreeKey": "example-impl",
+                "label": "example-impl",
+                "active": True,
+                "stage": {"word": "implement", "index": 2, "of": 3},
+                "basis": "ledger+plan",
+                "signals": {"retries": 0, "lastChangeAt": None},
+                "steps": [],
+                "packages": [
+                    {
+                        "packageKey": "example-package",
+                        "planRevision": "plan-a",
+                        "sourceRevision": "source-a",
+                        "inputRevision": "inputs-b",
+                        "stage": {"index": 2, "of": 3},
+                        "phase": "running",
+                        "state": "ok",
+                        "reason": None,
+                        "tasks": {
+                            "total": 4,
+                            "complete": 2,
+                            "open": 2,
+                            "blocked": 1,
+                            "ruled": 0,
+                            "retrying": 0,
+                            "unstarted": 0,
+                        },
+                        "spec": None,
+                    }
+                ],
+            },
+        ],
+    }
+
+
+def _errors(doc: object) -> list[str]:
+    return sorted(e.message for e in Draft7Validator(_schema()).iter_errors(doc))
+
+
+def test_schema_file_parses_and_is_a_valid_draft7_schema() -> None:
+    schema = _schema()
+    Draft7Validator.check_schema(schema)
+    assert schema["$schema"].endswith("draft-07/schema#")
+    assert "PROPOSED, not an Orca contract" in schema["description"]
+
+
+def test_minimal_document_validates() -> None:
+    assert _errors(_example()) == []
+
+
+@pytest.mark.parametrize(
+    "mutate",
+    [
+        lambda d: d.update({"surprise": 1}),
+        lambda d: d.update({"schemaVersion": 2}),
+        lambda d: d["worktrees"][1]["packages"][0].update({"state": "sleeping"}),
+        lambda d: d["project"].update({"percent": 50}),
+        lambda d: d["worktrees"][1]["packages"][0].update({"percent": 50}),
+        lambda d: d["worktrees"][1]["packages"][0]["tasks"].update({"percent": 50}),
+    ],
+    ids=[
+        "unknown-key",
+        "schema-version-2",
+        "unknown-state",
+        "stored-percent-project",
+        "stored-percent-package",
+        "stored-percent-tasks",
+    ],
+)
+def test_invalid_documents_fail(mutate) -> None:
+    doc = copy.deepcopy(_example())
+    mutate(doc)
+    assert _errors(doc) != []
+
+
+def test_unknown_package_is_null_plus_a_reason() -> None:
+    doc = _example()
+    pkg = doc["worktrees"][1]["packages"][0]
+    pkg.update(
+        {
+            "tasks": None,
+            "state": "unknown",
+            "reason": "ledger-truncated",
+            "phase": "not-started",
+        }
+    )
+    assert _errors(doc) == []
+    pkg["phase"] = None
+    assert _errors(doc) != [], "phase is a closed enum and never null"
+
+
+def test_worktree_reason_is_a_closed_enum() -> None:
+    doc = _example()
+    row = doc["worktrees"][0]
+    row.update({"active": None, "reason": "unread"})
+    assert _errors(doc) == []
+    row["reason"] = "the git call took too long"
+    assert _errors(doc) != []
+    row["reason"] = None
+    assert _errors(doc) == []
+
+
+def test_schema_text_names_no_report_entry_work_report_or_session_id() -> None:
+    text = (
+        SCHEMA_PATH.read_text(encoding="utf-8")
+        .lower()
+        .replace("-", " ")
+        .replace("_", " ")
+    )
+    for banned in (
+        "report entry",
+        "report entries",
+        "work report",
+        "session id",
+        "sessionid",
+    ):
+        assert banned not in text, banned


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor; no dependents beyond the diff were listed.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/contracts/progress.schema.json b/src/superclaude/contracts/progress.schema.json
index 354e3e556..bc4a2936b 100644
--- a/src/superclaude/contracts/progress.schema.json
+++ b/src/superclaude/contracts/progress.schema.json
@@ -110,7 +110,7 @@
                     "of": {"const": 3}
                   }
                 },
-                "phase": {"enum": ["not-started", "running", "blocked", "awaiting-final", "complete", "archived", null]},
+                "phase": {"enum": ["not-started", "running", "blocked", "awaiting-final", "complete", "archived"]},
                 "state": {"enum": ["ok", "unknown", "conflict", "error"]},
                 "reason": {
                   "enum": [
diff --git a/tests/test_progress.py b/tests/test_progress.py
index e34d63605..d62fd0b4d 100644
--- a/tests/test_progress.py
+++ b/tests/test_progress.py
@@ -131,9 +131,16 @@ def test_unknown_package_is_null_plus_a_reason() -> None:
     doc = _example()
     pkg = doc["worktrees"][1]["packages"][0]
     pkg.update(
-        {"tasks": None, "state": "unknown", "reason": "ledger-truncated", "phase": None}
+        {
+            "tasks": None,
+            "state": "unknown",
+            "reason": "ledger-truncated",
+            "phase": "not-started",
+        }
     )
     assert _errors(doc) == []
+    pkg["phase"] = None
+    assert _errors(doc) != [], "phase is a closed enum and never null"
 
 
 def test_worktree_reason_is_a_closed_enum() -> None:

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/contracts/progress.schema.json:113 anchor="closed enums as listed in the section" chk=n,n,n,y family=phase-enum-widened fix=remove null from the package phase enum so it is exactly not-started, running, blocked, awaiting-final, complete, archived; change the unknown-package test at tests/test_progress.py:134 to keep a valid phase string instead of None covers="closed enums as listed in the section" first=A1 origin=new: The package phase enum adds null, which the task and source section 3.2 line 118 do not list; the producer signature types phase as str. The unknown-package test sets phase None and hides the widening.

Saved-probe re-check hit locations (may be empty): 
src/superclaude/contracts/progress.schema.json:98
src/superclaude/contracts/progress.schema.json:113
tests/test_progress.py:70
tests/test_progress.py:138
tests/test_progress.py:142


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
