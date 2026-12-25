710c392b1860e868a2e7deb15a61db68fb811737
Review one task for spec compliance.

Task brief: 
## Task 2: Decide the served model from the agent's own lines

Depends on: Task 1

Add `served(log_text, agent_id, requested_model, picker_id)` to `src/superclaude/cli/review/decide/pipeline/models.py`. It takes every `AGENT asked=<name> agent=<id> served=<model>` line whose id equals `agent_id` exactly. The expected model is `requested_model`; when that equals `picker_id` (how `pipeline/quick.py:181` says no single model was asked for) it is the first known served model. Names compare with `_same_model`. In `pipeline/quick.py`, `_transcript` also returns the id from the file name `agent-<id>.jsonl`; a new `measure_agent(agent_id, picker_id, requested_model)` gives tokens, seconds and evidence, and `measure` (the quick path, caller `_close_call` near line 417) uses it. With no transcript, a call whose id the session passes still takes its evidence and log slice from the log, without tokens or seconds; on the quick path the id comes from the transcript file name, so that call stays `unknown`. The log slice becomes the lines holding ` agent=<id> ` from the log and its `.1` copy, with no time window. The log path follows `GW_PROXY_LOGFILE`, then `XDG_CACHE_HOME`, then `~/.cache`. An id outside `[A-Za-z0-9_-]{1,64}` is refused. `read_served` stays for the eval's test call (`eval/decide_arm.py`, `_smoke`, about line 581).

Acceptance criteria:
T2.AC1: With no line for the id: status `unknown`, proof `none`, no served model, and no fallback to the old rule.
T2.AC2: With any known model that is not the expected one: `substituted`, proof `gateway`, that model.
T2.AC3: Else with any `served=unknown`: `unknown`, proof `none`. Else: `served`, proof `gateway`.
T2.AC4: Tests in `tests/review/decide/test_models_writer.py` and `test_quick_pipeline.py` cover each row, two agents with mixed lines that are both `served`, an agent with three requests, and `haiku` as picker answered by a model with another name.
T2.AC5: `tests/review/decide/test_decide_arm.py` passes: a seat row still needs proof `gateway` (`eval/decide_arm.py:624-640`), so fake proxy logs used for quick cells carry `AGENT` lines.

Explicit instruction given with this run (coordinator note): never call GLM in a test; never switch live answering on; real paid Decide runs stay with the coordinator.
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
Start sha: 710c392b1860e868a2e7deb15a61db68fb811737
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/review/decide/pipeline/models.py b/src/superclaude/cli/review/decide/pipeline/models.py
index c9eab66af..91b44f59a 100644
--- a/src/superclaude/cli/review/decide/pipeline/models.py
+++ b/src/superclaude/cli/review/decide/pipeline/models.py
@@ -59,6 +59,8 @@ _STAMP = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\S*"
 _REQUEST = re.compile(rf"^{_STAMP} REQUEST alias=(\S+) -> real=(\S+)\s*$", re.M)
 _RESPONSE = re.compile(rf"^{_STAMP} RESPONSE backend served model=(.*?)[ \t\r]*$", re.M)
 _ONE_M = re.compile(r"\[1m\]$")
+_AGENT = re.compile(rf"^{_STAMP} AGENT asked=\S+ agent=(\S+) served=(\S+)\s*$", re.M)
+_AGENT_ID = re.compile(r"[A-Za-z0-9_-]{1,64}")
 _SLOT = re.compile(r"^T\d+[a-z]?Model\d+$")
 
 
