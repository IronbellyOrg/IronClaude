```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 14
citations_revalidated: 14
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is a check of the plan for trying cheaper ways to ask Jev (the outside scoring model) before the trial of issue 1728.
What each answer does: No answer needed. The planning step repairs the blocking findings next.
Risks: implemented as first written, the dry run could not run, the result file could miss required steps, and the size of one form could not be checked before paying.

## Verdict

FAIL: three blocking findings, all repairable by text changes in the plan.

## Coverage

All three labelled requirements are named by a task (100%). Counting the four inferred ones, 4 of 7 match by word overlap; the three misses are covered by reading.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | "Compare at most six ways of asking Jev, using the 57 pair runs already seen as tuning data, first on a small sample and then on the full list for the best one or two." | source.md:21 | none (0.45) |
| INF-002 | "Fix the rule for picking the winner before the first paid call, respect the token limits (5 million per form in the sample step, 40 million in all), and stop on a payment or rate-limit refusal." | source.md:21 | none (0.55) |
| INF-003 | "Put the exact winning request form and limit, or the present form if none wins, into the trial script of issue 1728 before the trial is switched on." | source.md:21 | Task 7 (0.73) |
| INF-004 | "No new large-model calls, no made-up issue lists, and the original research records stay unchanged and local." | source.md:21 | none (0.43) |

## Findings

Plan lines are of the reviewed plan. Full claim and fix for each: `adversarial/merged-verdict.yaml`.

| id | grade | plan lines | finding |
|---|---|---|---|
| M1 | Blocking (Decision) | 94, 98, 100, 114 | The dry run is ordered before the freeze it needs, so it cannot run. |
| M2 | Blocking (Missing) | 163, 169-174 | The five steps the result file must record are never named. |
| M3 | Blocking (Decision) | 42, 98, 121 | The size of the two-pass form cannot be checked before sending. |
| M4 | Medium | 74, 77 | A lowered limit could let a form win with a much longer list. |
| M5 | Medium | 163-167 | Nothing tells the coordinator the result exists before switch-on. |
| M6 | Medium | 65-86, 104-108 | Scorer and runner are never tested together. |
| M7 | Medium | 73-76, 130 | No formula for the projected size. |
| M8 | Medium | 79, 96 | Elapsed time is not recorded comparably. |
| M9 | Medium | 100 | No way forward after a runner fault found once calls have started. |
| M10 | Medium | 174 | The git status check cannot see the other worktree. |
| M11 | Medium | 43 | Lines inside a template comment can enter the richer entry. |
| M12 | Medium | 20, 96 | Whether Jev repeats its answers is unmeasured, and the result does not say so. |
| N1 | Note | 121, 138, 154 | Evidence files end in `.log` where the newer repository gate asks for `.md`. |
| N2 | Note | 79 | "One record per check" does not say which record. |

## How this review ran

- Two reviewers: the sonnet slot (analyzer) and the opus slot (qa). The haiku slot was left out because it can be answered by a GLM model, which the coordinator banned. So the review panel was not used, and model diversity is reduced.
- The plan's author session runs the sonnet-slot model, so reviewer 1 shares it in a fresh context.
- One debate round, not the two the review rules show as the normal pattern; no second round and no invariant probe.
- Grades: the reviewers marked N1 Medium. It is graded Note here because only a file ending changes. Counted as Medium there would be 10, which would make the repair rule rebuild the whole plan instead of editing it.
