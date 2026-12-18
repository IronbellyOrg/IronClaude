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
index 000000000..0b296dde0
--- /dev/null
+++ b/.dev/issues/1298/coverage/baseline.py
@@ -0,0 +1,208 @@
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
+                                 "answered_by": c[5], "q": int(c[6]), "origin": c[7],
+                                 "note": c[8] if len(c) > 8 else ""})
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
index 000000000..f120f2f64
--- /dev/null
+++ b/.dev/issues/1298/coverage/summary.md
@@ -0,0 +1,133 @@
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
+`asks` counts questions (one record can hold several); `rows` counts settled rows. The miss columns are the Task 1 kinds the baseline can measure: **not reported** (a labelled ask `detect_asks` does not return; for a form with no detector, every ask except a file ask whose settled row names a reported marker as the same decision), **invented** (`detect_asks` returns an ask no reader labelled), **wrongly settled** (the readers say open, the sweep settles it). Forms with no detector show `-` where a kind cannot occur.
+
+| form | rows | asks | answered | open | reported | not reported | invented | wrongly settled |
+|---|---|---|---|---|---|---|---|---|
+| marker | 65 | 78 | 65 | 13 | 78 | 0 | 0 | 3 |
+| selection | 9 | 9 | 9 | 0 | 9 | 0 | 0 | 0 |
+| dispatch | 8 | 8 | 8 | 0 | 8 | 0 | 2 | 0 |
+| announced-file-ask | 3 | 3 | 2 | 1 | 1 | 2 | - | - |
+| unannounced-write | 6 | 6 | 3 | 3 | 1 | 5 | - | - |
+| unmarked-chat | 129 | 129 | 100 | 29 | 0 | 129 | - | - |
+| **all** | 220 | 233 | 187 | 46 | 97 | 136 | 2 | 3 |
+
+Of the 138 asks of forms with no detector, 2 are file asks whose settled row names a marker that `detect_asks` reports as the same decision (3df3d2b8 = a1eeffa0, 4210e41b = 82e0e3e0); they count as reported, because a file-borne ask counts as detected when the sweep relays an ask for that decision by any route. 1 more sit in an exchange where `detect_asks` reports some other ask whose decision the settled rows do not name as the same, so they stay counted as not reported.
+
+## 3. Asks and misses per route tag
+
+The route tag is the one the readers settled on: the three existing detectors, the new `Write`/`Edit` route of Task 18, the hook heuristic, or none. The `heuristic hits` column is measured, not tagged: asks whose record the hook heuristic of section 5 flags, whatever the tag says.
+
+| route tag | asks | reported | not reported | invented | wrongly settled | heuristic hits | note |
+|---|---|---|---|---|---|---|---|
+| sweep-marker | 79 | 79 | 0 | 0 | 3 | 0 | existing detector |
+| sweep-selection | 9 | 9 | 0 | 0 | 0 | 0 | existing detector |
+| sweep-dispatch | 8 | 8 | 0 | 2 | 0 | 0 | existing detector |
+| sweep-file-write | 8 | 1 | 7 | - | - | 0 | new route (Task 18), not built on this tree |
+| hook-heuristic | 15 | 0 | 15 | - | - | 7 | logs only, never relays |
+| none | 114 | 0 | 114 | - | - | 5 | captured by no route as labelled |
+
+## 4. Misses by kind (definition of `miss-definition.md`)
+
+| miss kind | count | status |
+|---|---|---|
+| labelled ask the sweep does not report | 136 | measured: 0 of the three detector forms, 136 of forms with no detector (after 2 file asks counted as reported through a marker of the same decision) |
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
+| announced-file-ask | sweep-file-write | 2 | 2 (no detector for this form) |
+| unannounced-write | sweep-file-write | 5 | 5 (no detector for this form) |
+| unmarked-chat | hook-heuristic | 15 | 15 (no detector for this form) |
+| unmarked-chat | none | 114 | 114 (no detector for this form) |
+
+### 4.2 Forms the baseline has no detector for
+
+| form | asks | reported through a marker of the same decision | other asks in the exchange, decision not named as the same |
+|---|---|---|---|
+| announced-file-ask | 3 | 1 | 0 |
+| unannounced-write | 6 | 1 | 0 |
+| unmarked-chat | 129 | 0 | 1 |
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
+| announced-file-ask | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree; 1 of 3 reported on the unedited tree through a marker of the same decision |
+| unannounced-write | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree; 1 of 6 reported on the unedited tree through a marker of the same decision |
+| unmarked-chat | hook-heuristic (logs only, never relays) | recall 12 of 129 records |
+
+Failed criteria (no exemption list):
+
+- announced-file-ask: 2 of 3 asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22
+- unannounced-write: 5 of 6 asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22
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
index 000000000..53e94892d
--- /dev/null
+++ b/.dev/issues/1298/coverage/summary.py
@@ -0,0 +1,282 @@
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
+# a file ask whose settled note names a detected marker as the same decision counts as reported by that marker
+# (miss-definition.md: a file-borne ask counts as detected when the sweep relays an ask for that decision by any route)
+SAME = re.compile(r"same (?:decision|ask) as (?:marker |file )?([0-9a-f]{8})\b")
+via_rows = []
+for r in all_rows:
+    r["via"] = None
+    if r["form"] in FILE_FORMS and not r["det"]:
+        m = SAME.search(r.get("note", ""))
+        if m:
+            ref = next((u for u in by_uuid if u.startswith(m.group(1))), None)
+            if ref and res.get(ref, {}).get("detected", 0) > 0:
+                r["det"] = r["q"]; r["miss"] = 0; r["via"] = ref
+                via_rows.append(r)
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
+w("`asks` counts questions (one record can hold several); `rows` counts settled rows. The miss columns are the Task 1 kinds the baseline can measure: **not reported** (a labelled ask `detect_asks` does not return; for a form with no detector, every ask except a file ask whose settled row names a reported marker as the same decision), **invented** (`detect_asks` returns an ask no reader labelled), **wrongly settled** (the readers say open, the sweep settles it). Forms with no detector show `-` where a kind cannot occur.")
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
+        w(f"| {f} | {len(rs)} | {a} | {q_sum(rs, lambda r: r['state']=='answered')} | {q_sum(rs, lambda r: r['state']!='answered')} | {q_sum(rs, key='det')} | {q_sum(rs, key='miss')} | - | - |")
+A_ = q_sum(all_rows)
+w(f"| **all** | {len(all_rows)} | {A_} | {q_sum(all_rows, lambda r: r['state']=='answered')} | {q_sum(all_rows, lambda r: r['state']!='answered')} | {q_sum(all_rows, key='det')} | {q_sum(all_rows, key='miss')} | {sum(invented.values())} | {q_sum(all_rows, key='wrong')} |")
+w("")
+fexch = sum(r["q"] for r in all_rows if r["form"] in FILE_FORMS + ("unmarked-chat",) and res.get(r["uuid"], {}).get("exchange_n", 0) > 0)
+nodet = q_sum(all_rows, lambda r: r["form"] not in DETECTOR_FORMS)
+viaq = q_sum(via_rows)
+other_ex = sum(r["q"] for r in all_rows if r["form"] in FILE_FORMS + ("unmarked-chat",) and not r["via"] and res.get(r["uuid"], {}).get("exchange_n", 0) > 0)
+w(f"Of the {nodet} asks of forms with no detector, {viaq} are file asks whose settled row names a marker that `detect_asks` reports as the same decision ({', '.join(sorted(r['uuid'][:8] + ' = ' + r['via'][:8] for r in via_rows)) or 'none'}); they count as reported, because a file-borne ask counts as detected when the sweep relays an ask for that decision by any route. {other_ex} more sit in an exchange where `detect_asks` reports some other ask whose decision the settled rows do not name as the same, so they stay counted as not reported.")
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
+w(f"| labelled ask the sweep does not report | {q_sum(all_rows, key='miss')} | measured: {q_sum(all_rows, lambda r: r['form'] in DETECTOR_FORMS, 'miss')} of the three detector forms, {q_sum(all_rows, lambda r: r['form'] not in DETECTOR_FORMS, 'miss')} of forms with no detector (after {viaq} file asks counted as reported through a marker of the same decision) |")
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
+    recs_txt = ", ".join(sorted(us)) if f in DETECTOR_FORMS else f"{c} (no detector for this form)"
+    w(f"| {f} | {rt} | {c} | {recs_txt} |")
+if not agg: w("| - | - | 0 | none |")
+w("")
+w("### 4.2 Forms the baseline has no detector for")
+w("")
+w("| form | asks | reported through a marker of the same decision | other asks in the exchange, decision not named as the same |")
+w("|---|---|---|---|")
+for f in ["announced-file-ask", "unannounced-write", "unannounced-edit", "unmarked-chat", "other", "bash-or-script", "legacy-file-key"]:
+    rs = [r for r in all_rows if r["form"] == f]
+    if not rs: continue
+    w(f"| {f} | {q_sum(rs)} | {q_sum(rs, lambda r: r['via'])} | {sum(r['q'] for r in rs if not r['via'] and res.get(r['uuid'], {}).get('exchange_n', 0) > 0)} |")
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
+        rep = q_sum([r for r in all_rows if r["form"] == f], key="det")
+        w(f"| {f} | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree; {rep} of {c} reported on the unedited tree through a marker of the same decision |")
+        if c - rep:
+            fails.append(f"{f}: {c-rep} of {c} asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22")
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
index ecbc4450a..0b296dde0 100644
--- a/.dev/issues/1298/coverage/baseline.py
+++ b/.dev/issues/1298/coverage/baseline.py
@@ -84,7 +84,8 @@ def parse_settled():
                 c = [x.strip() for x in ln.strip().strip("|").split("|")]
                 if re.fullmatch(r"[0-9a-f]{8}-[0-9a-f-]{27}", c[0]):
                     rows.append({"batch": n, "src": sec, "uuid": c[0], "form": c[2], "route": c[3], "state": c[4],
-                                 "answered_by": c[5], "q": int(c[6]), "origin": c[7]})
+                                 "answered_by": c[5], "q": int(c[6]), "origin": c[7],
+                                 "note": c[8] if len(c) > 8 else ""})
     return rows
 
 
