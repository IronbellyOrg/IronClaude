506e3ec5ce4c921840142e2da16f5552a0fcfa02
Review one task for spec compliance.

Task brief: ## Task 6: Log what was asked and which model answered

Depends on: Task 5

In `local-gateway-alias-proxy.py`, add the fields of `./source.md` section 6: `_forward_tier` takes a tag for stand-in requests, and `_stream` (line 1041) returns the model named in the reply. `_stream` is also called by `_proxy` (line 764). Add tests to `tests/unit/test_ccsession_tiers.py`.

Covers: REQ-1716003

Acceptance criteria:
- T6.AC1: For an empty slot, a failing model and a normal answer, the log shows how each is handled and which model really answered.
- T6.AC2: On a stand-in request every `TIER` line carries `asked=<name> agent=<id>` right after `TIER <tier>: `, except the answered line, which carries them after `; answered` together with `served=`. A long error text from the server does not remove them.
- T6.AC3: `served=` is the model named in the reply, without spaces and at most 128 characters, or `unknown` when the reply names none or `_stream` raises; a reply naming another model than the one sent shows the reply's name.
- T6.AC4: `agent=` holds only letters, digits, `_` and `-`, at most 64 characters, and `-` when the header is absent.
- T6.AC5: Lines for all other requests are unchanged, `_proxy` still works although `_stream` now returns a value, and a test in `tests/unit/test_ccsession_tiers.py` applies the `TIER ...; answered` pattern of `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:621` to an answered line the proxy wrote.
- T6.AC6: A stand-in request still writes its one `RESPONSE backend served model=` line.
- T6.AC7: `make verify-sync` passes after `make sync-dev`.
Global constraints: ## Constraints

- The build runs in this checkout at once. No file below is edited until Task 2's evidence file says `gate: met`. Issue 1402 takes integration before its new lock and not again until its study has ended. The change may merge, but it is not installed on this machine (`superclaude install`) before the last stage of that study, because the study runs the real command through the installed proxy.
- Only these five files change: `src/superclaude/skills/ccsession-tag/models.py`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `tests/unit/test_ccsession_tiers.py`, `tests/skills/test_model_alias_policy.py`, `docs/reference/model-aliases.md`. A need for any other file stops the task and is reported.
- Issue 1717 edits two of the same files (`tests/unit/test_ccsession_tiers.py`, `docs/reference/model-aliases.md`), so whichever merges second is checked again. Issue 1402 also edits `tests/skills/test_model_alias_policy.py`.
- Not built here: the agent file and code of issue 1402, the launcher README, any Coder repository change, renumbering Tier 4, stand-in names in skills, commands, review panels or `ccsession --model`, and a "latest" list.
- Requests that use an exact model name or a tier name keep their routing, errors and log lines unchanged.
- Tests use the stand-in model server and made-up slot values. No test calls a real model. No test uses GLM 5.4.
- Edit under `src/`, then run `make sync-dev`. Never stage a path under `.claude/`.
- The choices in `./source.md` section 10 are not the owner's decisions; do not describe them as such in code, docs or notes.
Start sha: 506e3ec5ce4c921840142e2da16f5552a0fcfa02
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t6-test.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t6-test.log
new file mode 100644
index 000000000..be8d986f0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261224-012752/artifacts/t6-test.log
@@ -0,0 +1,10 @@
+$ uv run pytest tests/unit/test_ccsession_tiers.py tests/skills/test_allowed_files_eval.py -q
+387 passed, 1 warning in 227.57s (0:03:47)
+$ make sync-dev
+exit code 0
+$ make verify-sync
+✅ All components in sync.
+$ uv run ruff check src/superclaude/skills tests/unit
+All checks passed!
+$ uv run ruff format --check src/superclaude/skills tests/unit
+339 files already formatted
diff --git a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
index ca3910993..52475a8a2 100755
--- a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
+++ b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
@@ -757,7 +757,7 @@ class Handler(http.server.BaseHTTPRequestHandler):
                 f"TIER {tier_name}: {tag} {passed[0]} {passed[1]} "
                 "passed over (GLM runs only when no other model can)"
             )
-        return self._forward_tier(tier_name, obj, tier=tier, agent=agent)
+        return self._forward_tier(tier_name, obj, tier=tier, agent=agent, tag=f"{tag} ")
 
     def _refresh_models(self):
         """Rebuild alias map from upstream using this request's auth header."""
@@ -873,24 +873,26 @@ class Handler(http.server.BaseHTTPRequestHandler):
             return ("unreachable", exc)
         return ("reply", conn, resp)
 
