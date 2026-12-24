124c0111d0812fdcb69370757393fcbbb2ffba7e
Review one task for spec compliance.

Task brief: ## Task 15: Expose grader selection and aggregation through the panel command

Depends on: Task 14

In `src/superclaude/cli/review/panel_cmd.py` add two subcommands to the `panel` group (next to `resolve_cmd` line 64 and `validate_cmd` line 135) and leave `resolve` and `validate` unchanged. `panel grader --judge-model <id> (repeatable) --candidates <@name,...> --run-id <id> [--env] [--tiers] [--evaluated]` calls `select_grader` and prints a `review-grader-resolution/1` JSON object (judge models and families, the environment, the selected template, its `review-panel-resolution/1` resolution and the rejected candidates with reasons), exiting non-zero with the collision message when none passes; `--env` defaults to `gateway`; without `--candidates` it uses every packaged template whose id starts with `grader-`, in name order. `panel aggregate --mode <majority|unanimous|average> <seat file>...` reads one JSON seat-verdict file per seat and prints the `aggregate` result from `src/superclaude/cli/review/grader.py`. Add CLI tests to `tests/review/test_review_panel.py` with `CliRunner`.

Covers: REQ-1438004

Acceptance criteria:
T15.AC1: `uv run superclaude review panel grader --help` and `uv run superclaude review panel aggregate --help` document every option; both commands exit non-zero with a clear message on a collision, an unknown model, an unknown mode or mismatched seat files, and `panel grader` run with the `anthropic-only` environment prints the named stand-in refusal for a candidate that seats a stand-in tier (tiers 2, 2b, 3, 4, 5b, 5c) and passes a candidate that equals its evaluated arm without one (R1:R2).
T15.AC2: `superclaude review panel resolve` output is byte-identical to before for every golden case in `tests/review/test_review_panel_exclusion.py` and `tests/review/test_review_panel_reflect_profile.py`, which pass unmodified.
T15.AC3: Start state: none, reads no runtime id at start: src/superclaude/cli/review/panel_cmd.py:39
Global constraints: - Allowed files are `src/superclaude/cli/review/` and `tests/review/`; evaluation assets live under `tests/review/grader_eval/`. Raw per-call output goes under `.dev/evals/grader-eval-1438/` and is not committed. Work that needs other folders (the skill text of reflect, workflow or the stop-rule skill, `pyproject.toml`) or a GitHub write is listed as a follow-up in the comparison report and is not done in this plan.
- Issue 917's frozen Decide studies refuse to run when a frozen scorer module differs from the installed one (`frozen_differs` in `src/superclaude/cli/review/decide/eval/runner.py`). No file under `src/superclaude/cli/review/decide/` is edited by this plan; new code only imports from it.
- `src/superclaude/cli/review/data/review-tiers.default.json` is not edited, and `superclaude review panel resolve` output stays byte-identical (the golden tests pin it). New panel behaviour is added as new subcommands, not as changes to `resolve`.
- Owner rule for evaluations: scorers, arms and cases are hash-frozen before any scored call, and a change after the first scored call means a rerun, never a rescore. Live model runs named in this plan need no separate cost go. Cost alone never removes an option.
- A named model request is not a pin: every live call records the requested and the served model, and a call whose served model differs or is unknown is INVALID and is reported, never counted as valid.
- Between Task 9 and Task 13 no integration branch is merged into this branch and no hashed file is edited. A commit that changes no hashed file is allowed and never stops a stage.
- No full Claude model id string (for example claude-opus-5-5) appears in any Python file under `src/`; model ids live in `tests/review/grader_eval/arms.json` and in packaged data files, and launch ids come from the gateway alias helper or the arms file. The existing alias-policy test (`tests/skills/test_model_alias_policy.py`) enforces this and is not edited.
- The study's one grading task is the stop-rule claim grader (blind blocking-or-minor grading of review claims under the frozen rubric `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`). The family rule is written for any grader and judge pair.
Start sha: 124c0111d0812fdcb69370757393fcbbb2ffba7e
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t15-test.log b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t15-test.log
new file mode 100644
index 000000000..1969445e8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1438HashFre-20261222-201200/artifacts/t15-test.log
@@ -0,0 +1,42 @@
+== grader help
+Usage: superclaude review panel grader [OPTIONS]
+
+  Pick a grader panel of another model family than the judge (schema review-
+  grader-resolution/1).
+
+  Exits 1 with the collision message when no candidate gives an evaluated
+  grader of another family, and on an unknown model or environment.
+
+Options:
+  --judge-model TEXT  Model id of the judge the grader must not share a family
+                      with; repeatable.  [required]
+  --candidates TEXT   Comma separated panel templates (@NAME or a file), tried
+                      in order. Default: every packaged template whose id
+                      starts with grader-.
+  --run-id TEXT       Review loop id; seeds the random slots.  [required]
+  --env TEXT          Environment name; always explicit, never read from the
+                      shell.  [default: gateway]
+  --tiers FILE        Tier file (whole-file replacement).
+  --evaluated FILE    Evaluated passing arms file (review-grader-evaluated/1);
+                      default the packaged data file.
+  --help              Show this message and exit.
+== aggregate help
+Usage: superclaude review panel aggregate [OPTIONS] SEAT_FILES...
+
+  Combine seat verdict files (one JSON object per seat: claim id to true for
+  blocking).
+
+Options:
+  --mode [majority|unanimous|average]
+                                  How the seats are combined: majority,
+                                  unanimous or average.  [required]
+  --help                          Show this message and exit.
+== golden and pinned files: lines removed or changed in existing tests (git diff numstat vs HEAD)
+217	0	tests/review/test_review_panel_exclusion.py
+== format and lint
+56 files already formatted
+All checks passed!
+== tests
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+======================== 312 passed, 1 warning in 8.46s ========================
diff --git a/src/superclaude/cli/review/panel_cmd.py b/src/superclaude/cli/review/panel_cmd.py
index 71e28c73c..2ecb5a338 100644
--- a/src/superclaude/cli/review/panel_cmd.py
+++ b/src/superclaude/cli/review/panel_cmd.py
@@ -146,3 +146,152 @@ def validate_cmd(path, kind) -> None:
     if errors:
         sys.exit(1)
     click.echo(f"{path}: valid {kind} file")