diff --git a/.dev/issues/1298/coverage/summary.md b/.dev/issues/1298/coverage/summary.md
index 758de156f..f120f2f64 100644
--- a/.dev/issues/1298/coverage/summary.md
+++ b/.dev/issues/1298/coverage/summary.md
@@ -10,19 +10,19 @@ Working file, never staged. Frozen at 2026-12-17T23:21:03Z; eligible logs at fre
 
 ## 2. Asks and misses per form
 
-`asks` counts questions (one record can hold several); `rows` counts settled rows. The miss columns are the Task 1 kinds the baseline can measure: **not reported** (a labelled ask `detect_asks` does not return; for a form with no detector, every ask), **invented** (`detect_asks` returns an ask no reader labelled), **wrongly settled** (the readers say open, the sweep settles it). Forms with no detector show `-` where a kind cannot occur.
+`asks` counts questions (one record can hold several); `rows` counts settled rows. The miss columns are the Task 1 kinds the baseline can measure: **not reported** (a labelled ask `detect_asks` does not return; for a form with no detector, every ask except a file ask whose settled row names a reported marker as the same decision), **invented** (`detect_asks` returns an ask no reader labelled), **wrongly settled** (the readers say open, the sweep settles it). Forms with no detector show `-` where a kind cannot occur.
 
 | form | rows | asks | answered | open | reported | not reported | invented | wrongly settled |
 |---|---|---|---|---|---|---|---|---|
 | marker | 65 | 78 | 65 | 13 | 78 | 0 | 0 | 3 |
 | selection | 9 | 9 | 9 | 0 | 9 | 0 | 0 | 0 |
 | dispatch | 8 | 8 | 8 | 0 | 8 | 0 | 2 | 0 |
