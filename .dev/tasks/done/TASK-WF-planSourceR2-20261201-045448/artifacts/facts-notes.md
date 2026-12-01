# Facts notes (Task 3)

Facts were gathered with `uv run python scripts/complexity_facts.py <36 numbers>` (read-only `gh issue view` and `gh pr view`), saved in `./facts.json` in this order (the order decides `holdout` in Task 4).

## Kind rule and results

The kind of an item is decided by the rule of the plan, not by the GitHub issue type (the type is shown only as a fact): bug if it reports wrong behaviour; feature if it asks for new behaviour; task if it is a bounded chore with no design choice; decision if it asks someone with authority to choose between options; question if it asks to find something out. Decided from the title and the opening of the body.

Deviations from the listed kinds, each with its reason:
- 357 "Block bare python/python3/pip in Bash with a PreToolUse hook": listed as a task, but it asks for new behaviour (a hook), so by the rule it is a **feature**.
- 826 "Define the release path ...": issue type Feature, but its "Proposed Solution" section says "Not decided. The owner needs to pick the promotion rule first; options to choose from", so it is a **decision**.
- 571 "Release 6.0.0 ... (plan for review)": a plan the owners review and approve with open decisions, kept as **decision**.
- 574 and 575 "Install and evaluate ...": the ask is to find out whether the tool helps (both ended REJECT), so **question**, although typed Feature.
- 723 "Protect master and integration with GitHub rules (parked ...)": titled `[FEATURE]`, but its body says "Nothing below is built or decided", sets out a proposal for the owner to approve ("The proposal (not decided)") and records that the owner asked whether it is allowed by the plan and whether it needs a paid plan, then "shelved it for later" (the body answers both: yes, and no); it asks the owner to decide whether to switch on server-side rules, so it is a **decision**. Closed NOT_PLANNED, that closure is the recorded answer (no), so the item stays with `outcome: answered-no`.

## Swap

No swap. No item is open, missing, in another repository or a DUPLICATE; every bug, feature and task is closed COMPLETED. (An earlier draft of this file replaced 723 by 354; that was withdrawn because it replaced an item with one of a different kind; 723 stays.)

## Table (order = Task 3 order)

| pos | number | kind | state reason | outcome | issue type (fact) | comments | title |
|---|---|---|---|---|---|---|---|
| 1 | 545 | bug | COMPLETED | done | - | 2 | [BUG] recommend help advertises a Python module command that cannot ru |
| 2 | 404 | bug | COMPLETED | done | - | 0 | [BUG] A full test run rewrites a tracked file in the repository |
| 3 | 387 | bug | COMPLETED | done | - | 3 | Hook block-bare-python.sh misses python3 in an unquoted shell heredoc  |
| 4 | 517 | bug | COMPLETED | done | Bug | 11 | [BUG] ccsession proxy: a tier whose first model always thinks fails ev |
| 5 | 780 | bug | COMPLETED | done | Bug | 6 | [BUG] Orca registers this repository under the upstream project id |
| 6 | 607 | bug | COMPLETED | done | Bug | 1 | [BUG] ccsession launch takes 20 seconds and 5-10% of the CPU when sess |
| 7 | 566 | bug | COMPLETED | done | - | 9 | [BUG] swarm resume loses lens, next command and caller metadata |
| 8 | 456 | bug | COMPLETED | done | - | 0 | [BUG] pr-submit waits the full timeout on an Augment review whose stat |
| 9 | 926 | feature | COMPLETED | done | Feature | 2 | [FEATURE] Update GLM-5.3 to GLM-5.4 and the old Qwen model to qwen4-ma |
| 10 | 523 | feature | COMPLETED | done | Feature | 2 | [FEATURE] Add muse-ember-1.0 as a Tier 4 model |
| 11 | 330 | feature | COMPLETED | done | Feature | 0 | [Feature]:  Ensure Ponytail is installed/added as a plugin on all work |
| 12 | 438 | feature | COMPLETED | done | - | 2 | [FEATURE] Make /sc:issue --create set issue types and fields instead o |
| 13 | 305 | feature | COMPLETED | done | Feature | 0 | [Feature]:  [featRel] pr-submit Conflict Resolution |
| 14 | 323 | feature | COMPLETED | done | Feature | 36 | [Feature]: Replace Codememory-mcp with CodeGraph |
| 15 | 375 | feature | COMPLETED | done | Feature | 2 | [Feature]: pr-submit status change feature |
| 16 | 891 | feature | COMPLETED | done | Feature | 4 | [FEATURE] Add Implement Status to the trigger and claim pipeline and m |
| 17 | 922 | task | COMPLETED | done | Task | 2 | [DOCS] Update docs/reference/model-aliases.md to describe the current  |
| 18 | 610 | task | COMPLETED | done | Task | 5 | Jev preflight step 1: add missing performance phrases to the troublesh |
| 19 | 703 | task | COMPLETED | done | Task | 6 | Follow-ups from the issue 624 review: five small items in surgical rem |
| 20 | 60 | task | COMPLETED | done | - | 0 | Pre-existing ruff debt: 35 errors in unrelated test files |
| 21 | 324 | task | COMPLETED | done | - | 0 | [Other]: Remove Serena |
| 22 | 239 | task | COMPLETED | done | - | 0 | Model names Hard Coded into CCSession |
| 23 | 357 | feature | COMPLETED | done | - | 0 | Block bare python/python3/pip in Bash with a PreToolUse hook (UV rule  |
| 24 | 290 | decision | COMPLETED | done | - | 9 | docs(how-we-work): decide how team members propose and change skills,  |
| 25 | 289 | decision | COMPLETED | done | - | 9 | docs(how-we-work): decide the worktree and branch protocol for paralle |
| 26 | 580 | decision | NOT_PLANNED | answered-no | - | 1 | Decide whether to build a rule-based Bash output pruner (follow-up to  |
| 27 | 551 | decision | NOT_PLANNED | answered-no | - | 2 | Model-policy hook v1: design decisions, restrictions it would impose,  |
| 28 | 723 | decision | NOT_PLANNED | answered-no | - | 2 | [FEATURE] Protect master and integration with GitHub rules (parked; al |
| 29 | 826 | decision | COMPLETED | done | Feature | 7 | [FEATURE] Define the release path from integration to master and updat |
| 30 | 571 | decision | COMPLETED | done | - | 37 | Release 6.0.0: remove headless CLI families, swarm and retired command |
| 31 | 444 | question | NOT_PLANNED | answered-no | - | 3 | [FEATURE] Evaluate the value, implications and unlocks or rethinks rel |
| 32 | 463 | question | NOT_PLANNED | answered-no | - | 3 | [FEATURE] Intelligent Jev or decision-model-based model and effort rou |
| 33 | 320 | question | NOT_PLANNED | answered-no | - | 2 | Compare PR #303 onboarding guidance with recovered SC/BMAD command res |
| 34 | 574 | question | COMPLETED | done | Feature | 1 | [FEATURE] Install and evaluate fast-jev compaction (HOLD: no live test |
| 35 | 575 | question | COMPLETED | done | Feature | 1 | [FEATURE] Install and evaluate jev-pruner (HOLD: no live testing yet) |
| 36 | 573 | question | NOT_PLANNED | answered-no | - | 3 | [FEATURE] Documentation skill retirement: source findings and optional |

## Kind counts

- bug: 8
- feature: 9
- task: 6
- decision: 7
- question: 6

Items with outcome answered-no (closed NOT_PLANNED decisions and questions): 580, 551, 723, 444, 463, 320, 573. Every bug, feature and task is closed COMPLETED. Total 36.
