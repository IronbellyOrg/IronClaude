# Round 1 statement: advocate for Variant 1

Short names used below. "Plan" is `TASK-WF-plan01SafeSkillR-20261225-061906.md`, "source" is `source.md` (both in the package folder). "Blocking" means the finding must be fixed before the plan passes. Nothing was run; every claim about behaviour comes from reading code.

## Position summary

Variant 1 is the stronger card on correctness: it alone found that a test the plan calls failing-first already passes on today's code, and it alone examined the steps that replace an installed skill. Variant 2 has the better blocking flag on the missing "merge before commit" rule, and it found a delivery-evidence gap that Variant 1 missed (which I rate Medium, not blocking).

## Steelman of Variant 2

The strongest case for Variant 2: a review done before any code is written must first prove that every demand of the source is somewhere in the plan, because a builder working task by task will never do what no task or constraint says. Variant 2 walked the source and the coverage table and found imperative sentences that the plan drops: merge the development branch before each commit (source line 123), write the changelog as the last commit (line 124), paste the failing lines into the pull request (line 120), and close the issue with three pieces of evidence (line 125). Under the rule "a step required by the source is absent in substance", such gaps block, and each costs one line to fix.

What it gets right: the flag on the merge and changelog rules, the fact that no line assigns the publishing of evidence, and a clear verdict at the top.

## Strengths claimed

1. **The main finding holds when traced in the code.** A dangling link is a link that points at nothing.
   - On today's code `exists()` is false for it, so both guards are skipped (`src/superclaude/cli/install_skill.py:40` and `:47`).
   - The copy at `:53` then tries to create a folder where the link sits and raises "File exists: <path>". Lines `:59-60` turn that into an ordinary failure result that includes the path.
   - pytest names each test's temporary folder from the first 30 characters of the test name (`.venv/lib/python3.11/site-packages/_pytest/tmpdir.py:321-325`). For `test_dangling_skill_link_is_refused` that is `test_dangling_skill_link_is_re`, which contains "link".
   - The install-all path reaches the same result, because `src/superclaude/cli/install_skills.py:102` is also false for a dangling link.
   - So all four cases (with and without `--force`, one skill and all skills) satisfy "a failure that contains link, link unchanged, nothing created" (plan line 44) before any fix. Task 1 requires the saved log to show failing-first cases failing (plan line 53), and source line 100 defines failing-first the same way. That acceptance check cannot be met as written.
   - The proposed repair (assert the phrase "is a link or a file, not a folder") still satisfies the source's "says link" (source line 110).
2. **It examined the replace steps.** Plan lines 89-90 give two instructions when Ctrl-C interrupts the swap and the put-back also fails ("raised again" against "return a failure"), and line 90 says nothing about a failed delete of the temporary folder after a good swap.
3. **It traced what the new tests do on unfixed code** (card line 13). That is what finds a test that passes too early; matching source rows to tasks cannot.
4. **Its flags are proportionate:** one blocking finding tied to a named acceptance check, the rest non-blocking with a stated consequence.

## Weaknesses identified in Variant 2

1. **It missed the test that cannot fail.** Its audit says "All twelve required tests are specified, including both installer entry points for dangling links" (card line 10). That checks that the tests are listed, not that they can fail, and the example it praises is the broken one.
2. **It did not examine the replace steps.** It has no finding on plan lines 84-91, which is the part where a user's installed skill can be lost.
3. **Its third finding is partly aimed at the wrong file.** "The coverage matrix omits the required pre-start check" is about the review's own working table, not the plan. The plan-side gap behind it is real but very small (see U-007).
4. **Its second finding is over-graded.** The three pieces of closing evidence are produced by named files with acceptance checks: the failing lines (plan line 53), the passing run (line 117) and the by-hand results (lines 69 and 98). `.gitignore:90-92` keeps those logs from being ignored. Only the posting is unassigned, and posting happens after the plan ends.

## Concessions