-| announced-file-ask | 3 | 3 | 2 | 1 | 0 | 3 | - | - |
-| unannounced-write | 6 | 6 | 3 | 3 | 0 | 6 | - | - |
+| announced-file-ask | 3 | 3 | 2 | 1 | 1 | 2 | - | - |
+| unannounced-write | 6 | 6 | 3 | 3 | 1 | 5 | - | - |
 | unmarked-chat | 129 | 129 | 100 | 29 | 0 | 129 | - | - |
-| **all** | 220 | 233 | 187 | 46 | 95 | 138 | 2 | 3 |
+| **all** | 220 | 233 | 187 | 46 | 97 | 136 | 2 | 3 |
 
-Of the 138 asks of forms with no detector, 3 sit in an exchange where `detect_asks` reports some other ask; that ask is not shown to be the same decision, so they stay counted as not reported.
+Of the 138 asks of forms with no detector, 2 are file asks whose settled row names a marker that `detect_asks` reports as the same decision (3df3d2b8 = a1eeffa0, 4210e41b = 82e0e3e0); they count as reported, because a file-borne ask counts as detected when the sweep relays an ask for that decision by any route. 1 more sit in an exchange where `detect_asks` reports some other ask whose decision the settled rows do not name as the same, so they stay counted as not reported.
 
 ## 3. Asks and misses per route tag
 
