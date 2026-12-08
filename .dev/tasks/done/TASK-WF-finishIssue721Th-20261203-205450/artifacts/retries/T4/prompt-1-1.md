d001ba79f83fbb75ef423b21b59b0e55959f596e
Review one task for spec compliance.

Task brief: 
## Task 4: Recompute the simple versus medium line from the rebuilt data

Depends on: Task 3

The owner's rule: the line `band_simple_medium_h` is "the range from the evidence". On the old snapshot `4ee616f7a807` the three records with complete working time that the claim labelled medium took 4.05, 5.08 and 5.15 hours and none was below 4; no simple record had complete coverage. From `.dev/estimation/dataset/<new id>/dataset.jsonl` take the records with `active_coverage` `complete` and read working time as `union_hours` of the entry with `idle_seconds` 900 in `active_hours_by_threshold` (`src/superclaude/cli/estimate/active_time.py:149-152`), never `summed_hours`: working time is never the sum of agent hours (`refs/estimate.md`, definition of working time). Group them by the recorded complexity word of the claim. Write `.dev/estimation/evidence/band-simple-medium.md` with, per recorded word (simple, medium, complex): n, the smallest and the largest working time, and the record identifiers (issue key only for public repositories, counts only for non-public). The value is 4 when the largest simple time is at most 4 and the smallest medium time is at least 4, or when one side has no complete record; when the two sides overlap or the gap lies elsewhere, the value is the whole hour inside the gap (the lowest whole hour that is at least the largest simple time and at most the smallest medium time), and when no whole hour fits, keep 4 and say why. The file states the chosen value, whether it differs from the 4 hours of the rubric in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, and which side rests on thin data.

Acceptance criteria:
- T4.AC1: `.dev/estimation/evidence/band-simple-medium.md` holds the chosen number in one line of the form `band_simple_medium_h: <number>` and the n per word.
- T4.AC2: Every figure in it is reproduced by the `uv run python -I` call quoted in the file, which reads `union_hours` at `idle_seconds` 900.
- T4.AC3: When the number is not 4 the file says plainly that the data moved the line and by how much.
Global constraints: 
## Constraints

