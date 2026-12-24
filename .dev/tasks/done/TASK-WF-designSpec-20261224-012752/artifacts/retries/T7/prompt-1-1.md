c28c0ea74d7e537ba22d15b554d3171362b82bd4
Review one task for spec compliance.

Task brief: ## Task 7: Give stand-in names their window and refuse them for --model

Depends on: Task 3

In `src/superclaude/skills/ccsession-tag/models.py`, follow `./source.md` section 7: `compact_settings` (line 681) adds entries for stand-in names over every defined tier, and `model_window` (line 720) refuses them. Both are called by `main` (line 907); the launcher uses them through `compact-settings` and `model-resolve` (`src/superclaude/skills/ccsession-tag/ccsession` lines 1547 and 1592, read only). Add tests to `tests/unit/test_ccsession_tiers.py`.

Acceptance criteria:
- T7.AC1: `compact-settings` output holds `claude-gw-<slot>` for every slot of every tier and `claude-gw-current-<family>` for every family a slot holds, also for an owner limited to Tier 2; each window is that of the first model the name would try for an agent, shown for a slot holding a made-up GLM model too.
- T7.AC2: The existing entries keep their keys and values; the existing window tests pass unedited, including the limited-owner case that asserts a tier absent from the settings.
- T7.AC3: `model-resolve` exits non-zero with `is a stand-in name, for agent files only` for both forms, with and without `[1m]`; for an owner with no tier limit, `claude-gw-t1-mini` (which only starts like one) resolves as before with the not-in-any-tier warning; tier names, real model names and picker ids resolve as before.
- T7.AC4: `uv run pytest tests/unit/test_ccsession_tiers.py` passes and `make verify-sync` passes after `make sync-dev`.
- T7.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession:1547
Global constraints: ## Constraints

- The build runs in this checkout at once. No file below is edited until Task 2's evidence file says `gate: met`. Issue 1402 takes integration before its new lock and not again until its study has ended. The change may merge, but it is not installed on this machine (`superclaude install`) before the last stage of that study, because the study runs the real command through the installed proxy.
- Only these five files change: `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md`. A need for any other file stops the task and is reported.
- Issue 1717 edits two of the same files (`tests/unit/test_ccsession_tiers.py`, `docs/reference/model-aliases.md`), so whichever merges second is checked again. Issue 1402 also edits `tests/skills/test_model_alias_policy.py`.
- Not built here: the agent file and code of issue 1402, the launcher README, any Coder repository change, renumbering Tier 4, stand-in names in skills, commands, review panels or `ccsession --model`, and a "latest" list.
- Requests that use an exact model name or a tier name keep their routing, errors and log lines unchanged.
- Tests use the stand-in model server and made-up slot values. No test calls a real model. No test uses GLM 5.4.
- Edit under `src/`, then run `make sync-dev`. Never stage a path under `.claude/`.
- The choices in `./source.md` section 10 are not the owner's decisions; do not describe them as such in code, docs or notes.
Start sha: c28c0ea74d7e537ba22d15b554d3171362b82bd4
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t7-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t7-test.log
new file mode 100644
index 000000000..39b45f099
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t7-test.log
@@ -0,0 +1,10 @@
+$ uv run pytest tests/unit/test_ccsession_tiers.py -q
+318 passed, 1 warning in 258.79s (0:04:18)
+$ make sync-dev
+exit code 0
+$ make verify-sync
+✅ All components in sync.
+$ uv run ruff check src/superclaude/skills tests/unit
+All checks passed!
+$ uv run ruff format --check src/superclaude/skills tests/unit
+339 files already formatted
diff --git a/src/superclaude/skills/ccsession-tag/models.py b/src/superclaude/skills/ccsession-tag/models.py
index 49ffcc229..96ab4d62e 100644
--- a/src/superclaude/skills/ccsession-tag/models.py
+++ b/src/superclaude/skills/ccsession-tag/models.py
@@ -685,14 +685,17 @@ def compact_settings(data=None, tenv=None, extra=None) -> dict:
     CURRENT model, so a /model switch to another tier takes that tier's
     window without a restart (a CLAUDE_CODE_AUTO_COMPACT_WINDOW env value
     would pin one window for the whole session). Keys: the tier ids, and each