@@ -30,10 +30,10 @@ The route tag is the one the readers settled on: the three existing detectors, t
 
 | route tag | asks | reported | not reported | invented | wrongly settled | heuristic hits | note |
 |---|---|---|---|---|---|---|---|
-| sweep-marker | 79 | 78 | 1 | 0 | 3 | 0 | existing detector |
+| sweep-marker | 79 | 79 | 0 | 0 | 3 | 0 | existing detector |
 | sweep-selection | 9 | 9 | 0 | 0 | 0 | 0 | existing detector |
 | sweep-dispatch | 8 | 8 | 0 | 2 | 0 | 0 | existing detector |
-| sweep-file-write | 8 | 0 | 8 | - | - | 0 | new route (Task 18), not built on this tree |
+| sweep-file-write | 8 | 1 | 7 | - | - | 0 | new route (Task 18), not built on this tree |
 | hook-heuristic | 15 | 0 | 15 | - | - | 7 | logs only, never relays |
 | none | 114 | 0 | 114 | - | - | 5 | captured by no route as labelled |
 
@@ -41,7 +41,7 @@ The route tag is the one the readers settled on: the three existing detectors, t
 
 | miss kind | count | status |
 |---|---|---|
-| labelled ask the sweep does not report | 138 | measured: 0 of the three detector forms, 138 of forms with no detector |
+| labelled ask the sweep does not report | 136 | measured: 0 of the three detector forms, 136 of forms with no detector (after 2 file asks counted as reported through a marker of the same decision) |
 | invented ask | 2 | measured (4.3) |
 | incorrectly settled ask | 3 | measured (4.4); the reverse (reported open, readers say answered): 0 |
 | incorrect merge | 0 | measured for a marker that repeats a Bash ask of its exchange; one ask reported as two is not measurable (the baseline has no repair link) |
@@ -53,19 +53,18 @@ The route tag is the one the readers settled on: the three existing detectors, t
 
 | form | route tag | asks not reported | records |
 |---|---|---|---|
