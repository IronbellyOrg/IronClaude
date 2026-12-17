# Round 1 statement: advocate for Variant 3 (reviewer 3, refactorer, opus)

Plan = `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/TASK-WF-implementIssue10-20261202-081159.md`. Prompt = `src/superclaude/rules/prompts/document_review_loop_prompts.md`. Command = `src/superclaude/commands/spec-panel.md`.

## Position summary

Variant 3 should stand as the merge base for findings: verdict PASS, with Medium and Note grades only. It is the only card that read the Task 1 and Task 2 text against the prompt file it edits, so it found the four defects in the prompt wording (F1, F2, F3, F4) that the other two cards never reached. It also records the tier-file isolation gap (F9), which nobody else raised. Variant 2's FAIL does not hold up. Its one Blocking finding names no wrong outcome an implementer would build, and Variant 2 did not trace the script against the ledger. Variant 1 is sound but covers Task 4 and Task 5 only. Variant 3 has real weaknesses, listed below. The main one is that it said Task 4's scripted reports were realistic, and I now think that was too generous.

## Steelman of Variant 1

Variant 1 traced the Task 4 script through the real ledger code and gives the chain: exit 10, revision moves L1 to `resolved_check`, round 2 clears it and opens L2 (exit 10), then round 3 hits the cap (exit 11, `review: 3 of 3`) (variant-1-original.md:7). I did not re-run that trace myself, so I rely on the card and on Variant 3's separate trace. Variant 1's best point is F1 (plan:81-83). The "no fourth review" proof only shows that the test's own driver obeys the exit codes. It does not show that a model coordinator stops, so "no fourth review starts" claims more than the test can show. That is a real limit on what the test proves. It also found the `A_S2` source error (F3), and it checked the Task 5 `--t2-engine` clause. Its Medium on the red test (F2) is a reasonable choice, because plan:41 knowingly leaves a task not green on its own.

## Steelman of Variant 2

Variant 2 asks the strongest question of the three. Plan:86 scripts round 2 as a new blocker on `A_S3` after only `A_S1` was rewritten, and round 3 as a new blocker on `A_S2` that neither revision touched. The loop contract, Review Loop bullet 5 (command:262), says the review surface is the changed hunks plus prior blockers. It also says "a finding outside the surface is never blocking" and "an `origin=unchanged` finding is a minor note unless it quotes the changed line that depends on it". By that text, a real reviewer could not legitimately produce those two blockers. The test then claims, in Task 4's own wording, to run the loop the Review Loop describes, and its subject is the very surface rule that Tasks 1 to 3 copy into the prompt. A test that fixes in place a scenario the contract forbids teaches the wrong picture, which is a fair complaint. Variant 2 also applied the taxonomy honestly (one Drift) and showed its adherence count.

## Strengths claimed (with evidence)

1. F1: Task 2's brief sentence drops bullet 6's routing. The command says `declined <id>` with a reason is "the `rejected` line of that block" (command:263). Task 2 says only "give the reason it was declined as `declined <id>`" (plan:52). `ACTIONS = ("applied", "rejected")` (findings.py:24) means a reviser that writes `"action": "declined"` gets refused. Only Variant 3 saw this. The plan's Fix map bullet (plan:53) does mention the rejected line, which softens the risk. The brief sentence is still the part the reviser reads first.
2. F3: the prompt line 37 reads "Follow the re-review core below in order (roles, Step 1, review number, self-check)" (prompt:37), and Task 1 inserts a fifth bullet before the self-check (plan:34). The step list is not updated, so the new rule sits outside the named list.
3. F4: in the brief, `{{N}}` is "the prior report's review number plus 1" (prompt:48). The held-count extension uses `<N>` for a count (plan:34). Putting both in one brief line gives N two meanings. I label this [INFERRED], as the card does, because the plan does not say the brief must restate the extension.
4. F2 (Task 5 check): the workflow sentence is "defaults for every other flag, no `--remediate`" (SKILL.md:91), and it later says the quick-depth call "also passes `--depth quick`". A plain "does not contain `--remediate`" check would fail on the sentence's own wording. The plan's check text (plan:99) says "without `--remediate`" and does not say how to test for it.
5. F9 (tier-file isolation) and F6 (Fix map stays one line): both are real test-isolation and pin risks that no other card named.
6. Checked pin facts: the prompt files that read the shared prompt are `test_review_rules_text.py`, `test_review_brief_placement.py` and `test_review_prompt_overrides.py` (Grep, tests/). Variant 3's opening claim that Tasks 1 and 2 keep every pin matches this set, and the quoted-line pattern `- <label>: "([^"]+)"` (test_review_prompt_overrides.py:69-72).

## Weaknesses identified

