841623ccece3e3db4ab099f36471b1474418e6b8
Review one task for spec compliance.

Task brief: ## Task 2: Extract candidate asks from the frozen logs

Depends on: Task 1

Write a read-only script `.dev/issues/1298/coverage/extract.py` that, for each log in `selection.tsv`, lists every assistant message or tool call that precedes a human reply or the end of the session and that holds a candidate signal: a line starting `DECISION NEEDED:`, an `AskUserQuestion` tool use, a Bash `orchestration ask` call, a `Write` or `Edit` tool use whose `file_path` ends `.md`, or a question mark together with a decision keyword (`should I`, `do you want`, `which`, `approve`, `confirm`, `your call`, `decision`, `OQ`) in its last lines. Each entry carries a bounded excerpt (at most 1,500 characters), the record uuid, and the three assistant messages before the next human reply so a form the filter missed can still be seen. Output: five files `.dev/issues/1298/coverage/batch-1-candidates.jsonl` to `batch-5-candidates.jsonl`, ten logs per batch in `selection.tsv` order. The extractor is a superset filter and never judges. It opens every log in read mode only, reads only the bytes up to that log's frozen boundary in `selection.tsv`, and treats the boundary as the end of the log. Design section 3.7 step 2.

Acceptance criteria:
- Five batch files exist, each covering exactly ten logs of `selection.tsv`, and every entry has the log path, the record uuid and an excerpt of at most 1,500 characters.
- A second run produces identical files, and the SHA-256 of the frozen prefix of every selected log still equals its value in `selection.tsv` after the run.
- A check of the script source shows that it opens logs read-only and writes only under `.dev/issues/1298/coverage/`, and no entry comes from a byte past a frozen boundary.

AC ids (source order):
T2.AC1: Five batch files exist, each covering exactly ten logs of `selection.tsv`, and every entry has the log path, the record uuid and an excerpt of at most 1,500 characters.
T2.AC2: A second run produces identical files, and the SHA-256 of the frozen prefix of every selected log still equals its value in `selection.tsv` after the run.
T2.AC3: A check of the script source shows that it opens logs read-only and writes only under `.dev/issues/1298/coverage/`, and no entry comes from a byte past a frozen boundary.
Global constraints: ## Constraints

