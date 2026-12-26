5fb70139406df9ed56b03503e2f0f041d9599f00
Review one task for spec compliance.

Task brief: 
## Task 9: Allow quick-t3, standard and deep by hand, for their real runs

Depends on: Task 3, Task 7, Task 8

In `src/superclaude/cli/review/decide/contract.py:65` set `NOT_READY = ("quick-t4", "direct-t3", "direct-t4", "quick-worker-tier2", "quick-duo", "quick-trio", "deep-opus")`; make the default for a request with neither config nor depth (about line 192) test `"standard" in NOT_READY`; update the refusal text (about line 209). Keep the override at `eval/decide_arm.py:182-183`, so the eval still refuses the full pipeline. Update the matching sentences about hand-made runs in `SKILL.md` and `commands/decide.md`. This task's change is not merged without Task 10. In `tests/asks/test_decision_decide_commands.py`, only the refused list at line 1212 changes here; the depth choice and `refs/watch.md` wait for Task 10.

Covers: REQ-1720001, REQ-1720003

Acceptance criteria:
T9.AC1: `uv run pytest tests/review/decide tests/asks tests/skills`, `make lint` and `make verify-sync` pass, with `test_switched_off.py` expecting exactly those seven names to be refused and a request with neither config nor depth to run `standard`.
T9.AC2: `DEPTHS_READY` and `SHADOW_ENABLED_DEFAULT` are still `False`.
T9.AC3: The issue's first criterion (the hash in a trial results line and telling the worker about the file) serves only the trial and was dropped by the coordinator on 2026-12-24: nothing is built for it and the trial code is unchanged.
T9.AC4: Start state: none, launch path unchanged: src/superclaude/cli/review/decide/contract.py:65

Explicit instructions given with this run (coordinator): never call a GLM model in a test; make no paid call; install nothing; never switch live answering on; the real Decide runs stay with the coordinator.
Coordinator instruction for this task (2026-12-25): build Task 9 as planned, with its tests, and stop; the real runs are the coordinator's; never switch live answering on or off; make no model call; no GLM model in any run. The files under `.dev/issues/` are the worker's report folder and are not part of the task's diff.

Global constraints: 
## Constraints

