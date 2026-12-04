2d8590062660503c75b58ee987e940d5ca442ef4
Review one task for spec compliance.

Task brief: 
## Task 5: Fill the table header policy values from the constants block

In `src/superclaude/cli/estimate/estimate_table.py` (ET) move the block-locating loop of `definitions_hash` (lines 50 to 69) into one private helper that returns the one fenced block holding `estimate_constants` and its line span, raising `EstimateTableError` when there are zero or two such blocks. `definitions_hash` calls the helper and keeps its exact output for every input. `build` (line 78) reads the definitions text once, calls the helper, parses the block with `json.loads`, and in the `policies` dict (lines 119 to 125) sets `primary_idle_s`, `clock_end` and `range_quantiles` from the block's `estimate_constants` object instead of `None`, `None` and `list(policy["range_quantiles"]["illustration"])`. `gap_rule`, `idle_thresholds_s`, the header key set and `schema_version` "1" do not change. `range_quantiles` holds the owner range (`["p25", "p75"]` today), not the stored set. An explicit `null` is copied as `null`. `build` raises `EstimateTableError`, before anything is written (`run`, line 132, writes only after `build` returns), when: the block is missing or there are two, the JSON does not parse, there is no `estimate_constants` object, or the object lacks one of the three keys; it checks no value membership. Add one sentence to the module docstring (lines 1 to 23): "The policy values `primary_idle_s`, `clock_end` and `range_quantiles` are the owner values of the constants block at build time; claims read the live block, so an owner edit after the build leaves them stale until the next build."

Tests in `tests/estimate/test_estimate_table.py` (uses `et`, `SNAPSHOT`, `COMMIT`, `DEFINITIONS`, `SKILL`, `needs_snapshot`, `built`, `load` already defined there):
- Add `import importlib.util` and, after the constants at the top, `_LOOKUP_SPEC = importlib.util.spec_from_file_location("estimate_lookup_table_test", SKILL / "scripts" / "estimate_lookup.py")`, `lookup = importlib.util.module_from_spec(_LOOKUP_SPEC)` and `_LOOKUP_SPEC.loader.exec_module(lookup)`. In `test_header_has_exactly_the_listed_fields` (line 112) replace lines 119 to 121 with `_, owner = lookup.load_constants(str(DEFINITIONS))` followed by a loop over `("primary_idle_s", "clock_end", "range_quantiles")` asserting `header["policies"][key] == owner[key]` (T-16; the claim-side reader `lookup.load_constants`, LK line 820, is the oracle).
- Add `test_header_policies_follow_the_constants_block_of_the_definitions_file` (T-17, `@needs_snapshot`): copy `DEFINITIONS` to `tmp_path` with `primary_idle_s` 300 and `clock_end` `"close"`, run `et.run(SNAPSHOT, COMMIT, out, copy)`; the header shows 300 and `close` and its `definitions_sha256` equals that of the unchanged file.
- Add `test_build_copies_an_explicit_null` (T-18, `@needs_snapshot`): a copy with `"clock_end": null` gives `header["policies"]["clock_end"] is None`.
- Add `test_build_refuses_a_bad_constants_block_and_writes_nothing` (T-19, `@needs_snapshot`), parametrized: no block, two blocks, JSON that does not parse, no `estimate_constants` object, `clock_end` key missing: `pytest.raises(et.EstimateTableError)` around `et.run(SNAPSHOT, COMMIT, out, copy)`, and an output file written there before the call is byte-equal after it.

