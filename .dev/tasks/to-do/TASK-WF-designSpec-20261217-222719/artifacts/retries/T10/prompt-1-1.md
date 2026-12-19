4dadf59f92202cb5c7d8a96ddd32b4f20d305861
Review one task for spec compliance.

Task brief: ## Task 10: Add the four eval panel templates

Depends on: Task 1

Create `src/superclaude/cli/review/data/review-panel.decide-eval-solo-t1b.json` (one slot tier `tier1b`, `fixed`), `review-panel.decide-eval-solo-t3.json` (one slot tier `tier3`, `fixed`), `review-panel.decide-eval-small3.json` (slot `tier4` count 1 `fixed`, slot `tier3` count 2 `random`) and `review-panel.decide-eval-small2.json` (slot `tier3` count 1 `fixed`, slot `tier3` count 1 `random`), each with schema `review-panel/1`, a distinct `template_id` and `version`. Each template has exactly one `fixed` slot, because `validate_panel` requires it (`src/superclaude/cli/review/panel.py` line 246). Add `tests/review/decide/test_eval_templates.py`.

Acceptance criteria:
- `uv run superclaude review panel validate <file>` exits 0 for each of the four files, and a test runs `uv run superclaude review panel resolve --env gateway --run-id owner30-s1 --template <file>` for each and asserts the resolved first model for `solo-t1b` is `claude-sonnet-5-5` and for `solo-t3` is `glm-5.4`; for `small3` with `--strict-distinct --hard-exclude-class gpt --hard-exclude-class muse` the resolution holds three distinct models and none of class gpt or muse.
- The panel tests that load packaged templates by name (`tests/review/test_review_panel.py`, `test_review_panel_live7.py`, `test_review_default_template.py`, `test_review_reflect_templates.py`, `test_review_panel_reflect_profile.py`, `test_review_panel_exclusion.py`) still pass: `uv run pytest tests/review -q`.
- `tests/skills/test_model_alias_policy.py` still passes (tier text is allowed under `src/superclaude/cli/review/data/`).

