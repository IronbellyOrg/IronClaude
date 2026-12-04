d97fc842e039059a3fc18d411ed22458904c9cc1
Review one task for spec compliance.

Task brief: 
## Task 1: Raise the `spec-route:` line to brainstorm when the estimate says complex

In `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` (LK) add, beside `_COMPLEXITY_LINE` (line 706) and in the style of `_TYPE_LINE` (line 707), the module constant:

```python
_ROUTE_LINE = re.compile(
    r"^- spec-route:[ \t]*(?P<value>(?P<word>[A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)?.*?)[ \t\r]*$",
    re.MULTILINE,
)
```

Add the pure function `_raise_route(text: str, written: str | None) -> str` (no I/O). It returns `text` unchanged unless all hold: `written == "complex"`; `len(_ROUTE_LINE.findall(text)) == 1` (the same count rule as `_set_line`, line 1315); the one line's `word` is not exactly `brainstorm` (case-sensitive, whole token, so `designer`, `Brainstorm` and `brainstorm-ish` are raised). When it changes, it replaces that one line through `_set_line(text, _ROUTE_LINE, raised)[0]` with
`- spec-route: brainstorm — raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: <value>)`
where the separator is space, U+2014, space, and `<value>` is the pattern's `value` group (the worker's whole old text after `- spec-route:`, outer spaces and tabs removed, copied verbatim; an empty value gives `(the worker wrote: )`). It never writes `design`, never inserts a line, never raises on zero or two route lines, and it reads no acceptance criterion. Call it in `_apply` on the line directly after `text, headline = _headline(phase, text, total, word, state)` (line 1552): `text = _raise_route(text, headline["complexity"])`. Do not change `_headline`, `RESULT_KEYS`, the `headline` dict or the record; the raise adds no output key. `_finish` (line 1568) then writes the raised text and the estimate block in one scratch-and-replace write; `apply_estimate` (line 1668) already restores the old summary bytes when `result.json` conflicts, which also undoes the raise.

Tests, written first and red, in `tests/skills/test_issue_estimate_apply.py` using the file's own `_write_env`, `_apply`, `_line`, `SUMMARY` (route line `- spec-route: design - a reason`, line 92) and `OWNERS`:
- `test_a_complex_word_raises_the_route_and_keeps_the_worker_text` (T-01), parametrized on phase 2 and 3 and on both separators (the fixture as is, and the route line changed to `design — a reason`), word `complex`: the route line equals the raised line with the fixture's old value in `(the worker wrote: ...)`, `text.count("- spec-route:") == 1` and `"spec-route: design" not in text`.
- `test_a_complex_word_leaves_a_brainstorm_route_byte_equal` (T-02), route `brainstorm - a reason`: route line byte-equal.
- `test_a_not_complex_word_never_changes_the_route` (T-03), parametrized on band 7 (`simple`) and band 1 (`medium`) with word `not-complex` and on routes `design - a reason` and `brainstorm - a reason`: route line byte-equal while the `Complexity:` line did change.
- `test_an_unreadable_route_word_is_raised` (T-04), parametrized on the values `designer — x`, `Brainstorm — r`, `brainstorm-ish - r`, `— no word` and an empty value: the line equals the raised line with `(the worker wrote: <value>)`, `<value>` stripped of outer spaces and tabs.
- `test_the_route_is_left_alone_without_exactly_one_route_line` (T-05): with no route line none is added and `status` is `ok`; with two route lines both are byte-equal and `Complexity:` is still rewritten.
- `test_phase_1_and_the_failure_path_never_change_the_route` (T-06), parametrized: phase 1 with word `complex`; phase 3 with `validated.json` `{"valid": false, "pieces": [], "total": null, "cause": "x"}`: route line byte-equal, and on the failure path `Complexity:` and `Effort estimate:` byte-equal too.
- `test_an_already_complex_summary_with_a_design_route_is_raised` (T-07): summary already `- Complexity: complex`, route `design - a reason`, word `complex`, phase 3: the route line is the raised line.
- `test_a_raised_route_is_stable_on_a_second_phase_3_run` (T-08): `_apply(env, 3)` twice on the same env; summary bytes equal after both runs and `text.count("(the worker wrote:") == 1`.
- `test_raise_route_is_a_pure_function` (T-09): call `el._raise_route` on a three-line text with `"complex"`, `"medium"` and `None` (changed only for `"complex"`, the input text returned unchanged for the other two), and `out = el._raise_route("- spec-route: design — r\r\n", "complex")` with `out.endswith("(the worker wrote: design — r)\n")` and `"\r" not in out`.

