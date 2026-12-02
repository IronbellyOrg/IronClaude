19c08033d1e4b7f1299d837233d9a12e1ee4448a
Review one task for spec compliance.

Task brief: ## Task 5: Test validation, reconciliation and the paired G3 cases

Depends on: Task 2

In `tests/review/test_review_telemetry.py` add tests that reuse the existing `reviewer_record(**over)` fixture. Cover: a legacy record passes and every required key still fails when removed (keep `test_valid_records_pass_and_each_missing_key_fails` at line 111 untouched); each optional group alone, and all together, passes; paired G3 cases (a record with `formats` and the same record without it both validate, and the stored `formats` values are unchanged by `validate_record`); `call_evidence` and `grader_evidence` each alone and together; each `status` value in both groups, with `served` rejected for `label-only`, `transcript` and `none` proof and for `gateway` proof with a null `served_model`, `served` plus `gateway` and a model accepted, and `unknown` with `proof: none` or `proof: transcript` accepted; reconciliation match, mismatch and unknown cases; a stored `reconciliation` that disagrees with the recomputation; malformed types, unknown nested keys and free-text labels; `usd` present and absent. Add a no-text-leak check in the style of `test_no_document_text_in_any_record` for a record carrying the new groups.

Acceptance criteria:
- `uv run pytest tests/review/test_review_telemetry.py -q` passes with the new tests, and each new negative test fails when the matching validation rule is removed.
- The match, mismatch and unknown reconciliation cases and the G3 present and absent pair each have their own named test.
Global constraints: ## Constraints

- Allowed edits are exactly three files: `src/superclaude/cli/review/telemetry.py`, `src/superclaude/cli/review/telemetry_cmd.py` and `tests/review/test_review_telemetry.py`. If a task needs any other file, stop and write that need into the pull request body; do not widen the scope.
- Do not touch tier files, panel templates, reflect contract 1.9.0 stable fields, verdict expectations, Wave 4R, protected evidence folders, the lab (issue 487) or the future ledger and parser owners (issues 1040 and 1043). Record the formats actually used; never require a future format to exist.
- Keep `SCHEMA_VERSION` as `review-telemetry/1`, the required key tuples (`REVIEWER_TOP`, `REVIEWER_GROUPS`, `OUTCOME_KEYS`), append-only files, supersession, the `model_scores` view and stratum separation unchanged. Every addition is optional, validated only when present, and rejected with an error when malformed.
- No raw transcript, request body, credential or document text may enter a record: every new string is a short label matching the existing `_RUN_ID` pattern or a fixed vocabulary word.
- Dollar amounts are optional and never part of reconciliation.
- A grader call is never stored as its own `reviewer_run` row: `model_scores` counts every row of `reviewer_runs` and sums its cost counters, so a grader row would inflate reviewer run and cost cohorts. Grader evidence rides on the reviewer record it graded, in its own optional `grader_evidence` group. No new record kind is added and `_VIEW` stays unchanged.
- Only gateway (proxy) evidence can make a call `served`. A transcript's model field and a model's self-identification are frontend attribution, not backend proof (`docs/reference/model-aliases.md`, evaluation rule: "A successful text reply or model self-identification does not prove which backend answered"), so transcript evidence can never produce `served`.
- Size target: about 350 changed lines in total (an estimate, not a cap). If the work needs a producer change or a data migration outside the three files, re-estimate and stop.
Start sha: 19c08033d1e4b7f1299d837233d9a12e1ee4448a
Diff against the start snapshot: Touched files: tests/review/test_review_telemetry.py
diff --git a/tests/review/test_review_telemetry.py b/tests/review/test_review_telemetry.py
index 8d66753ad..4d54d1724 100644
--- a/tests/review/test_review_telemetry.py
+++ b/tests/review/test_review_telemetry.py
@@ -8,8 +8,10 @@ import sqlite3
 from pathlib import Path
 
 import pytest
+from click.testing import CliRunner
 
 from superclaude.cli.review import telemetry as tel
+from superclaude.cli.review import telemetry_cmd
 
 FIX = Path(__file__).parent / "fixtures"
 CLEAN = (FIX / "clean.md").read_text()