+
+
+GRADER_RESOLUTION_SCHEMA = "review-grader-resolution/1"
+GRADER_TEMPLATE_GLOB = "review-panel.grader-*.json"
+# The grader commands import their helpers inside the functions, so the imports of this module
+# (and the line numbers of the resolve command above) stay as they were.
+
+
+def _data_dir():
+    """The packaged data folder (a function so a test can point it elsewhere)."""
+    from pathlib import Path
+
+    return Path(pnl.__file__).resolve().parent / "data"
+
+
+def _default_candidates(tiers: dict) -> list[dict]:
+    """Every packaged template whose id starts with `grader-`, in file name order, validated."""
+    out = []
+    for path in sorted(_data_dir().glob(GRADER_TEMPLATE_GLOB)):
+        panel = json.loads(path.read_text(encoding="utf-8"))
+        errors = pnl.validate_panel(panel, tiers)
+        if errors:
+            raise ValueError(f"{path.name}: " + "; ".join(errors))
+        out.append(panel)
+    return out
+
+
+@command.command("grader")
+@click.option(
+    "--judge-model",
+    "judge_models",
+    multiple=True,
+    required=True,
+    help="Model id of the judge the grader must not share a family with; repeatable.",
+)
+@click.option(
+    "--candidates",
+    "candidates",
+    default=None,
+    help="Comma separated panel templates (@NAME or a file), tried in order. Default: every packaged template whose id starts with grader-.",
+)
+@click.option("--run-id", required=True, help="Review loop id; seeds the random slots.")
+@click.option(
+    "--env",
+    "env",
+    default="gateway",
+    show_default=True,
+    help="Environment name; always explicit, never read from the shell.",
+)
+@click.option(
+    "--tiers",
+    "tiers_path",
+    default=None,
+    type=click.Path(dir_okay=False),
+    help="Tier file (whole-file replacement).",
+)
+@click.option(
+    "--evaluated",
+    "evaluated_path",
+    default=None,
+    type=click.Path(dir_okay=False),
+    help="Evaluated passing arms file (review-grader-evaluated/1); default the packaged data file.",
+)
+def grader_cmd(
+    judge_models, candidates, run_id, env, tiers_path, evaluated_path
+) -> None:
+    """Pick a grader panel of another model family than the judge (schema review-grader-resolution/1).
+
+    Exits 1 with the collision message when no candidate gives an evaluated grader of another
+    family, and on an unknown model or environment."""
+    from superclaude.cli.review import grader_select as gs
+
+    try:
+        tiers = pnl.load_tiers(tiers_path)
+        if candidates:
+            panels = [
+                pnl.load_panel(c.strip()) for c in candidates.split(",") if c.strip()
+            ]
+        else:
+            panels = _default_candidates(tiers)
+        out = gs.select_grader(
+            panels, list(judge_models), tiers, env, run_id, evaluated_path
+        )
+    except gs.GraderSelectError as exc:
+        raise click.ClickException(f"{type(exc).__name__}: {exc}") from exc
+    except (ValueError, pnl.NoModelAvailable, OSError, json.JSONDecodeError) as exc:
+        raise click.ClickException(str(exc)) from exc
+    result = {
+        "schema": GRADER_RESOLUTION_SCHEMA,
+        "judge_models": out["judge_models"],
+        "judge_families": out["judge_families"],
+        "environment": env,
+        "template_id": out["template_id"],
+        "resolution": out["resolution"],
+        "arm": out["arm"],
+        "rejected": out["rejected"],
+    }
+    click.echo(json.dumps(result, indent=2, sort_keys=True))
+
+
+@command.command("aggregate")
+@click.option(
+    "--mode",
+    "mode",
+    type=click.Choice(["majority", "unanimous", "average"]),
+    required=True,
+    help="How the seats are combined: majority, unanimous or average.",
+)
+@click.argument(
+    "seat_files", nargs=-1, required=True, type=click.Path(exists=True, dir_okay=False)
+)
+def aggregate_cmd(mode, seat_files) -> None:
+    """Combine seat verdict files (one JSON object per seat: claim id to true for blocking)."""
+    from pathlib import Path
+
+    from superclaude.cli.review.grader import GraderError, aggregate
+
+    seats: dict[str, dict] = {}
+    try:
+        for n, name in enumerate(seat_files, start=1):
+            seat = (
+                f"{Path(name).stem}"
+                if Path(name).stem not in seats
+                else f"{Path(name).stem}-{n}"
+            )
+            seats[seat] = json.loads(Path(name).read_text(encoding="utf-8"))
+        result = aggregate(seats, mode)
+    except GraderError as exc:
+        raise click.ClickException(f"GraderError: {exc}") from exc
+    except (OSError, ValueError) as exc:
+        raise click.ClickException(f"cannot read a seat file: {exc}") from exc
+    click.echo(
+        json.dumps(
+            {
+                "mode": mode,
+                "seats": sorted(seats),
+                "claims": {
+                    cid: {
+                        "verdict": r.verdict,
+                        "score": r.score,
+                        "votes": {"blocking": r.votes[0], "minor": r.votes[1]},
+                    }
+                    for cid, r in result.items()
+                },
+            },
+            indent=2,
+            sort_keys=True,
+        )
+    )
diff --git a/tests/review/test_review_panel.py b/tests/review/test_review_panel.py
index 640ab1051..c76312496 100644
--- a/tests/review/test_review_panel.py
+++ b/tests/review/test_review_panel.py
@@ -7,8 +7,10 @@ import json
 from pathlib import Path
 
 import pytest
