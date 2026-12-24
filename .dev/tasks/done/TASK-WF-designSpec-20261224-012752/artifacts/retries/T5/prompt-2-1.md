3bdd52c763fdfb0268c9d4b337b6b1277312a976
Review one task for spec compliance.

Task brief: ## Task 5: Refuse what cannot be resolved

Depends on: Task 4

In `local-gateway-alias-proxy.py`, follow `./source.md` section 5: a name that only starts like a stand-in is looked up as today and, when the server has no such model, goes to `_forward_stand_in` and is refused; every refusal writes one `STAND-IN refused` line. Add tests to `tests/unit/test_ccsession_tiers.py`.

Acceptance criteria:
- T5.AC1: Each row of the section 5 table returns HTTP 400, type `invalid_request_error`, with `ccsession <name>: <reason>` and sends no model request (no POST reaches the stand-in server); a mistyped name may fetch the model list.
- T5.AC2: The cases include `claude-gw-t4model2`, `claude-gw-t4-model02`, `claude-gw-t4model02-claude-haiku`, `claude-gw-current-claude-haiku-5`, `claude-gw-current-Claude`, `claude-gw-t9model77`, `claude-gw-current-nosuch`, a slot outside a role-limited person's tiers, tiers off, a broken role rule, and an unset slot in another tier.
- T5.AC3: Each refusal writes exactly one `STAND-IN refused asked=<name> agent=<id>: <reason>` line; the name in it keeps only letters, digits and `._-[]` and is at most 128 characters, shown with a name holding spaces or control characters and with an over-long name.
- T5.AC4: A server model whose name only starts like a stand-in, such as `t1-mini` in the model list, is still forwarded as today.
- T5.AC5: Existing tests pass unedited, and `make verify-sync` passes after `make sync-dev`.
Global constraints: ## Constraints

- The build runs in this checkout at once. No file below is edited until Task 2's evidence file says `gate: met`. Issue 1402 takes integration before its new lock and not again until its study has ended. The change may merge, but it is not installed on this machine (`superclaude install`) before the last stage of that study, because the study runs the real command through the installed proxy.
- Only these five files change: `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md`. A need for any other file stops the task and is reported.
- Issue 1717 edits two of the same files (`tests/unit/test_ccsession_tiers.py`, `docs/reference/model-aliases.md`), so whichever merges second is checked again. Issue 1402 also edits `tests/skills/test_model_alias_policy.py`.
- Not built here: the agent file and code of issue 1402, the launcher README, any Coder repository change, renumbering Tier 4, stand-in names in skills, commands, review panels or `ccsession --model`, and a "latest" list.
- Requests that use an exact model name or a tier name keep their routing, errors and log lines unchanged.
- Tests use the stand-in model server and made-up slot values. No test calls a real model. No test uses GLM 5.4.
- Edit under `src/`, then run `make sync-dev`. Never stage a path under `.claude/`.
- The choices in `./source.md` section 10 are not the owner's decisions; do not describe them as such in code, docs or notes.
Start sha: 3bdd52c763fdfb0268c9d4b337b6b1277312a976
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t5-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t5-test.log
new file mode 100644
index 000000000..09b080eb8
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t5-test.log
@@ -0,0 +1,10 @@
+$ uv run pytest tests/unit/test_ccsession_tiers.py -q   (after the fix)
+302 passed, 1 warning in 222.83s (0:03:42)
+$ make sync-dev
+exit code 0
+$ make verify-sync
+✅ All components in sync.
+$ uv run ruff check src/superclaude/skills tests/unit
+All checks passed!
+$ uv run ruff format --check src/superclaude/skills tests/unit
+339 files already formatted
diff --git a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
index 4c29b5bf7..ca3910993 100755
--- a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
+++ b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
@@ -711,6 +711,8 @@ class Handler(http.server.BaseHTTPRequestHandler):
                         audit(f"REQUEST alias={m} -> real={real}")
                     else:
                         audit("WARN unknown alias (not in upstream /v1/models)")
