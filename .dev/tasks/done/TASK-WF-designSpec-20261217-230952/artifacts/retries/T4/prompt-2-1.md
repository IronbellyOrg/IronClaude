890a827ef3c4c6dcdcadfed324daebcb6da47e7a
Review one task for spec compliance.

Task brief: ## Task 4: Report the coverage numbers and the verdict on the bounded file scan

Depends on: Task 3

Write `.dev/issues/1298/coverage/summary.md` from the settled files: asks per form, misses per form and per route (a miss uses the definition of Task 1; the sweep's own detectors are applied to the records by running `detect_asks` from `src/superclaude/cli/sweep/asks.py` as it stands on the unedited tree, which is the baseline), grouping-lost count, heuristic precision and recall for the unmarked-ask heuristic of the hook (precision is the share of heuristic hits that are real asks, recall the share of unmarked asks that are hits), the share of real asks that the internal-code check (T8 in design section 3.1) would flag, and one verdict line: "FR-040 required" when an observed file-borne ask form is captured by neither an announcement nor a `Write`/`Edit` record, otherwise "FR-040 not required". Recompute the SHA-256 of the first boundary bytes of every selected log and compare with `selection.tsv`; a changed prefix hash fails the proof and the summary says so (a log that only grew past its boundary is not a change). Numbers are reported per form and per route; recall and false positives are never merged into one score.

Acceptance criteria:
- `summary.md` holds the per-form and per-route table, the precision and recall figures, the T8 flag share, the hash comparison result and the verdict line.
- Every observed form has a named capture route or an entry in a "failed criteria" list; there is no exemption list.
- The proof is reported as blocked (not passed) if a prefix hash changed.

AC ids (source order):
T4.AC1: `summary.md` holds the per-form and per-route table, the precision and recall figures, the T8 flag share, the hash comparison result and the verdict line.
T4.AC2: Every observed form has a named capture route or an entry in a "failed criteria" list; there is no exemption list.
T4.AC3: The proof is reported as blocked (not passed) if a prefix hash changed.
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
Start sha: 890a827ef3c4c6dcdcadfed324daebcb6da47e7a
Diff against the start snapshot: diff --git a/.dev/issues/1298/coverage/baseline.py b/.dev/issues/1298/coverage/baseline.py
new file mode 100644
index 000000000..ecbc4450a
--- /dev/null
+++ b/.dev/issues/1298/coverage/baseline.py
@@ -0,0 +1,207 @@
+"""Slice 0 baseline (plan Task 4). Read-only on the logs; writes only baseline-results.json and summary.md
+under .dev/issues/1298/coverage/. Runs detect_asks from src/superclaude/cli/sweep/asks.py as it stands.
+
+Method: each selected log is read up to its frozen boundary. Records are cut into exchanges at each
+person's reply (asks._is_human_reply). For each labelled ask, detect_asks is run over the records of its
+exchange up to and including the ask's record (the moment the ask is open), and the ask counts as
+detected when an ask with that record uuid comes back (one per marker line).
+"""
+import json, re, sys, collections, hashlib, datetime
+from pathlib import Path
+
+sys.path.insert(0, "/home/coder/workspaces/worktrees/IronClaude/issue-1298/src")
+from superclaude.cli.sweep import asks as A  # noqa: E402
+
+COV = Path("/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/issues/1298/coverage")
+T8 = re.compile(r"\b[A-Z]{1,4}-?\d{1,4}[a-z]?\b")
+KW = ("should i", "do you want", "which", "approve", "confirm", "your call", "decision")
+OQ = re.compile(r"\bOQ\b")
+
+
+def heuristic(text):
+    lines = [l for l in text.splitlines() if l.strip()][-3:]
+    tail = "\n".join(lines)
+    return "?" in tail and (any(k in tail.lower() for k in KW) or bool(OQ.search(tail)))
+
+
+def has_marker(text):
+    return any(l.startswith(A.MARKER) for l in text.splitlines())
+
+
+def t8_flag(text):
+    for m in T8.finditer(text):
+        if "(" not in text[m.end(): m.end() + 60]:
+            return True
+    return False
+
+
+def slim(o):
+    t = o.get("type")
+    if t not in ("assistant", "user") or not isinstance(o.get("uuid"), str) or not o["uuid"]:
+        return None
+    msg = o.get("message") or {}
+    c = msg.get("content")
+    cap = None if t == "assistant" else 400
+    if isinstance(c, str):
+        content = c if cap is None else c[:cap]
+    else:
+        content = []
+        for b in c if isinstance(c, list) else []:
+            if not isinstance(b, dict):
+                continue
+            bt = b.get("type")
+            if bt == "text" and isinstance(b.get("text"), str):
+                content.append({"type": "text", "text": b["text"] if cap is None else b["text"][:cap]})
+            elif bt == "tool_use":
+                inp = b.get("input") if isinstance(b.get("input"), dict) else {}
+                content.append({"type": "tool_use", "id": b.get("id"), "name": b.get("name"),
+                                "input": {k: (v[:6000] if isinstance(v, str) else v) for k, v in inp.items()
+                                          if k in ("command", "questions", "file_path", "content")}})
+            elif bt == "tool_result":
+                rc = b.get("content")
+                if isinstance(rc, list):
+                    rc = [{"type": "text", "text": p.get("text", "")[:1500]} for p in rc if isinstance(p, dict)]
+                elif isinstance(rc, str):
+                    rc = rc[:1500]
+                content.append({"type": "tool_result", "tool_use_id": b.get("tool_use_id"),
+                                "is_error": b.get("is_error"), "content": rc})
+    return {"type": t, "uuid": o["uuid"], "timestamp": o.get("timestamp"), "isMeta": o.get("isMeta"),
+            "message": {"content": content}}
+
+
+def parse_settled():
+    rows = []
+    for n in range(1, 6):
+        sec = None
+        for ln in (COV / f"batch-{n}-settled.md").read_text().splitlines():
+            if ln.startswith("## Asks the filter missed"):
+                sec = "missed"; continue
+            if ln.startswith("## Asks"):
+                sec = "ask"; continue
+            if ln.startswith("## "):
+                sec = None; continue
+            if sec and ln.startswith("| ") and not ln.startswith("| uuid"):
+                c = [x.strip() for x in ln.strip().strip("|").split("|")]
+                if re.fullmatch(r"[0-9a-f]{8}-[0-9a-f-]{27}", c[0]):
+                    rows.append({"batch": n, "src": sec, "uuid": c[0], "form": c[2], "route": c[3], "state": c[4],
+                                 "answered_by": c[5], "q": int(c[6]), "origin": c[7]})
+    return rows
+
+
+def load_sel():
+    sel = []
+    for ln in (COV / "selection.tsv").read_text().splitlines():
+        if ln.startswith("#") or not ln.strip():
+            continue
+        c = ln.split("\t")
+        if c[0] == "path":
+            continue
+        sel.append((c[0], int(c[2]), c[3]))
+    return sel
+
+
+def main():
+    rows = parse_settled()
+    by_uuid = collections.defaultdict(list)
+    for r in rows:
+        by_uuid[r["uuid"]].append(r)
+    sel = load_sel()
+    res = {}                      # uuid -> result dict
+    unlabelled = []               # sweep asks (exchange end) whose record is not a labelled ask
+    boundary_open = []            # (log index, ask uuid, kind) open at the boundary per detect_asks
+    final_hits, final_total = [], 0
+    heur_by_uuid = {}
+    multi_q = []
+    hash_rows = []
+    parse_time = lambda x: None  # noqa: E731
+    for li, (path, bound, sha) in enumerate(sel, 1):
+        with open(path, "rb") as f:
+            data = f.read(bound)
+        hash_rows.append((path, hashlib.sha256(data).hexdigest() == sha))
+        sid = Path(path).stem
+        recs = []
+        for line in data.split(b"\n"):
+            if not line.strip():
+                continue
+            try:
+                o = json.loads(line)
+            except Exception:
+                continue
+            s = slim(o)
+            if s:
+                recs.append(s)
+        idx = {r["uuid"]: k for k, r in enumerate(recs)}
+        human = [k for k, r in enumerate(recs) if A._is_human_reply(r)]
+        import bisect
+
+        def window_start(k):
+            j = bisect.bisect_left(human, k)
+            return (human[j - 1] + 1) if j else 0
+
+        def window_end(k):
+            j = bisect.bisect_right(human, k)
+            return human[j] if j < len(human) else len(recs)
+
+        # Stop-event proxy: assistant record with text, next record is not a continuing assistant or tool result
+        for k, r in enumerate(recs):
+            if r["type"] != "assistant":
+                continue
+            text = A._text_of(r)
+            if not text.strip():
+                continue
+            nxt = recs[k + 1] if k + 1 < len(recs) else None
+            final = nxt is None or (nxt["type"] == "user" and not any(b.get("type") == "tool_result" for b in A._blocks(nxt)))
+            hit = heuristic(text)
+            heur_by_uuid[r["uuid"]] = (hit, final, has_marker(text))
+            if final and not has_marker(text):
+                final_total += 1
+                if hit:
+                    final_hits.append(r["uuid"])
+        # per labelled ask in this log
+        for u, k in ((u, idx[u]) for u in by_uuid if u in idx):
+            s0 = window_start(k)
+            e = window_end(k)
+            got = [a for a in A.detect_asks(recs[s0:k + 1], sid, parse_time) if a.record_uuid == u]
+            exch = A.detect_asks(recs[s0:e], sid, parse_time)
+            res[u] = {"log": li, "found": True,
+                      "detected": len(got), "kinds": sorted({a.kind for a in got}),
+                      "exchange_kinds": sorted({a.kind for a in exch}), "exchange_n": len(exch),
+                      "t8": [t8_flag(a.question + "\n" + "\n".join(d for _, d in a.options)) for a in got]}
+            # T8 over the record's own ask text for every labelled ask: a Write's content, else the tail of the message
+            wr = [(b.get("input") or {}).get("content", "") for b in A._blocks(recs[k])
+                  if b.get("type") == "tool_use" and b.get("name") == "Write"]
+            res[u]["t8_rec"] = t8_flag(("\n".join(wr) if wr else A._text_of(recs[k])[-2500:])[:6000])
+            res[u]["t8_rec_source"] = "write-content" if wr else "message-tail"
+            # grouping lost: selection with several questions
+            for b in A._blocks(recs[k]):
+                if b.get("type") == "tool_use" and b.get("name") == "AskUserQuestion":
+                    qs = (b.get("input") or {}).get("questions")
+                    if isinstance(qs, list) and len(qs) > 1:
+                        multi_q.append((u, len(qs)))
+        # exchange ends: asks the sweep reports that no reader labelled
+        starts = sorted({0} | {h + 1 for h in human})
+        for s0 in starts:
+            e = window_end(s0) if s0 < len(recs) else s0
+            if s0 >= len(recs) or e <= s0:
+                continue
+            for a in A.detect_asks(recs[s0:e], sid, parse_time):
+                if a.record_uuid not in by_uuid:
+                    unlabelled.append((li, a.record_uuid, a.kind))
+        # open at boundary
+        tail_start = (human[-1] + 1) if human else 0
+        for a in A.detect_asks(recs[tail_start:], sid, parse_time):
+            boundary_open.append((li, a.record_uuid, a.kind))
+        print(f"log {li}/50 records={len(recs)} exchanges={len(human)+1}", file=sys.stderr, flush=True)
+    out = {"results": res, "unlabelled": unlabelled, "boundary_open": boundary_open,
+           "final_total": final_total, "final_hits": final_hits,
+           "heur": {u: v for u, v in heur_by_uuid.items() if u in by_uuid or u in set(final_hits)},
+           "multi_q": multi_q, "hash_unchanged": [h for _, h in hash_rows], "hash_paths": [p for p, _ in hash_rows]}
+    import os
+    outdir = Path(os.environ.get("OUT", str(COV)))
+    outdir.mkdir(parents=True, exist_ok=True)
+    (outdir / "baseline-results.json").write_text(json.dumps(out, indent=1))
+    print("done", len(res), "labelled asks found of", len(by_uuid), file=sys.stderr)
+
+
+if __name__ == "__main__":
+    main()
diff --git a/.dev/issues/1298/coverage/summary.md b/.dev/issues/1298/coverage/summary.md
new file mode 100644
index 000000000..758de156f
--- /dev/null
+++ b/.dev/issues/1298/coverage/summary.md
@@ -0,0 +1,134 @@
+# Slice 0 summary: coverage of asks in 50 frozen session logs
+
+Working file, never staged. Frozen at 2026-12-17T23:21:03Z; eligible logs at freeze: 2387. Ten reader agents (two per batch of ten logs) labelled the candidate asks; the coordinator settled every disagreement from log text inside the frozen boundary (`batch-<n>-settled.md`). Baseline detection is `detect_asks` from `src/superclaude/cli/sweep/asks.py` on the unedited tree, run by `baseline.py` over each labelled ask's exchange up to and including the ask's record (the moment the ask is open).
+
+## 1. Hash comparison (proof state)
+
+- Prefix SHA-256 recomputed from the first boundary bytes of every selected log at read time: 50 of 50 equal `selection.tsv`.
+- `select.py --verify`: `rows=50 prefix_changed=0 grown_past_boundary=6` (a log that only grew past its boundary is not a change).
+- Proof state: **PASSED**.
+
+## 2. Asks and misses per form
+
+`asks` counts questions (one record can hold several); `rows` counts settled rows. The miss columns are the Task 1 kinds the baseline can measure: **not reported** (a labelled ask `detect_asks` does not return; for a form with no detector, every ask), **invented** (`detect_asks` returns an ask no reader labelled), **wrongly settled** (the readers say open, the sweep settles it). Forms with no detector show `-` where a kind cannot occur.
+
+| form | rows | asks | answered | open | reported | not reported | invented | wrongly settled |
+|---|---|---|---|---|---|---|---|---|
+| marker | 65 | 78 | 65 | 13 | 78 | 0 | 0 | 3 |
+| selection | 9 | 9 | 9 | 0 | 9 | 0 | 0 | 0 |
+| dispatch | 8 | 8 | 8 | 0 | 8 | 0 | 2 | 0 |
+| announced-file-ask | 3 | 3 | 2 | 1 | 0 | 3 | - | - |
+| unannounced-write | 6 | 6 | 3 | 3 | 0 | 6 | - | - |
+| unmarked-chat | 129 | 129 | 100 | 29 | 0 | 129 | - | - |
+| **all** | 220 | 233 | 187 | 46 | 95 | 138 | 2 | 3 |
+
+Of the 138 asks of forms with no detector, 3 sit in an exchange where `detect_asks` reports some other ask; that ask is not shown to be the same decision, so they stay counted as not reported.
+
+## 3. Asks and misses per route tag
+
+The route tag is the one the readers settled on: the three existing detectors, the new `Write`/`Edit` route of Task 18, the hook heuristic, or none. The `heuristic hits` column is measured, not tagged: asks whose record the hook heuristic of section 5 flags, whatever the tag says.
+
+| route tag | asks | reported | not reported | invented | wrongly settled | heuristic hits | note |
+|---|---|---|---|---|---|---|---|
+| sweep-marker | 79 | 78 | 1 | 0 | 3 | 0 | existing detector |
+| sweep-selection | 9 | 9 | 0 | 0 | 0 | 0 | existing detector |
+| sweep-dispatch | 8 | 8 | 0 | 2 | 0 | 0 | existing detector |
+| sweep-file-write | 8 | 0 | 8 | - | - | 0 | new route (Task 18), not built on this tree |
+| hook-heuristic | 15 | 0 | 15 | - | - | 7 | logs only, never relays |
+| none | 114 | 0 | 114 | - | - | 5 | captured by no route as labelled |
+
+## 4. Misses by kind (definition of `miss-definition.md`)
+
+| miss kind | count | status |
+|---|---|---|
+| labelled ask the sweep does not report | 138 | measured: 0 of the three detector forms, 138 of forms with no detector |
+| invented ask | 2 | measured (4.3) |
+| incorrectly settled ask | 3 | measured (4.4); the reverse (reported open, readers say answered): 0 |
+| incorrect merge | 0 | measured for a marker that repeats a Bash ask of its exchange; one ask reported as two is not measurable (the baseline has no repair link) |
+| dropped option or required field | not measured | the unedited `AskEvidence` carries no category, evidence or recommendation field, so every ask loses those by construction; option loss is measured by the replay of Task 22 |
+| grouping lost (not a miss) | 0 | multi-question `AskUserQuestion` records among the labelled asks |
+| incomplete coverage reported as complete | not measured | `has_human_reply` on a cut tail is pinned by the golden test of Task 15 |
+
+### 4.1 Labelled asks the sweep does not report, per form and route
+
+| form | route tag | asks not reported | records |
+|---|---|---|---|
+| announced-file-ask | sweep-file-write | 3 | all 3 (no detector for this form) |
+| unannounced-write | sweep-file-write | 5 | all 5 (no detector for this form) |
+| unannounced-write | sweep-marker | 1 | all 1 (no detector for this form) |
+| unmarked-chat | hook-heuristic | 15 | all 15 (no detector for this form) |
+| unmarked-chat | none | 114 | all 114 (no detector for this form) |
+
+### 4.2 Forms the baseline has no detector for
+
+| form | asks | asks whose exchange holds some other sweep ask (not proven to be the same decision) |
+|---|---|---|
+| announced-file-ask | 3 | 1 |
+| unannounced-write | 6 | 1 |
+| unmarked-chat | 129 | 1 |
+
+### 4.3 Reported but not labelled (invented asks)
+
+`detect_asks` over every exchange of the 50 logs returned 2 record(s) that no reader labelled as an ask: {'dispatch': 2} (records 8d8396b8, e60bcca7). They are Bash `orca orchestration ask` calls that the launch guard blocked (the tool result is an error from the guard hook), so no question reached a person; the sweep still reports them because a blocked call's error result is not an answer.
+
+### 4.4 Settlement at the boundary
+
+- Open at the boundary by `detect_asks` (marker, selection, dispatch): 10 asks in 6 records. Open by the readers for the same three forms: 13 asks in 7 records.
+- Reported open, readers say answered: 0 (none).
+- Readers say open, the sweep settles them (any later person reply settles every earlier ask): 3 asks (41f028f8 x3).
+
+## 5. Heuristic precision and recall (unmarked-ask heuristic of the hook)
+
+Heuristic as designed (design section 3.5, FR-027): the last three non-blank lines of the final assistant message hold a `?` and one of `should i`, `do you want`, `which`, `approve`, `confirm`, `your call`, `decision`, `OQ` (case-insensitive; `OQ` as a whole word). Stop-event proxy: an assistant record with text whose next record is not a tool result or another assistant record. Messages with a marker line are left to the marker path.
+
+- Final messages without a marker in the 50 logs: 2915; heuristic hits: 16.
+- Precision: 12 of 16 hits are labelled asks = 0.75.
+- Recall: 12 of 129 unmarked asks (records) are heuristic hits = 0.09; 129 of them are final messages of a turn (the only ones a Stop hook sees).
+- Heuristic promotion bar in the design: precision 0.8 (design section 4, decision 7). Measured precision does not meet the bar.
+
+## 6. T8 flag share (internal code without a plain explanation)
+
+T8 as in the merged requirements: a token matching `\b[A-Z]{1,4}-?\d{1,4}[a-z]?\b` with no `(` within the next 60 characters. The share is taken over all real asks. Text measured: for a detected marker, selection or dispatch ask, the text `detect_asks` returned (marker body, selection question plus option descriptions, dispatch question); for every other ask, the last 2,500 characters of its message (unmarked chat) or the content of its `Write` (file asks).
+
+| asks | measured | flagged by T8 | share |
+|---|---|---|---|
+| detected marker, selection and dispatch asks | 95 | 17 | 0.18 |
+| unmarked-chat asks | 129 | 28 | 0.22 |
+| file asks | 9 | 8 | 0.89 |
+| **all real asks measured** | 233 | 53 | 0.23 |
+
+Real asks in the settled files: 233; measured above: 233; not measured: 0 (a detector-form ask the baseline did not return has no text to check).
+
+## 7. Capture route per observed form, and failed criteria
+
+| form | capture route | status |
+|---|---|---|
+| marker | sweep-marker | 78 of 78 reported by the baseline |
+| selection | sweep-selection | 9 of 9 reported by the baseline |
+| dispatch | sweep-dispatch | 8 of 8 reported by the baseline |
+| announced-file-ask | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree |
+| unannounced-write | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree |
+| unmarked-chat | hook-heuristic (logs only, never relays) | recall 12 of 129 records |
+
+Failed criteria (no exemption list):
+
+- announced-file-ask: 3 asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22
+- unannounced-write: 6 asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22
+- unmarked-chat: 129 asks have no relaying route; the heuristic logs 12 of 129 records and never relays (section 5)
+- marker: 3 asks the readers hold open are settled by the sweep after a later person reply (section 4.4)
+- dispatch: 2 Bash asks that never reached a person are reported as asks (section 4.3)
+
+## 8. Verdict on the bounded file scan (FR-040)
+
+Observed file-borne ask forms: announced-file-ask (3), unannounced-write (6); forms captured by neither an announcement nor a `Write`/`Edit` record: none.
+
+FR-040 not required
+
+Limit of that verdict: the extractor only listed `Write`/`Edit` of Markdown paths, `AskUserQuestion`, marker lines, Orca asks and decision-keyword messages, so a file ask written by a Bash heredoc or by a non-Markdown path would not have reached the readers. That form is unobserved, not shown absent.
+
+## 9. Other limits
+
+- The 50 logs include this run's own session log and logs of other projects; they are private working data (never staged, never quoted beyond short fragments).
+- The readers did not read every `Write`/`Edit` entry in full; they scanned them for ask content. Asks inside long ordinary documents can be missing from the labels.
+- Open rows were judged against every person reply inside the boundary, but a reply that settles a restated question without naming it is a judgement call; borderline rows are marked in the settled notes.
+- Heuristic and T8 figures use the definitions above; the keyword list and the T8 pattern are the design's own and are not tuned to these logs.
diff --git a/.dev/issues/1298/coverage/summary.py b/.dev/issues/1298/coverage/summary.py
new file mode 100644
index 000000000..fa23fa6a2
--- /dev/null
+++ b/.dev/issues/1298/coverage/summary.py
@@ -0,0 +1,263 @@
+"""Build .dev/issues/1298/coverage/summary.md from the settled files and baseline-results.json (plan Task 4).
+Read-only on everything except summary.md."""
+import sys, re, json, collections, subprocess, os
+from pathlib import Path
+sys.path.insert(0, str(Path(__file__).resolve().parent))
+COV = Path("/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/issues/1298/coverage")
+RES = Path(os.environ.get("RES", str(COV / "baseline-results.json")))
+from baseline import parse_settled  # noqa: E402
+
+rows = parse_settled()
+d = json.load(open(RES))
+res = d["results"]
+heur = d["heur"]
+by_uuid = collections.defaultdict(list)
+for r in rows:
+    by_uuid[r["uuid"]].append(r)
+all_rows = [r for rs in by_uuid.values() for r in rs]
+
+DETECTOR_FORMS = {"marker": "sweep-marker", "selection": "sweep-selection", "dispatch": "sweep-dispatch"}
+FILE_FORMS = ("announced-file-ask", "unannounced-write", "unannounced-edit")
+forms = ["marker", "selection", "dispatch", "announced-file-ask", "unannounced-write", "unannounced-edit",
+         "bash-or-script", "legacy-file-key", "unmarked-chat", "other"]
+
+# detections of a record go to its detector-form rows in row order
+for u, rs in by_uuid.items():
+    left = res.get(u, {}).get("detected", 0)
+    for r in rs:
+        r["det"] = 0
+        if r["form"] in DETECTOR_FORMS and u in res:
+            k = min(r["q"], left)
+            r["det"] = k
+            left -= k
+    for r in rs:
+        r["found"] = u in res
+        r["miss"] = r["q"] - r["det"]
+        hh = heur.get(r["uuid"], [False, False, False])
+        r["hit"] = bool(hh[0]) and not hh[2]   # the heuristic only runs on a message with no marker line
+
+# invented asks (reported by detect_asks, never labelled) and wrongly settled asks (readers open, sweep settles)
+inv_pairs = sorted({(u, k) for _, u, k in d["unlabelled"]})
+invented = collections.Counter(k for _, k in inv_pairs)
+sweep_open = collections.Counter(u for _, u, _ in d["boundary_open"])
+reader_open = collections.Counter()
+for r in all_rows:
+    if r["form"] in DETECTOR_FORMS and r["state"] != "answered":
+        reader_open[r["uuid"]] += r["q"]
+wrong = {u: c - sweep_open.get(u, 0) for u, c in reader_open.items() if c > sweep_open.get(u, 0)}
+rep_not_reader = {u: c for u, c in sweep_open.items() if u not in reader_open}
+for r in all_rows:
+    r["wrong"] = 0
+for u, c in wrong.items():
+    left = c
+    for r in by_uuid[u]:
+        if r["form"] in DETECTOR_FORMS and r["state"] != "answered" and left > 0:
+            k = min(r["q"], left); r["wrong"] = k; left -= k
+
+def q_sum(rs, pred=lambda r: True, key="q"):
+    return sum(r[key] for r in rs if pred(r))
+
+out = []
+w = out.append
+sel_rows = (COV / "selection.tsv").read_text().splitlines()
+eligible = next((l.split(":", 1)[1].strip() for l in sel_rows if "eligible" in l.lower() and ":" in l), "?")
+frozen = next((l.split(":", 1)[1].strip() for l in sel_rows if "frozen at" in l), "?")
+
+w("# Slice 0 summary: coverage of asks in 50 frozen session logs")
+w("")
+w(f"Working file, never staged. Frozen at {frozen}; eligible logs at freeze: {eligible}. Ten reader agents (two per batch of ten logs) labelled the candidate asks; the coordinator settled every disagreement from log text inside the frozen boundary (`batch-<n>-settled.md`). Baseline detection is `detect_asks` from `src/superclaude/cli/sweep/asks.py` on the unedited tree, run by `baseline.py` over each labelled ask's exchange up to and including the ask's record (the moment the ask is open).")
+w("")
+ok = sum(1 for x in d["hash_unchanged"] if x)
+tot = len(d["hash_unchanged"])
+ver = subprocess.run(["uv", "run", "--no-project", "python", "-I", str(COV / "select.py"), "--verify"], capture_output=True, text=True, cwd=str(COV))
+verline = (ver.stdout.strip().splitlines() or ["(no output)"])[-1]
+state = "PASSED" if (ok == tot and tot == 50 and "prefix_changed=0" in verline) else "BLOCKED"
+w("## 1. Hash comparison (proof state)")
+w("")
+w(f"- Prefix SHA-256 recomputed from the first boundary bytes of every selected log at read time: {ok} of {tot} equal `selection.tsv`.")
+w(f"- `select.py --verify`: `{verline}` (a log that only grew past its boundary is not a change).")
+w(f"- Proof state: **{state}**" + ("" if state == "PASSED" else " (a prefix hash changed or a log could not be verified: the proof is blocked, not passed)") + ".")
+w("")
+
+w("## 2. Asks and misses per form")
+w("")
+w("`asks` counts questions (one record can hold several); `rows` counts settled rows. The miss columns are the Task 1 kinds the baseline can measure: **not reported** (a labelled ask `detect_asks` does not return; for a form with no detector, every ask), **invented** (`detect_asks` returns an ask no reader labelled), **wrongly settled** (the readers say open, the sweep settles it). Forms with no detector show `-` where a kind cannot occur.")
+w("")
+w("| form | rows | asks | answered | open | reported | not reported | invented | wrongly settled |")
+w("|---|---|---|---|---|---|---|---|---|")
+for f in forms:
+    rs = [r for r in all_rows if r["form"] == f]
+    if not rs: continue
+    a = q_sum(rs)
+    if f in DETECTOR_FORMS:
+        w(f"| {f} | {len(rs)} | {a} | {q_sum(rs, lambda r: r['state']=='answered')} | {q_sum(rs, lambda r: r['state']!='answered')} | {q_sum(rs, key='det')} | {q_sum(rs, key='miss')} | {invented.get(f, 0)} | {q_sum(rs, key='wrong')} |")
+    else:
+        w(f"| {f} | {len(rs)} | {a} | {q_sum(rs, lambda r: r['state']=='answered')} | {q_sum(rs, lambda r: r['state']!='answered')} | 0 | {a} | - | - |")
+A_ = q_sum(all_rows)
+w(f"| **all** | {len(all_rows)} | {A_} | {q_sum(all_rows, lambda r: r['state']=='answered')} | {q_sum(all_rows, lambda r: r['state']!='answered')} | {q_sum(all_rows, key='det')} | {q_sum(all_rows, key='miss')} | {sum(invented.values())} | {q_sum(all_rows, key='wrong')} |")
+w("")
+fexch = sum(r["q"] for r in all_rows if r["form"] in FILE_FORMS + ("unmarked-chat",) and res.get(r["uuid"], {}).get("exchange_n", 0) > 0)
+w(f"Of the {q_sum(all_rows, lambda r: r['form'] not in DETECTOR_FORMS)} asks of forms with no detector, {fexch} sit in an exchange where `detect_asks` reports some other ask; that ask is not shown to be the same decision, so they stay counted as not reported.")
+w("")
+
+w("## 3. Asks and misses per route tag")
+w("")
+w("The route tag is the one the readers settled on: the three existing detectors, the new `Write`/`Edit` route of Task 18, the hook heuristic, or none. The `heuristic hits` column is measured, not tagged: asks whose record the hook heuristic of section 5 flags, whatever the tag says.")
+w("")
+w("| route tag | asks | reported | not reported | invented | wrongly settled | heuristic hits | note |")
+w("|---|---|---|---|---|---|---|---|")
+routes = collections.OrderedDict()
+for r in all_rows:
+    routes.setdefault(r["route"], []).append(r)
+inv_route = {"sweep-dispatch": invented.get("dispatch", 0), "sweep-marker": invented.get("marker", 0), "sweep-selection": invented.get("selection", 0)}
+notes = {"sweep-marker": "existing detector", "sweep-selection": "existing detector", "sweep-dispatch": "existing detector",
+         "sweep-file-write": "new route (Task 18), not built on this tree", "hook-heuristic": "logs only, never relays",
+         "none": "captured by no route as labelled"}
+for rt in ["sweep-marker", "sweep-selection", "sweep-dispatch", "sweep-file-write", "sweep-file-edit", "scan-only", "hook-heuristic", "none"]:
+    rs = routes.get(rt, [])
+    if not rs: continue
+    hits = q_sum(rs, lambda r: r["hit"])
+    w(f"| {rt} | {q_sum(rs)} | {q_sum(rs, key='det')} | {q_sum(rs, key='miss')} | {inv_route.get(rt, 0) if rt in inv_route else '-'} | {q_sum(rs, key='wrong') if rt in inv_route else '-'} | {hits} | {notes.get(rt, '')} |")
+w("")
+
+w("## 4. Misses by kind (definition of `miss-definition.md`)")
+w("")
+mer = [(u, r) for u, rs in by_uuid.items() for r in rs if r["form"] == "marker" and r["miss"] and "dispatch" in res.get(u, {}).get("exchange_kinds", [])]
+w("| miss kind | count | status |")
+w("|---|---|---|")
+w(f"| labelled ask the sweep does not report | {q_sum(all_rows, key='miss')} | measured: {q_sum(all_rows, lambda r: r['form'] in DETECTOR_FORMS, 'miss')} of the three detector forms, {q_sum(all_rows, lambda r: r['form'] not in DETECTOR_FORMS)} of forms with no detector |")
+w(f"| invented ask | {sum(invented.values())} | measured (4.3) |")
+w(f"| incorrectly settled ask | {q_sum(all_rows, key='wrong')} | measured (4.4); the reverse (reported open, readers say answered): {sum(rep_not_reader.values())} |")
+w(f"| incorrect merge | {len(mer)} | measured for a marker that repeats a Bash ask of its exchange; one ask reported as two is not measurable (the baseline has no repair link) |")
+w("| dropped option or required field | not measured | the unedited `AskEvidence` carries no category, evidence or recommendation field, so every ask loses those by construction; option loss is measured by the replay of Task 22 |")
+w("| grouping lost (not a miss) | " + str(len(d["multi_q"])) + " | multi-question `AskUserQuestion` records among the labelled asks |")
+w("| incomplete coverage reported as complete | not measured | `has_human_reply` on a cut tail is pinned by the golden test of Task 15 |")
+w("")
+w("### 4.1 Labelled asks the sweep does not report, per form and route")
+w("")
+w("| form | route tag | asks not reported | records |")
+w("|---|---|---|---|")
+agg = collections.defaultdict(lambda: [0, set()])
+for u, rs in by_uuid.items():
+    for r in rs:
+        if r["miss"]:
+            agg[(r["form"], r["route"])][0] += r["miss"]
+            agg[(r["form"], r["route"])][1].add(u[:8])
+for (f, rt), (c, us) in sorted(agg.items()):
+    recs_txt = ", ".join(sorted(us)) if f in DETECTOR_FORMS else f"all {c} (no detector for this form)"
+    w(f"| {f} | {rt} | {c} | {recs_txt} |")
+if not agg: w("| - | - | 0 | none |")
+w("")
+w("### 4.2 Forms the baseline has no detector for")
+w("")
+w("| form | asks | asks whose exchange holds some other sweep ask (not proven to be the same decision) |")
+w("|---|---|---|")
+for f in ["announced-file-ask", "unannounced-write", "unannounced-edit", "unmarked-chat", "other", "bash-or-script", "legacy-file-key"]:
+    rs = [r for r in all_rows if r["form"] == f]
+    if not rs: continue
+    w(f"| {f} | {q_sum(rs)} | {sum(r['q'] for r in rs if res.get(r['uuid'], {}).get('exchange_n', 0) > 0)} |")
+w("")
+w("### 4.3 Reported but not labelled (invented asks)")
+w("")
+uu = sorted({u[:8] for u, _ in inv_pairs})
+w(f"`detect_asks` over every exchange of the 50 logs returned {len(inv_pairs)} record(s) that no reader labelled as an ask: {dict(invented)} (records {', '.join(uu) or 'none'}). They are Bash `orca orchestration ask` calls that the launch guard blocked (the tool result is an error from the guard hook), so no question reached a person; the sweep still reports them because a blocked call's error result is not an answer.")
+w("")
+w("### 4.4 Settlement at the boundary")
+w("")
+w(f"- Open at the boundary by `detect_asks` (marker, selection, dispatch): {sum(sweep_open.values())} asks in {len(sweep_open)} records. Open by the readers for the same three forms: {sum(reader_open.values())} asks in {len(reader_open)} records.")
+w(f"- Reported open, readers say answered: {sum(rep_not_reader.values())} ({', '.join(u[:8] for u in rep_not_reader) or 'none'}).")
+w(f"- Readers say open, the sweep settles them (any later person reply settles every earlier ask): {sum(wrong.values())} asks ({', '.join(u[:8] + ' x' + str(c) for u, c in wrong.items()) or 'none'}).")
+w("")
+
+w("## 5. Heuristic precision and recall (unmarked-ask heuristic of the hook)")
+w("")
+w("Heuristic as designed (design section 3.5, FR-027): the last three non-blank lines of the final assistant message hold a `?` and one of `should i`, `do you want`, `which`, `approve`, `confirm`, `your call`, `decision`, `OQ` (case-insensitive; `OQ` as a whole word). Stop-event proxy: an assistant record with text whose next record is not a tool result or another assistant record. Messages with a marker line are left to the marker path.")
+w("")
+final_hits = set(d["final_hits"])
+ask_uuids = set(by_uuid)
+tp = len(final_hits & ask_uuids)
+w(f"- Final messages without a marker in the 50 logs: {d['final_total']}; heuristic hits: {len(final_hits)}.")
+w(f"- Precision: {tp} of {len(final_hits)} hits are labelled asks = {tp/len(final_hits):.2f}." if final_hits else "- Precision: no hits.")
+unm_u = sorted({r["uuid"] for r in all_rows if r["form"] == "unmarked-chat"})
+hit_u = [u for u in unm_u if heur.get(u, [False, False, False])[0] and not heur.get(u, [False, False, False])[2]]
+fin_u = [u for u in unm_u if heur.get(u, [False, False])[1]]
+w(f"- Recall: {len(hit_u)} of {len(unm_u)} unmarked asks (records) are heuristic hits = {len(hit_u)/max(1,len(unm_u)):.2f}; {len(fin_u)} of them are final messages of a turn (the only ones a Stop hook sees).")
+w(f"- Heuristic promotion bar in the design: precision 0.8 (design section 4, decision 7). Measured precision {'meets' if (final_hits and tp/len(final_hits) >= 0.8) else 'does not meet'} the bar.")
+w("")
+
+w("## 6. T8 flag share (internal code without a plain explanation)")
+w("")
+w("T8 as in the merged requirements: a token matching `\\b[A-Z]{1,4}-?\\d{1,4}[a-z]?\\b` with no `(` within the next 60 characters. The share is taken over all real asks. Text measured: for a detected marker, selection or dispatch ask, the text `detect_asks` returned (marker body, selection question plus option descriptions, dispatch question); for every other ask, the last 2,500 characters of its message (unmarked chat) or the content of its `Write` (file asks).")
+w("")
+w("| asks | measured | flagged by T8 | share |")
+w("|---|---|---|---|")
+tf_det = tn_det = 0
+for u, rs in by_uuid.items():
+    if any(r["form"] in DETECTOR_FORMS for r in rs) and u in res:
+        fl = res[u]["t8"]
+        tn_det += len(fl); tf_det += sum(1 for x in fl if x)
+unm = [r for r in all_rows if r["form"] == "unmarked-chat" and r["uuid"] in res]
+fil = [r for r in all_rows if r["form"] in FILE_FORMS and r["uuid"] in res]
+oth = [r for r in all_rows if r["form"] not in DETECTOR_FORMS and r["form"] not in FILE_FORMS and r["form"] != "unmarked-chat" and r["uuid"] in res]
+def t8sum(rs):
+    return q_sum(rs), sum(r["q"] for r in rs if res[r["uuid"]].get("t8_rec"))
+nu, fu = t8sum(unm); nf, ff = t8sum(fil); no, fo = t8sum(oth)
+rowsT8 = [("detected marker, selection and dispatch asks", tn_det, tf_det), ("unmarked-chat asks", nu, fu), ("file asks", nf, ff)]
+if no: rowsT8.append(("other asks", no, fo))
+for name, a, b in rowsT8:
+    w(f"| {name} | {a} | {b} | {b/max(1,a):.2f} |")
+ta = sum(a for _, a, _ in rowsT8); tb = sum(b for _, _, b in rowsT8)
+w(f"| **all real asks measured** | {ta} | {tb} | {tb/max(1,ta):.2f} |")
+w("")
+w(f"Real asks in the settled files: {A_}; measured above: {ta}; not measured: {A_ - ta} (a detector-form ask the baseline did not return has no text to check).")
+w("")
+
+w("## 7. Capture route per observed form, and failed criteria")
+w("")
+w("| form | capture route | status |")
+w("|---|---|---|")
+fails = []
+def cnt(f): return q_sum([r for r in all_rows if r["form"] == f])
+for f in forms:
+    c = cnt(f)
+    if not c: continue
+    if f in DETECTOR_FORMS:
+        det = q_sum([r for r in all_rows if r["form"] == f], key="det")
+        w(f"| {f} | {DETECTOR_FORMS[f]} | {det} of {c} reported by the baseline" + ("" if det == c else " (rest listed as failed criteria)") + " |")
+        if det < c: fails.append(f"{f}: {c-det} of {c} asks are not reported by `detect_asks` on the unedited tree (section 4.1)")
+    elif f in FILE_FORMS:
+        w(f"| {f} | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree |")
+        fails.append(f"{f}: {c} asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22")
+    elif f == "unmarked-chat":
+        w(f"| {f} | hook-heuristic (logs only, never relays) | recall {len(hit_u)} of {len(unm_u)} records |")
+        fails.append(f"unmarked-chat: {c} asks have no relaying route; the heuristic logs {len(hit_u)} of {len(unm_u)} records and never relays (section 5)")
+    else:
+        w(f"| {f} | none | failed criterion |")
+        fails.append(f"{f}: {c} asks have no capture route")
+if wrong: fails.append(f"marker: {sum(wrong.values())} asks the readers hold open are settled by the sweep after a later person reply (section 4.4)")
+if inv_pairs: fails.append(f"dispatch: {len(inv_pairs)} Bash asks that never reached a person are reported as asks (section 4.3)")
+w("")
+w("Failed criteria (no exemption list):")
+w("")
+for x in fails: w(f"- {x}")
+if not fails: w("- none")
+w("")
+
+fb = [f for f in ("bash-or-script", "legacy-file-key") if cnt(f)]
+observed_file = [f for f in FILE_FORMS if cnt(f)]
+w("## 8. Verdict on the bounded file scan (FR-040)")
+w("")
+w(f"Observed file-borne ask forms: {', '.join(f'{f} ({cnt(f)})' for f in observed_file) or 'none'}; forms captured by neither an announcement nor a `Write`/`Edit` record: {', '.join(fb) or 'none'}.")
+w("")
+w("FR-040 required" if fb else "FR-040 not required")
+w("")
+w("Limit of that verdict: the extractor only listed `Write`/`Edit` of Markdown paths, `AskUserQuestion`, marker lines, Orca asks and decision-keyword messages, so a file ask written by a Bash heredoc or by a non-Markdown path would not have reached the readers. That form is unobserved, not shown absent.")
+w("")
+w("## 9. Other limits")
+w("")
+w("- The 50 logs include this run's own session log and logs of other projects; they are private working data (never staged, never quoted beyond short fragments).")
+w("- The readers did not read every `Write`/`Edit` entry in full; they scanned them for ask content. Asks inside long ordinary documents can be missing from the labels.")
+w("- Open rows were judged against every person reply inside the boundary, but a reply that settles a restated question without naming it is a judgement call; borderline rows are marked in the settled notes.")
+w("- Heuristic and T8 figures use the definitions above; the keyword list and the T8 pattern are the design's own and are not tuned to these logs.")
+(COV / "summary.md").write_text("\n".join(out) + "\n")
+print("summary written", len(out), "lines; state", state)


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:20:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1298
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1298
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no symbol whose definition, signature or behaviour changed has a dependent outside the touched files. The task adds working files only; `detect_asks` and `_is_human_reply` in src/superclaude/cli/sweep/asks.py are read, not changed. The touched set also holds .dev/issues/1298/coverage/baseline-results.json (output of baseline.py, 215 labelled asks), which is not in the diff above because of its size; read it from the path when a claim needs it.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/issues/1298/coverage/baseline.py b/.dev/issues/1298/coverage/baseline.py
index 71245c70e..ecbc4450a 100644
--- a/.dev/issues/1298/coverage/baseline.py
+++ b/.dev/issues/1298/coverage/baseline.py
@@ -55,8 +55,8 @@ def slim(o):
             elif bt == "tool_use":
                 inp = b.get("input") if isinstance(b.get("input"), dict) else {}
                 content.append({"type": "tool_use", "id": b.get("id"), "name": b.get("name"),
-                                "input": {k: (v[:3000] if isinstance(v, str) else v) for k, v in inp.items()
-                                          if k in ("command", "questions", "file_path")}})
+                                "input": {k: (v[:6000] if isinstance(v, str) else v) for k, v in inp.items()
+                                          if k in ("command", "questions", "file_path", "content")}})
             elif bt == "tool_result":
                 rc = b.get("content")
                 if isinstance(rc, list):
