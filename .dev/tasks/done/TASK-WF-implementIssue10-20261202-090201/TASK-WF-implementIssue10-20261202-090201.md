---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-implementIssue10-20261202-090201
version: "1"
priority: Medium
created_date: "2026-12-02"
---

# RP-9: shared review telemetry record (served model, token lane, reconciliation, format provenance)

Source: ./source.md
Goal: `review-telemetry/1` records can optionally carry per-call served-model evidence (reviewer and grader), a token lane, a reconciliation result and the finding format, parser and ledger schema of the run; old records stay valid; the extra data survives the JSONL append and the SQLite load.

## Constraints

- Allowed edits are exactly three files: `src/superclaude/cli/review/telemetry.py`, `src/superclaude/cli/review/telemetry_cmd.py` and `tests/review/test_review_telemetry.py`. If a task needs any other file, stop and write that need into the pull request body; do not widen the scope.
- Do not touch tier files, panel templates, reflect contract 1.9.0 stable fields, verdict expectations, Wave 4R, protected evidence folders, the lab (issue 487) or the future ledger and parser owners (issues 1040 and 1043). Record the formats actually used; never require a future format to exist.
- Keep `SCHEMA_VERSION` as `review-telemetry/1`, the required key tuples (`REVIEWER_TOP`, `REVIEWER_GROUPS`, `OUTCOME_KEYS`), append-only files, supersession, the `model_scores` view and stratum separation unchanged. Every addition is optional, validated only when present, and rejected with an error when malformed.
- No raw transcript, request body, credential or document text may enter a record: every new string is a short label matching the existing `_RUN_ID` pattern or a fixed vocabulary word.
- Dollar amounts are optional and never part of reconciliation.
- A grader call is never stored as its own `reviewer_run` row: `model_scores` counts every row of `reviewer_runs` and sums its cost counters, so a grader row would inflate reviewer run and cost cohorts. Grader evidence rides on the reviewer record it graded, in its own optional `grader_evidence` group. No new record kind is added and `_VIEW` stays unchanged.
- Only gateway (proxy) evidence can make a call `served`. A transcript's model field and a model's self-identification are frontend attribution, not backend proof (`docs/reference/model-aliases.md`, evaluation rule: "A successful text reply or model self-identification does not prove which backend answered"), so transcript evidence can never produce `served`.
- Size target: about 350 changed lines in total (an estimate, not a cap). If the work needs a producer change or a data migration outside the three files, re-estimate and stop.

## Phase 1: Define the optional record shape

## Task 1: Add optional served-model, token-lane, reconciliation and format groups to the validator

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

## Phase 2: Reconciliation semantics

## Task 2: Add the token reconciliation function and make validation enforce it

Depends on: Task 1

In `src/superclaude/cli/review/telemetry.py` add a public `reconcile(rec: dict) -> dict` returning `{"status": ..., "delta_tokens": ...}`. Compared quantities: the four counters of the existing `cost` group (`tokens_in`, `tokens_cache_read`, `tokens_cache_write`, `tokens_out`) against the same four counters of `token_lane`; cache counters are compared as separate lines, never folded into input. Rules: no `token_lane` group, or any counter null on either side, gives `unknown` with `delta_tokens` null; otherwise all four equal gives `match` with delta 0; otherwise `mismatch` with `delta_tokens` the sum of the absolute per-counter differences. Never infer a missing number, never use `usd`. In `validate_record`, when a `reconciliation` group is present it must equal `reconcile(rec)`; a stored `match` that does not recompute is an error. Absence of the group is valid and is not treated as proof of a valid quality run.

Acceptance criteria:
- `reconcile` returns `match` for equal counters, `mismatch` with the correct summed delta for one differing counter, and `unknown` for a record without `token_lane` and for a lane with any null counter; it never raises on a legacy record.
- `validate_record` rejects a record whose stored `reconciliation` disagrees with the recomputed value, and accepts one that agrees.
- `usd` present or absent never changes the `reconcile` result.

## Phase 3: Persistence and command output

## Task 3: Keep the new groups in the SQLite load, including databases created before this change

Depends on: Task 2

In `src/superclaude/cli/review/telemetry.py` extend `_flatten_reviewer` and `_reviewer_columns` so each optional group becomes columns named `<group>_<key>` (for example `call_evidence_status`, `grader_evidence_status`, `token_lane_tokens_out`, `reconciliation_status`, `formats_parser`), appended after all existing columns so the old column order is unchanged. In `load`, after the two `CREATE TABLE IF NOT EXISTS` statements, read `PRAGMA table_info(reviewer_runs)` and run `ALTER TABLE reviewer_runs ADD COLUMN "<col>"` for each column of `rcols` that is missing, so a database file created by the old code loads without error and without a data migration. Add `reconciliation` counts to the dict `load` returns (`{"match": n, "mismatch": n, "unknown": n}`, counted by one SQL query over `reconciliation_status` of `reviewer_runs`, so repeated loads give the same numbers). Do not change `_VIEW`, `OUTCOME_COLUMNS` or the stratum-conflict count.