Also update the existing end-to-end test `test_end_to_end_filter_agent_output_lookup_and_apply` in `tests/skills/test_issue_estimate_claim_wiring.py` (T-12): its fixture route is `- spec-route: design — it states an acceptance criterion` (line 296) and the run is phase 3 with `complex`, so the route is now raised and the test goes red until its lines 520 to 528 are replaced with:

```python
    # FR-26, FR-46: outside the block only the two headline lines and the raised route changed
    raised = (
        "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and"
        " every Complex issue goes to brainstorm (the worker wrote: design — it states"
        " an acceptance criterion)"
    )
    expected = (
        outside_before.replace(
            _line(before, "Effort estimate"), "- Effort estimate: 6 hours"
        )
        .replace(_line(before, "Complexity"), "- Complexity: complex")
        .replace(_line(before, "spec-route"), raised)
    )
    assert outside_after == expected
    assert _others(c.d) == others
    # FR-15, FR-16: the headline lines, once each; Type untouched, the route raised in place
    assert _line(after, "Type") == _line(before, "Type")
    assert _line(after, "spec-route") == raised
```

Lines 529 to 548 of that test (headline and record) stay. Leave the rule f tests (`:123`, `:595-596`) and the template shape tests (`:202`, `:207`, `:212`, `:551-560`) unchanged.

Acceptance criteria:
- T1.AC1: `uv run pytest tests/skills/test_issue_estimate_apply.py tests/skills/test_issue_estimate_claim_wiring.py -v` passes, including T-01 to T-09 and the updated T-12 test; before the code change T-01, T-04, T-07, T-08 and the updated T-12 test fail because the route line is not raised (T-08 requires one `(the worker wrote:` and finds none), T-09 fails only because `_raise_route` does not exist, and T-02, T-03, T-05 and T-06 pin behaviour the change keeps and pass both before and after.
- T1.AC2: `_apply` is the only production caller of `_raise_route`, and `_headline` (also called from `.dev/estimation/tools/launch_before_after.py:132`) is unchanged by this task.
- T1.AC3: A summary with `Complexity: complex` written by this call and one route line `design ...` ends with a single raised line starting `- spec-route: brainstorm`, and no other line of the summary moved.
- T1.AC4: No key was added to the apply output, `RESULT_KEYS` or the shadow record (`uv run pytest tests/skills/test_issue_estimate_record.py` still passes).

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: d97fc842e039059a3fc18d411ed22458904c9cc1
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
index d26fdb347..05551050a 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
@@ -705,6 +705,10 @@ _NO_PATHS = "no predicted paths"
 _EFFORT_LINE = re.compile(r"^- Effort estimate:.*$", re.MULTILINE)
 _COMPLEXITY_LINE = re.compile(r"^- Complexity:.*$", re.MULTILINE)
 _TYPE_LINE = re.compile(r"^- Type:[ \t]*(?P<value>.*?)[ \t]*$", re.MULTILINE)
+_ROUTE_LINE = re.compile(
+    r"^- spec-route:[ \t]*(?P<value>(?P<word>[A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)?.*?)[ \t\r]*$",
+    re.MULTILINE,
+)
 _TYPE_VALUE = re.compile(r"^[A-Za-z][A-Za-z -]*$")
 _TYPE_FULL_LINE = re.compile(r"^- Type:.*$", re.MULTILINE)
 # The shadow record (design section 7): ``result.json`` of a run folder.
@@ -1319,6 +1323,25 @@ def _set_line(text: str, pattern: re.Pattern, line: str) -> tuple[str, bool]:
     return pattern.sub(lambda _m: line, text, count=1), True
 
 