- The owner's brief is `.dev/issues/721/owner-wrapup-1.md`; its decisions are final and are restated in the tasks. Owner values: floor 3, primary idle threshold 900 seconds, clock end `merge`, range quantiles p25 and p75, no extra allowance (`allowance_form` `total_share` with `allowance` 0), simple versus medium line recomputed from the rebuilt data (4 hours unless the data moves it). Acceptance margin, confusion cap and minimum evaluable coverage (id O-9) are "not applicable: no earlier estimator, owner decision 3 Dec 2026". Do not build `superclaude estimate backtest`.
- Work on the branch `clayphi/issue-721-wrapup` (already created from `origin/integration`). Never commit to `integration`, `master` or `main`. Never merge. Never force-push. Never add a remote. Push and the pull request are made by the coordinator session with `/sc:pr-submit --monitor 3`, not by a task. After the pull request is open and its reviews are handled, the coordinator (not a task) writes `.dev/issues/721/result.md` as `owner-wrapup-1.md` asks under "Report back": the new coverage counts, the final values, what the table says for the classes that now have a figure, anything the code refused, and the pull request link. Task 3, Task 4 and Task 9 leave the figures for that report in their evidence files.
- Use UV for every Python run (`uv run pytest`, `uv run python -I`, `uv run superclaude ...`). No network call is needed or allowed in this plan (`rebuild` is offline).
- Commit nothing from a non-public repository: everything under `.dev/estimation/local/` stays ignored by `.dev/estimation/.gitignore`. Public and non-public records stay in their own folders as the snapshot rules say.
- Edit skill text only under `src/superclaude/skills/sc-issue-protocol/`; run `make sync-dev` then `make verify-sync` after a skill text change. The dev copies that `make sync-dev` writes under `.claude/` are never staged and `git add -f` is never used.
- `.dev/tasks/` is always staged with `git add .dev/tasks` when a commit is made. Commit messages end with the line `Co-Authored-By: Claude Code <noreply@anthropic.com>`. Untracked `.dev/issues/` and `.dev/reflect/` files may stay untracked.
- Order matters: `policy.json` is edited before the dataset is rebuilt (a snapshot records the policy hash and `estimate build-table` refuses a mismatch), and `data/estimate-table.json` is rebuilt after the last edit of `refs/estimate.md` (its header holds the definitions hash and the lookup refuses a table whose hash differs).
- Snapshot names: `4af79006e845` is the first snapshot (it holds `survey.json`, `survey-local.json`, `raw/` and `transcript-intervals.jsonl`, and is the input of the rebuild); `4ee616f7a807` is the old rebuilt dataset (the one the old counts 7, 16 and 32 of its 55 public records come from, and the one several tests name). The rebuild writes a third snapshot, called the new snapshot below, and its id is read from the command output.
Start sha: d001ba79f83fbb75ef423b21b59b0e55959f596e
Diff against the start snapshot: 
diff --git a/.dev/estimation/evidence/band-simple-medium.md b/.dev/estimation/evidence/band-simple-medium.md
new file mode 100644
index 000000000..1a3f2802d
--- /dev/null
+++ b/.dev/estimation/evidence/band-simple-medium.md
@@ -0,0 +1,85 @@
+# Simple versus medium line, recomputed from the rebuilt data (3 Dec 2026)
+
+band_simple_medium_h: 4
+
+Source: snapshot `941292874988` (the fresh build of 3 Dec 2026, see `dataset-rebuild-20261203.md`). Records with `active_coverage` `complete` only. Working time is `union_hours` of the entry with `idle_seconds` 900 in `active_hours_by_threshold` (never `summed_hours`). Words are the recorded complexity word of the claim.
+
+| Recorded word | n (complete coverage) | Smallest working time (h) | Largest working time (h) | Records |
+|---|---|---|---|---|
+| simple | 0 | none | none | none |
+| medium | 3 | 4.05 | 5.15 | public issues 599, 676, 780 |
+| complex | 4 | 0.40 | 15.57 | public issues 571, 764, 668, 326 |
+
+Non-public records with complete coverage: 0 (count only). Records with complete coverage in all: 7 (7 public, 0 non-public), the same seven as in the old snapshot `4ee616f7a807`.
+
+## Rule and result
+
+The value is 4 when the largest simple time is at most 4 and the smallest medium time is at least 4, or when one side has no complete record. There is no simple record with complete coverage, so the rule gives 4.
+
+- Differs from the 4 hours of the rubric in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: no. The data did not move the line.
+- Thin data: the simple side rests on nothing (n=0), so the lower side of the line cannot be tested; the medium side rests on 3 records, all at or above 4 hours (smallest 4.05). The complex word has n=4, and one of those four took 0.40 hours.
+
+## Reproduction
+
+The call below prints every figure in this file (run from the repository root with `uv run python -I`; it reads `dataset.jsonl` of both sides of the snapshot and prints no non-public repository name):
+
+```python
+import json
+from pathlib import Path
+
+S = "941292874988"
+sides = {
+    "public": Path(f".dev/estimation/dataset/{S}/dataset.jsonl"),
+    "non-public": Path(f".dev/estimation/local/{S}/dataset.jsonl"),
+}
+rows = {}  # word -> list of (hours, side, record_key)
+total = {"public": 0, "non-public": 0}
+for side, path in sides.items():
+    for line in path.read_text(encoding="utf-8").splitlines():
+        if not line.strip():
+            continue
+        r = json.loads(line)
+        if r["active_coverage"] != "complete":
+            continue
+        total[side] += 1
+        bucket = next(b for b in r["active_hours_by_threshold"] if b["idle_seconds"] == 900)
+        rows.setdefault(r["claim_complexity"] or "none-recorded", []).append(
+            (bucket["union_hours"], side, r["record_key"])
+        )
+print("records with complete coverage:", total)
+for word in ("simple", "medium", "complex", "none-recorded"):
+    rs = sorted(rows.get(word, []))
+    if not rs:
+        print(f"{word}: n=0")
+        continue
+    ids = [k.split("#")[-1] for h, s, k in rs if s == "public"]
+    nonpub = sum(1 for h, s, k in rs if s == "non-public")
+    print(
+        f"{word}: n={len(rs)} smallest={rs[0][0]:.2f} largest={rs[-1][0]:.2f} "
+        f"public issues={ids} non-public count={nonpub}"
+    )
+simple, medium = rows.get("simple", []), rows.get("medium", [])
+largest_simple = max((h for h, _, _ in simple), default=None)
+smallest_medium = min((h for h, _, _ in medium), default=None)
+print("largest simple:", largest_simple, "smallest medium:", smallest_medium)
+if largest_simple is None or smallest_medium is None or (largest_simple <= 4 <= smallest_medium):
+    value = 4
+else:
+    import math
+
+    lo, hi = math.ceil(largest_simple), math.floor(smallest_medium)
+    value = lo if lo <= hi else 4
+print("band_simple_medium_h:", value)
+```
+
+Output, pasted unedited:
+
+```text
+records with complete coverage: {'public': 7, 'non-public': 0}
+simple: n=0
+medium: n=3 smallest=4.05 largest=5.15 public issues=['599', '676', '780'] non-public count=0
+complex: n=4 smallest=0.40 largest=15.57 public issues=['571', '764', '668', '326'] non-public count=0
+none-recorded: n=0
+largest simple: None smallest medium: 4.053611
+band_simple_medium_h: 4
+```


Codegraph context
index_state: fresh
checked_at: 2026-12-03T20:32:18Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721
call codegraph only when index_state: fresh, never to widen scope
Q2b: not run for this task (no source symbol changed).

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
