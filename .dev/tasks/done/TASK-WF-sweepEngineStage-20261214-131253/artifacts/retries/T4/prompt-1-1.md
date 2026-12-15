80de4f0ee2822745badebd5cadf3185993685b05
Review one task for spec compliance.

Task brief: ## Task 4: Hand the parsed sweep payload on and pin the watcher's field list

Depends on: Task 3

In src/superclaude/cli/sweep/module.py change `SweepModule.output` so its `ModuleOutput.payload` also carries `sweep`, the parsed JSON of this tick's scan, whether or not a report pair was published (DA-2, N1). In src/superclaude/cli/sweep/contract.py add `WATCH_CONSUMED_FIELDS`, the list of fields of the JSON built by `to_json` in src/superclaude/cli/sweep/report.py that the watcher reads: `schema_version`, `observed_at`, `window`, `scope.root`, `scope.runs`, `rows[].row_id`, `rows[].class`, `rows[].waiting_kind`, `rows[].rule`, `rows[].policy`, `rows[].person_started`, `rows[].notes`, `rows[].detail.dimensions.result`, `sources[].name`, `sources[].unscanned`, `ask_coverage.complete`; the executor confirms each name against `to_json` and `_ask_coverage` before pinning it. `WATCH_CONSUMED_FIELDS` keeps `observed_at` for the watcher; a second name, `QUIET_FINGERPRINT_FIELDS`, in the same file is that list without `observed_at` and is pinned by the same mutation test (B1). The quiet list may be shorter than that by the fields the stability test of Task 5 removes, and the mutation test pins that it is a subset of the watch list without `observed_at` (F3). Add tests/sweep/test_watch_contract.py in the style of tests/sweep/test_relay_contract.py (a table where renaming a listed field in `to_json` fails the test).

Acceptance criteria:
- T4.AC1: A test shows that on a tick that publishes a pair (N1) `payload["sweep"]` equals the parsed text of the published report JSON, and `report_path` and `stderr_lines` are unchanged.
- T4.AC2: `uv run pytest tests/sweep -q` passes; any existing test that pinned the exact payload keys is updated and named in the task result.
- T4.AC3: `uv run pytest tests/sweep/test_watch_contract.py -q` passes and fails when a listed field is renamed in `to_json` (shown by a mutation case in the test).
Global constraints: Design answers (decided here so each task can stand alone; the owner can overrule any of them at plan review):

