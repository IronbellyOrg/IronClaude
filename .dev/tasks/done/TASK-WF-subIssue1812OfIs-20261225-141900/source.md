# Source snapshot (inline prompt with its two expanded file references)

Origin: inline prompt given to /sc:workflow on 2026-12-25, flags --depth standard --handoff none.

## Prompt

Sub-issue 1812 of issue 1765 (IronbellyOrg/IronClaude): swarm run uses the settings a job file gives and keeps them after a resume. The full work item is the file .dev/issues/1765/sub-issues/03-settings-used-and-saved.md (read it in full: what it delivers, the six acceptance checks, the failing-first test table, the gate and the two document lines); the design is .dev/issues/1765/design-spec.md part A.2 rows D3 and part B section D3. Source files: src/superclaude/cli/swarm/preflight.py (resume_mode builds the resumed job twice: build it once, as a pure move first), src/superclaude/cli/swarm/models.py and the job record (seven new optional fields, empty for old records, record version stays 1.0: merge mode, status rule, recipe, schema version, salvage switch, two environment variable names, never values), src/superclaude/cli/swarm/commands.py (pass schema version and salvage switch to normalize_wave2 at both calls and the variable names to the transport builder at both calls), src/superclaude/cli/swarm/transports/openai_compat.py (new optional keyword pool_models of read_env_for_pool; names starting with lens-default-model- are placeholders; real names form the pool; a short list is reduced with a warning; no usable name is refused before the job record is written; an old record keeps the environment models on resume). Tests under tests/swarm, written failing first, mock and practice transports only, no model call, no real swarm run. Gate: uv run pytest tests/swarm, uv run pytest tests/cli/reflect and make lint. Correct only the document lines the code change makes wrong (docs/swarm/command-reference.md line 264 and docs/swarm/user-guide.md line 323, each checked before editing). The pull request text must say in its first lines that a job file naming real models now calls the named models, and that job files from others are untrusted because they choose which environment variable names are read. One commit at the end; no separate design step. If the plan shows more than 8 hours, split before the variable names and model list part.

## Reference 1, in full: .dev/issues/1765/sub-issues/03-settings-used-and-saved.md

# Swarm run: use the settings a job file gives, and keep them after a resume