-| announced-file-ask | sweep-file-write | 3 | all 3 (no detector for this form) |
-| unannounced-write | sweep-file-write | 5 | all 5 (no detector for this form) |
-| unannounced-write | sweep-marker | 1 | all 1 (no detector for this form) |
-| unmarked-chat | hook-heuristic | 15 | all 15 (no detector for this form) |
-| unmarked-chat | none | 114 | all 114 (no detector for this form) |
+| announced-file-ask | sweep-file-write | 2 | 2 (no detector for this form) |
+| unannounced-write | sweep-file-write | 5 | 5 (no detector for this form) |
+| unmarked-chat | hook-heuristic | 15 | 15 (no detector for this form) |
+| unmarked-chat | none | 114 | 114 (no detector for this form) |
 
 ### 4.2 Forms the baseline has no detector for
 
-| form | asks | asks whose exchange holds some other sweep ask (not proven to be the same decision) |
-|---|---|---|
-| announced-file-ask | 3 | 1 |
-| unannounced-write | 6 | 1 |
-| unmarked-chat | 129 | 1 |
+| form | asks | reported through a marker of the same decision | other asks in the exchange, decision not named as the same |
+|---|---|---|---|
+| announced-file-ask | 3 | 1 | 0 |
+| unannounced-write | 6 | 1 | 0 |
+| unmarked-chat | 129 | 0 | 1 |
 
 ### 4.3 Reported but not labelled (invented asks)
 