@@ -407,3 +409,389 @@ def test_context_takes_short_labels_only():
         reviewer_record(context={"quote": "the worker deletes all of its rows"})
     )
     assert tel.validate_record(reviewer_record(context={"nested": {"a": 1}}))
+
+
+# ---------------------------------------------------------------- RP-9 optional groups
+
+
+def evidence(**over):
+    return {
+        "served_model": "claude-haiku-5-5",
+        "proof": "gateway",
+        "status": "served",
+        **over,
+    }
+
+
+def lane(**over):
+    return {
+        "lane": "gateway",
+        "tokens_in": 1,
+        "tokens_cache_read": 2,
+        "tokens_cache_write": 3,
+        "tokens_out": 100,
+        "usd": None,
+        **over,
+    }
+
+
+FORMATS = {
+    "finding_format": "findings-v2",
+    "parser": "findings-parser-1",
+    "ledger_schema": None,
+}
+ALL_GROUPS = {
+    "call_evidence": evidence(),
+    "grader_evidence": evidence(served_model="claude-sonnet-5-5"),
+    "token_lane": lane(),
+    "reconciliation": {"status": "match", "delta_tokens": 0},
+    "formats": FORMATS,
+}
+
+
+def test_optional_groups_are_optional_and_each_validates_alone_and_together():
+    assert tel.validate_record(reviewer_record()) == []
+    for group, value in ALL_GROUPS.items():
+        if group == "reconciliation":  # needs the lane it is computed from
+            continue
+        assert tel.validate_record(reviewer_record(**{group: value})) == [], group
+    assert tel.validate_record(reviewer_record(**ALL_GROUPS)) == []
+    # the required keys of the old record are still required with the new groups present
+    bad = reviewer_record(**ALL_GROUPS)
+    del bad["cost"]
+    assert tel.validate_record(bad)
+    # outcome records do not take the reviewer groups
+    assert tel.validate_record(outcome_record(call_evidence=evidence()))
+
+
+@pytest.mark.parametrize("group", ["call_evidence", "grader_evidence"])
+def test_served_needs_gateway_proof_and_a_model(group):
+    def check(**over):
+        return tel.validate_record(reviewer_record(**{group: evidence(**over)}))
+
+    assert check() == []
+    for proof in ("label-only", "transcript", "none"):
+        errors = check(proof=proof)
+        assert errors and group in errors[0], proof
+    assert check(served_model=None)
+    for status in ("substituted", "unserved", "unknown"):
+        assert check(status=status, proof="none", served_model=None) == [], status
+    assert check(status="unknown", proof="transcript") == []
+    assert check(status="maybe")
+    # not "served", so only the proof vocabulary can reject this one
+    assert check(status="unknown", proof="oracle", served_model=None)
+
+
+def test_malformed_optional_groups_are_rejected_naming_the_group():
+    cases = [
+        ("call_evidence", {**evidence(), "extra": 1}),
+        ("call_evidence", {"served_model": None, "proof": "none"}),
+        ("call_evidence", evidence(served_model="two words")),
+        ("call_evidence", evidence(served_model="x" * 65)),
+        ("grader_evidence", "gateway"),
+        ("token_lane", lane(tokens_in=True)),
+        ("token_lane", lane(tokens_out=-1)),
+        ("token_lane", lane(tokens_out=1.5)),
+        ("token_lane", lane(lane="proxy")),
+        ("token_lane", lane(usd=-0.1)),
+        ("token_lane", lane(usd=True)),
+        ("formats", {**FORMATS, "parser": "has spaces in it"}),
+        ("formats", {"finding_format": "findings-v2", "parser": None}),
+    ]
+    for group, value in cases:
+        errors = tel.validate_record(reviewer_record(**{group: value}))
+        assert errors and any(group in e for e in errors), (group, value)
+    # The lane equals the cost counters, so the stored match recomputes and False == 0:
+    # only the type check on delta_tokens can reject this record.
+    errors = tel.validate_record(
+        reviewer_record(
+            token_lane=lane(),
+            reconciliation={"status": "match", "delta_tokens": False},
+        )
+    )
+    assert errors and any("reconciliation.delta_tokens" in e for e in errors)
+
+
+def test_reconcile_match():
+    rec = reviewer_record(token_lane=lane(tokens_in=1, tokens_cache_read=2))
+    assert tel.reconcile(rec) == {"status": "match", "delta_tokens": 0}
+    rec["reconciliation"] = tel.reconcile(rec)
+    assert tel.validate_record(rec) == []
+
+
+def test_reconcile_mismatch_sums_each_counter_and_never_folds_cache_into_input():
+    rec = reviewer_record(token_lane=lane(tokens_in=4, tokens_out=90))
+    assert tel.reconcile(rec) == {"status": "mismatch", "delta_tokens": 3 + 10}
+    swapped = reviewer_record(token_lane=lane(tokens_in=2, tokens_cache_read=1))
+    assert tel.reconcile(swapped) == {"status": "mismatch", "delta_tokens": 2}
+    rec["reconciliation"] = tel.reconcile(rec)
+    assert tel.validate_record(rec) == []
+
+
+def test_reconcile_unknown_when_a_lane_or_counter_is_missing_and_never_raises():
+    assert tel.reconcile(reviewer_record()) == {
+        "status": "unknown",
+        "delta_tokens": None,
+    }
+    assert (
+        tel.reconcile(reviewer_record(token_lane=lane(tokens_in=None)))["status"]
+        == "unknown"
+    )
+    nulled = reviewer_record(token_lane=lane())
+    nulled["cost"]["tokens_out"] = None
+    assert tel.reconcile(nulled)["status"] == "unknown"
+    for junk in ({}, 5, None, {"token_lane": 3, "cost": []}):
+        assert tel.reconcile(junk)["status"] == "unknown"
+    rec = reviewer_record(reconciliation={"status": "unknown", "delta_tokens": None})
+    assert tel.validate_record(rec) == []
+
+
+def test_a_stored_reconciliation_must_equal_the_recomputation():
+    good = reviewer_record(token_lane=lane())  # all four counters equal: match
+    assert (
+        tel.validate_record(
+            {**good, "reconciliation": {"status": "match", "delta_tokens": 0}}
+        )
+        == []
+    )
+    for claim in (
+        {"status": "mismatch", "delta_tokens": 5},
+        {"status": "unknown", "delta_tokens": None},
+        {"status": "match", "delta_tokens": 7},
+    ):
+        errors = tel.validate_record({**good, "reconciliation": claim})
+        assert errors and "reconciliation" in errors[0], claim
+    # a match claimed without any lane to compare is also refused
+    assert tel.validate_record(
+        reviewer_record(reconciliation={"status": "match", "delta_tokens": 0})
+    )
+
+
+def test_usd_never_changes_the_reconciliation():
+    without = reviewer_record(token_lane=lane(usd=None))
+    priced = reviewer_record(token_lane=lane(usd=12.5))
+    assert tel.reconcile(without) == tel.reconcile(priced)
+    assert tel.validate_record(priced) == []
+
+
+def test_format_provenance_present_and_absent_both_validate_unchanged():
+    legacy = reviewer_record()
+    with_formats = reviewer_record(formats=copy.deepcopy(FORMATS))
+    assert tel.validate_record(legacy) == []
+    assert tel.validate_record(with_formats) == []
+    assert "formats" not in legacy
+    assert with_formats["formats"] == FORMATS  # validation never rewrites a record
+    # a format that is not recorded stays null; null labels are valid
+    assert (
+        tel.validate_record(
+            reviewer_record(
+                formats={"finding_format": None, "parser": None, "ledger_schema": None}
+            )
+        )
+        == []
+    )
+
+
+def test_new_groups_hold_labels_and_numbers_only_so_no_text_can_ride_along(tmp_path):
+    rec = reviewer_record(**{**ALL_GROUPS, "record_id": "e" * 32})
+    path = tel.append_record(tmp_path, rec)
+    stored = path.read_text()
+    for value in ("the worker deletes all of its rows", "free text with spaces"):
+        assert value not in stored
+        assert tel.validate_record(
+            reviewer_record(
+                call_evidence=evidence(served_model=value),
+                formats={**FORMATS, "parser": value},
+            )
+        )
+
+
+# ---------------------------------------------------------------- RP-9 persistence
+
+OPTIONAL_VALUES = {
+    "call_evidence_served_model": "claude-haiku-5-5",
+    "call_evidence_proof": "gateway",
+    "call_evidence_status": "served",
+    "grader_evidence_served_model": "claude-sonnet-5-5",
+    "grader_evidence_proof": "gateway",
+    "grader_evidence_status": "served",
+    "token_lane_lane": "gateway",
+    "token_lane_tokens_in": 1,
+    "token_lane_tokens_cache_read": 2,
+    "token_lane_tokens_cache_write": 3,
+    "token_lane_tokens_out": 100,
+    "token_lane_usd": 0.25,
+    "reconciliation_status": "match",
+    "reconciliation_delta_tokens": 0,
+    "formats_finding_format": "findings-v2",
+    "formats_parser": "findings-parser-1",
+    "formats_ledger_schema": None,
+}
+
+
+def full_record(**over):
+    groups = {**ALL_GROUPS, "token_lane": lane(usd=0.25)}
+    return reviewer_record(record_id="c" * 32, reviewer_id="t3-2", **{**groups, **over})
+
+
+def old_schema_db(path):
+    """A reviewer_runs table as the code before RP-9 created it (no optional columns)."""
+    optional = {col for col, _, _ in tel._optional_columns()}
+    con = sqlite3.connect(path)
+    cols = [c for c in tel._reviewer_columns() if c not in optional]
+    con.execute(
+        "CREATE TABLE reviewer_runs ("
+        + ", ".join(
+            f'"{c}"' + (" PRIMARY KEY" if c == "record_id" else "") for c in cols
+        )
+        + ")"
+    )
+    con.commit()
+    con.close()
+    return cols
+
+
+def test_new_groups_survive_the_jsonl_append_unchanged(tmp_path):
+    rec = full_record()
+    path = tel.append_record(tmp_path, rec)
+    stored = json.loads(path.read_text().splitlines()[-1])
+    for group in ALL_GROUPS:
+        assert stored[group] == rec[group], group
+
+
+def test_every_optional_key_reads_back_from_sqlite_equal_to_what_was_appended(
+    tmp_path,
+):
+    tel.append_record(tmp_path / "t", full_record())
+    db = tmp_path / "t.sqlite"
+    counts = tel.load(tmp_path / "t", db)
+    assert counts["reviewer_runs"] == 1 and counts["invalid"] == []
+    assert counts["reconciliation"] == {"match": 1, "mismatch": 0, "unknown": 0}
+    con = sqlite3.connect(db)
+    con.row_factory = sqlite3.Row
+    row = con.execute("SELECT * FROM reviewer_runs").fetchone()
+    assert set(OPTIONAL_VALUES) == {col for col, _, _ in tel._optional_columns()}
+    for col, value in OPTIONAL_VALUES.items():
+        assert row[col] == value, col
+
+
+def test_legacy_records_store_null_in_every_optional_column_and_load_is_repeatable(
+    tmp_path,
+):
+    tel.append_record(tmp_path / "t", reviewer_record())
+    db = tmp_path / "t.sqlite"
+    first = tel.load(tmp_path / "t", db)
+    second = tel.load(tmp_path / "t", db)
+    assert first["reviewer_runs"] == 1 and second["reviewer_runs"] == 0
+    assert (
+        first["reconciliation"]
+        == second["reconciliation"]
+        == {
+            "match": 0,
+            "mismatch": 0,
+            "unknown": 0,
+        }
+    )
+    con = sqlite3.connect(db)
+    for col in OPTIONAL_VALUES:
+        assert con.execute(f'SELECT "{col}" FROM reviewer_runs').fetchone() == (None,)
+
+
+def test_a_database_made_before_the_optional_groups_loads_and_gains_the_columns(
+    tmp_path,
+):
+    db = tmp_path / "old.sqlite"
+    old_cols = old_schema_db(db)
+    col_sql = ", ".join(f'"{c}"' for c in old_cols)
+    legacy_row = tel._flatten_reviewer(reviewer_record())  # the pre-existing row
+    con = sqlite3.connect(db)
+    con.execute(
+        f"INSERT INTO reviewer_runs ({col_sql}) VALUES ({', '.join('?' * len(old_cols))})",
+        [tel._sql_value(legacy_row.get(c)) for c in old_cols],
+    )
+    con.commit()
+    before = con.execute(f"SELECT {col_sql} FROM reviewer_runs").fetchall()
+    con.close()
+    tel.append_record(
+        tmp_path / "t", reviewer_record()
+    )  # the same record again: ignored
+    tel.append_record(tmp_path / "t", full_record())
+    counts = tel.load(tmp_path / "t", db)
+    assert (
+        counts["reviewer_runs"] == 1 and counts["invalid"] == []
+    )  # only the new record
+    con = sqlite3.connect(db)
+    cols = [r[1] for r in con.execute("PRAGMA table_info(reviewer_runs)")]
+    assert cols[: len(old_cols)] == old_cols  # the old column order is a prefix
+    assert set(OPTIONAL_VALUES) <= set(cols)
+    rows = con.execute(
+        "SELECT record_id, call_evidence_status, formats_parser FROM reviewer_runs "
+        "ORDER BY record_id"
+    ).fetchall()
+    assert rows == [("a" * 32, None, None), ("c" * 32, "served", "findings-parser-1")]
+    # the row that existed before is unchanged apart from the new, empty columns
+    now = con.execute(
+        f"SELECT {col_sql} FROM reviewer_runs WHERE record_id = ?", ("a" * 32,)
+    ).fetchall()
+    assert now == before
+
+
+def test_new_groups_leave_model_scores_unchanged(tmp_path):
+    def scores(records):
+        d = tmp_path / f"t{len(list(tmp_path.iterdir()))}"
+        for rec in records:
+            tel.append_record(d, rec)
+        db = d.with_suffix(".sqlite")
+        tel.load(d, db)
+        return sqlite3.connect(db).execute("SELECT * FROM model_scores").fetchall()
+
+    legacy = [reviewer_record(), outcome_record()]
+    mixed = legacy + [
+        reviewer_record(record_id="d" * 32, reviewer_id="t3-3"),
+        outcome_record(record_id="e" * 32, reviewer_record_id="d" * 32),
+    ]
+    only_new_fields = [
+        reviewer_record(**ALL_GROUPS),
+        outcome_record(),
+    ]
+    assert scores(only_new_fields) == scores(legacy)
+    assert scores(mixed)[0][5] == 2  # n_runs: the two plain reviewer runs
+
+
+def test_grader_evidence_adds_no_row_and_no_cohort_weight(tmp_path):
+    plain = reviewer_record()
+    graded = reviewer_record(grader_evidence=evidence(served_model="claude-sonnet-5-5"))
+
+    def run(rec, name):
+        d = tmp_path / name
+        tel.append_record(d, rec)
+        tel.append_record(d, outcome_record())
+        db = tmp_path / f"{name}.sqlite"
+        tel.load(d, db)
+        con = sqlite3.connect(db)
+        n = con.execute("SELECT COUNT(*) FROM reviewer_runs").fetchone()[0]
+        view = con.execute(
+            "SELECT n_runs, cost_per_confirmed_tp FROM model_scores"
+        ).fetchall()
+        return n, view
+
+    assert run(graded, "graded") == run(plain, "plain") == (1, [(1, 100.0)])
+
+
+def test_load_command_prints_the_old_keys_and_the_reconciliation_counts(tmp_path):
+    d = tmp_path / "t"
+    tel.append_record(d, reviewer_record())  # legacy record: no reconciliation
+    tel.append_record(d, full_record())  # new record: a match
+    res = CliRunner().invoke(
+        telemetry_cmd.command,
+        ["load", "--dir", str(d), "--db", str(tmp_path / "t.sqlite")],
+    )
+    assert res.exit_code == 0, res.output
+    out = json.loads(res.output)
+    assert out == {
+        "reviewer_runs": 2,
+        "outcomes": 0,
+        "invalid": 0,
+        "stratum_conflicts": 0,
+        "reconciliation": {"match": 1, "mismatch": 0, "unknown": 0},
+    }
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