+                        if model_data.STAND_IN_LIKE.match(m):
+                            stand_in = m  # mistyped: refused, not sent on
             except (ValueError, TypeError):
                 tier_name = ""
         # Outside the parse guard too: a stand-in name is never sent on.
@@ -730,6 +732,11 @@ class Handler(http.server.BaseHTTPRequestHandler):
     def _forward_stand_in(self, name, obj, agent):
         """A family or slot name, resolved from one reading of the settings."""
         rules = curation(agent)
+        # Request text goes into the log and the reply: safe characters only.
+        asked = re.sub(r"[^A-Za-z0-9._\[\]-]", "", name)[:128]
+        agent_id = self.headers.get("x-claude-code-agent-id") or ""
+        agent_id = re.sub(r"[^A-Za-z0-9_-]", "", agent_id)[:64] or "-"
+        tag = f"asked={asked} agent={agent_id}"
         try:
             # An empty tier list must not reach the lookup: it would name the
             # wrong problem.
@@ -741,14 +748,13 @@ class Handler(http.server.BaseHTTPRequestHandler):
                 name, rules["data"], rules["tiers"], rules["access"]
             )
         except ValueError as exc:
+            audit(f"STAND-IN refused {tag}: {exc}")
             return self._send_error_json(
-                400, "invalid_request_error", f"ccsession {name}: {exc}"
+                400, "invalid_request_error", f"ccsession {asked}: {exc}"
             )
         if passed:
-            agent_id = self.headers.get("x-claude-code-agent-id") or ""
-            agent_id = re.sub(r"[^A-Za-z0-9_-]", "", agent_id)[:64] or "-"
             audit(
-                f"TIER {tier_name}: asked={name} agent={agent_id} {passed[0]} {passed[1]} "
+                f"TIER {tier_name}: {tag} {passed[0]} {passed[1]} "
                 "passed over (GLM runs only when no other model can)"
             )
         return self._forward_tier(tier_name, obj, tier=tier, agent=agent)
diff --git a/src/superclaude/skills/ccsession-tag/models.py b/src/superclaude/skills/ccsession-tag/models.py
index a50634345..49ffcc229 100644
--- a/src/superclaude/skills/ccsession-tag/models.py
+++ b/src/superclaude/skills/ccsession-tag/models.py
@@ -811,7 +811,8 @@ def _family_tier(family: str, tiers: dict, access) -> tuple:
         mine = best_slot(owner, model)
         picks.append((mine is None, mine or best_slot(tiers, model)))
     if not picks:
-        raise ValueError(f"no slot holds a {family} model")
+        # The family is request text: cut it, as the name itself is cut.
+        raise ValueError(f"no slot holds a {family[:128]} model")
     # Two sorts, both stable: on an equal version the owner's own tiers come
     # first, then the better rank.
     picks.sort(key=lambda pick: (pick[0], pick[1][0]))
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index efd7e4524..be4656874 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -857,6 +857,7 @@ class StandInGateway:
     def __init__(self):
         self.script: dict[str, list] = {}
         self.calls: list[tuple[str, dict]] = []
+        self.listed = ["claude-opus-5-6", "gpt-6.1-sol", "grok-4.7", "kimi-k3"]
         gateway = self
 
         class Handler(http.server.BaseHTTPRequestHandler):
@@ -867,17 +868,7 @@ class StandInGateway:
 
             def do_GET(self):
                 body = json.dumps(
-                    {
-                        "data": [
-                            {"id": m}
-                            for m in (
-                                "claude-opus-5-6",
-                                "gpt-6.1-sol",
-                                "grok-4.7",
-                                "kimi-k3",
-                            )
-                        ]
-                    }
+                    {"data": [{"id": m} for m in gateway.listed]}
                 ).encode()
                 self.send_response(200)
                 self.send_header("Content-Type", "application/json")
@@ -4741,3 +4732,96 @@ def test_stand_in_request_follows_one_settings_reading(tmp_path, monkeypatch) ->
     handler._redact_credentials = lambda text: text
     handler._forward_stand_in("claude-gw-t4model02", {"model": "x"}, False)
     assert sent == ["claude-haiku-5-5", "muse-ember-1.1"]
