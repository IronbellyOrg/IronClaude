9cd591947f77a262d608e700d9fb56d368e964dd
Review one task for spec compliance.

Task brief: ## Task 1: Count only answer-key blocking defects in joint_report.py

In `20261116-levers-report/joint_report.py`, next to the loop that builds `n_items` and `n_blk` (lines 38-43), also keep a per-document set of ground-truth item IDs whose `blocking_in_implement` is true (for example `blk_ids[d.name]`). In `collect()` (line 97), set `blk` to the size of the intersection of `set(s["gt_covered_blocking"])` with `blk_ids[doc]` instead of `len(s["gt_covered_blocking"])`. Leave `agg()` (line 147) and every other field unchanged, so a document with no blocking defects is still left out of `blocking_found_fraction`.

Acceptance criteria:
- T1.AC1: A covered ID that is not blocking in the answer key, an unknown ID and a repeated ID add nothing to `blk`.
- T1.AC2: `agg()` output keys and every non-recall value are unchanged for the same inputs.
- T1.AC3: The three existing tests in `20261116-levers-report/tests/test_joint_report.py` still pass.
Global constraints: ## Constraints

- All paths are under `.dev/eval-workspaces/tasklist-review-panel/` unless stated otherwise.
- Do not edit `20261116-severity-test/results/metrics.json`, `20261116-severity-test/results/report.md`, `20261116-severity-test/RESULTS.md`, `20261116-levers-report/REPORT.md` or `20261116-levers-report/metrics.json`: restating archived figures needs the owner's approval, which is not yet given.
- Do not change `src/superclaude/cli/review/data/review-default.json` or `review-panel.wonsol.json`.
- Change only the blocking-recall numerator. Found fraction, matched rows, wrong blockers, timing, bootstrap settings and the exclusion of documents with no blocking defects keep their present behaviour.
- Never write that the joint report was rebuilt, and never write that the missing inputs are permanently lost; the correct wording is that they are absent from the repository and loss is not established.
- Run Python through UV only (`uv run ...`).
Start sha: 9cd591947f77a262d608e700d9fb56d368e964dd
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/joint_report.py b/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/joint_report.py
index 5ade60e07..0ce9f97a9 100644
--- a/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/joint_report.py
+++ b/.dev/eval-workspaces/tasklist-review-panel/20261116-levers-report/joint_report.py
@@ -35,12 +35,13 @@ a = ap.parse_args()
 out = Path(a.out)
 out.mkdir(parents=True, exist_ok=True)
 
-n_items, n_blk = {}, {}
+n_items, n_blk, blk_ids = {}, {}, {}
 for d in sorted(Path(a.gt).iterdir()):
     f = d / "ground-truth.json"
     if f.is_file():
         it = json.load(open(f))["items"]
         n_items[d.name], n_blk[d.name] = len(it), sum(bool(i.get("blocking_in_implement")) for i in it)
+        blk_ids[d.name] = {i["id"] for i in it if i.get("blocking_in_implement")}
 
 rules = []
 for r in a.arm_rule:
@@ -93,7 +94,7 @@ def collect(source, scoring, run_dirs, invalid_dir):
             rev = rj.get("reviewers") or {}
             m = re.search(r"-r(\d+)", run)
             rows.append(dict(source=source, arm=arm, doc=doc, rep=int(m.group(1)) if m else 0, run=run, original=is_inv or ".original" in run,
-                             found=len(s["gt_covered_any"]), blk=len(s["gt_covered_blocking"]), rows_blk=s["ledger_rows_blocking"],
+                             found=len(s["gt_covered_any"]), blk=len(set(s["gt_covered_blocking"]) & blk_ids.get(doc, set())), rows_blk=s["ledger_rows_blocking"],
                              matched=s["blocking_rows_gt_matched"], wrong=s["wrong_blockers"], rows=s["ledger_rows_total"],
                              elapsed=tj.get("panel_elapsed_s"), conc=rj.get("concurrent_panels_at_start"),
                              killed=any(v.get("killed") for v in rev.values()),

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
