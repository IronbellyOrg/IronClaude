## Linked from the Review Panel parent #PARENT as a sibling track (2026-12-01)

This issue stays open as its own measurement track. It is **not** a sub-issue of **#PARENT** ("Review Panel: one re-usable panel for spec-panel, reflect and workflow"), and nothing in #PARENT waits on this issue except the optional quality evals. Card D12 on #PARENT asks the owner to confirm this relation.

**Moved into #PARENT** (so the panel and this framework share one format instead of two):

- The one Fable / Tier 0 check for every panel template (today only `reflect-*` templates are checked, `src/superclaude/cli/review/panel.py`): #RP8 (RP-8), if the owner answers card D6 that way.
- The shared telemetry record `review-telemetry/1` (`src/superclaude/cli/review/telemetry.py`) with served-model identity per call, token lane and the reconciliation check: #RP9 (RP-9). `superclaude lab` extends that record rather than keeping its own store.

**Staying here:** scope 1 (declarative designs), 2 (engine), the Opus ceiling and `opus_roles_allowed` of scope 3, dollar fields of scope 4 beyond the shared ones, scope 5 to 9, the preflight, acceptance 1 to 3, the Opus-ceiling half of acceptance 4 (its Fable half moves to #RP8), and the open questions.

**Open question asked on #PARENT:** whether the headless-Claude backlog rule covers this framework (asked here on 2026-11-17 and 2026-11-24) is card D8 on #PARENT. #PARENT does not wait for it; if a re-test there cannot run, it is carried back to this issue.

**Notes for this issue's body** (not applied; the owner edits the body): the "Blocks" line from the 2026-12-01 impact comment (suggested edit 6: the contribution gate in `src/superclaude/core/HOW-WE-WORK.md:266` depends on evaluation work such as this issue); spec Part E premises are stale (`cli/sprint/` removed by PR #632, the `eval_workflow_vs_task_builder.py` companion removed by PR #656), and the spec file lives only on branch `346Claude-ab-experiment-artifacts`; arms built from the retired spec-panel variants (`ledger`, `ponytail`, `armb`, and `diffgate` folded) should not seed the registry (PR #940); tier model names are now `glm-5.4` and `qwen4-max` (PR #947).