Acceptance criteria:
- T5.AC1: `uv run pytest tests/estimate/test_estimate_table.py -v` passes, including the unchanged hash tests (`test_constants_block_changes_leave_the_definitions_hash_unchanged` line 182, `test_definitions_hash_rule_on_a_small_text` line 196, `test_definitions_hash_needs_exactly_one_constants_block` line 210, `test_a_definition_sentence_change_changes_the_hash` line 189) and `tests/skills/test_issue_estimate_apply.py -k definitions_hash` (the twin cross-check at line 577, which compares the standalone copy at LK line 804).
- T5.AC2: `uv run pytest tests/estimate/test_estimate_table.py -v -k shipped` still passes after this task, because `SK/refs/estimate.md` is not yet edited and the shipped table file is not rebuilt here (Task 6 makes that test fail until Task 13 regenerates the table).
- T5.AC3: With the unedited constants block the built header holds `primary_idle_s` 900, `clock_end` `"merge"` and `range_quantiles` `["p25","p75"]`.
- T5.AC4: No other caller changed: `run` (line 132) and `tests/estimate/test_estimate_table.py:130` still pass.

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: 2d8590062660503c75b58ee987e940d5ca442ef4
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/estimate/estimate_table.py b/src/superclaude/cli/estimate/estimate_table.py
index 1874862f2..2081b5efd 100644
--- a/src/superclaude/cli/estimate/estimate_table.py
+++ b/src/superclaude/cli/estimate/estimate_table.py
@@ -20,6 +20,10 @@ the next fence line); remove every line from the opening fence line to the closi
 line, inclusive; encode the remaining text as UTF-8 and take its SHA-256. A text with no
 such block, or with more than one, is an error. Changing an owner value inside the block
 therefore never changes the hash.
