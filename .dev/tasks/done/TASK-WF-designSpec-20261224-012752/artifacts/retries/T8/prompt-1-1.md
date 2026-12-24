12454eb88d2fc2e68d57a203b61efe3e73744242
Review one task for spec compliance.

Task brief: ## Task 8: Allow stand-in names in agent files by general rules

Depends on: Task 3

In `tests/skills/test_model_alias_policy.py`, extend `_gateway_id_allowed` (line 99) and `_effort_allowed` (line 145) as in `./source.md` section 8, using the new helpers through `_MODEL_HELPERS` (line 64), the packaged tiers in `_REVIEW_TIERS` (line 65), the data file's tiers and picker list, and `REFUSED_EFFORTS` (line 96). Add the digit-free name rule for agents whose `model:` is a stand-in, run over every file in `src/superclaude/agents/`. Do not add or remove any exception line for a particular agent.

Covers: REQ-1716005

Acceptance criteria:
- T8.AC1: The model-name test allows the chosen names by general rules built from the data files, with no list of literal model names.
- T8.AC2: `claude-gw-current-claude-haiku`, `claude-gw-current-gpt-astra` (a family only the picker lists) and `claude-gw-t3model02` pass, with and without `[1m]`; these fail: `claude-gw-current-gpt-image`, `claude-gw-current-nosuch`, `claude-gw-t9model77`, `claude-gw-t4model2`, `claude-gw-t4model02-claude-haiku`, `claude-gw-claude-haiku-5-5` and `claude-gw-anthropic-claude-haiku`.
- T8.AC3: A made-up `REFUSED_EFFORTS` entry keyed `claude-gw-grok-4.7` refusing `medium` makes `claude-gw-current-grok` with `medium`, or with no effort, fail where it passed before the entry.
- T8.AC4: An agent file that names a stand-in has no digit in its file name or `name:`; the rule is also shown by cases, since no such agent exists yet.
- T8.AC5: Skills, commands and pinned agents refuse both forms; `tests/skills/test_decide_v0_primitive.py`, which imports `_model_allowed`, still passes (`uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_decide_v0_primitive.py`).
Global constraints: ## Constraints