@@ -167,6 +167,11 @@ def main():
                       "detected": len(got), "kinds": sorted({a.kind for a in got}),
                       "exchange_kinds": sorted({a.kind for a in exch}), "exchange_n": len(exch),
                       "t8": [t8_flag(a.question + "\n" + "\n".join(d for _, d in a.options)) for a in got]}
+            # T8 over the record's own ask text for every labelled ask: a Write's content, else the tail of the message
+            wr = [(b.get("input") or {}).get("content", "") for b in A._blocks(recs[k])
+                  if b.get("type") == "tool_use" and b.get("name") == "Write"]
+            res[u]["t8_rec"] = t8_flag(("\n".join(wr) if wr else A._text_of(recs[k])[-2500:])[:6000])
+            res[u]["t8_rec_source"] = "write-content" if wr else "message-tail"
             # grouping lost: selection with several questions
             for b in A._blocks(recs[k]):
                 if b.get("type") == "tool_use" and b.get("name") == "AskUserQuestion":
diff --git a/.dev/issues/1298/coverage/summary.md b/.dev/issues/1298/coverage/summary.md
index 2837e22a2..758de156f 100644
--- a/.dev/issues/1298/coverage/summary.md
+++ b/.dev/issues/1298/coverage/summary.md
@@ -8,55 +8,68 @@ Working file, never staged. Frozen at 2026-12-17T23:21:03Z; eligible logs at fre
 - `select.py --verify`: `rows=50 prefix_changed=0 grown_past_boundary=6` (a log that only grew past its boundary is not a change).
 - Proof state: **PASSED**.
 
