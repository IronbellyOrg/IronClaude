860bf82603c0963779e15f8518f708a4eded25f4
Review one task for spec compliance.

Task brief: ## Task 2: Add shim tests for agent and person requests

Depends on: Task 1

In `tests/unit/test_ccsession_tiers.py` extend the `_ask(base, model, extra=None)` helper (l.953) with an optional `headers: dict | None = None` argument merged into the request headers, then add tests next to `test_shim_gives_members_tiers_2_to_4_and_no_models` (l.3551), using the `shim` fixture and `RULES_BLOCK` with `CODER_WORKSPACE_OWNER_NAME="bruno"` (a Member: tiers 2, 3, 4):

- an agent request (`x-claude-code-agent-id` set) for `claude-gw-tier1a` returns 200 and `gateway.models_called()` shows tier 1a's first model; the same request without the header returns 400 with `tier1a is not available to bruno` and adds no gateway call
- an empty header value is not an agent request (400)
- an agent request for a real model that only a tier outside the role lists is served, and the same request without the header goes through the unchanged named-model path; tell the two paths apart (B2): script `gateway.script["claude-opus-5-5"] = [COOLING]` (a 429 whose body contains "are cooling down"; `claude-opus-5-5` is the first model of tier 1a, outside the Member role), then assert the agent request for `claude-opus-5-5` fails over and is answered 200 by `claude-sonnet-5-5` with `gateway.models_called()` showing both models, and that the same request without the header gets the 429 back with only `claude-opus-5-5` called
- after those requests the `/v1/models` ids are still `claude-gw-tier2[1m]`, `claude-gw-tier3[1m]`, `claude-gw-tier4[1m]`
- the audit line `agent request (x-claude-code-agent-id); role limit not applied` is in the shim log for the agent request and absent for an agent request inside the role

Acceptance criteria:
- T2.AC1: `uv run pytest tests/unit/test_ccsession_tiers.py tests/skills/test_model_alias_policy.py` passes with the new tests included, and each new test that expects the agent result (B2) fails when Task 1's `agent` handling in `_post` is removed.
- T2.AC2: No existing test in `tests/unit/test_ccsession_tiers.py` is changed except the `_ask` signature.
- T2.AC3: `uv run ruff check tests/unit/test_ccsession_tiers.py` and `uv run ruff format --check tests/unit/test_ccsession_tiers.py` pass.
Global constraints: ## Constraints

- Change this repository only (`IronbellyOrg/IronClaude`); no Coder change. Do not touch `models.py` `user_access`/`tier_access` semantics: they still define the role limit for the person's own requests and for the picker.
- Edit `src/superclaude/` only; never stage `.claude/` mirrors (run `make sync-dev` and stage the `src/` side).
- Do not move the 12 agents of issue 916.
- The marker is the request header `x-claude-code-agent-id` with a non-empty value. Evidence: `.dev/research/932-agent-origin-20261201/capture-run1.txt` (Claude Code 2.1.333): every agent request has it, no main-loop request has it. A person can also send this header; that adds no exposure beyond what an agent file already gives (anyone can write an agent file naming any tier). State this plainly in the docs and the pull request.
Start sha: 860bf82603c0963779e15f8518f708a4eded25f4
Diff against the start snapshot: 
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index 6cbe50a7d..ed79f043e 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -950,7 +950,12 @@ def shim(tmp_path: Path):
     gateway.close()
 
 
