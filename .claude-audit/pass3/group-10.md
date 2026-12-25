# Group 10: Large CLI packages (Pass 3)

**Status**: Complete
**Files in group**: 298   **Profiled**: 6   **Sampled / directory-assessed**: 44 files read in whole or in part, 6 directories assessed
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Medium

## Directory-level assessments

### `src/superclaude/cli/review/` (101 files)
- **Purpose**: the `superclaude review` command group (document review helpers, the "decide" pipeline and its evaluation study, the grader evaluation).
- **Reachable**: yes. `src/superclaude/cli/main.py:617-619` imports `review_group` and registers it. `src/superclaude/cli/review/__init__.py:19-40` loads 13 subcommand modules by name with `importlib`.
- **Health**: live, but it has the most copied helper code of the six packages (file writers, hash helpers, timestamp helpers, `git` runners). See the matrix.
- **Cross-directory links**: `decide/eval/runner_env.py:37` uses `cli/pipeline/process.py`. `grader_eval/runner.py:24-31` and `grader_eval/scoring.py:16` reuse `decide/eval` modules, which is good reuse.
- **New finding**: `review/__init__.py:24-25` lists `lint_cmd` and `estimate_cmd`. Neither file exists (Glob of `src/superclaude/cli/review/**`). The loader skips a missing module silently by design.
- **Files read**: `__init__.py`, `decide_cmd.py`, `decide/eval/_proc.py` (whole); `decide/contract.py`, `decide/eval/runner_env.py`, `ledger.py`, `manifest.py`, `telemetry.py`, `decide/pipeline/{models,quick,run,preflight}.py`, `decide/eval/{calls,cases,report,score,freeze,leak}.py`, `decide/invoke/shadow.py`, `grader_eval/freeze.py` (helper sections only).

### `src/superclaude/cli/eval/` (46 files)
- **Purpose**: the `superclaude eval` harness that drives the real `claude` program against suite files.
- **Reachable**: yes. `main.py:568-570`. Suites are found by directory listing (`eval/commands.py:684`).
- **Health**: live. Little helper duplication (one timestamp helper at `commands.py:1312`, one `subprocess.run` at `commands.py:122`).
- **New finding**: `eval/claude_process.py:253` and `:286` import `superclaude.cli.review.decide.eval.case_audit` to read one constant (`READER_MODEL`). The general harness therefore depends on one study's module, and the same four lines are written twice.
- **Files read**: `claude_process.py` (lines 1-130, 240-294), `retry.py` (1-70), grep excerpts of `commands.py`, `artifact_layout.py`, `models.py`, `schemas/__init__.py`, `suites/__init__.py`.

### `src/superclaude/cli/swarm/` (44 files)
- **Purpose**: the `superclaude swarm` command (one prompt sent to several models, results normalised and merged).
- **Reachable**: yes. `main.py:572-574`; `swarm/__init__.py:136-154` registers eight subcommands. Also used as a library by `cli/reflect/{ensemble,fallback,commands,_diversity}.py`.
- **Health**: live. It owns the only shared file-write helper in the CLI (`swarm/atomic.py`), which `normalize.py:81`, `reduce.py:108`, `commands.py:1101`, `cli/issue_pipeline/approval_record.py:34` and `cli/issue_watch/record.py:526,1400` already use. Four other places in swarm still hand-write the same steps. The four recipe modules each repeat `iso_now` and a truncate helper although `recipes/_primitives.py` exists for shared helpers.
- **Files read**: `__init__.py`, `atomic.py` (whole); `normalize.py`, `reduce.py`, `dispatch.py`, `state.py`, `recipes/{bare_review_v1,findings_table_v1,hypothesis_table_v1,verdict_only_v1,_primitives}.py`, `commands.py` (sections).

### `src/superclaude/cli/audit/` (43 files)
- **Purpose**: Python helpers for an older design of the cleanup audit.
- **Reachable**: no. Confirmed at package level. Pattern `(superclaude\.cli\.audit|from \.+audit[. ]|import audit\b)` over `src/`, `scripts/`, `plugins/`: 4 hits. Two are inside the package (`wiring_analyzer.py:29`, `wiring_gate.py:29`). Two are `cli/issue_watch/cli.py:30` and `cycle.py:27`, which import `issue_watch`'s own `audit` module, not this package. No `python -m superclaude.cli.audit` anywhere in `src/superclaude`. Not in `main.py`.
- **Correction to Pass 1/2**: no `cli/audit` module is reached from production by import. Two files do have a non-import production tie:
  - `credential_scanner.py`: `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:195` re-states its patterns in shell, and `tests/skills/test_closeout_protocol.py:32` imports it to pin the two against each other.
  - `wiring_whitelist.yaml`: pinned as package data by `tests/unit/test_cli_install.py:73`; its only reader is `wiring_config.py`, which is test-only.