Parent: issue 1765 (swarm command line faults). Findings: C-0389, C-0463, C-0465. Size: at most 5.5 hours (a ceiling from the parent's effort table, not measured). Grade: medium.

## In plain words

Background: a job file for `superclaude swarm run` can set which environment variables hold the proxy address and key, which models to use, whether a badly formatted answer may be salvaged, and which schema version to stamp. Today these are checked and then ignored. A resumed job (`--resume`) also forgets the merge mode, the status rule and the recipe (the way answers are tidied), because the saved job record (`manifest.json`) does not hold them and resume falls back to defaults.

What each answer does: No answer needed. This is a work item.

Risks: a job file that names real models used to run on the environment's models and will now call the named ones; the pull request must say so in its first lines. A job file can now choose which environment variables are read for the proxy address and key (names only), so job files from others must be treated as untrusted.

## What it delivers

Settings in the job file take effect on the first run and are still in effect after a resume.

1. Pure move first: `resume_mode` (`src/superclaude/cli/swarm/preflight.py:2026-2076`) builds the resumed job twice; build it once.
2. Seven new optional fields in the job record, each empty for old records: merge mode, status rule, recipe, schema version, salvage switch, and the two environment variable names (names, never values). The record's version stays `1.0`.
3. The schema version and salvage switch are passed to `normalize_wave2` at both calls; the variable names are passed to the transport builder at both calls. Both functions already accept them.
4. Model list: names that start with `lens-default-model-` are placeholders. If the job names any real model, those names form the pool, handed over in a new optional keyword `pool_models` of `read_env_for_pool` (`src/superclaude/cli/swarm/transports/openai_compat.py:184`). Otherwise the environment slots are used, as today.
5. A list with fewer usable names than workers is reduced with a warning, as today; a list with no usable name is refused before the job record is written.
6. An old job record keeps the environment's models on resume, so a resumed slot keeps its model.

If the plan shows more than 8 hours, split before C-0463 (variable names and model list).

Full design: `.dev/issues/1765/design-spec.md`, part A.2 rows D3 and part B section D3.

## Acceptance checks

- A job with merge mode `normalize`, status floor 3 and a non-default recipe resumes with the same three values and writes no `merged.md`.
- An old job record resumes exactly as today (merge on, default status rule, the saved lens recipe, schema version `1.0`, salvage on, `T2ProxyUrl` and `T2ProxyKey`, environment models), and its bytes do not change.
- With salvage off, a salvageable answer stays failed, on a new and on a resumed run.
- A short model list runs with fewer workers and a warning; a list with no usable name is refused and no job record is written.
- No secret value is in the job record or the result file.
- `superclaude reflect` behaves as before.

## Failing-first tests

Tests live in `tests/swarm/`. Mock transports only; no request is sent.

| Test file | What it asserts |
|---|---|
| `test_manifest.py` | The new fields survive saving and loading, are empty for an old record, and are in the pinned field list. |
| `test_resume_context.py` | Resume restores mode, status rule, recipe, schema version and salvage. An explicit false or empty saved value is not replaced by a default; missing and present are tested separately. |
| `test_resume_context.py` | A changed live lens list does not change an ordinary resume; `--force-relens` replaces prompt and recipe only; the job record's bytes are unchanged. |
| `test_resume_context.py` | Coverage guard: a job with a non-default value in every setting is saved and resumed; each difference must be on a written exception list. |
| `test_parse_error_salvage.py` | A new run with salvage off leaves the worker failed with reason `rejected_salvage_disabled`; its side file shows the job's schema version. |
| `test_model_pool_guard.py` | Real names form the pool in order; placeholders use the environment; a skipped name is not used; a short list is reduced with a warning; no usable name is refused before the job record is written. |
| `test_openai_compat.py` | Custom variable names in the job file are the ones read; the missing-variable error names them. |

`tests/swarm/test_e2e_user_guide.py:569-598` pins the reduction with a warning and must keep passing.

## Gate

`uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` (the transport reader is shared with the reflect command) and `make lint` pass before the single commit.

## Document lines to correct

`docs/swarm/command-reference.md:264` (job record fields); `docs/swarm/user-guide.md:323` (models named in a job file). Check each line before editing; the list comes from reading.

## What it needs first

Deliverable 01 (its job record field and resume change) and 02 merged.

## Parallel work

It may run beside deliverable 06 only. It shares `commands.py` with 01, 02, 04, 05 and `preflight.py` with 01 and 04.

## Reference 2, excerpts: .dev/issues/1765/design-spec.md

### Part A.1, the reused interfaces that D3 touches

| `normalize_wave2(worker_results, recipe_name, *, schema_version="1.0", recipe_args=None, salvage_enabled=True)` | `normalize.py:489` | Already accepts the two settings D3 passes. |
| `_resolve_run_transport_factory(transport_kind, *, models=None, env=None, workers_requested=None, temperature=None, model_prefix=None, max_slots=None, proxy_url_env=None, proxy_key_env=None)` | `commands.py:642` | Already accepts the proxy variable names and a `models` list; D3 passes them. |
| `resume_mode(manifest_path, *, force_relens=False) -> JobSpec` | `preflight.py:1914` | Signature unchanged; D1 and D3 restore new manifest fields inside it. |

### Part A.2, rows D3

| D3 | `Manifest.accepted_amalgamation_mode`, `accepted_status_policy`, `accepted_recipe`, `accepted_schema_version`, `accepted_salvage`, `accepted_base_url_env`, `accepted_api_key_env` (`models.py`) | new optional fields, default `None` | Single values; the last two hold variable names, never values. |
| D3 | `read_env_for_pool(*, model_prefix, max_slots, proxy_url_env, proxy_key_env, env=None, pool_models: Optional[Sequence[str]] = None) -> TransportConfig` (`transports/openai_compat.py:184`) | new optional keyword | When `pool_models` is given, those names form the pool and the numbered slots are not read; the skip filter and the proxy variables apply as before. Other callers (`reflect/ensemble.py:258`, `read_env`, the tests) pass nothing and are unchanged. |
| D3 | Constant for the placeholder prefix `lens-default-model-` | new constant | Replaces the two literals at `commands.py:889` and `:1828`. |

### Part B section 2, rules that hold for every deliverable

- **R1. Failing first.** Each new test is run before the change and must fail for the reason the finding gives, unless its row says that it already passes. The pull request shows that output and the passing output.
- **R2. No paid call.** Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function. No test starts a real swarm run against a proxy.
- **R3. Gate.** `uv run pytest tests/swarm` and `make lint` pass before the single commit. `uv run pytest tests/cli/reflect` also runs when `reduce.py`, `normalize.py`, `merge.py` or the transport factory changed. `make sync-dev` and `make verify-sync` run only when a skill file changed; stage only the `src/` side.
- **R4. Existing tests.** A test that pins the faulty behaviour is changed in the same pull request, and the pull request names it with the reason. No other test is loosened. Each deliverable lists the ones found under "Tests that pin the old behaviour".
- **R5. Old job records.** A manifest that lacks a new field still resumes. New fields are optional and `None` means "not recorded". `contract_version` stays `"1.0"`. Resume never rewrites the manifest.
- **R6. Documents.** This is decided. The coordinator answered Yes on 2026-12-25 (Orca message msg_e3cdd03de8f6): "Each pull request corrects exactly the docs/swarm lines its code change makes wrong, listed in the sub-issue text, and nothing else under docs/swarm." Each deliverable has a "Document lines" entry. The implementer checks each line before editing, because the lists come from reading.
- **R7. Files.** No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded.
- **R8. Moves first.** Where a deliverable starts with a pure move (the branch move in D2, the single build of the resumed job in D3, `_finish_run` in D4), run `uv run pytest tests/swarm` after the move and before the behaviour change. Both land in the one commit.

### Part B section D3, in full

### D3. Accepted settings are used and survive resume (C-0389, C-0463, C-0465)

**Delivers.** The job file's proxy variable names, model list, salvage switch and schema version take effect. Resume keeps those and also the merge mode, status rule and recipe. (Salvage means accepting a badly formatted answer when the recipe can still read it.)

**Why these three together.** Each setting must be both used and saved. Splitting them would change the manifest, its pinned field list and the resume code three times.

**Split seam.** If the plan for D3 exceeds 8 hours, it may split before C-0463 (the proxy variable names and the model list).

**Design decision.**

1. Start with a pure move. `resume_mode` builds the resumed job twice (`preflight.py:2026-2076`). Build it once, and let only the lens-derived values differ. Then add the fields below.
2. Add these optional manifest fields, each with default `None`: `accepted_amalgamation_mode`, `accepted_status_policy`, `accepted_recipe`, `accepted_schema_version`, `accepted_salvage`, `accepted_base_url_env`, `accepted_api_key_env`. They follow the existing `accepted_*` fields (`models.py:1454-1458`). They are single values, not a saved copy of the whole normalization block, because `retain_raw` and `accepted_recipe_args` are already saved and a second copy could disagree. The last two hold names of environment variables, never their values.
3. `run_preflight` fills them (`preflight.py:1854-1887`). `resume_mode` restores them in the one job it now builds. An empty or missing recipe falls back to the lens snapshot, as today. `--force-relens` still takes the recipe from the live lens and everything else from the manifest.
4. Pass `schema_version` and `salvage_enabled` to `normalize_wave2` at both calls (`commands.py:2178` and `:2909`). The function already accepts them.
5. Pass the job's variable names as `proxy_url_env` and `proxy_key_env` at both `_resolve_run_transport_factory` calls (`commands.py:1958` and `:2815`). The function already accepts them.
6. Model list: entries that start with `lens-default-model-` are placeholders (written at `commands.py:889` and `:1828`; make the prefix one constant). If the job names any real model, those names form the pool. If all entries are placeholders, the pool comes from the `T2Model0N` variables, as today.
7. Hand the pool over in a new keyword, `pool_models`, which `read_env_for_pool` accepts instead of reading the slots (`transports/openai_compat.py:184`). `_resolve_run_transport_factory` passes the job's real names through it. The keyword is optional, so the reflect command, which calls `read_env_for_pool` from `_lazy_openai_factory` (`reflect/ensemble.py:258`), is unchanged. The existing filter that skips some model names (`transports/openai_compat.py:219`) applies to both sources.
8. A short model list is reduced with a warning, as today (`preflight.py:1817-1834`, pinned by `tests/swarm/test_e2e_user_guide.py:569-598`). It is not refused. The count used is this: the worker count is reduced to the number of usable names, after placeholders and skipped names are removed. This happens in the first checks, before the manifest is written. Zero usable names is refused there.
9. An old manifest (`accepted_base_url_env is None`) keeps using the environment pool on resume. Its first run used that pool even if its job file named other models, and a resumed slot must keep its model.

**What an old manifest resumes with:** `normalize+merge`, the default status rule (floor 2, success first, partial threshold 2), the snapshot's recipe, schema version `1.0`, salvage on, `T2ProxyUrl` and `T2ProxyKey`, and the environment pool. This is exactly today's behaviour.

**Acceptance checks.**

- A job with mode `normalize`, floor 3 and a non-default recipe resumes with the same three values and writes no `merged.md`.
- A manifest without the new keys resumes as listed above, and its bytes do not change.
- A model list with fewer usable names than workers runs with that smaller number of workers and a warning. A list with no usable name is refused in the first checks, and no manifest is written.
- No secret value is in the manifest or the contract.
- `superclaude reflect` behaves as before: its call is unchanged.

**Failing-first tests.**

| Test file | Asserts |
|---|---|
| `test_manifest.py` | The new fields round-trip, are `None` for an old record, and are in the pinned field list. |
| `test_resume_context.py` | Resume restores mode, status rule, recipe, schema version and salvage, checked in the contract and in the per-worker `.meta.json`. The old-record case matches the list above (it passes today and must keep passing). |
| `test_resume_context.py` | An explicit false or empty saved value is not replaced by a default. A missing value and a present value are tested separately. |
| `test_resume_context.py` | A changed live lens registry does not change an ordinary resume. `--force-relens` replaces the prompt and the recipe only. The manifest bytes are unchanged. No secret value is in the manifest or the contract. |
| `test_resume_context.py` | Coverage guard: build a job with a non-default value in every setting, save it, resume it, and compare. Each difference must be on a written exception list (for example `created`, `output.dir`, `runtime`). |
| `test_parse_error_salvage.py` | A fresh run with salvage off leaves a `parse_error` worker unpromoted, with reason `rejected_salvage_disabled`; its sidecar shows the job's schema version. |
| `test_model_pool_guard.py` | Real names in the job form the pool in order; placeholders use the environment; a skipped name is not used. A list with fewer usable names than workers is reduced to that number with a warning. A list with no usable name is refused before the manifest is written. |
| `test_openai_compat.py` | Custom variable names in the job file are the ones read. The missing-variable error names them. |

**Tests that pin the old behaviour.** The pinned field list in `test_manifest.py` gains the new fields. `tests/swarm/test_e2e_user_guide.py:569-598` pins the reduction with a warning and must keep passing.

**Document lines.** `docs/swarm/command-reference.md:264` (manifest fields); `docs/swarm/user-guide.md:323`.

**Needs first.** D1 (its manifest field and resume change).

**Parallel.** With D6 only. It shares `commands.py` with D1, D2, D4 and D5, and `preflight.py` with D1 and D4.

**Upper size.** 5.5 h. This is a ceiling from the issue's effort table, not measured.

### Part B section 6, the two risk rows of D3

| A job file that names real models used to run on the environment's models. It now calls the named ones. | D3 | This is what the finding asks for. The pull request says so in its first lines. Placeholder lists, including every `--lens` run, are unchanged. |
| A job file can now choose which environment variables are sent as the proxy address and key. | D3 | It holds names only, and the address must also come from a variable. The pull request says to treat job files from others as untrusted. |

## Regeneration: findings of the first plan review that the new plan must fix

The first plan for this source (package `TASK-WF-subIssue1812OfIs-20261225-123227`, archived) was reviewed in the run `pre-TASK-WF-subIssue1812OfIs-20261225124133`. The review found 5 blocking findings, so the plan is written again. Nothing above this section changed.

### Blocking findings the new plan must fix

- F1 (Decision). The check "the text `lens-default-model-` appears once under `src/superclaude/cli/swarm/`" cannot pass: the text is at `commands.py` lines 890 and 1838 (code), 1814 (a comment) and 4298 (the help text of the scaffold command). The check must be limited to code, or the two passages named as allowed.
- F2 (Decision). Four planned tests pass on today's code and were not marked as passing: the empty-recipe resume, the resume of an old record in the variable-names task, the placeholder-only pool, and the call without the new keyword. Each must be its own test and marked as passing today, in the test list and in the fail-log criterion.
- F3 (Missing). The restored recipe and status rule must be checked in the result file and in the redispatched worker's side file on a resumed run, not only on the job that `resume_mode` returns. Two resumed cases are needed, because with fewer successes than the floor no merged file is written whatever the merge mode is: all three workers succeed with merge mode `normalize` and no `merged.md` exists; two of three succeed with floor 3 and the result file's status is `failed`. The non-default recipe must be asserted in the redispatched worker's `.meta.json`.
- F4 (Decision). The check "the printed error names `MyUrl`, not `T2ProxyUrl`" cannot pass: the missing-variable error always appends a fixed hint that names `T2ProxyUrl` and `T2ProxyKey` (`transports/openai_compat.py` lines 158 to 166). The check must read the part after `missing:` only; the hint stays, and the pull request notes say so.
- F5 (Safety). With custom variable names, the value of a variable can reach a saved file: on a network error the transport saves the error's text as the worker's answer (`transports/openai_compat.py` lines 414 to 432) and the run writes it to a `.raw.md` file (`commands.py` lines 1121 to 1124). Read in the HTTP library, not run: a key with an inner line break puts the whole key into the error text, and an address with an unsupported scheme puts the part before `://` into it. The new plan must make the transport save a network error by its class name only, test it with a mock handler that raises such an error itself (the mock transport replaces the layer that would raise it), and promise no more than the code does: text that a server sends back in an error reply is saved as today.

### Medium findings the new plan must not repeat

- F6. The coverage guard must assert that every setting of the job it builds differs from its default, compare against the job after the first checks, and give a reason for each listed exception, including the done-marker switch that resume does not restore.
- F7. The pass command of the restore task must include `tests/swarm/test_resume_crash_recovery.py`; the pass command of the first-checks pool task must include `tests/swarm/test_inv005_pool_guard.py` and `tests/swarm/test_inv007_empty_pool.py`.
- F8. Two code documentation passages become false and must be reworded: `commands.py` lines 683 to 687 (model names ignored for `openai_compat`) and `preflight.py` lines 1991 to 1993 (`transport.base_url_env` keeps its default on resume).
- F9. The pull request notes must give, for each task, the summary line of its fail log and of its pass log, and the path of the folder that holds the logs.
- F10. The old-record rule must name the transport kind after a `--transport` override, with a test of an old practice record resumed on the real proxy. A new record written with the practice transport and resumed on the real proxy can be refused by the pool-size check; that is intended, tested once and stated in the pull request notes.
- F11. The plan must state that deliverables 01 and 02 are already in the tree and that this work may run beside deliverable 06 only.
- F12. The built-in recipes write a fixed schema version `1.0` into the final text (`recipes/bare_review_v1.py` line 284 and three others). The plan must state that only the side file carries the job's version.
- F13. The test helper `_legacy` removes the target and keeps the new keys, and `_resume` forbids a redispatch; the old-record tests need a new helper that removes only the seven keys, and the cases with a removed worker file call the run command themselves.
- F14. A model name must be stripped before it is tested for the placeholder prefix, in one shared function, with a test for a name with a leading space and for a blank name beside placeholders.

## Revision 1

- Replaces package: TASK-WF-subIssue1812OfIs-20261225-133044 (archived under .dev/tasks/archive/TASK-WF-subIssue1812OfIs-20261225-133044/)
- Review report: .dev/reflect/pre-TASK-WF-subIssue1812OfIs-20261225133424/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-subIssue1812OfIs-20261225-141143 (archived under .dev/tasks/archive/TASK-WF-subIssue1812OfIs-20261225-141143/)
- Review report: .dev/reflect/rereview-TASK-WF-subIssue1812OfIs-20261225-141143/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
