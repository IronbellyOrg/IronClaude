08bede40394330b6467125f4476859943129858c
Review one task for spec compliance.

Task brief: 
## Task 1: Write one AGENT log line per answered helper request

In `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` write one new line in `_stream` (about line 1088, the one place both `_proxy` and `_forward_tier` send a reply through), after the `RESPONSE` line: `AGENT asked=<name|-> agent=<id> served=<model|unknown>`. Write it only when the `x-claude-code-agent-id` header is not blank, the status is below 400, and the request path without its query ends in `/v1/messages`. `asked` is the model name as the request named it, without `[1m]`; `_post` keeps it on the handler and resets it for each request. Clean `asked` and `agent` with the two expressions now in `_forward_stand_in` (lines 736-738), moved into one helper both use. `served` is what `_stream` read, without whitespace, at most 128 characters, else `unknown`. Raise the log limit (line 172) from 5 MB to 10 MB and add the line to `docs/reference/model-aliases.md` (after about line 264). Approving this plan approves the README edit (`source.md` asks for the coordinator's yes): update the 5 MB statements in `src/superclaude/skills/ccsession-tag/README.md` (about lines 756 and 846) only if that approval covers it, else skip it. In `src/superclaude/cli/review/decide/pipeline/quick.py`, `_proxy_slice` (lines 325-350) also keeps the `AGENT` lines.

Acceptance criteria:
T1.AC1: Tests in `tests/unit/test_ccsession_tiers.py` show one line for a tier, a named, a native and a stand-in request that carries the header; none without the header, for a token count or for a 4xx reply; three requests of one agent give three lines; an unsafe header or model name is cleaned and cannot produce `REQUEST alias=` or `RESPONSE backend served model=`; after a tier switched models the line names the model that answered.
T1.AC2: The rotation test in that file uses the 10 MB limit and writes enough to rotate.
T1.AC3: The existing log lines are unchanged, and the readers of them need no edit: `src/superclaude/cli/review/decide/eval/evidence.py:56-57`, `src/superclaude/cli/review/grader_eval/validity.py:27-29`, `src/superclaude/skills/sc-issue-protocol/scripts/eval_allowed_files.py:620-622` and `pipeline/models.py:59-60`. `tests/review/decide` and `tests/skills/test_allowed_files_eval.py` pass.
T1.AC4: A test in `tests/review/decide/test_quick_pipeline.py` shows the saved log slice keeps an `AGENT` line.
T1.AC5: Start state: none, launch path unchanged: src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1127

Explicit instruction given with this run (coordinator note): the README edit is approved.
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
Start sha: 08bede40394330b6467125f4476859943129858c
Diff against the start snapshot: 
diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index e41589366..48c063dd1 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -269,6 +269,16 @@ Limits:
 - The names work only through the local proxy.
 - **UNVERIFIED:** how Claude Code itself treats these names inside an agent (window, thinking and effort). No real model was called with them.
 
+### The AGENT line
+
+The proxy also writes one line for every answered request an agent makes (the `x-claude-code-agent-id` header is not blank, the reply status is below 400 and the path ends in `/v1/messages`), whatever kind of model name it used:
+
+```text
+AGENT asked=claude-gw-tier4 agent=a1b2 served=claude-haiku-5-5
+```
+
+`asked=` is the name the request named, without `[1m]`, or `-`. `agent=` is the agent's id. `served=` is the model named in the reply, or `unknown`; like the line above it is what the server reports, not proof of the backend. A token count writes no line. The kept log rotates at 10 MB with one older copy.
+
 ## Role-eval pilot (issue 915, 2026-11-30)
 
 This is a small pilot of the agent-file route, not a model ranking and not a choice of a final model configuration. The Decide module of the review engine (issue #917) is not built, so the pilot used a stand-in for its first role, the grader. The full model matrix and the Decide module remain for [issue #917](https://github.com/IronbellyOrg/IronClaude/issues/917); the move of the 12 `sonnet` production agents to `claude-gw-tier1b` was made under [issue #916](https://github.com/IronbellyOrg/IronClaude/issues/916) once issue #932 was done (PR #983).
diff --git a/src/superclaude/cli/review/decide/pipeline/quick.py b/src/superclaude/cli/review/decide/pipeline/quick.py
index 99698df09..68ef1a380 100644
--- a/src/superclaude/cli/review/decide/pipeline/quick.py
+++ b/src/superclaude/cli/review/decide/pipeline/quick.py
@@ -328,7 +328,7 @@ def _transcript(marker: str) -> list[dict[str, Any]] | None:
 
 
 def _proxy_slice(start: datetime, end: datetime) -> str | None:
-    """The request and response lines of the proxy log in the call's time window."""
+    """The request, response and agent lines of the proxy log in the call's time window."""
     log = Path(
         os.environ.get("GW_PROXY_LOGFILE")
         or Path.home() / ".cache" / "ccsession" / "proxy.log"
@@ -345,7 +345,14 @@ def _proxy_slice(start: datetime, end: datetime) -> str | None:
                     encoding="utf-8", errors="replace"
                 ).splitlines()
                 if low <= ln[:19] <= high
-                and (" REQUEST alias=" in ln or " RESPONSE backend served " in ln)
+                and any(
+                    kind in ln
+                    for kind in (
+                        " REQUEST alias=",
+                        " RESPONSE backend served ",
+                        " AGENT asked=",
+                    )
+                )
             ]
     return "".join(ln + "\n" for ln in lines) or None
 
diff --git a/src/superclaude/skills/ccsession-tag/README.md b/src/superclaude/skills/ccsession-tag/README.md
index a60636e7e..09a649de4 100644
--- a/src/superclaude/skills/ccsession-tag/README.md
+++ b/src/superclaude/skills/ccsession-tag/README.md
@@ -753,7 +753,7 @@ sessions' pickers do not change. `CCSESSION_TIERS=0` turns tier mode off,
 starting and maximum growing park. These are process environment settings read
 when the shim starts, not tier settings in the workspace defaults file.
 `GW_PROXY_LOGFILE` overrides the default `${XDG_CACHE_HOME:-$HOME/.cache}/ccsession/proxy.log`.
-The log rotates at 5 MB with one older copy and records routing, error kind,
+The log rotates at 10 MB with one older copy and records routing, error kind,
 counts and parks, never credentials or request/reply bodies (except gateway
 error messages, with credential redaction). An unwritable log does not stop requests.
 `CCSESSION_COMPACT_WINDOW` / `CCSESSION_COMPACT_PCT` still override the
@@ -843,7 +843,7 @@ failure.
 | `CCSESSION_FAILS_BEFORE_SWITCH` | Consecutive server errors before switching (default 3) |
 | `CCSESSION_PARK_SECONDS`, `CCSESSION_PARK_MAX_SECONDS` | First and maximum temporary park in seconds (defaults 300 and 3600) |
 | `CCSESSION_FIRST_BYTE_TIMEOUT` | Wait for a streamed tier or named-model fallback reply to start before switching (default 300) |
-| `GW_PROXY_LOGFILE` | Override the kept log path (default cache `ccsession/proxy.log`, 5 MB plus one rotated copy) |
+| `GW_PROXY_LOGFILE` | Override the kept log path (default cache `ccsession/proxy.log`, 10 MB plus one rotated copy) |
 | `CC_SHIM_PORT` | Base shim port (default 4010). Show-all, a non-standard env file, tier settings from the shell, or a workspace owner name or roles (every Coder session) get base + an offset; an explicitly set port is used as-is |
 | `CCSESSION_COMPACT_WINDOW`, `CCSESSION_COMPACT_PCT` | Override the auto-compact window or percentage, in tier mode too |
 | `CCSESSION_GATEWAY_URL`, `CCSESSION_SHIM_URL` | Set by ccsession, not by you: a shim session exports the gateway its shim forwards to and the shim's own address. A `ccsession` started inside that session finds `ANTHROPIC_BASE_URL` equal to `CCSESSION_SHIM_URL` and forwards to `CCSESSION_GATEWAY_URL` instead, so one shim never forwards to another |
diff --git a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
index 52475a8a2..65be571dc 100755
--- a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
+++ b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
@@ -169,7 +169,7 @@ def audit(msg):
             with open(LOGFILE + ".lock", "a") as lockfile:
                 fcntl.flock(lockfile, fcntl.LOCK_EX)
                 handler = logging.handlers.RotatingFileHandler(
-                    LOGFILE, maxBytes=5 * 1024 * 1024, backupCount=1, encoding="utf-8"
+                    LOGFILE, maxBytes=10 * 1024 * 1024, backupCount=1, encoding="utf-8"
                 )
                 try:
                     handler.emit(logging.makeLogRecord({"msg": line}))
@@ -592,6 +592,7 @@ class _FirstByteResponse(http.client.HTTPResponse):
 class Handler(http.server.BaseHTTPRequestHandler):
     protocol_version = "HTTP/1.0"  # close-delimited => trivial streaming
     server_version = "gw-alias-proxy/1.0"
+    _asked = ""  # the model name the current request named, for its AGENT line
 
     def log_message(self, fmt, *args):
         # BaseHTTPRequestHandler includes the raw URL (possibly credentials in
@@ -607,6 +608,12 @@ class Handler(http.server.BaseHTTPRequestHandler):
                     text = text.replace(value[7:], "<REDACTED>")
         return text
 
+    def _log_names(self, name):
+        """(model name, agent id) of this request, safe for a log line or a reply."""
+        asked = re.sub(r"[^A-Za-z0-9._\[\]-]", "", name)[:128]
+        agent_id = self.headers.get("x-claude-code-agent-id") or ""
+        return asked, re.sub(r"[^A-Za-z0-9_-]", "", agent_id)[:64] or "-"
+
     def _fwd_headers(self):
         h = {}
         for k, v in self.headers.items():
@@ -675,6 +682,7 @@ class Handler(http.server.BaseHTTPRequestHandler):
         tier_name = ""
         stand_in = ""
         obj = None
+        self._asked = ""
         # Claude Code sets this header on every request an agent makes (observed
         # 2026-12-01, .dev/research/932-agent-origin-20261201/) and on no other.
         # A header is not authentication: a person could send it, which gives
@@ -686,6 +694,7 @@ class Handler(http.server.BaseHTTPRequestHandler):
                 m = obj.get("model") if isinstance(obj, dict) else None
                 if isinstance(m, str):
                     m = re.sub(r"\[1m\]$", "", m)
+                    self._asked = m
                 tier = (
                     m[len(TIER_PREFIX) :]
                     if isinstance(m, str) and m.startswith(TIER_PREFIX)
@@ -733,9 +742,7 @@ class Handler(http.server.BaseHTTPRequestHandler):
         """A family or slot name, resolved from one reading of the settings."""
         rules = curation(agent)
         # Request text goes into the log and the reply: safe characters only.
-        asked = re.sub(r"[^A-Za-z0-9._\[\]-]", "", name)[:128]
-        agent_id = self.headers.get("x-claude-code-agent-id") or ""
-        agent_id = re.sub(r"[^A-Za-z0-9_-]", "", agent_id)[:64] or "-"
+        asked, agent_id = self._log_names(name)
         tag = f"asked={asked} agent={agent_id}"
         try:
             # An empty tier list must not reach the lookup: it would name the
@@ -1094,28 +1101,41 @@ class Handler(http.server.BaseHTTPRequestHandler):
         sniff = b""
         found = False
         served = ""
-        while True:
-            # read1: hand over whatever has arrived, however small (a lone
-            # keep-alive or thinking event), instead of waiting for 8 KB.
-            chunk = resp.read1(8192)
-            if not chunk:
-                break
-            if not found and len(sniff) < 8192:
-                sniff += chunk
-                mm = re.search(rb'"model"\s*:\s*"([^"]+)"', sniff)
-                if mm:
-                    served = self._redact_credentials(
-                        mm.group(1).decode("utf-8", "replace")
-                    )
-                    found = True
-            try:
-                self.wfile.write(chunk)
-                self.wfile.flush()
-            except BrokenPipeError:
-                break
-        # File logging never precedes forwarding the first streamed bytes.
-        if served:
-            audit(f"RESPONSE backend served model={served}")
+        try:
+            while True:
+                # read1: hand over whatever has arrived, however small (a lone
+                # keep-alive or thinking event), instead of waiting for 8 KB.
+                chunk = resp.read1(8192)
+                if not chunk:
+                    break
+                if not found and len(sniff) < 8192:
+                    sniff += chunk
+                    mm = re.search(rb'"model"\s*:\s*"([^"]+)"', sniff)
+                    if mm:
+                        served = self._redact_credentials(
+                            mm.group(1).decode("utf-8", "replace")
+                        )
+                        found = True
+                try:
+                    self.wfile.write(chunk)
+                    self.wfile.flush()
+                except BrokenPipeError:
+                    break
+            # File logging never precedes forwarding the first streamed bytes.
+            if served:
+                audit(f"RESPONSE backend served model={served}")
+        finally:
+            # One self-contained line per answered agent request: who asked and
+            # which model answered, also when the reply breaks off partway. A
+            # token count names no model, so it writes none.
+            if (
+                (self.headers.get("x-claude-code-agent-id") or "").strip()
+                and status < 400
+                and urllib.parse.urlsplit(self.path).path.endswith("/v1/messages")
+            ):
+                asked, agent_id = self._log_names(self._asked)
+                model = re.sub(r"\s", "", served)[:128] or "unknown"
+                audit(f"AGENT asked={asked or '-'} agent={agent_id} served={model}")
         return served
 
 
diff --git a/tests/review/decide/test_quick_pipeline.py b/tests/review/decide/test_quick_pipeline.py
index 6d228c1ea..f728a6272 100644
--- a/tests/review/decide/test_quick_pipeline.py
+++ b/tests/review/decide/test_quick_pipeline.py
@@ -457,10 +457,12 @@ def test_a_rows_tokens_time_and_served_model_come_from_the_transcript_and_log(
     picker = pf.picker_of(AGENTS / f"{panel_seat(path)}.md")
     (tmp_path / "proxy.log").write_text(
         f"{sent} REQUEST alias={picker} -> real={model}\n"
+        f"{got} AGENT asked={picker} agent=1 served={model}\n"
         f"{got} RESPONSE backend served model={model}\n"
     )
     assert finish(path).exit_code == 0
     (row,) = lines(path, "models.jsonl")
+    assert " AGENT asked=" in Path(row["log_slice"]).read_text()
     assert (row["tokens_in"], row["tokens_cache_read"]) == (10, 20)
     assert (row["tokens_cache_write"], row["tokens_out"]) == (30, 40)
     assert row["wall_s"] == 7.5
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index 7815abc4f..dda057a15 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -896,6 +896,16 @@ class StandInGateway:
                     if step[0] == "pause-stream":
                         self.wfile.write(rest)
                     return
+                if step and step[0] == "cut-chunked":
+                    # One whole chunk, then a close without the last chunk:
+                    # reading on raises in the proxy.
+                    self.send_response(200)
+                    self.send_header("Content-Type", "text/event-stream")
+                    self.send_header("Transfer-Encoding", "chunked")
+                    self.end_headers()
+                    data = OK_SSE % req["model"].encode()
+                    self.wfile.write(b"%x\r\n%s\r\n" % (len(data), data))
+                    return
                 if step is None:
                     self.send_response(200)
                     self.send_header("Content-Type", "text/event-stream")
@@ -4257,11 +4267,11 @@ def test_kept_log_defaults_rotates_and_excludes_request_secrets(
     assert private not in text and "Authorization" not in text and "Bearer" not in text
     monkeypatch.setenv("GW_PROXY_LOGFILE", str(tmp_path / "rotate.log"))
     module = runpy.run_path(str(SKILL_DIR / "local-gateway-alias-proxy.py"))
-    for _ in range(650):
+    for _ in range(1300):
         module["audit"]("rotation " + "x" * 8192)
     rotated = tmp_path / "rotate.log.1"
-    assert rotated.exists() and rotated.stat().st_size <= 5 * 1024 * 1024
-    assert (tmp_path / "rotate.log").stat().st_size <= 5 * 1024 * 1024
+    assert 5 * 1024 * 1024 < rotated.stat().st_size <= 10 * 1024 * 1024
+    assert (tmp_path / "rotate.log").stat().st_size <= 10 * 1024 * 1024
     assert not (tmp_path / "rotate.log.2").exists()
 
 
@@ -5010,3 +5020,104 @@ def test_model_resolve_keeps_a_name_that_only_looks_like_a_stand_in(
     captured = capsys.readouterr()
     assert "PROFILE_MODEL=claude-gw-t1-mini\n" in captured.out
     assert "not in any tier" in captured.err
+
+
+# ---- issue 1720: one AGENT line for each answered agent request ----
+
+
+def _agent_lines(log: Path) -> list:
+    """The AGENT lines of the proxy's log, without the time stamp."""
+    return [
+        "AGENT " + line.split(" AGENT ", 1)[1]
+        for line in log.read_text().splitlines()
+        if " AGENT " in line
+    ]
+
+
+@pytest.mark.parametrize(
+    ("asked", "served"),
+    [
+        ("claude-gw-tier4", "gpt-6-luna"),  # tier
+        ("claude-gw-kimi-k3", "kimi-k3"),  # named
+        ("claude-haiku-5-5", "claude-haiku-5-5"),  # native
+        ("claude-gw-current-claude-haiku", "claude-haiku-5-5"),  # stand-in
+    ],
+)
+def test_an_answered_agent_request_writes_one_agent_line(shim, asked, served):
+    gateway, start, log = shim
+    base = start()
+    assert _ask(base, f"{asked}[1m]", headers=AGENT)[0] == 200
+    assert _agent_lines(log) == [
+        f"AGENT asked={asked} agent=a1b2c3d4e5f60718 served={served}"
+    ]
+
+
+def test_each_request_of_an_agent_writes_its_own_line(shim) -> None:
+    gateway, start, log = shim
+    base = start()
+    for _ in range(3):
+        assert _ask(base, "claude-gw-tier4", headers=AGENT)[0] == 200
+    assert len(_agent_lines(log)) == 3
+
+
+@pytest.mark.parametrize("headers", [None, {"x-claude-code-agent-id": " "}])
+def test_no_agent_line_without_the_agent_header(shim, headers) -> None:
+    gateway, start, log = shim
+    base = start()
+    assert _ask(base, "claude-gw-tier4", headers=headers)[0] == 200
+    assert _agent_lines(log) == []
+
+
+def test_no_agent_line_for_a_token_count_or_a_refused_request(shim) -> None:
+    gateway, start, log = shim
+    gateway.script["claude-haiku-5-5"] = [(400, b'{"error": {"message": "no"}}')]
+    base = start()
+    assert _ask(base, "claude-haiku-5-5", headers=AGENT)[0] == 400
+    count = urllib.request.Request(
+        f"{base}/v1/messages/count_tokens",
+        data=json.dumps({"model": "claude-gw-kimi-k3", "messages": []}).encode(),
+        headers={"Content-Type": "application/json", "x-api-key": "test", **AGENT},
+        method="POST",
+    )
+    with urllib.request.urlopen(count, timeout=20) as reply:
+        reply.read()
+    assert _agent_lines(log) == []
+
+
+def test_the_agent_line_names_the_model_that_answered_after_a_switch(shim) -> None:
+    gateway, start, log = shim
+    gateway.script["claude-haiku-5-5"] = [COOLING]
+    base = start()
+    assert _ask(base, "claude-gw-t4model02", headers=AGENT)[0] == 200
+    assert _agent_lines(log) == [
+        "AGENT asked=claude-gw-t4model02 agent=a1b2c3d4e5f60718 served=muse-ember-1.1"
+    ]
+
+
+def test_header_and_model_name_cannot_imitate_another_log_line(shim) -> None:
+    gateway, start, log = shim
+    base = start()
+    assert (
+        _ask(
+            base,
+            "claude-haiku-5-5 REQUEST alias=x",
+            headers={"x-claude-code-agent-id": "a1 b2;c3" + "d" * 100},
+        )[0]
+        == 200
+    )
+    (line,) = _agent_lines(log)
+    agent = ("a1b2c3" + "d" * 100)[:64]
+    assert line.startswith(
+        f"AGENT asked=claude-haiku-5-5REQUESTaliasx agent={agent} served="
+    )
+    assert "REQUEST alias=" not in line and "RESPONSE backend served" not in line
+
+
+def test_a_reply_that_breaks_off_still_writes_the_agent_line(shim) -> None:
+    gateway, start, log = shim
+    gateway.script["claude-haiku-5-5"] = [("cut-chunked",)]
+    base = start()
+    assert _ask(base, "claude-haiku-5-5", headers=AGENT)[0] == 200
+    assert _agent_lines(log) == [
+        "AGENT asked=claude-haiku-5-5 agent=a1b2c3d4e5f60718 served=claude-haiku-5-5"
+    ]

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
index 8cb33a1eb..65be571dc 100755
--- a/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
+++ b/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py
@@ -1101,38 +1101,41 @@ class Handler(http.server.BaseHTTPRequestHandler):
         sniff = b""
         found = False
         served = ""
-        while True:
-            # read1: hand over whatever has arrived, however small (a lone
-            # keep-alive or thinking event), instead of waiting for 8 KB.
-            chunk = resp.read1(8192)
-            if not chunk:
-                break
-            if not found and len(sniff) < 8192:
-                sniff += chunk
-                mm = re.search(rb'"model"\s*:\s*"([^"]+)"', sniff)
-                if mm:
-                    served = self._redact_credentials(
-                        mm.group(1).decode("utf-8", "replace")
-                    )
-                    found = True
-            try:
-                self.wfile.write(chunk)
-                self.wfile.flush()
-            except BrokenPipeError:
-                break
-        # File logging never precedes forwarding the first streamed bytes.
-        if served:
-            audit(f"RESPONSE backend served model={served}")
-        # One self-contained line per answered agent request: who asked and which
-        # model answered. A token count names no model, so it writes none.
-        if (
-            (self.headers.get("x-claude-code-agent-id") or "").strip()
-            and status < 400
-            and urllib.parse.urlsplit(self.path).path.endswith("/v1/messages")
-        ):
-            asked, agent_id = self._log_names(self._asked)
-            model = re.sub(r"\s", "", served)[:128] or "unknown"
-            audit(f"AGENT asked={asked or '-'} agent={agent_id} served={model}")
+        try:
+            while True:
+                # read1: hand over whatever has arrived, however small (a lone
+                # keep-alive or thinking event), instead of waiting for 8 KB.
+                chunk = resp.read1(8192)
+                if not chunk:
+                    break
+                if not found and len(sniff) < 8192:
+                    sniff += chunk
+                    mm = re.search(rb'"model"\s*:\s*"([^"]+)"', sniff)
+                    if mm:
+                        served = self._redact_credentials(
+                            mm.group(1).decode("utf-8", "replace")
+                        )
+                        found = True
+                try:
+                    self.wfile.write(chunk)
+                    self.wfile.flush()
+                except BrokenPipeError:
+                    break
+            # File logging never precedes forwarding the first streamed bytes.
+            if served:
+                audit(f"RESPONSE backend served model={served}")
+        finally:
+            # One self-contained line per answered agent request: who asked and
+            # which model answered, also when the reply breaks off partway. A
+            # token count names no model, so it writes none.
+            if (
+                (self.headers.get("x-claude-code-agent-id") or "").strip()
+                and status < 400
+                and urllib.parse.urlsplit(self.path).path.endswith("/v1/messages")
+            ):
+                asked, agent_id = self._log_names(self._asked)
+                model = re.sub(r"\s", "", served)[:128] or "unknown"
+                audit(f"AGENT asked={asked or '-'} agent={agent_id} served={model}")
         return served
 
 
diff --git a/tests/unit/test_ccsession_tiers.py b/tests/unit/test_ccsession_tiers.py
index c43fb81e7..dda057a15 100644
--- a/tests/unit/test_ccsession_tiers.py
+++ b/tests/unit/test_ccsession_tiers.py
@@ -896,6 +896,16 @@ class StandInGateway:
                     if step[0] == "pause-stream":
                         self.wfile.write(rest)
                     return
+                if step and step[0] == "cut-chunked":
+                    # One whole chunk, then a close without the last chunk:
+                    # reading on raises in the proxy.
+                    self.send_response(200)
+                    self.send_header("Content-Type", "text/event-stream")
+                    self.send_header("Transfer-Encoding", "chunked")
+                    self.end_headers()
+                    data = OK_SSE % req["model"].encode()
+                    self.wfile.write(b"%x\r\n%s\r\n" % (len(data), data))
+                    return
                 if step is None:
                     self.send_response(200)
                     self.send_header("Content-Type", "text/event-stream")
@@ -5101,3 +5111,13 @@ def test_header_and_model_name_cannot_imitate_another_log_line(shim) -> None:
         f"AGENT asked=claude-haiku-5-5REQUESTaliasx agent={agent} served="
     )
     assert "REQUEST alias=" not in line and "RESPONSE backend served" not in line
+
+
+def test_a_reply_that_breaks_off_still_writes_the_agent_line(shim) -> None:
+    gateway, start, log = shim
+    gateway.script["claude-haiku-5-5"] = [("cut-chunked",)]
+    base = start()
+    assert _ask(base, "claude-haiku-5-5", headers=AGENT)[0] == 200
+    assert _agent_lines(log) == [
+        "AGENT asked=claude-haiku-5-5 agent=a1b2c3d4e5f60718 served=claude-haiku-5-5"
+    ]

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=docs/reference/model-aliases.md:274 anchor=src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1107 chk=n,y,n,n family=agent-line-cut-reply fix=narrow the sentence to requests whose reply the proxy finished relaying (or write the line in a `finally` around the relay loop) first=A1 origin=new: The new doc text says every answered agent request gets a line, but a 200 reply that breaks off partway gets none. The read at line 1107 raises an error, so the code after the loop never runs. I reproduced this with a fake server that closed its reply early: the client received status 200 and the proxy log stayed empty. The doc section just above counts a broken reply as answered.
Saved-probe re-check hit locations (may be empty): docs/reference/model-aliases.md:274, src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:1108 and :1128, tests/unit/test_ccsession_tiers.py:5025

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
