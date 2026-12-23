dcd4ed42eb98bb55e7c82fba3dc8a7eb04d49000
Review one task for spec compliance.

Task brief: Task 8 (T8): Add a test that compares the spec examples and policy with the deployed tier data. Create `tests/cli/eval/test_panel_slots.py`. It reads `.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`, extracts the YAML blocks of sections "B3.2" and "B3.3" and the Appendix D tier-order table, and reads `src/superclaude/cli/review/data/review-tiers.default.json` and `src/superclaude/skills/ccsession-tag/ccsession-models.json`; use `yaml.safe_load` and plain `json`, and locate paths from `Path(__file__)` like `tests/skills/test_model_alias_policy.py` does. Tests, written with model names read from the data and not hard-coded in the logic: (a) the arm panel is exactly `t1b, t2, t2b, t3` with `optional_tiers` `{t4: false}`, each panel tier has a slot and an `R1.<tier>` step, and the `R1.t4` step has a `when` key; (b) every slot-map tier id exists in the `tiers` block of `ccsession-models.json` (so `tier2b` is accepted) and its alias equals the alias in `review-tiers.default.json`; (c) every name in a slot's `live_model` is in that tier's model list and the first name is the tier's first model; (d) the Appendix D table has the five tiers and each row equals the data file's list in the same order; (e) a policy check, defined inside the test file with a comment that the issue 487 validator replaces it, returns no violation for the real map and returns a violation for each of `tier1b, tier2, tier2b, tier3, tier4` when that slot's `model` is replaced by `claude-fable-5-1` and when it is replaced by `claude-opus-5-5` while `opus_roles_allowed` is empty, and when it is replaced by a model above the ceiling while `opus_roles_allowed` is empty (F1: the data file has no such model, so the test adds the synthetic id `claude-opus-9-9` with class `opus-above-ceiling` to its in-memory copy of `classes` and never writes it to a file), and, with `opus_roles_allowed` set to a non-empty list, returns no violation for `claude-opus-5-5` and still returns a violation for `claude-opus-9-9` (R1:N1: only this case tells a real ceiling comparison from a blanket no-Opus rule, so the empty-roles cases alone do not test the ceiling), and returns a violation when `tier0` appears as a slot, and returns a violation for a model id with no entry in `classes` (F1). The check maps the policy ceiling `opus-5.5` to the model id `claude-opus-5-5` by one rule (F1): prefix `claude-` and replace the dot with a hyphen; a model is above the ceiling when its class is `opus-above-ceiling`, or its class is `opus` and its id is not that ceiling id. The check calls the existing code in `src/superclaude/cli/review/panel.py` (`_is_fable` for Fable; `validate_reflect_profile` for `tier0` and a missing `classes` entry, where its inputs fit) and does not copy it (F1), so the new logic in the test is the ceiling comparison, plus a small adapter from the slot-map dict to the slot list that `validate_reflect_profile` takes and a local check that a slot's model is in `classes` (R1:N2); (f) no model listed under `tier1b, tier2, tier2b, tier3, tier4` in the data file has class `fable`. Keep the file compatible with Python 3.10 (the CI selection job in `scripts/ci_selection.py` runs on 3.10), and do not put the text `claude-gw-` into any file under `src/`.
T8.AC1: `uv run pytest tests/cli/eval/test_panel_slots.py -v` passes, and each policy case fails if its replacement is removed from the check (the test shows that a Fable model or an Opus model in any of the five aliases is rejected).
T8.AC2: `uv run pytest tests/skills/test_model_alias_policy.py` and `make lint` still pass, which shows that no `claude-gw-` text was added under `src/` and that the new file is clean.
T8.AC3: The test fails when `glm-5.4` in the B3.3 block is changed back to `glm-5.3` and when a row of the Appendix D table is reordered, so the two YAML blocks and the Appendix D table cannot drift from the data silently. The label and name repairs in spec prose (Tasks 2 to 5) are checked only by the search criteria of those tasks (R2:F4).
T8.AC4: `git status --short` at the end of the task lists no path under `.claude/`; the changed product files are the spec file and the new test file.
Global constraints: - The deleted ab5 harness, its `decision.json`, panel template, `tests/test_ab5.py` and the experiment notes are not restored. Commit e866961d8 (2026-12-17) removed them on purpose; they stay readable at `e866961d8^` under `.dev/research/346-review-loop-experiments/`. The dated notes that the issue wants on those records go into the spec, the only place that survives.
- No framework code is written. The `superclaude lab` package from issue 487 does not exist (no `src/superclaude/cli/lab/`), so the `t4` switch and the policy validator stay specified in the spec; this plan adds only a test that guards the spec examples.
- Old text is not rewritten. A statement that was true before issue 488 keeps its words and gets a dated label (date 2026-12-22); only examples that define today's layout (the arm and slot-map blocks) are edited in place.
- Model names come from `src/superclaude/cli/review/data/review-tiers.default.json` (version 1.4.0), never from the issue text: Tier 3 is `glm-5.4` and `qwen4-max`; Tier 2b is `gpt-6.1-terra, glm-5.4, qwen4-max, muse-wonder-1.0`; Tier 4 is `gpt-6-luna, muse-ember-1.1, claude-haiku-5-5, grok-4.7`.
- The implementing session makes no live model call. The probe rows stay `not run: pending coordinator` until the coordinator records real results.
- Fable stays forbidden and Opus 5.5 stays the ceiling. No path under `.claude/` is staged, and nothing under `src/` gains the text `claude-gw-`.
- Deferred to the issue 487 framework and not built here: the map-only change test, the historical-input usability check and the lane map.
- Every task edits the same spec file or adds one test file, so the tasks run in order.
Start sha: dcd4ed42eb98bb55e7c82fba3dc8a7eb04d49000
Diff against the start snapshot: no tracked file changed in this task. New untracked file `tests/cli/eval/test_panel_slots.py` (full contents, 208 lines; the line numbers below are the file's own):
     1	"""Guards the eval-framework spec against the deployed tier data (issue 489).
     2	
     3	The spec ``.dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md`` holds an arm example
     4	(B3.2), a slot-map example (B3.3) and a dated copy of the tier model order (Appendix D). This test
     5	reads them and compares them with ``review-tiers.default.json`` and ``ccsession-models.json``.
     6	
     7	What it guards: the two YAML blocks and the Appendix D table. The label and name repairs in the
     8	spec prose are checked only by the search criteria of the plan tasks that made them.
     9	
    10	Enforcement type: STATIC (spec text and two data files). Model names are read from the data, never
    11	hard-coded in the logic; the only synthetic id is ``claude-opus-9-9``, added to an in-memory copy.
    12	
    13	``policy_violations`` below is a test-local stand-in: the ``superclaude lab`` validator of issue 487
    14	replaces it. It calls the existing production checks of ``panel.py`` for Fable, ``tier0`` and a model
    15	missing from ``classes``; the ceiling comparison, the slot-map adapter and the local ``classes``
    16	check for slots that are not tiers are the only new logic.
    17	"""
    18	
    19	import copy
    20	import json
    21	import re
    22	from pathlib import Path
    23	
    24	import pytest
    25	import yaml
    26	
    27	from superclaude.cli.review.panel import _is_fable, validate_reflect_profile
    28	
    29	ROOT = Path(__file__).resolve().parents[3]
    30	SPEC = ROOT / ".dev" / "designs" / "spec-task-eval-framework" / "SPEC-AND-CONTEXT.md"
    31	TIERS_FILE = (
    32	    ROOT
    33	    / "src"
    34	    / "superclaude"
    35	    / "cli"
    36	    / "review"
    37	    / "data"
    38	    / "review-tiers.default.json"
    39	)
    40	MODELS_FILE = (
    41	    ROOT / "src" / "superclaude" / "skills" / "ccsession-tag" / "ccsession-models.json"
    42	)
    43	
    44	PANEL_TIERS = ("tier1b", "tier2", "tier2b", "tier3", "tier4")
    45	# The data file has no model above the Opus 5.5 ceiling, so the test adds one to its own copy.
    46	ABOVE_CEILING = "claude-opus-9-9"
    47	UNKNOWN_MODEL = "claude-unknown-1-0"
    48	
    49	
    50	def _yaml_block(heading: str) -> dict:
    51	    text = SPEC.read_text(encoding="utf-8")
    52	    match = re.search(r"```yaml\n(.*?)```", text[text.index(heading) :], re.S)
    53	    assert match, f"no yaml block after {heading}"
    54	    return yaml.safe_load(match.group(1))
    55	
    56	
    57	def _appendix_d_table() -> dict:
    58	    text = SPEC.read_text(encoding="utf-8")
    59	    block = text[text.index("### Update of 2026-12-22") :]
    60	    lines = block[block.index("| tier | models in order |") :].splitlines()[2:]
    61	    rows = {}
    62	    for line in lines:
    63	        if not line.startswith("|"):
    64	            break
    65	        cells = [cell.strip() for cell in line.strip("|").split("|")]
    66	        rows[cells[0]] = [name.strip() for name in cells[1].split(",")]
    67	    return rows
    68	
    69	
    70	@pytest.fixture(scope="module")
    71	def tiers() -> dict:
    72	    return json.loads(TIERS_FILE.read_text(encoding="utf-8"))
    73	
    74	
    75	@pytest.fixture
    76	def slot_map() -> dict:
    77	    return _yaml_block("### B3.3 Slot map")
    78	
    79	
    80	def with_synthetic_classes(tiers: dict) -> dict:
    81	    """A copy of the tier data that also knows the synthetic above-ceiling model."""
    82	    data = copy.deepcopy(tiers)
    83	    data["classes"][ABOVE_CEILING] = "opus-above-ceiling"
    84	    return data
    85	
    86	
    87	def policy_violations(slot_map: dict, tiers: dict) -> list:
    88	    """Test-local policy check; the issue 487 validator replaces it."""
    89	    policy = slot_map["policy"]
    90	    classes = tiers["classes"]
    91	    # The policy spells the ceiling "opus-5.5"; model ids are "claude-opus-5-5".
    92	    ceiling_id = "claude-" + policy["ceiling"].replace(".", "-")
    93	    errors = []
    94	    for name, slot in slot_map["slots"].items():
    95	        model = slot["model"]
    96	        if re.fullmatch(r"tier[0-9]{1,2}[a-z]?", name):
    97	            # Adapter: panel.py checks a slot list and the tier file's models, so the slot's own
    98	            # model joins its tier in a copy; one slot per call keeps the 3-reviewer limit out.
    99	            local = copy.deepcopy(tiers)
   100	            local["aliases"].setdefault(name, {"models": []})["models"].append(model)
   101	            errors += validate_reflect_profile(
   102	                {"slots": [{"tier": name, "count": 1}]}, local
   103	            )
   104	        else:
   105	            if _is_fable(model, classes):
   106	                errors.append(f"slot {name}: {model} is a Fable model")
   107	            if model not in classes:
   108	                errors.append(f"slot {name}: {model} has no entry in classes")
   109	        cls = classes.get(model)
   110	        if cls == "opus-above-ceiling" or (cls == "opus" and model != ceiling_id):
   111	            errors.append(
   112	                f"slot {name}: {model} is above the ceiling {policy['ceiling']}"
   113	            )
   114	        elif cls == "opus" and not policy["opus_roles_allowed"]:
   115	            errors.append(
   116	                f"slot {name}: {model} is an Opus model and no role may use Opus"
   117	            )
   118	    return errors
   119	
   120	
   121	def test_arm_panel_is_the_settled_panel() -> None:
   122	    arm = _yaml_block("### B3.2 Arm")
   123	    assert arm["panel"]["tiers"] == ["t1b", "t2", "t2b", "t3"]
   124	    assert arm["panel"]["optional_tiers"] == {"t4": False}
   125	    steps = {step["id"]: step for step in arm["steps"]}
   126	    for tier in arm["panel"]["tiers"]:
   127	        assert tier in arm["slots"]
   128	        assert steps[f"R1.{tier}"]["slot"] == tier
   129	    assert "panel.optional_tiers.t4" in steps["R1.t4"]["when"]
   130	
   131	
   132	def test_slot_map_aliases_and_live_models_match_the_data(
   133	    slot_map: dict, tiers: dict
   134	) -> None:
   135	    known = json.loads(MODELS_FILE.read_text(encoding="utf-8"))["tiers"]
   136	    with_live_model = []
   137	    for name, slot in slot_map["slots"].items():
   138	        if "alias" not in slot:  # `primary` is a plain model, not a tier slot
   139	            continue
   140	        assert name in known, f"{name} is not a ccsession tier"
   141	        assert slot["alias"] == tiers["aliases"][name]["alias"]
   142	        if "live_model" not in slot:  # tier1b has no live stand-in
   143	            continue
   144	        models = tiers["aliases"][name]["models"]
   145	        names = slot["live_model"].split("|")
   146	        assert all(item in models for item in names), (name, names, models)
   147	        assert names[0] == models[0], f"{name} must lead with {models[0]}"
   148	        with_live_model.append(name)
   149	    assert {"tier2", "tier2b", "tier3", "tier4"} <= set(with_live_model)
   150	
   151	
   152	def test_appendix_d_table_matches_the_data_in_order(tiers: dict) -> None:
   153	    table = _appendix_d_table()
   154	    assert list(table) == list(PANEL_TIERS)
   155	    for tier in PANEL_TIERS:
   156	        assert table[tier] == tiers["aliases"][tier]["models"], tier
   157	
   158	
   159	def test_real_map_has_no_policy_violation(slot_map: dict, tiers: dict) -> None:
   160	    policy = slot_map["policy"]
   161	    assert {"fable", "tier0"} <= set(policy["forbidden"])
   162	    assert policy["ceiling"] == "opus-5.5"
   163	    assert policy["opus_roles_allowed"] == []
   164	    assert ABOVE_CEILING not in tiers["classes"], (
   165	        "the data now has a model above the ceiling"
   166	    )
   167	    assert policy_violations(slot_map, with_synthetic_classes(tiers)) == []
   168	
   169	
   170	@pytest.mark.parametrize("tier", PANEL_TIERS)
   171	@pytest.mark.parametrize(
   172	    "model", ["claude-fable-5-1", "claude-opus-5-5", ABOVE_CEILING, UNKNOWN_MODEL]
   173	)
   174	def test_policy_rejects_forbidden_opus_and_unknown_models(
   175	    tier: str, model: str, slot_map: dict, tiers: dict
   176	) -> None:
   177	    slot_map["slots"][tier]["model"] = model
   178	    assert policy_violations(slot_map, with_synthetic_classes(tiers)), (tier, model)
   179	
   180	
   181	@pytest.mark.parametrize("tier", PANEL_TIERS)
   182	def test_ceiling_comparison_with_an_opus_role_allowed(
   183	    tier: str, slot_map: dict, tiers: dict
   184	) -> None:
   185	    """Only a non-empty `opus_roles_allowed` tells a ceiling check from a blanket no-Opus rule."""
   186	    data = with_synthetic_classes(tiers)
   187	    slot_map["policy"]["opus_roles_allowed"] = ["adjudicator"]
   188	    slot_map["slots"][tier]["model"] = "claude-opus-5-5"
   189	    assert policy_violations(slot_map, data) == []
   190	    slot_map["slots"][tier]["model"] = ABOVE_CEILING
   191	    assert policy_violations(slot_map, data)
   192	
   193	
   194	def test_policy_rejects_a_tier0_slot(slot_map: dict, tiers: dict) -> None:
   195	    slot_map["slots"]["tier0"] = {
   196	        "alias": "claude-gw-tier0[1m]",
   197	        "model": "claude-sonnet-5-5",
   198	    }
   199	    errors = policy_violations(slot_map, with_synthetic_classes(tiers))
   200	    assert any("tier0" in error for error in errors), errors
   201	
   202	
   203	def test_no_fable_model_in_the_panel_tiers(tiers: dict) -> None:
   204	    for tier in PANEL_TIERS:
   205	        for model in tiers["aliases"][tier]["models"]:
   206	            assert tiers["classes"].get(model) != "fable", (tier, model)
   207	            assert not _is_fable(model, tiers["classes"]), (tier, model)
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
