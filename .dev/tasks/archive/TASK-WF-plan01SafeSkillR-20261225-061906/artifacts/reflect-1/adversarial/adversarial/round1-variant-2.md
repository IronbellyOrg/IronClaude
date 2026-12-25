# Round 1 statement: advocate for Variant 2 (persona qa)

Nothing was run. All points below come from reading the plan, the source, both cards, the diff analysis and the code. "Plan" means `TASK-WF-plan01SafeSkillR-20261225-061906.md`; "source" means `source.md`.

## Position summary

Variant 2 has the better reading of the source's delivery rules: merging the development branch before each commit is a required step that the plan drops completely, so it is blocking. It does not have the better card overall: it missed a real blocking test defect that Variant 1 found, and it did not examine the replace steps at all.

## Steelman of Variant 1

The strongest case for Variant 1: a plan review should ask "if the executor follows this text, will the fix be right and will its checks prove it?". Variant 1 answered that by reading the code and working out what the new tests do on unfixed code. That is how it found a check that cannot fail where it must: pytest names a temporary folder after the first 30 characters of the test name, `test_dangling_skill_link_is_re` holds "link", and the error text on today's code holds the path. On its delivery-rule finding, the best case (my reconstruction, since the card gives no reason for the non-blocking flag) is that commit order is the job of whoever submits the work, and that no code, test or acceptance check changes if the line is added, so it is a real gap but not a blocker.

The test finding holds up:

- pytest cuts the name at 30 characters (`.venv/lib/python3.11/site-packages/_pytest/tmpdir.py:321-324`).
- On today's code a dangling link gives `exists()` false, so nothing is removed (`install_skill.py:47-48`), and `copytree` fails inside the `try` and returns the error with the path in it (`install_skill.py:52-60`). The link is not followed. The "all skills" route reaches the same result because `install_skills.py:102` also sees `exists()` false, and the failed entry makes the run return `False`.
- The plan asks the test only for a failure containing "link", an unchanged link and nothing at the target (plan line 44), and then demands that failing-first cases fail (plan line 53). This test passes before the fix, so that acceptance check cannot be met as written.

## Strengths claimed

1. **The merge and changelog order is correctly marked blocking.** The source requires "Merge `origin/integration` (the development branch) before each commit" (source line 123) and the changelog "as the last commit, after taking in the newest development branch" (line 124). The plan has no word of either merge: its constraints are lines 19-26 and its changelog task is lines 122-132. The blocking rule's "Missing" test names a step "required by the source" that is "absent in substance", which is this case. Task 5 being the last task does not order a merge before it.
2. **The plan does set commit-time rules, so the omission is not a deliberate boundary.** Plan line 25 orders the full test run "once, before the commit" and line 26 says "`.dev/tasks/` is staged with the change". The plan also copies the source's neighbouring safety rules (source lines 118, 119, 121 into plan lines 20, 21, 19). It carries some rules about the commit and drops the two that protect shared files. The source gives the reason for the merge: other open issues touch `tests/unit/test_cli_install.py` and `main.py` (line 123).
3. **It checked the whole coverage table against the source**, not only the rows the text matcher left unmatched, and found that the source's "check it before starting" note about issue 1787 (source line 129) has no row. A search of `artifacts/inferred-requirements.md` for `source.md:127` to `:129` returns nothing, so the claim is true.
4. **It states a clear verdict and keeps to the card format**, so a reader or a merge step does not have to infer the outcome.

## Weaknesses identified in Variant 1

1. **Its delivery-rule finding (F5) is graded too low.** The card says "No constraint or task says either", which is exactly the "absent" condition of the blocking rule, and then marks it non-blocking without giving a reason.
2. **It has no verdict line** and carries a status table and a note about a blocked message inside the card (Variant 1 card, lines 19-24). Presentation only.
3. **The by-hand command finding (F6) has no consequence.** The mismatch with plan line 20 is real, but `install-skill` reads no `CLAUDE_CONFIG_DIR` (`main.py:487-511`; a search of `src/superclaude/cli` shows that variable only in other modules), its default target follows `HOME`, and the source's own command at line 95 has the same form. Note at most, which the card's "MINOR" already implies.
4. **The cleanup finding (F4) leaves out a fact that lowers it.** The pattern the plan tells the executor to copy removes its temporary folder with `shutil.rmtree(tmp, ignore_errors=True)` (`install_codegraph.py:357`). The plan cites lines 310 and 350 of that file, not 357, so the gap is real, but an executor who follows the pattern will not hit it.

## Concessions

