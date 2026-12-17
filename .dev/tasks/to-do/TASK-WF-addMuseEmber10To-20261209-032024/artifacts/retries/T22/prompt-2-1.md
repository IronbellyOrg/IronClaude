8ca8cac1d1cafbd7059af9a32fd56fd35c7f8627
Review one task for spec compliance.

Task brief: 
## Task 22: Write and run the table checker

Covers: REQ-11

Depends on: Task 20, Task 21

Write ./artifacts/check_tables.py (run with uv run python) taking --page <path> (default src/superclaude/skills/ccsession-tag/MODEL-TIERS.md), --evidence <csv> (default ./artifacts/v5-evidence.csv) and --head-page <path> (the page as committed by Task 13, from git show HEAD:src/superclaude/skills/ccsession-tag/MODEL-TIERS.md saved to a temp file). It exits non-zero and prints a line per problem when: a numeric cell in 2a or a v5.0.2 table of section 3 differs from the evidence value for that model and field; a model has different values in section 2 and section 3; a model appears in both 2a and 2b, or in neither; a 2b row or a v4.3.2 table row of section 3 whose model has a row in the head page's scoreboard differs from that row (these rows are compared to the head page, not to the evidence); a 2b row with no head-page row (Claude Haiku 5.5, GPT-6.1 Terra, Muse Ember 1.0, GPT-6.2 Sol, GPT-6.2 Astra) is checked only for "Not known yet" in its score and price cells, a Status equal to the wording of Task 19, and no v5 value; a 2b model with a score has no "not found" evidence rows, except that a model named in ./artifacts/part-a-stop.md is accepted in 2b even though it has value evidence rows; a v5 row has an evidence row with no quote or no index_version_shown. On success it prints "zero mismatches". Run it and save the output to ./artifacts/check-tables-output.txt.

Acceptance criteria (ids T22.AC1 to T22.AC2):
- T22.AC1: The script exists and ./artifacts/check-tables-output.txt ends with "zero mismatches".
- T22.AC2: Running it with --page pointing at a scratch copy of the page in which one numeric cell was changed exits non-zero (shown once in the task log; the real page is not changed).
Global constraints: 
## Constraints

