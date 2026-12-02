f8eb4f83778f05f607aeb7ccee9bc9908b4f7df9
Review one task for spec compliance.

Task brief: ## Task 1: Add optional served-model, token-lane, reconciliation and format groups to the validator

In `src/superclaude/cli/review/telemetry.py` add a new constant `OPTIONAL_REVIEWER_GROUPS` next to `REVIEWER_GROUPS` (do not add keys to `REVIEWER_GROUPS`, `REVIEWER_TOP` or the `required` list inside `validate_record`). It defines five optional top-level groups of a `reviewer_run` record:

- `call_evidence`: the reviewer's own call. `served_model` (a short label or null), `proof` (one of `gateway`, `transcript`, `label-only`, `none`), `status` (one of `served`, `substituted`, `unserved`, `unknown`).
- `grader_evidence`: the grader call that graded this run's output, with exactly the same three keys and vocabularies as `call_evidence`. It lives on the reviewer record, never on a row of its own.
- `token_lane`: `lane` (one of `reported`, `gateway`, `transcript`), `tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out` (each a non-negative integer or null), `usd` (a non-negative number or null).
- `reconciliation`: `status` (one of `match`, `mismatch`, `unknown`), `delta_tokens` (an integer or null).
- `formats`: `finding_format`, `parser`, `ledger_schema` (each a short label or null; this is goal G3).

Extend the `allowed` set in `validate_record` with these five names, and add a helper that validates each group only when the key is present: it must be an object, may not hold unknown nested keys, enumerated values must be in their vocabulary, labels must match `_RUN_ID`, counts must be integers (not booleans) at or above zero. Add the rule, applied to both `call_evidence` and `grader_evidence`, that `status == "served"` requires `proof == "gateway"` and a non-null `served_model`; transcript, label-only or absent proof can never be `served` (transcript proof may only accompany `unknown`, `substituted` or `unserved`) (the proof rule of `docs/reference/model-aliases.md`: a resolved label does not prove the backend model, and unknown attribution stays unknown). Outcome records are unchanged.

Acceptance criteria:
- `validate_record` returns `[]` for the unchanged `reviewer_record()` and `outcome_record()` fixtures of `tests/review/test_review_telemetry.py` and for a record carrying any one of the five groups or all five.
- A record with an unknown nested key, a wrong type, a boolean count, a negative count, a value outside a vocabulary or a free-text label (spaces or longer than 64 characters) returns at least one error naming the group and key.
- In both `call_evidence` and `grader_evidence`, each of these returns an error: `status: served` with `proof: label-only`, with `proof: transcript`, with `proof: none`, and with `proof: gateway` but a null `served_model`; while `status: served` with `proof: gateway` and a non-null `served_model` is accepted, and `status: unknown` with `proof: none` or `proof: transcript` is accepted.
- `REVIEWER_GROUPS`, `REVIEWER_TOP` and `OUTCOME_KEYS` are byte-for-byte unchanged, and `validate_record` still reports a missing key for every required key.
- Callers kept working: `append_record` (called by `append_cmd` in `src/superclaude/cli/review/telemetry_cmd.py`) and `load` (called by `load_cmd`) both go through `validate_record` and need no signature change.
Global constraints: ## Constraints

- Allowed edits are exactly three files: `src/superclaude/cli/review/telemetry.py`, `src/superclaude/cli/review/telemetry_cmd.py` and `tests/review/test_review_telemetry.py`. If a task needs any other file, stop and write that need into the pull request body; do not widen the scope.
- Do not touch tier files, panel templates, reflect contract 1.9.0 stable fields, verdict expectations, Wave 4R, protected evidence folders, the lab (issue 487) or the future ledger and parser owners (issues 1040 and 1043). Record the formats actually used; never require a future format to exist.
- Keep `SCHEMA_VERSION` as `review-telemetry/1`, the required key tuples (`REVIEWER_TOP`, `REVIEWER_GROUPS`, `OUTCOME_KEYS`), append-only files, supersession, the `model_scores` view and stratum separation unchanged. Every addition is optional, validated only when present, and rejected with an error when malformed.
- No raw transcript, request body, credential or document text may enter a record: every new string is a short label matching the existing `_RUN_ID` pattern or a fixed vocabulary word.
- Dollar amounts are optional and never part of reconciliation.
- A grader call is never stored as its own `reviewer_run` row: `model_scores` counts every row of `reviewer_runs` and sums its cost counters, so a grader row would inflate reviewer run and cost cohorts. Grader evidence rides on the reviewer record it graded, in its own optional `grader_evidence` group. No new record kind is added and `_VIEW` stays unchanged.
- Only gateway (proxy) evidence can make a call `served`. A transcript's model field and a model's self-identification are frontend attribution, not backend proof (`docs/reference/model-aliases.md`, evaluation rule: "A successful text reply or model self-identification does not prove which backend answered"), so transcript evidence can never produce `served`.
- Size target: about 350 changed lines in total (an estimate, not a cap). If the work needs a producer change or a data migration outside the three files, re-estimate and stop.
Start sha: f8eb4f83778f05f607aeb7ccee9bc9908b4f7df9
Diff against the start snapshot: Touched files: src/superclaude/cli/review/telemetry.py
diff --git a/src/superclaude/cli/review/telemetry.py b/src/superclaude/cli/review/telemetry.py
index 59a12cf6a..054ef1059 100644
--- a/src/superclaude/cli/review/telemetry.py
+++ b/src/superclaude/cli/review/telemetry.py
@@ -115,6 +115,24 @@ STRATA = (
 )  # owner decision D3: every record may carry a stratum tag; strata are never pooled
 
 
