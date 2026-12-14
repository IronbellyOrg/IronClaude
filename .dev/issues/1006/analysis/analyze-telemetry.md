# Telemetry code analysis for #1006

Target: `src/superclaude/cli/review/telemetry.py`, `src/superclaude/cli/review/telemetry_cmd.py`, `tests/review/test_review_telemetry.py`.

Method: `/sc:analyze` behavioral flow, standard pass (no `--depth`): discover, scan, evaluate, recommend, report. Read-only static inspection of fetched `origin/integration` at `ef96fe409731e7b41fad154bcd8bc71e208511c8` on 2026-12-02. RP-4 was separately read on `origin/ironbelly/issue-1001`, PR #1067, and is not treated as merged code.

Codegraph: index_state=fresh, checked_at=2026-12-02T08:57:57Z; degraded: graph:unlisted

Readiness was checked once: no init/index process was found, CLI status reported this worktree up to date, version 1.6.2 matched the pin; access=cli, worktree_root=`/home/coder/workspaces/worktrees/IronClaude/Coordinator`. No codegraph MCP lookup or Augment tool is available in this worker's tool list. CLI-only access uses the file-inspection floor. Moreover the index describes the older Coordinator checkout, not the requested remote ref. Source and references were inspected with fetched-ref `git show`/`git grep` instead of treating local graph results as evidence. No index was initialized or changed.

## Discovery and current architecture

This is one Python telemetry subsystem, standard-library storage/validation plus a Click command adapter. `telemetry.py` owns `review-telemetry/1`, reviewer-run/outcome validation, task-variable extraction, append-only JSONL and SQLite loading. `telemetry_cmd.py` forwards supplied JSON into append and exposes loading results; it does not collect gateway evidence. The tests build reviewer/outcome fixtures and exercise validation, append routing, task variables, loader idempotence, score arithmetic, supersession, optional strata and context privacy.

Existing reviewer groups:

- Panel: template identity/version/hash, tiers version/hash, environment, panel size.
- Slot: slot identity, tier, alias, strategy, seed, fallback depth, stand-in.
- Model: `resolved`, `launch`, `observed`.
- Task: document hash and descriptive measures, language/format/specialization, review kind.
- Output: valid-block flag, finding/blocking counts, severity counts, verdict and mismatch flag.
- Cost: input, cache-read, cache-write and output tokens, wall time.
- Top-level labels: schema/kind/record/time/run/step/round/reviewer, context, optional supersession/stratum.

Outcome records contain truth basis and quality/cost metrics and point to a reviewer record. Neither record kind explicitly records finding format, parser, ledger schema, token lane, independently attributed call proof or usage reconciliation. Context accepts short scalar labels only; it is not a place to smuggle transcripts or raw log text.

Call and persistence paths confirmed from source:

1. `append_cmd` reads a JSON object or list and calls `append_record` for each item.
2. `append_record` calls `validate_record`, then appends one JSON line to the run's records file; existing records are never rewritten by this function.
3. `load_cmd` calls `load` and reports invalid lines and stratum conflicts.
4. `load` validates each JSONL record, flattens recognized reviewer fields, inserts idempotently by record id and recreates the model-score view.
5. The score view groups by observed model, slot tier/stand-in and stratum. Outcome stratum conflicts are counted and excluded. This is cohort separation, not token reconciliation.

## Findings and implementation risks

