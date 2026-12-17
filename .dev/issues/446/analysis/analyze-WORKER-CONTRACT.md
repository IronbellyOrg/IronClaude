# Analyze: WORKER-CONTRACT.md — issue 446

## Scope and method

Followed the installed `/sc:analyze` behavioral flow (discover, scan, evaluate, recommend, report), with no `--depth` flag. Target: WC-9 in `src/superclaude/core/WORKER-CONTRACT.md`, its static contract tests and documents that repeat the index-lock rule. Baseline: integration commit `6cc2e8291258e25d6fce531a72137ee8a7b0002e`. This Coordinator checkout is older, so default-branch claims were checked through immutable git objects as well as local Read/Grep inspection; a scoped diff confirmed the final baseline has the same target files as initially inspected `488b1dda8`.

Codegraph: index_state=stale, checked_at=2026-12-01T08:20:12Z; degraded: graph:stale

Access: none for graph lookups. The session exposes no Codegraph or Auggie MCP tools. The primitive switch was unset; `pgrep` found a codegraph init process, so the CLI status was skipped as the installed readiness guide requires. No init/index/sync was started. Continued with Glob, Grep, Read and read-only git/GitHub inspection. Markdown is outside the installed graph guide's indexed surface in any case. No analysis-specific template exists among the issue-protocol templates; this file uses the analyze command's required report elements.

## Discovery and dependency surface

| Surface | Observed state at baseline | Consequence |
|---|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md:42–46` | WC-9 grants only narrow local writes; :46 immediately reports a detected index lock as blocked. | Change the detection response, not write authority. This is a normative agent instruction rather than executable timeout logic. |
| Contract:61 | WC-5 maps blocked to a failed worker lifecycle outcome. | Keep mapping unchanged; the retry prevents a brief collision from reaching it unnecessarily. |
| `tests/skills/test_worker_contract.py:19,124` | Tests read the canonical source; the WC-9 phrase entry pins its heading only. No `index.lock` occurrence exists in this file. | Add meaningful safety and timing pins, not merely a heading test. |
| Test helpers :891–902, positive check :1047–1049, negative check :1276–1283 | Existing phrase-presence and mutated-copy checks. | Reuse their pattern rather than creating a test framework or lock service. |
| `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:713` | Repeats immediate blocking and obsolete line citations (:45 for the lock rule; :59 for WC-5). | Update the repeated rule and affected citations. At this baseline the relevant canonical lines are :46 and :61. |
| Both HOW-WE-WORK copies named in the issue | No index-lock rule found. | No edit needed there. |
| `src/superclaude/skills/sc-git-protocol/refs/safety.md:32`, `scripts/vcs.py:298–307` | Adjacent safety rule refuses a lock and never removes it; helper performs an existence check and refusal. | Preserve this independent safety behavior; do not silently add retries to all git operations. |
| inv-005 historical evidence | Git writes failed at once during the recorded experiment; optional status locks can be brief. | Supports a bounded observational wait, not indefinite waiting or lock cleanup. |

## Findings

### Medium — The approved short-lock tolerance is not expressed in WC-9

WC-9 still gives the old immediate-block instruction. It has no 1/2/3/4-second schedule, no early-exit wording, and no age report. None of the scout's seven contract/test commits replaces that sentence; its blame still points to `f3c1ef0629`. The problem remains a narrow contract feature, not missing Orca runtime code.

Recommendation: replace the index-lock sentence with the issue's complete rule. Re-check after each successive wait, continuing immediately on disappearance. The elapsed check points are approximately 1, 3, 6 and 10 seconds; 1/2/3/4 are wait durations, not absolute deadlines. After persistence, report blocked with the actual path and modification-time age, without restarting the schedule or extending it for a hook.

### Medium — Timing and non-mutation requirements have no contract regression pin

The WC-9 heading test cannot detect loss of the proposed retry, its bound or its safety rules. A successful test of the current heading is not evidence that #446 is implemented.

Recommendation: add a focused phrase-pin group using the existing checker, plus mutation-negative coverage that rejects removal of each independent requirement: ordered waits, about-10-second bound, exit when absent, never delete/move/edit, actual lock path and modification-time age. Pin the schedule strongly enough that a reordered or enlarged schedule cannot pass by retaining the phrase “10 seconds” elsewhere. Use the existing positive/negative style, without runtime sleeps.

### Low — Repeated documentation would otherwise preserve the old immediate-stop rule

The technical reference repeats the sentence, while the two routing-guide copies do not. Editing only the canonical sentence and its tests would leave conflicting instructions in the reference.

Recommendation: align the technical-reference sentence and its relevant source citations. Do not expand into unrelated reference cleanup or routing-guide edits.

### Low — Review provenance must not be mistaken for shipped behavior

PR #861 is CLOSED and unmerged, despite scout's merged classification and guessed date. Its historical findings blob and five #446 review files are real; they are not part of integration. #584/#585 only change approval wording. S13 `retry_cap` changes in the scout history concern hook supervision, not an index-lock wait.

Recommendation: retain historical evidence as such; use the current canonical contract and tests as the implementation baseline.

## Quality, safety, performance and architecture assessment

- Quality: three mutation targets in one area — canonical wording, contract regression checks, repeated technical-reference text. Existing helpers are sufficient.
- Safety: no deletion, rename, edit or attempted stale-lock cleanup. Waiting does not grant any git-write authority. Age alone cannot identify a dead writer; only the person may decide cleanup outside this feature.
- Performance: specified extra delay is at most about 10 seconds when the lock persists, less when it disappears. No live latency or false-block rate was measured. No indefinite polling, long-hook extension, new service or configuration is justified.
- Architecture: a worker-contract change; not an Orca CLI/runtime change, sweep change, attended commit-recovery change or Git implementation change. Keep current `index-locked` helper refusals intact.
- Worktree correctness: use the real per-worktree lock path rather than assuming `.git/index.lock` is a directory path. This is grounded in inv-005's linked-worktree experiment. Handling an unreadable modification time is not specified by the issue; if encountered, report the inability honestly rather than inventing an age or removing the lock.

## Minimal implementation and verification plan

1. Update canonical WC-9 with all stated requirements, keeping the existing snapshot/ref/revert allowance and git-write refusals.
2. Add focused contract pins and negative cases for each independent timing/reporting/non-mutation clause, following the current static-test pattern.
3. Align the technical-reference repetition and affected citations. Leave both HOW-WE-WORK copies alone unless the implementation finds a new repetition.
4. Run `make sync-dev`, `make verify-sync`, `make lint` and `uv run pytest tests/skills/test_worker_contract.py` in the implementing worktree. Record actual results; do not claim that synchronization alone installs core rules globally. Follow repository policy for generated copies and PR handling.

Assumption: the acceptance criterion is normative contract coverage, as written in the issue; no automatic retry engine or live Orca experiment is required. Estimate: 2 hours, simple under the up-to-4-hours/one-area rubric. The written acceptance criteria support a design route without another requirements brainstorm.

## Verification and limits

This pass changed no source, git state or GitHub state. No tests, builds, sync, lint or dynamic lock experiments ran. Static evidence confirms the retry remains absent; runtime worker compliance is Not known yet. The cited report supports the historical status-lock/ref-timeout evidence but does not contain the issue body's pre-commit-hook experiment, which remains unverified here. Today's external Orca implementation and the frequency/duration of real collisions were not checked. The scout's 200-PR inventory is truncated; only retained PR candidates and all seven listed changed-file entries were individually checked, not every repository PR since creation.
