# Round 1 statement: advocate for Variant 2 (qa / haiku)

Paths used below: PLAN = /home/coder/workspaces/worktrees/IronClaude/issue-1003/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/TASK-WF-implementIssue10-20261202-081159.md ; SP = /home/coder/workspaces/worktrees/IronClaude/issue-1003/src/superclaude/commands/spec-panel.md

## Position summary

Variant 2 raised the only finding that tests the plan against the review loop's own contract (SP:262, bullet 5): a finding outside the surface (changed hunks plus prior blockers) is never blocking. PLAN:86 scripts round 2 as a new blocker on `A_S3` after only `A_S1` was rewritten, and round 3 as a new blocker on `A_S2` that "neither revision touched". Read against SP:262 those reports are not what a conforming reviewer emits. That observation is true and real. The reviewer's grade is too high, though. I checked `src/superclaude/cli/review/` for any surface or origin enforcement and found none (grep for origin/surface/changed hits only unrelated comments). The scripts exit 10/10/11 on any ledger content, so the test's pass or fail does not depend on the surface rule. My honest grade for C-001 is Medium, not Blocking, and the FAIL verdict (X-001) does not survive that. I argue for keeping the finding in the merge as a Medium and not for the FAIL.

## Steelman of Variant 1

Strongest form: the plan is a test-only plus prompt-text change, and what matters is whether the test can pass and prove what it claims. Variant 1 did the expensive thing, which was to trace the scripted loop against the real ledger code (round 1 REVISE exit 10, round 2 clears L1 and opens L2 exit 10, round 3 at n == cap ESCALATE exit 11) and found it works. It also found three real, checkable issues: F1 (PLAN:81-83 and PLAN:90 "no fourth review starts" only proves the test driver obeys exit codes, not a model coordinator; PLAN:83 says "a small coordinator function ... and nothing else", so the plan itself concedes the scope), F2 (PLAN:41 red test between Tasks 1 and 3) and F3 (the `A_S2` source file). It graded honestly (Medium/Note) and attached 0.82 confidence. What it gets right: a PASS with Medium findings is the correct shape for a plan whose scripts run. Where it is weaker than my variant: it never asks whether the scripted content is realistic against SP:262, and it treats "the exit codes hold" as the whole question.

## Steelman of Variant 3

Strongest form: Variant 3 read the prompt file and the command file side by side and found four defects the others did not, each with a citation I can check. F1: PLAN:52 tells the reviser to give `declined <id>`, while SP:263 says that goes on "the `rejected` line of that block"; `parse_fixmap` accepts only applied and rejected (findings.py:24 per the card), so a reviser following the plan literally may write an invalid action. F3: PLAN:34 adds a new re-review core bullet but the line that tells the reviewer to follow the core "in order" is not updated (prompt:37). F2: the Task 5 absence check fails when written naively because the workflow sentence literally contains "no `--remediate`". F9: tier-file lookup is not isolated in Task 4. It also found that Task 1 and Task 2 keep every pin as long as the brief stays one quoted line. This is the most careful reading of the plan against production text. It graded modestly and gave a PASS with four Medium items. What it gets right is that defects that make an implementer write wrong prompt text are more consequential than a fixture-realism worry. I concede that it is the strongest variant on yield.

## Strengths claimed (Variant 2)

1. It is the only card that checks the scripted inputs against the loop's rule text. The evidence is real: SP:262 says "a finding outside the surface is never blocking", and PLAN:86 scripts new blockers on text no revision touched (the plan says so itself: "text neither revision touched").
2. It is self-aware about grading: the card says "Blocking (Decision), labelled MEDIUM severity by the reviewer". It flagged that the grade is a decision for the merge, not an assertion.
3. F2 is honestly scoped as a limit of the supplied coverage slice, not as proof of omission.
4. The adherence line (5 units, 4 adherent, 1 Drift, 0 Regression) gives the merge a taxonomy class, which the other two cards omit (S-001).
5. Its finding names a design choice the plan could cheaply resolve: have the stub reports carry `origin=unchanged` minor findings, or have round 2 and 3 blockers be prior-blocker carry-overs, or add a one-line note that the stubs are fixtures. That is a small plan edit.

## Weaknesses identified

In my own variant:
- W1: The finding is over-graded. SP:262 constrains what a model reviewer emits. `cli/review/` has no surface check, so the plan's test passes and proves its stated claim (a counted three-round loop with exit codes 10, 10, 11) without any realistic report. PLAN:83 says the coordinator does what the Review Loop says "and nothing else", and the ledger is the object under test. A fixture does not have to obey a reviewer prompt rule.
- W2: Verdict FAIL on one Medium-equivalent finding conflicts with both other cards and with the facts. A FAIL here would send the plan back for a defect that cannot make the test fail.
- W3: Narrow yield. Two findings, the second a Note about the supplied slice. It missed all the prompt-text defects Variant 3 found and the test-scope point of Variant 1.
- W4: It was the haiku card with the highest stated confidence (0.93) on the thinnest verification; no trace of the real ledger is shown, unlike Variant 1.
- W5: It cites reviewer-briefs/reviewer-2.md:45-49 for F2, a file I did not need to open, so I can only say the Note is plausible, not confirmed.