| Severity | Finding | Evidence and effect | Recommended minimum change |
|---|---|---|---|
| High, requirement gap | Existing labels cannot establish independently served identity for each reviewer/grader call. | `REVIEWER_GROUPS.model` has three labels; `validate_record` checks their presence, not backend evidence or attribution. Model-policy documentation explicitly separates frontend resolution from backend proof and rejects proximity pairing under concurrency. | Define an optional call-evidence shape with reviewer/grader distinction and honest unknown/mismatch states. Keep old records valid; do not convert a label into a proof claim. Stoprule's transcript check stays outside this change. |
| Medium, requirement gap | Token counts exist, but no explicit lane or reconciliation rule exists. | Cost group has four token counters and wall time; CLI exposes no reconciliation check; loader's only conflict count concerns strata. | Reuse the counters. In the plan define what the lane means, which totals are compared, treatment of cache counts and missing data, and what mismatch/unknown produces. Do not invent a numeric equation from the issue text. |
| Medium, requirement gap | G3 is not implemented. | Neither telemetry module has explicit finding-format, parser or ledger-schema fields. RP-4 Convergence delegates these to RP-9. | Add optional provenance labels validated when present. Record the actual formats used; do not infer them from today's defaults or build `ledger/2`/parser consolidation here. |
| High, compatibility risk | Putting optional additions into the required-field tuples breaks old records. | `validate_record` requires every key in `REVIEWER_GROUPS`, rejects unknown top-level/nested keys, and requires all outcome keys. The test at line 111 deletes each required field in turn. | Separate optional allowed fields from existing required fields; retain required-key failures, unknown-key rejection and old reviewer/outcome fixtures. New validators run only when the corresponding fields are present. |
| Medium, persistence risk | JSON acceptance alone does not guarantee queryable persistence. | `_flatten_reviewer` copies a fixed field set; `OUTCOME_COLUMNS` is fixed. Unknown new groups could be silently lost in SQLite even if JSON append preserves them. | Explicitly decide how optional data survives load and test read-back. If using additional columns, also address the existing-database case before accepting that design. |
| Medium, existing-database risk | An additive column design needs more than `CREATE TABLE IF NOT EXISTS`. | `load` does not alter existing tables; rcols define both CREATE and INSERT. Adding rcols without handling a previously created database can fail inserts. This is a conditional risk of the proposed extension, not a demonstrated failure of today's schema. | Prefer a minimal compatible representation. Test loading into a database created with the old schema. Do not undertake a separate data-migration project without revisiting scope and complexity. |
| Medium, privacy risk | Call proof can introduce sensitive or arbitrary text if captured without bounds. | Module promises no document text, quote, anchor or claim; context validation allows short scalar labels only. | Store necessary identity/accounting metadata, not raw logs, request bodies, credentials or document text. Add malformed/type and no-text-leak tests for the chosen fields. |
| Low, handoff drift | Pickup gates and baseline wording are stale. | D12 is answered; owner lifted predecessor-close ordering; RP-1 contract-version test is merged. Five earlier RP PRs remain open branch-only documents/plans. | Start with a #1006 plan, not an absent tasklist or a wait for predecessor closure; include the existing contract test in G-A. |

These severity labels prioritize requirement and change risks; this pass does not claim an exploited vulnerability or a currently failing telemetry test.

## RP-4 constraints to carry into the plan

- Port-list row 3: reviewer **and grader** model per call belongs in shared telemetry; stoprule's transcript model check remains in stoprule.
- D12-a: #487 stays a sibling and consumes the shared format; no lab implementation or spec edits here.
- Convergence: finding format, parser and ledger schema must be recorded, and old records remain valid. Future format owners are #1040 and #1043, not RP-9.
- Deterministic G-A applies to code children. Quality evals are not merge gates; the served-model INVALID rule remains an evidence rule, not an invitation to add a new quality-eval runner.
- Its plan decisions remain labelled as such; the open PR is not proof these changes already exist on integration.

## Recommended plan and test coverage

1. Define the smallest optional schema that completes G1-G3. State lane/reconciliation semantics, call attribution and handling of unknown evidence. Exact new field names and reconciliation arithmetic are Not known yet.
2. Extend validation and append/load behavior within the allowed telemetry files. Keep schema version `review-telemetry/1`, required old groups, append-only storage, supersession, model-score semantics and stratum separation intact. CLI edits are conditional because append already accepts caller-built records.
3. Preserve old reviewer and outcome fixtures without new fields. Test minimal legacy records, each optional field alone, combined new fields, invalid supplied types and unknown keys, reviewer/grader distinction, unknown/substituted identity, valid/mismatched/absent usage, and G3 present/absent pairs. Do not treat missing optional metadata as proof of a valid quality run.
4. Test JSONL retention and SQLite read-back, repeated load, a pre-extension database, and unchanged score/cohort behavior. Confirm no raw evidence text leaks through the new shape.
5. Run the focused command `uv run pytest tests/review/test_review_telemetry.py -q`, then the issue's G-A sequence: `make sync-dev`, `make verify-sync`, `make lint`, and `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, followed by the stated at-least-38 verdict-test count. RP-1's contract-version test is already in that selection. Record output against the exact integration commit; do not substitute historical pass counts for the run.

## Scope, effort and limits

Allowed edits: the two telemetry modules and `tests/review/test_review_telemetry.py`; read-only references and caller inspection do not broaden this list. No tier/template, reflect stable-field/Wave 4R, verdict-expectation, protected evidence, lab or future parser/ledger work. The later 350-changed-line estimate supersedes the earlier 300 figure but remains unmeasured.

Estimate: 12 hours, Medium under the claim rubric, assuming one telemetry-area change without a separate data migration, new producer collector or changes outside the allowed files. Planning should explicitly test that assumption and re-estimate if it fails.

No tests, builds, lint, sync, live model calls or runtime reconciliation were run. No source, GitHub state, branch or task package was changed. Static checks confirm the missing contracts and compatible extension points, not that a future implementation or today's full gate has passed. Security/performance conclusions are limited to inspected code: no external dependency audit, concurrency benchmark or database migration experiment was performed.
