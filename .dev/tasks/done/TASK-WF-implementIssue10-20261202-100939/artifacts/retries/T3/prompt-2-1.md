1724104ae9b668358d028078f5adb00429884f54
Review one task for spec compliance.

Task brief: ## Task 3: Add the shared finding-model and grading legs to the same test file

Depends on: Task 2

In `tests/review/test_review_cross_caller.py`, add leg C. Spec-panel half (runs today): build one small spec-panel reviewer report in the findings-v1 format that `src/superclaude/cli/review/findings.py` `parse_block` reads, reuse fixtures from `tests/review/fixtures/` where they fit, and push it through `superclaude review merge` (`src/superclaude/cli/review/merge_cmd.py` `command`, which calls `ledger.merge_round`) into a ledger; assert the row shape (`id`, status `open`, anchor or citations as RP-5 allows) and one merged verdict. Reflect half (runs today, separately): build one reflect reviewer report in the findings-v2 format that `src/superclaude/cli/review/findings_v2.py` `parse_block` reads (as `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` describes it), parse it with `findings_v2.parse_block` and assert the row fields that exist in both formats on that parser output (not on the cluster output), then run it through `superclaude review cluster`, the route reflect's own shadow steps use (`SKILL.md` section 4.3a step 6; pattern: `tests/review/test_review_cluster_cmd.py:14-71`). The cluster step needs a folder of `*.md` cards (the file name is the reviewer id, each card ending in a `## Findings block`), a `--snapshot` YAML file with a `file_list` (`src/superclaude/cli/review/cluster_cmd.py:96-132`) and an `--out` folder, all built under the test's temporary folder; it writes `<out>/panel/clusters.json`, not ledger rows, so the cluster step asserts only card validity and cluster membership read from `clusters.json`, and a card with no findings or with `coverage_rows` also needs `--coverage` (`cluster_cmd.py:117`). Do not send the findings-v2 report through `review merge` while `ledger.merge_round` parses findings-v1 only: that joint merge into one ledger is leg C-joint, marked `pytest.mark.skip(reason="waits for issue 1002 (RP-5 shared finding model)")` until Task 1 records that `merge_round` accepts findings-v2. Leg D (grading rules): for the four boundary rules RP-5 settles (optional anchor when citations exist; prior lines refused inside findings-v2; empty findings-v2 completeness only with assigned and fully observed coverage rows, none assigned refused; `reflect_category` forcing MAJOR to be blocking), add one compact case per rule. Each case names the parser or parsers it applies to as RP-5's grading statement places it (the findings-v1 parser, the findings-v2 parser, or both) and feeds each named parser an input valid for that parser; it never feeds one input to a parser the rule does not apply to. Each case takes its expected outcome from RP-5's shipped interface recorded in Task 1: when `GRADING_STATEMENT` is structured data the case reads it; when it is prose the case asserts the named parser's behaviour and quotes the statement's sentence for that rule in its docstring. This test defines no grading policy of its own. Leg D waits for issue 1002: until `GRADING_STATEMENT` exists on integration, write leg D with `pytest.mark.skip(reason="waits for issue 1002 (RP-5 grading statement)")`. Finally add leg E, labelled STATIC in its docstring as `tests/skills/test_spec_panel_review_loop.py` does: workflow's Wave 4 invocation line in `src/superclaude/skills/sc-workflow-protocol/SKILL.md` contains `/sc:reflect --mode pre` and no `--t2-engine`, and reflect's `SKILL.md` section 3.1 states the default engine is `legacy`; the docstring says this checks instruction text only, records issue 520 item 4 as not covered, and must be revisited if reflect's default changes.