1. **The merge and changelog finding should be blocking.** Variant 1 marked it non-blocking; Variant 2 is right. Source lines 123-124 are direct orders, the plan says nothing about either, and the plan already carries other commit-time rules (lines 25-26), so "commits are not the plan's job" does not hold. In Variant 1's favour only: the reason source line 123 gives names two files this plan does not edit. The changelog is still shared by every deliverable (source line 146).
2. **Variant 1 missed** the publishing of evidence (U-006) and the check of issue 1787 (the separate task that owns a fallback path in the same file).
3. **Variant 1's second finding is overstated.** The command-line `..` test passes too early only when the temporary home lies outside the folder that `..` resolves to (the parent of the target). If the target sits directly under pytest's temporary folder, `..` is that folder, the home is inside it, and the test fails as it should. The requirement to fix the layout and put files in the home first is still right.
4. **Only one of the two tests named in the first finding passes today.** The live-link test does fail on today's code, because the delete at `install_skill.py:48` raises on a link outside any `try`. Its "link" check is weak after the fix, but Task 1's log will show it failing.
5. **Presentation:** no verdict line, and a status table plus a note about a blocked message that do not belong on a review card.

## Per-point positions

| Point | Better variant or verdict | Reason |
|---|---|---|
| S-001 (verdict line) | Variant 2 | A stated verdict with its reason is easier to act on than one that must be worked out from the findings. |
| S-002 (off-format content) | Variant 2 | The status table and blocked-message note in Variant 1 add nothing to the review. |
| C-001 (replace steps) | Variant 1 | It read the failure paths and found two unstated behaviours at plan lines 89-90; Variant 2 has no finding on them. |
| C-002 (coverage method) | Variant 1 | Checking what the tests do on unfixed code found the one broken acceptance check. Variant 2's row-by-row source check is a useful second method that found two omissions. |
| C-003 (delivery rules) | Variant 2 | It covered all four delivery rules (source lines 120-125); Variant 1 covered two. |
| X-001 (merge rule blocking?) | Variant 2 | The source orders the step and the plan has nothing in its place, which meets the "Missing" test. |
| X-002 (tests adequate?) | Variant 1 | The dangling-link test passes on today's code, shown by the code and pytest trace under "Strengths claimed", item 1. |
| U-001 (the "link" check cannot fail) | Real, blocking | Task 1's acceptance check (plan line 53) cannot be met by the assertion the plan prescribes (plan line 44). |
| U-002 (target folder placement) | Real, Medium | Plan line 34 puts the target "under `tmp_path`" without saying inside the home, and never says to put files in the home, so a bad layout passes early. The builder can choose a good layout and the saved log exposes a bad one. |
| U-003 (interrupt plus failed put-back) | Real, Medium | Plan lines 89-90 conflict on raise against report. The keep-the-old-copy rule at line 90 still protects the data, and no acceptance test rests on the choice. |
| U-004 (failed delete after a good swap) | Real, Medium | An unguarded delete would report a crash for an installed skill; `update` calls the step with no guard (`main.py:413`). Today's delete at `install_skill.py:48` is unguarded too, so this is not a new kind of crash. |
| U-005 (by-hand commands set only `HOME`) | Real, Note | The default target is `~/.claude/skills` (`main.py:479`), expanded from `HOME`, and the source's own commands (lines 94-95) do the same. Only the plan's wording at line 20 disagrees with its own commands. |
| U-006 (evidence publication) | Real, Medium, not blocking | The evidence itself is delivered by named logs; only pasting it into the pull request and at issue close is unassigned. One handoff line fixes it. |
| U-007 (no check of issue 1787) | Real, Note | Source line 129 asks for the check, but plan line 23 already protects that issue's lines and source line 152 says this work is correct either way. |

## Shared assumption A-001

**QUALIFY.** A delivery rule must be written in the plan when it governs how the plan's own output gets committed (merge first, changelog last). The builder command `/sc:implement` commits only when asked with `--commit-tasks` (`~/.claude/skills/sc-implement-protocol/SKILL.md:18`), so someone else usually commits and may work from the plan alone, and the plan already states such rules (lines 25-26). For acts that happen after the plan ends (pasting into the pull request, closing the issue), the plan only has to produce the inputs, which it does. Not naming the publishing step there is a handoff gap (Medium), not a missing deliverable.