-## 2. Asks per form
+## 2. Asks and misses per form
 
-`asks` counts questions (one record can hold several); `rows` counts settled rows. Detected = `detect_asks` returned an ask for that record (one per marker line). Forms the baseline has no detector for show `-`.
+`asks` counts questions (one record can hold several); `rows` counts settled rows. The miss columns are the Task 1 kinds the baseline can measure: **not reported** (a labelled ask `detect_asks` does not return; for a form with no detector, every ask), **invented** (`detect_asks` returns an ask no reader labelled), **wrongly settled** (the readers say open, the sweep settles it). Forms with no detector show `-` where a kind cannot occur.
 
-| form | rows | asks | answered | open | baseline detected | baseline missed |
-|---|---|---|---|---|---|---|
-| marker | 65 | 78 | 65 | 13 | 78 | 0 |
-| selection | 9 | 9 | 9 | 0 | 9 | 0 |
-| dispatch | 8 | 8 | 8 | 0 | 8 | 0 |
-| announced-file-ask | 3 | 3 | 2 | 1 | - | - |
-| unannounced-write | 6 | 6 | 3 | 3 | - | - |
-| unmarked-chat | 129 | 129 | 100 | 29 | - | - |
-| **all** | 220 | 233 | 187 | 46 | | |
+| form | rows | asks | answered | open | reported | not reported | invented | wrongly settled |
+|---|---|---|---|---|---|---|---|---|
+| marker | 65 | 78 | 65 | 13 | 78 | 0 | 0 | 3 |
+| selection | 9 | 9 | 9 | 0 | 9 | 0 | 0 | 0 |
+| dispatch | 8 | 8 | 8 | 0 | 8 | 0 | 2 | 0 |
+| announced-file-ask | 3 | 3 | 2 | 1 | 0 | 3 | - | - |
+| unannounced-write | 6 | 6 | 3 | 3 | 0 | 6 | - | - |
+| unmarked-chat | 129 | 129 | 100 | 29 | 0 | 129 | - | - |
+| **all** | 220 | 233 | 187 | 46 | 95 | 138 | 2 | 3 |
 
