7a77e70a596257ad39f96bb05a5b6f6ea2d35ae9
Review one task for spec compliance.

Task brief: ## Task 4: Add `tests/cli/reflect/test_panel_engine.py`

Depends on: Task 3

Create `tests/cli/reflect/test_panel_engine.py`, following the style and helpers of `tests/cli/reflect/test_shadow_skill_contract.py` (module path constants, `CliRunner`, `from superclaude.cli.main import main`). Tests: (a) section 3.1 line accepts `panel`, no `ships in Stage 3` text remains anywhere in SKILL.md, and the default is still stated as `legacy`; (b) legacy never calls the panel: every `superclaude review ` command in SKILL.md sits at or after the `**Shadow-mode steps` heading and before `### 4.5 `, no module under `src/superclaude/cli/reflect/` imports `superclaude.cli.review` (parse each file with `ast`), and section 4.3a still contains "the panel code is never called"; (c) the `**Panel-mode steps` block names the differences of Task 2 (`--t2-engine-requested panel`, N_eff, the first N_eff entries of `panel/resolution.json`, the authoritative card path `reviewer-cards/reviewer-<N>-card.yaml` that the Wave 4 `--compare` call reads, the legacy fallback with `panel_fallback_reason`, `telemetry:`) and says the legacy debate stays authoritative; (d) the manifest recipe runs as the skill writes it with `--t2-engine-requested panel --t2-engine-effective panel` through `resolved`, `dispatched`, `collected`, `calibrated`, `clustered`, `debated`, `validated`, `published`, and a resolved payload with `reviewers_resolved` above `reviewers_requested` is refused; (e) a panel run directory built by copying `tests/cli/reflect/fixtures/panel_lint_legacy` and adding a `panel/manifest.json` made by that recipe passes `superclaude.cli.reflect.panel_lint.lint_panel_contract` with no failure line, and the same directory with one added top-level contract key fails with the L2 line (so a panel run cannot leak a field outside `telemetry:`); (f) the engine values `legacy`, `shadow` and `panel` of `superclaude.cli.review.manifest.ENGINES` are exactly the three values SKILL.md section 3.1 lists; (g) the `@wonsol` resolution: with `--env anthropic-only --strict-distinct` it returns at least 2 and at most 3 reviewers (the N=2 floor and the cap of 3), none whose model is a Fable model or sits in a tier that lists a Tier 0 model, every `launch` in `sonnet`, `opus` or `haiku`, and every model has a `classes` entry in `pnl.load_tiers()`; the shadow section still names `@reflect-pre` and the panel block names `@wonsol` (run through `CliRunner` like `RESOLVE` in `test_shadow_skill_contract.py`).

