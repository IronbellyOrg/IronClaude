472f6ce4aaafd5e98e6968634539d2361100b930
Review one task for spec compliance.

Task brief: ## Task 3: Gather facts for the 36 closed items

Depends on: Task 2

Run the script on exactly these closed issues of IronbellyOrg/IronClaude and save the JSON to `./artifacts/facts.json`. Bugs: 545, 404, 387, 517, 780, 607, 566, 456. Features: 926, 523, 330, 438, 305, 323, 375, 891. Tasks: 922, 610, 703, 60, 324, 239, 357. Decisions: 290, 289, 580, 551, 723, 826, 571. Questions: 444, 463, 320, 574, 575, 573. Items 580, 551, 723, 444, 463, 320 and 573 were closed NOT_PLANNED; for a decision or a question that closure is the recorded answer (no), so the item stays and its row will be marked `outcome: answered-no`. Every other item must be closed COMPLETED. If an item is open, not found, in another repository, closed DUPLICATE, or (for a bug, feature or task) closed NOT_PLANNED, replace it with another closed COMPLETED issue of the same kind from `gh issue list --state closed` and record the swap. The kind of an item is decided by this rule, not by the GitHub issue type: bug if it reports wrong behaviour; feature if it asks for new behaviour; task if it is a bounded chore with no design choice; decision if it asks someone with authority to choose between options; question if it asks to find something out. Write `./artifacts/facts-notes.md` with the kind of every item, its state reason, any swap, and the kind counts.

Acceptance criteria:
T3.AC1: `./artifacts/facts.json` has 36 entries, each with a number, title, state reason and comment count.
T3.AC2: `./artifacts/facts-notes.md` shows at least 5 items per kind, every bug, feature and task closed COMPLETED, and every swap or its absence.
Global constraints: - Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call and no paid model run.
- GitHub is read-only: `gh issue view`, `gh issue list`, `gh pr view` and `gh api` GET calls on IronbellyOrg/IronClaude are allowed on any issue whatever its state (the sibling issues 721, 898, 899, 930, 921, the evidence issues 923, 520, 549, 611, 346, and the labelled items). No comment, label, edit, close or any other write. Open issues are read, never scored or relabelled; the labelled set uses closed issues only.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged, and so is `.dev/issues/923/` (M-01). Review folders under `.dev/reflect/` stay on disk, are not staged and are not part of the change set.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/__init__.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.
- The area rule is one rule, defined in Task 1 and stated in Task 5: product areas only. `src/superclaude/skills/<name>/...` is `skills/<name>`; `src/superclaude/cli/<name>/...` is `cli/<name>`; every other file under `src/superclaude/` (flat folders agents, commands, core, hooks, and the top-level files of skills and cli) is `<first folder under src/superclaude>`; `docs/...` is `docs`; `scripts/...` is `scripts`; any other first segment (for example `.github`) is its own area; paths under `tests/` are reported as `tests`, paths under `.dev/` and `plugins/` and files at the repository root as `meta`, and `tests` and `meta` never count as an area.
Start sha: 472f6ce4aaafd5e98e6968634539d2361100b930
Diff against the start snapshot: New file .dev/tasks/to-do/TASK-WF-planSourceR2-20261201-045448/artifacts/facts-notes.md (full text):
# Facts notes (Task 3)

Facts were gathered with `uv run python scripts/complexity_facts.py <36 numbers>` (read-only `gh issue view` and `gh pr view`), saved in `./facts.json` in this order (the order decides `holdout` in Task 4).

## Kind rule and results

The kind of an item is decided by the rule of the plan, not by the GitHub issue type (the type is shown only as a fact): bug if it reports wrong behaviour; feature if it asks for new behaviour; task if it is a bounded chore with no design choice; decision if it asks someone with authority to choose between options; question if it asks to find something out. Decided from the title and the opening of the body.