-## 3. Asks per route tag
+Of the 138 asks of forms with no detector, 3 sit in an exchange where `detect_asks` reports some other ask; that ask is not shown to be the same decision, so they stay counted as not reported.
 
-The route tag is the route that captured the ask when the readers labelled it (the three existing detectors, the new `Write`/`Edit` route of Task 18, the hook heuristic, or none). Baseline columns re-check the three existing detectors against the unedited tree.
+## 3. Asks and misses per route tag
 
-| route tag | asks | baseline detected | baseline missed | note |
-|---|---|---|---|---|
-| sweep-marker | 79 | 78 | 0 | existing detector; 1 of these asks are file asks that a marker line also covers (not counted) |
-| sweep-selection | 9 | 9 | 0 | existing detector |
-| sweep-dispatch | 8 | 8 | 0 | existing detector |
-| sweep-file-write | 8 | - | - | new route (Task 18), not built on this tree |
-| hook-heuristic | 15 | - | - | logs only, never relays; measured in section 5 |
-| none | 114 | - | - | captured by no route as labelled |
+The route tag is the one the readers settled on: the three existing detectors, the new `Write`/`Edit` route of Task 18, the hook heuristic, or none. The `heuristic hits` column is measured, not tagged: asks whose record the hook heuristic of section 5 flags, whatever the tag says.
 