@@ -385,6 +387,34 @@ def read_served(log_text: str, picker_id: str, requested_model: str) -> dict[str
     return result(served, "label-only" if tier else "gateway", status, "")
 
 
+def served(
+    log_text: str, agent_id: str, requested_model: str, picker_id: str
+) -> dict[str, Any]:
+    """Which model answered one agent's requests, from that agent's `AGENT` lines.
+
+    Every line with exactly this id counts and no other line is read. The expected model is the
+    requested one; a call that asked for no single model (`requested_model` is the picker id)
+    expects the first model a line names. `gateway` means the gateway reported it, no more."""
+    if not _AGENT_ID.fullmatch(agent_id):
+        raise LedgerError(
+            "bad_value", "an agent id is 1 to 64 letters, digits, `_` or `-`"
+        )
+    names = [m.group(2) for m in _AGENT.finditer(log_text) if m.group(1) == agent_id]
+    known = [name for name in names if name != "unknown"]
+    expected = requested_model
+    if requested_model == picker_id and known:
+        expected = known[0]
+    other = [name for name in known if not _same_model(expected, name)]
+    if other:
+        model, proof, status, reason = other[0], "gateway", "substituted", ""
+    elif not names or len(known) < len(names):
+        model, proof, status = None, "none", "unknown"
+        reason = "a reply named no model" if names else "no AGENT line for the agent id"
+    else:
+        model, proof, status, reason = known[0], "gateway", "served", ""
+    return {"served_model": model, "proof": proof, "status": status, "reason": reason}
+
+
 def price_usd(
     prices: dict[str, dict[str, float]] | None,
     model: str,
diff --git a/src/superclaude/cli/review/decide/pipeline/quick.py b/src/superclaude/cli/review/decide/pipeline/quick.py
index 68ef1a380..334c6eba5 100644
--- a/src/superclaude/cli/review/decide/pipeline/quick.py
+++ b/src/superclaude/cli/review/decide/pipeline/quick.py
@@ -32,7 +32,8 @@ import os
 import secrets
 import sys
 from collections import Counter
-from datetime import datetime, timedelta, timezone
+from collections.abc import Iterator
+from datetime import datetime, timezone
 from pathlib import Path
 from typing import Any
 
@@ -308,11 +309,21 @@ def _stamp(value: str) -> datetime:
     return datetime.fromisoformat(value.replace("Z", "+00:00"))
 
 
-def _transcript(marker: str) -> list[dict[str, Any]] | None:
-    """The lines of the one agent transcript whose prompt holds `marker`, else None."""
+def _transcripts(name: str) -> Iterator[Path]:
     base = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
+    return base.glob(f"projects/*/*/subagents/{name}")
+
+
+def _jsonl(path: Path) -> list[dict[str, Any]]:
+    text = path.read_text(encoding="utf-8", errors="replace")
+    return [json.loads(ln) for ln in text.splitlines() if ln]
+
+
+def _transcript(marker: str) -> tuple[str, list[dict[str, Any]]] | None:
+    """The agent id and lines of the one agent transcript whose prompt holds `marker`, else
+    None. The id is the one in the file name `agent-<id>.jsonl`."""
     found = []
-    for path in base.glob("projects/*/*/subagents/agent-*.jsonl"):
+    for path in _transcripts("agent-*.jsonl"):
         try:
             with open(path, encoding="utf-8", errors="replace") as fh:
                 first = json.loads(fh.readline())
@@ -320,48 +331,51 @@ def _transcript(marker: str) -> list[dict[str, Any]] | None:
             if not isinstance(content, str):
                 content = "".join(b.get("text", "") for b in content)
             if marker in content:
-                text = path.read_text(encoding="utf-8", errors="replace")
-                found.append([json.loads(ln) for ln in text.splitlines() if ln])
+                found.append((path.stem.removeprefix("agent-"), _jsonl(path)))
         except (OSError, ValueError, KeyError, TypeError, AttributeError):
             continue
     return found[0] if len(found) == 1 else None
 
 
-def _proxy_slice(start: datetime, end: datetime) -> str | None:
-    """The request, response and agent lines of the proxy log in the call's time window."""
-    log = Path(
-        os.environ.get("GW_PROXY_LOGFILE")
-        or Path.home() / ".cache" / "ccsession" / "proxy.log"
-    )
-    second = timedelta(seconds=1)
-    low = (start - second).astimezone().strftime("%Y-%m-%dT%H:%M:%S")
-    high = (end + second).astimezone().strftime("%Y-%m-%dT%H:%M:%S")
+def _named_transcript(agent_id: str) -> list[dict[str, Any]]:
+    """The lines of the one transcript of this agent; empty when there is none to trust."""
+    found = list(_transcripts(f"agent-{agent_id}.jsonl"))
+    try:
+        return _jsonl(found[0]) if len(found) == 1 else []
+    except (OSError, ValueError):
+        return []
+
+
+def _proxy_slice(agent_id: str) -> str | None:
+    """The proxy log's lines that name this agent, from the log and its rotated copy."""
+    named = os.environ.get("GW_PROXY_LOGFILE")
+    cache = os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache"
+    log = Path(named) if named else Path(cache) / "ccsession" / "proxy.log"
+    mark = f" agent={agent_id} "
     lines = []
     for path in (log.with_name(log.name + ".1"), log):
         if path.is_file():
-            lines += [
-                ln
-                for ln in path.read_text(
-                    encoding="utf-8", errors="replace"
-                ).splitlines()
-                if low <= ln[:19] <= high
-                and any(
-                    kind in ln
-                    for kind in (
-                        " REQUEST alias=",
-                        " RESPONSE backend served ",
-                        " AGENT asked=",
-                    )
-                )
-            ]
+            text = path.read_text(encoding="utf-8", errors="replace")
+            lines += [ln for ln in text.splitlines() if mark in ln]
     return "".join(ln + "\n" for ln in lines) or None
 
 
-def measure(marker: str, picker_id: str, requested_model: str) -> dict[str, Any]:
-    """The `models.finish` fields that describe one call: tokens, `wall_s`, served model."""
-    lines = _transcript(marker)
-    if not lines:
-        return {}
+def measure_agent(
+    agent_id: str,
+    picker_id: str,
+    requested_model: str,
+    lines: list[dict[str, Any]] | None = None,
+) -> dict[str, Any]:
+    """The `models.finish` fields of one agent's call: the served model and log slice from the
+    proxy log, and tokens and `wall_s` from its transcript when there is one."""
+    log = _proxy_slice(agent_id)
+    # refuses a bad id before it is used in a file name below
+    evidence = models.served(log or "", agent_id, requested_model, picker_id)
+    out: dict[str, Any] = {"call_evidence": evidence}
+    if log is not None:
+        out["log_slice"] = log
+    if lines is None:
+        lines = _named_transcript(agent_id)
     usage: dict[str, dict[str, Any]] = {}
     stamps = []
     for line in lines:
@@ -371,7 +385,6 @@ def measure(marker: str, picker_id: str, requested_model: str) -> dict[str, Any]
         if line.get("type") == "assistant" and isinstance(message, dict):
             if message.get("usage"):
                 usage[message.get("id")] = message["usage"]  # one entry per reply
-    out: dict[str, Any] = {}
     if usage:
         names = {
             "tokens_in": "input_tokens",
@@ -384,15 +397,20 @@ def measure(marker: str, picker_id: str, requested_model: str) -> dict[str, Any]
             for ours, theirs in names.items()
         }
     if stamps:
-        start, end = min(stamps), max(stamps)
-        out["wall_s"] = round((end - start).total_seconds(), 3)
-        log = _proxy_slice(start, end)
-        if log is not None:
-            out["log_slice"] = log
-            out["call_evidence"] = models.read_served(log, picker_id, requested_model)
+        out["wall_s"] = round((max(stamps) - min(stamps)).total_seconds(), 3)
     return out
 
 
+def measure(marker: str, picker_id: str, requested_model: str) -> dict[str, Any]:
+    """`measure_agent` for the call whose brief holds `marker`; nothing without its transcript,
+    because the quick path learns the agent id from the file name."""
+    found = _transcript(marker)
+    if found is None:
+        return {}
+    agent_id, lines = found
+    return measure_agent(agent_id, picker_id, requested_model, lines)
+
+
 # -------------------------------------------------------------------------- finish
 
 
diff --git a/tests/review/decide/test_models_writer.py b/tests/review/decide/test_models_writer.py
index b84591191..5c92a60fc 100644
--- a/tests/review/decide/test_models_writer.py
+++ b/tests/review/decide/test_models_writer.py
@@ -357,6 +357,75 @@ def test_a_tier_id_seat_gets_label_only_proof():
     )
 
 
+# ---- which model answered, by agent id ----
+
+
+def said(agent: str, model: str) -> str:
+    return f"2026-12-23T10:00:02 AGENT asked=claude-gw-glm-5.4 agent={agent} served={model}"
+
+
+def by_agent(*lines: str, agent: str = "a1", requested: str = "glm-5.4"):
+    got = ledger.served(log(*lines), agent, requested, "claude-gw-glm-5.4")
+    return got["served_model"], got["proof"], got["status"]
+
+
+def test_no_line_for_the_agent_id_is_unknown_with_no_fall_back_to_the_old_rule():
+    # REQ and RESP alone satisfy `read_served`; another agent's line is not this one's
+    for lines in ((), (REQ, RESP), (said("a10", "glm-5.4"), said("xa1", "glm-5.4"))):
+        assert by_agent(*lines) == (None, "none", "unknown")
+
+
+@pytest.mark.parametrize(
+    "models_said",
+    [
+        ["kimi-k3"],
+        ["glm-5.4", "kimi-k3"],
+        ["unknown", "kimi-k3"],
+        ["kimi-k3", "unknown"],
+    ],
+)
+def test_any_known_model_that_is_not_expected_is_substituted(models_said):
+    got = by_agent(*(said("a1", m) for m in models_said))
+    assert got == ("kimi-k3", "gateway", "substituted")
+
+
+def test_an_unnamed_reply_among_expected_ones_is_unknown():
+    got = by_agent(said("a1", "glm-5.4"), said("a1", "unknown"))
+    assert got == (None, "none", "unknown")
+
+
+def test_three_expected_requests_and_another_agents_lines_between_are_served():
+    lines = [said("a1", "glm-5.4"), said("b2", "kimi-k3")] * 3
+    assert by_agent(*lines) == ("glm-5.4", "gateway", "served")
+    assert by_agent(*lines, agent="b2", requested="kimi-k3") == (
+        "kimi-k3",
+        "gateway",
+        "served",
+    )
+
+
+@pytest.mark.parametrize(
+    "models_said,status",
+    [
+        (["claude-haiku-5-5", "claude-haiku-5-5"], "served"),
+        (["claude-haiku-5-5", "glm-5.4"], "substituted"),
+        (["unknown"], "unknown"),
+    ],
+)
+def test_a_call_that_asked_for_no_single_model_expects_the_first_one_named(
+    models_said, status
+):
+    text = log(*(said("a1", m) for m in models_said))
+    assert ledger.served(text, "a1", "haiku", "haiku")["status"] == status
+
+
+@pytest.mark.parametrize("agent", ["", "a 1", "../a", "a*", "a" * 65])
+def test_a_text_that_is_no_agent_id_is_refused(agent):
+    with pytest.raises(ledger.LedgerError) as exc:
+        ledger.served("", agent, "glm-5.4", "claude-gw-glm-5.4")
+    assert exc.value.token == "bad_value"
+
+
 def test_a_row_with_status_unknown_or_unserved_is_an_invalid_call(tmp_path):
     a = ledger.reserve(tmp_path, **base(card_ids=["a"]))
     b = ledger.reserve(tmp_path, **base(card_ids=["b"]))
diff --git a/tests/review/decide/test_quick_pipeline.py b/tests/review/decide/test_quick_pipeline.py
index f728a6272..4d7c4bef7 100644
--- a/tests/review/decide/test_quick_pipeline.py
+++ b/tests/review/decide/test_quick_pipeline.py
@@ -16,8 +16,8 @@ from click.testing import CliRunner
 
 from superclaude.cli.main import main
 from superclaude.cli.review.decide import contract
+from superclaude.cli.review.decide.pipeline import models, quick
 from superclaude.cli.review.decide.pipeline import preflight as pf
-from superclaude.cli.review.decide.pipeline import quick
 from superclaude.cli.review.decide.pipeline import resolve as rs
 
 ROOT = Path(__file__).resolve().parents[3]
@@ -474,6 +474,49 @@ def test_a_rows_tokens_time_and_served_model_come_from_the_transcript_and_log(
     assert read(path, "result.json")["invalid_calls"] == []
 
 
+def agent_line(agent: str, model: str) -> str:
+    return f"2026-12-23T10:00:05 AGENT asked=claude-gw-x agent={agent} served={model}\n"
+
+
+def test_two_seats_with_mixed_lines_are_each_served_by_their_own(repo, tmp_path):
+    path = make_request(repo, config="quick-duo")
+    calls = prepare(path)
+    answer(calls)
+    folder = tmp_path / "home/.claude/projects/p/s/subagents"
+    folder.mkdir(parents=True)
+    mixed = []
+    for agent, slot in (("a1", "quick"), ("b2", "peer1")):
+        (call,) = [c for c in calls if c["agent"] == panel_seat(path, slot)]
+        asked = {"message": {"content": Path(call["brief_path"]).read_text()}}
+        (folder / f"agent-{agent}.jsonl").write_text(json.dumps(asked) + "\n")
+        mixed.append(agent_line(agent, panel_model(path, slot)))
+    (tmp_path / "proxy.log").write_text("".join(mixed * 2))
+    assert finish(path).exit_code == 0
+    rows = lines(path, "models.jsonl")
+    assert [r["call_evidence"]["status"] for r in rows] == ["served", "served"]
+    assert read(path, "result.json")["invalid_calls"] == []
+
+
+def test_without_a_transcript_the_log_alone_decides_and_no_cost_is_claimed(
+    repo, tmp_path, monkeypatch
+):
+    # the default log place, and a rotated copy that holds two of the three lines
+    monkeypatch.delenv("GW_PROXY_LOGFILE")
+    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))
+    folder = tmp_path / "cache" / "ccsession"
+    folder.mkdir(parents=True)
+    (folder / "proxy.log.1").write_text(agent_line("a1", "glm-5.4") * 2)
+    (folder / "proxy.log").write_text(
+        agent_line("a1", "glm-5.4") + agent_line("a10", "kimi-k3")
+    )
+    got = quick.measure_agent("a1", "claude-gw-glm-5.4", "glm-5.4")
+    assert got["call_evidence"]["status"] == "served"
+    assert got["log_slice"] == agent_line("a1", "glm-5.4") * 3
+    assert "tokens" not in got and "wall_s" not in got
+    with pytest.raises(models.LedgerError):
+        quick.measure_agent("*", "claude-gw-glm-5.4", "glm-5.4")
+
+
 # ---- links are refused ----
 
 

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
