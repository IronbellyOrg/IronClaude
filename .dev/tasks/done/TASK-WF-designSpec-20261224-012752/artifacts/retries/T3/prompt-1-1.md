adbcc40d67437c51d51f8e91a97a5180e108552e
Review one task for spec compliance.

Task brief: ## Task 3: Add the stand-in name rules to models.py

Depends on: Task 2

In `src/superclaude/skills/ccsession-tag/models.py`, add the two exact name patterns, a prefix pattern for names that start like one, `model_family`, `model_version`, `best_slot` and the pure function `stand_in_tier` with the contracts in `./source.md` section 3. `best_slot` is the ranking `named_fallback` uses today (`local-gateway-alias-proxy.py` line 443). Reuse `gateway_alias` (line 336), `canonical_claude_name` (line 346) and `unavailable` (line 635). Tiers have the shape `_all_tiers` returns: `{"label", "window", "models": [(slot, model, window)]}`. Add unit tests to `tests/unit/test_ccsession_tiers.py`, which already loads this module.

Acceptance criteria:
- T3.AC1: `model_family` gives `claude-haiku` for `claude-haiku-5-5`, `claude-sonnet` for `claude-sonnet-4-5-20250929`, `gpt-sol` for `gpt-6.1-sol`, `gpt-luna` for `gpt-6-luna`, `qwen-max` for both `Qwen3.8-max` and `qwen4-max`, and different names for `muse-wonder-1.0` and `muse-wonder-full-1.0`; it also gives `claude-haiku` for `anthropic/claude-haiku-5-5` and `us.anthropic.claude-haiku-5-5-v1:0` (R1:M1).
- T3.AC2: `model_version` orders `qwen4-max` above `Qwen3.8-max` and `claude-haiku-6` above `claude-haiku-5-5`; a date only breaks a tie, and a provider prefix or `-v1:0` ending on a Claude name adds no version number; `kimi-k2.7` ranks above `kimi-k2-0905`, and `qwen4-max` above `qwen-max-2025-01-25` (R1:M3).
- T3.AC3: For a family name, `stand_in_tier` returns the newest version first, at the slot `best_slot` picks over the owner's tiers and then over all given tiers; then every other model of that family, newest first, each once; no model of another family; each other model once at its best slot; the window of the first entry; and the label `<family> family`.
- T3.AC4: When two names of one family tie on version and date, a name held in the owner's tiers comes before one that is not, then the one whose slot `best_slot` ranks higher comes first and sets the window, and the other follows it; shown with `claude-haiku-5-5` and `anthropic/claude-haiku-5-5` in two slots (R1:M2).
- T3.AC5: A family name of family `glm` returns the made-up GLM models that slots hold, newest first: naming the family asks for GLM, so nothing is moved or passed over.
- T3.AC6: For a bare slot, it returns that slot's tier with the named slot first and the rest in list order, each model once, every model whose family holds `glm` moved to the end (shown also with a made-up `glm-9.9-flash`), the window of the new first entry, and the named slot and model when they were moved.
- T3.AC7: It raises `ValueError` with the section 5 reason text for a slot no tier lists, a slot whose tier is not among the given tiers, and a family no given slot holds. It reads no file, changes nothing it was given and makes no network call.
- T3.AC8: `compact_settings`, `model_window` and `resolve_tiers` behave as before; `uv run pytest tests/unit/test_ccsession_tiers.py` passes and `make verify-sync` passes after `make sync-dev`.
Global constraints: ## Constraints