- DA-1 Hand-off between modules. `ModuleSpec` (src/superclaude/cli/engine/contract.py) gains `needs: tuple[str, ...] = ()`. `ModuleContext` gains `upstream: Mapping[str, ModuleOutput]`, empty by default. The worker (`main` and `run_attempt` in src/superclaude/cli/engine/worker.py) runs the due modules in registry order and gives a module the `ModuleOutput` of each module it needs, only when that module ended `success` or `degraded`. A module with `needs` is due exactly in a tick where every need was due and ran; its own cadence is not used. `--module NAME` runs NAME and its needs. A payload stays in worker memory and is never written to `state.json`.
- DA-2 Sweep payload. `SweepModule.output` (src/superclaude/cli/sweep/module.py) adds the parsed sweep JSON of this tick's scan to its `ModuleOutput.payload` under the key `sweep`, whether or not a report pair was published (N1), next to the existing `report_path` and `stderr_lines`. On a quiet tick `payload["sweep"]["report_path"]` is the path of the newest pair that exists, the same path `latest.json` is rewritten with (P7).
- DA-3 Quiet tick rule (FU-2). It applies only on the engine tick path (`SweepModule.output`); `superclaude sweep run` and `superclaude asks relay` keep publishing a report pair on every run. A tick is quiet when the fingerprint of the fields in `QUIET_FINGERPRINT_FIELDS` (the `WATCH_CONSUMED_FIELDS` list minus `observed_at` (Task 4 and the Task 5 stability test may shorten it; N5), which changes on every tick) equals the fingerprint stored with the last published pair and that pair is under 30 minutes old. On a quiet tick no `.md` or `.json` pair is written, `latest.json` is still rewritten in place with the `report_path` of the newest pair that exists, and `_trim_history` never removes the newest pair.
- DA-4 The watcher module. Name `coord_watch`, package src/superclaude/cli/coord_watch/, `SPEC.trigger` `engine-tick`, `cadence_s` 300, `timeout_s` 60 (F1), `needs=("sweep",)`, an allowlist of exactly one Orca template (the send) and no git template, registered third in `MODULES` of src/superclaude/cli/engine/registry.py. The tick budget stays inside the engine rule: 100 + 60 + 30 = 190 seconds, below 240 (F1).
- DA-5 Target Run. The watcher sends to the one Run in the sweep payload `scope.runs`. No Run or several Runs: no send, outcome `degraded` with the reason token `run_mismatch`. There is no `set-run` and no `bind` verb.
- DA-6 State and health. The watcher keeps its own data in `watch.json` inside `ctx.state_dir`, written with `write_atomic` from src/superclaude/cli/engine/state.py while the tick lock is held. Its health is the engine's own record: reason tokens `send_refused`, `send_uncertain`, `run_mismatch`, `input_unusable`, `state_invalid`, `watch_degraded`, shown by `superclaude engine status`. There is no `coord-watch` command.
- DA-7 The send. One template: `orchestration send --to run:<id> --type status --subject <text> --body <text> --payload <json> --json`, checked by a `Policy` named `WATCH_SEND` before any process starts. `--from` is added only if X-006 shows Orca needs it. The event id is the first 16 hex characters of SHA-256 over the canonical JSON of root, run, epoch, seq and changes; the first body line is `[SWEEP-CHANGE] <event id>`; the payload carries `source` set to `coord-watch`, `version` set to 1, and the fields of design-spec.md section 8.4: `run`, `epoch`, `seq`, `event_id`, `kinds`, `changes`, `coverage`, `snapshot_observed_at`, and on a replacement `supersedes` and `duplicate_possible` (P4).
- DA-8 Contract Edits (merged-requirements.md section 8). Edits 1, 2, 3, 4, 6 and 9 are made as written, with `superclaude engine status` in place of `superclaude coord-watch status`. Edit 8 is made with the job named as the `coord_watch` module of `superclaude engine tick` and the host sentence "It runs from one owner-approved crontab line." Edit 7 (`set-run`) is not made, because DA-5 removes the verb; one sentence says the watcher takes the Run from the sweep report. Edit 5 is not made (see G7). Edits 2 and 8 name the ask safety net as publisher of the sweep report; both phrases are reworded to say the sweep module of the engine publishes the report that the `coord_watch` module reads in process (P5).
- DA-9 First observation. When `watch.json` is missing, the first usable observation keeps every row in the baseline silently and sends one capped `bootstrap` change holding the outstanding decisions only (rows with `waiting_kind` not null and rule not `terminal_ask`), or nothing when there are none (N3); an invalid file is not a first observation (B2). A missing `watch.json` takes that first-seed rule only when no `watch.json.invalid-*` file sits next to it (N3); when one does, the module starts a new epoch and sends one capped full-state `bootstrap` change (design-spec.md section 7.1 kind `bootstrap`) and nothing else is replayed (F2). When the bootstrap is accepted (state (b)) the module renames every `watch.json.invalid-*` sibling to `watch.json.recovered-<UTC time>` in the same folder (the bytes are kept), so a later loss of `watch.json` takes the first-seed rule and does not bootstrap again; until then the sibling stays (N1). The first-seed and recovery bootstraps are built and sent only from a complete observation (the `complete` result of Task 7, positive proof of design-spec.md section 6.3); on an incomplete tick nothing is seeded or sent and the missing state stays missing (N2). "Capped" means at most 20 lines plus "and N more" (design-spec.md section 8.4) (N4).

Owner gates. None of these is a task; this plan and `/sc:implement` never perform them. Each needs the owner's typed go in chat, and a result is recorded in the runbook table of Task 1, never in a file the owner has to write.

