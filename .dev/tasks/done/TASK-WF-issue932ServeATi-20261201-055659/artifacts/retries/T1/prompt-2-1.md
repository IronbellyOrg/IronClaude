1f8521ca18985b69f411eac90b87782ced056ad4
Review one task for spec compliance.

Task brief: ## Task 1: Let the proxy serve every defined tier to an agent request

In `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` make these changes and no others:

- `curation(agent=False)`: initialise `every = {}` next to the existing `tiers, problem, access = {}, "", None` line and build the role-limited `tiers` from it, so `every` is bound when tier mode is off or `tier_access` raises (B1); keep the `every` dict that `model_data.tier_access(data, tenv)` already returns; when `agent` is true return `"tiers": every`, otherwise the role-limited dict as today. Every other key (`list_models`, `access`, `tier_problem`, picker data) is unchanged.
- `named_fallback(model, agent=False)`: read `curation(agent)["tiers"]`.
- `Handler._forward_tier(self, name, obj, tier=None, agent=False)`: use `rules = curation(agent)`. When `agent` is true and the tier `name` is not in `rules["access"]["allowed"]`, write one `audit` line `TIER <name>: agent request (x-claude-code-agent-id); role limit not applied` before routing.
- `Handler._post`: compute `agent = bool((self.headers.get("x-claude-code-agent-id") or "").strip())` once after the body is read, and pass it to both `_forward_tier` calls and to `named_fallback`.

Dependents (codegraph, see `./artifacts/codegraph-grounding.md`): `curation` is also called by `pretty`, `transform_models` and `Handler._handle_health`; they keep calling it without `agent`, so the picker list, the aliases and the health report stay role-limited. `named_fallback` and `_forward_tier` are called only from `_post`.

Acceptance criteria:
- T1.AC1: A POST to `/v1/messages` for `claude-gw-tier1a` with header `x-claude-code-agent-id: x` from a shim whose rules exclude tier 1a is forwarded to tier 1a's first model; the same POST without the header, or with an empty or whitespace-only header, still returns HTTP 400 with `tier1a is not available to <user>`.
- T1.AC2: An agent request that names a model listed only in a tier outside the role is routed through that tier's failover list (`named_fallback(model, True)`); without the header the same request behaves as today.
- T1.AC3: `GET /v1/models` and `/__ccsession_shim` return exactly what they returned before for the same rules.
- T1.AC4: A broken rules entry for the owner (`tier_problem`) still makes agent requests fail with the same 400 as other requests.
- T1.AC5: `uv run ruff check src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` and `uv run ruff format --check` on it pass.
Global constraints: ## Constraints

- Change this repository only (`IronbellyOrg/IronClaude`); no Coder change. Do not touch `models.py` `user_access`/`tier_access` semantics: they still define the role limit for the person's own requests and for the picker.
- Edit `src/superclaude/` only; never stage `.claude/` mirrors (run `make sync-dev` and stage the `src/` side).
- Do not move the 12 agents of issue 916.
- The marker is the request header `x-claude-code-agent-id` with a non-empty value. Evidence: `.dev/research/932-agent-origin-20261201/capture-run1.txt` (Claude Code 2.1.333): every agent request has it, no main-loop request has it. A person can also send this header; that adds no exposure beyond what an agent file already gives (anyone can write an agent file naming any tier). State this plainly in the docs and the pull request.
Start sha: 1f8521ca18985b69f411eac90b87782ced056ad4
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
index 4737f8f05..6c8711e9b 100755
--- a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
+++ b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
@@ -215,17 +215,20 @@ import models as model_data  # noqa: E402
 CODE = model_data.code_digest(os.path.abspath(__file__))
 
 
-def curation():
+def curation(agent=False):
     """Return the active picker rules, tiers, and the data version.
 
     Model data and tier settings are re-read on every call, so a running shim
     picks up a new data file or a changed workspace env file without a restart.
+    `agent=True` (a request an agent made, see _post) returns every defined
+    tier instead of only the owner's: the role limit is for the person's own
+    choices (issue 932). The picker and health report never ask for it.
     """
     data, _source = model_data.load()
     picker = data["picker"]
     tenv = model_data.tier_env()
     on = model_data.tier_mode(tenv=tenv)
-    tiers, problem, access = {}, "", None
+    every, tiers, problem, access = {}, {}, "", None
     if on:
         try:
             # Only the tiers the workspace owner may use (CCSESSION_TIER_RULES).
@@ -243,7 +246,7 @@ def curation():
         "display_overrides": picker["display_overrides"],
         "version": data["version"],
         "tier_mode": on,
-        "tiers": tiers,
+        "tiers": every if agent else tiers,
         "tier_problem": problem,
         "access": access,
     }
@@ -437,10 +440,14 @@ def switch_reason(status, body_text):
     return ""
 
 
-def named_fallback(model):
-    """The best-position allowed tier, reordered with the requested model first."""
+def named_fallback(model, agent=False):
+    """The best-position allowed tier, reordered with the requested model first.
+
+    An agent request (issue 932) looks in every defined tier, not only the
+    owner's (curation(agent=True)).
+    """
     candidates = []
-    for name, tier in curation()["tiers"].items():
+    for name, tier in curation(agent)["tiers"].items():
         number = re.fullmatch(r"tier(\d+)([a-z]?)", name)
         for position, entry in enumerate(tier["models"]):
             if entry[1] == model:
@@ -699,15 +706,20 @@ class Handler(http.server.BaseHTTPRequestHandler):
                         audit("WARN unknown alias (not in upstream /v1/models)")
             except (ValueError, TypeError):
                 tier_name = ""
+        # Claude Code sets this header on every request an agent makes (observed
+        # 2026-12-01, .dev/research/932-agent-origin-20261201/) and on no other.
+        # A header is not authentication: a person could send it, which gives
+        # no tier an agent file naming that tier does not already give.
+        agent = bool((self.headers.get("x-claude-code-agent-id") or "").strip())
         if tier_name:
             # Outside the parse guard: an error while routing must never send
             # the request on again under its alias name.
-            return self._forward_tier(tier_name, obj)
+            return self._forward_tier(tier_name, obj, agent=agent)
         if isinstance(obj, dict) and isinstance(obj.get("model"), str):
-            fallback = named_fallback(re.sub(r"\[1m\]$", "", obj["model"]))
+            fallback = named_fallback(re.sub(r"\[1m\]$", "", obj["model"]), agent)
             if fallback:
                 name, tier = fallback
-                return self._forward_tier(name, obj, tier=tier)
+                return self._forward_tier(name, obj, tier=tier, agent=agent)
         return self._proxy(body=body)
 
     def _refresh_models(self):
@@ -824,9 +836,13 @@ class Handler(http.server.BaseHTTPRequestHandler):
             return ("unreachable", exc)
         return ("reply", conn, resp)
 
-    def _forward_tier(self, name, obj, tier=None):
-        """One list walk, shared by tier requests and allowed named models."""
-        rules = curation()
+    def _forward_tier(self, name, obj, tier=None, agent=False):
+        """One list walk, shared by tier requests and allowed named models.
+
+        `agent`: the request came from an agent, so the owner's role limit does
+        not apply (curation(agent=True) holds every defined tier).
+        """
+        rules = curation(agent)
         tier = tier if tier is not None else rules["tiers"].get(name)
         if not tier:
             why = rules["tier_problem"] or model_data.unavailable(name, rules["access"])
@@ -834,6 +850,11 @@ class Handler(http.server.BaseHTTPRequestHandler):
             return self._send_error_json(
                 400, "invalid_request_error", f"ccsession {name}: {why}"
             )
+        access = rules["access"]
+        if agent and access and name not in access["allowed"]:
+            audit(
+                f"TIER {name}: agent request (x-claude-code-agent-id); role limit not applied"
+            )
         tier_window = tier["window"]
         last = None  # (status, headers, raw) of the last error seen
         # A backup that could not hold the conversation. Kept even when later

Codegraph context
index_state: fresh; checked_at: 2026-12-01T06:00:59Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-932; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-932
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols not in the diff (Q2b, confirmed by Read earlier): curation is also called by pretty (l.~300), transform_models (l.~336), Handler._handle_health (l.~640) with no argument, so they keep the role-limited default; named_fallback and _forward_tier are called only from Handler._post (two call sites for _forward_tier, both updated). No test file in tests/ references curation, named_fallback or _forward_tier directly.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
index 329a56e27..6c8711e9b 100755
--- a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
+++ b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
@@ -443,26 +443,25 @@ def switch_reason(status, body_text):
 def named_fallback(model, agent=False):
     """The best-position allowed tier, reordered with the requested model first.
 
-    An agent request (issue 932) whose model no allowed tier lists is looked up
-    in every defined tier; a model the owner's own tiers list keeps its tier.
+    An agent request (issue 932) looks in every defined tier, not only the
+    owner's (curation(agent=True)).
     """
-    for every in (False, True) if agent else (False,):
-        candidates = []
-        for name, tier in curation(every)["tiers"].items():
-            number = re.fullmatch(r"tier(\d+)([a-z]?)", name)
-            for position, entry in enumerate(tier["models"]):
-                if entry[1] == model:
-                    candidates.append(
-                        ((position, int(number[1]), number[2]), name, tier, entry)
-                    )
-        if candidates:
-            _, name, tier, first = min(candidates, key=lambda item: item[0])
-            entries = [first]
-            for entry in tier["models"]:
-                if entry[1] not in {m for _, m, _ in entries}:
-                    entries.append(entry)
-            return name, {**tier, "window": first[2], "models": entries}
-    return None
+    candidates = []
+    for name, tier in curation(agent)["tiers"].items():
+        number = re.fullmatch(r"tier(\d+)([a-z]?)", name)
+        for position, entry in enumerate(tier["models"]):
+            if entry[1] == model:
+                candidates.append(
+                    ((position, int(number[1]), number[2]), name, tier, entry)
+                )
+    if not candidates:
+        return None
+    _, name, tier, first = min(candidates, key=lambda item: item[0])
+    entries = [first]
+    for entry in tier["models"]:
+        if entry[1] not in {m for _, m, _ in entries}:
+            entries.append(entry)
+    return name, {**tier, "window": first[2], "models": entries}
 
 
 def retry_after_seconds(value):
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:449 anchor="make these changes and no others" chk=n,n,n,y family=named-fallback-two-pass fix=Replace the two-pass loop with the single pass over curation(agent)["tiers"] first=A1 origin=new: named_fallback runs a two-pass lookup (owner's tiers first, then every tier) where the brief specified one read of curation(agent)["tiers"].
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