- **Health**: already tracked in Pass 1/2 (40 FLAG rows in `pass2/index.tsv`). Not re-flagged.
- **Files read**: `__init__.py` (whole); `checkpoint.py`, `batch_decomposer.py`, `escalation.py` (sections).

### `src/superclaude/cli/observe/` (37 files)
- **Purpose**: the `superclaude observe` terminal view of running workers.
- **Reachable**: yes. `main.py:621-623`. Fixtures are loaded as package data (`observe/parse.py:749,807`, `observe/collector.py:41`).
- **Health**: live and self-contained. Every module except `decision_adapter.py` imports only from `observe` itself. `decision_adapter.py` (imports `cli/asks`) is already tracked in Pass 2. One hand-written file writer (`export.py:276`) and one subprocess runner (`adapter.py:224`) that has real extra behaviour (process-group kill, output cap).
- **Files read**: `export.py` (268-294), `adapter.py` (200-259), import lines of all modules.

### `src/superclaude/cli/pipeline/` (27 files)
- **Purpose**: described in `pipeline/__init__.py:1` as "shared base for CLI pipeline runners".
- **Still used?** Only two modules are used by production code:
  - `process.py` (the `ClaudeProcess` class): `cli/eval/claude_process.py:84`, `cli/reflect/ensemble.py:38`, `cli/reflect/runner.py:31-32`, `cli/review/decide/eval/runner_env.py:37,410`.
  - `frontmatter.py`: `cli/reflect/config.py:25`.
- `models.py` is imported from outside the package only by `cli/audit/reachability.py:700` and `cli/audit/wiring_gate.py:1022`, both test-only.
- Every other module has no importer outside the package in `src/`, `scripts/` or `plugins/` (pattern `(superclaude\.cli\.pipeline|from \.+pipeline[. ])`, 13 hits, all listed above or docstrings). 38 test files under `tests/pipeline/` import them.
- **New finding**: `pipeline/__init__.py:23-89` imports 21 submodules eagerly. Any production import of `superclaude.cli.pipeline.process` therefore loads the whole test-only set. Pass 2 flagged 13 files one by one; the package-level fact is that 2 of 26 modules carry all production use.
- **Stale claim**: `src/superclaude/agents/reuse-auditor.md:115` says "prd already imports from `cli.pipeline`". No module named `prd` appears among the importers found.
- **Files read**: `__init__.py` (whole), `validation_text.py` (31-48), import lines of `process.py`, `frontmatter.py`, `gates.py`, `models.py`, `trailing_gate.py`.

## Profiles

| Field | `src/superclaude/cli/pipeline/__init__.py` |
|---|---|
| What it does | Re-exports 66 names from 21 submodules as the package's public surface. |
| Nature | Python package initialiser. |
| References | Runs on every import of `superclaude.cli.pipeline.*`: `eval/claude_process.py:84`, `reflect/ensemble.py:38`, `reflect/runner.py:31`, `reflect/config.py:25`, `review/decide/eval/runner_env.py:37`. |
| Similar files | None. |
| Superseded? | No. |
| Currently used? | Yes, but only `ClaudeProcess` and `extract_frontmatter` are consumed by production. |
| Recommendation | FLAG. Move `process.py` and `frontmatter.py` to a small shared home (or stop the eager imports), then decide the remaining modules together with `tests/pipeline/` as one unit. Settles it: the owner's statement on whether the roadmap/sprint runners that used the rest will return. |

| Field | `src/superclaude/cli/swarm/atomic.py` |
|---|---|
| What it does | One function, `write_prepared_bytes`: write bytes to a temporary file in the same folder, flush to disk, rename over the target. |
| Nature | Shared helper module (40 lines). |
| References | `swarm/normalize.py:81`, `swarm/reduce.py:108`, `swarm/commands.py:1101`, `issue_pipeline/approval_record.py:34`, `issue_watch/record.py:526,1400`. |
| Similar files | 20 hand-written copies of the same steps in this group (see matrix), 11 more elsewhere in `src/superclaude`. |
| Superseded? | No. It is the natural canonical copy. |
| Currently used? | Yes. |
| Recommendation | KEEP, and FLAG the copies: move this helper out of `swarm/` to a neutral module and point the copies at it. |

