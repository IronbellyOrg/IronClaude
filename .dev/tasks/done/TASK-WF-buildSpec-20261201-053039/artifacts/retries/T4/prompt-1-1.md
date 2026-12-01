08a159868d593aef0cb69ba3f1ff83a9e69eee46
Review one task for spec compliance.

Task brief: ## Task 4: Add tests for the criteria script

Depends on: Task 3

Create `tests/skills/test_issue_criteria.py` (new). It loads the script from `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` with `importlib` and also runs it as a subprocess to check exit codes. Fixtures are issue bodies copied from the real shapes: a checkbox list under `Acceptance Criteria`; numbered, bulleted and prose `Done when` sections; a bare `Acceptance` heading; a near-miss line `**Done when the build passes**` that must not open a section; `Expected Behavior` prose; an issue-918-shaped section with an `Out of scope` sub-heading and a `<details>` block; `Part A` and `Part B` sub-headings; unindented continuation lines; nested items; fenced code and HTML comments; placeholders; duplicates; a free-form body with no criteria section; zero items; and 1000 items.

Acceptance criteria:
- Each shape yields the expected item list and `REQ-<N><ddd>` IDs; the out-of-scope text and the `<details>` block never become items; a free-form body yields zero items and the two-line block.
- The near-miss line `**Done when the build passes**` opens no section and gives no item.
- The generated IDs all match the `ID_REGEX` read from `src/superclaude/skills/sc-reflect-protocol/refs/coverage-mapping.md` at test time, and incidental tokens (`R-6`, `T-1000`, `rows R-1-3`) do not match after the U+2011 replacement.
- The same body twice gives identical bytes; `append` twice leaves one block; a target with two blocks ends with one; a criteria file with a wrong `items_sha256` is refused with exit 3 and the target is unchanged; exit codes 2, 3 and 4 are each reached; 1000 items give exit 3.
- The block contains no checkbox line and no numbered line, using the patterns of `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`.
Global constraints: ## Constraints