Acceptance criteria:
- The spec-panel half and the reflect half of leg C pass against `ef96fe409` or later using the real `parse_block` functions, `merge_cmd` and the cluster command, with no hand-built finding dictionaries passed straight to `ledger.merge_round`.
- Leg C-joint and leg D have their cases (four for leg D, named after the four rules); they pass when issue 1002 is merged and otherwise show as skipped with a reason naming issue 1002. No leg D assertion repeats a rule the test author wrote; each reads or quotes the outcome from RP-5's shipped interface.
- Leg E passes and its docstring contains the words `STATIC` and `520`.
- `uv run pytest tests/review/test_review_cross_caller.py -q -rs` ends with zero failures and zero errors, and the file is about 350 lines or less (an estimate, not a pass condition).

AC ids (cite as T3.ACk):
T3.AC1: The spec-panel half and the reflect half of leg C pass against `ef96fe409` or later using the real `parse_block` functions, `merge_cmd` and the cluster command, with no hand-built finding dictionaries passed straight to `ledger.merge_round`.
T3.AC2: Leg C-joint and leg D have their cases (four for leg D, named after the four rules); they pass when issue 1002 is merged and otherwise show as skipped with a reason naming issue 1002. No leg D assertion repeats a rule the test author wrote; each reads or quotes the outcome from RP-5's shipped interface.
T3.AC3: Leg E passes and its docstring contains the words `STATIC` and `520`.
T3.AC4: `uv run pytest tests/review/test_review_cross_caller.py -q -rs` ends with zero failures and zero errors, and the file is about 350 lines or less (an estimate, not a pass condition).
Global constraints: ## Constraints
- Only two repo paths may change: `tests/review/test_review_cross_caller.py` (new) and `docs/reference/review-panel-callers.md` (existing, from pull request 1058). The task package under `.dev/tasks/` and its `./artifacts/` folder are not counted: they are always staged. Nothing under `src/superclaude/` changes. A failure that needs a production change goes back to RP-5 (issue 1002), RP-6 (issue 1003) or RP-10 (issue 1007) and is reported, not fixed here.
- Do not fake the missing pieces and do not build them. At plan time RP-5 (pull request 1068), RP-6 (1070), RP-9 (1072) and RP-10 (1073) are open plan-only pull requests; reflect on `origin/integration` rejects `--t2-engine panel` and defaults to `legacy`. A mocked, skipped or text-only check is never reported as completed cross-caller evidence.
- Owner answer D2-b (https://github.com/IronbellyOrg/IronClaude/issues/992#issuecomment-7305142557): workflow keeps calling reflect with defaults. Add no explicit panel flag leg and no Wave 4R change. Issue 520 acceptance item 4 stays "not covered until reflect's default changes".
- Mocks may stand in for model output only. They never replace template resolution or finding parsing, the two boundaries under test.
- Keep reflect's stable contract 1.9.0 and its verdict expectations untouched (`tests/cli/reflect/test_verdict_mapping.py` keeps at least 38 `def test_` lines).
- Every `gh` command in this plan passes `--repo IronbellyOrg/IronClaude` (project rule: a fork's `gh` can default to the upstream parent). Never stage anything under `.claude/`. Post nothing on any issue; delete no worktree or branch.
- `./artifacts/` always means the artifacts folder inside this task package, never the project-root `artifacts/` folder.
- Owner decision d5 "wonsol" (given in chat to the coordinator, 2026-12-02): the cross-caller test asserts that spec-panel and the reflect panel engine both resolve `wonsol`; the reflect shadow's `reflect-pre` difference is an RP-10 matter, not the test's. There is no open template question for this issue.
- Owner approval (via the coordinator, 2026-12-02): live model runs that are part of this plan are always approved, with no extra go needed. This plan contains none. `/sc:implement` waits for the coordinator's send.
Start sha: 1724104ae9b668358d028078f5adb00429884f54
Diff against the start snapshot: diff --git a/tests/review/test_review_cross_caller.py b/tests/review/test_review_cross_caller.py
deleted file mode 100644
index d119fc69d..000000000
--- a/tests/review/test_review_cross_caller.py
+++ /dev/null
@@ -1,141 +0,0 @@
-"""Cross-caller check (issue 1009, RP-12): spec-panel and the reflect panel engine share one review kernel.
-
-Owner decision d5 (2026-12-02): both callers resolve the template ``wonsol``. The reflect shadow's
-``reflect-pre`` difference is an RP-10 matter, not this test's. Each caller's resolve command is read out of
-that caller's own instruction file, so editing either file changes the result, then run through the real CLI.
-
-Legs that need code that is not built yet are skipped with the issue that builds it:
-issue 1007 (RP-10, the reflect ``panel`` engine) and issue 1002 (RP-5, the shared finding model and grading).
-"""
-
-from __future__ import annotations
-
-import json
-import re
-from pathlib import Path
-
-import pytest
-from click.testing import CliRunner
-
-from superclaude.cli.main import main
-
-ROOT = Path(__file__).resolve().parents[2]
-SPEC_PANEL_PROMPT = (
-    ROOT / "src/superclaude/rules/prompts/document_review_loop_prompts.md"
-)
-REFLECT_SKILL = ROOT / "src/superclaude/skills/sc-reflect-protocol/SKILL.md"
-WORKFLOW_SKILL = ROOT / "src/superclaude/skills/sc-workflow-protocol/SKILL.md"
-
-RUN_ID = "cross-caller-1009"
-EXPECTED_TEMPLATE = "wonsol"  # owner decision d5
-_RESOLVE = re.compile(r"`superclaude review panel resolve ([^`]+)`")
-
-
-def run(*args):
-    return CliRunner().invoke(main, list(args))
-
-
-@pytest.fixture(autouse=True)
-def _isolated(tmp_path, monkeypatch):
-    """Nothing on this machine can change what a resolve command returns."""
-    for name in (
-        "SUPERCLAUDE_REVIEW_ENV",
-        "T3Model01",
-        "SUPERCLAUDE_REVIEW_PANEL",
-        "SUPERCLAUDE_REVIEW_TIERS",
-    ):
-        monkeypatch.delenv(name, raising=False)
-    monkeypatch.setenv("HOME", str(tmp_path / "home"))
-    monkeypatch.chdir(tmp_path)
-
-
-def _resolve_args(text: str, where: str) -> list[str]:
-    """The arguments of the first ``superclaude review panel resolve`` command in ``text``, with fixed values."""
-    found = _RESOLVE.search(text)
-    assert found, f"no `superclaude review panel resolve ...` command found in {where}"
-    raw = found.group(1)
-    raw = re.sub(
-        r"--hard-exclude-class <[^>]+>", "", raw
-    )  # the skill omits it when the executor class is unknown
-    raw = raw.replace("<first or re-review>", "first").replace("<loop id>", RUN_ID)
-    raw = raw.replace("<reflect run id>", RUN_ID)
-    assert "<" not in raw, (
-        f"an unfilled placeholder is left in the command from {where}: {raw}"
-    )
-    return raw.split()
-
-
-def _resolve(args: list[str]) -> dict:
-    res = run("review", "panel", "resolve", *args)
-    assert res.exit_code == 0, res.output
-    return json.loads(res.output)
-
-
-def _flags(args: list[str]) -> list[str]:
-    """The option names of a command, without values (the run id differs between callers)."""
-    return sorted(a for a in args if a.startswith("--"))
-
-
-def _spec_panel() -> tuple[list[str], dict]:
-    args = _resolve_args(
-        SPEC_PANEL_PROMPT.read_text(),
-        "the spec-panel loop prompt, section 'Review panel'",
-    )
-    return args, _resolve(args)
-
-
-def _reflect_panel_engine() -> tuple[list[str], dict]:
-    text = REFLECT_SKILL.read_text()
-    marker = "**Panel-mode steps"
-    if marker not in text:
-        pytest.skip(
-            "waits for issue 1007 (RP-10, the reflect panel engine): the reflect skill has no "
-            "'Panel-mode steps' block yet, only the shadow step"
-        )
-    block = text[text.index(marker) :]
-    args = _resolve_args(block, "the reflect skill, 'Panel-mode steps' block")
-    return args, _resolve(args)
-
-
-def test_leg_a_spec_panel_resolves_the_owner_decided_template():
-    args, out = _spec_panel()
-    assert out["schema"] == "review-panel-resolution/1"
-    assert out["template_id"] == EXPECTED_TEMPLATE, (
-        f"spec-panel resolves {out['template_id']}, owner decision d5 says {EXPECTED_TEMPLATE}"
-    )
-    assert (
-        "--template" not in args
-    )  # it gets the packaged default through review-default.json
-
-
-def test_leg_b_reflect_panel_engine_resolves_the_same_template():
-    spec_args, spec = _spec_panel()
-    reflect_args, reflect = _reflect_panel_engine()
-    assert reflect["template_id"] == EXPECTED_TEMPLATE, (
-        f"the reflect panel engine resolves {reflect['template_id']} but spec-panel resolves "
-        f"{spec['template_id']}; owner decision d5 says both resolve {EXPECTED_TEMPLATE}"
-    )
-    assert reflect["template_sha256"] == spec["template_sha256"]
-    assert reflect["tiers_sha256"] == spec["tiers_sha256"]
-    assert reflect["schema"] == spec["schema"] == "review-panel-resolution/1"
-    if _flags(reflect_args) == _flags(
-        spec_args
-    ):  # same flags: the reviewer lists must match
-        assert reflect["reviewers"] == spec["reviewers"]
-
-
-def test_a_missing_resolve_command_fails_with_a_clear_message():
-    with pytest.raises(AssertionError, match="no `superclaude review panel resolve"):
-        _resolve_args("text with no command in it", "a test text")
-
-
-def test_the_reflect_resolve_command_can_be_read_and_run():
-    """Mechanism check for leg B: the reflect skill's own resolve command is extracted, filled and runs.
-
-    It reads the shadow step only to prove the extraction works; it does not read that step's template
-    as a result (owner decision d5: that difference is an RP-10 matter).
-    """
-    block = REFLECT_SKILL.read_text().split("**Shadow-mode steps", 1)[1]
-    out = _resolve(_resolve_args(block, "the reflect skill, 'Shadow-mode steps' block"))
-    assert out["schema"] == "review-panel-resolution/1"
-    assert out["template_id"] and out["template_sha256"]


NEW FILE .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-100939/artifacts/t3-test.log (full contents, line-numbered):
1: $ uv run pytest tests/review/test_review_cross_caller.py -q -rs
2: ============================= test session starts ==============================
3: platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
4: SuperClaude: 6.1.0
5: rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1009
6: configfile: pyproject.toml
7: plugins: anyio-4.16.0, superclaude-6.1.0
8: collected 13 items
9: 
10: tests/review/test_review_cross_caller.py .s.....sssss.                   [100%]
11: 
12: =========================== short test summary info ============================
13: SKIPPED [1] tests/review/test_review_cross_caller.py:94: waits for issue 1007 (RP-10, the reflect panel engine): the reflect skill has no 'Panel-mode steps' block yet, only the shadow step
14: SKIPPED [1] tests/review/test_review_cross_caller.py:256: waits for issue 1002 (RP-5): the joint merge of a findings-v1 and a findings-v2 report into one ledger; GRADING_STATEMENT is not on this branch yet
15: SKIPPED [1] tests/review/test_review_cross_caller.py:256: waits for issue 1002 (RP-5): grading rule anchor_optional_when_citations_exist; GRADING_STATEMENT is not on this branch yet
16: SKIPPED [1] tests/review/test_review_cross_caller.py:256: waits for issue 1002 (RP-5): grading rule empty_v2_block_needs_assigned_and_observed_rows; GRADING_STATEMENT is not on this branch yet
17: SKIPPED [1] tests/review/test_review_cross_caller.py:256: waits for issue 1002 (RP-5): grading rule prior_lines_refused_inside_findings_v2; GRADING_STATEMENT is not on this branch yet
18: SKIPPED [1] tests/review/test_review_cross_caller.py:256: waits for issue 1002 (RP-5): grading rule reflect_category_makes_major_blocking; GRADING_STATEMENT is not on this branch yet
19: ========================= 7 passed, 6 skipped in 0.39s =========================
20: rc=0
21: $ wc -l tests/review/test_review_cross_caller.py
22: 378 tests/review/test_review_cross_caller.py
23: $ git diff origin/integration --stat -- src/
24: (empty output: no file under src/ changed)
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/review/test_review_cross_caller.py b/tests/review/test_review_cross_caller.py
deleted file mode 100644
index 7da9e744b..000000000
--- a/tests/review/test_review_cross_caller.py
+++ /dev/null
@@ -1,300 +0,0 @@
-"""Cross-caller check (issue 1009, RP-12): spec-panel and the reflect panel engine share one review kernel.
-
-Owner decision d5 (2026-12-02): both callers resolve the template ``wonsol``. The reflect shadow's
-``reflect-pre`` difference is an RP-10 matter, not this test's. Each caller's resolve command is read out of
-that caller's own instruction file, so editing either file changes the result, then run through the real CLI.
-
-Legs that need code that is not built yet are skipped with the issue that builds it:
-issue 1007 (RP-10, the reflect ``panel`` engine) and issue 1002 (RP-5, the shared finding model and grading).
-"""
-
-from __future__ import annotations
-
-import json
-import re
-from pathlib import Path
-
-import pytest
-from click.testing import CliRunner
-
-from superclaude.cli.main import main
-from superclaude.cli.review import findings as fnd
-from superclaude.cli.review import findings_v2 as fv2
-
-ROOT = Path(__file__).resolve().parents[2]
-FIXTURES = Path(__file__).parent / "fixtures"
-SPEC_PANEL_PROMPT = (
-    ROOT / "src/superclaude/rules/prompts/document_review_loop_prompts.md"
-)
-REFLECT_SKILL = ROOT / "src/superclaude/skills/sc-reflect-protocol/SKILL.md"
-WORKFLOW_SKILL = ROOT / "src/superclaude/skills/sc-workflow-protocol/SKILL.md"
-
-RUN_ID = "cross-caller-1009"
-EXPECTED_TEMPLATE = "wonsol"  # owner decision d5
-_RESOLVE = re.compile(r"`superclaude review panel resolve ([^`]+)`")
-
-
-def run(*args):
-    return CliRunner().invoke(main, list(args))
-
-
-@pytest.fixture(autouse=True)
-def _isolated(tmp_path, monkeypatch):
-    """Nothing on this machine can change what a resolve command returns."""
-    for name in (
-        "SUPERCLAUDE_REVIEW_ENV",
-        "T3Model01",
-        "SUPERCLAUDE_REVIEW_PANEL",
-        "SUPERCLAUDE_REVIEW_TIERS",
-    ):
-        monkeypatch.delenv(name, raising=False)
-    monkeypatch.setenv("HOME", str(tmp_path / "home"))
-    monkeypatch.chdir(tmp_path)
-
-
-def _resolve_args(text: str, where: str) -> list[str]:
-    """The arguments of the first ``superclaude review panel resolve`` command in ``text``, with fixed values."""
-    found = _RESOLVE.search(text)
-    assert found, f"no `superclaude review panel resolve ...` command found in {where}"
-    raw = found.group(1)
-    raw = re.sub(
-        r"--hard-exclude-class <[^>]+>", "", raw
-    )  # the skill omits it when the executor class is unknown
-    raw = raw.replace("<first or re-review>", "first").replace("<loop id>", RUN_ID)
-    raw = raw.replace("<reflect run id>", RUN_ID)
-    assert "<" not in raw, (
-        f"an unfilled placeholder is left in the command from {where}: {raw}"
-    )
-    return raw.split()
-
-
-def _resolve(args: list[str]) -> dict:
-    res = run("review", "panel", "resolve", *args)
-    assert res.exit_code == 0, res.output
-    return json.loads(res.output)
-
-
-def _flags(args: list[str]) -> list[str]:
-    """The option names of a command, without values (the run id differs between callers)."""
-    return sorted(a for a in args if a.startswith("--"))
-
-
-def _spec_panel() -> tuple[list[str], dict]:
-    args = _resolve_args(
-        SPEC_PANEL_PROMPT.read_text(),
-        "the spec-panel loop prompt, section 'Review panel'",
-    )
-    return args, _resolve(args)
-
-
-def _reflect_panel_engine() -> tuple[list[str], dict]:
-    text = REFLECT_SKILL.read_text()
-    marker = "**Panel-mode steps"
-    if marker not in text:
-        pytest.skip(
-            "waits for issue 1007 (RP-10, the reflect panel engine): the reflect skill has no "
-            "'Panel-mode steps' block yet, only the shadow step"
-        )
-    block = text[text.index(marker) :]
-    args = _resolve_args(block, "the reflect skill, 'Panel-mode steps' block")
-    return args, _resolve(args)
-
-
-def test_leg_a_spec_panel_resolves_the_owner_decided_template():
-    args, out = _spec_panel()
-    assert out["schema"] == "review-panel-resolution/1"
-    assert out["template_id"] == EXPECTED_TEMPLATE, (
-        f"spec-panel resolves {out['template_id']}, owner decision d5 says {EXPECTED_TEMPLATE}"
-    )
-    assert (
-        "--template" not in args
-    )  # it gets the packaged default through review-default.json
-
-
-def test_leg_b_reflect_panel_engine_resolves_the_same_template():
-    spec_args, spec = _spec_panel()
-    reflect_args, reflect = _reflect_panel_engine()
-    assert reflect["template_id"] == EXPECTED_TEMPLATE, (
-        f"the reflect panel engine resolves {reflect['template_id']} but spec-panel resolves "
-        f"{spec['template_id']}; owner decision d5 says both resolve {EXPECTED_TEMPLATE}"
-    )
-    assert reflect["template_sha256"] == spec["template_sha256"]
-    assert reflect["tiers_sha256"] == spec["tiers_sha256"]
-    assert reflect["schema"] == spec["schema"] == "review-panel-resolution/1"
-    if _flags(reflect_args) == _flags(
-        spec_args
-    ):  # same flags: the reviewer lists must match
-        assert reflect["reviewers"] == spec["reviewers"]
-
-
-def test_a_missing_resolve_command_fails_with_a_clear_message():
-    with pytest.raises(AssertionError, match="no `superclaude review panel resolve"):
-        _resolve_args("text with no command in it", "a test text")
-
-
-def test_the_reflect_resolve_command_can_be_read_and_run():
-    """Mechanism check for leg B: the reflect skill's own resolve command is extracted, filled and runs.
-
-    It reads the shadow step only to prove the extraction works; it does not read that step's template
-    as a result (owner decision d5: that difference is an RP-10 matter).
-    """
-    block = REFLECT_SKILL.read_text().split("**Shadow-mode steps", 1)[1]
-    out = _resolve(_resolve_args(block, "the reflect skill, 'Shadow-mode steps' block"))
-    assert out["schema"] == "review-panel-resolution/1"
-    assert out["template_id"] and out["template_sha256"]
-
-
-# ---- leg C: both callers' findings reach the shared kernel through the parsers each caller really uses ----
-
-COMMON_FIELDS = {"id", "severity", "blocking", "category", "refs", "claim"}
-A_S1 = "The worker retries a failed delivery up to 8 times with exponential backoff"
-
-
-def _v1_finding():
-    return {
-        "id": "F1",
-        "severity": "CRITICAL",
-        "blocking": True,
-        "category": "contradiction",
-        "anchor": A_S1,
-        "refs": ["FR-3"],
-        "claim": "wrong",
-    }
-
-
-def _v2_finding():
-    return {
-        "id": "F1",
-        "severity": "CRITICAL",
-        "blocking": True,
-        "category": "contradiction",
-        "refs": ["FR-3"],
-        "claim": "wrong",
-        "citations": [
-            {"role": "plan", "path": "plan.md", "line_start": 10, "line_end": 12}
-        ],
-    }
-
-
-def _report(info: str, finding: dict) -> str:
-    block = f"```{info}\n{json.dumps(finding)}\n```\n"
-    return f"review: 1 of 3\n\n## Findings block\n\n{block}\nverdict: FAIL\n"
-
-
-def test_leg_c_both_formats_share_the_common_finding_fields():
-    v1 = fnd.parse_block(_report("findings-v1", _v1_finding()))
-    v2 = fv2.parse_block(_report("findings-v2", _v2_finding()))
-    assert v1["ok"], v1["errors"]
-    assert v2["ok"], v2["errors"]
-    for parsed in (v1["findings"][0], v2["findings"][0]):
-        assert COMMON_FIELDS <= set(parsed)
-    assert {k: v1["findings"][0][k] for k in COMMON_FIELDS} == {
-        k: v2["findings"][0][k] for k in COMMON_FIELDS
-    }
-
-
-def test_leg_c_spec_panel_report_merges_into_a_ledger(tmp_path):
-    """The spec-panel route: the resolve command read from its prompt, then `review merge` into a ledger."""
-    _, spec = _spec_panel()
-    resolution = tmp_path / "panel.json"
-    resolution.write_text(json.dumps(spec))
-    doc = tmp_path / "spec.md"
-    doc.write_text((FIXTURES / "seeded.md").read_text())
-    args = ["review", "merge", "--ledger", str(tmp_path / "review" / "ledger.json")]
-    args += ["--doc", str(doc), "--round", "1", "--resolution", str(resolution)]
-    args += ["--out", str(tmp_path / "round1.md")]
-    for reviewer in spec["reviewers"]:
-        report = tmp_path / f"{reviewer['reviewer_id']}.md"
-        report.write_text(_report("findings-v1", _v1_finding()))
-        args += ["--report", f"{reviewer['reviewer_id']}={report}"]
-    res = run(*args)
-    assert res.exit_code == 0, res.output
-    summary = json.loads(res.output)
-    assert summary["verdict"] == "FAIL"
-    assert all(summary["block_ok"].values())
-    rows = json.loads((tmp_path / "review" / "ledger.json").read_text())["rows"]
-    assert len(rows) == 1  # the same defect from every reviewer is one row
-    assert rows[0]["status"] == "open" and rows[0]["blocking"] is True
-    assert rows[0]["claim"] == "wrong" and rows[0]["refs"] == ["FR-3"]
-
-
-def test_leg_c_reflect_report_parses_and_clusters(tmp_path):
-    """The reflect route: findings-v2 through its own parser and `review cluster`, as reflect's shadow steps do.
-
-    Reflect does not use `review merge`: that command reads findings-v1 only, so the joint merge of both
-    callers into one ledger is a separate case that waits for issue 1002.
-    """
-    text = _report("findings-v2", _v2_finding())
-    parsed = fv2.parse_block(text)
-    assert parsed["ok"], parsed["errors"]
-    cards = tmp_path / "cards"
-    cards.mkdir()
-    (cards / "reviewer-1.md").write_text(text)
-    (tmp_path / "snapshot.yaml").write_text(
-        "file_list:\n  - path: plan.md\n    sha256: abc\n"
-    )
-    res = run(
-        "review", "cluster", str(cards),
-        "--snapshot", str(tmp_path / "snapshot.yaml"), "--out", str(tmp_path / "out"),
-    )  # fmt: skip
-    assert res.exit_code == 0, res.output
-    data = json.loads((tmp_path / "out/panel/clusters.json").read_text())
-    assert [c["state"] for c in data["cards"]] == ["complete"]
-    members = [
-        (m["reviewer_id"], m["id"]) for c in data["clusters"] for m in c["members"]
-    ]
-    assert members == [("reviewer-1", "F1")]
-
-
-# ---- legs that wait for issue 1002 (RP-5, the shared finding model and grading statement) ----
-
-GRADING_RULES = [
-    "anchor_optional_when_citations_exist",
-    "prior_lines_refused_inside_findings_v2",
-    "empty_v2_block_needs_assigned_and_observed_rows",
-    "reflect_category_makes_major_blocking",
-]
-
-
-def _wait_for_issue_1002(what: str):
-    if not hasattr(fnd, "GRADING_STATEMENT"):
-        pytest.skip(
-            f"waits for issue 1002 (RP-5): {what}; GRADING_STATEMENT is not on this branch yet"
-        )
-    pytest.skip(
-        f"issue 1002 has merged GRADING_STATEMENT: write {what} against its shipped interface "
-        "(plan Task 3); this case is not written yet and is not counted as covered"
-    )
-
-
-def test_leg_c_joint_both_reports_merge_into_one_ledger():
-    _wait_for_issue_1002(
-        "the joint merge of a findings-v1 and a findings-v2 report into one ledger"
-    )
-
-
-@pytest.mark.parametrize("rule", GRADING_RULES)
-def test_leg_d_grading_rule(rule):
-    """Each case names the parser(s) its rule applies to as RP-5's grading statement places it, and reads
-    the expected outcome from that statement; this file defines no grading policy of its own."""
-    _wait_for_issue_1002(f"grading rule {rule}")
-
-
-# ---- leg E: STATIC instruction-text check; it proves no agent follows the text ----
-
-
-def test_leg_e_static_workflow_calls_reflect_with_defaults():
-    """STATIC: checks instruction text only, not what an agent does (as tests/skills/test_spec_panel_review_loop.py).
-
-    Owner answer D2-b: workflow keeps calling reflect with defaults and passes no engine flag, so issue 520
-    item 4 stays recorded as not covered until reflect's default changes; revisit this test when it does.
-    """
-    workflow = WORKFLOW_SKILL.read_text()
-    section = workflow.split("## Wave 4 — Reflect", 1)[1].split("## Wave 4R", 1)[0]
-    assert "/sc:reflect --mode pre --spec" in section
-    assert "--t2-engine" not in section
-    reflect = REFLECT_SKILL.read_text()
-    flag_line = next(
-        line for line in reflect.splitlines() if line.startswith("- `--t2-engine")
-    )
-    assert "default `legacy`" in flag_line

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC2 at=tests/review/test_review_cross_caller.py:259-280 anchor="they pass when issue 1002 is merged and otherwise show as skipped" chk=amiss:y,false:n,harm:n,constraint:n family=leg-d-stubs fix=Write real bodies for the C-joint case and the four leg D cases behind a skip until GRADING_STATEMENT exists; remove the unconditional skip after the hasattr check first=A1 origin=new: the cases are empty stubs that never pass once issue 1002 merges
F1.2 sev=blocking trigger=B1 ac=T3.AC1 at=tests/review/test_review_cross_caller.py:215-218 anchor="assert the row shape (`id`, status `open`, anchor or citations as RP-5 allows)" chk=amiss:y,false:n,harm:n,constraint:n family=row-shape fix=Assert the ledger row id (lid) and anchor first=A1 origin=new: the spec-panel half checks status, blocking, claim and refs but not id or anchor

Saved-probe re-check hit locations (may be empty): re-run of probe-1-1 (hit locations only):
94:        pytest.skip(
253:def _wait_for_issue_1002(what: str):
256:        pytest.skip(
263:    _wait_for_issue_1002(
351:    _wait_for_issue_1002(f"grading rule {rule}")
217:    assert rows[0]["lid"] == "L1" and rows[0]["anchor"] == A_S1
218:    assert rows[0]["status"] == "open" and rows[0]["blocking"] is True
219:    assert rows[0]["claim"] == "wrong" and rows[0]["refs"] == ["FR-3"]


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