+# Optional reviewer_run groups (RP-9). None of them is required, so records written before
+# these groups existed stay valid; each is validated only when present. All nested keys of
+# a present group must be given (a value may be null), and unknown nested keys are rejected.
+_EVIDENCE_KEYS = ("served_model", "proof", "status")
+TOKEN_COUNTERS = ("tokens_in", "tokens_cache_read", "tokens_cache_write", "tokens_out")
+OPTIONAL_REVIEWER_GROUPS: dict[str, tuple[str, ...]] = {
+    "call_evidence": _EVIDENCE_KEYS,  # the reviewer's own call
+    "grader_evidence": _EVIDENCE_KEYS,  # the grader call that graded this run; never its own row
+    "token_lane": ("lane",) + TOKEN_COUNTERS + ("usd",),
+    "reconciliation": ("status", "delta_tokens"),
+    "formats": ("finding_format", "parser", "ledger_schema"),  # goal G3
+}
+EVIDENCE_PROOFS = ("gateway", "transcript", "label-only", "none")
+EVIDENCE_STATUSES = ("served", "substituted", "unserved", "unknown")
+TOKEN_LANES = ("reported", "gateway", "transcript")
+RECONCILIATION_STATUSES = ("match", "mismatch", "unknown")
+
+
 def new_record_id() -> str:
     return uuid.uuid4().hex
 