- The build runs in this checkout at once. No file below is edited until Task 2's evidence file says `gate: met`. Issue 1402 takes integration before its new lock and not again until its study has ended. The change may merge, but it is not installed on this machine (`superclaude install`) before the last stage of that study, because the study runs the real command through the installed proxy.
- Only these five files change: `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md`. A need for any other file stops the task and is reported.
- Issue 1717 edits two of the same files (`tests/unit/test_ccsession_tiers.py`, `docs/reference/model-aliases.md`), so whichever merges second is checked again. Issue 1402 also edits `tests/skills/test_model_alias_policy.py`.
- Not built here: the agent file and code of issue 1402, the launcher README, any Coder repository change, renumbering Tier 4, stand-in names in skills, commands, review panels or `ccsession --model`, and a "latest" list.
- Requests that use an exact model name or a tier name keep their routing, errors and log lines unchanged.
- Tests use the stand-in model server and made-up slot values. No test calls a real model. No test uses GLM 5.4.
- Edit under `src/`, then run `make sync-dev`. Never stage a path under `.claude/`.
- The choices in `./source.md` section 10 are not the owner's decisions; do not describe them as such in code, docs or notes.
Start sha: adbcc40d67437c51d51f8e91a97a5180e108552e
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t3-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t3-test.log
new file mode 100644
index 000000000..9f00399af
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t3-test.log
@@ -0,0 +1,11 @@
+$ uv run pytest tests/unit/test_ccsession_tiers.py -q   (run before the formatter; the formatter then changed layout only)
+273 passed, 1 warning in 211.29s (0:03:31)
+$ uv run pytest tests/unit/test_ccsession_tiers.py -q -k "model_family or model_version or family_name or slot_name or stand_in"   (after the formatter)
+33 passed, 240 deselected, 1 warning in 0.67s
+$ make sync-dev   (exit code 0)
+$ make verify-sync
+✅ All components in sync.
+$ uv run ruff check src/superclaude/skills tests/unit
+All checks passed!
+$ uv run ruff format --check src/superclaude/skills tests/unit
+339 files already formatted
diff --git a/src/superclaude/skills/ccsession-tag/models.py b/src/superclaude/skills/ccsession-tag/models.py
index 42865a195..a50634345 100644
--- a/src/superclaude/skills/ccsession-tag/models.py
+++ b/src/superclaude/skills/ccsession-tag/models.py
@@ -745,6 +745,126 @@ def model_window(model: str, data=None, tenv=None) -> tuple:
     return DEFAULT_WINDOW, "not in any tier"
 
 