Deviations from the listed kinds, each with its reason:
- 357 "Block bare python/python3/pip in Bash with a PreToolUse hook": listed as a task, but it asks for new behaviour (a hook), so by the rule it is a **feature**.
- 826 "Define the release path ...": issue type Feature, but its body says "Proposed Solution: Not decided. The owner needs to pick the promotion rule first; options to choose from", so it is a **decision**.
- 571 "Release 6.0.0 ... (plan for review)": a plan the owners review and approve with open decisions, kept as **decision**.
- 574 and 575 "Install and evaluate ...": the ask is to find out whether the tool helps (both ended REJECT), so **question**, although typed Feature.
- 723 "Protect master and integration with GitHub rules (parked ...)": titled `[FEATURE]`, but its body says "Nothing below is built or decided", lists options and open questions (is it allowed by the plan, does it need a paid plan) and records that the owner "shelved it for later"; it asks the owner to decide whether to switch on server-side rules, so it is a **decision**. Closed NOT_PLANNED, that closure is the recorded answer (no), so the item stays with `outcome: answered-no`.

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

New file .dev/tasks/to-do/TASK-WF-planSourceR2-20261201-045448/artifacts/facts.json (JSON list written by the script; the reviewer must Read it; per-entry digest below):
545 state=CLOSED state_reason=COMPLETED comments=2 title=[BUG] recommend help advertises a Python module command that keys=14
404 state=CLOSED state_reason=COMPLETED comments=0 title=[BUG] A full test run rewrites a tracked file in the reposit keys=14
387 state=CLOSED state_reason=COMPLETED comments=3 title=Hook block-bare-python.sh misses python3 in an unquoted shel keys=14
517 state=CLOSED state_reason=COMPLETED comments=11 title=[BUG] ccsession proxy: a tier whose first model always think keys=14
780 state=CLOSED state_reason=COMPLETED comments=6 title=[BUG] Orca registers this repository under the upstream proj keys=14
607 state=CLOSED state_reason=COMPLETED comments=1 title=[BUG] ccsession launch takes 20 seconds and 5-10% of the CPU keys=14
566 state=CLOSED state_reason=COMPLETED comments=9 title=[BUG] swarm resume loses lens, next command and caller metad keys=14
456 state=CLOSED state_reason=COMPLETED comments=0 title=[BUG] pr-submit waits the full timeout on an Augment review  keys=14
926 state=CLOSED state_reason=COMPLETED comments=2 title=[FEATURE] Update GLM-5.3 to GLM-5.4 and the old Qwen model t keys=14
523 state=CLOSED state_reason=COMPLETED comments=2 title=[FEATURE] Add muse-ember-1.0 as a Tier 4 model keys=14
330 state=CLOSED state_reason=COMPLETED comments=0 title=[Feature]:  Ensure Ponytail is installed/added as a plugin o keys=14
438 state=CLOSED state_reason=COMPLETED comments=2 title=[FEATURE] Make /sc:issue --create set issue types and fields keys=14
305 state=CLOSED state_reason=COMPLETED comments=0 title=[Feature]:  [featRel] pr-submit Conflict Resolution keys=14
323 state=CLOSED state_reason=COMPLETED comments=36 title=[Feature]: Replace Codememory-mcp with CodeGraph keys=14
375 state=CLOSED state_reason=COMPLETED comments=2 title=[Feature]: pr-submit status change feature keys=14
891 state=CLOSED state_reason=COMPLETED comments=4 title=[FEATURE] Add Implement Status to the trigger and claim pipe keys=14
922 state=CLOSED state_reason=COMPLETED comments=2 title=[DOCS] Update docs/reference/model-aliases.md to describe th keys=14
610 state=CLOSED state_reason=COMPLETED comments=5 title=Jev preflight step 1: add missing performance phrases to the keys=14
703 state=CLOSED state_reason=COMPLETED comments=6 title=Follow-ups from the issue 624 review: five small items in su keys=14
60 state=CLOSED state_reason=COMPLETED comments=0 title=Pre-existing ruff debt: 35 errors in unrelated test files keys=14
324 state=CLOSED state_reason=COMPLETED comments=0 title=[Other]: Remove Serena keys=14
239 state=CLOSED state_reason=COMPLETED comments=0 title=Model names Hard Coded into CCSession keys=14
357 state=CLOSED state_reason=COMPLETED comments=0 title=Block bare python/python3/pip in Bash with a PreToolUse hook keys=14
290 state=CLOSED state_reason=COMPLETED comments=9 title=docs(how-we-work): decide how team members propose and chang keys=14
289 state=CLOSED state_reason=COMPLETED comments=9 title=docs(how-we-work): decide the worktree and branch protocol f keys=14
580 state=CLOSED state_reason=NOT_PLANNED comments=1 title=Decide whether to build a rule-based Bash output pruner (fol keys=14
551 state=CLOSED state_reason=NOT_PLANNED comments=2 title=Model-policy hook v1: design decisions, restrictions it woul keys=14
723 state=CLOSED state_reason=NOT_PLANNED comments=2 title=[FEATURE] Protect master and integration with GitHub rules ( keys=14
826 state=CLOSED state_reason=COMPLETED comments=7 title=[FEATURE] Define the release path from integration to master keys=14
571 state=CLOSED state_reason=COMPLETED comments=37 title=Release 6.0.0: remove headless CLI families, swarm and retir keys=14
444 state=CLOSED state_reason=NOT_PLANNED comments=3 title=[FEATURE] Evaluate the value, implications and unlocks or re keys=14
463 state=CLOSED state_reason=NOT_PLANNED comments=3 title=[FEATURE] Intelligent Jev or decision-model-based model and  keys=14
320 state=CLOSED state_reason=NOT_PLANNED comments=2 title=Compare PR #303 onboarding guidance with recovered SC/BMAD c keys=14
574 state=CLOSED state_reason=COMPLETED comments=1 title=[FEATURE] Install and evaluate fast-jev compaction (HOLD: no keys=14
575 state=CLOSED state_reason=COMPLETED comments=1 title=[FEATURE] Install and evaluate jev-pruner (HOLD: no live tes keys=14
573 state=CLOSED state_reason=NOT_PLANNED comments=3 title=[FEATURE] Documentation skill retirement: source findings an keys=14
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-planSourceR2-20261201-045448/artifacts/facts-notes.md b/.dev/tasks/to-do/TASK-WF-planSourceR2-20261201-045448/artifacts/facts-notes.md
index 1e44e3e4c..43a66e4f9 100644
--- a/.dev/tasks/to-do/TASK-WF-planSourceR2-20261201-045448/artifacts/facts-notes.md
+++ b/.dev/tasks/to-do/TASK-WF-planSourceR2-20261201-045448/artifacts/facts-notes.md
@@ -1,6 +1,6 @@
 # Facts notes (Task 3)
 
-Facts were gathered with `uv run python scripts/complexity_facts.py <36 numbers>` (read-only `gh issue view` and `gh pr view`), saved in `./facts.json` in this order (the order decides `holdout` in Task 4). Replacing the list entry for 723 by 354 was done with `jq` on that file, at the same position, after the script run for 354.
+Facts were gathered with `uv run python scripts/complexity_facts.py <36 numbers>` (read-only `gh issue view` and `gh pr view`), saved in `./facts.json` in this order (the order decides `holdout` in Task 4).
 
 ## Kind rule and results
 
@@ -11,11 +11,11 @@ Deviations from the listed kinds, each with its reason:
 - 826 "Define the release path ...": issue type Feature, but its body says "Proposed Solution: Not decided. The owner needs to pick the promotion rule first; options to choose from", so it is a **decision**.
 - 571 "Release 6.0.0 ... (plan for review)": a plan the owners review and approve with open decisions, kept as **decision**.
 - 574 and 575 "Install and evaluate ...": the ask is to find out whether the tool helps (both ended REJECT), so **question**, although typed Feature.
+- 723 "Protect master and integration with GitHub rules (parked ...)": titled `[FEATURE]`, but its body says "Nothing below is built or decided", lists options and open questions (is it allowed by the plan, does it need a paid plan) and records that the owner "shelved it for later"; it asks the owner to decide whether to switch on server-side rules, so it is a **decision**. Closed NOT_PLANNED, that closure is the recorded answer (no), so the item stays with `outcome: answered-no`.
 
 ## Swap
 
-- 723 "Protect master and integration with GitHub rules (parked ...)": by the rule it asks for new behaviour (a feature), and it was closed NOT_PLANNED ("shelved it for later"). A bug, feature or task closed NOT_PLANNED must be swapped, so it was replaced at the same position (28) by **354** "v5.0.0 impact runbook: review, approve or change, then delegate the testing and measurement" (decision, closed COMPLETED, 79 comments, no closing pull request).
-- No other swap: no item is open, missing, in another repository or a DUPLICATE; every bug, feature and task is COMPLETED.
+No swap. No item is open, missing, in another repository or a DUPLICATE; every bug, feature and task is closed COMPLETED. (An earlier draft of this file replaced 723 by 354; that was withdrawn because it replaced an item with one of a different kind; 723 stays.)
 
 ## Table (order = Task 3 order)
 
@@ -48,7 +48,7 @@ Deviations from the listed kinds, each with its reason:
 | 25 | 289 | decision | COMPLETED | done | - | 9 | docs(how-we-work): decide the worktree and branch protocol for paralle |
 | 26 | 580 | decision | NOT_PLANNED | answered-no | - | 1 | Decide whether to build a rule-based Bash output pruner (follow-up to  |
 | 27 | 551 | decision | NOT_PLANNED | answered-no | - | 2 | Model-policy hook v1: design decisions, restrictions it would impose,  |
-| 28 | 354 | decision | COMPLETED | done | - | 79 | v5.0.0 impact runbook: review, approve or change, then delegate the te |
+| 28 | 723 | decision | NOT_PLANNED | answered-no | - | 2 | [FEATURE] Protect master and integration with GitHub rules (parked; al |
 | 29 | 826 | decision | COMPLETED | done | Feature | 7 | [FEATURE] Define the release path from integration to master and updat |
 | 30 | 571 | decision | COMPLETED | done | - | 37 | Release 6.0.0: remove headless CLI families, swarm and retired command |
 | 31 | 444 | question | NOT_PLANNED | answered-no | - | 3 | [FEATURE] Evaluate the value, implications and unlocks or rethinks rel |
@@ -66,4 +66,4 @@ Deviations from the listed kinds, each with its reason:
 - decision: 7
 - question: 6
 
-Items with outcome answered-no (closed NOT_PLANNED decisions and questions): 580, 551, 444, 463, 320, 573. Every bug, feature and task is closed COMPLETED. Total 36.
+Items with outcome answered-no (closed NOT_PLANNED decisions and questions): 580, 551, 723, 444, 463, 320, 573. Every bug, feature and task is closed COMPLETED. Total 36.

facts.json delta (stat only; entry at position 28 changed from issue 354 to issue 723):
 .../artifacts/facts.json                           | 28 +++++++---------------
 1 file changed, 9 insertions(+), 19 deletions(-)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=artifacts/facts-notes.md:36 anchor="replace it with another closed COMPLETED issue of the same kind" chk=n,n,n,y family=swap-kind fix=keep 723 at position 28 as a decision with outcome answered-no and drop 354, or swap it for a closed COMPLETED feature covers="replace it with another closed COMPLETED issue of the same kind" first=A1 origin=new: the notes call 723 a feature by the rule, then replace it with 354, which they label a decision; not the same kind.
Saved-probe re-check hit locations (may be empty): 14:- 723 "Protect master and integration with GitHub rules (parked ...)": titled `[FEATURE]`, but its body say
18:No swap. No item is open, missing, in another repository or a DUPLICATE; every bug, feature and task is clo
51:| 28 | 723 | decision | NOT_PLANNED | answered-no | - | 2 | [FEATURE] Protect master and integration with G
69:Items with outcome answered-no (closed NOT_PLANNED decisions and questions): 580, 551, 723, 444, 463, 320, 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