| Field | `src/superclaude/cli/review/__init__.py` |
|---|---|
| What it does | Defines the `review` command group and loads subcommand modules from a fixed list of 13 names, skipping any that do not exist. |
| Nature | Click group plus dynamic loader. |
| References | `main.py:617-619`. |
| Similar files | None. |
| Superseded? | No. |
| Currently used? | Yes. |
| Recommendation | FLAG (low). Lines 24-25 name `lint_cmd` and `estimate_cmd`; no such files exist. Other mentions: `docs/reference/review-panel-callers.md:110`, `docs/testing/v6.4.0/user/D14-review-cli.md:7` (content not read). Action: remove the two names or add the modules. Settles it: whether a branch still plans them. |

| Field | `src/superclaude/cli/eval/claude_process.py` |
|---|---|
| What it does | Wraps `ClaudeProcess` so each eval runs with its own home folder and working folder. |
| Nature | Adapter class. |
| References | `tests/cli/eval/test_claude_process_adapter.py`; in-package callers not traced. |
| Similar files | `review/decide/eval/runner_env.py` also wraps `ClaudeProcess` for a study run. Overlap not measured. |
| Superseded? | No. |
| Currently used? | Yes (part of the `eval` command package). |
| Recommendation | FLAG. Lines 253 and 286 import `review.decide.eval.case_audit` for one constant, twice. Move `READER_MODEL` to a neutral place and build the env dict once. |

| Field | `src/superclaude/cli/audit/credential_scanner.py` |
|---|---|
| What it does | Regular-expression patterns for secrets and a `scan_content` function. |
| Nature | Python module inside the test-only `cli/audit` package. |
| References | `tests/audit/test_credential_scanner.py:8`, `tests/audit/test_ac_validation.py:271,280`, `tests/skills/test_closeout_protocol.py:32`, comment at `skills/sc-closeout-protocol/scripts/settle.sh:195`. |
| Similar files | `settle.sh:195` onward carries the same patterns as shell expressions (about 100% of the pattern list by intent, pinned by the test). |
| Superseded? | No. |
| Currently used? | Only as the reference copy for a test. Pass 1: KEEP. |
| Recommendation | KEEP. If `cli/audit/` is retired, this file must move, or `tests/skills/test_closeout_protocol.py` breaks. |

| Field | `src/superclaude/cli/review/decide/eval/_proc.py` |
|---|---|
| What it does | The single guarded runner for read-only `git`/`gh` calls in the decide evaluation. |
| Nature | Helper module (130 lines). |
| References | `decide/eval/cases.py:636`, `leak.py:419`, `freeze.py:50`. |
| Similar files | Direct `subprocess.run` calls that do not use it: `decide/invoke/shadow.py:54`, `decide/eval/runner_env.py:113`, `grader_eval/freeze.py:173`, `review/panel.py:382`. |
| Superseded? | No. |
| Currently used? | Yes. |
| Recommendation | KEEP. FLAG the two `_git` wrappers on top of it (`cases.py:635`, `leak.py:417`) as one duplicate pair. |

## Duplication Matrix