- Source design: `./source.md` (called "the design"). Section numbers in a task name its sections. The design builds on the recommended owner answers D1-a (six templates get the section) and D2-a (the rule lives in the Pragmatic output style plus the templates). The tasks that depend on those answers are marked "owner switch" so a different answer re-opens only them (design section 5). The pull request text must say the build assumed D1-a and D2-a.
- The shared ask module lives at `src/superclaude/cli/sweep/ask_format.py` and not under `src/superclaude/cli/asks/` (design DV-1): `src/superclaude/cli/asks/__init__.py` imports `commands`, which imports `superclaude.cli.sweep.probes`, which imports `sweep/asks.py`, so a sweep import of an asks-package module would be circular.
- Existing ask ids (`ask1:<session>:rec:<uuid>#<n>`, `ask1:<session>:tu:<tool use id>`), `store.payload_hash` (`src/superclaude/cli/asks/store.py:63-70`), the settle rules and the relay first line `[ASK-RELAY] <ask id>` stay byte-identical. New data is added in new fields outside the hash.
- Import rules that existing tests enforce and that this work keeps: `src/superclaude/cli/sweep/classify.py` and `report.py` import only `models` from the sweep package and may not import `os`, `subprocess`, `click` or `shutil` (`tests/sweep/test_classify.py:2384-2436`); the ask package may import only the names in `ASKS_MAY_IMPORT` (`tests/engine/test_import_boundaries.py:27-41`).
- Edit `src/superclaude/` and the tests only; the copies under `.claude/` are made by `make sync-dev` and are never staged. Stage the changed source and test files and the task package as usual; never stage `.claude/` and never stage `.dev/issues/`.
- Slice 0 reads private session logs read-only. Its working files (candidate excerpts, labels, summary) live under `.dev/issues/1298/coverage/`, which is never staged; only counts go into the pull request text, and only sanitised, secret-scanned examples go into the committed fixture.
- The hook ships in `warn` mode and this work never selects `enforce` and never writes the mode file. The probe of what the installed Claude Code sends to each hook event cannot run in this session, so every hook route is reported as unproven.
- The plugin mirror `plugins/superclaude/hooks/hooks.json` is not edited and the new hook script gets no plugin copy (design decision 12). Only the two closeout templates get plugin copies, because a test requires byte equality.
- Not in scope: the 11 other files that copy the old marker sentence, the issue templates `ISSUE-STANDARD.md`, `ISSUE-FULL.md`, `ISSUE-HANDOFF.md`, `ISSUE-BACKLOG.md`, `tests/skills/test_turn_end_marker.py`, any storage of asks and answers (issue 989), and the Decide request contract (issue 917).
- Allowed files for the whole change are listed in full in the final gate task; a path outside that list fails the gate.
Start sha: 841623ccece3e3db4ab099f36471b1474418e6b8
Diff against the start snapshot: diff --git a/.dev/issues/1298/coverage/extract.py b/.dev/issues/1298/coverage/extract.py
new file mode 100644
index 000000000..3db42920d
--- /dev/null
+++ b/.dev/issues/1298/coverage/extract.py
@@ -0,0 +1,181 @@
+"""Slice 0, step 2: list candidate asks in the frozen logs (a superset filter; it never judges).
+
+Read-only on the logs: every log is opened with mode 'rb' and read only up to its frozen boundary in selection.tsv; the
+boundary is treated as the end of the log. Writes only batch-1..5-candidates.jsonl (and extract-stats.json) beside this file.
+
+Run: uv run --no-project python -I .dev/issues/1298/coverage/extract.py
+"""
+import json
+import re
+import sys
+from pathlib import Path
+
+HERE = Path(__file__).resolve().parent
+MARKER = "DECISION NEEDED:"
+KEYWORDS = ("should i", "do you want", "which", "approve", "confirm", "your call", "decision")
+INJECTED = ("<system-reminder>", "<command-", "<local-command", "Stop hook feedback", "[Request interrupted", "Caveat:")
+NUDGES = {"continue", "go on", "keep going", "status", "?"}
+EXCERPT = 1500
+CTX = 400
+SECRET = re.compile(r"(sk-[A-Za-z0-9_-]{8,}|ghp_[A-Za-z0-9]{8,}|Bearer\s+[A-Za-z0-9._~+/=-]{8,}|[A-Za-z0-9+/_]{32,})")
+
+
+def clean(s, n):
+    s = SECRET.sub("<redacted>", s or "")
+    return s[:n]
+
+
+def read_rows():
+    rows = []
+    for line in (HERE / "selection.tsv").read_text(encoding="utf-8").splitlines():
+        if not line or line.startswith("#") or line.startswith("path\t"):
+            continue
+        p, size, b, digest = line.split("\t")
+        rows.append((p, int(b)))
+    return rows
+
+
+def records_of(path, boundary):
+    out = []
+    left = boundary
+    buf = b""
+    with open(path, "rb") as fh:
+        while left > 0:
+            blk = fh.read(min(1 << 20, left))
+            if not blk:
+                break
+            left -= len(blk)
+            buf += blk
+            parts = buf.split(b"\n")
+            buf = parts.pop()
+            for raw in parts:
+                if not raw.strip():
+                    continue
+                try:
+                    r = json.loads(raw)
+                except ValueError:
+                    continue
+                if isinstance(r, dict) and r.get("type") in ("assistant", "user") and isinstance(r.get("uuid"), str) and r["uuid"]:
+                    out.append(r)
+    return out
+
+
+def blocks(r):
+    m = r.get("message")
+    c = m.get("content") if isinstance(m, dict) else None
+    if isinstance(c, str):
+        return [{"type": "text", "text": c}]
+    if isinstance(c, list):
+        return [b for b in c if isinstance(b, dict)]
+    return []
+
+
+def text_of(r):
+    return "\n".join(b["text"] for b in blocks(r) if b.get("type") == "text" and isinstance(b.get("text"), str))
+
+
+def is_human(r):
+    if r.get("type") != "user" or r.get("isMeta"):
+        return False
+    if any(b.get("type") == "tool_result" for b in blocks(r)):
+        return False
+    t = text_of(r).strip()
+    if not t or t.startswith(INJECTED):
+        return False
+    return t.lower().rstrip(".!") not in NUDGES
+
+
+def decision_text(text):
+    lines = [ln for ln in text.splitlines() if ln.strip()][-5:]
+    tail = "\n".join(lines)
+    low = tail.lower()
+    return "?" in tail and (any(k in low for k in KEYWORDS) or re.search(r"\bOQ\b", tail) is not None)
+
+
+def entries_for(path, log_index, boundary):
+    recs = records_of(path, boundary)
+    n = len(recs)
+    next_h = [None] * n
+    nxt = None
+    for i in range(n - 1, -1, -1):
+        next_h[i] = nxt
+        if is_human(recs[i]):
+            nxt = i
+    last_text = {}
+    seg_texts = {}
+    for i, r in enumerate(recs):
+        if r["type"] == "assistant" and text_of(r).strip():
+            last_text[next_h[i]] = i
+            seg_texts.setdefault(next_h[i], []).append(i)
+    out = []
+    for i, r in enumerate(recs):
+        if r["type"] != "assistant":
+            continue
+        signals, excerpt = [], ""
+        for b in blocks(r):
+            if b.get("type") == "text" and isinstance(b.get("text"), str):
+                for j, ln in enumerate(b["text"].splitlines()):
+                    if ln.startswith(MARKER):
+                        signals.append("marker")
+                        excerpt = excerpt or "\n".join(b["text"].splitlines()[j:])
+                        break
+            elif b.get("type") == "tool_use":
+                name = b.get("name")
+                inp = b.get("input") if isinstance(b.get("input"), dict) else {}
+                if name == "AskUserQuestion":
+                    signals.append("selection")
+                    excerpt = excerpt or json.dumps(inp, ensure_ascii=False)
+                elif name == "Bash" and re.search(r"orchestration\s+ask", str(inp.get("command", ""))):
+                    signals.append("bash-ask")
+                    excerpt = excerpt or str(inp.get("command", ""))
+                elif name in ("Write", "Edit") and str(inp.get("file_path", "")).endswith(".md"):
+                    signals.append("write-md" if name == "Write" else "edit-md")
+                    body = inp.get("content") if name == "Write" else inp.get("new_string")
+                    excerpt = excerpt or (str(inp.get("file_path")) + "\n" + str(body or ""))
+        t = text_of(r)
+        if t.strip() and last_text.get(next_h[i]) == i and decision_text(t):
+            signals.append("decision-text")
+            excerpt = excerpt or t[-EXCERPT:]
+        if not signals:
+            continue
+        seg = seg_texts.get(next_h[i], [])
+        ctx = [clean(text_of(recs[k]).strip(), CTX) for k in seg[-3:]]
+        h = next_h[i]
+        out.append({
+            "log": path,
+            "log_index": log_index,
+            "uuid": r["uuid"],
+            "ts": r.get("timestamp"),
+            "signals": sorted(set(signals)),
+            "excerpt": clean(excerpt, EXCERPT),
+            "last_assistant_messages": ctx,
+            "next_human": ({"uuid": recs[h]["uuid"], "excerpt": clean(text_of(recs[h]).strip(), CTX)} if h is not None else None),
+        })
+    return out
+
+
+def main():
+    rows = read_rows()
+    stats = {"logs": len(rows), "per_batch": {}, "per_signal": {}, "logs_per_batch": {}}
+    for b in range(5):
+        chunk = rows[b * 10 : (b + 1) * 10]
+        entries = []
+        stats["logs_per_batch"][b + 1] = []
+        for k, (p, boundary) in enumerate(chunk):
+            got = entries_for(p, b * 10 + k + 1, boundary)
+            entries.extend(got)
+            stats["logs_per_batch"][b + 1].append({"log_index": b * 10 + k + 1, "boundary": boundary, "entries": len(got)})
+        with open(HERE / f"batch-{b + 1}-candidates.jsonl", "w", encoding="utf-8") as w:
+            for e in entries:
+                w.write(json.dumps(e, ensure_ascii=False, sort_keys=True) + "\n")
+        stats["per_batch"][b + 1] = len(entries)
+        for e in entries:
+            for s in e["signals"]:
+                stats["per_signal"][s] = stats["per_signal"].get(s, 0) + 1
+    with open(HERE / "extract-stats.json", "w", encoding="utf-8") as w:
+        json.dump(stats, w, indent=1, sort_keys=True)
+    print(json.dumps(stats, sort_keys=True))
+
+
+if __name__ == "__main__":
+    sys.exit(main())


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changes no repository symbol. The outputs batch-1-candidates.jsonl to batch-5-candidates.jsonl and extract-stats.json are large and are not in the diff above: read them under .dev/issues/1298/coverage/ to check the criteria (entry counts per batch are in extract-stats.json).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
