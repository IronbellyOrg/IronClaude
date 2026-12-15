review: 2 of 3

# Re-review 2 of TASK-WF-designSpecRegen-20261210-192803

- Reviewer: `reflect-reviewer` (sonnet class), read-only, fresh context, 2026-12-10, RE-REVIEW prompt of `~/.claude/rules/prompts/document_review_loop_prompts.md`.
- CANDIDATE: `.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-192803/TASK-WF-designSpecRegen-20261210-192803.md` (sha256 4475f17e...425a). BASELINE: `.dev/tasks/archive/TASK-WF-designSpecRegen-20261210-192102/TASK-WF-designSpecRegen-20261210-192102.md` (sha256 cf850cb0...dc62). PRIOR: `.dev/tasks/archive/TASK-WF-designSpecRegen-20261210-192102/artifacts/re-review-1.md`.
- Verdict: **FAIL**
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 7, "note": 2} (R3 to R8 held as Medium, R9 and one new Note)

## Evidence block

Hunks: line 6 (slug 192102 to 192803), line 180 (procedure commands write the canary token as `<canary prefix>`), line 184 (gate commands quoted with `<canary prefix>`), line 187 (`git status --porcelain` clause removed; NFR-007 diff check kept). Unchanged lines depending on a changed hunk: 15 and 19 (depend on the line 6 slug).

## Prior findings

- R1: RESOLVED (lines 180 and 184; the gate's full-token grep over `$E` no longer matches the record).
- R2: RESOLVED (line 187).

## New findings

| Id | Grade | Origin | Summary | Evidence | Fix |
|---|---|---|---|---|---|
| N1 | Blocking (Decision) | changed | Constraints line 19 sets `E=.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-192102/artifacts/evidence`, the superseded package now in `archive/`; after the slug rename at line 6 the record and extract would land outside the active package (or Task 1's `mkdir` fails), contradicting Goal line 15 and source section 16. | candidate:6, :15, :19; source.md:173, :185; archive return-contract.yaml:9-10 | Set `E` to this package's own `artifacts/evidence` and have Task 1 check that `$E`'s parent holds this plan file. |

## Follow-up candidates

- Medium, held: R3 to R8 of re-review 1. Note: R9 of re-review 1; the three-dot diff at line 187 sees only committed paths (follows NFR-007).

## Findings block

```findings-v1
{"prior": "R1", "status": "resolved"}
{"prior": "R2", "status": "resolved"}
{"id": "N1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "E=.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-192102/artifacts/evidence", "refs": ["source section 16"], "claim": "The evidence folder names the superseded package path, so the deliverables land outside the active package."}
```
