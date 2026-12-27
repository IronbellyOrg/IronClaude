Issue 1671, part 04 ("the scorer, the pass rule and the result file"), one change request: under `.dev/eval-workspaces/exp-find-then-disprove/` only, test-first, build the program that reads saved records and computes the verdict PASS or FAIL, with no model call. Scope and acceptance: @.dev/issues/1671/sub-issues/04-scorer-pass-rule-result.md ; rules: the parts of @.dev/eval-workspaces/exp-find-then-disprove/SPEC.md on the catch test, the counts, the pass rule, the robustness checks, the integrity rule, the label rules and the result file, and the record formats of its section 4 ; layout: sections 2 to 5 of @.dev/eval-workspaces/exp-find-then-disprove/DESIGN.md (`ftd/catch.py`, `ftd/passrule.py`, `ftd/robustness.py`, `ftd/result.py`, `ftd/score.py`) ; code this part builds on: ftd/formats.py, ftd/numbered_diff.py, ftd/difflines.py, ftd/grade.py, ftd/protect.py and ftd/disprove.py under that folder, with the known limits in its LEFT-OUT-RULES.md.

## In plain words

Background: the experiment (issue 1671) compares today's one-step review of a finished task ("arm A") with a two-step review ("arm B"). It must end in one word, PASS or FAIL, computed by a program from a rule fixed before any scored model call. Parts 01 to 03 are merged. This part builds that program.
What each answer does: No answer needed. The plan made from this request goes to the coordinator for approval.
Risks: a wrong line in the program can turn a FAIL into a PASS. Each line of the pass rule needs a test that fails without it.

## Scope of this plan

- In this plan: the five modules named above, the scorer command, their tests, README lines, the checks of the whole change.
- Not in this plan: any model call, the runner (part 10), freeze code (part 05), the label sheet and real cases, and any change to the live review files.
- Reuse parts 01 to 03: the record formats and their readers in `ftd/formats.py`, the diff walk, the a/ and b/ path lookup `grade.file_key`. The same path lookup is used by the place match and by the saved value "cites an added line" (carried from the final plan review of part 03).
- The scorer never imports a module that calls a model. Modules that compute are pure; only `ftd/score.py` reads and writes files.
- Every place where SPEC.md, DESIGN.md and the part's own text differ or leave a choice open is named as a plan decision for the coordinator to approve. SPEC.md wins over DESIGN.md.
- No model name in code, tests or prompts. No network.
- Under 1,500 counted changed lines, without `.dev/tasks`. The part's text says that the result writer becomes its own pull request before work starts if the plan shows more than about 8 hours; the plan says which way and why, for the line count too.
- A part is named "issue 1671, part NN". No task creates a GitHub issue. The pull request text says "Refs IronbellyOrg/IronClaude#1671 (part 04)" and uses no closing word.
- Checks: the experiment folder's tests, `make lint`, `make verify-sync`, ruff on the folder. `make test` is not run locally: the coordinator said the hosted checks are the full gate (msg_ecaebc9d578e).
- Nothing under `.claude/` and nothing under `.dev/issues/` is ever staged.

## Blocking findings of the first review, to be fixed

- A label answer must be one per case and finding text plus place for the catch question and the dismissed-security question together.
- A failed run stores null results; no consistency check may compare them.
- The stored place match is compared with the recomputed place match only, never with "caught".
- A security case caught by arm A and missed by arm B needs its own failing test of line 2.
- The label half of the catch test needs tests: "yes" only on a blocking finding in the place, one "yes" enough, a missing label of each kind stops.
- R1 sets arm A's stand-ins to 0 and needs a test.
- Dismissed findings are those marked disproved and those marked unproven; each needs a test.
- A test asserts that the reason names the first failing computation.

## Medium findings of the first review, not to be repeated

- Two findings with one id in a row are not handled.
- R3 and R4 do not say what happens to the tokens and stand-ins of a removed case that was left out.

## Revision 1

- Replaces package: TASK-WF-part04Request-20261227-103738 (archived under .dev/tasks/archive/TASK-WF-part04Request-20261227-103738/)
- Review report: .dev/reflect/pre-part04Request-20261227103745/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part04Request-20261227-103950 (archived under .dev/tasks/archive/TASK-WF-part04Request-20261227-103950/)
- Review report: .dev/reflect/coordinator-part04Request-20261227104654/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