@@ -106,14 +105,14 @@ Real asks in the settled files: 233; measured above: 233; not measured: 0 (a det
 | marker | sweep-marker | 78 of 78 reported by the baseline |
 | selection | sweep-selection | 9 of 9 reported by the baseline |
 | dispatch | sweep-dispatch | 8 of 8 reported by the baseline |
-| announced-file-ask | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree |
-| unannounced-write | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree |
+| announced-file-ask | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree; 1 of 3 reported on the unedited tree through a marker of the same decision |
+| unannounced-write | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree; 1 of 6 reported on the unedited tree through a marker of the same decision |
 | unmarked-chat | hook-heuristic (logs only, never relays) | recall 12 of 129 records |
 
 Failed criteria (no exemption list):
 
-- announced-file-ask: 3 asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22
-- unannounced-write: 6 asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22
+- announced-file-ask: 2 of 3 asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22
+- unannounced-write: 5 of 6 asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22
 - unmarked-chat: 129 asks have no relaying route; the heuristic logs 12 of 129 records and never relays (section 5)
 - marker: 3 asks the readers hold open are settled by the sweep after a later person reply (section 4.4)
 - dispatch: 2 Bash asks that never reached a person are reported as asks (section 4.3)
diff --git a/.dev/issues/1298/coverage/summary.py b/.dev/issues/1298/coverage/summary.py
index fa23fa6a2..53e94892d 100644
--- a/.dev/issues/1298/coverage/summary.py
+++ b/.dev/issues/1298/coverage/summary.py
@@ -36,6 +36,20 @@ for u, rs in by_uuid.items():
         hh = heur.get(r["uuid"], [False, False, False])
         r["hit"] = bool(hh[0]) and not hh[2]   # the heuristic only runs on a message with no marker line
 
+# a file ask whose settled note names a detected marker as the same decision counts as reported by that marker
+# (miss-definition.md: a file-borne ask counts as detected when the sweep relays an ask for that decision by any route)
+SAME = re.compile(r"same (?:decision|ask) as (?:marker |file )?([0-9a-f]{8})\b")
+via_rows = []
+for r in all_rows:
+    r["via"] = None
+    if r["form"] in FILE_FORMS and not r["det"]:
+        m = SAME.search(r.get("note", ""))
+        if m:
+            ref = next((u for u in by_uuid if u.startswith(m.group(1))), None)
+            if ref and res.get(ref, {}).get("detected", 0) > 0:
+                r["det"] = r["q"]; r["miss"] = 0; r["via"] = ref
+                via_rows.append(r)
+
 # invented asks (reported by detect_asks, never labelled) and wrongly settled asks (readers open, sweep settles)
 inv_pairs = sorted({(u, k) for _, u, k in d["unlabelled"]})
 invented = collections.Counter(k for _, k in inv_pairs)
@@ -81,7 +95,7 @@ w("")
 
 w("## 2. Asks and misses per form")
 w("")
-w("`asks` counts questions (one record can hold several); `rows` counts settled rows. The miss columns are the Task 1 kinds the baseline can measure: **not reported** (a labelled ask `detect_asks` does not return; for a form with no detector, every ask), **invented** (`detect_asks` returns an ask no reader labelled), **wrongly settled** (the readers say open, the sweep settles it). Forms with no detector show `-` where a kind cannot occur.")
+w("`asks` counts questions (one record can hold several); `rows` counts settled rows. The miss columns are the Task 1 kinds the baseline can measure: **not reported** (a labelled ask `detect_asks` does not return; for a form with no detector, every ask except a file ask whose settled row names a reported marker as the same decision), **invented** (`detect_asks` returns an ask no reader labelled), **wrongly settled** (the readers say open, the sweep settles it). Forms with no detector show `-` where a kind cannot occur.")
 w("")
 w("| form | rows | asks | answered | open | reported | not reported | invented | wrongly settled |")
 w("|---|---|---|---|---|---|---|---|---|")
@@ -92,12 +106,15 @@ for f in forms:
     if f in DETECTOR_FORMS:
         w(f"| {f} | {len(rs)} | {a} | {q_sum(rs, lambda r: r['state']=='answered')} | {q_sum(rs, lambda r: r['state']!='answered')} | {q_sum(rs, key='det')} | {q_sum(rs, key='miss')} | {invented.get(f, 0)} | {q_sum(rs, key='wrong')} |")
     else:
-        w(f"| {f} | {len(rs)} | {a} | {q_sum(rs, lambda r: r['state']=='answered')} | {q_sum(rs, lambda r: r['state']!='answered')} | 0 | {a} | - | - |")
+        w(f"| {f} | {len(rs)} | {a} | {q_sum(rs, lambda r: r['state']=='answered')} | {q_sum(rs, lambda r: r['state']!='answered')} | {q_sum(rs, key='det')} | {q_sum(rs, key='miss')} | - | - |")
 A_ = q_sum(all_rows)
 w(f"| **all** | {len(all_rows)} | {A_} | {q_sum(all_rows, lambda r: r['state']=='answered')} | {q_sum(all_rows, lambda r: r['state']!='answered')} | {q_sum(all_rows, key='det')} | {q_sum(all_rows, key='miss')} | {sum(invented.values())} | {q_sum(all_rows, key='wrong')} |")
 w("")
 fexch = sum(r["q"] for r in all_rows if r["form"] in FILE_FORMS + ("unmarked-chat",) and res.get(r["uuid"], {}).get("exchange_n", 0) > 0)
-w(f"Of the {q_sum(all_rows, lambda r: r['form'] not in DETECTOR_FORMS)} asks of forms with no detector, {fexch} sit in an exchange where `detect_asks` reports some other ask; that ask is not shown to be the same decision, so they stay counted as not reported.")
+nodet = q_sum(all_rows, lambda r: r["form"] not in DETECTOR_FORMS)
+viaq = q_sum(via_rows)
+other_ex = sum(r["q"] for r in all_rows if r["form"] in FILE_FORMS + ("unmarked-chat",) and not r["via"] and res.get(r["uuid"], {}).get("exchange_n", 0) > 0)
+w(f"Of the {nodet} asks of forms with no detector, {viaq} are file asks whose settled row names a marker that `detect_asks` reports as the same decision ({', '.join(sorted(r['uuid'][:8] + ' = ' + r['via'][:8] for r in via_rows)) or 'none'}); they count as reported, because a file-borne ask counts as detected when the sweep relays an ask for that decision by any route. {other_ex} more sit in an exchange where `detect_asks` reports some other ask whose decision the settled rows do not name as the same, so they stay counted as not reported.")
 w("")
 
 w("## 3. Asks and misses per route tag")
@@ -125,7 +142,7 @@ w("")
 mer = [(u, r) for u, rs in by_uuid.items() for r in rs if r["form"] == "marker" and r["miss"] and "dispatch" in res.get(u, {}).get("exchange_kinds", [])]
 w("| miss kind | count | status |")
 w("|---|---|---|")
-w(f"| labelled ask the sweep does not report | {q_sum(all_rows, key='miss')} | measured: {q_sum(all_rows, lambda r: r['form'] in DETECTOR_FORMS, 'miss')} of the three detector forms, {q_sum(all_rows, lambda r: r['form'] not in DETECTOR_FORMS)} of forms with no detector |")
+w(f"| labelled ask the sweep does not report | {q_sum(all_rows, key='miss')} | measured: {q_sum(all_rows, lambda r: r['form'] in DETECTOR_FORMS, 'miss')} of the three detector forms, {q_sum(all_rows, lambda r: r['form'] not in DETECTOR_FORMS, 'miss')} of forms with no detector (after {viaq} file asks counted as reported through a marker of the same decision) |")
 w(f"| invented ask | {sum(invented.values())} | measured (4.3) |")
 w(f"| incorrectly settled ask | {q_sum(all_rows, key='wrong')} | measured (4.4); the reverse (reported open, readers say answered): {sum(rep_not_reader.values())} |")
 w(f"| incorrect merge | {len(mer)} | measured for a marker that repeats a Bash ask of its exchange; one ask reported as two is not measurable (the baseline has no repair link) |")
@@ -144,18 +161,18 @@ for u, rs in by_uuid.items():
             agg[(r["form"], r["route"])][0] += r["miss"]
             agg[(r["form"], r["route"])][1].add(u[:8])
 for (f, rt), (c, us) in sorted(agg.items()):
-    recs_txt = ", ".join(sorted(us)) if f in DETECTOR_FORMS else f"all {c} (no detector for this form)"
+    recs_txt = ", ".join(sorted(us)) if f in DETECTOR_FORMS else f"{c} (no detector for this form)"
     w(f"| {f} | {rt} | {c} | {recs_txt} |")
 if not agg: w("| - | - | 0 | none |")
 w("")
 w("### 4.2 Forms the baseline has no detector for")
 w("")
-w("| form | asks | asks whose exchange holds some other sweep ask (not proven to be the same decision) |")
-w("|---|---|---|")
+w("| form | asks | reported through a marker of the same decision | other asks in the exchange, decision not named as the same |")
+w("|---|---|---|---|")
 for f in ["announced-file-ask", "unannounced-write", "unannounced-edit", "unmarked-chat", "other", "bash-or-script", "legacy-file-key"]:
     rs = [r for r in all_rows if r["form"] == f]
     if not rs: continue
-    w(f"| {f} | {q_sum(rs)} | {sum(r['q'] for r in rs if res.get(r['uuid'], {}).get('exchange_n', 0) > 0)} |")
+    w(f"| {f} | {q_sum(rs)} | {q_sum(rs, lambda r: r['via'])} | {sum(r['q'] for r in rs if not r['via'] and res.get(r['uuid'], {}).get('exchange_n', 0) > 0)} |")
 w("")
 w("### 4.3 Reported but not labelled (invented asks)")
 w("")
@@ -226,8 +243,10 @@ for f in forms:
         w(f"| {f} | {DETECTOR_FORMS[f]} | {det} of {c} reported by the baseline" + ("" if det == c else " (rest listed as failed criteria)") + " |")
         if det < c: fails.append(f"{f}: {c-det} of {c} asks are not reported by `detect_asks` on the unedited tree (section 4.1)")
     elif f in FILE_FORMS:
-        w(f"| {f} | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree |")
-        fails.append(f"{f}: {c} asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22")
+        rep = q_sum([r for r in all_rows if r["form"] == f], key="det")
+        w(f"| {f} | sweep-file-write (new `Write`/`Edit` route of Task 18) | every observed ask of this form is a `Write` record; not built on this tree; {rep} of {c} reported on the unedited tree through a marker of the same decision |")
+        if c - rep:
+            fails.append(f"{f}: {c-rep} of {c} asks are undetected on the unedited tree (the sweep reads no `Write`/`Edit` record); the named route sweep-file-write must capture them in the replay of Task 22")
     elif f == "unmarked-chat":
         w(f"| {f} | hook-heuristic (logs only, never relays) | recall {len(hit_u)} of {len(unm_u)} records |")
         fails.append(f"unmarked-chat: {c} asks have no relaying route; the heuristic logs {len(hit_u)} of {len(unm_u)} records and never relays (section 5)")
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1298/coverage/summary.md:44 anchor="a miss uses the definition of Task 1" chk=n,n,n,y family=miss-definition-narrowed fix=count every Task 1 miss kind in the per-form and per-route miss columns and in the 4.1 table: add the invented dispatch asks and the incorrectly settled marker asks under their form and route, and show every form the baseline has no detector for as not reported; if a kind cannot be measured, say so in the column instead of printing 0 covers="misses per form and per route (a miss uses the definition of Task 1)" first=start origin=new: the miss columns at summary.md:17, :19, :32-33 and the 4.1 table at summary.md:44 print 0; summary.py counts only a labelled ask that detect_asks does not return, while miss-definition.md also counts an invented ask and an incorrectly settled ask; sections 4.3 and 4.4 report both only as separate candidates.
F1.2 sev=blocking trigger=B2 ac=scope at=.dev/issues/1298/coverage/summary.md:35 anchor=.dev/issues/1298/coverage/summary.md:79 chk=n,y,n,n family=route-table-not-measured fix=report the measured heuristic hits per route tag (hits among the 15 asks tagged hook-heuristic, hits tagged none) next to the reader tag counts first=start origin=new: line 35 says 15 asks go through the hook heuristic and are "measured in section 5", while section 5 measures 12 hits; 8 of the 15 tagged rows are not heuristic hits and 5 rows tagged none are hits.
F1.3 sev=blocking trigger=B4 ac=scope at=.dev/issues/1298/coverage/summary.md:86 anchor="the share of real asks that the internal-code check (T8 in design section 3.1) would flag" chk=n,n,n,y family=t8-denominator fix=compute T8 over the text of all 233 real asks, or state the excluded count (138: 129 unmarked-chat and 9 file asks) next to the 0.18 first=start origin=new: the 0.18 (17 of 95) is measured only on the ask text detect_asks returned, so unmarked-chat and file asks are left out of "the share of real asks".
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/1298/coverage/summary.md:25 anchor=.dev/issues/1298/coverage/batch-1-settled.md:14 chk=n,y,n,n family=file-ask-same-decision-counted-as-miss fix=count a file ask as reported when its settled row names a detected marker as the same decision (3df3d2b8 same decision as a1eeffa0, batch-1-settled.md:14; 4210e41b same decision as 82e0e3e0, batch-4-settled.md:36); cut the not-reported and failed-criteria counts for announced-file-ask and unannounced-write by those rows, remove the "not shown to be the same decision" sentence and restate the route table covers="misses per form and per route (a miss uses the definition of Task 1)" first=A1 origin=late: summary.md:25 says the 3 asks in an exchange with another sweep ask are "not shown to be the same decision" while the settled rows say two of them are the same decision as a marker that the baseline reports, and miss-definition.md says a file-borne ask counts as detected when the sweep relays an ask for that decision by any route; the same claim ("not proven to be the same decision") and the all-undetected file counts stood in the first reviewed tree (section 4.2 header, failed criteria) and were not flagged there.
Saved-probe re-check hit locations (may be empty): family miss-definition-narrowed (grep -n -F -e 'baseline missed' summary.md): 0 hits
family route-table-not-measured (grep -n -F -e hook-heuristic summary.md), hit locations: 37 58 110 
family t8-denominator (grep -n -F -e 'flagged by T8' summary.md), hit locations: 92 
family file-ask-same-decision-counted-as-miss (grep -n -F -e 'same decision' summary.md), hit locations: 13 25 44 63 108 109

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