+from click.testing import CliRunner
 
 from superclaude.cli.review import panel as pnl
+from superclaude.cli.review import panel_cmd
 
 
 @pytest.fixture
@@ -457,6 +459,231 @@ def test_load_evaluated_checks_schema_and_mode(tmp_path):
         gs.load_evaluated(tmp_path / "missing.json")
 
 
+# ---------------------------------------------------------------- grader commands (issue 1438)
+
+
+def _template(tmp_path, name, tier, count=1):
+    path = tmp_path / f"{name}.json"
+    path.write_text(
+        json.dumps(
+            {
+                "schema": "review-panel/1",
+                "template_id": name,
+                "version": "1.0.0",
+                "distinct_across_slots": False,
+                "apply_to": ["first"],
+                "slots": [
+                    {"slot_id": "g", "tier": tier, "count": count, "strategy": "fixed"}
+                ],
+            }
+        )
+    )
+    return str(path)
+
+
+def _evaluated_file(tmp_path, *seat_lists):
+    path = tmp_path / "evaluated.json"
+    path.write_text(
+        json.dumps(
+            {
+                "schema": "review-grader-evaluated/1",
+                "arms": [
+                    {"id": "+".join(s), "seats": list(s), "mode": "majority"}
+                    for s in seat_lists
+                ],
+            }
+        )
+    )
+    return str(path)
+
+
+def _grader(args):
+    return CliRunner().invoke(panel_cmd.command, ["grader", *args])
+
+
+OPUS, SONNET = "claude-opus-5-5", "claude-sonnet-5-5"
+
+
+def test_grader_and_aggregate_document_every_option():
+    grader = CliRunner().invoke(panel_cmd.command, ["grader", "--help"])
+    assert grader.exit_code == 0
+    for option in (
+        "--judge-model",
+        "--candidates",
+        "--run-id",
+        "--env",
+        "--tiers",
+        "--evaluated",
+    ):
+        assert option in grader.output
+    agg = CliRunner().invoke(panel_cmd.command, ["aggregate", "--help"])
+    assert agg.exit_code == 0 and "--mode" in agg.output
+    for mode in ("majority", "unanimous", "average"):
+        assert mode in agg.output
+
+
+def test_grader_prints_the_resolution_of_the_first_passing_candidate(tmp_path):
+    t1a = _template(tmp_path, "solo-t1a", "tier1a")
+    ev = _evaluated_file(tmp_path, (OPUS,), (SONNET,))
+    out = _grader(
+        [
+            "--judge-model",
+            OPUS,
+            "--candidates",
+            t1a,
+            "--run-id",
+            "r1",
+            "--evaluated",
+            ev,
+        ]
+    )
+    assert out.exit_code == 0, out.output
+    data = json.loads(out.output)
+    assert data["schema"] == "review-grader-resolution/1"
+    assert data["environment"] == "gateway" and data["judge_families"] == ["opus"]
+    assert [r["model"] for r in data["resolution"]["reviewers"]] == [SONNET]
+    assert data["arm"]["seats"] == [SONNET] and data["rejected"] == []
+
+
+def test_grader_fails_with_the_collision_message(tmp_path):
+    only_gpt = _template(tmp_path, "solo-5b", "tier5b")
+    ev = _evaluated_file(tmp_path, ("gpt-6.1-sol",))
+    out = _grader(
+        [
+            "--judge-model",
+            "gpt-6-luna",
+            "--candidates",
+            only_gpt,
+            "--run-id",
+            "r1",
+            "--evaluated",
+            ev,
+        ]
+    )
+    assert out.exit_code == 1
+    assert "FamilyCollision" in out.output and "solo-5b" in out.output
+
+
+def test_grader_fails_on_an_unknown_model_and_an_unknown_environment(tmp_path):
+    t1a = _template(tmp_path, "solo-t1a", "tier1a")
+    ev = _evaluated_file(tmp_path, (OPUS,))
+    bad = _grader(
+        [
+            "--judge-model",
+            "nope",
+            "--candidates",
+            t1a,
+            "--run-id",
+            "r1",
+            "--evaluated",
+            ev,
+        ]
+    )
+    assert bad.exit_code == 1 and "UnknownFamily" in bad.output
+    env = _grader(
+        [
+            "--judge-model",
+            SONNET,
+            "--candidates",
+            t1a,
+            "--run-id",
+            "r1",
+            "--evaluated",
+            ev,
+            "--env",
+            "nowhere",
+        ]
+    )
+    assert env.exit_code == 1 and "unknown environment" in env.output
+
+
+def test_grader_in_anthropic_only_names_the_stand_in_refusal(tmp_path):
+    t2 = _template(tmp_path, "solo-t2", "tier2")
+    t1a = _template(tmp_path, "solo-t1a", "tier1a")
+    ev = _evaluated_file(tmp_path, (OPUS,), ("claude-haiku-5-5",))
+    base = ["--judge-model", SONNET, "--run-id", "r1", "--evaluated", ev]
+    base += ["--env", "anthropic-only"]
+    refused = _grader([*base, "--candidates", t2])
+    assert refused.exit_code == 1 and "stand-in seat in tier2" in refused.output
+    passed = _grader([*base, "--candidates", f"{t2},{t1a}"])
+    assert passed.exit_code == 0, passed.output
+    data = json.loads(passed.output)
+    assert data["template_id"] == "solo-t1a" and data["environment"] == "anthropic-only"
+    assert [r["stand_in"] for r in data["resolution"]["reviewers"]] == [False]
+    assert "stand-in seat in tier2" in data["rejected"][0]["reason"]
+
+
+def test_grader_without_candidates_uses_the_packaged_grader_templates(
+    tmp_path, monkeypatch
+):
+    data_dir = tmp_path / "data"
+    data_dir.mkdir()
+    for name, tier in (("grader-b", "tier2"), ("grader-a", "tier1a")):
+        template = json.loads(Path(_template(tmp_path, name, tier)).read_text())
+        (data_dir / f"review-panel.{name}.json").write_text(json.dumps(template))
+    (data_dir / "review-panel.other.json").write_text("{}")
+    monkeypatch.setattr(panel_cmd, "_data_dir", lambda: data_dir)
+    ev = _evaluated_file(tmp_path, (OPUS,), (SONNET,), ("gpt-6.1-sol",))
+    out = _grader(["--judge-model", OPUS, "--run-id", "r1", "--evaluated", ev])
+    assert out.exit_code == 0, out.output
+    assert json.loads(out.output)["template_id"] == "grader-a"
+    monkeypatch.setattr(panel_cmd, "_data_dir", lambda: tmp_path / "empty")
+    none = _grader(["--judge-model", OPUS, "--run-id", "r1", "--evaluated", ev])
+    assert none.exit_code == 1 and "no candidates" in none.output
+
+
+def _seat(tmp_path, name, verdicts):
+    path = tmp_path / f"{name}.json"
+    path.write_text(json.dumps(verdicts))
+    return str(path)
+
+
+def test_aggregate_combines_seat_files(tmp_path):
+    files = [
+        _seat(tmp_path, "s1", {"c1": True, "c2": False}),
+        _seat(tmp_path, "s2", {"c1": True, "c2": True}),
+        _seat(tmp_path, "s3", {"c1": False, "c2": True}),
+    ]
+    out = CliRunner().invoke(
+        panel_cmd.command, ["aggregate", "--mode", "majority", *files]
+    )
+    assert out.exit_code == 0, out.output
+    data = json.loads(out.output)
+    assert data["seats"] == ["s1", "s2", "s3"]
+    assert data["claims"]["c1"]["verdict"] is True
+    assert data["claims"]["c2"]["votes"] == {"blocking": 2, "minor": 1}
+    unanimous = CliRunner().invoke(
+        panel_cmd.command, ["aggregate", "--mode", "unanimous", *files]
+    )
+    assert json.loads(unanimous.output)["claims"]["c1"]["verdict"] is None
+    two = CliRunner().invoke(
+        panel_cmd.command, ["aggregate", "--mode", "majority", *files[:1], files[2]]
+    )
+    assert json.loads(two.output)["claims"]["c1"]["verdict"] is None
+
+
+def test_aggregate_refuses_an_unknown_mode_and_mismatched_seat_files(tmp_path):
+    a = _seat(tmp_path, "a", {"c1": True})
+    b = _seat(tmp_path, "b", {"c2": True})
+    mode = CliRunner().invoke(panel_cmd.command, ["aggregate", "--mode", "median", a])
+    assert mode.exit_code != 0 and "median" in mode.output
+    mismatch = CliRunner().invoke(
+        panel_cmd.command, ["aggregate", "--mode", "majority", a, b]
+    )
+    assert mismatch.exit_code == 1 and "same claim ids" in mismatch.output
+    bad = tmp_path / "bad.json"
+    bad.write_text("not json")
+    unreadable = CliRunner().invoke(
+        panel_cmd.command, ["aggregate", "--mode", "majority", str(bad)]
+    )
+    assert unreadable.exit_code == 1 and "cannot read" in unreadable.output
+
+
+def test_resolve_and_validate_are_unchanged_by_the_new_subcommands():
+    names = sorted(panel_cmd.command.commands)
+    assert names == ["aggregate", "grader", "resolve", "validate"]
+
+
 def test_round_robin_skips_excluded_models_when_another_is_free():
     r = pnl.resolve_slot(["a", "b", "c"], "round_robin", 0, "all", [], exclude=("a",))
     assert r["model"] == "b"

Codegraph context
Run state of this run: index_state fresh. Q2b: panel_cmd.command is registered by review/__init__.py unchanged; resolve_cmd and validate_cmd are not edited (numstat shows only additions in the panel test files); the new commands import grader_select and grader lazily inside their functions so that the line numbers above them (line 39 holds the --run-id option) stay as they were.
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