+# --- stand-in names for agent files (issue 1716) -----------------------------
+# Two names that stand for whatever the tier slots hold today: the newest model
+# of a family (claude-gw-current-claude-haiku) or a slot (claude-gw-t3model02).
+
+FAMILY_NAME = re.compile(r"claude-gw-current-([a-z]+(?:-[a-z]+)*)")
+SLOT_NAME = re.compile(r"claude-gw-(t[0-9]{1,2}[a-z]?model[0-9]{2})")
+# A name that starts like one of the two: mistyped, unless the server has it.
+STAND_IN_LIKE = re.compile(r"claude-gw-(?:t[0-9]|current-)")
+# -2025-01-25, -20250929, @20260101 or -0905, as a whole part of a model name.
+_DATE = re.compile(r"(?:-[0-9]{4}-[0-9]{2}-[0-9]{2}|[-@][0-9]{8}|-[0-9]{4})(?![^-@])")
+
+
+def model_family(model: str) -> str:
+    """The model name without its version: claude-haiku-5-5 is claude-haiku."""
+    bare = re.sub(r"\[1m\]$", "", model)
+    slug = gateway_alias(canonical_claude_name(bare) or bare)[len("claude-gw-") :]
+    parts = (re.sub(r"[0-9.]", "", part) for part in slug.split("-"))
+    return "-".join(part for part in parts if part)
+
+
+def model_version(model: str) -> tuple:
+    """(numbers in the name, date or 0); compare two to find the newer model.
+
+    Dates are left out of the numbers and only break a tie. Dates of different
+    shapes, or without a year (-0905), are not reliably ordered against each
+    other.
+    """
+    bare = re.sub(r"\[1m\]$", "", model)
+    date = _DATE.search(bare)
+    name = _DATE.sub("", canonical_claude_name(bare) or bare)
+    numbers = tuple(int(n) for n in re.findall(r"[0-9]+", name))
+    return numbers, int(re.sub(r"[^0-9]", "", date.group(0))) if date else 0
+
+
+def best_slot(tiers: dict, model: str):
+    """(rank, tier name, tier, entry) where model ranks best, else None.
+
+    The rank is the position in the tier's list, then the tier number and
+    suffix. A model named exactly is routed by it too (the proxy's
+    named_fallback).
+    """
+    candidates = []
+    for name, tier in tiers.items():
+        number = re.fullmatch(r"tier(\d+)([a-z]?)", name)
+        for position, entry in enumerate(tier["models"]):
+            if entry[1] == model:
+                rank = (position, int(number[1]), number[2])
+                candidates.append((rank, name, tier, entry))
+    return min(candidates, key=lambda item: item[0]) if candidates else None
+
+
+def _family_tier(family: str, tiers: dict, access) -> tuple:
+    """(tier name, tier) listing the family's models in `tiers`, newest first."""
+    allowed = access["allowed"] if access else tiers
+    owner = {name: tier for name, tier in tiers.items() if name in allowed}
+    held = dict.fromkeys(
+        entry[1]
+        for tier in tiers.values()
+        for entry in tier["models"]
+        if model_family(entry[1]) == family
+    )
+    picks = []
+    for model in held:
+        mine = best_slot(owner, model)
+        picks.append((mine is None, mine or best_slot(tiers, model)))
+    if not picks:
+        raise ValueError(f"no slot holds a {family} model")
+    # Two sorts, both stable: on an equal version the owner's own tiers come
+    # first, then the better rank.
+    picks.sort(key=lambda pick: (pick[0], pick[1][0]))
+    picks.sort(key=lambda pick: model_version(pick[1][3][1]), reverse=True)
+    _, name, tier, first = picks[0][1]
+    return name, {
+        **tier,
+        "label": f"{family} family",
+        "window": first[2],
+        "models": [pick[1][3] for pick in picks],
+    }
+
+
+def stand_in_tier(name: str, data: dict, tiers: dict, access) -> tuple:
+    """(tier name, tier to walk, slot passed over or None) for a stand-in name.
+
+    `name` carries no "[1m]". `tiers` are those the request may use and
+    `access` the owner's (curation() in the proxy), all from one reading of the
+    settings. A family name walks that family's models only, newest first. A
+    slot name walks its tier with the named slot first. A slot holding GLM is
+    passed over: GLM answers only when no other model of the tier can (issue
+    1717's rule), unless its family is named. Raises ValueError with the text
+    the proxy refuses with. Reads nothing and changes nothing it was given.
+    """
+    family = FAMILY_NAME.fullmatch(name)
+    if family:
+        return (*_family_tier(family[1], tiers, access), None)
+    slot = SLOT_NAME.fullmatch(name)
+    if not slot:
+        raise ValueError(
+            "not a stand-in name; use claude-gw-current-<family> or "
+            "claude-gw-t<tier>model<NN>"
+        )
+    for tier_name, listed in data["tiers"].items():
+        for key in listed["models_env"]:
+            if key.lower() != slot[1]:
+                continue
+            tier = tiers.get(tier_name)
+            if not tier:
+                raise ValueError(unavailable(tier_name, access))
+            named = next(entry for entry in tier["models"] if entry[0] == key)
+            models = {}
+            for entry in (named, *tier["models"]):
+                models.setdefault(entry[1], entry)
+            order = sorted(
+                models.values(), key=lambda entry: "glm" in model_family(entry[1])
+            )
+            passed = (key, named[1]) if order[0] != named else None
+            return tier_name, {**tier, "window": order[0][2], "models": order}, passed
+    spelled = slot[1].replace("t", "T", 1).replace("model", "Model")
+    raise ValueError(f"{spelled} is not a slot of any tier")
+
+
 def _settings_key(env=None, tenv=None) -> list:
     """What makes one session's shim different from another's.
 
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index bc270b33f..e649b7c13 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -4377,3 +4377,209 @@ def test_inflight_failures_do_not_multiply_an_existing_park(monkeypatch) -> None
     assert module["cooling_until"]("m1") == first == 1300
     now[0] = 1301
     assert failed("m1", immediate=True)[1] == 1901
+
+
+# --- stand-in names for agent files (issue 1716) ----------------------------
+
+
+def _stand_in_rules(tmp_path: Path, text: str = TIER_BLOCK, roles: str | None = None):
+    """(model data, every tier, access) read once, as the proxy does for an agent."""
+    tenv = models.read_defaults_file(_defaults(tmp_path, text))
+    data = models.load()[0]
+    every = models._all_tiers(data, tenv)
+    env = {}
+    if roles is not None:
+        env = {
+            "CODER_WORKSPACE_OWNER_NAME": "bruno",
+            "CODER_WORKSPACE_OWNER_ROLES": roles,
+        }
+    return data, every, models.user_access(every, tenv, env)
+
+
+def _held(text: str, slot: str, model: str) -> str:
+    """TIER_BLOCK-style settings with one slot holding another model."""
+    changed, count = re.subn(
+        rf"^export {slot}=.*$", f"export {slot}={model}", text, flags=re.M
+    )
+    assert count == 1, slot
+    return changed
+
+
+def _entries(tier: dict) -> list:
+    return [(slot, model) for slot, model, _ in tier["models"]]
+
+
+@pytest.mark.parametrize(
+    ("model", "family"),
+    [
+        ("claude-haiku-5-5", "claude-haiku"),
+        ("claude-sonnet-4-5-20250929", "claude-sonnet"),
+        ("anthropic/claude-haiku-5-5", "claude-haiku"),
+        ("us.anthropic.claude-haiku-5-5-v1:0", "claude-haiku"),
+        ("gpt-6.1-sol", "gpt-sol"),
+        ("gpt-6-luna", "gpt-luna"),
+        ("Qwen3.8-max", "qwen-max"),
+        ("qwen4-max", "qwen-max"),
+        ("muse-wonder-1.0", "muse-wonder"),
+        ("muse-wonder-full-1.0", "muse-wonder-full"),
+    ],
+)
+def test_model_family_is_the_name_without_its_version(model: str, family: str) -> None:
+    assert models.model_family(model) == family
+
+
+@pytest.mark.parametrize(
+    ("newer", "older"),
+    [
+        ("qwen4-max", "Qwen3.8-max"),
+        ("claude-haiku-6", "claude-haiku-5-5"),
+        ("kimi-k2.7", "kimi-k2-0905"),
+        ("qwen4-max", "qwen-max-2025-01-25"),
+        # A date only breaks a tie.
+        ("claude-sonnet-4-5-20250929", "claude-sonnet-4-5-20250101"),
+        ("claude-haiku-6", "claude-haiku-5-5-20260101"),
+    ],
+)
+def test_model_version_orders_newer_above_older(newer: str, older: str) -> None:
+    assert models.model_version(newer) > models.model_version(older)
+
+
+@pytest.mark.parametrize(
+    "spelling",
+    [
+        "us.anthropic.claude-haiku-5-5-v1:0",
+        "anthropic/claude-haiku-5-5",
+        "claude-haiku-5-5[1m]",
+    ],
+)
+def test_model_version_ignores_prefixes_and_endings(spelling: str) -> None:
+    assert models.model_version(spelling) == models.model_version("claude-haiku-5-5")
+
+
+def test_family_name_lists_that_family_newest_first(tmp_path: Path) -> None:
+    text = _held(TIER_BLOCK, "T2Model01", "claude-haiku-6")
+    text = _held(text, "T2Model05", "claude-haiku-4-0")
+    text = _held(text, "T3Model02", "claude-haiku-4-0")
+    data, every, access = _stand_in_rules(tmp_path, text)
+    name, tier, passed = models.stand_in_tier(
+        "claude-gw-current-claude-haiku", data, every, access
+    )
+    # claude-haiku-4-0 sits in two slots and is used at the better-ranked one.
+    assert _entries(tier) == [
+        ("T2Model01", "claude-haiku-6"),
+        ("T4Model02", "claude-haiku-5-5"),
+        ("T3Model02", "claude-haiku-4-0"),
+    ]
+    assert (name, passed) == ("tier2", None)
+    assert tier["window"] == 950000 and tier["label"] == "claude-haiku family"
+
+
+@pytest.mark.parametrize(
+    ("family", "slot"), [("qwen-max", "T3Model02"), ("gpt-sol", "T1bModel02")]
+)
+def test_family_name_uses_the_slot_of_the_exact_name(
+    tmp_path: Path, family: str, slot: str
+) -> None:
+    data, every, access = _stand_in_rules(tmp_path)
+    _, tier, _ = models.stand_in_tier(
+        f"claude-gw-current-{family}", data, every, access
+    )
+    model = tier["models"][0][1]
+    assert tier["models"][0][0] == slot == models.best_slot(every, model)[3][0]
+
+
+def test_family_name_looks_in_the_owners_tiers_first(tmp_path: Path) -> None:
+    data, every, access = _stand_in_rules(tmp_path, RULES_BLOCK, roles="member")
+    name, tier, _ = models.stand_in_tier(
+        "claude-gw-current-gpt-sol", data, every, access
+    )
+    assert (name, tier["models"][0][0]) == ("tier2", "T2Model06")
+
+
+def test_family_name_breaks_a_version_tie_by_owner_then_rank(tmp_path: Path) -> None:
+    text = _held(RULES_BLOCK, "T1aModel02", "anthropic/claude-haiku-5-5")
+    slots = {}
+    for roles in ("member", "owner"):
+        data, every, access = _stand_in_rules(tmp_path, text, roles=roles)
+        _, tier, _ = models.stand_in_tier(
+            "claude-gw-current-claude-haiku", data, every, access
+        )
+        slots[roles] = [slot for slot, _, _ in tier["models"]]
+    # A member's own tiers come first; with every tier, the better rank does.
+    assert slots == {
+        "member": ["T4Model02", "T1aModel02"],
+        "owner": ["T1aModel02", "T4Model02"],
+    }
+
+
+def test_family_name_gives_glm_when_glm_is_named(tmp_path: Path) -> None:
+    text = _held(TIER_BLOCK, "T3Model01", "glm-9.9")
+    data, every, access = _stand_in_rules(tmp_path, text)
+    _, tier, passed = models.stand_in_tier("claude-gw-current-glm", data, every, access)
+    assert tier["models"][0][1] == "glm-9.9" and passed is None
+    assert all(models.model_family(m) == "glm" for _, m, _ in tier["models"])
+
+
+def test_slot_name_walks_its_tier_with_the_named_slot_first(tmp_path: Path) -> None:
+    data, every, access = _stand_in_rules(tmp_path)
+    name, tier, passed = models.stand_in_tier(
+        "claude-gw-t4model02", data, every, access
+    )
+    assert (name, passed, tier["window"]) == ("tier4", None, 900000)
+    assert [slot for slot, _ in _entries(tier)] == [
+        "T4Model02",
+        "T4Model01",
+        "T4Model04",
+        "T4Model03",
+    ]
+
+
+def test_slot_name_passes_glm_over_and_tries_it_last(tmp_path: Path) -> None:
+    text = _held(TIER_BLOCK, "T4Model02", "glm-9.9")
+    text = _held(text, "T4Model04", "glm-9.9-flash")
+    data, every, access = _stand_in_rules(tmp_path, text)
+    _, tier, passed = models.stand_in_tier("claude-gw-t4model02", data, every, access)
+    assert passed == ("T4Model02", "glm-9.9")
+    assert [model for _, model in _entries(tier)] == [
+        "gpt-6-luna",
+        "grok-4.7",
+        "glm-9.9",
+        "glm-9.9-flash",
+    ]
+    assert tier["window"] == 850000
+    # A GLM entry elsewhere in the tier goes last too.
+    _, tier, passed = models.stand_in_tier("claude-gw-t4model03", data, every, access)
+    assert passed is None
+    assert [model for _, model in _entries(tier)] == [
+        "grok-4.7",
+        "gpt-6-luna",
+        "glm-9.9-flash",
+        "glm-9.9",
+    ]
+
+
+@pytest.mark.parametrize(
+    ("name", "reason"),
+    [
+        ("claude-gw-t9model77", "T9Model77 is not a slot of any tier"),
+        ("claude-gw-t2bmodel09", "T2bModel09 is not a slot of any tier"),
+        ("claude-gw-t1amodel01", "tier1a is not available to bruno"),
+        ("claude-gw-current-claude-fable", "no slot holds a claude-fable model"),
+        ("claude-gw-t4model2", "not a stand-in name; use claude-gw-current-"),
+    ],
+)
+def test_stand_in_name_that_cannot_be_resolved_raises(
+    tmp_path: Path, name: str, reason: str
+) -> None:
+    data, every, access = _stand_in_rules(tmp_path, RULES_BLOCK, roles="member")
+    mine = {k: v for k, v in every.items() if k in access["allowed"]}
+    with pytest.raises(ValueError, match=re.escape(reason)):
+        models.stand_in_tier(name, data, mine, access)
+
+
+def test_stand_in_tier_changes_nothing_it_is_given(tmp_path: Path) -> None:
+    data, every, access = _stand_in_rules(tmp_path, RULES_BLOCK, roles="member")
+    before = json.dumps([data, every, access], sort_keys=True)
+    for name in ("claude-gw-current-qwen-max", "claude-gw-t3model01"):
+        models.stand_in_tier(name, data, every, access)
+    assert json.dumps([data, every, access], sort_keys=True) == before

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