- G1 X-006 live send check: one real `status` message sent by a process that cron starts, outside any Orca session, to a scratch Run. It needs an owner-approved scratch Run and a temporary cron line.
- G2 Host readiness and cron install (FU-4). Preconditions observed on 2026-12-14: the installed `superclaude` on the host has no `engine` command, and the host crontab is managed and rewritten on every boot, so a hand-installed line is lost at the next boot. The owner chose route B at this gate (2026-12-14): "1347 - b for now for testing, once validated then via coder template change, needs issue made on coder project". So for testing the line and a `superclaude` that has `engine` are put on the host by hand, repeated after each boot; after validation the Coder template change carries them, tracked as IronbellyOrg/Coder#634 (G2). The first line is installed with `--module sweep`, so only the sweep runs.
- G3 Enable the wake: remove `--module sweep` from the installed line, only after G1 passed and `superclaude engine status` is healthy; then record live checks LC3 (six quiet ticks, six equal fingerprints) and LC4 (a coordinator handles one `[SWEEP-CHANGE]`).
- G4 Cutover order. The contract text says no session schedules the sweep pass, so the pull request merge, the refresh of the installed `superclaude`, G2 and G3 are one owner-run sequence; the pull request is not merged outside it.
- G5 Retire the coordinator's in-chat recurring prompt (live check LC8): done by the coordinator in its own session, outside this repository.
- G6 Push, pull request and issue writes: only the coordinator, through `/sc:pr-submit --monitor 3`, after the owner agrees.
- G7 Edit 5 (the 3 and 45 minute waits) stays held until live check LC7 passes and the owner confirms open decision OD-2.

Non-goals: the items listed under "Not in this plan" in ./source.md. No task edits anything under `.claude/`; the synced copies are produced by `make sync-dev`.
Start sha: 80de4f0ee2822745badebd5cadf3185993685b05
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/contract.py b/src/superclaude/cli/sweep/contract.py
index aece3a4e1..d1ebf0e25 100644
--- a/src/superclaude/cli/sweep/contract.py
+++ b/src/superclaude/cli/sweep/contract.py
@@ -31,3 +31,31 @@ CONSUMED_FIELDS = (
     "scope.root",
     "scope.runs",
 )
+
+# The paths of the sweep JSON that the change watcher module (``cli/coord_watch``) reads from the
+# in-process payload of the sweep module (issue 1347). Same path syntax as ``CONSUMED_FIELDS``.
+# ``tests/sweep/test_watch_contract.py`` pins each name against ``report.to_json``.
+WATCH_CONSUMED_FIELDS = (
+    "schema_version",
+    "observed_at",  # the observation identity of the watcher; it changes on every scan
+    "window",
+    "scope.root",
+    "scope.runs",
+    "rows[].row_id",
+    "rows[].class",
+    "rows[].waiting_kind",
+    "rows[].rule",
+    "rows[].policy",
+    "rows[].person_started",
+    "rows[].notes",
+    "rows[].detail.dimensions.result",
+    "sources[].name",
+    "sources[].unscanned",
+    "ask_coverage.complete",
+)
+
+# What decides whether a tick is quiet (no new report pair): the watcher's paths without
+# ``observed_at``, which differs on every tick. The stability test of Task 5 may remove a path
+# that also varies between two scans of one unchanged state; the pin only says this list is a
+# subset of ``WATCH_CONSUMED_FIELDS`` without ``observed_at``.
+QUIET_FINGERPRINT_FIELDS = tuple(p for p in WATCH_CONSUMED_FIELDS if p != "observed_at")
diff --git a/src/superclaude/cli/sweep/module.py b/src/superclaude/cli/sweep/module.py
index 64e6e622b..6f1190111 100644
--- a/src/superclaude/cli/sweep/module.py
+++ b/src/superclaude/cli/sweep/module.py
@@ -209,6 +209,8 @@ class SweepModule:
             payload={
                 "report_path": data.get("report_path"),
                 "stderr_lines": len(lines),
+                # the parsed JSON of this tick's scan, for a module that needs the sweep (issue 1347)
+                "sweep": data,
             },
             reason=reason,
             exit_code=0,