@@ -193,6 +211,102 @@ def task_variables(
 # ---------------------------------------------------------------- validation
 
 
+def _is_count(v: Any) -> bool:
+    return isinstance(v, int) and not isinstance(v, bool) and v >= 0
+
+
+def _is_label(v: Any) -> bool:
+    return v is None or (isinstance(v, str) and bool(_RUN_ID.match(v)))
+
+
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
+def _optional_group_errors(rec: dict) -> list[str]:
+    """Errors of the optional RP-9 groups of a reviewer_run record; absent groups are valid."""
+    errors: list[str] = []
+    for group, keys in OPTIONAL_REVIEWER_GROUPS.items():
+        if group not in rec:
+            continue
+        sub = rec[group]
+        if not isinstance(sub, dict):
+            errors.append(f"{group} must be an object")
+            continue
+        for key in keys:
+            if key not in sub:
+                errors.append(f"missing key '{group}.{key}'")
+        for key in sub:
+            if key not in keys:
+                errors.append(f"unknown key '{group}.{key}'")
+
+        def bad(key: str, why: str, group: str = group) -> None:
+            errors.append(f"{group}.{key} {why}")
+
+        if group in ("call_evidence", "grader_evidence"):
+            if "served_model" in sub and not _is_label(sub["served_model"]):
+                bad("served_model", "must be a short label or null")
+            if "proof" in sub and sub["proof"] not in EVIDENCE_PROOFS:
+                bad("proof", "must be one of " + ", ".join(EVIDENCE_PROOFS))
+            if "status" in sub and sub["status"] not in EVIDENCE_STATUSES:
+                bad("status", "must be one of " + ", ".join(EVIDENCE_STATUSES))
+            # Only gateway (proxy) evidence proves the backend; a transcript or a model's own
+            # words are frontend attribution (docs/reference/model-aliases.md).
+            if sub.get("status") == "served" and (
+                sub.get("proof") != "gateway" or sub.get("served_model") is None
+            ):
+                bad(
+                    "status",
+                    "may be 'served' only with proof 'gateway' and a served_model",
+                )
+        elif group == "token_lane":
+            if "lane" in sub and sub["lane"] not in TOKEN_LANES:
+                bad("lane", "must be one of " + ", ".join(TOKEN_LANES))
+            for key in TOKEN_COUNTERS:
+                if key in sub and sub[key] is not None and not _is_count(sub[key]):
+                    bad(key, "must be a non-negative integer or null")
+            usd = sub.get("usd")
+            if usd is not None and (
+                isinstance(usd, bool) or not isinstance(usd, (int, float)) or usd < 0
+            ):
+                bad("usd", "must be a non-negative number or null")
+        elif group == "reconciliation":
+            before = len(errors)
+            if "status" in sub and sub["status"] not in RECONCILIATION_STATUSES:
+                bad("status", "must be one of " + ", ".join(RECONCILIATION_STATUSES))
+            delta = sub.get("delta_tokens")
+            if delta is not None and (
+                isinstance(delta, bool) or not isinstance(delta, int)
+            ):
+                bad("delta_tokens", "must be an integer or null")
+            # A stored result is only a claim: it must equal the recomputation.
+            if len(errors) == before and sub != reconcile(rec):
+                bad("status", f"does not match the recomputed {reconcile(rec)}")
+        else:  # formats
+            for key in keys:
+                if key in sub and not _is_label(sub[key]):
+                    bad(key, "must be a short label or null")
+    return errors
+
+
 def validate_record(rec: Any) -> list[str]:
     """Schema errors of one telemetry record (an empty list means valid)."""
     if not isinstance(rec, dict):
@@ -203,7 +317,10 @@ def validate_record(rec: Any) -> list[str]:
         errors.append(f"schema_version must be '{SCHEMA_VERSION}'")
     if kind == "reviewer_run":
         required: list[str] = list(REVIEWER_TOP) + list(REVIEWER_GROUPS) + ["context"]
-        allowed = set(required) | {"supersedes", "stratum"}
+        allowed = (
+            set(required) | {"supersedes", "stratum"} | set(OPTIONAL_REVIEWER_GROUPS)
+        )
+        errors.extend(_optional_group_errors(rec))
         for key in required:
             if key not in rec:
                 errors.append(f"missing key '{key}'")
@@ -328,11 +445,23 @@ def _flatten_reviewer(rec: dict) -> dict:
     row["context_arm"] = ctx.get("arm")
     row["context_replicate"] = ctx.get("replicate")
     row["context_json"] = json.dumps(ctx, sort_keys=True)
+    for col, group, key in _optional_columns():
+        row[col] = (rec.get(group) or {}).get(key)
     return row
 
 
+def _optional_columns() -> list[tuple[str, str, str]]:
+    """(column, group, key) of every optional RP-9 field, in schema order."""
+    return [
+        (f"{group}_{key}", group, key)
+        for group, keys in OPTIONAL_REVIEWER_GROUPS.items()
+        for key in keys
+    ]
+
+
 def _reviewer_columns() -> list[str]:
-    template = _flatten_reviewer({})
+    optional = [col for col, _, _ in _optional_columns()]
+    template = {k: v for k, v in _flatten_reviewer({}).items() if k not in optional}
     for group, keys in REVIEWER_GROUPS.items():
         for key in keys:
             if key == "by_severity":
@@ -340,7 +469,8 @@ def _reviewer_columns() -> list[str]:
                     template.setdefault(f"output_by_severity_{sev}", None)
             else:
                 template.setdefault(f"{group}_{key}", None)
-    return list(template)
+    # Optional RP-9 groups come last, so the column order of an older database is a prefix.
+    return list(template) + optional
 
 
 def _sql_value(v: Any) -> Any:
@@ -400,6 +530,12 @@ def load(directory: str | Path, db_path: str | Path) -> dict:
             )
             + ")"
         )
+        # A database made before the optional groups existed lacks their columns: add them
+        # (empty), so old rows keep NULL and no data is migrated.
+        have = {row[1] for row in con.execute("PRAGMA table_info(reviewer_runs)")}
+        for col in rcols:
+            if col not in have:
+                con.execute(f'ALTER TABLE reviewer_runs ADD COLUMN "{col}"')
         counts = {"reviewer_runs": 0, "outcomes": 0, "invalid": []}
         for path, no, line in _iter_lines(directory):
             where = f"{path}:{no}"
@@ -441,6 +577,12 @@ def load(directory: str | Path, db_path: str | Path) -> dict:
             "SELECT COUNT(*) FROM outcomes o JOIN reviewer_runs r ON o.reviewer_record_id = r.record_id "
             "WHERE o.stratum IS NOT NULL AND o.stratum IS NOT r.stratum"
         ).fetchone()[0]
+        counts["reconciliation"] = dict.fromkeys(RECONCILIATION_STATUSES, 0)
+        for status, n in con.execute(
+            "SELECT reconciliation_status, COUNT(*) FROM reviewer_runs "
+            "WHERE reconciliation_status IS NOT NULL GROUP BY reconciliation_status"
+        ):
+            counts["reconciliation"][status] = n
         con.commit()
         return counts
     finally:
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