-## 4. Misses per form and per route (definition of `miss-definition.md`)
+| route tag | asks | reported | not reported | invented | wrongly settled | heuristic hits | note |
+|---|---|---|---|---|---|---|---|
+| sweep-marker | 79 | 78 | 1 | 0 | 3 | 0 | existing detector |
+| sweep-selection | 9 | 9 | 0 | 0 | 0 | 0 | existing detector |
+| sweep-dispatch | 8 | 8 | 0 | 2 | 0 | 0 | existing detector |
+| sweep-file-write | 8 | 0 | 8 | - | - | 0 | new route (Task 18), not built on this tree |
+| hook-heuristic | 15 | 0 | 15 | - | - | 7 | logs only, never relays |
+| none | 114 | 0 | 114 | - | - | 5 | captured by no route as labelled |
 
-### 4.1 Labelled ask the sweep does not report (baseline)
+## 4. Misses by kind (definition of `miss-definition.md`)
+
+| miss kind | count | status |
+|---|---|---|
+| labelled ask the sweep does not report | 138 | measured: 0 of the three detector forms, 138 of forms with no detector |
+| invented ask | 2 | measured (4.3) |
+| incorrectly settled ask | 3 | measured (4.4); the reverse (reported open, readers say answered): 0 |
+| incorrect merge | 0 | measured for a marker that repeats a Bash ask of its exchange; one ask reported as two is not measurable (the baseline has no repair link) |
+| dropped option or required field | not measured | the unedited `AskEvidence` carries no category, evidence or recommendation field, so every ask loses those by construction; option loss is measured by the replay of Task 22 |
+| grouping lost (not a miss) | 0 | multi-question `AskUserQuestion` records among the labelled asks |
+| incomplete coverage reported as complete | not measured | `has_human_reply` on a cut tail is pinned by the golden test of Task 15 |
+
+### 4.1 Labelled asks the sweep does not report, per form and route
 
 | form | route tag | asks not reported | records |
 |---|---|---|---|
-| - | - | 0 | none |
-
-Of those, 0 marker record(s) sit in an exchange that also holds a Bash `orca orchestration ask`: the sweep merges a marker that repeats a Bash ask's first line into that ask (`is_copy`), so a second ask is reported as one (incorrect merge candidates: none).
-Labelled uuids not found in the frozen logs: 0.
+| announced-file-ask | sweep-file-write | 3 | all 3 (no detector for this form) |
+| unannounced-write | sweep-file-write | 5 | all 5 (no detector for this form) |
+| unannounced-write | sweep-marker | 1 | all 1 (no detector for this form) |
+| unmarked-chat | hook-heuristic | 15 | all 15 (no detector for this form) |
+| unmarked-chat | none | 114 | all 114 (no detector for this form) |
 
 ### 4.2 Forms the baseline has no detector for
 
-| form | asks | any sweep ask in the same exchange (not proven to be the same decision) |
+| form | asks | asks whose exchange holds some other sweep ask (not proven to be the same decision) |
 |---|---|---|
 | announced-file-ask | 3 | 1 |
 | unannounced-write | 6 | 1 |
 | unmarked-chat | 129 | 1 |
 
-### 4.3 Reported but not labelled (invented-ask candidates)
+### 4.3 Reported but not labelled (invented asks)
 