- Files that may change: `src/superclaude/cli/review/decide/**`, `src/superclaude/cli/asks/decision_*.py`, `src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/skills/sc-decide-protocol/**`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, `src/superclaude/agents/decide-*.md`, `src/superclaude/commands/decide.md`, `docs/reference/decision-ledger.md`, `docs/reference/model-aliases.md`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `src/superclaude/skills/ccsession-tag/README.md`, and the tests of these files.
- The side-by-side trial is no longer wanted (owner, 2026-12-24, through the coordinator). `SHADOW_ENABLED_DEFAULT` stays `False`; no trial code is deleted or changed, and the trial section of `refs/watch.md` stays as it is.
- Live answering is on through issue 1685, which edits `_rule` in `src/superclaude/cli/asks/decision_decide.py`. This work does not touch `_rule`, `_pick` or live answering.
- The proxy's existing `REQUEST`, `RESPONSE`, `TIER` and `STAND-IN` log lines stay byte for byte.
- Nothing is installed on this machine before the study of issue 1402 has ended: no `superclaude install` and no copy into `~/.claude`. `make sync-dev`, which writes only inside the checkout, is allowed.
- The executor makes no paid or live model call and no GitHub write. The coordinator does the real runs, pushes and pull requests.
- No GLM model answers any test run. No large model holds two seats in a test.
- No secret is printed or written to a file.
- Merge order: the Phase 1 change merges on its own. Phase 2 merges only after the id proof: one real run by the coordinator, with a helper that reads a file and starts a second helper that reads a file, where the id the session got, the `agent-<id>.jsonl` name and every `agent=` value in the proxy log agree and every request has a line. The proof means "reported by the gateway", no more. The executor stops after Task 1 and reports, so Phase 1 can merge and the proof can run; Task 2 merges only with the proof note in `./artifacts/`. Phase 4 merges only as a whole, after the real runs, and needs issue 1717 merged, the study of issue 1402 ended and an install.
- Python runs through `uv`. After a change under `src/superclaude/{skills,agents,commands}`, `make sync-dev` and `make verify-sync` pass.
Start sha: 5fb70139406df9ed56b03503e2f0f041d9599f00
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/review/decide/contract.py b/src/superclaude/cli/review/decide/contract.py
index 2c5ff6c90..c63c08972 100644
--- a/src/superclaude/cli/review/decide/contract.py
+++ b/src/superclaude/cli/review/decide/contract.py
@@ -59,10 +59,21 @@ CONFIG_DEPTH = {
 V0 = "v0"
 # With no `config`, `depth` picks one of these (amendment A1, rule 4 and 18.1 rule 1).
 DEPTH_CONFIG = {"quick": "quick-t3", "standard": "standard", "deep": "deep"}
-# Switched off for now (issue 917): only `v0` runs. `intake` refuses every name here before
-# any model call, and a request that names neither `config` nor `depth` runs `v0`. The full
-# pipeline does not finish a run and a quick seat that reads a file is recorded as unknown.
-NOT_READY = tuple(CONFIG_DEPTH)
+# Switched off (issue 917): `intake` refuses every name here before any model call. A request
+# made by hand may run `v0`, `quick-t3`, `standard` and `deep` (issue 1720): each of the three
+# is proven by one real run before it stays out of this list. A request that names neither
+# `config` nor `depth` runs `standard`, or `v0` while `standard` is in this list. Building a
+# deeper run for a worker's question is a separate switch (`asks/decision_decide.py`,
+# `DEPTHS_READY`).
+NOT_READY = (
+    "quick-t4",
+    "direct-t3",
+    "direct-t4",
+    "quick-worker-tier2",
+    "quick-duo",
+    "quick-trio",
+    "deep-opus",
+)
 # Configurations whose result has no pack: `v0` and the `v0` prompt run by a Tier 2 worker.
 PACKLESS_CONFIGS = (V0, "quick-worker-tier2")
 REPLY_ROUTES = ("dispatch-reply", "person-only", "none")
@@ -185,11 +196,11 @@ def resolve_config_depth(request: dict[str, Any]) -> tuple[str, str]:
     Only `config`: the depth of that configuration. Only `depth`: the configuration of that
     depth (`quick` is `quick-t3`). Both: they agree (intake refused them otherwise); `v0` and
     an unlisted name take the given depth. Neither: `standard` and `standard`, or `v0` at
-    `standard` while `NOT_READY` names configurations."""
+    `standard` while `NOT_READY` names `standard`."""
     config, depth = request.get("config"), request.get("depth")
     if config is None:
         if depth is None:
-            return (V0 if NOT_READY else "standard"), "standard"
+            return (V0 if "standard" in NOT_READY else "standard"), "standard"
         return DEPTH_CONFIG[depth], depth
     if depth is None:
         depth = CONFIG_DEPTH.get(config, "standard")
@@ -206,7 +217,8 @@ def switched_off(request: Any) -> str | None:
     config, _ = resolve_config_depth(request)
     if config not in NOT_READY:
         return None
-    return f"configuration {config} is switched off: only {V0} runs"
+    runs = ", ".join([V0, *(c for c in CONFIG_DEPTH if c not in NOT_READY)])
+    return f"configuration {config} is switched off; these run: {runs}"
 
 
 def _decision_problems(decisions: Any) -> list[str]:
diff --git a/src/superclaude/cli/review/decide/eval/decide_arm.py b/src/superclaude/cli/review/decide/eval/decide_arm.py
index 2e783cff3..d6244998e 100644
--- a/src/superclaude/cli/review/decide/eval/decide_arm.py
+++ b/src/superclaude/cli/review/decide/eval/decide_arm.py
@@ -180,7 +180,8 @@ def guarded_cli(scratch: str, log: str, closed: list[str], home: str) -> None:
     none; the full pipeline's evidence check starts `gh` to read a listed comment."""
     from superclaude.cli.main import main
 
-    # the eval measures the quick paths, which are switched off for normal use
+    # The eval measures every quick and direct path, most of them switched off for normal
+    # use, and refuses the full pipeline: so a request with no `config` and no `depth` is `v0`.
     contract.NOT_READY = rs.FULL_PIPELINE
 
     def real(p: Any) -> Path:
diff --git a/src/superclaude/commands/decide.md b/src/superclaude/commands/decide.md
index 9c89f0222..e1a1b9dff 100644
--- a/src/superclaude/commands/decide.md
+++ b/src/superclaude/commands/decide.md
@@ -1,6 +1,6 @@
 ---
 name: decide
-description: "Recommends a pick for each open decision of a decide-request/1 file (or one question with options) with the single-model v0 prompt and writes the run files"
+description: "Recommends a pick for each open decision of a decide-request/1 file (or one question with options) with the standard pipeline, or the configuration named, and writes the run files"
 category: utility
 complexity: basic
 mcp-servers: []
@@ -25,8 +25,8 @@ Takes a `decide-request/1` file, or one free-text question with its options, and
 
 Repeat `--option` once for each option.
 
-- Without `--depth` and `--config`, free text runs `v0`, the single-model baseline prompt.
-- Only `v0` runs for now: `--depth` without `--config v0`, and every other `--config`, end with exit 2 before any model call.
+- Without `--depth` and `--config`, free text runs `standard`, the full pipeline, which makes many model calls. `--config v0` runs the single-model baseline prompt, one call.
+- `v0`, `quick-t3`, `standard` and `deep` run. `--depth quick` is `quick-t3`. Every other `--config` ends with exit 2 before any model call.
 - With a request file, the file sets `config` and `depth`; a file whose two values disagree is refused (exit 2).
 - `--request` is the worker form: it also writes `return-contract.yaml` in the run's output folder.
 
diff --git a/src/superclaude/skills/sc-decide-protocol/SKILL.md b/src/superclaude/skills/sc-decide-protocol/SKILL.md
index 049886d67..6fcc684c7 100644
--- a/src/superclaude/skills/sc-decide-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-decide-protocol/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: sc:decide-protocol
-description: "Backs /sc:decide: checks a decide-request/1 with intake, runs the v0 prompt (the quick, direct and full-pipeline configurations are switched off and refused) and writes result.json"
+description: "Backs /sc:decide: checks a decide-request/1 with intake, runs v0, quick-t3, standard or deep (the other quick and direct configurations and deep-opus are switched off and refused) and writes result.json"
 allowed-tools: Read, Write, Agent, Bash(superclaude review decide *), Bash(test *)
 ---
 
@@ -12,7 +12,7 @@ Backs `/sc:decide` (`~/.claude/commands/sc/decide.md`, or `.claude/commands/sc/d
 
 ## Config dispatch
 
-Arguments: free text takes `--config <name>` and `--depth quick|standard|deep`; `--request <path>` names a request file for a worker run (`## Request mode`). With a request file, `--config` and `--depth` are refused (exit 2, "the request file sets config and depth"). `intake` exits 2 when `config` and `depth` disagree. The configuration that runs is `config`; without it, the one `depth` names (`quick` is `quick-t3`); without both, `v0`. **Only `v0` runs for now.** `intake` (step 2) refuses every other named configuration, and a `depth` given without a `config`, with exit 2 ("configuration <name> is switched off: only v0 runs") before any model call. The table says what each one runs once it is switched back on.
+Arguments: free text takes `--config <name>` and `--depth quick|standard|deep`; `--request <path>` names a request file for a worker run (`## Request mode`). With a request file, `--config` and `--depth` are refused (exit 2, "the request file sets config and depth"). `intake` exits 2 when `config` and `depth` disagree. The configuration that runs is `config`; without it, the one `depth` names (`quick` is `quick-t3`); without both, `standard`. **`v0`, `quick-t3`, `standard` and `deep` run.** `intake` (step 2) refuses every other named configuration (`quick-t4`, `quick-duo`, `quick-trio`, `direct-t3`, `direct-t4`, `quick-worker-tier2`, `deep-opus`) with exit 2 ("configuration <name> is switched off; these run: v0, quick-t3, standard, deep") before any model call. The table says what each one runs, a switched-off one once it is switched back on.
 
 | `config` | What runs |
 |---|---|
diff --git a/tests/asks/test_decision_decide_commands.py b/tests/asks/test_decision_decide_commands.py
index b6c61fd2f..d8790e3a8 100644
--- a/tests/asks/test_decision_decide_commands.py
+++ b/tests/asks/test_decision_decide_commands.py
@@ -1278,7 +1278,17 @@ def test_as_shipped_build_takes_no_depth(world, tmp_path, monkeypatch, depth):
 
 
 def test_as_shipped_both_switches_are_off():
-    assert SHIPPED[0] is False and SHIPPED[1] == tuple(contract.CONFIG_DEPTH)
+    # Issue 1720: a request made by hand may run `quick-t3`, `standard` and `deep`, for their
+    # real runs. `build` still writes `v0` for every question (`DEPTHS_READY`).
+    assert SHIPPED[0] is False and SHIPPED[1] == (
+        "quick-t4",
+        "direct-t3",
+        "direct-t4",
+        "quick-worker-tier2",
+        "quick-duo",
+        "quick-trio",
+        "deep-opus",
+    )
 
 
 # ------------------------------------------------- typing a screen answer (issue 1685)
diff --git a/tests/review/decide/test_switched_off.py b/tests/review/decide/test_switched_off.py
index e9d1575a4..369149f59 100644
--- a/tests/review/decide/test_switched_off.py
+++ b/tests/review/decide/test_switched_off.py
@@ -1,4 +1,8 @@
-"""Only `v0` runs until the deeper paths are fixed (issue 917, q-095bec). Invented text only."""
+"""Which configurations a request made by hand may run (issue 917, q-095bec; issue 1720).
+
+`v0`, `quick-t3`, `standard` and `deep` run; the other seven names are refused before any model
+call. Invented text only.
+"""
 
 from __future__ import annotations
 
@@ -8,61 +12,90 @@ import pytest
 from click.testing import CliRunner
 from test_contract_amendments import intake, make_request, write
 
+from superclaude.cli.asks import decision_decide, decision_shadow
 from superclaude.cli.main import main
 from superclaude.cli.review.decide import contract
 
 SWITCHED_OFF = (
-    "quick-t3",
     "quick-t4",
-    "quick-duo",
-    "quick-trio",
     "direct-t3",
     "direct-t4",
     "quick-worker-tier2",
-    "standard",
-    "deep",
+    "quick-duo",
+    "quick-trio",
     "deep-opus",
 )
+READY = ("quick-t3", "standard", "deep")
+REFUSAL = "is switched off; these run: v0, quick-t3, standard, deep"
 
 
-def test_every_named_configuration_but_v0_is_switched_off():
-    assert set(contract.NOT_READY) == set(SWITCHED_OFF) == set(contract.CONFIG_DEPTH)
+def test_exactly_seven_named_configurations_are_switched_off():
+    assert contract.NOT_READY == SWITCHED_OFF
+    assert set(contract.CONFIG_DEPTH) - set(contract.NOT_READY) == set(READY)
+    # no switched-off name is what a bare `--depth` picks
+    assert set(contract.DEPTH_CONFIG.values()) == set(READY)
 
 
-@pytest.mark.parametrize(
-    "over",
-    [
-        *({"config": c} for c in SWITCHED_OFF),
-        *({"depth": d} for d in contract.DEPTHS),
-    ],
-    ids=str,
-)
-def test_intake_refuses_a_switched_off_run_before_any_call(tmp_path, over):
-    out = intake(tmp_path, make_request(tmp_path, **over))
+def test_the_two_other_switches_are_still_off():
+    """Building a deeper run for a worker's question, and the side-by-side trial, stay off."""
+    assert decision_decide.DEPTHS_READY is False
+    assert decision_shadow.SHADOW_ENABLED_DEFAULT is False
+
+
+@pytest.mark.parametrize("config", SWITCHED_OFF)
+def test_intake_refuses_a_switched_off_run_before_any_call(tmp_path, config):
+    out = intake(tmp_path, make_request(tmp_path, config=config))
     assert out.exit_code == 2
-    assert "is switched off: only v0 runs" in out.output
+    assert f"configuration {config} {REFUSAL}" in out.output
     # no run folder: no clock, no call ledger, nothing a later step could start from
     assert not (tmp_path / "run").exists()
 
 
 @pytest.mark.parametrize(
-    "over", [{}, {"config": "v0"}, {"config": "v0", "depth": "deep"}], ids=str
+    "over,runs",
+    [
+        ({}, ("standard", "standard")),  # neither `config` nor `depth`
+        ({"config": "v0"}, ("v0", "standard")),
+        ({"config": "v0", "depth": "deep"}, ("v0", "deep")),
+        *(({"config": c}, (c, contract.CONFIG_DEPTH[c])) for c in READY),
+        *(({"depth": d}, (contract.DEPTH_CONFIG[d], d)) for d in contract.DEPTHS),
+    ],
+    ids=str,
 )
-def test_the_normal_run_is_v0(tmp_path, over):
+def test_intake_accepts_what_runs_and_it_resolves_as_asked(tmp_path, over, runs):
+    request = make_request(tmp_path, **over)
+    out = intake(tmp_path, request)
+    assert out.exit_code == 0, out.output
+    assert contract.resolve_config_depth(request) == runs
+    assert contract.switched_off(request) is None
+
+
+@pytest.mark.parametrize("over", [{"config": "v0"}, {"config": "v0", "depth": "deep"}])
+def test_a_request_that_names_v0_still_writes_a_v0_result(tmp_path, over):
     request = make_request(tmp_path, **over)
     assert intake(tmp_path, request).exit_code == 0
     code, result = write(tmp_path, request)
     assert code == 0 and result["config"] == "v0"
 
 
+def test_with_the_full_pipeline_refused_a_bare_request_runs_v0(tmp_path, monkeypatch):
+    """The eval refuses the full pipeline (`eval/decide_arm.py`): its bare request is `v0`."""
+    monkeypatch.setattr(contract, "NOT_READY", ("standard", "deep", "deep-opus"))
+    request = make_request(tmp_path)
+    assert contract.resolve_config_depth(request) == ("v0", "standard")
+    assert contract.switched_off(request) is None
+    refused = contract.switched_off({**request, "depth": "deep"})
+    assert "configuration deep is switched off; these run: v0, quick-t3, " in refused
+
+
 @pytest.mark.parametrize(
     "command,config",
     [
-        (["preflight"], "quick-t3"),
         (["preflight"], "direct-t3"),
-        (["preflight"], "standard"),  # `quick-run` refuses a full pipeline on its own
-        (["quick-run", "--prepare"], "quick-t3"),
+        (["preflight"], "quick-duo"),
+        (["preflight"], "deep-opus"),
         (["quick-run", "--prepare"], "direct-t3"),
+        (["quick-run", "--prepare"], "quick-t4"),
     ],
     ids=str,
 )
@@ -74,5 +107,5 @@ def test_the_later_steps_refuse_a_run_that_skipped_intake(tmp_path, command, con
         main, ["review", "decide", *command, "--request", str(path)]
     )
     assert out.exit_code == 2
-    assert "is switched off: only v0 runs" in out.output
+    assert f"configuration {config} {REFUSAL}" in out.output
     assert not (tmp_path / "run").exists()
diff --git a/tests/skills/test_decide_dispatch.py b/tests/skills/test_decide_dispatch.py
index a36ebece5..854e813d8 100644
--- a/tests/skills/test_decide_dispatch.py
+++ b/tests/skills/test_decide_dispatch.py
@@ -62,11 +62,16 @@ def request(tmp_path, **over):
 # ---- which configuration runs (AC1) ----
 
 
-def test_free_text_with_neither_flag_runs_v0(tmp_path):
+def test_free_text_with_neither_flag_runs_standard(tmp_path):
     assert "free text with neither writes no `config`" in text()
-    assert "without both, `v0`" in text()
-    assert "**Only `v0` runs for now.**" in text()
-    assert contract.resolve_config_depth(request(tmp_path)) == ("v0", "standard")
+    assert "without both, `standard`" in text()
+    assert "**`v0`, `quick-t3`, `standard` and `deep` run.**" in text()
+    assert contract.resolve_config_depth(request(tmp_path)) == ("standard", "standard")
+    # the skill names exactly the refused configurations and quotes the refusal itself
+    for name in contract.NOT_READY:
+        assert f"`{name}`" in text().split("## Steps")[0], name
+    refusal = contract.switched_off(request(tmp_path, config=contract.NOT_READY[0]))
+    assert refusal.split("; ", 1)[1] in text()
 
 
 def test_the_config_flag_writes_config_and_v0_runs_the_baseline_prompt(tmp_path):
@@ -143,7 +148,8 @@ def test_the_command_offers_the_three_flags_and_the_new_default():
         "--request <absolute path",
     ):
         assert needle in command
-    assert "free text runs `v0`" in command
+    assert "free text runs `standard`" in command
+    assert "`v0`, `quick-t3`, `standard` and `deep` run" in command
 
 
 # ---- the installed command probe (AC2) ----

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