Acceptance criteria:
- Loading a directory with a record that has all five groups stores the values in the matching columns and reads them back equal.
- Loading legacy records (no new groups) stores NULL in every new column; `model_scores` rows and the existing idempotence, supersession and stratum tests give identical results.
- A SQLite file created with only the old column set (built in the test by the old `CREATE TABLE`) loads a new-style record without error and gains the new columns.
- Repeated `load` calls leave row counts and the `reconciliation` counts unchanged.

## Task 4: Print the reconciliation counts from the load command

Depends on: Task 3

In `src/superclaude/cli/review/telemetry_cmd.py` change `load_cmd` so the JSON it prints also carries `"reconciliation": counts["reconciliation"]`, next to the existing `reviewer_runs`, `outcomes`, `invalid` and `stratum_conflicts` keys. `append_cmd` needs no change: it already forwards caller-built JSON to `tel.append_record`, which now validates the new groups. Do not add a new command.

Acceptance criteria:
- `superclaude review telemetry load --dir <d> --db <f>` prints JSON that still contains the four old keys with unchanged meaning, plus `reconciliation` with `match`, `mismatch` and `unknown` counts.
- `tests/review/test_review_cli.py::test_telemetry_commands` (outside the allowed files, not edited) still passes.

## Phase 4: Compatibility and negative tests, then the baseline gate

## Task 5: Test validation, reconciliation and the paired G3 cases

Depends on: Task 2

In `tests/review/test_review_telemetry.py` add tests that reuse the existing `reviewer_record(**over)` fixture. Cover: a legacy record passes and every required key still fails when removed (keep `test_valid_records_pass_and_each_missing_key_fails` at line 111 untouched); each optional group alone, and all together, passes; paired G3 cases (a record with `formats` and the same record without it both validate, and the stored `formats` values are unchanged by `validate_record`); `call_evidence` and `grader_evidence` each alone and together; each `status` value in both groups, with `served` rejected for `label-only`, `transcript` and `none` proof and for `gateway` proof with a null `served_model`, `served` plus `gateway` and a model accepted, and `unknown` with `proof: none` or `proof: transcript` accepted; reconciliation match, mismatch and unknown cases; a stored `reconciliation` that disagrees with the recomputation; malformed types, unknown nested keys and free-text labels; `usd` present and absent. Add a no-text-leak check in the style of `test_no_document_text_in_any_record` for a record carrying the new groups.

Acceptance criteria:
- `uv run pytest tests/review/test_review_telemetry.py -q` passes with the new tests, and each new negative test fails when the matching validation rule is removed.
- The match, mismatch and unknown reconciliation cases and the G3 present and absent pair each have their own named test.

## Task 6: Test JSONL retention, SQLite read-back and the pre-extension database

Depends on: Task 3

In `tests/review/test_review_telemetry.py` add tests, using `tmp_path` and `sqlite3` as `test_loader_is_idempotent_and_reports_bad_lines` does: append a record with all five groups through `tel.append_record` and check the JSONL line holds the groups unchanged; `tel.load` it and read the flattened columns back equal; load twice and check idempotence and the `reconciliation` counts; build a database file with the old column set only, load a new-style record into it and check the added columns and values; check `model_scores` output for a mixed legacy and new set equals the output for the legacy records alone; and add a grader regression test: a reviewer record carrying `grader_evidence` adds no row to `reviewer_runs`, and its `n_runs` and cost sums in `model_scores` equal those of the same record without it.

Acceptance criteria:
- The stored values read back from SQLite equal the values appended, for every optional key.
- Adding `grader_evidence` to a reviewer record leaves `model_scores` `n_runs` and `cost_per_confirmed_tp` unchanged.
- The pre-extension database case passes without error, and no existing row is changed.
- The existing loader, supersession and stratum tests pass unchanged.

## Task 7: Test the load command output and run the baseline gate sequence

Depends on: Task 4, Task 5, Task 6

In `tests/review/test_review_telemetry.py` add a test that runs the `load` command through `click.testing.CliRunner` on `superclaude.cli.review.telemetry_cmd.command` over a directory holding one new-style and one legacy record, and checks the printed JSON keys and `reconciliation` counts. Then run the issue's baseline sequence in this order and save the combined output to `./artifacts/ga-gate.md` together with the output of `git rev-parse HEAD` and `git diff --stat origin/integration...HEAD`: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, and the count of at least 38 tests in `tests/cli/reflect/test_verdict_mapping.py`. `make sync-dev` and `make verify-sync` must report no change under `.claude/`, and nothing under `.claude/` is staged.

Acceptance criteria:
- The CliRunner test passes and shows the four old keys plus `reconciliation` in the output.
- Every command of the sequence exits 0, and the evidence file names the exact commit tested and shows the scoped diff touches only the three allowed files.
- The failing-test count equals the recorded baseline (no new failure); any difference from the baseline in `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` is explained in the evidence file.