-`detect_asks` over every exchange of the 50 logs returned 2 record(s) that no reader labelled as an ask: {'dispatch': 2} (records 8d8396b8, e60bcca7). They are Bash `orca orchestration ask` calls that the launch guard blocked, so no question reached a person; the sweep still reports them (a blocked call's error result is not an answer).
+`detect_asks` over every exchange of the 50 logs returned 2 record(s) that no reader labelled as an ask: {'dispatch': 2} (records 8d8396b8, e60bcca7). They are Bash `orca orchestration ask` calls that the launch guard blocked (the tool result is an error from the guard hook), so no question reached a person; the sweep still reports them because a blocked call's error result is not an answer.
 
 ### 4.4 Settlement at the boundary
 
@@ -64,26 +77,27 @@ Labelled uuids not found in the frozen logs: 0.
 - Reported open, readers say answered: 0 (none).
 - Readers say open, the sweep settles them (any later person reply settles every earlier ask): 3 asks (41f028f8 x3).
 
-### 4.5 Dropped options, dropped fields, grouping, coverage flag
-
-- Grouping lost (a multi-question `AskUserQuestion`): 0 record(s) with more than one question among the labelled asks.
-- Dropped option or required field: the unedited `AskEvidence` carries no category, no evidence and no recommendation field, so every ask loses those by construction; option loss is measured by the replay of Task 22, not here.
-- Incomplete coverage reported as complete (`has_human_reply` on a cut tail): not measured here; Task 15 pins it with the golden test.
-
 ## 5. Heuristic precision and recall (unmarked-ask heuristic of the hook)
 
 Heuristic as designed (design section 3.5, FR-027): the last three non-blank lines of the final assistant message hold a `?` and one of `should i`, `do you want`, `which`, `approve`, `confirm`, `your call`, `decision`, `OQ` (case-insensitive; `OQ` as a whole word). Stop-event proxy: an assistant record with text whose next record is not a tool result or another assistant record. Messages with a marker line are left to the marker path.
 
 - Final messages without a marker in the 50 logs: 2915; heuristic hits: 16.
-- Precision: 12 of 16 hits are labelled asks = 0.75
+- Precision: 12 of 16 hits are labelled asks = 0.75.
 - Recall: 12 of 129 unmarked asks (records) are heuristic hits = 0.09; 129 of them are final messages of a turn (the only ones a Stop hook sees).
-- Heuristic promotion bar in the design: precision 0.8 (design section 4 decision 7). Measured precision does not meet the bar.
+- Heuristic promotion bar in the design: precision 0.8 (design section 4, decision 7). Measured precision does not meet the bar.
 
 ## 6. T8 flag share (internal code without a plain explanation)
 
-T8 as in the merged requirements: a token matching `\b[A-Z]{1,4}-?\d{1,4}[a-z]?\b` in the ask text with no `(` within the next 60 characters. Measured on the ask text that `detect_asks` returned (marker body, selection question plus option descriptions, dispatch question).
+T8 as in the merged requirements: a token matching `\b[A-Z]{1,4}-?\d{1,4}[a-z]?\b` with no `(` within the next 60 characters. The share is taken over all real asks. Text measured: for a detected marker, selection or dispatch ask, the text `detect_asks` returned (marker body, selection question plus option descriptions, dispatch question); for every other ask, the last 2,500 characters of its message (unmarked chat) or the content of its `Write` (file asks).
+
+| asks | measured | flagged by T8 | share |
+|---|---|---|---|
+| detected marker, selection and dispatch asks | 95 | 17 | 0.18 |
+| unmarked-chat asks | 129 | 28 | 0.22 |
+| file asks | 9 | 8 | 0.89 |
+| **all real asks measured** | 233 | 53 | 0.23 |
 
-- Asks with extracted text: 95; flagged by T8: 17 = 0.18.
+Real asks in the settled files: 233; measured above: 233; not measured: 0 (a detector-form ask the baseline did not return has no text to check).
 
 ## 7. Capture route per observed form, and failed criteria
 
@@ -101,6 +115,8 @@ Failed criteria (no exemption list):
 - announced-file-ask: 3 asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22
 - unannounced-write: 6 asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22
 - unmarked-chat: 129 asks have no relaying route; the heuristic logs 12 of 129 records and never relays (section 5)
+- marker: 3 asks the readers hold open are settled by the sweep after a later person reply (section 4.4)
+- dispatch: 2 Bash asks that never reached a person are reported as asks (section 4.3)
 
 ## 8. Verdict on the bounded file scan (FR-040)
 
diff --git a/.dev/issues/1298/coverage/summary.py b/.dev/issues/1298/coverage/summary.py
index ae7778c29..fa23fa6a2 100644
--- a/.dev/issues/1298/coverage/summary.py
+++ b/.dev/issues/1298/coverage/summary.py
@@ -1,9 +1,8 @@
 """Build .dev/issues/1298/coverage/summary.md from the settled files and baseline-results.json (plan Task 4).
 Read-only on everything except summary.md."""
-import sys, re, json, collections, subprocess, datetime
+import sys, re, json, collections, subprocess, os
 from pathlib import Path
 sys.path.insert(0, str(Path(__file__).resolve().parent))
-import os
 COV = Path("/home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/issues/1298/coverage")
 RES = Path(os.environ.get("RES", str(COV / "baseline-results.json")))
 from baseline import parse_settled  # noqa: E402
@@ -11,14 +10,18 @@ from baseline import parse_settled  # noqa: E402
 rows = parse_settled()
 d = json.load(open(RES))
 res = d["results"]
+heur = d["heur"]
 by_uuid = collections.defaultdict(list)
 for r in rows:
     by_uuid[r["uuid"]].append(r)
+all_rows = [r for rs in by_uuid.values() for r in rs]
 
-DETECTOR_FORMS = {"marker": "marker", "selection": "selection", "dispatch": "dispatch"}
+DETECTOR_FORMS = {"marker": "sweep-marker", "selection": "sweep-selection", "dispatch": "sweep-dispatch"}
 FILE_FORMS = ("announced-file-ask", "unannounced-write", "unannounced-edit")
+forms = ["marker", "selection", "dispatch", "announced-file-ask", "unannounced-write", "unannounced-edit",
+         "bash-or-script", "legacy-file-key", "unmarked-chat", "other"]
 
-# allocate detections of a record to its rows, marker/selection/dispatch rows only, in row order
+# detections of a record go to its detector-form rows in row order
 for u, rs in by_uuid.items():
     left = res.get(u, {}).get("detected", 0)
     for r in rs:
@@ -29,16 +32,34 @@ for u, rs in by_uuid.items():
             left -= k
     for r in rs:
         r["found"] = u in res
+        r["miss"] = r["q"] - r["det"]
+        hh = heur.get(r["uuid"], [False, False, False])
+        r["hit"] = bool(hh[0]) and not hh[2]   # the heuristic only runs on a message with no marker line
+
+# invented asks (reported by detect_asks, never labelled) and wrongly settled asks (readers open, sweep settles)
+inv_pairs = sorted({(u, k) for _, u, k in d["unlabelled"]})
+invented = collections.Counter(k for _, k in inv_pairs)
+sweep_open = collections.Counter(u for _, u, _ in d["boundary_open"])
+reader_open = collections.Counter()
+for r in all_rows:
+    if r["form"] in DETECTOR_FORMS and r["state"] != "answered":
+        reader_open[r["uuid"]] += r["q"]
+wrong = {u: c - sweep_open.get(u, 0) for u, c in reader_open.items() if c > sweep_open.get(u, 0)}
+rep_not_reader = {u: c for u, c in sweep_open.items() if u not in reader_open}
+for r in all_rows:
+    r["wrong"] = 0
+for u, c in wrong.items():
+    left = c
+    for r in by_uuid[u]:
+        if r["form"] in DETECTOR_FORMS and r["state"] != "answered" and left > 0:
+            k = min(r["q"], left); r["wrong"] = k; left -= k
 
-def n(rs, pred=lambda r: True, w="q"):
-    return sum(r[w] if w != "rows" else 1 for r in rs if pred(r))
+def q_sum(rs, pred=lambda r: True, key="q"):
+    return sum(r[key] for r in rs if pred(r))
 
-forms = ["marker", "selection", "dispatch", "announced-file-ask", "unannounced-write", "unannounced-edit",
-         "bash-or-script", "legacy-file-key", "unmarked-chat", "other"]
 out = []
 w = out.append
-
-sel_rows = [l for l in (COV / "selection.tsv").read_text().splitlines()]
+sel_rows = (COV / "selection.tsv").read_text().splitlines()
 eligible = next((l.split(":", 1)[1].strip() for l in sel_rows if "eligible" in l.lower() and ":" in l), "?")
 frozen = next((l.split(":", 1)[1].strip() for l in sel_rows if "frozen at" in l), "?")
 
@@ -46,125 +67,108 @@ w("# Slice 0 summary: coverage of asks in 50 frozen session logs")
 w("")
 w(f"Working file, never staged. Frozen at {frozen}; eligible logs at freeze: {eligible}. Ten reader agents (two per batch of ten logs) labelled the candidate asks; the coordinator settled every disagreement from log text inside the frozen boundary (`batch-<n>-settled.md`). Baseline detection is `detect_asks` from `src/superclaude/cli/sweep/asks.py` on the unedited tree, run by `baseline.py` over each labelled ask's exchange up to and including the ask's record (the moment the ask is open).")
 w("")
-# 1 hash comparison
 ok = sum(1 for x in d["hash_unchanged"] if x)
 tot = len(d["hash_unchanged"])
 ver = subprocess.run(["uv", "run", "--no-project", "python", "-I", str(COV / "select.py"), "--verify"], capture_output=True, text=True, cwd=str(COV))
 verline = (ver.stdout.strip().splitlines() or ["(no output)"])[-1]
+state = "PASSED" if (ok == tot and tot == 50 and "prefix_changed=0" in verline) else "BLOCKED"
 w("## 1. Hash comparison (proof state)")
 w("")
 w(f"- Prefix SHA-256 recomputed from the first boundary bytes of every selected log at read time: {ok} of {tot} equal `selection.tsv`.")
 w(f"- `select.py --verify`: `{verline}` (a log that only grew past its boundary is not a change).")
-state = "PASSED" if (ok == tot and tot == 50 and "prefix_changed=0" in verline) else "BLOCKED"
-w(f"- Proof state: **{state}**" + ("" if state == "PASSED" else " (a prefix hash changed or a log could not be verified)") + ".")
+w(f"- Proof state: **{state}**" + ("" if state == "PASSED" else " (a prefix hash changed or a log could not be verified: the proof is blocked, not passed)") + ".")
 w("")
-# 2 per form
-w("## 2. Asks per form")
+
+w("## 2. Asks and misses per form")
 w("")
-w("`asks` counts questions (one record can hold several); `rows` counts settled rows. Detected = `detect_asks` returned an ask for that record (one per marker line). Forms the baseline has no detector for show `-`.")
+w("`asks` counts questions (one record can hold several); `rows` counts settled rows. The miss columns are the Task 1 kinds the baseline can measure: **not reported** (a labelled ask `detect_asks` does not return; for a form with no detector, every ask), **invented** (`detect_asks` returns an ask no reader labelled), **wrongly settled** (the readers say open, the sweep settles it). Forms with no detector show `-` where a kind cannot occur.")
 w("")
-w("| form | rows | asks | answered | open | baseline detected | baseline missed |")
-w("|---|---|---|---|---|---|---|")
-tot_asks = 0
+w("| form | rows | asks | answered | open | reported | not reported | invented | wrongly settled |")
+w("|---|---|---|---|---|---|---|---|---|")
 for f in forms:
-    rs = [r for rs_ in by_uuid.values() for r in rs_ if r["form"] == f]
+    rs = [r for r in all_rows if r["form"] == f]
     if not rs: continue
-    a = n(rs); ans = n(rs, lambda r: r["state"] == "answered"); op = n(rs, lambda r: r["state"] != "answered")
-    tot_asks += a
+    a = q_sum(rs)
     if f in DETECTOR_FORMS:
-        det = sum(r["det"] for r in rs); miss = a - det
-        w(f"| {f} | {len(rs)} | {a} | {ans} | {op} | {det} | {miss} |")
+        w(f"| {f} | {len(rs)} | {a} | {q_sum(rs, lambda r: r['state']=='answered')} | {q_sum(rs, lambda r: r['state']!='answered')} | {q_sum(rs, key='det')} | {q_sum(rs, key='miss')} | {invented.get(f, 0)} | {q_sum(rs, key='wrong')} |")
     else:
-        w(f"| {f} | {len(rs)} | {a} | {ans} | {op} | - | - |")
-w(f"| **all** | {sum(len(v) for v in by_uuid.values())} | {tot_asks} | {n([r for v in by_uuid.values() for r in v], lambda r: r['state']=='answered')} | {n([r for v in by_uuid.values() for r in v], lambda r: r['state']!='answered')} | | |")
+        w(f"| {f} | {len(rs)} | {a} | {q_sum(rs, lambda r: r['state']=='answered')} | {q_sum(rs, lambda r: r['state']!='answered')} | 0 | {a} | - | - |")
+A_ = q_sum(all_rows)
+w(f"| **all** | {len(all_rows)} | {A_} | {q_sum(all_rows, lambda r: r['state']=='answered')} | {q_sum(all_rows, lambda r: r['state']!='answered')} | {q_sum(all_rows, key='det')} | {q_sum(all_rows, key='miss')} | {sum(invented.values())} | {q_sum(all_rows, key='wrong')} |")
+w("")
+fexch = sum(r["q"] for r in all_rows if r["form"] in FILE_FORMS + ("unmarked-chat",) and res.get(r["uuid"], {}).get("exchange_n", 0) > 0)
+w(f"Of the {q_sum(all_rows, lambda r: r['form'] not in DETECTOR_FORMS)} asks of forms with no detector, {fexch} sit in an exchange where `detect_asks` reports some other ask; that ask is not shown to be the same decision, so they stay counted as not reported.")
 w("")
-# 3 per route
-w("## 3. Asks per route tag")
+
+w("## 3. Asks and misses per route tag")
 w("")
-w("The route tag is the route that captured the ask when the readers labelled it (the three existing detectors, the new `Write`/`Edit` route of Task 18, the hook heuristic, or none). Baseline columns re-check the three existing detectors against the unedited tree.")
+w("The route tag is the one the readers settled on: the three existing detectors, the new `Write`/`Edit` route of Task 18, the hook heuristic, or none. The `heuristic hits` column is measured, not tagged: asks whose record the hook heuristic of section 5 flags, whatever the tag says.")
 w("")
-w("| route tag | asks | baseline detected | baseline missed | note |")
-w("|---|---|---|---|---|")
+w("| route tag | asks | reported | not reported | invented | wrongly settled | heuristic hits | note |")
+w("|---|---|---|---|---|---|---|---|")
 routes = collections.OrderedDict()
-for rs_ in by_uuid.values():
-    for r in rs_:
-        routes.setdefault(r["route"], []).append(r)
+for r in all_rows:
+    routes.setdefault(r["route"], []).append(r)
+inv_route = {"sweep-dispatch": invented.get("dispatch", 0), "sweep-marker": invented.get("marker", 0), "sweep-selection": invented.get("selection", 0)}
+notes = {"sweep-marker": "existing detector", "sweep-selection": "existing detector", "sweep-dispatch": "existing detector",
+         "sweep-file-write": "new route (Task 18), not built on this tree", "hook-heuristic": "logs only, never relays",
+         "none": "captured by no route as labelled"}
 for rt in ["sweep-marker", "sweep-selection", "sweep-dispatch", "sweep-file-write", "sweep-file-edit", "scan-only", "hook-heuristic", "none"]:
     rs = routes.get(rt, [])
     if not rs: continue
-    a = n(rs)
-    if rt in ("sweep-marker", "sweep-selection", "sweep-dispatch"):
-        det = sum(r["det"] for r in rs)
-        dq = sum(r["q"] for r in rs if r["form"] in DETECTOR_FORMS)
-        other = a - dq
-        w(f"| {rt} | {a} | {det} | {dq-det} | existing detector" + (f"; {other} of these asks are file asks that a marker line also covers (not counted)" if other else "") + " |")
-    elif rt == "sweep-file-write":
-        w(f"| {rt} | {a} | - | - | new route (Task 18), not built on this tree |")
-    elif rt == "hook-heuristic":
-        w(f"| {rt} | {a} | - | - | logs only, never relays; measured in section 5 |")
-    else:
-        w(f"| {rt} | {a} | - | - | captured by no route as labelled |")
+    hits = q_sum(rs, lambda r: r["hit"])
+    w(f"| {rt} | {q_sum(rs)} | {q_sum(rs, key='det')} | {q_sum(rs, key='miss')} | {inv_route.get(rt, 0) if rt in inv_route else '-'} | {q_sum(rs, key='wrong') if rt in inv_route else '-'} | {hits} | {notes.get(rt, '')} |")
+w("")
+
+w("## 4. Misses by kind (definition of `miss-definition.md`)")
 w("")
-# 4 misses
-w("## 4. Misses per form and per route (definition of `miss-definition.md`)")
+mer = [(u, r) for u, rs in by_uuid.items() for r in rs if r["form"] == "marker" and r["miss"] and "dispatch" in res.get(u, {}).get("exchange_kinds", [])]
+w("| miss kind | count | status |")
+w("|---|---|---|")
+w(f"| labelled ask the sweep does not report | {q_sum(all_rows, key='miss')} | measured: {q_sum(all_rows, lambda r: r['form'] in DETECTOR_FORMS, 'miss')} of the three detector forms, {q_sum(all_rows, lambda r: r['form'] not in DETECTOR_FORMS)} of forms with no detector |")
+w(f"| invented ask | {sum(invented.values())} | measured (4.3) |")
+w(f"| incorrectly settled ask | {q_sum(all_rows, key='wrong')} | measured (4.4); the reverse (reported open, readers say answered): {sum(rep_not_reader.values())} |")
+w(f"| incorrect merge | {len(mer)} | measured for a marker that repeats a Bash ask of its exchange; one ask reported as two is not measurable (the baseline has no repair link) |")
+w("| dropped option or required field | not measured | the unedited `AskEvidence` carries no category, evidence or recommendation field, so every ask loses those by construction; option loss is measured by the replay of Task 22 |")
+w("| grouping lost (not a miss) | " + str(len(d["multi_q"])) + " | multi-question `AskUserQuestion` records among the labelled asks |")
+w("| incomplete coverage reported as complete | not measured | `has_human_reply` on a cut tail is pinned by the golden test of Task 15 |")
 w("")
-missed = [(u, r) for u, rs in by_uuid.items() for r in rs if r["form"] in DETECTOR_FORMS and r["found"] and r["det"] < r["q"]]
-notfound = [u for u in by_uuid if u not in res]
-w(f"### 4.1 Labelled ask the sweep does not report (baseline)")
+w("### 4.1 Labelled asks the sweep does not report, per form and route")
 w("")
 w("| form | route tag | asks not reported | records |")
 w("|---|---|---|---|")
-agg = collections.defaultdict(lambda: [0, []])
-for u, r in missed:
-    agg[(r["form"], r["route"])][0] += r["q"] - r["det"]
-    agg[(r["form"], r["route"])][1].append(u[:8])
-if not agg:
-    w("| - | - | 0 | none |")
+agg = collections.defaultdict(lambda: [0, set()])
+for u, rs in by_uuid.items():
+    for r in rs:
+        if r["miss"]:
+            agg[(r["form"], r["route"])][0] += r["miss"]
+            agg[(r["form"], r["route"])][1].add(u[:8])
 for (f, rt), (c, us) in sorted(agg.items()):
-    w(f"| {f} | {rt} | {c} | {', '.join(sorted(set(us)))} |")
-w("")
-mer = [(u, r) for u, r in missed if "dispatch" in res[u]["exchange_kinds"] and r["form"] == "marker"]
-w(f"Of those, {len(mer)} marker record(s) sit in an exchange that also holds a Bash `orca orchestration ask`: the sweep merges a marker that repeats a Bash ask's first line into that ask (`is_copy`), so a second ask is reported as one (incorrect merge candidates: {', '.join(sorted({u[:8] for u, _ in mer})) or 'none'}).")
-w(f"Labelled uuids not found in the frozen logs: {len(notfound)}.")
+    recs_txt = ", ".join(sorted(us)) if f in DETECTOR_FORMS else f"all {c} (no detector for this form)"
+    w(f"| {f} | {rt} | {c} | {recs_txt} |")
+if not agg: w("| - | - | 0 | none |")
 w("")
 w("### 4.2 Forms the baseline has no detector for")
 w("")
-w("| form | asks | any sweep ask in the same exchange (not proven to be the same decision) |")
+w("| form | asks | asks whose exchange holds some other sweep ask (not proven to be the same decision) |")
 w("|---|---|---|")
 for f in ["announced-file-ask", "unannounced-write", "unannounced-edit", "unmarked-chat", "other", "bash-or-script", "legacy-file-key"]:
-    rs = [r for rs_ in by_uuid.values() for r in rs_ if r["form"] == f]
+    rs = [r for r in all_rows if r["form"] == f]
     if not rs: continue
-    same = sum(r["q"] for r in rs if res.get(r["uuid"], {}).get("exchange_n", 0) > 0)
-    w(f"| {f} | {n(rs)} | {same} |")
+    w(f"| {f} | {q_sum(rs)} | {sum(r['q'] for r in rs if res.get(r['uuid'], {}).get('exchange_n', 0) > 0)} |")
 w("")
-w("### 4.3 Reported but not labelled (invented-ask candidates)")
+w("### 4.3 Reported but not labelled (invented asks)")
 w("")
-unl = collections.Counter(k for _, k in {(u, k) for _, u, k in d["unlabelled"]})
-uu = sorted({u[:8] for _, u, _ in d["unlabelled"]})
-w(f"`detect_asks` over every exchange of the 50 logs returned {len(set(u for _, u, _ in d['unlabelled']))} record(s) that no reader labelled as an ask: {dict(unl)} (records {', '.join(uu) or 'none'}). They are Bash `orca orchestration ask` calls that the launch guard blocked, so no question reached a person; the sweep still reports them (a blocked call's error result is not an answer).")
+uu = sorted({u[:8] for u, _ in inv_pairs})
+w(f"`detect_asks` over every exchange of the 50 logs returned {len(inv_pairs)} record(s) that no reader labelled as an ask: {dict(invented)} (records {', '.join(uu) or 'none'}). They are Bash `orca orchestration ask` calls that the launch guard blocked (the tool result is an error from the guard hook), so no question reached a person; the sweep still reports them because a blocked call's error result is not an answer.")
 w("")
 w("### 4.4 Settlement at the boundary")
 w("")
-sweep_open = collections.Counter(u for _, u, _ in d["boundary_open"])
-reader_open = {}
-for u, rs in by_uuid.items():
-    for r in rs:
-        if r["form"] in DETECTOR_FORMS and r["state"] != "answered":
-            reader_open[u] = reader_open.get(u, 0) + r["q"]
-rep_not_reader = {u: c for u, c in sweep_open.items() if u not in reader_open}
-reader_not_rep = {u: reader_open[u] - sweep_open.get(u, 0) for u in reader_open if reader_open[u] > sweep_open.get(u, 0)}
 w(f"- Open at the boundary by `detect_asks` (marker, selection, dispatch): {sum(sweep_open.values())} asks in {len(sweep_open)} records. Open by the readers for the same three forms: {sum(reader_open.values())} asks in {len(reader_open)} records.")
 w(f"- Reported open, readers say answered: {sum(rep_not_reader.values())} ({', '.join(u[:8] for u in rep_not_reader) or 'none'}).")
-w(f"- Readers say open, the sweep settles them (any later person reply settles every earlier ask): {sum(reader_not_rep.values())} asks ({', '.join(u[:8] + ' x' + str(c) for u, c in reader_not_rep.items()) or 'none'}).")
+w(f"- Readers say open, the sweep settles them (any later person reply settles every earlier ask): {sum(wrong.values())} asks ({', '.join(u[:8] + ' x' + str(c) for u, c in wrong.items()) or 'none'}).")
 w("")
-w("### 4.5 Dropped options, dropped fields, grouping, coverage flag")
-w("")
-mq = d["multi_q"]
-w(f"- Grouping lost (a multi-question `AskUserQuestion`): {len(mq)} record(s) with more than one question among the labelled asks.")
-w("- Dropped option or required field: the unedited `AskEvidence` carries no category, no evidence and no recommendation field, so every ask loses those by construction; option loss is measured by the replay of Task 22, not here.")
-w("- Incomplete coverage reported as complete (`has_human_reply` on a cut tail): not measured here; Task 15 pins it with the golden test.")
-w("")
-# 5 heuristic
+
 w("## 5. Heuristic precision and recall (unmarked-ask heuristic of the hook)")
 w("")
 w("Heuristic as designed (design section 3.5, FR-027): the last three non-blank lines of the final assistant message hold a `?` and one of `should i`, `do you want`, `which`, `approve`, `confirm`, `your call`, `decision`, `OQ` (case-insensitive; `OQ` as a whole word). Stop-event proxy: an assistant record with text whose next record is not a tool result or another assistant record. Messages with a marker line are left to the marker path.")
@@ -172,40 +176,54 @@ w("")
 final_hits = set(d["final_hits"])
 ask_uuids = set(by_uuid)
 tp = len(final_hits & ask_uuids)
-fp = len(final_hits - ask_uuids)
 w(f"- Final messages without a marker in the 50 logs: {d['final_total']}; heuristic hits: {len(final_hits)}.")
-w(f"- Precision: {tp} of {len(final_hits)} hits are labelled asks = {tp/len(final_hits):.2f}" if final_hits else "- Precision: no hits.")
-unm = [(u, r) for u, rs in by_uuid.items() for r in rs if r["form"] == "unmarked-chat"]
-unm_u = sorted({u for u, _ in unm})
-hit_u = [u for u in unm_u if d["heur"].get(u, [False])[0]]
-fin_u = [u for u in unm_u if d["heur"].get(u, [False, False])[1]]
+w(f"- Precision: {tp} of {len(final_hits)} hits are labelled asks = {tp/len(final_hits):.2f}." if final_hits else "- Precision: no hits.")
+unm_u = sorted({r["uuid"] for r in all_rows if r["form"] == "unmarked-chat"})
+hit_u = [u for u in unm_u if heur.get(u, [False, False, False])[0] and not heur.get(u, [False, False, False])[2]]
+fin_u = [u for u in unm_u if heur.get(u, [False, False])[1]]
 w(f"- Recall: {len(hit_u)} of {len(unm_u)} unmarked asks (records) are heuristic hits = {len(hit_u)/max(1,len(unm_u)):.2f}; {len(fin_u)} of them are final messages of a turn (the only ones a Stop hook sees).")
-w(f"- Heuristic promotion bar in the design: precision 0.8 (design section 4 decision 7). Measured precision {'meets' if (final_hits and tp/len(final_hits) >= 0.8) else 'does not meet'} the bar.")
+w(f"- Heuristic promotion bar in the design: precision 0.8 (design section 4, decision 7). Measured precision {'meets' if (final_hits and tp/len(final_hits) >= 0.8) else 'does not meet'} the bar.")
 w("")
-# 6 T8
+
 w("## 6. T8 flag share (internal code without a plain explanation)")
 w("")
-w("T8 as in the merged requirements: a token matching `\\b[A-Z]{1,4}-?\\d{1,4}[a-z]?\\b` in the ask text with no `(` within the next 60 characters. Measured on the ask text that `detect_asks` returned (marker body, selection question plus option descriptions, dispatch question).")
+w("T8 as in the merged requirements: a token matching `\\b[A-Z]{1,4}-?\\d{1,4}[a-z]?\\b` with no `(` within the next 60 characters. The share is taken over all real asks. Text measured: for a detected marker, selection or dispatch ask, the text `detect_asks` returned (marker body, selection question plus option descriptions, dispatch question); for every other ask, the last 2,500 characters of its message (unmarked chat) or the content of its `Write` (file asks).")
 w("")
-t8 = [(u, f) for u, v in res.items() for f in v["t8"]]
-tf = sum(1 for _, f in t8 if f)
-w(f"- Asks with extracted text: {len(t8)}; flagged by T8: {tf} = {tf/max(1,len(t8)):.2f}.")
+w("| asks | measured | flagged by T8 | share |")
+w("|---|---|---|---|")
+tf_det = tn_det = 0
+for u, rs in by_uuid.items():
+    if any(r["form"] in DETECTOR_FORMS for r in rs) and u in res:
+        fl = res[u]["t8"]
+        tn_det += len(fl); tf_det += sum(1 for x in fl if x)
+unm = [r for r in all_rows if r["form"] == "unmarked-chat" and r["uuid"] in res]
+fil = [r for r in all_rows if r["form"] in FILE_FORMS and r["uuid"] in res]
+oth = [r for r in all_rows if r["form"] not in DETECTOR_FORMS and r["form"] not in FILE_FORMS and r["form"] != "unmarked-chat" and r["uuid"] in res]
+def t8sum(rs):
+    return q_sum(rs), sum(r["q"] for r in rs if res[r["uuid"]].get("t8_rec"))
+nu, fu = t8sum(unm); nf, ff = t8sum(fil); no, fo = t8sum(oth)
+rowsT8 = [("detected marker, selection and dispatch asks", tn_det, tf_det), ("unmarked-chat asks", nu, fu), ("file asks", nf, ff)]
+if no: rowsT8.append(("other asks", no, fo))
+for name, a, b in rowsT8:
+    w(f"| {name} | {a} | {b} | {b/max(1,a):.2f} |")
+ta = sum(a for _, a, _ in rowsT8); tb = sum(b for _, _, b in rowsT8)
+w(f"| **all real asks measured** | {ta} | {tb} | {tb/max(1,ta):.2f} |")
+w("")
+w(f"Real asks in the settled files: {A_}; measured above: {ta}; not measured: {A_ - ta} (a detector-form ask the baseline did not return has no text to check).")
 w("")
-# 7 capture routes
+
 w("## 7. Capture route per observed form, and failed criteria")
 w("")
 w("| form | capture route | status |")
 w("|---|---|---|")
-def cnt(f): return n([r for rs_ in by_uuid.values() for r in rs_ if r["form"] == f])
 fails = []
+def cnt(f): return q_sum([r for r in all_rows if r["form"] == f])
 for f in forms:
     c = cnt(f)
     if not c: continue
     if f in DETECTOR_FORMS:
-        det = sum(r["det"] for rs_ in by_uuid.values() for r in rs_ if r["form"] == f)
-        route = {"marker": "sweep-marker", "selection": "sweep-selection", "dispatch": "sweep-dispatch"}[f]
-        status = f"{det} of {c} reported by the baseline" + ("" if det == c else " (rest listed as failed criteria)")
-        w(f"| {f} | {route} | {status} |")
+        det = q_sum([r for r in all_rows if r["form"] == f], key="det")
+        w(f"| {f} | {DETECTOR_FORMS[f]} | {det} of {c} reported by the baseline" + ("" if det == c else " (rest listed as failed criteria)") + " |")
         if det < c: fails.append(f"{f}: {c-det} of {c} asks are not reported by `detect_asks` on the unedited tree (section 4.1)")
     elif f in FILE_FORMS:
         w(f"| {f} | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree |")
@@ -216,21 +234,22 @@ for f in forms:
     else:
         w(f"| {f} | none | failed criterion |")
         fails.append(f"{f}: {c} asks have no capture route")
+if wrong: fails.append(f"marker: {sum(wrong.values())} asks the readers hold open are settled by the sweep after a later person reply (section 4.4)")
+if inv_pairs: fails.append(f"dispatch: {len(inv_pairs)} Bash asks that never reached a person are reported as asks (section 4.3)")
 w("")
 w("Failed criteria (no exemption list):")
 w("")
 for x in fails: w(f"- {x}")
 if not fails: w("- none")
 w("")
-# 8 verdict
-fb = [f for f in forms if f in ("bash-or-script", "legacy-file-key") and cnt(f)]
+
+fb = [f for f in ("bash-or-script", "legacy-file-key") if cnt(f)]
 observed_file = [f for f in FILE_FORMS if cnt(f)]
-required = bool(fb)
 w("## 8. Verdict on the bounded file scan (FR-040)")
 w("")
 w(f"Observed file-borne ask forms: {', '.join(f'{f} ({cnt(f)})' for f in observed_file) or 'none'}; forms captured by neither an announcement nor a `Write`/`Edit` record: {', '.join(fb) or 'none'}.")
 w("")
-w("FR-040 required" if required else "FR-040 not required")
+w("FR-040 required" if fb else "FR-040 not required")
 w("")
 w("Limit of that verdict: the extractor only listed `Write`/`Edit` of Markdown paths, `AskUserQuestion`, marker lines, Orca asks and decision-keyword messages, so a file ask written by a Bash heredoc or by a non-Markdown path would not have reached the readers. That form is unobserved, not shown absent.")
 w("")
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1298/coverage/summary.md:44 anchor="a miss uses the definition of Task 1" chk=n,n,n,y family=miss-definition-narrowed fix=count every Task 1 miss kind in the per-form and per-route miss columns and in the 4.1 table: add the invented dispatch asks and the incorrectly settled marker asks under their form and route, and show every form the baseline has no detector for as not reported; if a kind cannot be measured, say so in the column instead of printing 0 covers="misses per form and per route (a miss uses the definition of Task 1)" first=start origin=new: the miss columns at summary.md:17, :19, :32-33 and the 4.1 table at summary.md:44 print 0; summary.py counts only a labelled ask that detect_asks does not return, while miss-definition.md also counts an invented ask and an incorrectly settled ask; sections 4.3 and 4.4 report both only as separate candidates.
F1.2 sev=blocking trigger=B2 ac=scope at=.dev/issues/1298/coverage/summary.md:35 anchor=.dev/issues/1298/coverage/summary.md:79 chk=n,y,n,n family=route-table-not-measured fix=report the measured heuristic hits per route tag (hits among the 15 asks tagged hook-heuristic, hits tagged none) next to the reader tag counts first=start origin=new: line 35 says 15 asks go through the hook heuristic and are "measured in section 5", while section 5 measures 12 hits; 8 of the 15 tagged rows are not heuristic hits and 5 rows tagged none are hits.
F1.3 sev=blocking trigger=B4 ac=scope at=.dev/issues/1298/coverage/summary.md:86 anchor="the share of real asks that the internal-code check (T8 in design section 3.1) would flag" chk=n,n,n,y family=t8-denominator fix=compute T8 over the text of all 233 real asks, or state the excluded count (138: 129 unmarked-chat and 9 file asks) next to the 0.18 first=start origin=new: the 0.18 (17 of 95) is measured only on the ask text detect_asks returned, so unmarked-chat and file asks are left out of "the share of real asks".
Saved-probe re-check hit locations (may be empty): family miss-definition-narrowed (grep -n -F -e 'baseline missed' summary.md), hit locations:

family route-table-not-measured (grep -n -F -e hook-heuristic summary.md), hit locations:
37:| hook-heuristic | 15 | 0 | 15 | - | - | 7 | logs only, never relays | 59:| unmarked-chat | hook-heuristic | 15 | all 15 (no detector for this form) | 111:| unmarked-chat | hook-heuristic (logs only, never relays) | recall 12 of 129 records | 
family t8-denominator (grep -n -F -e 'flagged by T8' summary.md), hit locations:
93:| asks | measured | flagged by T8 | share |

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