-    def _forward_tier(self, name, obj, tier=None, agent=False):
-        """One list walk, shared by tier requests and allowed named models.
+    def _forward_tier(self, name, obj, tier=None, agent=False, tag=""):
+        """One list walk, shared by tier requests, allowed named models and
+        stand-in names.
 
         `agent`: the request came from an agent, so the owner's role limit does
-        not apply (curation(agent=True) holds every defined tier).
+        not apply (curation(agent=True) holds every defined tier). `tag`: for a
+        stand-in request, "asked=... agent=... " for every TIER line.
         """
         rules = curation(agent)
         tier = tier if tier is not None else rules["tiers"].get(name)
         if not tier:
             why = rules["tier_problem"] or model_data.unavailable(name, rules["access"])
-            audit(f"TIER {name}: cannot route ({why})")
+            audit(f"TIER {name}: {tag}cannot route ({why})")
             return self._send_error_json(
                 400, "invalid_request_error", f"ccsession {name}: {why}"
             )
         access = rules["access"]
         if agent and access and name not in access["allowed"]:
             audit(
-                f"TIER {name}: agent request (x-claude-code-agent-id); role limit not applied"
+                f"TIER {name}: {tag}agent request (x-claude-code-agent-id); role limit not applied"
             )
         tier_window = tier["window"]
         last = None  # (status, headers, raw) of the last error seen
@@ -909,14 +911,16 @@ class Handler(http.server.BaseHTTPRequestHandler):
             wait = FIRST_BYTE_TIMEOUT if obj.get("stream") else None
             result = self._open_upstream(json.dumps(obj).encode(), wait=wait)
             if result[0] == "unreachable":
-                audit(f"TIER {name}: gateway unreachable ({result[1]}); not switching")
+                audit(
+                    f"TIER {name}: {tag}gateway unreachable ({result[1]}); not switching"
+                )
                 return self._send_error_json(
                     502, "api_error", unreachable_message(result[1])
                 )
             if result[0] == "timeout":
                 count, until = model_failed(model, immediate=True)
                 audit(
-                    f"TIER {name}: {slot} {model} gave no reply in {FIRST_BYTE_TIMEOUT:.0f}s; kind=server count={count}; -> next model; park_seconds={until - time.time():.0f} cooling down until {datetime.datetime.fromtimestamp(until).isoformat(timespec='seconds')}"
+                    f"TIER {name}: {tag}{slot} {model} gave no reply in {FIRST_BYTE_TIMEOUT:.0f}s; kind=server count={count}; -> next model; park_seconds={until - time.time():.0f} cooling down until {datetime.datetime.fromtimestamp(until).isoformat(timespec='seconds')}"
                 )
                 last = (
                     504,
@@ -935,12 +939,20 @@ class Handler(http.server.BaseHTTPRequestHandler):
             _, conn, resp = result
             if resp.status < 400:
                 model_succeeded(model)
+                served = "unknown"  # stays so if streaming fails
                 try:
-                    return self._stream(resp.status, resp.headers, resp)
+                    served = self._stream(resp.status, resp.headers, resp) or served
+                    return None
                 finally:
                     conn.close()
+                    # On this line the tag follows "; answered", so what reads
+                    # "slot -> model; answered" still matches.
+                    said = ""
+                    if tag:
+                        served = re.sub(r"\s", "", served)[:128] or "unknown"
+                        said = f" {tag}served={served}"
                     audit(
-                        f"TIER {name}: {slot} -> {model}; answered status={resp.status} count=0"
+                        f"TIER {name}: {slot} -> {model}; answered{said} status={resp.status} count=0"
                     )
             cut_off = False
             status = resp.status
@@ -989,42 +1001,42 @@ class Handler(http.server.BaseHTTPRequestHandler):
                     ),
                 )
                 audit(
-                    f"TIER {name}: {slot} {model} -> next model ({status} {reason}); kind=usage count={count}; cooling down until {datetime.datetime.fromtimestamp(until).isoformat(timespec='seconds')}; error={message}"
+                    f"TIER {name}: {tag}{slot} {model} -> next model ({status} {reason}); kind=usage count={count}; cooling down until {datetime.datetime.fromtimestamp(until).isoformat(timespec='seconds')}; error={message}"
                 )
                 last = (status, headers, raw)
                 continue
             if not too_large and (cut_off or status in (408, 429, 500, 502, 503, 504)):
                 count, until = model_failed(model)
                 audit(
-                    f"TIER {name}: {model} status={status} kind=server count={count}; error={message}"
+                    f"TIER {name}: {tag}{model} status={status} kind=server count={count}; error={message}"
                 )
                 if until:
                     audit(
-                        f"TIER {name}: {model} -> next model; park_seconds={until - time.time():.0f} cooling down until {datetime.datetime.fromtimestamp(until).isoformat(timespec='seconds')}"
+                        f"TIER {name}: {tag}{model} -> next model; park_seconds={until - time.time():.0f} cooling down until {datetime.datetime.fromtimestamp(until).isoformat(timespec='seconds')}"
                     )
                     last = (status, headers, raw)
                     continue
                 return self._send_body(status, headers, raw)
             audit(
-                f"TIER {name}: {model} status={status} kind=request count={count}; error={message}"
+                f"TIER {name}: {tag}{model} status={status} kind=request count={count}; error={message}"
             )
             # A backup (not the tier's main model) that cannot hold the
             # conversation: try the next backup (spec section 6).
             if position > 0 and too_large:
                 audit(
-                    f"TIER {name}: backup {model} rejected the request as too large; trying the next one"
+                    f"TIER {name}: {tag}backup {model} rejected the request as too large; trying the next one"
                 )
                 last = size_error = (resp.status, headers, raw)
                 continue
             if status == 400 and _TEXT_ONLY in text.lower():
                 audit(
-                    f"TIER {name}: {model} takes only text; trying the next model, not parking it"
+                    f"TIER {name}: {tag}{model} takes only text; trying the next model, not parking it"
                 )
                 last = text_only_error = (status, headers, raw)
                 continue
             if status == 400 and _EFFORT_REJECT in text.lower():
                 audit(
-                    f"TIER {name}: {model} rejects this thinking effort; trying the next model, not parking it"
+                    f"TIER {name}: {tag}{model} rejects this thinking effort; trying the next model, not parking it"
                 )
                 last = effort_error = (status, headers, raw)
                 continue
@@ -1038,7 +1050,7 @@ class Handler(http.server.BaseHTTPRequestHandler):
             note = f"ccsession: no available {tier['label']} model can hold this conversation"
             if waits:
                 note += f"; the others are out of usage{retry}"
-            audit(f"TIER {name}: {note}")
+            audit(f"TIER {name}: {tag}{note}")
             status, headers, raw = size_error
             return self._send_body(status, headers, with_note(raw, note))
         if effort_error:
@@ -1047,10 +1059,10 @@ class Handler(http.server.BaseHTTPRequestHandler):
             what = "this request" if text_only_error else "this thinking effort"
             if waits:
                 note = f"ccsession: the {tier['label']} models that did not reject {what} are out of usage{retry}"
-                audit(f"TIER {name}: {note}")
+                audit(f"TIER {name}: {tag}{note}")
                 return self._send_error_json(429, "rate_limit_error", note)
             note = f"ccsession: no available {tier['label']} model accepts {what}"
-            audit(f"TIER {name}: {note}")
+            audit(f"TIER {name}: {tag}{note}")
             status, headers, raw = effort_error
             return self._send_body(status, headers, with_note(raw, note))
         if text_only_error:
@@ -1059,15 +1071,15 @@ class Handler(http.server.BaseHTTPRequestHandler):
                 # image, so this is a wait (429, which Claude Code retries),
                 # not a refusal.
                 note = f"ccsession: the {tier['label']} models that did not reject the image are out of usage{retry}"
-                audit(f"TIER {name}: {note}")
+                audit(f"TIER {name}: {tag}{note}")
                 return self._send_error_json(429, "rate_limit_error", note)
             # Every model that could answer takes only text: say so, not "out of usage".
             note = f"ccsession: no available {tier['label']} model accepts an image in this conversation"
-            audit(f"TIER {name}: {note}")
+            audit(f"TIER {name}: {tag}{note}")
             status, headers, raw = text_only_error
             return self._send_body(status, headers, with_note(raw, note))
         note = f"ccsession: all {tier['label']} models are out of usage{retry}"
-        audit(f"TIER {name}: {note}")
+        audit(f"TIER {name}: {tag}{note}")
         if last:
             status, headers, raw = last
             return self._send_body(status, headers, with_note(raw, note))
@@ -1104,6 +1116,7 @@ class Handler(http.server.BaseHTTPRequestHandler):
         # File logging never precedes forwarding the first streamed bytes.
         if served:
             audit(f"RESPONSE backend served model={served}")
+        return served
 
 
 class ThreadingServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index be4656874..fb2b75cf7 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -4825,3 +4825,123 @@ def test_shim_cuts_a_long_family_name_in_the_refusal(shim) -> None:
     for said in (message, line):
         assert "no slot holds a " + "a" * 128 + " model" in said
         assert "a" * 129 not in said
+
+
+_ASKED = "asked=claude-gw-current-claude-haiku"
+_ANSWERED = "TIER tier4: T4Model02 -> claude-haiku-5-5; answered "
+
+
+def _tier_lines(log: Path) -> list:
+    """The TIER lines of the proxy's log, without the time stamp."""
+    return [
+        "TIER " + line.split(" TIER ", 1)[1]
+        for line in log.read_text().splitlines()
+        if " TIER " in line
+    ]
+
+
+@pytest.mark.parametrize(
+    ("headers", "agent"), [(AGENT, "a1b2c3d4e5f60718"), (None, "-")]
+)
+def test_stand_in_answered_line_names_asked_and_served(shim, headers, agent) -> None:
+    gateway, start, log = shim
+    base = start()
+    _sent(gateway, base, "claude-gw-current-claude-haiku", headers=headers)
+    assert (
+        f"{_ANSWERED}{_ASKED} agent={agent} served=claude-haiku-5-5 status=200 count=0"
+        in _tier_lines(log)
+    )
+    assert log.read_text().count("RESPONSE backend served model=") == 1
+
+
+def test_every_tier_line_of_a_stand_in_request_is_tagged(shim) -> None:
+    gateway, start, log = shim
+    long_error = (
+        429,
+        json.dumps(
+            {
+                "type": "error",
+                "error": {
+                    "type": "rate_limit_error",
+                    "message": "credentials are cooling down " + "x" * 10000,
+                },
+            }
+        ).encode(),
+    )
+    gateway.script["claude-haiku-5-5"] = [long_error]
+    base = start()
+    _sent(gateway, base, "claude-gw-t4model02", headers=AGENT)
+    tag = "asked=claude-gw-t4model02 agent=a1b2c3d4e5f60718"
+    lines = _tier_lines(log)
+    assert len(lines) >= 2
+    switched, answered = lines[0], lines[-1]
+    assert switched.startswith(
+        f"TIER tier4: {tag} T4Model02 claude-haiku-5-5 -> next model"
+    )
+    # The backup that answered is named, with the model in its reply.
+    assert answered == (
+        "TIER tier4: T4Model04 -> muse-ember-1.1; answered "
+        f"{tag} served=muse-ember-1.1 status=200 count=0"
+    )
+    assert all(tag in line for line in lines)
+
+
+@pytest.mark.parametrize(
+    ("reply", "served"),
+    [
+        (b'{"type":"message"}', "unknown"),
+        (b'{"model":"another model"}', "anothermodel"),
+        (b'{"model":"' + b"m" * 300 + b'"}', "m" * 128),
+    ],
+)
+def test_stand_in_served_is_the_model_the_reply_names(shim, reply, served) -> None:
+    gateway, start, log = shim
+    gateway.script["claude-haiku-5-5"] = [(200, reply)]
+    base = start()
+    assert _ask(base, "claude-gw-current-claude-haiku")[0] == 200
+    assert f"{_ANSWERED}{_ASKED} agent=- served={served} status=200 count=0" in (
+        _tier_lines(log)
+    )
+
+
+def test_stand_in_served_is_unknown_when_streaming_fails(
+    tmp_path, monkeypatch, capsys
+) -> None:
+    monkeypatch.setenv("AIDEV_AI_DEFAULTS_PATH", str(_defaults(tmp_path)))
+    module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
+
+    class Reply:
+        status, headers = 200, {}
+
+    def fails(*args):
+        raise OSError("dropped")
+
+    handler = module["Handler"].__new__(module["Handler"])
+    handler.headers = {}
+    conn = type("Conn", (), {"close": lambda self: None})()
+    handler._open_upstream = lambda *args, **kwargs: ("reply", conn, Reply())
+    handler._stream = fails
+    with pytest.raises(OSError, match="dropped"):
+        handler._forward_stand_in("claude-gw-current-claude-haiku", {}, False)
+    assert f"{_ANSWERED}{_ASKED} agent=- served=unknown status=200" in (
+        capsys.readouterr().err
+    )
+
+
+def test_other_requests_keep_their_tier_lines(shim) -> None:
+    gateway, start, log = shim
+    base = start()
+    assert _ask(base, "claude-gw-tier3", headers=AGENT)[0] == 200
+    assert _tier_lines(log) == [
+        "TIER tier3: T3Model01 -> glm-5.3; answered status=200 count=0"
+    ]
+
+
+def test_allowed_files_eval_pattern_matches_a_stand_in_answered_line(shim) -> None:
+    script = REPO_ROOT / "src/superclaude/skills/sc-issue-protocol/scripts"
+    pattern = runpy.run_path(str(script / "eval_allowed_files.py"))["_TIER"]
+    gateway, start, log = shim
+    base = start()
+    _sent(gateway, base, "claude-gw-current-claude-haiku", headers=AGENT)
+    found = pattern.findall(log.read_text())
+    assert found == [("tier4", "T4Model02", "claude-haiku-5-5")]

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