1. In Variant 3, "Traced the script against the real commands: works; no objection to the report realism" is a gap. It never tested the plan's script against the surface rule that its own Task 1 copies. Variant 2 saw this and Variant 3 did not. I concede the point (see C-001).
2. Variant 3 grades four findings Medium. F3 and F4 are probably Note (see below), and F4 is marked [INFERRED]. Four Mediums with two of them soft is somewhat generous.
3. F7 proposes merging Tasks 1 to 3 as the fix. That is a larger change than needed. The plan already tags the red test as expected (plan:41), so the cheaper fix is a note, not a merge.
4. F8 and F10 are thin. F8's complaint (the new test checks phrase presence, not section placement) is a design opinion. The plan does ask for new text "inside the RE-REVIEW prompt section only" (plan:39), but the planned test (plan:67) only checks phrases.
5. Variant 1 and Variant 2 caught the Task 4 problems that matter most to the final deliverable (a test file). Variant 3's strongest findings are about prose in Task 1 and Task 2, which are smaller edits.

## Concessions

- C-001: Variant 2 is right that plan:86 has the stub reports ignore the surface rule. I should have raised it.
- C-003: Variant 1 and Variant 3 are both right that `A_S2` is not defined in `test_review_cli.py` (that file defines only `A_S1` and `A_S3`, test_review_cli.py:15-16). `A_S2` is at test_review_ledger.py:18. See C-003 for the grade.
- C-005: Variant 1's F1 is a fair scope point and Variant 3 did not raise it.
- Variant 2's FAIL verdict is wrong, but its finding is a real one at a lower grade.

## Shared assumptions

**A-001: QUALIFY.** The stub reports are test inputs, and the ledger commands do not enforce the surface rule, so the test would pass (the ledger only reads findings-v1 lines). But the plan presents the coordinator as doing "what the Review Loop says" (plan:81), and a reader of the test sees the scripted blockers on unchanged text. The assumption is safe for the engine, and the plan should say in one sentence that the stubs are fixtures, or have each revision touch the next anchor's hunk.

**A-002: QUALIFY.** diff-analysis.md:50 says a Grep found five files. My Grep for `document_review_loop_prompts` in `tests/` finds four files with 9 occurrences: `test_review_rules_text.py`, `test_review_brief_placement.py`, `test_review_prompt_overrides.py` and `tests/unit/test_cli_install.py`. The last one only lists the file name inside an install-listing string (test_cli_install.py:155), so a text edit cannot break it. So the three content readers are all named in the plan (plan:40, plan:71). The assumption holds. The count in the analysis is wrong. `test_spec_panel_diffgate_fold.py` does not name the file (no hit), so the plan's run of it (plan:71) is a harmless extra.

## Grade per diff point

| ID | Grade | Reason (evidence checked) |
|---|---|---|
| C-001 | Medium | Not Blocking. Plan:86 scripts blockers on `A_S3` and `A_S2` that sit outside the changed hunks (seeded.md:39, 43, 47), against command:262. But nothing a Task 4 implementer builds is wrong: the script produces exits 10, 10, 11 and every acceptance criterion (plan:89-92) holds. The stubs are the reviewer's outputs, and the plan scopes fidelity to the coordinator (plan:81). One sentence fixes it. |
| C-002 | Note | Plan:41 states the red test openly and Task 3 repairs it (plan:71). The order is intentional, and the acceptance text is explicit. |
| C-003 | Note | `A_S2` is only at test_review_ledger.py:18, and `A_S1` and `A_S3` are at test_review_cli.py:15-16. Plan:79 reads as if `from test_review_cli.py` covers `run`, `report` and `finding`, and it does not clearly cover the anchors. The anchor texts exist in seeded.md:39, 43, 47, so an executor finds them in one Grep. |
| C-004 | Medium | The "without `--remediate`" check at plan:99 is ambiguous against SKILL.md:91 (the text says "no `--remediate`" and later "still without `--remediate`" at line 93). A naive absence test fails. Variant 1's `--t2-engine` point is correct but smaller (Note on its own). |
| C-005 | Note | Variant 1's point is correct about scope, and the title of plan:77 and the criterion at plan:90 only claim a list count. A wording fix, not a defect. |
| C-006 | Medium | Command:263 puts `declined <id>` on the `rejected` line, findings.py:24 accepts only applied and rejected, and plan:52 drops the routing in the brief. Plan:53 repairs it in the Fix map paragraph, which lowers the risk, so it stays Medium and not higher. |
| C-007 | Note | Prompt:37 does not list the new bullet, but the new brief sentence restates the surface (plan:35), so the rule reaches the reviewer anyway. I graded this Medium in my card. The brief's restatement lowers it. |
| C-008 | Note | [INFERRED]. It depends on the brief restating the `<N>` extension, which plan:35 does not require. |
| C-009 | Note | Variant 2 itself says the gap is in the supplied slice. |
| X-001 | PASS | No finding in any card describes a wrong outcome that an implementer would build. Variant 2's one Blocking finding is Medium at most (see C-001). |
| X-002 | Note | Plan:41 states the red test; Variant 1's Medium overgrades it. |
