7edcc8f9c2dd29deed82e3117c6399f7998076cb
Review one task for spec compliance.

Task brief: ## Task 4: Route stand-in names in the proxy

Depends on: Task 3

In `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, follow `./source.md` section 4: `_post` (line 677) reads the agent header first and does not look up an exact stand-in form; a new `_forward_stand_in`, called outside the parse guard, calls `curation` (line 218, which now also returns the model data it loaded) once, refuses with `tier routing is off` when tier mode is off, else with the recorded settings problem when there is one, then calls `stand_in_tier`, then `_forward_tier` (line 841) with the tier it built. `named_fallback` (line 443) calls `best_slot`. A `ValueError` from the resolver is answered with HTTP 400 `ccsession <name>: <reason>`. Log a passed-over GLM slot as in section 6. Add tests to `tests/unit/test_ccsession_tiers.py` using the `shim` fixture (line 992), `_ask` (line 1034), the `AGENT` header (line 3669) and `TIER_BLOCK` (line 40).

Acceptance criteria:
- T4.AC1: `claude-gw-current-claude-haiku`, with and without `[1m]`, reaches the stand-in server as `claude-haiku-5-5`; with a made-up `claude-haiku-6` in another slot it reaches it as that; the slot logged is the one the exact name would use, for an agent and for a role-limited person.
- T4.AC2: A made-up `claude-haiku-4-0` answers when the newer model is out of use; with no older version, after a 429 usage limit the reply is 429 saying all claude-haiku family models are out of usage, and no other family is tried.
- T4.AC3: With `TIER_BLOCK`, `claude-gw-current-qwen-max` is logged as `T3Model02`, and `claude-gw-current-gpt-sol` from an agent of a member-role person (`RULES_BLOCK`) as `T2Model06`; an older version held in two slots is used at the slot its exact name would use.
- T4.AC4: A bare slot reaches the server as the model the slot holds; changing the slot, also to another family, changes the next request without a restart.
- T4.AC5: With `TIER_BLOCK`, `claude-gw-t4model02` with Haiku out of use goes to `muse-ember-1.1` (Luna's window is smaller) and never to Grok; with Luna's window raised to 900000 it goes to Luna.
- T4.AC6: With a made-up `glm-9.9` in `T4Model02`, `claude-gw-t4model02` is answered by Luna and the log says the slot was passed over; the made-up GLM model answers once Luna and Ember are out of use; a made-up `glm-9.9-flash` elsewhere in the tier is tried last.
- T4.AC7: An in-process test whose settings reader returns changed slots after its first reading shows that the model and its backup both follow the first reading.
- T4.AC8: An agent request sees every tier for both forms; a person's own request sees only the owner's tiers.
- T4.AC9: A stand-in request writes no `REQUEST alias=` line and fetches no model list.
- T4.AC10: The other users of `curation` (`transform_models`, `pretty`, `named_fallback`, `_forward_tier`, `_handle_health`) and exact-name routing work as before: existing tests pass unedited, and `make verify-sync` passes after `make sync-dev`.
Global constraints: ## Constraints

- The build runs in this checkout at once. No file below is edited until Task 2's evidence file says `gate: met`. Issue 1402 takes integration before its new lock and not again until its study has ended. The change may merge, but it is not installed on this machine (`superclaude install`) before the last stage of that study, because the study runs the real command through the installed proxy.
- Only these five files change: `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md`. A need for any other file stops the task and is reported.
- Issue 1717 edits two of the same files (`tests/unit/test_ccsession_tiers.py`, `docs/reference/model-aliases.md`), so whichever merges second is checked again. Issue 1402 also edits `tests/skills/test_model_alias_policy.py`.
- Not built here: the agent file and code of issue 1402, the launcher README, any Coder repository change, renumbering Tier 4, stand-in names in skills, commands, review panels or `ccsession --model`, and a "latest" list.
- Requests that use an exact model name or a tier name keep their routing, errors and log lines unchanged.
- Tests use the stand-in model server and made-up slot values. No test calls a real model. No test uses GLM 5.4.
- Edit under `src/`, then run `make sync-dev`. Never stage a path under `.claude/`.
- The choices in `./source.md` section 10 are not the owner's decisions; do not describe them as such in code, docs or notes.
Start sha: 7edcc8f9c2dd29deed82e3117c6399f7998076cb
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t4-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t4-test.log
new file mode 100644
index 000000000..b0b854540
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t4-test.log
@@ -0,0 +1,10 @@
+$ uv run pytest tests/unit/test_ccsession_tiers.py -q
+287 passed, 1 warning in 212.68s (0:03:32)
+$ make sync-dev
+exit code 0
+$ make verify-sync
+✅ All components in sync.
+$ uv run ruff check src/superclaude/skills tests/unit
+All checks passed!
+$ uv run ruff format --check src/superclaude/skills tests/unit
+339 files already formatted
diff --git a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
index 7e16b8f04..4c29b5bf7 100755
--- a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
+++ b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
@@ -249,6 +249,7 @@ def curation(agent=False):
         "tiers": every if agent else tiers,
         "tier_problem": problem,
         "access": access,
+        "data": data,
     }
 
 
@@ -448,16 +449,9 @@ def named_fallback(model, agent=False):
     so a model the owner can use keeps its in-role failover list.
     """
     for wide in (False, True)[: 1 + bool(agent)]:
-        candidates = []
-        for name, tier in curation(wide)["tiers"].items():
-            number = re.fullmatch(r"tier(\d+)([a-z]?)", name)
-            for position, entry in enumerate(tier["models"]):
-                if entry[1] == model:
-                    candidates.append(
-                        ((position, int(number[1]), number[2]), name, tier, entry)
-                    )
-        if candidates:
-            _, name, tier, first = min(candidates, key=lambda item: item[0])
+        found = model_data.best_slot(curation(wide)["tiers"], model)
+        if found:
+            _, name, tier, first = found
             entries = [first]
             for entry in tier["models"]:
                 if entry[1] not in {m for _, m, _ in entries}:
@@ -679,7 +673,13 @@ class Handler(http.server.BaseHTTPRequestHandler):
         body = self.rfile.read(length) if length else b""
         # un-alias the model field on the way out
         tier_name = ""
+        stand_in = ""
         obj = None
+        # Claude Code sets this header on every request an agent makes (observed
+        # 2026-12-01, .dev/research/932-agent-origin-20261201/) and on no other.
+        # A header is not authentication: a person could send it, which gives
+        # no tier an agent file naming that tier does not already give.
+        agent = bool((self.headers.get("x-claude-code-agent-id") or "").strip())
         if body:
             try:
                 obj = json.loads(body)
@@ -693,6 +693,11 @@ class Handler(http.server.BaseHTTPRequestHandler):
                 )
                 if re.fullmatch(r"[0-9]{1,2}[a-z]?", tier):  # tier2, tier1a
                     tier_name = f"tier{tier}"
+                elif isinstance(m, str) and (
+                    model_data.FAMILY_NAME.fullmatch(m)
+                    or model_data.SLOT_NAME.fullmatch(m)
+                ):
+                    stand_in = m  # never looked up as a server model name
                 elif isinstance(m, str) and m.startswith("claude-gw-"):
                     with _lock:
                         known = m in alias_to_real
@@ -708,11 +713,9 @@ class Handler(http.server.BaseHTTPRequestHandler):
                         audit("WARN unknown alias (not in upstream /v1/models)")
             except (ValueError, TypeError):
                 tier_name = ""
-        # Claude Code sets this header on every request an agent makes (observed
-        # 2026-12-01, .dev/research/932-agent-origin-20261201/) and on no other.
-        # A header is not authentication: a person could send it, which gives
-        # no tier an agent file naming that tier does not already give.
-        agent = bool((self.headers.get("x-claude-code-agent-id") or "").strip())
+        # Outside the parse guard too: a stand-in name is never sent on.
+        if stand_in:
+            return self._forward_stand_in(stand_in, obj, agent)
         if tier_name:
             # Outside the parse guard: an error while routing must never send
             # the request on again under its alias name.
@@ -724,6 +727,32 @@ class Handler(http.server.BaseHTTPRequestHandler):
                 return self._forward_tier(name, obj, tier=tier, agent=agent)
         return self._proxy(body=body)
 
+    def _forward_stand_in(self, name, obj, agent):
+        """A family or slot name, resolved from one reading of the settings."""
+        rules = curation(agent)
+        try:
+            # An empty tier list must not reach the lookup: it would name the
+            # wrong problem.
+            if not rules["tier_mode"]:
+                raise ValueError("tier routing is off")
+            if rules["tier_problem"]:
+                raise ValueError(rules["tier_problem"])
+            tier_name, tier, passed = model_data.stand_in_tier(
+                name, rules["data"], rules["tiers"], rules["access"]
+            )
+        except ValueError as exc:
+            return self._send_error_json(
+                400, "invalid_request_error", f"ccsession {name}: {exc}"
+            )
+        if passed:
+            agent_id = self.headers.get("x-claude-code-agent-id") or ""
+            agent_id = re.sub(r"[^A-Za-z0-9_-]", "", agent_id)[:64] or "-"
+            audit(
+                f"TIER {tier_name}: asked={name} agent={agent_id} {passed[0]} {passed[1]} "
+                "passed over (GLM runs only when no other model can)"
+            )
+        return self._forward_tier(tier_name, obj, tier=tier, agent=agent)
+
     def _refresh_models(self):
         """Rebuild alias map from upstream using this request's auth header."""
         try:
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index e649b7c13..efd7e4524 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -4583,3 +4583,161 @@ def test_stand_in_tier_changes_nothing_it_is_given(tmp_path: Path) -> None:
     for name in ("claude-gw-current-qwen-max", "claude-gw-t3model01"):
         models.stand_in_tier(name, data, every, access)
     assert json.dumps([data, every, access], sort_keys=True) == before
+
+
+def _sent(gateway: StandInGateway, base: str, name: str, **kwargs) -> str:
+    """Ask for a stand-in name and return the model the server received."""
+    before = len(gateway.calls)
+    status, body = _ask(base, name, **kwargs)
+    assert status == 200, body
+    assert len(gateway.calls) > before
+    return gateway.models_called()[-1]
+
+
+@pytest.mark.parametrize("suffix", ["", "[1m]"])
+def test_shim_serves_a_family_name_with_its_newest_model(shim, suffix: str) -> None:
+    gateway, start, log = shim
+    base = start()
+    name = "claude-gw-current-claude-haiku" + suffix
+    assert _sent(gateway, base, name) == "claude-haiku-5-5"
+    text = log.read_text()
+    assert "TIER tier4: T4Model02 -> claude-haiku-5-5; answered" in text
+    # No server model list is fetched and no alias line is written.
+    assert "REQUEST alias=" not in text and "map refreshed" not in text
+    _defaults(log.parent, _held(TIER_BLOCK, "T2Model01", "claude-haiku-6"))
+    assert _sent(gateway, base, name) == "claude-haiku-6"
+
+
+@pytest.mark.parametrize(
+    ("family", "headers", "slot"),
+    [
+        ("qwen-max", None, "T3Model02"),
+        ("gpt-sol", AGENT, "T2Model06"),
+    ],
+)
+def test_shim_family_name_uses_the_slot_of_the_exact_name(
+    shim, family: str, headers: dict | None, slot: str
+) -> None:
+    gateway, start, log = shim
+    base = start(RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno")
+    model = _sent(gateway, base, f"claude-gw-current-{family}", headers=headers)
+    assert f"{slot} -> {model}; answered" in log.read_text()
+
+
+def test_shim_family_backups_are_older_versions_only(shim) -> None:
+    gateway, start, _ = shim
+    gateway.script["claude-haiku-5-5"] = [COOLING]
+    base = start(_held(TIER_BLOCK, "T2Model05", "claude-haiku-4-0"))
+    name = "claude-gw-current-claude-haiku"
+    assert _sent(gateway, base, name) == "claude-haiku-4-0"
+
+
+def test_shim_family_name_never_falls_to_another_family(shim) -> None:
+    gateway, start, _ = shim
+    gateway.script["claude-haiku-5-5"] = [COOLING]
+    base = start()
+    status, body = _ask(base, "claude-gw-current-claude-haiku")
+    assert status == 429
+    assert b"all claude-haiku family models are out of usage" in body
+    assert gateway.models_called() == ["claude-haiku-5-5"]
+
+
+def test_shim_slot_name_follows_the_slot(shim) -> None:
+    gateway, start, log = shim
+    base = start()
+    assert _sent(gateway, base, "claude-gw-t3model02") == "Qwen3.8-max"
+    _defaults(log.parent, _held(TIER_BLOCK, "T3Model02", "kimi-k3"))
+    assert _sent(gateway, base, "claude-gw-t3model02[1m]") == "kimi-k3"
+
+
+@pytest.mark.parametrize(
+    ("luna_window", "backup"), [(850000, "muse-ember-1.1"), (900000, "gpt-6-luna")]
+)
+def test_shim_slot_backups_follow_the_tier_list_and_window(
+    shim, luna_window: int, backup: str
+) -> None:
+    gateway, start, _ = shim
+    gateway.script["claude-haiku-5-5"] = [COOLING]
+    base = start(_held(TIER_BLOCK, "T4Model01_WINDOW", str(luna_window)))
+    assert _sent(gateway, base, "claude-gw-t4model02") == backup
+    assert gateway.models_called() == ["claude-haiku-5-5", backup]
+
+
+def test_shim_slot_holding_glm_is_passed_over(shim) -> None:
+    gateway, start, log = shim
+    base = start(_held(TIER_BLOCK, "T4Model02", "glm-9.9"))
+    assert _sent(gateway, base, "claude-gw-t4model02") == "gpt-6-luna"
+    assert (
+        "TIER tier4: asked=claude-gw-t4model02 agent=- T4Model02 glm-9.9 passed over"
+        in log.read_text()
+    )
+    # GLM answers once Luna and Ember are out of use.
+    gateway.script["gpt-6-luna"] = [COOLING]
+    gateway.script["muse-ember-1.1"] = [COOLING]
+    assert _sent(gateway, base, "claude-gw-t4model02") == "glm-9.9"
+
+
+def test_shim_slot_name_tries_glm_elsewhere_in_the_tier_last(shim) -> None:
+    gateway, start, _ = shim
+    text = _held(TIER_BLOCK, "T4Model04", "glm-9.9-flash")
+    gateway.script["claude-haiku-5-5"] = [COOLING]
+    base = start(_held(text, "T4Model01_WINDOW", "900000"))
+    assert _sent(gateway, base, "claude-gw-t4model02") == "gpt-6-luna"
+    assert "glm-9.9-flash" not in gateway.models_called()
+    # It is still tried once nothing else can answer.
+    gateway.script["gpt-6-luna"] = [COOLING]
+    assert _sent(gateway, base, "claude-gw-t4model02") == "glm-9.9-flash"
+
+
+@pytest.mark.parametrize(
+    "name", ["claude-gw-t1amodel01", "claude-gw-current-claude-opus"]
+)
+def test_shim_stand_in_names_keep_the_role_limit_for_a_person(shim, name: str) -> None:
+    gateway, start, _ = shim
+    base = start(RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno")
+    status, _ = _ask(base, name)
+    assert status == 400 and gateway.calls == []
+    assert _sent(gateway, base, name, headers=AGENT) == "claude-opus-5-6"
+
+
+def test_stand_in_request_follows_one_settings_reading(tmp_path, monkeypatch) -> None:
+    path = _defaults(tmp_path)
+    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(path))
+    module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
+    state = module["curation"].__globals__
+    read = state["curation"]
+    readings = []
+
+    def changing(agent=False):
+        # Every reading after the first sees other models in Tier 4.
+        if readings:
+            later = _held(TIER_BLOCK, "T4Model02", "kimi-k3")
+            path.write_text(_held(later, "T4Model04", "kimi-k2"))
+        readings.append(agent)
+        return read(agent)
+
+    monkeypatch.setitem(state, "curation", changing)
+    cooling = COOLING[1]
+
+    class Reply:
+        def __init__(self, status, raw):
+            self.status, self.headers, self.raw = status, {}, raw
+
+        def read(self):
+            return self.raw
+
+    sent = []
+
+    def open_upstream(body, wait=None, identity=True):
+        sent.append(json.loads(body)["model"])
+        reply = Reply(429, cooling) if len(sent) == 1 else Reply(200, b"")
+        conn = type("Conn", (), {"close": lambda self: None})()
+        return "reply", conn, reply
+
+    handler = module["Handler"].__new__(module["Handler"])
+    handler.headers = {}
+    handler._open_upstream = open_upstream
+    handler._stream = lambda *args: None
+    handler._redact_credentials = lambda text: text
+    handler._forward_stand_in("claude-gw-t4model02", {"model": "x"}, False)
+    assert sent == ["claude-haiku-5-5", "muse-ember-1.1"]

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