AC ids (in the order of the Acceptance criteria list): T10.AC1, T10.AC2, T10.AC3
Global constraints: - Scope is Track A only (the v0 baseline and the owner30 eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). The source ends with a Revision 1 section (rules RV-1 to RV-11 and a list of defects not to repeat) written after the review of the first plan; where it differs from the design, the Revision wins for this plan. Task bodies repeat the rules a reviewer needs; the requirements hold the full text.
- Deferred to plan 2 (Tracks B and C), not built here: the card and pack pipeline (cards that pass a script gate and a blind-reader and grader gate, JSON cards with both renders and the delivery states, the seven authority labels with legends and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages), the depth option and review-panel pipeline, the decider agent, and the invocation path and decision sessions. A `Covers:` line in this plan names only what its task builds.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` under that root, never inside a study root's `cases/` folder.
- The contract sections 2 to 5 are not changed beyond the amendments already recorded in sections 5 and 6 of the contract. Eval subcommands use exit codes 0, 1 and 2 only; `/sc:decide`, `intake` and `finalize` use 0, 20, 21, 22, 1 and 2.
- Python work uses `uv run` (for example `uv run pytest tests/review/decide -v`). Primitives are edited under `src/superclaude/` and then `make sync-dev` is run; installed primitives never name a `src/superclaude/` path.
- The live (paid) model runs named in this plan (LR-0 to LR-4) are part of the plan, and LR-5 (the design's Phase 3 run) is named here but run under plan 2 (M13); the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch; if the branch must take `origin/integration` it merges it in and re-checks the freeze order proof.
- Answered by the owner: the repository is treated as public (A-1, stated in the Constraints bullet on committed files) and `glm-5.4` stands for a Tier 2 worker in v0 (A-2).
- Owner questions with defaults in force, none of which blocks a task: whether `freeze` compares the project `.claude/` copy of `refs/v0-prompt.md` instead of the `~/.claude/` copy (default yes, RV-9; the owner may override); and, only if fewer than 30 eligible past decisions exist, whether to run with n equal to that count.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: fewer than 30 eligible cases (Tasks 15 and 18), fewer than 14 eligible decisions available beyond the drawn 30 (Task 15, L6), a smoke failure of the baseline, judge, reader or main-comparison model (Task 17).
- Tasks 2 to 8 and Task 10 write disjoint files and may run in parallel after Task 1 (Task 3 also needs Task 2, and Tasks 12 and 13 need Task 2); Task 9 follows Tasks 7 and 8; Tasks 11 to 14 depend on the scorer, case and contract tasks they import and write disjoint files.
Start sha: 4dadf59f92202cb5c7d8a96ddd32b4f20d305861
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/data/review-panel.decide-eval-small2.json b/src/superclaude/cli/review/data/review-panel.decide-eval-small2.json
new file mode 100644
index 000000000..3fa698aeb
--- /dev/null
+++ b/src/superclaude/cli/review/data/review-panel.decide-eval-small2.json
@@ -0,0 +1,12 @@
+{
+  "schema": "review-panel/1",
+  "template_id": "decide-eval-small2",
+  "version": "1.0.0",
+  "description": "Decide eval arm: two seats on Tier 3, one fixed anchor and one random seat.",
+  "distinct_across_slots": true,
+  "apply_to": ["first"],
+  "slots": [
+    {"slot_id": "t3a", "tier": "tier3", "count": 1, "strategy": "fixed"},
+    {"slot_id": "t3b", "tier": "tier3", "count": 1, "strategy": "random"}
+  ]
+}
diff --git a/src/superclaude/cli/review/data/review-panel.decide-eval-small3.json b/src/superclaude/cli/review/data/review-panel.decide-eval-small3.json
new file mode 100644
index 000000000..11fe38aef
--- /dev/null
+++ b/src/superclaude/cli/review/data/review-panel.decide-eval-small3.json
@@ -0,0 +1,12 @@
+{
+  "schema": "review-panel/1",
+  "template_id": "decide-eval-small3",
+  "version": "1.0.0",
+  "description": "Decide eval arm: three seats, one Tier 4 anchor (fixed) and two Tier 3 seats (random).",
+  "distinct_across_slots": true,
+  "apply_to": ["first"],
+  "slots": [
+    {"slot_id": "t4", "tier": "tier4", "count": 1, "strategy": "fixed"},
+    {"slot_id": "t3", "tier": "tier3", "count": 2, "strategy": "random"}
+  ]
+}
diff --git a/src/superclaude/cli/review/data/review-panel.decide-eval-solo-t1b.json b/src/superclaude/cli/review/data/review-panel.decide-eval-solo-t1b.json
new file mode 100644
index 000000000..a66ad4f72
--- /dev/null
+++ b/src/superclaude/cli/review/data/review-panel.decide-eval-solo-t1b.json
@@ -0,0 +1,11 @@
+{
+  "schema": "review-panel/1",
+  "template_id": "decide-eval-solo-t1b",
+  "version": "1.0.0",
+  "description": "Decide eval arm: one seat on Tier 1b (fixed anchor), no other seat.",
+  "distinct_across_slots": true,
+  "apply_to": ["first"],
+  "slots": [
+    {"slot_id": "t1b", "tier": "tier1b", "count": 1, "strategy": "fixed"}
+  ]
+}
diff --git a/src/superclaude/cli/review/data/review-panel.decide-eval-solo-t3.json b/src/superclaude/cli/review/data/review-panel.decide-eval-solo-t3.json
new file mode 100644
index 000000000..f08ba34c3
--- /dev/null
+++ b/src/superclaude/cli/review/data/review-panel.decide-eval-solo-t3.json
@@ -0,0 +1,11 @@
+{
+  "schema": "review-panel/1",
+  "template_id": "decide-eval-solo-t3",
+  "version": "1.0.0",
+  "description": "Decide eval arm: one seat on Tier 3 (fixed anchor), no other seat.",
+  "distinct_across_slots": true,
+  "apply_to": ["first"],
+  "slots": [
+    {"slot_id": "t3", "tier": "tier3", "count": 1, "strategy": "fixed"}
+  ]
+}
diff --git a/tests/review/decide/test_eval_templates.py b/tests/review/decide/test_eval_templates.py
new file mode 100644
index 000000000..8b9ae19d1
--- /dev/null
+++ b/tests/review/decide/test_eval_templates.py
@@ -0,0 +1,80 @@
+"""The four decide-eval panel templates: they validate and resolve to the expected models.
+
+`panel validate` and `panel resolve` read local files only and make no model call. The resolve tests pass
+`--template` and `--tiers` explicitly (the packaged tier file), so a project or home tier file or the
+SUPERCLAUDE_REVIEW_* variables cannot change the result.
+"""
+
+from __future__ import annotations
+
+import json
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.main import main
+
+DATA = Path(__file__).resolve().parents[3] / "src/superclaude/cli/review/data"
+TIERS = DATA / "review-tiers.default.json"
+NAMES = ("solo-t1b", "solo-t3", "small3", "small2")
+EXCLUDE = ("--strict-distinct", "--hard-exclude-class", "gpt", "--hard-exclude-class", "muse")
+
+
+def _file(name: str) -> Path:
+    return DATA / f"review-panel.decide-eval-{name}.json"
+
+
+@pytest.fixture(autouse=True)
+def _clean_env(monkeypatch):
+    for var in ("SUPERCLAUDE_REVIEW_PANEL", "SUPERCLAUDE_REVIEW_TIERS", "SUPERCLAUDE_REVIEW_ENV"):
+        monkeypatch.delenv(var, raising=False)
+
+
+def _resolve(name: str, *extra: str) -> list[dict]:
+    res = CliRunner().invoke(
+        main,
+        ["review", "panel", "resolve", "--env", "gateway", "--run-id", "owner30-s1",
+         "--template", str(_file(name)), "--tiers", str(TIERS), *extra],
+    )  # fmt: skip
+    assert res.exit_code == 0, res.output
+    return json.loads(res.output)["reviewers"]
+
+
+@pytest.mark.parametrize("name", NAMES)
+def test_template_validates(name):
+    res = CliRunner().invoke(main, ["review", "panel", "validate", str(_file(name))])
+    assert res.exit_code == 0, res.output
+
+
+@pytest.mark.parametrize("name", NAMES)
+def test_template_ids_are_distinct_and_one_slot_is_fixed(name):
+    obj = json.loads(_file(name).read_text(encoding="utf-8"))
+    assert obj["schema"] == "review-panel/1"
+    assert obj["template_id"] == f"decide-eval-{name}"
+    assert sum(s["strategy"] == "fixed" for s in obj["slots"]) == 1
+
+
+def test_template_ids_and_versions_are_unique_per_file():
+    ids = [json.loads(_file(n).read_text(encoding="utf-8"))["template_id"] for n in NAMES]
+    assert len(set(ids)) == len(NAMES)
+
+
+def test_solo_t1b_resolves_to_sonnet():
+    assert [r["model"] for r in _resolve("solo-t1b")] == ["claude-sonnet-5-5"]
+
+
+def test_solo_t3_resolves_to_glm():
+    assert [r["model"] for r in _resolve("solo-t3")] == ["glm-5.4"]
+
+
+def test_small3_holds_three_distinct_models_outside_gpt_and_muse():
+    models = [r["model"] for r in _resolve("small3", *EXCLUDE)]
+    classes = json.loads(TIERS.read_text(encoding="utf-8"))["classes"]
+    assert len(models) == 3 and len(set(models)) == 3
+    assert not {classes[m] for m in models} & {"gpt", "muse"}
+
+
+def test_small2_holds_two_distinct_tier3_models():
+    models = [r["model"] for r in _resolve("small2")]
+    assert sorted(models) == ["glm-5.4", "qwen4-max"] and models[0] == "glm-5.4"

Codegraph context: index_state: fresh; checked_at: see below; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