diff --git a/tests/sweep/test_watch_contract.py b/tests/sweep/test_watch_contract.py
new file mode 100644
index 000000000..0ac92e221
--- /dev/null
+++ b/tests/sweep/test_watch_contract.py
@@ -0,0 +1,198 @@
+"""The sweep JSON as the change watcher reads it (issue 1347, Task 4).
+
+``cli/sweep/contract.py`` names the paths the watcher reads (``WATCH_CONSUMED_FIELDS``) and the
+subset that decides a quiet tick (``QUIET_FINGERPRINT_FIELDS``). These tests run the real sweep
+module on a fixture with one transcript session, check that every path is in ``payload["sweep"]``
+with the type the watcher reads, and rename or delete each path in turn: the presence check of this
+file must then report exactly that path, which is the failure the contract test exists to raise.
+The payload under test is the in-process one the sweep module hands on (``ModuleOutput.payload``).
+"""
+
+from __future__ import annotations
+
+import copy
+import json
+from datetime import timedelta
+
+import pytest
+
+from superclaude.cli.sweep import commands, contract
+
+from .test_module_stages import RUN, run_module, world  # noqa: F401  (world is a fixture)
+
+SID = "00000000-0000-4000-8000-0000000000d2"
+
+
+@pytest.fixture
+def session(world):  # noqa: F811
+    """A person session whose last words are an ask, so the sweep has one row."""
+    stamp = (world.now - timedelta(minutes=10)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
+    record = {
+        "type": "assistant",
+        "uuid": "uuid-0001",
+        "sessionId": SID,
+        "timestamp": stamp,
+        "message": {
+            "role": "assistant",
+            "content": [
+                {"type": "text", "text": "Plan is ready.\n\nDECISION NEEDED: Merge it?"}
+            ],
+        },
+    }
+    world.sweep_root.transcript(
+        session_id=SID, raw=(json.dumps(record) + "\n").encode("utf-8")
+    )
+
+
+@pytest.fixture
+def module_output(world, session):  # noqa: F811
+    """The sweep module's output on that session."""
+    return run_module(world)
+
+
+@pytest.fixture
+def payload(module_output) -> dict:
+    return module_output.payload["sweep"]
+
+
+def locations(data: dict, path: str) -> list[tuple[dict, str]]:
+    """Every ``(object, key)`` the path points at; empty when a step of the path is missing."""
+    *steps, last = path.split(".")
+    nodes: list = [data]
+    for step in steps:
+        found: list = []
+        for node in nodes:
+            if step.endswith("[]"):
+                items = node.get(step[:-2]) if isinstance(node, dict) else None
+                if isinstance(items, list):
+                    found.extend(items)
+            elif isinstance(node, dict) and step in node:
+                found.append(node[step])
+        nodes = found
+    return [(n, last) for n in nodes if isinstance(n, dict) and last in n]
+
+
+def missing_fields(data: dict, paths=contract.WATCH_CONSUMED_FIELDS) -> list[str]:
+    """The presence check: the paths the payload does not carry."""
+    return [p for p in paths if not locations(data, p)]
+
+
+def delete(data: dict, path: str) -> dict:
+    mutated = copy.deepcopy(data)
+    for node, key in locations(mutated, path):
+        del node[key]
+    return mutated
+
+
+def rename(data: dict, path: str) -> dict:
+    mutated = copy.deepcopy(data)
+    for node, key in locations(mutated, path):
+        node[f"{key}_renamed"] = node.pop(key)
+    return mutated
+
+
+def _str_or_none(value) -> bool:
+    return value is None or isinstance(value, str)
+
+
+# The type the watcher reads each path as.
+TYPES = {
+    "schema_version": lambda v: isinstance(v, int) and not isinstance(v, bool),
+    "observed_at": lambda v: isinstance(v, str) and v.endswith("Z"),
+    "window": lambda v: isinstance(v, str) and v,
+    "scope.root": lambda v: isinstance(v, str) and v,
+    "scope.runs": lambda v: isinstance(v, list) and all(isinstance(r, str) for r in v),
+    "rows[].row_id": lambda v: isinstance(v, str) and v,
+    "rows[].class": lambda v: isinstance(v, str) and v,
+    "rows[].waiting_kind": _str_or_none,
+    "rows[].rule": lambda v: isinstance(v, str) and v,
+    "rows[].policy": _str_or_none,
+    "rows[].person_started": lambda v: (
+        v is None or isinstance(v, bool)
+    ),  # None: not known
+    "rows[].notes": lambda v: (
+        isinstance(v, list) and all(isinstance(n, str) for n in v)
+    ),
+    "rows[].detail.dimensions.result": _str_or_none,
+    "sources[].name": lambda v: isinstance(v, str),
+    "sources[].unscanned": _str_or_none,
+    "ask_coverage.complete": lambda v: isinstance(v, bool),
+}
+
+
+def test_every_watched_field_has_a_reader_type():
+    assert set(TYPES) == set(contract.WATCH_CONSUMED_FIELDS)
+    assert len(set(contract.WATCH_CONSUMED_FIELDS)) == len(
+        contract.WATCH_CONSUMED_FIELDS
+    )
+
+
+def test_the_payload_carries_every_watched_field_with_the_type_the_watcher_reads(
+    payload,
+):
+    assert missing_fields(payload) == []
+    for path in contract.WATCH_CONSUMED_FIELDS:
+        for node, key in locations(payload, path):
+            assert TYPES[path](node[key]), (path, node[key])
+    assert payload["rows"], "the fixture must emit at least one row"
+    assert payload["sources"], "the fixture must emit at least one source"
+
+
+@pytest.mark.parametrize("how", ["delete", "rename"])
+@pytest.mark.parametrize("path", contract.WATCH_CONSUMED_FIELDS)
+def test_a_deleted_or_renamed_watched_path_is_reported_by_the_presence_check(
+    payload, path, how
+):
+    mutated = (delete if how == "delete" else rename)(payload, path)
+
+    assert missing_fields(mutated) == [path]
+
+
+def test_the_quiet_list_is_the_watch_list_without_observed_at_or_a_subset_of_it():
+    watch = set(contract.WATCH_CONSUMED_FIELDS)
+    quiet = set(contract.QUIET_FINGERPRINT_FIELDS)
+
+    assert "observed_at" in watch
+    assert "observed_at" not in quiet
+    assert quiet <= watch - {"observed_at"}
+    assert quiet  # an empty list would make every tick quiet
+
+
+@pytest.mark.parametrize("path", contract.QUIET_FINGERPRINT_FIELDS)
+def test_a_renamed_quiet_path_is_reported_by_the_presence_check(payload, path):
+    assert missing_fields(rename(payload, path), contract.QUIET_FINGERPRINT_FIELDS) == [
+        path
+    ]
+
+
+def test_on_a_tick_that_publishes_a_pair_the_payload_equals_the_published_json(
+    world,  # noqa: F811
+    module_output,
+):
+    published = json.loads((world.sweeps / "latest.json").read_text(encoding="utf-8"))
+
+    assert module_output.payload["sweep"] == published
+    assert module_output.payload["report_path"] == published["report_path"]
+    assert module_output.payload["stderr_lines"] == 0
+    assert set(module_output.payload) == {"report_path", "stderr_lines", "sweep"}
+    assert RUN in published["scope"]["runs"]
+
+
+def test_a_key_renamed_in_to_json_fails_the_presence_check(
+    world,  # noqa: F811
+    session,
+    monkeypatch,
+):
+    """The mutation case: a rename inside the real ``to_json`` output is caught by this file."""
+    real = commands.to_json
+
+    def renamed(result, ctx, report_path):
+        data = real(result, ctx, report_path)
+        data["window_renamed"] = data.pop("window")
+        return data
+
+    monkeypatch.setattr(commands, "to_json", renamed)
+
+    out = run_module(world)
+
+    assert missing_fields(out.payload["sweep"]) == ["window"]


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
Dependents of SweepModule.output's payload not in the diff (Grep for payload["report_path"] and payload["stderr_lines"], rows read): tests/sweep/test_module_stages.py lines 208 and 248 read two keys and need no change; no code outside tests reads ModuleOutput.payload of the sweep module yet (engine/worker.py stores it in memory only). No test pins the exact key set of that payload.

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