In Variant 1: it does not question the realism of PLAN:86. Its F5 (confirm no `--t2-engine`) is real but milder than Variant 3's F2, which names the exact failure mode.
In Variant 3: it states the absence of Blocking findings as if exhaustive, but it explicitly traced Task 4 "works"; it did not test the scripted reports against SP:262 even though it cited SP:263 from the same bullet group. F1 and F4 may overlap with how the merge reads Task 2. F4 is marked [INFERRED]; the merge should keep that label.

## Concessions

- C1: The Blocking grade is not supportable. I concede X-001: the correct verdict is PASS with Mediums.
- C2: Variant 3's F1, F2, F3 are better findings than mine by effect on the implementer; I concede U-001 is High.
- C3: Variant 1's F1 (proof scope) is a valid Medium and my F1 should merge with it as the "what the test proves" family: both are about the gap between the fixture loop and a real coordinator.
- C4: Variant 1's and Variant 3's trace that the exit codes hold stands.

## Shared assumptions

- A-001 (stub reports are fixtures and need not obey the review-surface rule): QUALIFY. They need not obey it for the test to pass: I found no surface or origin enforcement in `src/superclaude/cli/review/` (grep for origin|surface|changed returns only unrelated comments). But the plan's own wording (PLAN:81 "does what the Review Loop says a coordinator does") invites the reader to treat the scripted rounds as a model of a real loop, so the plan should say they are fixtures, or use carried-over blockers in rounds 2 and 3. A one-sentence plan note resolves it. Not a Blocking defect.
- A-002 (the named pins are the complete set of tests that read the prompt file): QUALIFY. A grep of `document_review_loop_prompts` under tests/ finds four files: tests/unit/test_cli_install.py, tests/skills/test_review_brief_placement.py, tests/skills/test_review_prompt_overrides.py and tests/review/test_review_rules_text.py. The plan names the last three. The fourth, test_cli_install.py:155, only lists the file name in an installed-file listing inside a string and does not read its content, so it is not a content reader and the plan does not need to name it. The fold test (tests/skills/test_spec_panel_diffgate_fold.py) does not match that name, so I could not confirm that it reads the prompt file; the plan's "16 cases" claim is unchecked by me. So the assumption is mostly right, but "complete" is not proven for files that reach the prompt by another route (a path join built without the literal stem).

## Grade per diff point

| Point | My grade | Reason with evidence |
|---|---|---|
| C-001 | Medium | True observation (PLAN:86 vs SP:262) but no enforcement in `cli/review/`, so the test passes and counts correctly. Fix is a one-line plan note or carried-over blockers. Not Blocking. |
| C-002 | Note | PLAN:41 states the expected red outright, so no implementer is surprised; Task 3 acceptance at PLAN:71 names the fix. Variant 3's merge proposal is a nicety. |
| C-003 | Note | Both cards agree on the fact (A_S2 at tests/review/test_review_ledger.py:18). It is a one-word fix in PLAN:79; an implementer finds it in seconds. Lean Note, not Medium. |
| C-004 | Medium | PLAN:99 plus the workflow sentence at SKILL.md:91 (per Variant 3) make the naive absence check fail; Variant 3 names a concrete failure mode. I did not re-read SKILL.md:91 myself, so I take that citation from the card. |
| C-005 | Medium | PLAN:83 says "nothing else" and PLAN:90 claims "no fourth review starts"; the claim scope is wider than what the driver proves. Same family as C-001. |
| C-006 | Medium | PLAN:52 vs SP:263 ("the `rejected` line of that block") confirmed by me by reading both lines; the plan drops the placement note. |
| C-007 | Medium | Verified from PLAN:34 that a new bullet is added; I did not read prompt:37, so I rely on the card, but the failure (a reviewer skips the new rule) is plausible and the fix is trivial. |
| C-008 | Note | Marked [INFERRED]; PLAN:34 defines N as a count of findings in this review, so the second meaning is contrived. Lower than Variant 3's own Medium. |
| C-009 | Note | My own finding: a limit of the supplied slice, not a plan defect. |
| X-001 | PASS (Medium findings) | Variant 2's FAIL rests on one finding that I now grade Medium. |
| X-002 | Note | Intentional, stated at PLAN:41, closed by PLAN:71. |