- The build runs in this checkout at once. No file below is edited until Task 2's evidence file says `gate: met`. Issue 1402 takes integration before its new lock and not again until its study has ended. The change may merge, but it is not installed on this machine (`superclaude install`) before the last stage of that study, because the study runs the real command through the installed proxy.
- Only these five files change: `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md`. A need for any other file stops the task and is reported.
- Issue 1717 edits two of the same files (`tests/unit/test_ccsession_tiers.py`, `docs/reference/model-aliases.md`), so whichever merges second is checked again. Issue 1402 also edits `tests/skills/test_model_alias_policy.py`.
- Not built here: the agent file and code of issue 1402, the launcher README, any Coder repository change, renumbering Tier 4, stand-in names in skills, commands, review panels or `ccsession --model`, and a "latest" list.
- Requests that use an exact model name or a tier name keep their routing, errors and log lines unchanged.
- Tests use the stand-in model server and made-up slot values. No test calls a real model. No test uses GLM 5.4.
- Edit under `src/`, then run `make sync-dev`. Never stage a path under `.claude/`.
- The choices in `./source.md` section 10 are not the owner's decisions; do not describe them as such in code, docs or notes.
Start sha: 12454eb88d2fc2e68d57a203b61efe3e73744242
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t8-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t8-test.log
new file mode 100644
index 000000000..09454a2c1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t8-test.log
@@ -0,0 +1,6 @@
+$ uv run pytest tests/skills/test_model_alias_policy.py tests/skills/test_decide_v0_primitive.py -q
+241 passed, 1 warning in 13.10s
+$ uv run ruff check tests/skills
+All checks passed!
+$ uv run ruff format --check tests/skills
+182 files already formatted
diff --git a/tests/skills/test_model_alias_policy.py b/tests/skills/test_model_alias_policy.py
index 2e58e042a..c914ca258 100644
--- a/tests/skills/test_model_alias_policy.py
+++ b/tests/skills/test_model_alias_policy.py
@@ -68,12 +68,10 @@ _REVIEW_TIERS = json.loads(
 _TIER_DATA = [
     row for row in _REVIEW_TIERS.values() if row["alias"].startswith("claude-gw-tier")
 ]
-TIER_IDS = {
-    f"claude-gw-{tier}"
-    for tier in json.loads(
-        (SRC / "skills/ccsession-tag/ccsession-models.json").read_text(encoding="utf-8")
-    )["tiers"]
-}
+_DATA = json.loads(
+    (SRC / "skills/ccsession-tag/ccsession-models.json").read_text(encoding="utf-8")
+)
+TIER_IDS = {f"claude-gw-{tier}" for tier in _DATA["tiers"]}
 NAMED_IDS = set(
     _MODEL_HELPERS["assign_aliases"](
         model for row in _TIER_DATA for model in row["models"]
@@ -96,8 +94,33 @@ IMAGE_MODEL_ID = re.compile(r"claude-gw-(?:.*-)?image(?:-.*)?")
 REFUSED_EFFORTS = {"claude-gw-glm-5.4": {"medium"}}
 
 
+# Stand-in names (issue 1716): the newest model of a family, or whatever a slot
+# holds. Both rules come from the data files, never from a list of names.
+_FAMILY_NAME = _MODEL_HELPERS["FAMILY_NAME"]
+_SLOT_NAME = _MODEL_HELPERS["SLOT_NAME"]
+_model_family = _MODEL_HELPERS["model_family"]
+STAND_IN_FAMILIES = {
+    _model_family(model) for row in _TIER_DATA for model in row["models"]
+} | {
+    _model_family(model)
+    for model in _DATA["picker"]["show"]
+    if not IMAGE_MODEL_ID.fullmatch(_MODEL_HELPERS["gateway_alias"](model))
+}
+LISTED_SLOTS = {
+    slot.lower() for tier in _DATA["tiers"].values() for slot in tier["models_env"]
+}
+
+
 def _gateway_id_allowed(bare: str) -> bool:
-    """True for a known tier id or the picker id of any non-image gateway model."""
+    """True for a known tier id, a stand-in name, or the picker id of any
+    non-image gateway model."""
+    if bare.startswith(("claude-gw-claude-", "claude-gw-anthropic-")):
+        return False  # the proxy gives Claude models no such name
+    if _MODEL_HELPERS["STAND_IN_LIKE"].match(bare):
+        if family := _FAMILY_NAME.fullmatch(bare):
+            return family[1] in STAND_IN_FAMILIES
+        slot = _SLOT_NAME.fullmatch(bare)
+        return slot is not None and slot[1] in LISTED_SLOTS
     if bare in TIER_IDS:
         return True
     if bare.startswith("claude-gw-tier"):
@@ -143,8 +166,24 @@ def _frontmatter_model(path: Path) -> str | None:
 
 
 def _effort_allowed(model: str, effort: str | None) -> bool:
-    refused = REFUSED_EFFORTS.get(model.removesuffix("[1m]"))
-    return refused is None or (effort is not None and effort not in refused)
+    bare = model.removesuffix("[1m]")
+    refused = set(REFUSED_EFFORTS.get(bare, ()))
+    # A family name may reach any model of the family, so all their limits apply.
+    # A bare slot gets no check: what it holds is the owner's to change.
+    if family := _FAMILY_NAME.fullmatch(bare):
+        for key, levels in REFUSED_EFFORTS.items():
+            if _model_family(key.removeprefix("claude-gw-")) == family[1]:
+                refused |= levels
+    return not refused or (effort is not None and effort not in refused)
+
+
+def _agent_name_allowed(model: str, stem: str, name: str | None) -> bool:
+    """An agent on a stand-in has no digit in its name: the model behind it
+    changes, so a version number there would go stale."""
+    bare = model.removesuffix("[1m]")
+    if not (_FAMILY_NAME.fullmatch(bare) or _SLOT_NAME.fullmatch(bare)):
+        return True
+    return re.search(r"[0-9]", f"{stem} {name or ''}") is None
 
 
 def _markdown_under(*dirs: str) -> list[Path]:
@@ -572,3 +611,89 @@ def test_named_id_authority_uses_curated_tiers_and_launcher_spelling() -> None:
         "a_b": "claude-gw-a-b",
         "a-b": "claude-gw-a-b-2",
     }
+
+
+# --- stand-in names (issue 1716) --------------------------------------------
+
+STAND_INS = ["claude-gw-current-claude-haiku", "claude-gw-t3model02"]
+
+
+@pytest.mark.parametrize("suffix", ["", "[1m]"])
+@pytest.mark.parametrize(
+    "model",
+    # claude-gw-current-gpt-astra: a family that only the picker lists.
+    [*STAND_INS, "claude-gw-current-gpt-astra"],
+)
+def test_agent_may_name_a_stand_in(model: str, suffix: str) -> None:
+    assert _model_allowed("src/superclaude/agents/example.md", model + suffix)
+
+
+@pytest.mark.parametrize("suffix", ["", "[1m]"])
+@pytest.mark.parametrize(
+    "model",
+    [
+        "claude-gw-current-gpt-image",  # image models are not chat models
+        "claude-gw-current-nosuch",
+        "claude-gw-t9model77",  # no tier lists this slot
+        "claude-gw-t4model2",
+        "claude-gw-t4model02-claude-haiku",
+        "claude-gw-claude-haiku-5-5",
+        "claude-gw-anthropic-claude-haiku",
+    ],
+)
+def test_agent_may_not_name_a_broken_stand_in(model: str, suffix: str) -> None:
+    assert not _model_allowed("src/superclaude/agents/example.md", model + suffix)
+
+
+@pytest.mark.parametrize(
+    "rel",
+    [
+        "src/superclaude/skills/example/SKILL.md",
+        "src/superclaude/commands/example.md",
+        *sorted(ISSUE_WORKER_PINS | OWNER_MODEL_PINS),
+    ],
+)
+@pytest.mark.parametrize("model", STAND_INS)
+def test_only_ordinary_agents_may_name_a_stand_in(rel: str, model: str) -> None:
+    assert not _model_allowed(rel, model)
+    assert not _model_allowed(rel, model + "[1m]")
+
+
+def test_a_family_name_takes_the_effort_limits_of_its_family(
+    monkeypatch: pytest.MonkeyPatch,
+) -> None:
+    name = "claude-gw-current-grok"
+    assert _effort_allowed(name, "medium") and _effort_allowed(name, None)
+    # A made-up entry, keyed like the real one.
+    monkeypatch.setitem(REFUSED_EFFORTS, "claude-gw-grok-4.7", {"medium"})
+    assert not _effort_allowed(name, "medium")
+    assert not _effort_allowed(name + "[1m]", None)
+    assert _effort_allowed(name, "low")
+    assert _effort_allowed("claude-gw-t3model02", None)
+
+
+def test_agents_on_a_stand_in_have_no_version_in_their_name() -> None:
+    bad = []
+    for path in sorted((SRC / "agents").glob("*.md")):
+        model = _frontmatter_model(path)
+        name = _frontmatter_value(path, "name")
+        if model is not None and not _agent_name_allowed(model, path.stem, name):
+            bad.append(f"{_rel(path)}: {model} on an agent named with a digit")
+    assert bad == []
+
+
+@pytest.mark.parametrize(
+    ("model", "stem", "name", "allowed"),
+    [
+        ("claude-gw-current-claude-haiku", "scout", "scout", True),
+        ("claude-gw-current-claude-haiku", "scout-55", "scout", False),
+        ("claude-gw-t3model02[1m]", "judge", "judge-t3", False),
+        ("claude-gw-t3model02", "judge", None, True),
+        # Other models keep their names, digits and all.
+        ("claude-gw-gpt-6.1-sol", "judge-t2", "judge-t2", True),
+    ],
+)
+def test_stand_in_agent_name_rule(
+    model: str, stem: str, name: str | None, allowed: bool
+) -> None:
+    assert _agent_name_allowed(model, stem, name) is allowed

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