- The requirements are REQ-01 to REQ-14 and the corrections COR-1 to COR-5 in ./source.md. Each task has a Covers line naming the ids it delivers. Where a requirement and a correction differ, the correction wins: no CCSESSION_MODELS_REFRESH on the models.py commands; compare pgrep output for local-gateway-alias-proxy.py before and after; key from LITELLM_API_KEY through stdin with one retry using ANTHROPIC_AUTH_TOKEN on HTTP 401; max_tokens 64 in the completion call; read the proxy log only after curl returns.
- "./artifacts/" in this plan always means the artifacts folder of this package (the package folder under .dev/tasks/ that holds this plan). It is staged with git add .dev/tasks like the rest of the package.
- The folder .dev/brainstorms/20261208-ember-tier4-model-tiers-v5/ (the long requirements and design files) is local and untracked; it is never committed and the pull request text never depends on it. ./source.md carries every requirement the tasks need.
- Line numbers below are as of commit 8ba750f63 and may drift. Re-read a file before editing it.
- No code change: models.py, local-gateway-alias-proxy.py and ccsession are not edited. No other tier, window or model changes. GPT-6.2 Sol and GPT-6.2 Astra stay unplaced. Do not write suggested tier changes or recommendations to remove or replace a model.
- Nothing under ~/.claude is written, the Coder repo is not changed, and port 4078 (the shared proxy) is never contacted. Nothing under .claude/ is edited by hand (it is gitignored output of make sync-dev); never stage .claude/. Stage named paths plus git add .dev/tasks.
- A key or token is never printed, passed as a command argument, or saved in a file or log. Keys go in through stdin.
- Write plain English. No em dashes and no en dashes in any file this plan writes. A quote copied from a web page into the evidence file keeps its words but any dash character in it is replaced by a plain hyphen and the row notes "normalized".
- Date rule: the work started on 2026-12-08 UTC and ran past midnight. The ccsession data version is the UTC date on which Task 2 runs (date -u +%F) plus .1, and later tasks call it "the Task 2 version". Wherever this plan writes a date for "when Ember joined Tier 4", use the date part of that same version. If the run crosses UTC midnight again between Task 2 and commit 1, the Task 2 version stands; it only has to be higher than the versions already published.
- The baseline full-suite run on the clean HEAD (8ba750f63) had 19 failed and 11 errors (30 ids, listed in ./artifacts/baseline-summary.txt after Task 1). "No test that passed before may fail" is measured against the tests that passed in that run. The baseline ran without the gitignored .claude/ copies; later full runs have them (made by make sync-dev in Task 13), and the compare report lists any id that changes result because of that.
- The installed copy of MODEL-TIERS.md under ~/.claude changed during the work (23:22:36Z on 2026-12-08) and is a cross-check only; ./artifacts/earlier-read-values.csv holds the numbers read from it before it changed. Every number written to the repo comes from a fresh Artificial Analysis page read.
- Host-state preconditions, checked where used and never assumed: /etc/aidev02/aienv.d/defaults.sh holds T4Model04, T4Model04_WINDOW and T4_WINDOW; CCSESSION_GATEWAY_URL is set and is not the shared shim on 4078; LITELLM_API_KEY is set; the gateway serves muse-ember-1.0; the Artificial Analysis pages show Intelligence Index v5.0.2. Each failure has a stop path in the task that needs it (BLOCKED comment, no PR).
- Accepted risk: no test guards MODEL-TIERS.md (only tests/unit/test_cli_install.py:168 mentions its name), so the table checker of Task 22 is the only gate for Part A numbers.
- Commit order is fixed: commit 1 is Part B (Tasks 2 to 13), commit 2 is Part A (Tasks 14 to 27). The pull request is opened only with /sc:pr-submit --monitor 3 against base integration on IronbellyOrg/IronClaude, never merged, and only if the proof in Task 12 passed.
Start sha: 8ca8cac1d1cafbd7059af9a32fd56fd35c7f8627
Diff against the start snapshot: 
Reviewed tree: 8d69d57b06943ca305a2e19585705646b3697ecb   (start tree: 8ca8cac1d1cafbd7059af9a32fd56fd35c7f8627)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check-tables-negative.txt
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check-tables-output.txt
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py
M	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-a-stop.md

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check-tables-negative.txt (1481 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check-tables-negative.txt
@@ -0,0 +1,35 @@
+== mutation tests (scratch copies; real files unchanged)
+-- M1 numeric cell in 2a (GPT-6.2 Astra 62 -> 63)
+2a GPT-6.2 Astra intelligence: page '63' vs evidence '62'
+3 GPT-6.2 Astra: differs from the section 2a row
+2 problems
+exit=1
+-- M2 empty stop file (Haiku 4.5 and DeepSeek then lose their exception)
+2b Claude Haiku 4.5 (reasoning): evidence has a v5.0.2 score, so the model belongs in 2a
+2b DeepSeek V4.1 Flash: a 2b model with a score has no 'not found' evidence rows and is not named in the stop file
+2 problems
+exit=1
+-- M3 GPT-5.6 Sol evidence intelligence set to 47.5 (a decimal score) is caught
+2b GPT-5.6 Sol: evidence has a v5.0.2 score, so the model belongs in 2a
+1 problems
+exit=1
+-- M4 duplicate row in 2a
+Kimi K3: appears more than once in 2a
+1 problems
+exit=1
+-- M5 section 3 v4.3.2 row changed (Opus 4.8 input 5.00 -> 5.10)
+3 v4.3.2 Claude Opus 4.8: differs from the section 2b row
+3 v4.3.2 Claude Opus 4.8: differs from the head page scoreboard row
+2 problems
+exit=1
+-- M6 quote blanked in a scratch evidence copy
+evidence: GPT-6.2 Astra cached_input has no quote
+1 problems
+exit=1
+-- M7 Status wording of a no-head-row 2b row: move GPT-6.1 Terra into 2b with Not known yet cells and a wrong Status
+2b GPT-6.1 Terra: evidence has a v5.0.2 score, so the model belongs in 2a
+2b GPT-6.1 Terra: no head row and a v5 value in the evidence
+2b GPT-6.1 Terra: Status 'WRONG' is not the Task 19 wording '**Tier 2b**'
+3 v5.0.2 GPT-6.1 Terra: not in 2a
+4 problems
+exit=1
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check-tables-output.txt (94 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check-tables-output.txt
@@ -0,0 +1,2 @@
+checked 29 rows of 2a, 5 rows of 2b, 27 rows of section 3, 34 evidence models
+zero mismatches
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py (8845 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py
@@ -0,0 +1,220 @@
+"""Check the score tables of MODEL-TIERS.md against the evidence file (run with uv run python).
+
+    check_tables.py [--page PATH] [--evidence CSV] [--head-page PATH] [--stop PATH]
+
+--head-page is the page as committed by Task 13 (git show HEAD:<page> saved to a file).
+Prints one line per problem and exits 1 when there is any; otherwise prints "zero mismatches".
+"""
+import argparse
+import csv
+import re
+import sys
+from pathlib import Path
+
+DEFAULT_PAGE = "src/superclaude/skills/ccsession-tag/MODEL-TIERS.md"
+PKG = Path(__file__).resolve().parent
+FIELDS = ["intelligence", "hle_diamond", "terminal_bench_4_0", "input", "cached_input", "output", "aa_cost_per_task"]
+# model-name suffixes that are footnote markers or effort labels, not part of the model name
+NAME_RE = re.compile(r"\s*\[[a-z]\]|\s*\((?:max|low|high|xhigh|medium|0902)\)", re.I)
+
+
+def norm_name(cell):
+    n = cell
+    while True:
+        m = NAME_RE.sub("", n).strip()
+        if m == n:
+            return n
+        n = m
+
+
+def cells(line):
+    return [c.strip() for c in line.strip().strip("|").split(" | ")]
+
+
+def tables(lines):
+    """Yield (preceding_text_line, [row cell lists]) for each markdown table in lines."""
+    out, i, last_text = [], 0, ""
+    while i < len(lines):
+        if lines[i].startswith("| ") and i + 1 < len(lines) and lines[i + 1].startswith("|---"):
+            hdr = cells(lines[i])
+            rows = []
+            i += 2
+            while i < len(lines) and lines[i].startswith("| "):
+                rows.append(cells(lines[i]))
+                i += 1
+            out.append((last_text, hdr, rows))
+            continue
+        if lines[i].strip():
+            last_text = lines[i].strip()
+        i += 1
+    return out
+
+
+def section(text, start, end):
+    a = text.index(start)
+    b = text.index(end, a + len(start))
+    return text[a:b].split("\n")
+
+
+def num(cell):
+    c = cell.replace("$", "").strip()
+    try:
+        return float(c)
+    except ValueError:
+        return None
+
+
+def same_value(cell, ev):
+    """Cell text versus an evidence value."""
+    if cell.strip() == ev.strip():
+        return True
+    a, b = num(cell), num(ev)
+    return a is not None and b is not None and abs(a - b) < 1e-9
+
+
+def main():
+    ap = argparse.ArgumentParser()
+    ap.add_argument("--page", default=DEFAULT_PAGE)
+    ap.add_argument("--evidence", default=str(PKG / "v5-evidence.csv"))
+    ap.add_argument("--head-page", required=True)
+    ap.add_argument("--stop", default=str(PKG / "part-a-stop.md"))
+    a = ap.parse_args()
+    problems = []
+
+    page = Path(a.page).read_text()
+    head = Path(a.head_page).read_text()
+
+    # evidence
+    ev, rows_by_model = {}, {}
+    for r in csv.DictReader(open(a.evidence, newline="", encoding="utf-8")):
+        k = norm_name(r["model"])
+        ev.setdefault(k, {})[r["field"]] = r["value"]
+        rows_by_model.setdefault(k, []).append(r)
+    stop_text = Path(a.stop).read_text() if Path(a.stop).exists() else ""
+    stop_models = {norm_name(m) for m in re.findall(r"^## (.+)$", stop_text, re.M)}
+
+    def has_v5(k):
+        try:
+            float(ev[k]["intelligence"])
+            return True
+        except ValueError:
+            return False
+
+    def has_not_found(k):
+        return any(r["value"].strip() == "not found" for r in rows_by_model[k])
+
+    # evidence rows need quote and index_version_shown
+    for k, rows in rows_by_model.items():
+        for r in rows:
+            if not r["quote"].strip():
+                problems.append(f"evidence: {k} {r['field']} has no quote")
+            if not r["index_version_shown"].strip():
+                problems.append(f"evidence: {k} {r['field']} has no index_version_shown")
+            if not r["source_url"].strip():
+                problems.append(f"evidence: {k} {r['field']} has no source_url")
+
+    # section 2
+    s2 = section(page, "## 2. Full scoreboard", "## 3. By provider")
+    t2 = tables(s2)
+    assert len(t2) == 2, f"section 2 has {len(t2)} tables, expected 2 (2a, 2b)"
+    for label, tbl in (("2a", t2[0][2]), ("2b", t2[1][2])):
+        seen = [norm_name(r[0]) for r in tbl]
+        for k in {x for x in seen if seen.count(x) > 1}:
+            problems.append(f"{k}: appears more than once in {label}")
+    rows2a = {norm_name(r[0]): r for r in t2[0][2]}
+    rows2b = {norm_name(r[0]): r for r in t2[1][2]}
+    for k in rows2a:
+        if k in rows2b:
+            problems.append(f"{k}: in both 2a and 2b")
+    for k in ev:
+        if k not in rows2a and k not in rows2b:
+            problems.append(f"{k}: in neither 2a nor 2b")
+    for k in list(rows2a) + list(rows2b):
+        if k not in ev:
+            problems.append(f"{k}: on the page but not in the evidence file")
+
+    # 2a rows: numeric cells equal evidence; evidence must hold a v5 score
+    col2a = {name: i for i, name in enumerate(t2[0][1])}
+    names2a = ["Intelligence (v5.0.2)", "HLE-Diamond %", "Terminal-Bench 4.0 %", "Input", "Cached input", "Output", "AA $/task"]
+    for k, r in rows2a.items():
+        if k not in ev:
+            continue
+        if not has_v5(k) or k in stop_models:
+            problems.append(f"{k}: in 2a but its evidence has no v5.0.2 score (or it is a stop model)")
+        for f, col in zip(FIELDS, names2a):
+            if not same_value(r[col2a[col]], ev[k][f]):
+                problems.append(f"2a {k} {f}: page '{r[col2a[col]]}' vs evidence '{ev[k][f]}'")
+
+    # 2b rows: compare with the head page scoreboard
+    head_s2 = section(head, "## 2. Full scoreboard", "## 3. By provider")
+    head_rows = {norm_name(r[0]): r for r in tables(head_s2)[0][2]}
+    no_head_ok = {"Not known yet"}
+    no_head_status = {  # Task 19 wording of a 2b row that has no head-page row
+        "Claude Haiku 5.5": "**Tier 4** (owner placement, unscored)",
+        "GPT-6.1 Terra": "**Tier 2b**",
+        "Muse Ember 1.0": "**Tier 4**",
+        "GPT-6.2 Sol": "Candidate (not placed)",
+        "GPT-6.2 Astra": "Candidate (not placed)",
+    }
+    for k, r in rows2b.items():
+        # a 2b model has no v5.0.2 score: its evidence holds "not found" rows, unless part-a-stop.md names it
+        if k in ev and k not in stop_models:
+            if has_v5(k):
+                problems.append(f"2b {k}: evidence has a v5.0.2 score, so the model belongs in 2a")
+            elif not has_not_found(k):
+                problems.append(f"2b {k}: a 2b model with a score has no 'not found' evidence rows and is not named in the stop file")
+        if k in head_rows:
+            if r != head_rows[k]:
+                problems.append(f"2b {k}: row differs from the head page row")
+        else:
+            body = r[3:10]
+            if not all(c in no_head_ok for c in body):
+                problems.append(f"2b {k}: no head row, so score and price cells must read Not known yet")
+            if k in ev and has_v5(k) and k not in stop_models:
+                problems.append(f"2b {k}: no head row and a v5 value in the evidence")
+            if r[2] != no_head_status.get(k):
+                problems.append(f"2b {k}: Status '{r[2]}' is not the Task 19 wording '{no_head_status.get(k)}'")
+
+    # section 3
+    s3 = section(page, "## 3. By provider", "## 4. Removed and excluded models")
+    n3 = 0
+    for pre, hdr, rows in tables(s3):
+        is_v5 = "v5.0.2" in pre
+        is_old = "v4.3.2" in pre
+        if not (is_v5 or is_old):
+            problems.append(f"section 3 table without a version line before it: '{pre[:60]}'")
+            continue
+        for r in rows:
+            n3 += 1
+            k = norm_name(r[0])
+            if is_v5:
+                if k not in rows2a:
+                    problems.append(f"3 v5.0.2 {k}: not in 2a")
+                    continue
+                r2 = rows2a[k]
+                if r[1:] != [r2[2]] + r2[3:10]:
+                    problems.append(f"3 {k}: differs from the section 2a row")
+                if k in ev:
+                    for f, v in zip(FIELDS, r[2:9]):
+                        if not same_value(v, ev[k][f]):
+                            problems.append(f"3 v5.0.2 {k} {f}: page '{v}' vs evidence '{ev[k][f]}'")
+            else:
+                if k not in rows2b:
+                    problems.append(f"3 v4.3.2 {k}: not in 2b")
+                    continue
+                r2 = rows2b[k]
+                if r[1:] != [r2[2]] + r2[3:10]:
+                    problems.append(f"3 v4.3.2 {k}: differs from the section 2b row")
+                if k in head_rows and r[1:] != [head_rows[k][2]] + head_rows[k][3:10]:
+                    problems.append(f"3 v4.3.2 {k}: differs from the head page scoreboard row")
+
+    for p in problems:
+        print(p)
+    if problems:
+        print(f"{len(problems)} problems")
+        sys.exit(1)
+    print(f"checked {len(rows2a)} rows of 2a, {len(rows2b)} rows of 2b, {n3} rows of section 3, {len(ev)} evidence models")
+    print("zero mismatches")
+
+
+main()
--- M .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/part-a-stop.md (1648 bytes)
@@ -1,9 +1,15 @@
 # Part A stops: models that stay in the v4.3.2 table although a score was read
 
-Rule (Task 15): if a page does not show Intelligence Index v5.0.2 for a model, or Terminal-Bench 4.1 feeds the Terminal-Bench 4.0 value, the model is recorded here, its number is not labeled v5.0.2, and it stays in table 2b with its old numbers.
+Rule (Task 15): if a page does not show Intelligence Index v5.0.2 for a model, or prints no Intelligence Index score for it while other fields have values, or Terminal-Bench 4.1 feeds the Terminal-Bench 4.0 value, the model is recorded here, its number is not labeled v5.0.2, and it stays in table 2b with its old numbers.
 
 ## Claude Haiku 4.5 (reasoning)
 
 - Page: https://artificialanalysis.ai/models/claude-4-5-haiku (also listed at https://artificialanalysis.ai/models/creators/anthropic)
 - Quote: "Claude 4.5 Haiku (Reasoning) scores 7 on the Artificial Analysis Intelligence Index"
 - Why: neither the model page, the creator page nor the https://artificialanalysis.ai/models leaderboard text prints an index version for this model or names it, so a v5.0.2 score is not proved. The older v4.3.2 provider listing (https://artificialanalysis.ai/providers/anthropic) shows no score for it. The value 7 stays in ./v5-evidence.csv for the record and is not written to table 2a.
+
+## DeepSeek V4.1 Flash
+
+- Page: https://artificialanalysis.ai/models/deepseek-v4-1-flash
+- Quote: "Artificial Analysis Intelligence Index N/A" (the page also prints "HLE-Diamond (19.1%)", "Terminal-Bench 4.0 (26.8%)" and "In $0.30 Out $1.20 Cache discount 98%")
+- Why: the page prints v5.0.2 but no Intelligence Index score for this model, so there is no v5.0.2 score to put in table 2a. The separate release "DeepSeek V4.1 Flash 1017" scores 32; it is a different model and is not used. The page values stay in ./v5-evidence.csv for the record and the model keeps its old row in table 2b.
Delta diff from the previous reviewed tree (empty on the first review): @@ -94,7 +94,14 @@ def main():
     stop_models = {norm_name(m) for m in re.findall(r"^## (.+)$", stop_text, re.M)}
 
     def has_v5(k):
-        return ev[k]["intelligence"].strip().isdigit()
+        try:
+            float(ev[k]["intelligence"])
+            return True
+        except ValueError:
+            return False
+
+    def has_not_found(k):
+        return any(r["value"].strip() == "not found" for r in rows_by_model[k])
 
     # evidence rows need quote and index_version_shown
     for k, rows in rows_by_model.items():
@@ -110,6 +117,10 @@ def main():
     s2 = section(page, "## 2. Full scoreboard", "## 3. By provider")
     t2 = tables(s2)
     assert len(t2) == 2, f"section 2 has {len(t2)} tables, expected 2 (2a, 2b)"
+    for label, tbl in (("2a", t2[0][2]), ("2b", t2[1][2])):
+        seen = [norm_name(r[0]) for r in tbl]
+        for k in {x for x in seen if seen.count(x) > 1}:
+            problems.append(f"{k}: appears more than once in {label}")
     rows2a = {norm_name(r[0]): r for r in t2[0][2]}
     rows2b = {norm_name(r[0]): r for r in t2[1][2]}
     for k in rows2a:
@@ -138,9 +149,20 @@ def main():
     head_s2 = section(head, "## 2. Full scoreboard", "## 3. By provider")
     head_rows = {norm_name(r[0]): r for r in tables(head_s2)[0][2]}
     no_head_ok = {"Not known yet"}
+    no_head_status = {  # Task 19 wording of a 2b row that has no head-page row
+        "Claude Haiku 5.5": "**Tier 4** (owner placement, unscored)",
+        "GPT-6.1 Terra": "**Tier 2b**",
+        "Muse Ember 1.0": "**Tier 4**",
+        "GPT-6.2 Sol": "Candidate (not placed)",
+        "GPT-6.2 Astra": "Candidate (not placed)",
+    }
     for k, r in rows2b.items():
-        if k in ev and has_v5(k) and k not in stop_models:
-            problems.append(f"2b {k}: evidence has a v5.0.2 score, so the model belongs in 2a")
+        # a 2b model has no v5.0.2 score: its evidence holds "not found" rows, unless part-a-stop.md names it
+        if k in ev and k not in stop_models:
+            if has_v5(k):
+                problems.append(f"2b {k}: evidence has a v5.0.2 score, so the model belongs in 2a")
+            elif not has_not_found(k):
+                problems.append(f"2b {k}: a 2b model with a score has no 'not found' evidence rows and is not named in the stop file")
         if k in head_rows:
             if r != head_rows[k]:
                 problems.append(f"2b {k}: row differs from the head page row")
@@ -148,6 +170,10 @@ def main():
             body = r[3:10]
             if not all(c in no_head_ok for c in body):
                 problems.append(f"2b {k}: no head row, so score and price cells must read Not known yet")
+            if k in ev and has_v5(k) and k not in stop_models:
+                problems.append(f"2b {k}: no head row and a v5 value in the evidence")
+            if r[2] != no_head_status.get(k):
+                problems.append(f"2b {k}: Status '{r[2]}' is not the Task 19 wording '{no_head_status.get(k)}'")
 
     # section 3
     s3 = section(page, "## 3. By provider", "## 4. Removed and excluded models")
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:147-150 anchor="a Status equal to the wording of Task 19" chk=n,n,n,y family=T22-rule-coverage fix=in the no-head-row branch also require the Task 19 Status wording by model first=A1 origin=new: the no-head-row branch checks the seven cells but not the Status wording.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:141-143 anchor="a 2b model with a score has no \"not found\" evidence rows, except that a model named in ./artifacts/part-a-stop.md is accepted in 2b even though it has value evidence rows" chk=n,n,n,y family=T22-rule-coverage fix=require not found evidence rows for each 2b model not named in the stop file; name DeepSeek V4.1 Flash in part-a-stop.md first=A1 origin=new: the script tests for a digit-only intelligence value instead of not found rows; DeepSeek V4.1 Flash passes without either.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:96:    def has_v5(k):
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:103:    def has_not_found(k):
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:123:            problems.append(f"{k}: appears more than once in {label}")
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:142:        if not has_v5(k) or k in stop_models:
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:152:    no_head_status = {  # Task 19 wording of a 2b row that has no head-p
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:162:            if has_v5(k):
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:164:            elif not has_not_found(k):
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:173:            if k in ev and has_v5(k) and k not in stop_models:
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:175:            if r[2] != no_head_status.get(k):
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/check_tables.py:176:                problems.append(f"2b {k}: Status '{r[2]}' is not the Tas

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