-    tier model by its own id and by the claude-gw- id the picker shows.
+    tier model by its own id and by the claude-gw- id the picker shows. Also
+    every stand-in name, over every defined tier: an agent may name any.
     `extra` (model id, window) adds a model launched by name that no tier has.
     """
     per_model = {}
     if extra:
         model, window = extra
         per_model[re.sub(r"\[1m\]$", "", model)] = window
-    tiers = resolve_tiers(data, tenv)
+    data = load()[0] if data is None else data
+    every, access = tier_access(data, tenv)
+    tiers = {k: v for k, v in every.items() if k in access["allowed"]}
     for name, tier in tiers.items():
         per_model[f"claude-gw-{name}"] = tier["window"]
         for _, model, window in tier["models"]:
@@ -709,6 +712,14 @@ def compact_settings(data=None, tenv=None, extra=None) -> dict:
         short = canonical_claude_name(model)
         if short and short != model:
             per_model[short] = min(window, per_model.get(short, window))
+    # Stand-in names take the window of the model an agent's request tries first.
+    held = [entry for tier in every.values() for entry in tier["models"]]
+    names = [f"claude-gw-{slot.lower()}" for slot, _, _ in held]
+    names += [f"claude-gw-current-{model_family(model)}" for _, model, _ in held]
+    for name in dict.fromkeys(names):
+        # A model id with no letters has no family name.
+        if SLOT_NAME.fullmatch(name) or FAMILY_NAME.fullmatch(name):
+            per_model[name] = stand_in_tier(name, data, every, access)[1]["window"]
     return {
         "modelSettings": {
             key: {"autoCompactWindow": max(100000, min(window, 1000000))}
@@ -723,6 +734,10 @@ def model_window(model: str, data=None, tenv=None) -> tuple:
     tenv = tier_env() if tenv is None else tenv
     # Accept the "[1m]" form users copy from the picker or the Mac profiles.
     model = model[: -len("[1m]")] if model.endswith("[1m]") else model
+    # Only the two exact forms: a name that merely starts like one may be a
+    # real server model, and the proxy refuses a mistyped one.
+    if FAMILY_NAME.fullmatch(model) or SLOT_NAME.fullmatch(model):
+        raise ValueError(f"{model} is a stand-in name, for agent files only")
     tier = re.fullmatch(r"claude-gw-(tier[0-9]{1,2}[a-z]?)", model)
     if tier:
         name = tier.group(1)
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index fb2b75cf7..962975bf3 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -4945,3 +4945,65 @@ def test_allowed_files_eval_pattern_matches_a_stand_in_answered_line(shim) -> No
     _sent(gateway, base, "claude-gw-current-claude-haiku", headers=AGENT)
     found = pattern.findall(log.read_text())
     assert found == [("tier4", "T4Model02", "claude-haiku-5-5")]
+
+
+def test_compact_settings_gives_every_stand_in_name_a_window(
+    tmp_path: Path, monkeypatch
+) -> None:
+    text = _held(TIER_BLOCK, "T4Model02", "glm-9.9")
+    # A model id with no letters has no family name; it must not stop a launch.
+    text = _held(text, "T1aModel02", "123")
+    text += 'export CCSESSION_TIER_RULES="*=tier2:tier2"\n'
+    monkeypatch.setenv("CODER_WORKSPACE_OWNER_NAME", "bruno")
+    tenv = models.read_defaults_file(_defaults(tmp_path, text))
+    data = models.load()[0]
+    keys = models.compact_settings(data, tenv)["modelSettings"]
+    windows = {key: value["autoCompactWindow"] for key, value in keys.items()}
+    every = models._all_tiers(data, tenv)
+    access = models.user_access(every, tenv)
+    assert access["allowed"] == ["tier2"]
+    names = set()
+    for tier in every.values():
+        for slot, model, _ in tier["models"]:
+            names.add(f"claude-gw-{slot.lower()}")
+            if family := models.model_family(model):
+                names.add(f"claude-gw-current-{family}")
+    assert names <= set(windows)
+    assert "claude-gw-current-" not in windows
+    for name in names:
+        _, tier, _ = models.stand_in_tier(name, data, every, access)
+        assert windows[name] == tier["window"], name
+    # The GLM slot is passed over: its name takes the window of Luna.
+    assert windows["claude-gw-t4model02"] == 850000
+    assert windows["claude-gw-current-glm"] == 900000
+
+
+def test_compact_settings_holds_the_family_name_for_haiku(tmp_path: Path) -> None:
+    tenv = models.read_defaults_file(_defaults(tmp_path))
+    keys = models.compact_settings(models.load()[0], tenv)["modelSettings"]
+    for name in ("claude-gw-current-claude-haiku", "claude-gw-t4model02"):
+        assert keys[name] == {"autoCompactWindow": 900000}
+
+
+@pytest.mark.parametrize("suffix", ["", "[1m]"])
+@pytest.mark.parametrize(
+    "name", ["claude-gw-current-claude-haiku", "claude-gw-t3model02"]
+)
+def test_model_resolve_refuses_a_stand_in_name(
+    tmp_path: Path, monkeypatch, capsys, name: str, suffix: str
+) -> None:
+    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
+    assert models.main(["models.py", "model-resolve", name + suffix]) == 3
+    captured = capsys.readouterr()
+    assert captured.out == ""
+    assert f"{name} is a stand-in name, for agent files only" in captured.err
+
+
+def test_model_resolve_keeps_a_name_that_only_looks_like_a_stand_in(
+    tmp_path: Path, monkeypatch, capsys
+) -> None:
+    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
+    assert models.main(["models.py", "model-resolve", "claude-gw-t1-mini"]) == 0
+    captured = capsys.readouterr()
+    assert "PROFILE_MODEL=claude-gw-t1-mini\n" in captured.out
+    assert "not in any tier" in captured.err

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
