# Fates of the commits on origin/ironbelly/shadow-runs not in origin/integration

Derived read-only (2026-12-02) from `git log --oneline origin/integration..origin/ironbelly/shadow-runs` and per-file blob comparison (integration 0a1a8f8de is volatile; shadow-runs tip 8994079e8). Count of commits: 13. `git cherry` marks all 13 with `+` (none has a patch-identical commit on integration, because the squash merges #581 and #582 changed the hashes and patch ids).

Column meanings: files = added/modified/deleted by the commit; identical = file blob on integration is byte-equal to the commit's blob; differing = path exists on integration with other content; missing = path absent on integration at that path. Fate is one of: `landed under another hash`, `needs a PR`, `proposed drop, awaiting owner's typed go`.

| # | Hash | Subject | Files (A/M/D) | Identical | Differing | Missing | Fate | Evidence |
|---|---|---|---|---|---|---|---|---|
| 1 | `9874d63fb` | fix(reflect): shadow steps pin the card model, write merged-verdict.yaml, require the schema in the reviewer brief | 0/4/0 | 1 | 3 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x1 |
| 2 | `c2e3347d3` | fix(reflect): reviewer brief names the exact findings heading | 0/2/0 | 0 | 2 | 0 | landed under another hash | both touched files are older revisions: their blobs equal integration's versions at fc4b22402 (#581); integration edited them later in f2904292e |
| 3 | `792cf8c52` | docs(reflect): shadow-run evidence, troubleshoot report and the 5x3 model-combination experiment | 1289/0/0 | 1289 | 0 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x1289 |
| 4 | `50d4d2b9d` | docs(review-panel): tech-research run 1 report, research, synthesis, debates and QA for the unified Review Panel | 186/0/0 | 186 | 0 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x186 |
| 5 | `ad8f57560` | docs(review-panel): tech-research run 2 report, research, synthesis, debates and QA for the unified Review Panel | 534/0/0 | 534 | 0 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x534 |
| 6 | `f33c467b8` | docs(blocker-classification): per-stage plan packages, stage 0 to 4 reflect reviews, program evidence | 408/0/0 | 375 | 11 | 22 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x375; all 22 missing paths have a counterpart under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` on integration (listed below) |
| 7 | `6a148a1ec` | docs(blocker-classification): cuts debate, 54 tasks in 5 plans trimmed to 19 in 4, open questions rewritten | 276/20/11 | 282 | 4 | 10 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x282; all 10 missing paths have a counterpart under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` on integration (listed below) |
| 8 | `80f8f73fa` | docs(blocker-classification): record owner approval of the plugin twin copy | 0/1/0 | 0 | 1 | 0 | landed under another hash | its one added line (owner approval of the plugin twin copy) is present byte-for-byte in integration's OPEN-QUESTIONS.md, last changed by 64e8eacf2 (#582) |
| 9 | `7f87ad9f7` | docs(blocker-classification): record owner approval of the open-question recommendations | 0/1/0 | 0 | 1 | 0 | landed under another hash | its blob equals integration's version at fc4b22402 (#581); integration edited the file later in 64e8eacf2 (#582) |
| 10 | `9a8149af3` | docs(blocker-classification): stage 0 done (inventory, regrade, control test, spec errata) and stage 1 plan regenerated | 36/2/0 | 37 | 1 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x37 |
| 11 | `bccc449dc` | feat(review): add safety-scan command and print-only follow-up paragraph (issue 552 stage 1) | 18/5/5 | 18 | 5 | 0 | landed under another hash | fc4b22402 feat(review): safety-scan command and print-only follow-up paragraph (issue 552 stage 0 and 1) (#581) x18 |
| 12 | `58f8b9857` | docs(blocker-classification): archive superseded stage 1 package, record stage 0 and 1 results, bar citing the regrade as evidence in stage 3 | 3/4/3 | 4 | 1 | 2 | landed under another hash | 64e8eacf2 feat(review): consequence-based review rule, fixcheck command and rf-qa rewrites (issue 552 stage 3) (#582) x4; all 2 missing paths have a counterpart under `.dev/tasks/done/` or `.dev/tasks/archive/to-do/` on integration (listed below) |
| 13 | `8994079e8` | docs(blocker-classification): handover note for stage 3, planning session closed | 0/1/0 | 1 | 0 | 0 | landed under another hash | 64e8eacf2 feat(review): consequence-based review rule, fixcheck command and rf-qa rewrites (issue 552 stage 3) (#582) x1 |

Basis for the fate on the three commits that carry missing paths: every missing path is the old `to-do/` location of a package that integration holds under `.dev/tasks/done/<slug>/` (blockerStage0, blockerStage3) or `.dev/tasks/archive/to-do/<slug>/` (blockerStage1, blockerStage2, loosenBlockerCla, loosenBlockerRev). Where the counterpart is `identical` the bytes landed unchanged at the new path. Where it `differs`, the commit holds an earlier revision of the plan (a later shadow-runs commit or the stage run replaced it). No row proposes a drop: whether to drop the branch is the owner's decision and needs the owner's typed go. Nothing was changed, copied or deleted.

## Differing files (per-file note)

### `9874d63fb` fix(reflect): shadow steps pin the card model, write merged-verdict.yaml, require the schema in the reviewer brief
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration
- `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`: integration newer: last change f2904292e 2026-11-20T12:03:25-05:00 after shadow commit 2026-11-13
- `tests/cli/reflect/test_shadow_skill_contract.py`: integration newer: last change f2904292e 2026-11-20T12:03:25-05:00 after shadow commit 2026-11-13

### `c2e3347d3` fix(reflect): reviewer brief names the exact findings heading
- `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration
- `tests/cli/reflect/test_shadow_skill_contract.py`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration

### `f33c467b8` docs(blocker-classification): per-stage plan packages, stage 0 to 4 reflect reviews, program evidence
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/00b-jev-default-install-description.md`: integration newer: last change fc4b22402 2026-11-16T19:30:34-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/02-brainstorm/merged-requirements.md`: integration newer: last change fc4b22402 2026-11-16T19:30:34-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/stage-requests/README.md`: integration newer: last change 61ac2c2e6 2026-11-19T21:26:01-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/stage-requests/stage0-request.md`: integration newer: last change fc4b22402 2026-11-16T19:30:34-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/stage-requests/stage1-request.md`: integration newer: last change fc4b22402 2026-11-16T19:30:34-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/stage-requests/stage2-request.md`: integration newer: last change fc4b22402 2026-11-16T19:30:34-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/stage-requests/stage3-request.md`: integration newer: last change 64e8eacf2 2026-11-16T22:32:57-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/stage-requests/stage4-request.md`: integration newer: last change e3e9d636a 2026-11-17T14:03:20-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/TASK-WF-blockerStage4-20261116-030206/TASK-WF-blockerStage4-20261116-030206.md`: integration newer: last change fc4b22402 2026-11-16T19:30:34-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/TASK-WF-blockerStage4-20261116-030206/artifacts/codegraph-grounding.md`: integration newer: last change fc4b22402 2026-11-16T19:30:34-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/TASK-WF-blockerStage4-20261116-030206/source.md`: integration newer: last change fc4b22402 2026-11-16T19:30:34-05:00 after shadow commit 2026-11-16

### `6a148a1ec` docs(blocker-classification): cuts debate, 54 tasks in 5 plans trimmed to 19 in 4, open questions rewritten
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/OPEN-QUESTIONS.md`: integration newer: last change 64e8eacf2 2026-11-16T22:32:57-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/stage-requests/README.md`: integration newer: last change 61ac2c2e6 2026-11-19T21:26:01-05:00 after shadow commit 2026-11-16
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/stage-requests/stage3-request.md`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/stage-requests/stage4-request.md`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration

### `80f8f73fa` docs(blocker-classification): record owner approval of the plugin twin copy
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/OPEN-QUESTIONS.md`: integration newer: last change 64e8eacf2 2026-11-16T22:32:57-05:00 after shadow commit 2026-11-16

### `7f87ad9f7` docs(blocker-classification): record owner approval of the open-question recommendations
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/OPEN-QUESTIONS.md`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration

### `9a8149af3` docs(blocker-classification): stage 0 done (inventory, regrade, control test, spec errata) and stage 1 plan regenerated
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/stage-requests/README.md`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration

### `bccc449dc` feat(review): add safety-scan command and print-only follow-up paragraph (issue 552 stage 1)
- `plugins/superclaude/skills/sc-implement-protocol/SKILL.md`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration
- `plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration
- `src/superclaude/cli/review/__init__.py`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration
- `src/superclaude/skills/sc-implement-protocol/SKILL.md`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration
- `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`: shadow-runs copy is older: its blob equals integration's version at fc4b22402, later edited on integration

### `58f8b9857` docs(blocker-classification): archive superseded stage 1 package, record stage 0 and 1 results, bar citing the regrade as evidence in stage 3
- `.dev/tasks/to-do/BLOCKER-CLASSIFICATION-PROGRAM-20261115/OPEN-QUESTIONS.md`: shadow-runs copy is older: integration holds this blob plus section 4.8 (the handover), which shadow-runs commit `8994079e8` adds (its blob is identical on integration via #582). The integration last-change date (64e8eacf2, 2026-11-16 22:32 -05:00) is earlier than this commit's date only because the commit was authored after the squash.

## Missing paths by commit (each with its counterpart on integration)

### `f33c467b8` docs(blocker-classification): per-stage plan packages, stage 0 to 4 reflect reviews, program evidence (22 missing)
- `.dev/tasks/to-do/TASK-WF-blockerStage0-20261116-021044/TASK-WF-blockerStage0-20261116-021044.md` -> `.dev/tasks/done/TASK-WF-blockerStage0-20261116-021044/TASK-WF-blockerStage0-20261116-021044.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage0-20261116-021044/artifacts/codegraph-grounding.md` -> `.dev/tasks/done/TASK-WF-blockerStage0-20261116-021044/artifacts/codegraph-grounding.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage0-20261116-021044/artifacts/revision-notes.md` -> `.dev/tasks/done/TASK-WF-blockerStage0-20261116-021044/artifacts/revision-notes.md` (identical)
- `.dev/tasks/to-do/TASK-WF-blockerStage0-20261116-021044/return-contract.yaml` -> `.dev/tasks/done/TASK-WF-blockerStage0-20261116-021044/return-contract.yaml` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage0-20261116-021044/source.md` -> `.dev/tasks/done/TASK-WF-blockerStage0-20261116-021044/source.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage1-20261116-030154/TASK-WF-blockerStage1-20261116-030154.md` -> `.dev/tasks/archive/to-do/TASK-WF-blockerStage1-20261116-030154/TASK-WF-blockerStage1-20261116-030154.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage1-20261116-030154/artifacts/codegraph-grounding.md` -> `.dev/tasks/archive/to-do/TASK-WF-blockerStage1-20261116-030154/artifacts/codegraph-grounding.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage1-20261116-030154/source.md` -> `.dev/tasks/archive/to-do/TASK-WF-blockerStage1-20261116-030154/source.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage2-20261116-030156/TASK-WF-blockerStage2-20261116-030156.md` -> `.dev/tasks/archive/to-do/TASK-WF-blockerStage2-20261116-030156/TASK-WF-blockerStage2-20261116-030156.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage2-20261116-030156/artifacts/codegraph-grounding.md` -> `.dev/tasks/archive/to-do/TASK-WF-blockerStage2-20261116-030156/artifacts/codegraph-grounding.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage2-20261116-030156/source.md` -> `.dev/tasks/archive/to-do/TASK-WF-blockerStage2-20261116-030156/source.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage3-20261116-030158/TASK-WF-blockerStage3-20261116-030158.md` -> `.dev/tasks/done/TASK-WF-blockerStage3-20261116-030158/TASK-WF-blockerStage3-20261116-030158.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage3-20261116-030158/artifacts/codegraph-grounding.md` -> `.dev/tasks/done/TASK-WF-blockerStage3-20261116-030158/artifacts/codegraph-grounding.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage3-20261116-030158/source.md` -> `.dev/tasks/done/TASK-WF-blockerStage3-20261116-030158/source.md` (differs)
- `.dev/tasks/to-do/TASK-WF-loosenBlockerCla-20261115-133045/TASK-WF-loosenBlockerCla-20261115-133045.md` -> `.dev/tasks/archive/to-do/TASK-WF-loosenBlockerCla-20261115-133045/TASK-WF-loosenBlockerCla-20261115-133045.md` (identical)
- `.dev/tasks/to-do/TASK-WF-loosenBlockerCla-20261115-133045/artifacts/codegraph-grounding.md` -> `.dev/tasks/archive/to-do/TASK-WF-loosenBlockerCla-20261115-133045/artifacts/codegraph-grounding.md` (identical)
- `.dev/tasks/to-do/TASK-WF-loosenBlockerCla-20261115-133045/return-contract.yaml` -> `.dev/tasks/archive/to-do/TASK-WF-loosenBlockerCla-20261115-133045/return-contract.yaml` (identical)
- `.dev/tasks/to-do/TASK-WF-loosenBlockerCla-20261115-133045/source.md` -> `.dev/tasks/archive/to-do/TASK-WF-loosenBlockerCla-20261115-133045/source.md` (identical)
- `.dev/tasks/to-do/TASK-WF-loosenBlockerRev-20261115-210254/TASK-WF-loosenBlockerRev-20261115-210254.md` -> `.dev/tasks/archive/to-do/TASK-WF-loosenBlockerRev-20261115-210254/TASK-WF-loosenBlockerRev-20261115-210254.md` (identical)
- `.dev/tasks/to-do/TASK-WF-loosenBlockerRev-20261115-210254/artifacts/codegraph-grounding.md` -> `.dev/tasks/archive/to-do/TASK-WF-loosenBlockerRev-20261115-210254/artifacts/codegraph-grounding.md` (identical)
- `.dev/tasks/to-do/TASK-WF-loosenBlockerRev-20261115-210254/return-contract.yaml` -> `.dev/tasks/archive/to-do/TASK-WF-loosenBlockerRev-20261115-210254/return-contract.yaml` (identical)
- `.dev/tasks/to-do/TASK-WF-loosenBlockerRev-20261115-210254/source.md` -> `.dev/tasks/archive/to-do/TASK-WF-loosenBlockerRev-20261115-210254/source.md` (identical)

### `6a148a1ec` docs(blocker-classification): cuts debate, 54 tasks in 5 plans trimmed to 19 in 4, open questions rewritten (10 missing)
- `.dev/tasks/to-do/TASK-WF-blockerStage0-20261116-021044/TASK-WF-blockerStage0-20261116-021044.md` -> `.dev/tasks/done/TASK-WF-blockerStage0-20261116-021044/TASK-WF-blockerStage0-20261116-021044.md` (identical)
- `.dev/tasks/to-do/TASK-WF-blockerStage0-20261116-021044/artifacts/codegraph-grounding.md` -> `.dev/tasks/done/TASK-WF-blockerStage0-20261116-021044/artifacts/codegraph-grounding.md` (identical)
- `.dev/tasks/to-do/TASK-WF-blockerStage0-20261116-021044/return-contract.yaml` -> `.dev/tasks/done/TASK-WF-blockerStage0-20261116-021044/return-contract.yaml` (identical)
- `.dev/tasks/to-do/TASK-WF-blockerStage0-20261116-021044/source.md` -> `.dev/tasks/done/TASK-WF-blockerStage0-20261116-021044/source.md` (identical)
- `.dev/tasks/to-do/TASK-WF-blockerStage1-20261116-030154/TASK-WF-blockerStage1-20261116-030154.md` -> `.dev/tasks/archive/to-do/TASK-WF-blockerStage1-20261116-030154/TASK-WF-blockerStage1-20261116-030154.md` (identical)
- `.dev/tasks/to-do/TASK-WF-blockerStage1-20261116-030154/artifacts/codegraph-grounding.md` -> `.dev/tasks/archive/to-do/TASK-WF-blockerStage1-20261116-030154/artifacts/codegraph-grounding.md` (identical)
- `.dev/tasks/to-do/TASK-WF-blockerStage1-20261116-030154/source.md` -> `.dev/tasks/archive/to-do/TASK-WF-blockerStage1-20261116-030154/source.md` (identical)
- `.dev/tasks/to-do/TASK-WF-blockerStage3-20261116-030158/TASK-WF-blockerStage3-20261116-030158.md` -> `.dev/tasks/done/TASK-WF-blockerStage3-20261116-030158/TASK-WF-blockerStage3-20261116-030158.md` (differs)
- `.dev/tasks/to-do/TASK-WF-blockerStage3-20261116-030158/artifacts/codegraph-grounding.md` -> `.dev/tasks/done/TASK-WF-blockerStage3-20261116-030158/artifacts/codegraph-grounding.md` (identical)
- `.dev/tasks/to-do/TASK-WF-blockerStage3-20261116-030158/source.md` -> `.dev/tasks/done/TASK-WF-blockerStage3-20261116-030158/source.md` (differs)

### `58f8b9857` docs(blocker-classification): archive superseded stage 1 package, record stage 0 and 1 results, bar citing the regrade as evidence in stage 3 (2 missing)
- `.dev/tasks/to-do/TASK-WF-blockerStage3-20261116-030158/TASK-WF-blockerStage3-20261116-030158.md` -> `.dev/tasks/done/TASK-WF-blockerStage3-20261116-030158/TASK-WF-blockerStage3-20261116-030158.md` (identical)
- `.dev/tasks/to-do/TASK-WF-blockerStage3-20261116-030158/source.md` -> `.dev/tasks/done/TASK-WF-blockerStage3-20261116-030158/source.md` (identical)

## Also deleted by a commit (not counted as missing)

- `6a148a1ec` deletes 11 path(s): `TASK-WF-blockerStage2-20261116-030156`, `TASK-WF-loosenBlockerCla-20261115-133045`, `TASK-WF-loosenBlockerRev-20261115-210254`
- `bccc449dc` deletes 5 path(s): `TASK-WF-blockerStage0-20261116-021044`
- `58f8b9857` deletes 3 path(s): `TASK-WF-blockerStage1-20261116-030154`