+
+The policy values ``primary_idle_s``, ``clock_end`` and ``range_quantiles`` are the
+owner values of the constants block at build time; claims read the live block, so an
+owner edit after the build leaves them stale until the next build.
 """
 
 from __future__ import annotations
@@ -47,9 +51,8 @@ class EstimateTableError(Exception):
     """A snapshot or definitions file the table build refuses."""
 
 
-def definitions_hash(text):
-    """SHA-256 (hex) of ``text`` with the fenced block that holds ``estimate_constants`` removed."""
-    lines = text.splitlines(keepends=True)
+def _constants_span(lines):
+    """``(opening fence index, closing fence index)`` of the one block holding ``estimate_constants``."""
     blocks, opened = [], None
     for i, line in enumerate(lines):
         if not line.lstrip().startswith(FENCE):
@@ -64,11 +67,41 @@ def definitions_hash(text):
         raise EstimateTableError(
             f"expected one fenced block holding {CONSTANTS_KEY}, found {len(hits)}"
         )
-    start, end = hits[0]
+    return hits[0]
+
+
+def definitions_hash(text):
+    """SHA-256 (hex) of ``text`` with the fenced block that holds ``estimate_constants`` removed."""
+    lines = text.splitlines(keepends=True)
+    start, end = _constants_span(lines)
     kept = "".join(lines[:start] + lines[end + 1 :])
     return build_dataset.sha256_bytes(kept.encode("utf-8"))
 
 
+OWNER_POLICY_KEYS = ("primary_idle_s", "clock_end", "range_quantiles")
+
+
+def _owner_policies(text):
+    """The three owner policy values of the constants block of ``text`` (an explicit null stays null)."""
+    lines = text.splitlines(keepends=True)
+    start, end = _constants_span(lines)
+    try:
+        data = json.loads("".join(lines[start + 1 : end]))
+    except ValueError as exc:
+        raise EstimateTableError(f"the {CONSTANTS_KEY} block is not valid JSON: {exc}")
+    block = data.get(CONSTANTS_KEY) if isinstance(data, dict) else None
+    if not isinstance(block, dict):
+        raise EstimateTableError(
+            f"the {CONSTANTS_KEY} block holds no {CONSTANTS_KEY} object"
+        )
+    missing = [key for key in OWNER_POLICY_KEYS if key not in block]
+    if missing:
+        raise EstimateTableError(
+            f"the {CONSTANTS_KEY} object lacks {', '.join(missing)}"
+        )
+    return {key: block[key] for key in OWNER_POLICY_KEYS}
+
+
 def _public_repositories(manifest):
     return sorted(
         r["repository"] for r in manifest["repositories"] if r["visibility"] == "public"
@@ -83,6 +116,8 @@ def build(snapshot, source_commit, definitions=DEFINITIONS_PATH, adopted_arm=Non
     if not source_commit:
         raise EstimateTableError("--source-commit is required")
     snapshot, definitions = Path(snapshot), Path(definitions)
+    definitions_text = definitions.read_bytes().decode("utf-8")
+    owner = _owner_policies(definitions_text)
     root = snapshot.resolve().parents[1]
     policy, policy_sha, _ = build_dataset.check_policy(root)
     manifest = json.loads((snapshot / "manifest.json").read_text(encoding="utf-8"))
@@ -112,16 +147,14 @@ def build(snapshot, source_commit, definitions=DEFINITIONS_PATH, adopted_arm=Non
             "source_commit": source_commit,
             "dataset_sha256": build_dataset.sha256_bytes(dataset.read_bytes()),
             "registry_sha256": registry_sha,
-            "definitions_sha256": definitions_hash(
-                definitions.read_bytes().decode("utf-8")
-            ),
+            "definitions_sha256": definitions_hash(definitions_text),
             "repositories_covered": _public_repositories(manifest),
             "policies": {
                 "gap_rule": policy["gap_rule"]["rule"],
                 "idle_thresholds_s": built["idle_thresholds_seconds"],
-                "primary_idle_s": None,
-                "clock_end": None,
-                "range_quantiles": list(policy["range_quantiles"]["illustration"]),
+                "primary_idle_s": owner["primary_idle_s"],
+                "clock_end": owner["clock_end"],
+                "range_quantiles": owner["range_quantiles"],
             },
             "adopted_arm": adopted_arm,
         },
diff --git a/tests/estimate/test_estimate_table.py b/tests/estimate/test_estimate_table.py
index 253542120..e88efa1ad 100644
--- a/tests/estimate/test_estimate_table.py
+++ b/tests/estimate/test_estimate_table.py
@@ -3,6 +3,7 @@
 from __future__ import annotations
 
 import hashlib
+import importlib.util
 import json
 import re
 from decimal import Decimal
@@ -21,6 +22,12 @@ REGISTRY = ESTIMATION / "subsystems.json"
 SKILL = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-issue-protocol"
 DEFINITIONS = SKILL / "refs" / "estimate.md"
 SHIPPED = SKILL / "data" / "estimate-table.json"
+# The claim-side reader of the constants block: the oracle for the header policies.
+_LOOKUP_SPEC = importlib.util.spec_from_file_location(
+    "estimate_lookup_table_test", SKILL / "scripts" / "estimate_lookup.py"
+)
+lookup = importlib.util.module_from_spec(_LOOKUP_SPEC)
+_LOOKUP_SPEC.loader.exec_module(lookup)
 COMMIT = "0123456789abcdef0123456789abcdef01234567"
 HEADER_FIELDS = {
     "schema_version",
@@ -116,9 +123,9 @@ def test_header_has_exactly_the_listed_fields(built):
     assert header["schema_version"] == "1"
     assert header["source_commit"] == COMMIT
     assert header["adopted_arm"] is None
-    assert header["policies"]["primary_idle_s"] is None
-    assert header["policies"]["clock_end"] is None
-    assert header["policies"]["range_quantiles"] == ["p25", "p50", "p75"]
+    _, owner = lookup.load_constants(str(DEFINITIONS))
+    for key in ("primary_idle_s", "clock_end", "range_quantiles"):
+        assert header["policies"][key] == owner[key]  # KeyError if the block lacks it
     assert header["repositories_covered"] == ["IronbellyOrg/IronClaude"]
     manifest = json.loads((SNAPSHOT / "manifest.json").read_text())
     assert header["snapshot_date"] == manifest["raw_data_captured"]
@@ -147,6 +154,83 @@ def test_adopted_arm_option_is_recorded_in_the_header_and_defaults_to_null(
     assert load(built)["header"]["adopted_arm"] is None
 
 
+def _edited_definitions(tmp_path, change):
+    text = DEFINITIONS.read_bytes().decode("utf-8")
+    changed = change(text)
+    assert changed != text
+    copy = tmp_path / "estimate.md"
+    copy.write_bytes(changed.encode("utf-8"))
+    return copy
+
+
+@needs_snapshot
+def test_header_policies_follow_the_constants_block_of_the_definitions_file(tmp_path):
+    copy = _edited_definitions(
+        tmp_path,
+        lambda t: t.replace('"primary_idle_s": 900', '"primary_idle_s": 300').replace(
+            '"clock_end": "merge"', '"clock_end": "close"'
+        ),
+    )
+    out = tmp_path / "out.json"
+    et.run(SNAPSHOT, COMMIT, out, copy)
+    header = load(out)["header"]
+    assert header["policies"]["primary_idle_s"] == 300
+    assert header["policies"]["clock_end"] == "close"
+    # an owner edit of the block does not change the hash
+    original = DEFINITIONS.read_bytes().decode("utf-8")
+    assert header["definitions_sha256"] == et.definitions_hash(original)
+
+
+@needs_snapshot
+def test_build_copies_an_explicit_null(tmp_path):
+    copy = _edited_definitions(
+        tmp_path, lambda t: t.replace('"clock_end": "merge"', '"clock_end": null')
+    )
+    out = tmp_path / "out.json"
+    et.run(SNAPSHOT, COMMIT, out, copy)
+    assert load(out)["header"]["policies"]["clock_end"] is None
+
+
+def _no_block(text):
+    return text.replace('"estimate_constants"', '"estimate_constantz"')
+
+
+def _two_blocks(text):
+    return text + '\n```json\n{"estimate_constants": {}}\n```\n'
+
+
+def _bad_json(text):
+    return text.replace('"floor": 3,', '"floor": 3 3,')
+
+
+def _no_object(text):
+    return re.sub(
+        r"```json\n.*?\n```",
+        '```json\n{"estimate_constants": 5}\n```',
+        text,
+        count=1,
+        flags=re.S,
+    )
+
+
+def _no_clock_end(text):
+    return text.replace('    "clock_end": "merge",\n', "")
+
+
+@needs_snapshot
+@pytest.mark.parametrize(
+    "change",
+    [_no_block, _two_blocks, _bad_json, _no_object, _no_clock_end],
+)
+def test_build_refuses_a_bad_constants_block_and_writes_nothing(tmp_path, change):
+    copy = _edited_definitions(tmp_path, change)
+    out = tmp_path / "out.json"
+    out.write_bytes(b"kept")
+    with pytest.raises(et.EstimateTableError):
+        et.run(SNAPSHOT, COMMIT, out, copy)
+    assert out.read_bytes() == b"kept"
+
+
 @needs_snapshot
 def test_no_class_is_marked_thin(built):
     assert not re.search(r"thin", built.read_text(encoding="utf-8"))


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (codegraph_callers on definitions_hash and build, then Grep; call sites read): `definitions_hash` (estimate_table.py) keeps its exact output; its callers are `build` (touched file) and tests: tests/estimate/test_estimate_table.py (touched), tests/skills/test_issue_estimate_apply.py `_write_env` (line ~205) and the twin cross-check around line 577 (both ran green, not edited by this task). `build`'s callers are `run` (same file) and tests/estimate/test_estimate_table.py. `_constants_span` and `_owner_policies` are new and private to estimate_table.py; the standalone lookup script has its own `_constants_span` (estimate_lookup.py:805), which is not touched. The header policy values are not read by any claim result (the lookup reads only `idle_thresholds_s` from the header), per the plan.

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