1. **Variant 2 missed the dangling-link test defect.** Its line "All twelve required tests are specified" counted the tests and did not ask whether each assertion can fail. This is the most serious defect either card found, and it is blocking.
2. **Variant 2 did not examine the replace steps** (copy, swap, put-back, interrupt, cleanup). Variant 1 raised two real gaps there.
3. **I lower Variant 2's pull-request and closing-evidence finding (its F2) from blocking to Medium.** The evidence the source asks for is captured: the failing log (plan line 53), both by-hand logs (lines 69 and 98) and the passing log (line 117). What is missing is only the instruction to paste it into the pull request and the issue, and no plan task opens a pull request or closes an issue. The substance is present, which is not so for the merge step.
4. **Variant 2's issue 1787 finding (its F3) is weaker than its "MAJOR" label.** The outcome of that check is already in the plan (line 23: lines 91-95 stay), the source says the work is correct whether issue 1787 lands before or after (line 152), and triage recorded the overlap (`.dev/issues/1766/gate-facts.md:51`).

One correction to the diff analysis: its point X-002 says the "link" assertion of the linked-skill test also cannot fail. The assertion text proves nothing, but that test as a whole does fail on today's code, because `rmtree` on a link raises outside the `try` (`install_skill.py:47-48`; the `try` starts at line 52). Only the dangling-link test passes before the fix. Variant 1's finding line says exactly that.

## Per-point positions

| Point | Better variant or verdict | Reason |
|---|---|---|
| S-001 overall verdict | Variant 2 | It says FAIL and why. Its stated reasons miss the test defect, so the verdict is right on incomplete grounds. |
| S-002 off-format content | Variant 2 | The card holds only the audit and the findings. This changes nothing about the plan. |
| C-001 replace steps | Variant 1 | It read the state handling and found two unstated cases; Variant 2 did not look. Both cases are Medium, not blocking. |
| C-002 coverage method | Variant 1 overall | Checking what the tests do on unfixed code found the one hard defect. Variant 2's full pass over the source rows is better at finding omissions, and both kinds of check are needed. |
| C-003 delivery-process rules | Variant 2 | It raised all of the dropped rules (source lines 120, 123, 124, 125), not only the merge and changelog order. The paste and closing part is Medium (concession 3). |
| X-001 merge rule blocking or not | Variant 2 | A source-required step is wholly absent, which meets the "Missing" test. The fix is one constraint line. |
| X-002 are the twelve tests adequate | Variant 1 | The dangling-link test passes before the fix. The linked-skill test still fails before the fix for another reason (see the correction above). |
| U-001 "link" assertion cannot fail | Real, **blocking** (Decision) | Correcting it changes an acceptance check: plan line 53 demands a failure that line 44's assertion cannot produce. Assert the refusal sentence "is a link or a file, not a folder". |
| U-002 target folder not stated to be inside the compared home | Real, **Medium** | Plan line 34 puts the target under `tmp_path` but compares only the home. A bad layout can let the `..` command-line case pass early, but the demand for failures at plan line 53 would expose that at run time. |
| U-003 interrupt plus failed put-back | Real, **Medium** | Plan line 89 says raise the interrupt again, line 90 says return a failure naming the old copy. Line 90 still says keep the folder whenever the put-back failed, so the text does not order data loss. Adding "never delete the folder while it holds the only old copy" is worthwhile. |
| U-004 cleanup fails after a good swap | Real, **Medium** | Plan line 90 does not say what happens. The referenced pattern ignores cleanup errors (`install_codegraph.py:357`), which limits the risk. |
| U-005 by-hand runs set only `HOME` | Real, **Note** | Contradicts plan line 20 in form. No effect: `install-skill` reads no `CLAUDE_CONFIG_DIR` and the default target follows `HOME`. |
| U-006 no pull-request or closing step | Real, **Medium** | All the evidence is captured (plan lines 53, 69, 98, 117); only its destination is unnamed. I withdraw Variant 2's blocking flag. |
| U-007 no coverage row for the issue 1787 pre-check | Real, **Note** | The row is missing from the coverage table, but the result of the check is already carried by plan line 23 and source line 152. |

## Shared assumption A-001

**QUALIFY.** A source rule about how the work is delivered must be in the plan when whoever executes or submits the work needs it at that moment and nothing in the plan's own steps would make them do it. That covers the merge before each commit and the changelog order: the executor can commit (only when a person passes `--commit-tasks`, `~/.claude/skills/sc-implement-protocol/refs/commit-step.md:117`), the plan already sets other commit-time rules (lines 25-26), and nothing else in the plan leads to a merge. It does not require the plan to carry a task for publishing evidence that the plan already captures. So the merge rule stays blocking and the pull-request paste is Medium. A judge who holds that all commit-time rules belong to the submitter would rate both Medium; I think plan lines 25-26 count against that reading.