- Source of truth is `src/superclaude/`. Edit only files there (the template copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` included), in `tests/`, in `plugins/superclaude/skills/sc-workflow-protocol/refs/`, in `.dev/eval-workspaces/sc-reflect/` and in `CHANGELOG.md`. The `.claude/` dev copies are made by `make sync-dev` and are never staged.
- Do not edit workflow's reflect call or Waves 0 and 2 in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (issue 898 owns them). Do not edit reflect's `SKILL.md`, `refs/report-template.md`, `src/superclaude/cli/reflect/panel_lint.py`, its contract (stays 1.9.0), rubric or parser.
- Do not build the three follow-up issues #973, #974 and #975.
- Installed primitives never name `src/superclaude/` paths: a chain step that runs the script names `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` first and the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` second, and fails open with a warning.
- Python runs through `uv run`; the new script uses the standard library only.
Start sha: 08a159868d593aef0cb69ba3f1ff83a9e69eee46
Diff against the start snapshot: diff --git a/tests/skills/test_issue_criteria.py b/tests/skills/test_issue_criteria.py
new file mode 100644
index 000000000..c6933c6a1
--- /dev/null
+++ b/tests/skills/test_issue_criteria.py
@@ -0,0 +1,503 @@
+"""Tests for the issue-criteria script of the sc-issue-protocol skill (issue 899).
+
+The script `scripts/issue_criteria.py` turns an issue's acceptance criteria into
+one `sc:issue:criteria` block of `REQ-<issue><ddd>` bullets. These tests load it
+with importlib for the grammar and run it as a subprocess for the exit codes.
+Fixtures are issue bodies shaped like the real open issues (checkbox lists,
+`Done when` sections, a bare `Acceptance` heading, `Expected Behavior` prose).
+"""
+
+import hashlib
+import importlib.util
+import json
+import os
+import re
+import subprocess
+import sys
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+SCRIPT = (
+    ROOT
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-issue-protocol"
+    / "scripts"
+    / "issue_criteria.py"
+)
+COVERAGE_MAPPING = (
+    ROOT
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-reflect-protocol"
+    / "refs"
+    / "coverage-mapping.md"
+)
+
+# Mirrors quality-gates.md: no checkbox (`- [ ]`, `- [x]`, `* [ ]`) or numbered (`1.`, `1)`) line.
+LIST_LINE = re.compile(r"^\s*(?:\d+[.)]\s|[-*]\s\[[ xX]\])")
+NB = "‑"
+
+
+def _load():
+    spec = importlib.util.spec_from_file_location("issue_criteria_under_test", SCRIPT)
+    module = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(module)
+    return module
+
+
+ic = _load()
+
+
+def _reflect_id_regex() -> re.Pattern:
+    text = COVERAGE_MAPPING.read_text(encoding="utf-8")
+    match = re.search(r'^ID_REGEX = r"(.*)"$', text, re.M)
+    assert match
+    return re.compile(match.group(1))
+
+
+ID_REGEX = _reflect_id_regex()
+
+
+def run(*args, cwd=None):
+    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
+    return subprocess.run(
+        [sys.executable, str(SCRIPT), *map(str, args)],
+        capture_output=True,
+        text=True,
+        cwd=cwd,
+        env=env,
+    )
+
+
+def extract(tmp_path, body: str, number: int = 899, name: str = "criteria.md"):
+    body_file = tmp_path / "body.md"
+    body_file.write_bytes(body.encode("utf-8"))
+    out = tmp_path / name
+    result = run("extract", "--body-file", body_file, "--number", number, "--out", out)
+    return result, out
+
+
+# --------------------------------------------------------------------------
+# Real-shape fixtures: (body, expected item texts)
+# --------------------------------------------------------------------------
+
+SHAPES = {
+    "ac_checkbox": (
+        "## Summary\nsome text\n\n## Acceptance Criteria\n\n"
+        "- [ ] First works\n- [x] Second works\n- [ ] Third works\n\n"
+        "## Notes\n- not an item\n",
+        ["First works", "Second works", "Third works"],
+    ),
+    "done_when_numbered": (
+        "## Done when\n\n1. alpha\n2) beta\n3. gamma\n",
+        ["alpha", "beta", "gamma"],
+    ),
+    "done_when_bullets": (
+        "### Done when\n- one\n* two\n+ three\n",
+        ["one", "two", "three"],
+    ),
+    "done_when_prose": (
+        "## Done when\n\nThe worker returns a file.\n\nThe file is non-empty.\n",
+        ["The worker returns a file.", "The file is non-empty."],
+    ),
+    "bare_acceptance": ("## Acceptance\n- x works\n", ["x works"]),
+    "expected_behavior_prose": (
+        "## Expected Behavior\nThe command exits 0\nand prints the path.\n\n## Actual\nit fails\n",
+        ["The command exits 0 and prints the path."],
+    ),
+    "expected_behaviour_variant": (
+        "## Expected behaviour:\n- it works\n",
+        ["it works"],
+    ),
+    "issue_918_out_of_scope_and_details": (
+        "## Acceptance Criteria\n- [ ] keep A\n"
+        "<details>\n<summary>Context</summary>\n\n- [ ] hidden item\n</details>\n"
+        "- [ ] keep B\n\n### Out of scope\n- not this one\n- nor this\n",
+        ["keep A", "keep B"],
+    ),
+    "part_a_part_b": (
+        "## Acceptance criteria\n### Part A\n- a one\n### Part B\n- b one\n",
+        ["a one", "b one"],
+    ),
+    "continuations": (
+        "## Acceptance criteria\n- [ ] first line\n  indented continuation\n"
+        "unindented continuation\n- [ ] second\n",
+        ["first line indented continuation unindented continuation", "second"],
+    ),
+    "nested": (
+        "## Acceptance criteria\n- parent\n  - child one\n  - child two\n- sibling\n",
+        ["parent; child one; child two", "sibling"],
+    ),
+    "fences_and_comments": (
+        "## Acceptance criteria\n- real\n```\n- fenced item\n```\n"
+        "<!-- - commented item -->\n<!--\n- multi-line commented\n-->\n"
+        "~~~\n- tilde fenced\n~~~\n- also real\n",
+        ["real", "also real"],
+    ),
+    "unclosed_fence": (
+        "## Acceptance criteria\n- real\n```\n- never closes\n",
+        ["real"],
+    ),
+    "bold_line_section": (
+        "**Acceptance criteria:**\n- bold one\n- bold two\n\n**Notes**\n- no\n",
+        ["bold one", "bold two"],
+    ),
+    "sections_merge_in_order": (
+        "## Acceptance Criteria\n- a1\n\n## Other\n\n## Done when\n- d1\n",
+        ["a1", "d1"],
+    ),
+    "section_ends_at_same_level_heading": (
+        "## Acceptance Criteria\n- a1\n## Next\n- not\n",
+        ["a1"],
+    ),
+    "near_miss_done_when": (
+        "**Done when the build passes**\n- not an item\n\n"
+        "## Done when the build passes\n- not an item either\n",
+        [],
+    ),
+    "free_form": ("I think it should work.\n\n## Context\nstuff\n", []),
+    "empty_body": ("", []),
+}
+
+
+@pytest.mark.parametrize("name", sorted(SHAPES))
+def test_shape_gives_expected_items_and_ids(tmp_path, name):
+    body, expected = SHAPES[name]
+    items, _ = ic.extract_items(body)
+    assert items == expected
+    result, out = extract(tmp_path, body)
+    assert result.returncode == 0, result.stderr
+    block = out.read_text(encoding="utf-8")
+    assert ID_REGEX.findall(block) == [
+        f"REQ-899{n:03d}" for n in range(1, len(expected) + 1)
+    ]
+    assert run("verify", "--document", out).returncode == 0
+
+
+def test_free_form_body_gives_the_two_line_block(tmp_path):
+    result, out = extract(tmp_path, SHAPES["free_form"][0], number=7)
+    assert result.returncode == 0
+    lines = out.read_text(encoding="utf-8").splitlines()
+    assert len(lines) == 2
+    assert lines[0].startswith("<!-- sc:issue:criteria v1 issue=7 ")
+    assert lines[0].endswith(
+        f"items=0 items_sha256={hashlib.sha256(b'').hexdigest()} -->"
+    )
+    assert lines[1] == "<!-- /sc:issue:criteria -->"
+    assert json.loads(result.stdout)["items"] == 0
+
+
+def test_out_of_scope_and_details_text_never_becomes_an_item():
+    items, _ = ic.extract_items(SHAPES["issue_918_out_of_scope_and_details"][0])
+    assert not any("hidden" in item or "not this" in item for item in items)
+
+
+def test_placeholders_and_duplicates_are_dropped_and_ordinals_stay_contiguous(tmp_path):
+    body = (
+        "## Acceptance Criteria\n- [ ] Not known yet\n- [ ] N/A\n- [ ] TBD\n- [ ] TODO\n"
+        "- [ ] _No response_\n- [ ] ...\n- [ ] <describe it>\n"
+        "- [ ] Not known yet how the cache is invalidated\n"
+        "- Same thing\n- same   THING\n- Different\n"
+    )
+    result, out = extract(tmp_path, body)
+    data = json.loads(result.stdout)
+    assert data["items"] == 3
+    reasons = sorted(d["reason"] for d in data["dropped"])
+    assert reasons == ["duplicate"] + ["placeholder"] * 7
+    bullets = [
+        x for x in out.read_text(encoding="utf-8").splitlines() if x.startswith("- ")
+    ]
+    assert [b.split(":")[0] for b in bullets] == [
+        "- REQ-899001",
+        "- REQ-899002",
+        "- REQ-899003",
+    ]
+    assert "Not known yet how the cache is invalidated" in bullets[0]
+
+
+def test_incidental_id_tokens_do_not_parse_after_neutralising(tmp_path):
+    body = (
+        "## Acceptance criteria\n- see R-6 and T-1000\n- rows R-1-3 stay\n"
+        "- REQ-12 and SPEC-3 too\n"
+    )
+    items, _ = ic.extract_items(body)
+    assert items == [
+        f"see R{NB}6 and T{NB}1000",
+        f"rows R{NB}1-3 stay",
+        f"REQ{NB}12 and SPEC{NB}3 too",
+    ]
+    result, out = extract(tmp_path, body)
+    assert ID_REGEX.findall(out.read_text(encoding="utf-8")) == [
+        "REQ-899001",
+        "REQ-899002",
+        "REQ-899003",
+    ]
+
+
+def test_marker_and_heading_hold_no_id_shaped_token(tmp_path):
+    result, out = extract(tmp_path, SHAPES["ac_checkbox"][0])
+    lines = out.read_text(encoding="utf-8").splitlines()
+    assert ID_REGEX.findall(lines[0]) == []
+    assert ID_REGEX.findall(lines[1]) == []
+    assert ID_REGEX.findall(lines[-1]) == []
+
+
+def test_block_has_no_checkbox_or_numbered_line(tmp_path):
+    for name in ("ac_checkbox", "done_when_numbered", "nested"):
+        result, out = extract(tmp_path, SHAPES[name][0], name=f"{name}.md")
+        for line in out.read_text(encoding="utf-8").splitlines():
+            assert not LIST_LINE.match(line), line
+
+
+def test_same_body_gives_identical_bytes(tmp_path):
+    body = SHAPES["nested"][0]
+    _, first = extract(tmp_path, body, name="one.md")
+    _, second = extract(tmp_path, body, name="two.md")
+    assert first.read_bytes() == second.read_bytes()
+
+
+def test_body_hash_covers_raw_bytes_including_crlf(tmp_path):
+    body = "## Acceptance criteria\r\n- one\r\n- two\r\n"
+    result, out = extract(tmp_path, body)
+    assert (
+        json.loads(result.stdout)["body_sha256"]
+        == hashlib.sha256(body.encode()).hexdigest()
+    )
+    assert f"body_sha256={hashlib.sha256(body.encode()).hexdigest()}" in out.read_text(
+        encoding="utf-8"
+    )
+
+
+def test_output_never_prints_the_issue_body(tmp_path):
+    body = "## Notes\nSECRETWORD in prose\n\n## Acceptance criteria\n- visible item\n"
+    result, _ = extract(tmp_path, body)
+    assert "SECRETWORD" not in result.stdout + result.stderr
+    failing = run(
+        "extract",
+        "--body-file",
+        tmp_path / "missing.md",
+        "--number",
+        1,
+        "--out",
+        tmp_path / "x.md",
+    )
+    assert (
+        failing.returncode == 2 and "SECRETWORD" not in failing.stdout + failing.stderr
+    )
+
+
+# --------------------------------------------------------------------------
+# append and verify
+# --------------------------------------------------------------------------
+
+
+def _block(tmp_path, body=None, number=899, name="criteria.md"):
+    result, out = extract(tmp_path, body or SHAPES["ac_checkbox"][0], number, name)
+    assert result.returncode == 0, result.stderr
+    return out
+
+
+def test_append_adds_the_block_and_a_second_append_leaves_one(tmp_path):
+    crit = _block(tmp_path)
+    target = tmp_path / "summary.md"
+    target.write_text("# Summary\n\ntext\n", encoding="utf-8")
+    first = run("append", "--criteria", crit, "--to", target)
+    assert json.loads(first.stdout) == {"status": "appended", "items": 3, "replaced": 0}
+    second = run("append", "--criteria", crit, "--to", target)
+    assert json.loads(second.stdout) == {
+        "status": "appended",
+        "items": 3,
+        "replaced": 1,
+    }
+    text = target.read_text(encoding="utf-8")
+    assert (
+        text.count("<!-- sc:issue:criteria v1") == 1
+        and text.count("<!-- /sc:issue:criteria -->") == 1
+    )
+    assert text.startswith("# Summary\n\ntext\n\n<!-- sc:issue:criteria")
+    assert run("verify", "--document", target).returncode == 0
+
+
+def test_a_target_with_two_blocks_ends_with_one_where_the_first_stood(tmp_path):
+    crit = _block(tmp_path)
+    block = crit.read_text(encoding="utf-8")
+    target = tmp_path / "design.md"
+    target.write_text(f"before\n{block}middle\n{block}after\n", encoding="utf-8")
+    result = run("append", "--criteria", crit, "--to", target)
+    assert json.loads(result.stdout)["replaced"] == 2
+    assert target.read_text(encoding="utf-8") == f"before\n{block}middle\nafter\n"
+
+
+def test_a_block_inside_fenced_code_is_left_alone(tmp_path):
+    crit = _block(tmp_path)
+    block = crit.read_text(encoding="utf-8")
+    target = tmp_path / "doc.md"
+    target.write_text(f"```\n{block}```\n", encoding="utf-8")
+    result = run("append", "--criteria", crit, "--to", target)
+    assert json.loads(result.stdout)["replaced"] == 0
+    assert target.read_text(encoding="utf-8").count("<!-- sc:issue:criteria v1") == 2
+
+
+def test_append_refuses_a_criteria_file_with_a_wrong_items_hash(tmp_path):
+    crit = _block(tmp_path)
+    text = crit.read_text(encoding="utf-8")
+    marker = text.splitlines()[0]
+    bad_marker = re.sub(
+        r"items_sha256=[0-9a-f]{64}", "items_sha256=" + "0" * 64, marker
+    )
+    crit.write_text(text.replace(marker, bad_marker), encoding="utf-8")
+    target = tmp_path / "summary.md"
+    target.write_text("keep me\n", encoding="utf-8")
+    result = run("append", "--criteria", crit, "--to", target)
+    assert result.returncode == 3
+    assert target.read_text(encoding="utf-8") == "keep me\n"
+
+
+def test_a_reworded_bullet_is_refused_by_verify_and_append(tmp_path):
+    crit = _block(tmp_path)
+    crit.write_text(
+        crit.read_text(encoding="utf-8").replace("First works", "First is reworded"),
+        encoding="utf-8",
+    )
+    assert run("verify", "--document", crit).returncode == 3
+    target = tmp_path / "summary.md"
+    target.write_text("x\n", encoding="utf-8")
+    assert run("append", "--criteria", crit, "--to", target).returncode == 3
+    assert target.read_text(encoding="utf-8") == "x\n"
+
+
+def test_count_mismatch_unclosed_and_double_blocks_exit_3(tmp_path):
+    crit = _block(tmp_path)
+    text = crit.read_text(encoding="utf-8")
+    counted = tmp_path / "counted.md"
+    counted.write_text(text.replace("items=3", "items=2"), encoding="utf-8")
+    unclosed = tmp_path / "unclosed.md"
+    unclosed.write_text(
+        text.replace("<!-- /sc:issue:criteria -->\n", ""), encoding="utf-8"
+    )
+    double = tmp_path / "double.md"
+    double.write_text(text + text, encoding="utf-8")
+    stray = tmp_path / "stray.md"
+    stray.write_text("<!-- /sc:issue:criteria -->\n", encoding="utf-8")
+    for path in (counted, unclosed, double, stray):
+        assert run("verify", "--document", path).returncode == 3, path.name
+    target = tmp_path / "t.md"
+    target.write_text("t\n", encoding="utf-8")
+    assert run("append", "--criteria", double, "--to", target).returncode == 3
+
+
+# --------------------------------------------------------------------------
+# Exit codes and limits
+# --------------------------------------------------------------------------
+
+
+def test_exit_code_2_for_bad_input(tmp_path):
+    out = tmp_path / "o.md"
+    assert (
+        run(
+            "extract", "--body-file", tmp_path / "nope.md", "--number", 1, "--out", out
+        ).returncode
+        == 2
+    )
+    assert run("extract", "--number", 1, "--out", out).returncode == 2
+    assert (
+        run(
+            "extract", "--body-file", tmp_path / "nope.md", "--number", 0, "--out", out
+        ).returncode
+        == 2
+    )
+    assert run("verify", "--document", tmp_path / "nope.md").returncode == 2
+    assert (
+        run(
+            "append", "--criteria", _block(tmp_path), "--to", tmp_path / "nope.md"
+        ).returncode
+        == 2
+    )
+    assert run("extract").returncode == 2
+
+
+def test_exit_code_4_when_the_file_holds_no_block(tmp_path):
+    plain = tmp_path / "plain.md"
+    plain.write_text("no block here\n", encoding="utf-8")
+    assert run("verify", "--document", plain).returncode == 4
+    target = tmp_path / "t.md"
+    target.write_text("t\n", encoding="utf-8")
+    assert run("append", "--criteria", plain, "--to", target).returncode == 4
+
+
+def test_a_failed_extract_removes_an_earlier_out_file(tmp_path):
+    out = tmp_path / "criteria.md"
+    out.write_text("stale\n", encoding="utf-8")
+    result = run(
+        "extract", "--body-file", tmp_path / "nope.md", "--number", 5, "--out", out
+    )
+    assert result.returncode == 2 and not out.exists()
+    out.write_text("stale\n", encoding="utf-8")
+    assert (
+        run(
+            "extract", "--body-file", tmp_path / "nope.md", "--number", 0, "--out", out
+        ).returncode
+        == 2
+    )
+    assert not out.exists()
+
+
+def test_999_items_are_accepted_and_1000_are_refused(tmp_path):
+    def body(n):
+        return "## Acceptance criteria\n" + "".join(f"- item {i}\n" for i in range(n))
+
+    ok, out = extract(tmp_path, body(999), name="ok.md")
+    assert ok.returncode == 0 and json.loads(ok.stdout)["items"] == 999
+    assert "- REQ-899999: item 998" in out.read_text(encoding="utf-8")
+    too_many, big = extract(tmp_path, body(1000), name="big.md")
+    big.write_text("stale\n", encoding="utf-8")
+    again, big = extract(tmp_path, body(1000), name="big.md")
+    assert too_many.returncode == 3 and again.returncode == 3
+    assert not big.exists()
+
+
+# --------------------------------------------------------------------------
+# gh call (no network: subprocess.run is replaced)
+# --------------------------------------------------------------------------
+
+
+class _Done:
+    def __init__(self, code, out=""):
+        self.returncode, self.stdout = code, out
+
+
+def test_gh_is_called_once_with_repo_and_the_body_is_returned(monkeypatch):
+    calls = []
+
+    def fake(argv, **kwargs):
+        calls.append(argv)
+        return _Done(0, json.dumps({"number": 899, "body": "## Acceptance\n- a\n"}))
+
+    monkeypatch.setattr(ic.subprocess, "run", fake)
+    assert ic._fetch_body("IronbellyOrg/IronClaude", 899) == "## Acceptance\n- a\n"
+    assert len(calls) == 1
+    assert calls[0][:4] == ["gh", "issue", "view", "899"]
+    assert calls[0][calls[0].index("--repo") + 1] == "IronbellyOrg/IronClaude"
+
+
+@pytest.mark.parametrize(
+    "answer",
+    [_Done(1), _Done(0, "not json"), _Done(0, json.dumps({"number": 5, "body": "x"}))],
+)
+def test_a_failed_or_odd_gh_answer_is_exit_2(monkeypatch, answer):
+    monkeypatch.setattr(ic.subprocess, "run", lambda argv, **kw: answer)
+    with pytest.raises(ic.CriteriaError) as info:
+        ic._fetch_body("o/r", 899)
+    assert info.value.exit_code == 2
+
+
+def test_script_has_no_repo_source_path_and_uses_only_the_standard_library():
+    text = SCRIPT.read_text(encoding="utf-8")
+    assert "src/superclaude" not in text
+    modules = set(re.findall(r"^(?:import|from) ([A-Za-z_]+)", text, re.M))
+    assert modules <= set(sys.stdlib_module_names)

Codegraph context
index_state: fresh
checked_at: 2026-12-01T05:34:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-899
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-899
call codegraph only when index_state: fresh, never to widen scope
Q2b: new test file only; no existing symbol changed.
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
