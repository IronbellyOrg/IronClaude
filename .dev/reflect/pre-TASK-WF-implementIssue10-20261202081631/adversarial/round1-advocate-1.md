# Round 1 statement: advocate for Variant 1 (analyzer / sonnet, verdict PASS)

Paths below are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1003. "Plan" is `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/TASK-WF-implementIssue10-20261202-081159.md`.

## Position summary

Variant 1 is the only card that traced Task 4's script through the real ledger code and reported the exit codes (10, 10, 11) and the round-3 header (`review: 3 of 3`) it found (variant-1-original.md:7). It then graded what is left as Medium and Note. I defend the PASS verdict, and I defend the three Medium findings as real but not blocking.

I hold that Variant 2's single Blocking finding (C-001) is mis-graded. The surface rule lives in a reviewer prompt and in command prose, not in the engine, so a stub report that breaks it cannot make the plan unexecutable. At most it is a Medium or Note realism point. Variant 3 has the best prompt-text catches (C-006, C-007). Variant 1 should absorb them, and I concede that below.

## Steelman of Variant 2

Strongest form of its argument: the plan's own Constraints line 19 limits the change to what the accuracy check says remains, and the whole point of Task 1 is to teach reviewers the rule "a finding outside the surface is never blocking" (plan:34). A test that claims to exercise the Review Loop but scripts blockers outside that surface (round 2 on `A_S3` after only `A_S1` was revised; round 3 on `A_S2`, untouched by either revision, plan:86) would pin behaviour the loop itself calls invalid. A later maintainer reading the test would believe unchanged-text blockers are normal. Variant 2 cited the right rule (variant-2-original.md:9, spec-panel.md:262). It also scoped its coverage-slice note honestly as a limit of the slice and not an omission (variant-2-original.md:10), and it was the only card to use the deviation taxonomy.

What it gets right: the script is unrealistic with respect to the surface rule, and that is worth saying.

## Steelman of Variant 3

Strongest form: Variant 3 read the prompt-file and parser seams more closely than anyone. F1 shows the plan's Revise-brief sentence (plan:52) says "give the reason it was declined as `declined <id>`" and drops bullet 6's instruction that this belongs on the `rejected` line. `findings.py:24` has `ACTIONS = ("applied", "rejected")`, and line 259 refuses anything else, so a reviser following the plan text literally can emit `"action": "declined"` and break `parse_fixmap`. F3 (plan:34 adds a bullet, but prompt line 37 still lists the steps a reviewer must follow) and F2 (the Task 5 absence check collides with the literal "no `--remediate`" in the workflow sentence) are concrete, checkable defects that would cost an implementer a failed test or a skipped rule. F7 offers a fix for the red test (merge Tasks 1 to 3). It also verified that the pins in the two named test files survive.

What it gets right: these are real plan-text defects, found by reading the actual prompt and parser, and four of them are not seen by anyone else (U-001).

## Strengths claimed

1. Evidence of execution, not just reading. Variant 1 states the traced sequence (round 1 REVISE exit 10; round 2 clears L1 and opens L2, exit 10; round 3 clears L2 and opens L3 with n == cap 3, ESCALATE, exit 11) (variant-1-original.md:7). I checked the repo: `tests/review/test_review_ledger.py:279-292` already drives a three-round merge with H1 and K1 findings on `A_S3` and no surface-based refusal. So the engine accepts exactly the shape Task 4 scripts, and the plan's acceptance values (10, 10, 11) are feasible.
2. F3 is correct and verified. `A_S2` is defined at `tests/review/test_review_ledger.py:18`. In `tests/review/test_review_cli.py` only `A_S1` (line 15) and `A_S3` (line 16) exist. The plan (line 79) tells the implementer to copy all three from `test_review_cli.py`. Variant 1 graded it Medium and Variant 3 graded it Note (F5).
3. F1 states the real limit of the loop test: it proves a scripted driver obeys exit codes, while plan:83 and plan:89 describe the coordinator as a function inside the test. "No fourth review starts" is true of that driver, and the plan's own acceptance (plan:90) counts reviews that driver started.
4. F2 identifies the red-between-tasks property (plan:41), which Variant 3 also found.
5. F4 and F5 are honest about what could not be checked, and mark [INFERRED] where applicable.

## Weaknesses identified