-def _ask(base: str, model: str, extra: dict | None = None):
+def _ask(
+    base: str,
+    model: str,
+    extra: dict | None = None,
+    headers: dict | None = None,
+):
     body = {
         "model": model,
         "max_tokens": 10,
@@ -961,7 +966,11 @@ def _ask(base: str, model: str, extra: dict | None = None):
     req = urllib.request.Request(
         f"{base}/v1/messages",
         data=json.dumps(body).encode(),
-        headers={"Content-Type": "application/json", "x-api-key": "test"},
+        headers={
+            "Content-Type": "application/json",
+            "x-api-key": "test",
+            **(headers or {}),
+        },
         method="POST",
     )
     try:
@@ -3562,6 +3571,79 @@ def test_shim_gives_members_tiers_2_to_4_and_no_models(shim) -> None:
     assert status == 400 and b"tier1a is not available to bruno" in body
 
 
+# Issue 932: the role limit is for the person's own choices. Claude Code sets
+# x-claude-code-agent-id on every request an agent makes (and on no other), so
+# the shim serves such a request from any defined tier.
+AGENT = {"x-claude-code-agent-id": "a1b2c3d4e5f60718"}
+AGENT_AUDIT = "agent request (x-claude-code-agent-id); role limit not applied"
+
+
+def _model_ids(base: str) -> list[str]:
+    listing = json.loads(urllib.request.urlopen(f"{base}/v1/models", timeout=5).read())
+    return [m["id"] for m in listing["data"]]
+
+
+def test_agent_request_is_served_from_a_tier_outside_the_role(shim) -> None:
+    gateway, start, log = shim
+    base = start(RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno")
+    # The person's own request, with no marker, an empty one or a blank one,
+    # keeps the limit and never reaches the gateway.
+    for headers in (
+        None,
+        {"x-claude-code-agent-id": ""},
+        {"x-claude-code-agent-id": " "},
+    ):
+        status, body = _ask(base, "claude-gw-tier1a", headers=headers)
+        assert status == 400 and b"tier1a is not available to bruno" in body
+    assert gateway.models_called() == []
+    assert AGENT_AUDIT not in log.read_text()
+    # The same request made for an agent is served by tier 1a's first model.
+    assert _ask(base, "claude-gw-tier1a", headers=AGENT)[0] == 200
+    assert gateway.models_called() == ["claude-opus-5-5"]
+    assert log.read_text().count(AGENT_AUDIT) == 1
+    # An agent request inside the role is served as before and writes no line.
+    assert _ask(base, "claude-gw-tier3", headers=AGENT)[0] == 200
+    assert gateway.models_called()[-1] == "glm-5.3"
+    assert log.read_text().count(AGENT_AUDIT) == 1
+    # The picker and the health report are not widened by agent traffic.
+    assert _model_ids(base) == [
+        "claude-gw-tier2[1m]",
+        "claude-gw-tier3[1m]",
+        "claude-gw-tier4[1m]",
+    ]
+    health = json.loads(
+        urllib.request.urlopen(f"{base}/__ccsession_shim", timeout=5).read()
+    )
+    assert list(health["tiers"]) == ["tier2", "tier3", "tier4"]
+
+
+def test_agent_request_for_a_named_model_outside_the_role_uses_its_tier(shim) -> None:
+    gateway, start, _ = shim
+    base = start(RULES_BLOCK, CODER_WORKSPACE_OWNER_NAME="bruno")
+    # claude-opus-5-5 is the first model of tier 1a and no Member tier lists it.
+    # Its gateway answer is a switch error: only a request routed through tier
+    # 1a's list moves on to the next model, so this tells the two paths apart.
+    gateway.script["claude-opus-5-5"] = [COOLING]
+    # The person's own request is forwarded unchanged: the 429 comes back.
+    status, body = _ask(base, "claude-opus-5-5")
+    assert status == 429 and b"cooling down" in body
+    assert gateway.models_called() == ["claude-opus-5-5"]
+    # The same request made for an agent fails over inside tier 1a's list.
+    assert _ask(base, "claude-opus-5-5", headers=AGENT)[0] == 200
+    assert gateway.models_called()[1:] == ["claude-opus-5-5", "claude-sonnet-5-5"]
+
+
+def test_agent_request_with_a_broken_owner_entry_gets_the_same_400(shim) -> None:
+    gateway, start, _ = shim
+    base = start(
+        TIER_BLOCK + 'export CCSESSION_ACCESS="bob=tier7"\n',
+        CODER_WORKSPACE_OWNER_NAME="bob",
+    )
+    status, body = _ask(base, "claude-gw-tier2", headers=AGENT)
+    assert status == 400 and b"tier7 is not a defined tier" in body
+    assert gateway.models_called() == []
+
+
 def test_shim_offers_and_routes_only_the_owners_tiers(shim, tmp_path) -> None:
     gateway, start, _ = shim
     base = start(

Codegraph context
index_state: fresh; checked_at: 2026-12-01T06:00:59Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-932; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-932
call codegraph only when index_state: fresh, never to widen scope
Q2b: the changed symbol is the test helper _ask (tests/unit/test_ccsession_tiers.py); every existing caller passes (base, model) or (base, model, extra) positionally or by keyword and still works because headers is a new optional last parameter. Task 1's proxy change (already reviewed, not part of this diff) is what the new tests exercise.
Evidence logs in the package (read them with the package root /home/coder/workspaces/worktrees/IronClaude/issue-932/.dev/tasks/to-do/TASK-WF-issue932ServeATi-20261201-055659): ./artifacts/t2-pytest.log line 17 shows '397 passed' for tests/unit/test_ccsession_tiers.py plus tests/skills/test_model_alias_policy.py; ./artifacts/t2-ruff.log lines 2 and 4 show ruff check and ruff format --check passing; ./artifacts/t2-mutation.log shows 2 of the 3 new tests fail when _post is forced to agent = False (the third, the broken owner entry, passes either way by design: the plan clause covers only tests that expect the agent result).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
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