Acceptance criteria:
- `uv run pytest tests/cli/reflect/test_panel_engine.py -q` passes and each of tests (a) to (g) fails when its matching SKILL.md or fixture text is reverted (check each by reverting the line in the working tree once, then restoring it).
- `uv run pytest tests/cli/reflect/test_panel_contract_lint.py tests/cli/reflect/test_verdict_mapping.py -q` passes with neither file edited, and `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` prints at least 38.
Global constraints: - The engine is skill prose, not Python: `src/superclaude/cli/reflect/` holds no `t2-engine` code and imports nothing from `src/superclaude/cli/review/`, and the rejection of `panel` is the sentence at `src/superclaude/skills/sc-reflect-protocol/SKILL.md` line 87. Do not edit `src/superclaude/cli/reflect/runner.py`, `commands.py` or `config.py`; the issue's file list names them but the accuracy check found no engine concept in them.
- Edit `src/superclaude/`, never `.claude/`; run `make sync-dev` to refresh the dev copies. Nothing under `.claude/` or `.dev/issues/` is staged.
- SKILL.md may change only under sections 3.1 (lines that contain `--t2-engine`), 4.3a, 5.4, 9.1, 9.2 and 17.6, because `tests/cli/reflect/test_shadow_skill_contract.py` (`test_skill_changes_are_confined_to_the_allowed_sections`) fails a diff anywhere else. Contract 1.9.0 stays byte-identical: the block pinned by `tests/cli/reflect/fixtures/stable_contract_1_9_0_block.yaml.txt`, `src/superclaude/cli/reflect/contract.py` and `src/superclaude/cli/reflect/panel_lint.py` are not changed. Every panel field goes under `telemetry:`.
- `tests/cli/reflect/test_verdict_mapping.py` is not edited and keeps its 38 tests.
- Plan decision P1, to be written into section 4.3a and shown to the owner in the pull request body (the issue leaves it open): under `panel` the authoritative parts are reviewer selection (the `superclaude review panel resolve` output, cut to N_eff reviewers, anchor first) and findings capture (a findings-v2 block in every reviewer card, parsed, one re-ask). The verdict stays the legacy Wave 4 debate through `sc-adversarial-protocol`, with legacy calibration, evidence gate and contract builder, so `merge_method` keeps its two legal values and no stable field moves. Clustering and the citation pre-check stay flag-only: flagged citations join the evidence-validator re-read set and nothing else.
- Owner decision 2, "yes run live run" (owner, 2026-12-02, relayed by the coordinator): the owner approves running G-Q1 live and flipping the reflect default to `panel` only if G-Q1 passes (card D3-b). This replaces the earlier coordinator limit (no live run, no flip), which is removed. G-Q1 is part of this plan, with its decision rule written first (Task 5); the flip happens only on a pass, inside this issue (Task 7). Live model runs that are part of a plan need no further go (owner, 2026-12-02); cards D7-a (the hand-run rig `.dev/eval-workspaces/tasklist-review-panel/` hosts the evals) and D8-a (the headless-Claude rule covers issue 487 only) already allow them. G-Q2 belongs to issue 1010 (RP-13) and is not run here. G-Q1 never blocks a merge of the engine itself.
- Owner decision d5, "wonsol" (owner, 2026-12-02, relayed by the coordinator): the panel template that reflect's panel engine and spec-panel both resolve is `wonsol` (`src/superclaude/cli/review/data/review-panel.wonsol.json`, slots t5a fixed, t5b random, t5c random). The reflect shadow engine keeps its own `@reflect-pre` template (slots t1b, t4, t1a) and the panel engine does not use it. Read on 2026-12-02 with `superclaude review panel resolve --env anthropic-only --strict-distinct`: `@wonsol` resolves 2 reviewers (claude-sonnet-5-5 on t5a, claude-haiku-5-5 on t5b; t5c has no anthropic-only model) and `@reflect-pre` resolves 3, so the panel engine meets the N=2 floor of reflect section 7.1 but runs 2 reviewers where shadow runs 3 in that environment. `wonsol` is not a `reflect-` template, so the checks of `validate_reflect_profile` in `src/superclaude/cli/review/panel.py` (no Fable model, no Tier 0, at most 3 reviewers) do not run on it and Task 2 states them for the panel engine.
- Plan decision P1 confirmed by the coordinator under the owner's chain rule (2026-12-02): the issue's goal G2 keeps contract 1.9.0 and the legacy verdict unchanged, and a panel-owned verdict would force a contract version change that the issue forbids.
- Earlier owner answers this plan rests on (issue 992, 2026-12-02): D3-b ("D3-B": flip in RP-10 only after G-Q1 passes), D7-a ("D7-A"), D8-a ("D8-A"), D5-a ("D5-A": `wonsol` stays the default panel template and stays provisional; the test `tests/review/test_review_default_template.py` is not edited here).
- Files outside the issue's own list that this plan touches, to be named in the pull request body: `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`, `tests/cli/reflect/test_shadow_skill_contract.py` (only if the flip happens, to move its pinned default text), `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` and the G-Q1 results folder `.dev/research/review-panel-unify/rp-10-gq1-results/`.
- Cap: `_REFLECT_MAX_REVIEWERS = 3` at `src/superclaude/cli/review/panel.py` line 73 stays; a panel wider than 3 cannot run in reflect. Keep the diff under 900 changed lines. Post nothing on any issue and delete no worktree or branch.
Start sha: 7a77e70a596257ad39f96bb05a5b6f6ea2d35ae9
Diff against the start snapshot: diff --git a/tests/cli/reflect/test_panel_engine.py b/tests/cli/reflect/test_panel_engine.py
new file mode 100644
index 000000000..dde6317bc
--- /dev/null
+++ b/tests/cli/reflect/test_panel_engine.py
@@ -0,0 +1,236 @@
+"""The opt-in ``--t2-engine panel`` text of the reflect skill (issue 1007): flag, default, authority, template, manifest, lint."""
+
+from __future__ import annotations
+
+import ast
+import json
+import re
+import shutil
+from pathlib import Path
+
+import yaml
+from click.testing import CliRunner
+
+from superclaude.cli.main import main
+from superclaude.cli.reflect import panel_lint as pl
+from superclaude.cli.review import manifest as mf
+from superclaude.cli.review import panel as pnl
+
+ROOT = Path(__file__).resolve().parents[3]
+SKILL = ROOT / "src/superclaude/skills/sc-reflect-protocol/SKILL.md"
+REFLECT_PKG = ROOT / "src/superclaude/cli/reflect"
+LEGACY = Path(__file__).parent / "fixtures" / "panel_lint_legacy"
+HASH = "a" * 64
+
+
+def text() -> str:
+    return SKILL.read_text(encoding="utf-8")
+
+
+def panel_block() -> str:
+    t = text()
+    return t[t.index("**Panel-mode steps") : t.index("### 4.5 ")]
+
+
+def flag_line() -> str:
+    return next(
+        line for line in text().splitlines() if line.startswith("- `--t2-engine ")
+    )
+
+
+# (a) the flag accepts panel, the default is still legacy, the Stage 3 rejection is gone
+
+
+def test_flag_line_accepts_panel_and_the_default_is_legacy():
+    line = flag_line()
+    assert "`--t2-engine legacy | shadow | panel`" in line
+    assert "default `legacy`" in line
+    assert "any other value STOPs" in line
+    assert "ships in Stage 3" not in text()
+
+
+# (b) with legacy the panel code is never called
+
+
+def test_every_panel_command_sits_in_the_shadow_and_panel_steps():
+    t = text()
+    start, end = t.index("**Shadow-mode steps"), t.index("### 4.5 ")
+    hits = [m.start() for m in re.finditer(r"superclaude review ", t)]
+    assert hits and all(start <= i < end for i in hits)
+    assert "the panel code is never called" in t[t.index("### 4.3a ") : start]
+
+
+def test_no_reflect_module_imports_the_review_kernel():
+    for path in REFLECT_PKG.rglob("*.py"):
+        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
+            names = []
+            if isinstance(node, ast.Import):
+                names = [a.name for a in node.names]
+            elif isinstance(node, ast.ImportFrom):
+                names = [node.module or ""]
+                if node.level:  # a relative import such as ``from ..review import x``
+                    names = ["." * node.level + names[0]]
+            assert not any(
+                n.startswith("superclaude.cli.review")
+                or n.lstrip(".").startswith("review")
+                for n in names
+            ), f"{path.name} imports {names}"
+
+
+# (c) the panel block states what is authoritative and what stays legacy
+
+
+def test_panel_block_names_the_differences_and_keeps_the_legacy_debate():
+    block = panel_block()
+    for needle in (
+        "--t2-engine-requested panel --t2-engine-effective panel",
+        "`N_eff`",
+        "`panel/resolution.json`",
+        "`<output>/reviewer-cards/reviewer-<N>-card.yaml`",
+        "`panel_fallback_reason`",
+        "`telemetry:`",
+        "Debate and verdict | legacy, unchanged",
+        "`merge_method` keeps its two legal values",
+        "`contract_version` stays 1.9.0",
+    ):
+        assert needle in block, needle
+    assert "reviewer-<N>-card.md" not in block
+
+
+# (d) the manifest recipe runs with panel, and a resolved count above the requested one is refused
+
+
+def _invoke(*args: str):
+    return CliRunner().invoke(main, ["review", "manifest", *args])
+
+
+def _init(tmp_path: Path):
+    snap = tmp_path / "artifacts" / "input-snapshot.yaml"
+    snap.parent.mkdir(parents=True, exist_ok=True)
+    snap.write_text(f"input_tree_sha256: {HASH}\nfile_list: []\n")
+    out = ["--out", str(tmp_path)]
+    res = _invoke(
+        "init", *out, "--run-id", "r1", "--snapshot", str(snap),
+        "--template-sha256", HASH, "--tiers-sha256", HASH, "--brief-template-sha256", HASH,
+        "--schema-id", "review-panel/1", "--schema-id", "findings-v2",
+        "--t2-engine-requested", "panel", "--t2-engine-effective", "panel",
+    )  # fmt: skip
+    assert res.exit_code == 0, res.output
+    return out
+
+
+def _payload(tmp_path: Path, requested: int, resolved: int) -> str:
+    p = tmp_path / "resolved.json"
+    p.write_text(
+        json.dumps({"reviewers_requested": requested, "reviewers_resolved": resolved})
+    )
+    return str(p)
+
+
+def test_the_manifest_recipe_runs_with_panel_through_published(tmp_path):
+    out = _init(tmp_path)
+    res = _invoke(
+        "advance", *out, "--stage", "resolved", "--payload", _payload(tmp_path, 2, 2)
+    )
+    assert res.exit_code == 0, res.output
+    for stage in ("dispatched", "collected"):
+        for rid in ("t5a-1", "t5b-1"):
+            res = _invoke(
+                "advance", *out, "--stage", stage, "--reviewer-id", rid,
+                "--attempt-id", "1", "--completion", "complete",
+            )  # fmt: skip
+            assert res.exit_code == 0, res.output
+        assert _invoke("advance", *out, "--stage", stage).exit_code == 0
+    for stage in ("calibrated", "clustered", "debated", "validated"):
+        assert _invoke("advance", *out, "--stage", stage).exit_code == 0
+    for name in ("REPORT.md", "return-contract.yaml", "audit.log"):
+        (tmp_path / name).write_text("legacy writer output\n")
+    assert _invoke("advance", *out, "--stage", "published").exit_code == 0
+    manifest = json.loads((tmp_path / "panel/manifest.json").read_text())
+    assert manifest["state"] == "published"
+    assert manifest["t2_engine_requested"] == manifest["t2_engine_effective"] == "panel"
+    assert manifest["reviewers_requested"] == manifest["reviewers_resolved"] == 2
+
+
+def test_a_resolved_count_above_the_requested_count_is_refused(tmp_path):
+    out = _init(tmp_path)
+    res = _invoke(
+        "advance", *out, "--stage", "resolved", "--payload", _payload(tmp_path, 2, 3)
+    )
+    assert res.exit_code != 0
+    assert "cannot exceed" in res.output
+
+
+# (e) a panel run directory lints clean and cannot leak a field outside telemetry
+
+
+def _panel_run(tmp_path: Path) -> tuple[Path, dict]:
+    run = tmp_path / "run"
+    shutil.copytree(LEGACY, run)
+    out = _init(run)
+    assert (
+        _invoke(
+            "advance", *out, "--stage", "resolved", "--payload", _payload(run, 3, 3)
+        ).exit_code
+        == 0
+    )
+    return run, yaml.safe_load((LEGACY / "return-contract.yaml").read_text())
+
+
+def test_a_panel_run_directory_passes_the_panel_lint(tmp_path):
+    run, legacy = _panel_run(tmp_path)
+    assert (run / "panel/manifest.json").is_file()
+    assert pl.lint_panel_contract(run, legacy) == []
+
+
+def test_a_top_level_key_outside_the_stable_list_fails_the_lint(tmp_path):
+    run, legacy = _panel_run(tmp_path)
+    contract = yaml.safe_load((run / "return-contract.yaml").read_text())
+    contract["panel_parity"] = True  # a panel field belongs under telemetry:
+    (run / "return-contract.yaml").write_text(yaml.safe_dump(contract, sort_keys=False))
+    lines = pl.lint_panel_contract(run, legacy)
+    assert any(
+        line.startswith("L2 stable keys") and "panel_parity" in line for line in lines
+    )
+
+
+# (f) the three engine values agree between the manifest layer and the skill
+
+
+def test_engine_values_match_the_manifest_layer():
+    assert mf.ENGINES == ("legacy", "shadow", "panel")
+    listed = re.search(r"`--t2-engine ([a-z| ]+)`", flag_line()).group(1)
+    assert tuple(v.strip() for v in listed.split("|")) == mf.ENGINES
+
+
+# (g) the panel engine resolves wonsol, shadow keeps reflect-pre
+
+
+def test_the_wonsol_resolution_meets_the_reflect_profile_checks():
+    res = CliRunner().invoke(
+        main,
+        [
+            "review", "panel", "resolve", "--template", "@wonsol", "--run-id", "g1",
+            "--kind", "first", "--env", "anthropic-only", "--strict-distinct",
+        ],
+    )  # fmt: skip
+    assert res.exit_code == 0, res.output
+    reviewers = json.loads(res.output)["reviewers"]
+    tiers = pnl.load_tiers()
+    assert 2 <= len(reviewers) <= 3
+    for r in reviewers:
+        assert r["launch"] in ("sonnet", "opus", "haiku")
+        assert r["model"] in tiers["classes"]
+        assert not r["model"].startswith("claude-fable-")
+        assert tiers["classes"][r["model"]] != "fable"
+    # the reflect profile checks that run on reflect-* templates also hold for wonsol
+    assert pnl.validate_reflect_profile(pnl.load_panel("@wonsol"), tiers) == []
+
+
+def test_panel_block_uses_wonsol_and_shadow_keeps_reflect_pre():
+    t = text()
+    shadow = t[t.index("**Shadow-mode steps") : t.index("**Panel-mode steps")]
+    block = panel_block()
+    assert "--template @reflect-pre" in shadow and "--template @wonsol" not in shadow
+    assert "--template @wonsol" in block and "--template @reflect-pre" not in block
+    assert "the panel engine does not use it" in block


Codegraph context
index_state: fresh
checked_at: 2026-12-02T13:14Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1007
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1007
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed text is Markdown prose and tests; no code symbol changed signature, so no dependents list applies.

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
