c0e4cd50d14b7fdf446901a73eca4f547019fb7c
Review one task for spec compliance.

Task brief:   ## Task 2: Add the token reconciliation function and make validation enforce it
  
  Depends on: Task 1
  
  In `src/superclaude/cli/review/telemetry.py` add a public `reconcile(rec: dict) -> dict` returning `{"status": ..., "delta_tokens": ...}`. Compared quantities: the four counters of the existing `cost` group (`tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`) against the same four counters of `token_lane`; cache counters are compared as separate lines, never folded into input. Rules: no `token_lane` group, or any counter null on either side, gives `unknown` with `delta_tokens` null; otherwise all four equal gives `match` with delta 0; otherwise `mismatch` with `delta_tokens` the sum of the absolute per-counter differences. Never infer a missing number, never use `usd`. In `validate_record`, when a `reconciliation` group is present it must equal `reconcile(rec)`; a stored `match` that does not recompute is an error. Absence of the group is valid and is not treated as proof of a valid quality run.
  
  Acceptance criteria:
  - `reconcile` returns `match` for equal counters, `mismatch` with the correct summed delta for one differing counter, and `unknown` for a record without `token_lane` and for a lane with any null counter; it never raises on a legacy record.
  - `validate_record` rejects a record whose stored `reconciliation` disagrees with the recomputed value, and accepts one that agrees.
  - `usd` present or absent never changes the `reconcile` result.
Global constraints:   ## Constraints
  
  - Allowed edits are exactly three files: `src/superclaude/cli/review/telemetry.py`, `src/superclaude/cli/review/telemetry_cmd.py` and `tests/review/test_review_telemetry.py`. If a task needs any other file, stop and write that need into the pull request body; do not widen the scope.
  - Do not touch tier files, panel templates, reflect contract 1.9.0 stable fields, verdict expectations, Wave 4R, protected evidence folders, the lab (issue 487) or the future ledger and parser owners (issues 1040 and 1043). Record the formats actually used; never require a future format to exist.
  - Keep `SCHEMA_VERSION` as `review-telemetry/1`, the required key tuples (`REVIEWER_TOP`, `REVIEWER_GROUPS`, `OUTCOME_KEYS`), append-only files, supersession, the `model_scores` view and stratum separation unchanged. Every addition is optional, validated only when present, and rejected with an error when malformed.
  - No raw transcript, request body, credential or document text may enter a record: every new string is a short label matching the existing `_RUN_ID` pattern or a fixed vocabulary word.
  - Dollar amounts are optional and never part of reconciliation.
  - A grader call is never stored as its own `reviewer_run` row: `model_scores` counts every row of `reviewer_runs` and sums its cost counters, so a grader row would inflate reviewer run and cost cohorts. Grader evidence rides on the reviewer record it graded, in its own optional `grader_evidence` group. No new record kind is added and `_VIEW` stays unchanged.
  - Only gateway (proxy) evidence can make a call `served`. A transcript's model field and a model's self-identification are frontend attribution, not backend proof (`docs/reference/model-aliases.md`, evaluation rule: "A successful text reply or model self-identification does not prove which backend answered"), so transcript evidence can never produce `served`.
  - Size target: about 350 changed lines in total (an estimate, not a cap). If the work needs a producer change or a data migration outside the three files, re-estimate and stop.
Start sha: c0e4cd50d14b7fdf446901a73eca4f547019fb7c
Diff against the start snapshot (touched files: src/superclaude/cli/review/telemetry.py ):
diff --git a/src/superclaude/cli/review/telemetry.py b/src/superclaude/cli/review/telemetry.py
index c75ad86ee..da7a7f9a6 100644
--- a/src/superclaude/cli/review/telemetry.py
+++ b/src/superclaude/cli/review/telemetry.py
@@ -219,6 +219,28 @@ def _is_label(v: Any) -> bool:
     return v is None or (isinstance(v, str) and bool(_RUN_ID.match(v)))
 
 
+def reconcile(rec: Any) -> dict:
+    """Compare a record's token lane with its cost counters, one counter at a time.
+
+    ``unknown`` when there is no token lane or any of the four counters is missing or null on
+    either side (a number is never inferred); otherwise ``match`` (delta 0) or ``mismatch`` with
+    ``delta_tokens`` the sum of the absolute per-counter differences. Cache counters stay their
+    own lines and ``usd`` is never used. Never raises, so legacy records give ``unknown``.
+    """
+    unknown = {"status": "unknown", "delta_tokens": None}
+    lane = rec.get("token_lane") if isinstance(rec, dict) else None
+    cost = rec.get("cost") if isinstance(rec, dict) else None
+    if not isinstance(lane, dict) or not isinstance(cost, dict):
+        return unknown
+    delta = 0
+    for key in TOKEN_COUNTERS:
+        a, b = cost.get(key), lane.get(key)
+        if not (_is_count(a) and _is_count(b)):
+            return unknown
+        delta += abs(a - b)
+    return {"status": "match" if delta == 0 else "mismatch", "delta_tokens": delta}
+
+
 def _optional_group_errors(rec: dict) -> list[str]:
     """Errors of the optional RP-9 groups of a reviewer_run record; absent groups are valid."""
     errors: list[str] = []
@@ -267,6 +289,7 @@ def _optional_group_errors(rec: dict) -> list[str]:
             ):
                 bad("usd", "must be a non-negative number or null")
         elif group == "reconciliation":
+            before = len(errors)
             if "status" in sub and sub["status"] not in RECONCILIATION_STATUSES:
                 bad("status", "must be one of " + ", ".join(RECONCILIATION_STATUSES))
             delta = sub.get("delta_tokens")
@@ -274,6 +297,9 @@ def _optional_group_errors(rec: dict) -> list[str]:
                 isinstance(delta, bool) or not isinstance(delta, int)
             ):
                 bad("delta_tokens", "must be an integer or null")
+            # A stored result is only a claim: it must equal the recomputation.
+            if len(errors) == before and sub != reconcile(rec):
+                bad("status", f"does not match the recomputed {reconcile(rec)}")
         else:  # formats
             for key in keys:
                 if key in sub and not _is_label(sub[key]):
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
