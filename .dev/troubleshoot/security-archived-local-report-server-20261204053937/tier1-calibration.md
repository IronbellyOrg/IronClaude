# Calibration Report

**Card under calibration**: /home/coder/workspaces/worktrees/IronClaude/issue-719/.dev/troubleshoot/security-archived-local-report-server-20261204053937/tier1-hypothesis.md
**Rubric**: /home/coder/.claude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md
**Card tier**: 1
**Timestamp**: 2026-12-04T05:41:35Z
**Persisted by**: orchestrator, on receipt of the confidence-calibrator agent result (agent has Read only)

## Per-dimension scores

Declared as read: `claim_class: mixed`, `evidence_class: source_static`, `verdict_direction: AFFIRM`. Nothing defaulted.

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Evidence grounding | 1.0 | Card quotes of `page.py:318-327` and `common.py:59-62` match `artifacts/archived-page-ensure-server.txt` (lines 12-33) and `artifacts/archived-common.txt` (lines 5-8). Stdlib `http/server.py` lines 673-674, 780-789, 804 read directly and match. Limits: no Bash, so the git tag object was read only through the captures; the "any Host header" sub-claim has no citation. |
| Runtime check | 0.0 | `mixed` takes the minimum of its parts. The archived-source part is static (inherits 1.0). The stdlib-behaviour part is `runtime_behavior` with `source_static` evidence, which the cross-tab scores 0.0. The card itself says "Runtime check performed?: no". The 0.5 override needs a runnable command exercising the dynamic claim; the `ls`/`git ls-tree`/`git grep` commands test only the "nothing active on this branch" part. Card self-scored 0.5. |
| Symptom coverage | 0.5 | Explains the whole-folder exposure with a listing; leaves the report-identity weakness (`page.py:314`), remote fonts, server lifetime and installed copies on other hosts outside the claim. |
| Reproducibility fit | 0.5 | Deterministic code, but no reproducer attempted (OBSERVE-VIA: nobody). |
| Fix directness | 0.5 | "No code change on this branch" is a precise null action but rests on the unverified premise that no copy exists on other hosts; the real remediation is deferred to an owner decision. Card self-scored 1.0. |
| Domain coherence | 1.0 | One domain: over-broad document root in a local HTTP server. |

## Stage-2 trace (REQUIRED)

| Step | Value | Notes |
|------|-------|-------|
| arithmetic_mean(all_six) | 0.58 | (1.0+0.0+0.5+0.5+0.5+1.0)/6 = 0.5833 |
| gate_M1: evidence_grounding + 0.30 | 1.30 | does not bind |
| gate_M2: runtime_check + 0.30 | 0.30 | binds |
| gated_min | 0.30 | min(0.58, 1.30, 0.30) |
| verdict_cap | none | M3a applies only to `claim_class: runtime_behavior`; this card is `mixed`. |
| **calibrated** | 0.30 | no structural cap lowers it further |
| spot_check_unverifiable | none | no remote URLs cited; git tag objects checked via captures only |
| structural_flags | `locus_unknown` | C3b fired; C1, C2, C3, C4, C5, C7, C8 evaluated and not fired; C6 skipped |

## Confidence

- **Self-reported (in card)**: 0.60 (read, not used as input)
- **Calibrated (this report)**: 0.30
- **Formula applied**: `min(mean=0.58, evidence_grounding+0.30=1.30, runtime_check+0.30=0.30)` = 0.30
- **Delta**: -0.30, driven by Runtime check (0.0 vs 0.5 self-scored) and Fix directness (0.5 vs 1.0)
- **Sensitivity**: accepting the 0.5 Runtime-check override would give 0.67, still below 0.85; verdict unchanged

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `forced_by_depth_deep`
- **Rubric rule fired**: Escalation decision, rule 2 (Forced escalation: `--depth deep`). Later signal rules would also fire: `low_confidence` (0.30 < 0.85), `security_caution` (`--type security`, confidence < 0.95). `source_only_dynamic_claim` does not fire literally (`mixed`). C1 did not fire (no enum token in the headline).
- **Execution restriction**: none (`--no-escalate` not set, depth not `quick`)

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| C1 | no | — | — | Headline (`tier1-hypothesis.md:1`) is prose, not an enum token; producers_path null |
| C2 | no | — | — | `tier1-hypothesis.md:62-64`: rejected alternative is a different mechanism with a file:line, not an enum exclusion |
| C3 | no | — | — | No control arm cited |
| C3b | yes | `locus_unknown` | Runtime check capped at 0.5; already 0.0, so no change | `tier1-hypothesis.md:11` (`runs-in=unknown`); `execution-locus.md:5` (`SAME-ENV: unknown`) |
| C4 | no | — | — | No measurement row or enabling task in the card; tasklist_path null |
| C5 | no | — | — | Card timestamp 2026-12-04T05:40:45Z is earlier than card_mtime 05:41:31Z and not T00:00:00Z |
| C6 | skipped | — | — | input absent: tasklist_path |
| C7 | no | — | — | Card names no established environment property |
| C8 | no | — | — | `tier1-hypothesis.md:22` cites row 1; `behaviour-definitions.md:5` row 1 has Status `fetched:stdlib-local` |

## Notes

- Uncited sub-claim: "to any local client that sends any Host header" (`tier1-hypothesis.md:15`) has no citation; row 1 covers file serving and directory listing only. Not enough to drop Evidence grounding; calibrated 0.30 unchanged.
- Listing condition: stdlib listing applies only absent `index.html`; the card omits that condition. Minor for a folder holding `report.html`.
- Search scope: the "nothing active" negative search covers `src plugins scripts tests` only (not `.claude/`, `.dev/`, root files or `docs`); the card's wording "no other code that serves the coordinator folder" is broader than the search that ran. Observation item 2 shows `origin/integration` (`6edf3355...`) at the same tip as `HEAD`.
- Negative-claim outputs (`ls`, `git ls-tree`, `ss`, `ls -d`) exist only as text in `tier1-observation.md`; the calibrator could not re-run them (Read only).
- Wave 1.5 and Wave 1.6 did not run (scope stop).
- A Tier 2 pass would most usefully add an executed read-only-safe reproducer for the library-behaviour part (stdlib server in a temp directory, a file request, a Host-header request). Whether to run it is the orchestrator's decision.