+
+
+_NOT_A_NAME = "not a stand-in name; use claude-gw-current-<family> or claude-gw-t"
+_BROKEN_RULES = TIER_BLOCK + 'export CCSESSION_TIER_RULES="role:=tier2"\n'
+_UNSET = TIER_BLOCK.replace("export T2Model03='Qwen3.8-max'\n", "")
+
+
+@pytest.mark.parametrize(
+    ("name", "reason", "defaults", "extra"),
+    [
+        ("claude-gw-t4model2", _NOT_A_NAME, TIER_BLOCK, {}),
+        ("claude-gw-t4-model02", _NOT_A_NAME, TIER_BLOCK, {}),
+        ("claude-gw-t4model02-claude-haiku", _NOT_A_NAME, TIER_BLOCK, {}),
+        ("claude-gw-current-claude-haiku-5", _NOT_A_NAME, TIER_BLOCK, {}),
+        ("claude-gw-current-Claude", _NOT_A_NAME, TIER_BLOCK, {}),
+        ("claude-gw-t9model77", "T9Model77 is not a slot", TIER_BLOCK, {}),
+        ("claude-gw-current-nosuch", "no slot holds a nosuch model", TIER_BLOCK, {}),
+        (
+            "claude-gw-t1amodel01",
+            "tier1a is not available to bruno",
+            RULES_BLOCK,
+            {"CODER_WORKSPACE_OWNER_NAME": "bruno"},
+        ),
+        (
+            "claude-gw-t3model02",
+            "tier routing is off",
+            TIER_BLOCK,
+            {"CCSESSION_TIERS": "0"},
+        ),
+        ("claude-gw-t3model02", "CCSESSION_TIER_RULES", _BROKEN_RULES, {}),
+        (
+            "claude-gw-t3model02",
+            "T2Model03 is not set (needed by tier2)",
+            _UNSET,
+            {},
+        ),
+    ],
+)
+def test_shim_refuses_a_stand_in_it_cannot_resolve(
+    shim, name: str, reason: str, defaults: str, extra: dict
+) -> None:
+    gateway, start, log = shim
+    base = start(defaults, **extra)
+    status, body = _ask(base, name)
+    error = json.loads(body)["error"]
+    assert status == 400 and error["type"] == "invalid_request_error"
+    assert error["message"].startswith(f"ccsession {name}: ")
+    assert reason in error["message"]
+    assert gateway.calls == []
+    lines = [ln for ln in log.read_text().splitlines() if "STAND-IN refused" in ln]
+    assert len(lines) == 1
+    assert f"STAND-IN refused asked={name} agent=-: " in lines[0]
+    assert reason in lines[0]
+
+
+@pytest.mark.parametrize(
+    ("name", "asked"),
+    [
+        ("claude-gw-t4 model\n02\x1b", "claude-gw-t4model02"),
+        ("claude-gw-t" + "4" * 500, ("claude-gw-t" + "4" * 500)[:128]),
+    ],
+)
+def test_shim_cleans_the_name_in_a_refusal(shim, name: str, asked: str) -> None:
+    gateway, start, log = shim
+    base = start()
+    status, body = _ask(
+        base, name, headers={"x-claude-code-agent-id": "a1 b2;c3" + "d" * 100}
+    )
+    assert status == 400 and gateway.calls == []
+    assert json.loads(body)["error"]["message"].startswith(f"ccsession {asked}: ")
+    agent = ("a1b2c3" + "d" * 100)[:64]
+    assert f"STAND-IN refused asked={asked} agent={agent}: " in log.read_text()
+
+
+def test_shim_forwards_a_server_model_that_only_looks_like_a_stand_in(shim) -> None:
+    gateway, start, log = shim
+    gateway.listed.append("t1-mini")
+    base = start()
+    assert _sent(gateway, base, "claude-gw-t1-mini") == "t1-mini"
+    assert "STAND-IN refused" not in log.read_text()
+
+
+def test_shim_cuts_a_long_family_name_in_the_refusal(shim) -> None:
+    gateway, start, log = shim
+    base = start()
+    family = "a" * 500
+    status, body = _ask(base, f"claude-gw-current-{family}")
+    assert status == 400 and gateway.calls == []
+    message = json.loads(body)["error"]["message"]
+    (line,) = [ln for ln in log.read_text().splitlines() if "STAND-IN refused" in ln]
+    for said in (message, line):
+        assert "no slot holds a " + "a" * 128 + " model" in said
+        assert "a" * 129 not in said

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t5-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t5-test.log
index 6f3cf3470..09b080eb8 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t5-test.log
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t5-test.log
@@ -1,5 +1,5 @@
-$ uv run pytest tests/unit/test_ccsession_tiers.py -q
-301 passed, 1 warning in 222.25s (0:03:42)
+$ uv run pytest tests/unit/test_ccsession_tiers.py -q   (after the fix)
+302 passed, 1 warning in 222.83s (0:03:42)
 $ make sync-dev
 exit code 0
 $ make verify-sync