In my own variant:
- Variant 1 missed C-006 (`declined` vs `rejected`), C-007 (re-review core step list at prompt line 37), C-008, the tier-file isolation point (variant-3 F9) and the `--remediate` check collision (C-004 Medium in Variant 3; Variant 1 only raised a Note about `--t2-engine`). It spent effort on the trace and less on reading prompt text.
- Its confidence is 0.82 and its verdict line says "no Blocking finding open" without addressing the surface-rule question that Variant 2 raised. It never says why the stub's blockers outside the surface are acceptable. That silence is the main gap in my card.
- F1 and F4 are mild; F4 (all four round-1 reviewers should report the finding) has no exit-code effect and could be dropped.

In the opponents:
- Variant 2 never ran or traced the script, and says the issue is "Decision" while grading it Blocking. A finding labelled "MEDIUM severity by the reviewer" but "Blocking (Decision)" is internally inconsistent (variant-2-original.md:9). It reviewed a narrow coverage slice (reviewer-briefs/reviewer-2.md:45-49) and raised nothing on the prompt text or test code, so the whole card rests on one finding.
- Variant 3 grades the red test as Note while Variant 1 says Medium. Its F4 ([INFERRED], N meaning two things) is speculative. F9 tier-file isolation is plausible but unverified by a test run.

## Concessions

- Variant 3's C-006 and C-007 should be added to the merged review at Medium. I checked `findings.py:24` and line 259: the `rejected`-only action set is real.
- Variant 2 is right that the script does not follow the surface rule. I accept that the test's stub could note "fixture, not a reviewer output" so the next reader does not take it as the contract. That is a Note or a Medium, not a Blocking finding.
- Variant 1's lack of an answer on the surface rule should have been a finding in its own card.

## Shared assumptions

- A-001: QUALIFY. The stub reports are fixtures and need not obey the surface rule, because the surface rule is enforced only by prompt text and reviewer judgment: grep of `src/superclaude/cli/review` finds no surface or `origin` logic (the only hits are unrelated "unchanged" comments in `cluster.py:55` and `findings_v2.py:3`), and `test_review_ledger.py:285,292` already scripts blockers on unchanged `A_S3`. The qualification: the plan should say in one line that the scripted reports are fixtures, so the test does not read as a model of the surface rule.
- A-002: QUALIFY. Grep of `tests` for `document_review_loop_prompts` finds four files: `tests/unit/test_cli_install.py`, `tests/skills/test_review_brief_placement.py`, `tests/skills/test_review_prompt_overrides.py`, `tests/review/test_review_rules_text.py`. The diff analysis said five; my grep shows four, and `test_cli_install.py` only lists the file name in an install-list string (line 155), so it is not a content reader. The plan names the three content readers plus the fold test. The assumption holds in effect, but the plan's list is an enumeration by recollection and Task 3's acceptance command (plan:71) is the real safety net.

## Grade per diff point

- C-001: Medium at most, my preference Note-to-Medium. Evidence: no engine check of the surface; ledger tests at `tests/review/test_review_ledger.py:279-292` use the same shape; plan:89 acceptance depends only on exit codes. Not Blocking, because the plan runs to completion and the test passes.
- C-002: Medium. Plan:41 knowingly leaves a named test red between Tasks 1 and 3, so Task 1's own acceptance cannot be "the file is green". Cheap fix: move the copy into Task 1.
- C-003: Medium. `A_S2` is not in `test_review_cli.py` (verified), and plan:79 sends the implementer there, so the instruction fails as written; the fix is a one-word change. Note would be defensible.
- C-004: Medium. Plan:99 text ("without `--remediate`") collides with the sentence "no `--remediate`" the check would look at; Variant 3 is right. Variant 1's F5 should be merged into it.
- C-005: Medium. The proof covers the test driver; plan:83 and plan:90 should say so.
- C-006: Medium. Verified at `findings.py:24` and 259.
- C-007: Medium. Prompt line 37 is a step list; a new bullet that it does not name can be skipped.
- C-008: Note. Marked [INFERRED]; no test depends on it.
- C-009: Note. Variant 2 itself calls it a limit of the supplied slice.
- X-001: PASS is correct, with all the Medium findings merged and returned to the plan author. No Blocking finding survives checking.
- X-002: Medium. The plan states a red test as expected and then lists it in Task 1 acceptance (plan:41), which will mislead a runner on task boundaries; Note undersells it, though the fix is trivial.