All overlap figures are estimated by reading; none of these pairs is in the computed tables.

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| `swarm/atomic.py:14` `write_prepared_bytes` | `review/decide/pipeline/models.py:155` `_publish` | 85% | B makes the parent folder, names the temp file with the process id, catches `BaseException` | FLAG: one shared helper |
| `review/decide/pipeline/models.py:155` | `review/decide/contract.py:604` `_write_atomic` | 95% | bytes versus text | FLAG: same helper |
| `review/decide/contract.py:604` | `review/decide/eval/runner_env.py:159` `atomic_write` | 90% | B accepts text or bytes, adds thread id to temp name | FLAG: same helper |
| `review/decide/eval/calls.py:287` `write_run_state` | `review/decide/eval/score.py:147` `_write_json` | 90% | A validates first; neither flushes to disk before rename | FLAG: same helper |
| `review/decide/eval/score.py:147` | `review/decide/eval/report.py:467` `_write` | 85% | B writes bytes | FLAG: same helper |
| `review/ledger.py:78` `save` | `review/manifest.py:156` `save` | 60% | manifest has no flush-to-disk and no cleanup on failure | FLAG: same helper, and it closes the safety gap |
| `review/decide/eval/cases.py:800` `write_text` | `pipeline/validation_text.py:43-45` | 80% | both use a fixed `.tmp` name, no flush, no cleanup; two writers at once would collide | FLAG (`validation_text.py` already tracked in Pass 2) |
| `observe/export.py:276` `write_atomic` | `swarm/atomic.py:14` | 80% | observe sets folder mode 0700 and writes text | FLAG: optional mode argument |
| `audit/checkpoint.py:74-88` | `swarm/atomic.py:14` | 80% | no flush-to-disk | Already tracked in Pass 1/2 (package) |
| `swarm/commands.py:1331-1336`, `:3994`, `:4203`; `swarm/preflight.py:1143`, `:1517`; `swarm/state.py:174` | `swarm/atomic.py:14` | 60-80% (only `commands.py:1331` read in full) | inline temp-then-rename in the package that owns the helper | FLAG: call `write_prepared_bytes` |
| `swarm/recipes/bare_review_v1.py:123` `iso_now` | `findings_table_v1.py:137`, `hypothesis_table_v1.py:165`, `verdict_only_v1.py:226` | 100% (body) | docstring only | FLAG: one copy in `recipes/_primitives.py` |
| `swarm/recipes/findings_table_v1.py:142` `_truncate` | `hypothesis_table_v1.py:170` `_truncate`, `verdict_only_v1.py:231` `_flatten` | 100% (body) | name only | FLAG: one copy in `_primitives.py` |
| `review/decide/pipeline/models.py:114` `_now` | `decide/pipeline/run.py:75`, `decide/pipeline/quick.py:91` | 100% | `quick.py` reads the format from `contract` | FLAG: one copy |
| Format string `"%Y-%m-%dT%H:%M:%SZ"`: `review/decide/contract.py:89` | `decide/eval/cases.py:43`, `decide/pipeline/models.py:57`, `preflight.py:54`, `run.py:66`, `review/telemetry.py:142`, `swarm/state.py:133`, `swarm/recipes/_primitives.py:17` | 100% | none | FLAG: one constant per package at least |
| `review/manifest.py:93` `sha256_file` | `review/grader_eval/freeze.py:97`, `decide/eval/cases.py:521`, `decide/eval/runner_env.py:155`, `decide/eval/freeze.py:449` | 95% | `freeze.py:449` returns None on read error | FLAG: one copy |
| `review/decide/pipeline/models.py:118` `_sha256` | `decide/pipeline/preflight.py:70`, `decide/eval/runner_env.py:151`; text variants `quick.py:95`, `review/ledger.py:59` | 100% / 90% | bytes versus text input | FLAG: one copy |
| `review/manifest.py:87` `sha256_json` | `review/panel.py:599` `sha256_json` | same name; `panel.py` body not read | unknown | FLAG: compare, then keep one |
| `review/decide/eval/cases.py:635` `_git` | `review/decide/eval/leak.py:417` `_git` | 85% | `leak` also catches spawn and decode errors | FLAG: keep the `leak` version |
| `review/decide/eval/cases.py:635` `_git` | `review/decide/invoke/shadow.py:53` `_git` | 60% | `shadow` calls `subprocess.run` directly, skips the read-only guard, no timeout | FLAG: route through `_proc.run_readonly` or document why not |
| `review/decide/eval/freeze.py:232` `_read_json` | `decide/eval/score.py:162`, `decide/pipeline/legend.py:41`, `review/manifest_cmd.py:27` | 70% | each raises its own error type | KEEP (the error types differ on purpose) |
| `audit/batch_decomposer.py:138` `_estimate_tokens` | `audit/escalation.py:132`, `cli/init_lite.py:46` | 70% | same "4 characters per token" rule, different inputs | Decide with the `cli/audit` package (already tracked) |
| `eval/retry.py` `RetryOncePolicy` | `swarm/dispatch.py:195` `retry_policy` | under 10% | eval retries a whole eval once by tag; swarm retries one HTTP call on a 5xx answer | KEEP both: same word, different jobs |
| `eval/claude_process.py:253-257` | `eval/claude_process.py:286-290` | 100% | none | FLAG: build once |
| `audit/credential_scanner.py` patterns | `skills/sc-closeout-protocol/scripts/settle.sh:195+` | about 100% by intent | Python versus shell; pinned by `tests/skills/test_closeout_protocol.py:32` | KEEP: intended, test-guarded |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- FLAG `src/superclaude/cli/pipeline/` (package): production uses only `process.py` and `frontmatter.py`; `__init__.py:23-89` loads everything else on every import. Action: separate the two live modules, then decide the rest with `tests/pipeline/`. Evidence: importer grep above (13 hits).
- FLAG file-writer family (20 copies in this group; `path:line` in the matrix): move `swarm/atomic.py` to a neutral module and use it. Unsafe variants: `review/manifest.py:156`, `review/decide/eval/cases.py:800`, `calls.py:287`, `score.py:147`, `report.py:467` do not flush to disk before the rename; `cases.py:802` uses a fixed temp name.
- FLAG swarm recipe helpers: `iso_now` x4 and truncate x3 identical; `recipes/_primitives.py` is the home.
- FLAG timestamp format: one string defined 8 times across `review/` and `swarm/`; `_now` x3 in `review/decide/pipeline/`.
- FLAG hash helpers: 11 one-line copies in `review/`.
- FLAG `git` runners in `review/decide/`: two near-identical wrappers, and `invoke/shadow.py:53` bypasses the guard in `_proc.py`.
- FLAG `src/superclaude/cli/review/__init__.py:24-25`: `lint_cmd`, `estimate_cmd` name modules that do not exist.
- FLAG `src/superclaude/cli/eval/claude_process.py:253,286`: general harness imports a study module; duplicated block.
- Already tracked in Pass 1/2, not re-flagged: all of `cli/audit/` (40 rows), 13 `cli/pipeline/` rows, `observe/decision_adapter.py`, `review/decide/eval/canary.py`, `review/decide/pipeline/sensitivity.py`.
- DELETE: none. CONSOLIDATE (whole files): none. MOVE: none.