@@ -8,5 +8,3 @@ $ uv run ruff check src/superclaude/skills tests/unit
 All checks passed!
 $ uv run ruff format --check src/superclaude/skills tests/unit
 339 files already formatted
-$ git diff 3bdd52c763fdfb0268c9d4b337b6b1277312a976 -- tests/unit/test_ccsession_tiers.py | grep -c "^-[^-]"   (lines removed from the test file in this task)
-11
diff --git a/src/superclaude/skills/ccsession-tag/models.py b/src/superclaude/skills/ccsession-tag/models.py
index a50634345..49ffcc229 100644
--- a/src/superclaude/skills/ccsession-tag/models.py
+++ b/src/superclaude/skills/ccsession-tag/models.py
@@ -811,7 +811,8 @@ def _family_tier(family: str, tiers: dict, access) -> tuple:
         mine = best_slot(owner, model)
         picks.append((mine is None, mine or best_slot(tiers, model)))
     if not picks:
-        raise ValueError(f"no slot holds a {family} model")
+        # The family is request text: cut it, as the name itself is cut.
+        raise ValueError(f"no slot holds a {family[:128]} model")
     # Two sorts, both stable: on an equal version the owner's own tiers come
     # first, then the better rank.
     picks.sort(key=lambda pick: (pick[0], pick[1][0]))
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index 753eff51a..be4656874 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -4812,3 +4812,16 @@ def test_shim_forwards_a_server_model_that_only_looks_like_a_stand_in(shim) -> N
     base = start()
     assert _sent(gateway, base, "claude-gw-t1-mini") == "t1-mini"
     assert "STAND-IN refused" not in log.read_text()
+
+
+def test_shim_cuts_a_long_family_name_in_the_refusal(shim) -> None:
+    gateway, start, log = shim
+    base = start()
+    family = "a" * 500
+    status, body = _ask(base, f"claude-gw-current-{family}")
+    assert status == 400 and gateway.calls == []
+    message = json.loads(body)["error"]["message"]
+    (line,) = [ln for ln in log.read_text().splitlines() if "STAND-IN refused" in ln]
+    for said in (message, line):
+        assert "no slot holds a " + "a" * 128 + " model" in said
+        assert "a" * 129 not in said

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC3 at=src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:751 anchor="the name in it keeps only letters, digits and `._-[]` and is at most 128 characters" chk=y,n,n,n family=refusal-name-cap fix=Cut the family to 128 characters in the refusal text (`{family[:128]}` at src/superclaude/skills/ccsession-tag/models.py:814), and add a case with `"claude-gw-current-" + "a" * 500` that checks both the log line and the reply first=A1 origin=new: A very long family name is not cut in the refusal reason.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/ccsession-tag/models.py:490
src/superclaude/skills/ccsession-tag/models.py:669
src/superclaude/skills/ccsession-tag/models.py:730
src/superclaude/skills/ccsession-tag/models.py:815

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
