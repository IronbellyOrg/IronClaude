# Pipeline Hardening Closure (Wave 4.5) for issue 1153

Written 2026-12-20T23:14Z. Governing refs: `pipeline-hardening-closure.md`, `hardening-output-contract.md`. This run is diagnosis only: no fix exists yet, so the closure states what is proven now and what the plan must still prove.

## HC0: applicability, boundary scan, mechanism

`pipeline_hardening_applicable = true` (set once, here).

| boundary_type | producer / transformers / consumer | evidence_source | risk | decision | rationale |
|---|---|---|---|---|---|
| CLI/subprocess | producer: the proposed `gh pr view ... --json state` and `ls-remote` reads in the SKILL; transformer: the shell output text; consumer: the pure helper `pr_open_ok` and then the push | `tier1-observation.md`; `behaviour-definitions.md` rows 3 and 4; `repro/ls-remote-measure.txt` | the tail-matching of the `ls-remote` pattern reinterprets the requested ref name, so a decoy line can stand in for the exact branch (measured, git 2.47.3) | applicable | A parsed subprocess output decides a hard stop of a push. |
| duplicate-evaluator | the Wave 6 pre-push head guard (`SKILL.md:338`) and its copy in `refs/conflict-mechanical.md:156-164` | `candidate-fixes.md`; `wave1_5-branch-C.md` rows C1, C6 | the two guards can drift: only one gets the open check | applicable | The sync and merge push restates its own head read. |
| sibling-pipeline | Tier 1 sync / Tier 2 merge publication (`conflict-mechanical.md` steps 10 to 12) beside the Wave 6 fix push | `conflict-mechanical.md:156-197` | a sibling push path keeps the gap | applicable | It has its own push command (`conflict-mechanical.md:197`). |
| gate-status-enum | the `terminal_halted` reason set (`conflicts.py` `HALT_REASONS`, `refs/merge-guard.md:349`, SKILL.md Error Handling table) | `tier2-system-architect-hypothesis.md` | a halt reason written by a path that its closed set does not list | applicable | `pr_not_open` is not in `HALT_REASONS`. |
| file-stdin-prompt, generated-artifact-parser, persisted-state, review-selector, prior-escape-unmask | not touched by the fix (the crash re-drive reads recorded events but changes none) | `recovery.py:163-180` | n/a | not_applicable | No such boundary is changed. |

**Mechanism statement (feature-agnostic).** A hard stop that depends on an external system's answer (a pull request's state, a remote branch's existence) can be satisfied by an adjacent proof: a local model of the protocol text, a read whose fields survive the thing being checked (head fields of a merged pull request), or a command whose exit status stands for the exact object when it matched something else (a tail-matched ref). The escape lives at the boundary where agent prose reads a subprocess and a pure function decides, and it admits those proof substitutions.

**known_escapes_caught**: none claimed (no earlier E1 to E5 escape is caught by a passing wave card here).

## Wave statuses

| Wave | Status | One line | Card |
|---|---|---|---|
| HC0 | PASS | Applicability, boundary scan and mechanism recorded above. | this file |
| HC1 | FAIL | The only replays so far are a model of the protocol text and a local `ls-remote` measurement; neither reaches the production entrypoint (an agent following `SKILL.md` and pushing to a real origin), and no fix-reverted/fix-applied pair exists because no fix exists. | `runtime-entrypoint-card.md` |
| HC2 | PASS | Ledger enumerates every consumer found by search: two push commands (`SKILL.md:338`, `conflict-mechanical.md:197`), the draft-mode evaluator, the halt-reason set, the docs and the pins; none is unclassified. | `contract-ledger.md` |
| HC3 | FAIL | The sibling family of `ls-remote`-output readers was swept (K_true 12), but no positive, sibling-negative and mixed fixtures exist yet for the new helper (K_swept 1 of 12 is covered by a measurement; the planned fixtures are not run). | `unmask-sweep.md` |
| HC4 | N/A | Rationale: no independent review or audit gate selects its surface through an indirect selector in this change. The plan's own reflect gates are outside the changed contract. | none (`effective_input_card_path` is null) |
| HC5 | FAIL | Off-path review is `required` (a subprocess is invoked, a pattern is reinterpreted by another layer, a mock models the protocol prose, a sibling copy has its own contract, and the change controls a stop) and has not been performed: there is no fix to review. | this file |

`off_path_review_decision`: `required`. `waiver_status`: `none` (no waiver was used; the unmet proof is reported, not waived). `backtest_status`: `not_run`.

## Verdict (truth table section 5.4, first matching row)

Row 2: any HC1 to HC5 status is FAIL. `pipeline_hardening_verdict`: `blocked`.

Closure blockers (verbatim forms):

- NOT PROVEN — failed hardening wave: HC1
- NOT PROVEN — failed hardening wave: HC3
- NOT PROVEN — failed hardening wave: HC5

The report status itself stays `success`: this is a diagnosis and the blocker is carried into the remediation plan as work to deliver (a downstream stage with its own success enum renders `success_with_hardening_blocker` and may not turn it into a pass).

## What the plan must deliver to clear each blocker

- HC1: a replay that reaches the real boundary (the written protocol run against a local bare origin and a stub `gh`, as the conflict end-to-end tests do), with a fix-reverted run showing the merged-PR plus deleted-branch push is NOT stopped and a fix-applied run showing it is, and the decoy-ref negative witness for the helper.
- HC3: the positive, sibling-negative and mixed full-output fixtures of the QE card, with per-consumer stop assertions.
- HC5: an independent review of the implemented change (the plan's `/sc:reflect --mode pre` and `--mode post`, or a reviewer that did not write it).