+def _raise_route(text: str, written: str | None) -> str:
+    """Raise the one ``- spec-route:`` line to ``brainstorm`` when ``complex`` was written.
+
+    Pure. A line whose first word is already exactly ``brainstorm`` stays; zero or
+    two route lines leave the text alone; the worker's text stays on the raised line.
+    It never writes ``design`` and never inserts a line.
+    """
+    if written != "complex" or len(_ROUTE_LINE.findall(text)) != 1:
+        return text
+    found = _ROUTE_LINE.search(text)
+    if found.group("word") == "brainstorm":
+        return text
+    raised = (
+        "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and"
+        f" every Complex issue goes to brainstorm (the worker wrote: {found.group('value')})"
+    )
+    return _set_line(text, _ROUTE_LINE, raised)[0]
+
+
 def _outcome(**fields: object) -> dict:
     keys = (
         "status",
@@ -1550,6 +1573,7 @@ def _apply(
     table, failure = _read_table(table_path, repo, root, constants_text, block)
     state = _look_up(outcome, table, failure, block, text, (word, hint), total)
     text, headline = _headline(phase, text, total, word, state)
+    text = _raise_route(text, headline["complexity"])
     basis = state["basis"]
     if phase == 3 and headline["source"] == "total" and state["evaluated"]:
         basis = f"{NO_ADOPTED}; {basis}"
diff --git a/tests/skills/test_issue_estimate_apply.py b/tests/skills/test_issue_estimate_apply.py
index 2f875804b..63abaaa26 100644
--- a/tests/skills/test_issue_estimate_apply.py
+++ b/tests/skills/test_issue_estimate_apply.py
@@ -1283,6 +1283,132 @@ def test_phase_2_without_a_structural_word_keeps_the_complexity_line(tmp_path):
     assert result["headline"] == {"source": "total", "hours": "7", "complexity": None}
 
 
+# --- the spec-route raise (issue 1183, Task 1) -----------------------------------------
+
+ROUTE_OLD = "- spec-route: design - a reason"
+
+
+def _raised(old):
+    return (
+        "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and"
+        f" every Complex issue goes to brainstorm (the worker wrote: {old})"
+    )
+
+
+def _with_route(route_line, base=SUMMARY):
+    return base.replace(ROUTE_OLD, route_line)
+
+
+@pytest.mark.parametrize("phase", [2, 3])
+@pytest.mark.parametrize("old", ["design - a reason", "design — a reason"])
+def test_a_complex_word_raises_the_route_and_keeps_the_worker_text(
+    tmp_path, phase, old
+):
+    env = _write_env(
+        tmp_path, summary=_with_route(f"- spec-route: {old}"), word="complex"
+    )
+    _apply(env, phase)
+    text = env.summary.read_text()
+    assert _line(text, "spec-route") == _raised(old)
+    assert text.count("- spec-route:") == 1
+    assert "spec-route: design" not in text
+
+
+def test_a_complex_word_leaves_a_brainstorm_route_byte_equal(tmp_path):
+    route = "- spec-route: brainstorm - a reason"
+    env = _write_env(tmp_path, summary=_with_route(route), word="complex")
+    _apply(env, 3)
+    assert _line(env.summary.read_text(), "spec-route") == route
+
+
+@pytest.mark.parametrize("band,expected", [(7, "simple"), (1, "medium")])
+@pytest.mark.parametrize("route", ["design - a reason", "brainstorm - a reason"])
+def test_a_not_complex_word_never_changes_the_route(tmp_path, band, expected, route):
+    owners = OWNERS | {"band_simple_medium_h": band}
+    env = _write_env(
+        tmp_path,
+        owners=owners,
+        word="not-complex",
+        summary=_with_route(f"- spec-route: {route}"),
+    )
+    _apply(env, 2)
+    text = env.summary.read_text()
+    assert _line(text, "spec-route") == f"- spec-route: {route}"
+    assert _line(text, "Complexity") == f"- Complexity: {expected}"
+
+
+@pytest.mark.parametrize(
+    "value",
+    ["designer — x", "Brainstorm — r", "brainstorm-ish - r", "— no word", ""],
+)
+def test_an_unreadable_route_word_is_raised(tmp_path, value):
+    route = f"- spec-route: {value}" if value else "- spec-route:"
+    env = _write_env(tmp_path, summary=_with_route(route), word="complex")
+    _apply(env, 3)
+    assert _line(env.summary.read_text(), "spec-route") == _raised(value.strip(" \t"))
+
+
+def test_the_route_is_left_alone_without_exactly_one_route_line(tmp_path):
+    none = SUMMARY.replace(ROUTE_OLD + "\n", "")
+    env = _write_env(tmp_path / "none", summary=none, word="complex")
+    result = _apply(env, 3)
+    text = env.summary.read_text()
+    assert result["status"] == "ok" and "- spec-route:" not in text
+    two = _with_route(ROUTE_OLD + "\n- spec-route: design - again")
+    env = _write_env(tmp_path / "two", summary=two, word="complex")
+    result = _apply(env, 3)
+    text = env.summary.read_text()
+    assert result["status"] == "ok"
+    assert ROUTE_OLD in text and "- spec-route: design - again" in text
+    assert "raised by the estimate" not in text
+    assert _line(text, "Complexity") == "- Complexity: complex"
+
+
+@pytest.mark.parametrize("case", ["phase-1", "failure-path"])
+def test_phase_1_and_the_failure_path_never_change_the_route(tmp_path, case):
+    env = _write_env(tmp_path, word="complex")
+    before = env.summary.read_text()
+    phase = 1
+    if case == "failure-path":
+        phase = 3
+        env.validated.write_text(
+            json.dumps({"valid": False, "pieces": [], "total": None, "cause": "x"})
+        )
+    _apply(env, phase)
+    after = env.summary.read_text()
+    assert _line(after, "spec-route") == ROUTE_OLD
+    if case == "failure-path":
+        for label in ("Complexity", "Effort estimate"):
+            assert _line(after, label) == _line(before, label)
+
+
+def test_an_already_complex_summary_with_a_design_route_is_raised(tmp_path):
+    base = SUMMARY.replace("medium (rubric: `refs/claim.md`)", "complex")
+    env = _write_env(tmp_path, summary=base, word="complex")
+    _apply(env, 3)
+    assert _line(env.summary.read_text(), "spec-route") == _raised("design - a reason")
+
+
+def test_a_raised_route_is_stable_on_a_second_phase_3_run(tmp_path):
+    env = _write_env(tmp_path, word="complex")
+    _apply(env, 3)
+    first = env.summary.read_bytes()
+    _apply(env, 3)
+    assert env.summary.read_bytes() == first
+    assert env.summary.read_text().count("(the worker wrote:") == 1
+
+
+def test_raise_route_is_a_pure_function():
+    text = "# S\n- Complexity: complex\n- spec-route: design - r\n"
+    raised = el._raise_route(text, "complex")
+    assert raised != text and "- spec-route: brainstorm — raised by" in raised
+    assert el._raise_route(text, "medium") == text
+    assert el._raise_route(text, None) == text
+    out = el._raise_route("- spec-route: design — r\r\n", "complex")
+    assert out.endswith("(the worker wrote: design — r)\n")
+    assert "\r" not in out
+
+
 def test_phase_3_without_an_adopted_arm_falls_back_to_the_total(tmp_path):
     env = _write_env(tmp_path)  # adopted_arm null, class Bug complex not thin
     result = _apply(env, 3)
diff --git a/tests/skills/test_issue_estimate_claim_wiring.py b/tests/skills/test_issue_estimate_claim_wiring.py
index 07bb33d54..e4c66aeea 100644
--- a/tests/skills/test_issue_estimate_claim_wiring.py
+++ b/tests/skills/test_issue_estimate_claim_wiring.py
@@ -517,15 +517,24 @@ def test_end_to_end_filter_agent_output_lookup_and_apply(tmp_path):
     assert skeleton[:2] == written[:2]
     assert skeleton[-2].startswith("- Estimate basis: ") and skeleton[-1] == END
     assert written[-2].startswith("- Estimate basis: ") and written[-1] == END
-    # FR-26, FR-46: outside the block only the two headline lines changed
-    expected = outside_before.replace(
-        _line(before, "Effort estimate"), "- Effort estimate: 6 hours"
-    ).replace(_line(before, "Complexity"), "- Complexity: complex")
+    # FR-26, FR-46: outside the block only the two headline lines and the raised route changed
+    raised = (
+        "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and"
+        " every Complex issue goes to brainstorm (the worker wrote: design — it states"
+        " an acceptance criterion)"
+    )
+    expected = (
+        outside_before.replace(
+            _line(before, "Effort estimate"), "- Effort estimate: 6 hours"
+        )
+        .replace(_line(before, "Complexity"), "- Complexity: complex")
+        .replace(_line(before, "spec-route"), raised)
+    )
     assert outside_after == expected
     assert _others(c.d) == others
-    # FR-15, FR-16: the headline lines, once each
-    for label in ("spec-route", "Type"):
-        assert _line(after, label) == _line(before, label)
+    # FR-15, FR-16: the headline lines, once each; Type untouched, the route raised in place
+    assert _line(after, "Type") == _line(before, "Type")
+    assert _line(after, "spec-route") == raised
     assert EFFORT_LINE.match(_line(after, "Effort estimate"))
     assert _line(after, "Effort estimate") == "- Effort estimate: 6 hours"
     assert _line(after, "Complexity") == "- Complexity: complex"


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep `\b_raise_route\b` and `\b_headline\b`, call sites read): `_raise_route` is new; its only caller is `_apply` in the touched file (estimate_lookup.py, the line after the `_headline` call). `_headline` is unchanged by this task; its other caller `.dev/estimation/tools/launch_before_after.py:132` is not in the touched set and is unaffected. Dependents of `_ROUTE_LINE`: only `_raise_route`.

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