## Broken References Found

- `src/superclaude/cli/eval/artifact_layout.py:109` -> `schemas/suite.schema.json`. The file is `src/superclaude/cli/eval/suites/suite.schema.json`; `eval/schemas/` holds only `__init__.py` and `summary.schema.json` (Glob).

Stale statements, not counted as broken references:
- `src/superclaude/agents/reuse-auditor.md:115`: "prd already imports from `cli.pipeline`". No such importer found.
- `src/superclaude/cli/eval/suites/frontier_vs_cheap_combo.yaml:31`: comment carries an absolute path from another machine (`/config/workspace/IronClaude/...`).

## Remaining / Not Audited

- The Medium tier asks for 10 to 15 files read per directory. I met that for `review` (20) and `swarm` (12) only. `eval` (3), `audit` (4), `observe` (2) and `pipeline` (2 plus import lines of 5) are below it; their assessments rest mainly on grep evidence.
- Not read: `review/data/*.json` (18 panel files; duplication among them not checked), `review/decide/eval/data/limits-text*.md` (3 near-named files, not compared), `swarm/lenses/**` and its 8 templates, `observe/fixtures/**`, `eval/suites/*.yaml`, `eval/pty*`.
- `review/panel.py:599` body not read, so the `sha256_json` pair is unconfirmed.
- Four `pass2/index.tsv` rows for `cli/eval` and `cli/swarm` were returned as "omitted long line"; I could not read them, so an overlap with a finding there is possible.
- Skill scripts and hooks were searched only for imports of these six packages and `python -m` calls. Shell calls such as `superclaude review ...` were not counted.
- The link between `tests/` and each package (Group 12's scope) was only counted for `pipeline`.
- `.dev/` was not searched.

## Summary
- DELETE: 0 | CONSOLIDATE: 0 | MOVE: 0 | FLAG: 8 | KEEP: 6 | Broken references: 1

## Notes
- Reachability: `review`, `eval`, `swarm`, `observe` are registered in `main.py` (lines 619, 570, 574, 623). `audit` is reached by no production code. `pipeline` is reached through 2 of its 26 modules.
- The 8 FLAG items are about copied functions inside live files, so the fix is a code change, not a file removal.
- The file-writer copies are not all equal in safety. Merging them onto `swarm/atomic.py` would also fix the copies that skip the flush-to-disk step.
