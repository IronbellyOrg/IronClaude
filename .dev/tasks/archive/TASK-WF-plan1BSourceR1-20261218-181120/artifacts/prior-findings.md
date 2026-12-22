# Reflect report (UC-1, pre-execution), plan 1b, round 2

Plan: /home/coder/workspaces/worktrees/IronClaude/issue-917/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-174914/TASK-WF-plan1BSourceR1-20261218-174914.md (20 tasks, 11 phases; replaces TASK-WF-plan1BSource-20261218-164607, archived)
Source: .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-174914/source.md (sha256 eec2ed3e...a0c)
Input snapshot: artifacts/input-snapshot.yaml (tree sha256 3cecb143...bde6)
Tier: 2 (analyzer on haiku, QA on opus; executor class sonnet). No adversarial debate ran: the two cards agree on every shared finding and differ only in grade, so the merge below is a union with the higher grade resolved by the rule of the review severity model (see Grading). merge_mode: single-orchestrator union (F2-style fallback recorded loudly).
Evidence validation: a separate evidence-validator agent re-read every citation of both cards: 15 of 15 findings FOUNDED or PARTLY, 0 UNFOUNDED, 0 dropped. Blind calibration (sonnet): grades noted per finding below.
Status: FAIL (6 blocking findings open; regeneration already ran once, so the route is `escalate`).

## Prior-round findings (round 1, seven blockers)

Six resolved (limits text per surviving count; six-case report fixtures; `--study` path forms for the listed commands; `--isolation-ok` at scoring; pilot judges; dropped case on disk). The seventh (comment-case build route) is resolved in part: R2-F1 and R2-F4 are defects of the new route.

## Findings

| Id | Grade | What | Evidence (re-read) |
|---|---|---|---|
| R2-F1 | Blocking (Decision) | Task 8 adds `fetch-comments` to `EVAL_SUBCOMMANDS`, but the layer test asserts `len(EVAL_SUBCOMMANDS) == 15` and is named "fifteen"; Task 8's own acceptance (layer test passes) cannot be met as written. Cards: analyzer A1, QA Q3 (both). Calibrator: not blocking (mechanical). | tests/review/decide/test_layers.py:189, 198; plan:107, 112 |
| R2-F2 | Blocking (Decision) | Task 19 runs `eval report` on the private root with no `--public-dir`, but `score` writes `scores.json` into the committed folder; `report` exits 1 `E-NO-SCORES`, so `report-public.md` is never written; the "copy afterwards" fallback runs after the failure. Cards: A2, Q1 (both). Calibrator: not blocking. | runner.py:930-932; report.py:57-59, 73, 449; plan:235 |
| R2-F3 | Blocking (Missing) | Task 15's pilot copies only `cases/`; pilot `score` needs `keys/` too (`E-CASES`) and pilot `eval audit` refuses without answer files (`E-NOTHING-AUDITED`); Task 19's `--isolation-ok` rests on a clean pilot audit. Cards: A3 (blocking), Q4 (Medium); resolved to blocking because a named later step rests on it. Calibrator: not blocking. | score.py:321-326; leak.py:355-360; plan:191, 195, 235 |
| R2-F4 | Blocking (Missing), label HIGH | The comment-built case checks only that the ask comment is earlier than the answer; requirements FR-A-029 require comment text "created and last edited before cutoff_at", and the question is taken outside `_issue_excerpts`, so an ask comment edited after the answer could put later information in the question. Card: A4. Calibrator: blocking. | merged-requirements.md:279; cases.py:635-641, 734; plan:107, 110 |
| R2-F5 | Blocking (Missing) | Task 11 runs `eval leak-check` on all 16 cases without `--max-number`; check 6 fails any case citing an issue or PR number (`#N`, `issue N`, `PR N`, `/issues/N`) when no pre-cutoff number bound exists; transcript cases and the comment case have none; no step computes it and no rule says what a failure does. Conditional on the real text citing such numbers (which I could not check; likely for agent turns). Card: Q2. Calibrator: not blocking (0.5). | leak.py:263-281; cases.py:822-830; plan:142 |
| R2-F6 | Blocking (Safety) | Moving a failed case to `dropped/<id>/` takes its excerpts and key quote out of the staged-content guard's 6-word search (it reads only `excerpts/` and `keys/` of the study root); Task 6 widens that guard while Task 13 narrows it, on a public repository. The path test still catches a staged file under the private root. Card: Q10. Calibrator: blocking. | leak.py:437-446; plan:167 |
| R2-M1 | Medium | A failed development case has no rule; the pilot is fixed at n 3 and 39 calls; `dev/` drop location not stated. (Q5) | plan:167, 191 |
| R2-M2 | Medium | Task 15 takes the bootstrap seed "that Task 16 will name", a later task; source forbids pointing forward. (Q6) | plan:191; source.md:236 |
| R2-M3 | Medium | Task 9 does not name the shared fixtures whose `study.json` lacks `n` (`STUDY`, `runner_fakes` study builder). (Q7) | test_freeze.py:72-83; runner_fakes.py:337-344 |
| R2-M4 | Medium | `report.py:212` prints "(6 cases)" for the 0.20 range, an n = 30 figure outside the limits text. (Q8) | report.py:212 |
| R2-M5 | Medium | `eval leak-guard` is called in Tasks 11, 14, 16, 19 without its required `--study` (private root) and is missing from the path-forms paragraph. (Q9) | leak.py:466-468; plan:22 |
| R2-N1 | Note | `case_dir` must be written `dev`, not `dev/`. (Q11) | freeze.py:347 |

## Grading

Counts: B 6, label_high 1 (R2-F4), M 5, N 1. A finding is blocking when correcting the text changes a required behaviour, a command a later step runs, an acceptance check, or a safety boundary the plan rests on; the reviewer and calibrator labels were information only. The calibrator rated R2-F1, F2, F3 and F5 as mechanical (a loud failure a worker would fix); I kept them blocking for consistency with round 1, where the same class (wrong command arguments, a fixture whose fix needs a choice) was graded blocking. If the coordinator regrades them as Medium, the route becomes surgical (B 2).

## Route

`remediate.py route --blocking 6 --label-high 1 --medium 5 --regenerated-already --regenerations 1` printed `{"route": "escalate", "forced": false}`. The package is marked FAIL with the six open blockers; `/sc:implement` refuses it until the coordinator rules.

## Coverage

The seven owner requirements and four owner points land in Tasks 1 to 20 (see cards); the arithmetic (624 = 48 + 48 + 192 + 192 + 144; 56; 156 = 4 x 39; ceil(0.9 x 16) = 15; minimum-split table) was recomputed by both reviewers and matches. No `file:line` citation was dropped, so the "no dropped citation looks suspicious" check is met by the evidence validator's PARTLY verdicts on R2-M1 and R2-M2 (parts of those two findings were not supported and are recorded narrower than the cards state them).
