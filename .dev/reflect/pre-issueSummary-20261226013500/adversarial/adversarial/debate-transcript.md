# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe)
- Convergence achieved: 100%
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2
- Advocates: session model, personas analyzer (Variant 1) and qa (Variant 2); Mode A default
- Shared assumption responses: A-001 answered by both advocates (QUALIFY, QUALIFY); no omission
- Agent failures: none

## Round 1: Advocate Statements

### Advocate: Variant 1 (current model:analyzer)

#### Position Summary

Variant 1 is the stronger card on correctness and coverage: all six of its findings hold on disk, and it reports measured values and what it did not check. Its weak point is grading: its one blocker (F1) is a risk, not a certain failure, so by the debate's own rule it is medium. Variant 2 found one real gap that Variant 1 missed, and that gap is also medium. The merged verdict should hold seven findings and no blocker.

#### Steelman: Variant 2

Variant 2's finding is true on disk and Variant 1 missed it. `.dev/issues/1418/decisions.md:17` says "the pull request text says that nothing in this repository creates such a branch today", and line 18 says "name it in the pull request text as a file outside the issue's list". `source.md:105` makes these decisions bind the plan. Plan line 29 repeats the decisions but drops both pull request statements, and line 30 says only "Follow-ups are written into the pull request text by the session that submits, not by a task." The submit steps in `.dev/issues/1418/launch-prompt.md:23-31` name neither statement and never mention `decisions.md`. So every task can pass while the pull request lacks two required sentences. The fix is one line. Variant 1 claimed to have checked "the coordinator's decisions" and still did not see this.

#### Key Strengths Claimed

- F1 is real. `tests/skills/test_worker_contract.py:3282-3285` matches any `gh pr` in a skill file, and lines 3339-3346 fail on any hit line that is not in the table word for word. Neighbouring lines of the pull request skill read a branch with `gh pr view` (`SKILL.md:346-367`). Plan line 144 requires reading "the PR's head branch", Task 6's test list (plan line 150) does not hold that test, and Tasks 7, 8 and 9 do (lines 171, 196, 216).
- F2 is real. `release.sh:553` and `:560` set the source branch to the staging or release branch, and `:648` prints a `/sc:pr-submit ... --head` command for it. The plan's allowed list (line 72) holds neither name.
- F3 is real. Guide line 417 says the agent "may run `git branch -m` before any push"; plan line 163 says the branch "keeps the name it was created with".
- F4, F5, F6 are real. The worker contract section runs from line 311 to 321. Line 255 of the release procedure is inside a command block (253-256). `readme_template.md:418` still shows `feature/your-feature`.
- Measured confirmations (498 words, 19 bytes) give the merge a basis for the earlier findings being fixed. I did not recount them.

#### Weaknesses in Variant 2

- Its grade contradicts itself: the table says category "Drift", severity "MEDIUM", while the text and the block say blocking (C-002).
- Coverage is thin: one finding, no measured value, and it missed all six of Variant 1's true findings, including the test risk in a file it says it checked ("relevant existing tests").
- Blocking is over-graded. No acceptance check fails. The statements bind the pull request text, which the plan puts outside its tasks on purpose (line 30). `decisions.md:3` says the decisions came as a reply to this same session's question, so the submitting session received them. That it still remembers them at submit time is speculation either way.
- Its citation of `reviewer-briefs/reviewer-2.md:798-818` was not checked by me.

#### Concessions

- F1 is over-graded. Variant 1 itself writes "It happens only if the implementer writes the command". Plan line 144 holds no `gh pr` text, so the check can pass. Also, if it breaks, Task 7's test run catches it before the commit. Medium, not blocking.
- Variant 1 missed the two pull request statements (X-001). That is a coverage gap.
- F2 is "Medium" in the table and `MAJOR` in the block: a label mismatch.
- F3 is the weakest finding; the paragraph's own words limit the ban to a pushed branch, so a careful reader is not misled.

#### Shared assumptions

A-001: QUALIFY - The duty is real and written in no task, no check and no submit step, so Variant 2 is right that it can be lost. But the plan does name `decisions.md` in its Constraints (line 29), and the session that submits is the one that asked for and received the decisions. So loss is possible, not shown. That makes it a real weakness that no acceptance check rests on: medium, with a one-line fix.

#### Per-point positions

| Point | Superior | One-line reason |
|---|---|---|
| S-001 | equal | Presentation only. |
| S-002 | variant-1 | Says what was not checked. |
| S-003 | variant-1 | Six verified findings against one. |
| C-001 | equal | Both blockers are true defects, both over-graded. |
| C-002 | variant-1 | Its mismatch is a label; Variant 2's flips the grade. |
| C-003 | variant-1 | Measured values against a bare statement. |
| X-001 | equal | Each missed the other's main finding. |
| A-001 | equal | Neither checked it; QUALIFY above. |
| U-001 | keep, medium | True risk, conditional, caught by Task 7. |
| U-002 | keep, medium | False warning on release pull requests, run continues. |
| U-003 | keep, minor | Wording tension with guide line 417. |
| U-004 | keep, minor | Wrong line range on a true statement. |
| U-005 | keep, minor | Placement not stated. |
| U-006 | keep, minor | Goal sentence wider than the file list. |
| U-007 | keep, medium | Real gap, no check fails, one-line fix. |
| U-008 | keep (as context, not a finding) | Supports that the earlier findings are fixed. |
| U-009 | drop (fold into U-007) | Variant 2 itself calls it the same finding. |

### Advocate: Variant 2 (current model:qa)

#### Position Summary

Variant 2 found the one defect that is certain to happen if the plan is followed as written: two statements the coordinator requires in the pull request text are assigned to nobody. Variant 1 found more, and its findings are true on disk, but its one blocker depends on a wording choice the implementer may or may not make. The merged verdict should keep the findings of both cards. Variant 2's finding is the stronger candidate for the blocking grade; Variant 1's first finding fits medium better.

#### Steelman: Variant 1

Variant 1 is the more thorough card, and its mechanics check out. The audit in `tests/skills/test_worker_contract.py:3282-3285` matches any line holding `gh pr`, and `:3339-3346` fails for every (file, verb, whole line) not listed in the table. The pull request skill already holds 7 `gh pr view` lines, so an implementer told to read "the PR's head branch" (plan line 144) will very likely copy that style. Task 6's test list (plan line 150) does not run that test; Task 7's does (line 171). Its second finding is also true: `release.sh:553,560` sets the source branch to the staging or release branch and `:648-649` prints a `/sc:pr-submit --head` command for it, so the new warning would fire falsely. Findings 4 and 5 are true (`WORKER-CONTRACT.md` section runs 311 to 321; `release-procedure.md:255` is inside a command block). It also reports measured values and says what it did not check. That is better review practice than Variant 2 shows.

#### Key Strengths Claimed

1. The finding is true on disk and unconditional. `decisions.md:17` says "the pull request text says that nothing in this repository creates such a branch today"; `decisions.md:18` says "name it in the pull request text as a file outside the issue's list". Plan line 29 restates both decisions but drops both pull request clauses. Plan line 30 says only "Follow-ups are written into the pull request text by the session that submits". `source.md:105` makes the decisions binding.
2. No later step catches it. The submit steps in `.dev/issues/1418/launch-prompt.md:23-31` name the issue line and the regression gate, and never mention `decisions.md` or either statement. A search of `launch-prompt.md`, `next-steps.md` and `issue-summary.md` for `auto/upstream` and "outside the issue" found nothing.
3. It matches the blocking rule directly: "a required thing is missing". No acceptance check in any of the nine tasks would notice the omission.
4. The fix is one sentence in the Constraints, so keeping it costs nothing.

#### Weaknesses in Variant 1

1. Finding 1 is over-graded. The card itself says "It happens only if the implementer writes the command". An acceptance check that can pass is not "cannot pass". If it does fail, it fails loudly in Task 7, and adding a table row weakens no assertion. That is medium.
2. It says it checked the plan against "the coordinator's decisions" yet missed the two statements at `decisions.md:17-18`. This is a coverage gap in the very area it claims.
3. Finding 6 concerns a file the issue does not list (the card says so), so it is a note at most. Findings 3 and 6 were not rechecked by me.

#### Concessions

- Variant 2's grade contradicts itself: the table says category "Drift" and severity "MEDIUM", the text and block say blocking. That is a real defect of the card.
- Variant 2 missed Variant 1's findings 1 and 2, both true. For a qa persona, missing the audit-test risk is a clear coverage failure.
- "Addressed in substance" for all 19 rows is asserted with no measured value.
- The coverage-table remark (U-009) is about the review brief, not the plan. It is not a plan defect.
- Speculation: the submitting session is the same session that received the decisions, so it may remember them. If the judges weigh that, medium is defensible for U-007.

#### Shared assumptions

A-001: QUALIFY - The assumption is framed too generously. Even a session that reads the Constraints does not get the two statements, because plan line 29 summarizes the decisions without them. Delivery depends on someone re-opening `decisions.md`, and no task or submit step requires that. So Variant 2's finding does not need "the Constraints are not read"; it holds either way. What stays unproven is whether the session recalls the decisions from its own context.

#### Per-point positions

| Point | Superior | One-line reason |
|---|---|---|
| S-001 | equal | Presentation only; both are readable. |
| S-002 | variant-1 | States what was not checked. |
| S-003 | variant-1 | Six true findings against one; finer grain helps the merge. |
| C-001 | variant-2 | Its blocker is unconditional; Variant 1's depends on implementer wording. |
| C-002 | variant-1 | Variant 2 says MEDIUM and blocking for the same finding. |
| C-003 | variant-1 | Gives measured values (498 words, 19 bytes). |
| X-001 | equal | Each missed the other's finding; the merged set needs both. |
| A-001 | variant-2 | Plan line 29 omits the statements, so reading Constraints does not deliver them. |
| U-001 | keep, medium | True mechanism, but the check can pass; fails loudly and is cheap to repair. |
| U-002 | keep, medium | True (`release.sh:648-649`); a false warning, run continues. |
| U-003 | keep, minor | Wording only; not rechecked. |
| U-004 | keep, minor | True; wrong line range on a true statement. |
| U-005 | keep, minor | True; placement hint. |
| U-006 | keep, minor | Outside the issue's file list; not rechecked. |
| U-007 | keep, blocking | Required statements missing, no check or submit step catches it; medium is the fallback. |
| U-008 | keep | Useful confirmations, not findings. |
| U-009 | drop | About the review brief, not the plan; already part of U-007. |

## Round 2: Rebuttals

### Rebuttal: Variant 1

#### Response to criticisms

1. **Finding 1 over-graded: conceded.** Plan line 144 holds `git branch --show-current` and no `gh pr` text, so the audit test can pass. Task 6's own test list (plan line 150) does not hold that test, so a break shows late, but it shows. Medium. One caution, labelled speculation: plan line 22 says to "stop and report" when a pinned test cannot pass, so an implementer may halt in Task 7 instead of adding the table row. I did not read the test again to settle whether a new row counts as weakening.
2. **Missed the two pull request statements: conceded.** The card's status table says it checked "the coordinator's decisions". `decisions.md:17` and `:18` each hold a pull request clause, and the card names neither. This is a coverage gap in an area the card claims.
3. **Finding 6 is a note at most: no dispute.** The card already grades it Note and says "The issue does not list that file". The fact holds: `readme_template.md:418` reads `git checkout -b feature/your-feature`. Task 1's retired-prefix list (plan line 45) leaves that file out, so nothing rests on it.
4. **Finding 2 label: partly conceded.** The table says "Medium", the block says `MAJOR` with `blocking: false`. The grade (not blocking) is the same in both places; only the label differs. This is a form defect. Variant 2's mismatch is of another kind: its table says "MEDIUM" and its block says `blocking: true`, so the grade itself flips.

#### Updated assessment of Variant 2

Steelman: Variant 2's defence in round 1 improved its one finding. Its strongest point is that the finding does not depend on whether the Constraints are read. I checked this and it is true. Plan line 29 restates decision 3B as "`auto/upstream/...` is listed in as few words as possible" and decision 4A as "the one line of `docs/developer-guide/documentation-index.md` ... is corrected although the issue's file list does not name it". Both pull request clauses are gone. Line 30 covers only "Follow-ups", and these two statements are not follow-ups. The submit steps (`launch-prompt.md:23-31`) leave the pull request body as `"..."` apart from the issue line, and never name `decisions.md`.

Its concessions were honest: the self-contradicting grade, the missed test risk, the unmeasured "addressed in substance", and that the coverage-table remark is about the brief, not the plan. The card stays the thinner one. Its single finding is the more important one.

#### New evidence

- `source.md:105` says the decisions "bind the plan". `decisions.md:3` adds that none "waives an acceptance item", so they are requirements on top of the issue, not advice.
- Precedent in the same source: the earlier review graded a duty "given to no task and no later step" as Medium (`source.md:99-101`, finding F8). That case had a backstop: step 2 of the submit steps runs the test and lint commands anyway (`launch-prompt.md:26`). The two pull request statements have no such backstop. The precedent therefore does not carry over.
- The plan shows the repair pattern itself: line 31 names an owner for each check outside the tasks. One more sentence of that kind fixes this finding.

#### Final answer on Variant 2's finding F1 (U-007)

**Blocking.** I change my round 1 position. Reason: a rule is lost. The source makes the decisions binding, two decisions each hold an explicit pull request clause, and the plan's summary carries each decision but drops exactly that clause. No task, acceptance check or submit step restores it. My round 1 ground for medium was that the submitting session received the decisions itself (`decisions.md:3`). That is speculation about recall, and a plan's grade should not rest on it.

#### Final per-point positions

| Point | Superior or keep/drop and grade | Changed since round 1? | Reason |
|---|---|---|---|
| S-001 | equal | No | Presentation only. |
| S-002 | variant-1 | No | States what was not checked. |
| S-003 | variant-1 | No | Six true findings against one. |
| C-001 | variant-2 | Yes (was equal) | Its blocker survives the rule; Variant 1's does not. |
| C-002 | variant-1 | No | Label differs; Variant 2's grade flips. |
| C-003 | variant-1 | No | Measured values (498 words, 19 bytes). |
| X-001 | variant-2 | Yes (was equal) | Variant 1 missed the one blocker in an area it claimed. |
| A-001 | variant-2 | Yes (was equal) | Plan line 29 omits the clauses, so reading it does not deliver them. |
| U-001 | keep, medium | No | Conditional; fails loudly in Task 7. |
| U-002 | keep, medium | No | False warning on release pull requests; run continues. |
| U-003 | keep, minor | No | Wording only. |
| U-004 | keep, minor | No | Wrong line range on a true statement. |
| U-005 | keep, minor | No | Placement not stated. |
| U-006 | keep, minor | No | File outside the issue's list. |
| U-007 | keep, blocking | Yes (was medium) | A binding rule is lost; no backstop. |
| U-008 | keep as context | No | Confirms the earlier findings are fixed. |
| U-009 | drop | No | About the brief; part of U-007. |

### Rebuttal: Variant 2

#### Response to criticisms

1. **Grade contradicts itself: conceded.** The table row says category "Drift" and severity "MEDIUM"; the same cell opens "Blocking (Missing)" and the block says `blocking: true`. This is a real defect of the card. It does not change whether the finding is true. The merge must set the grade from the evidence, not from either label.
2. **Thin coverage: conceded.** One finding, no measured value, and all six of Variant 1's true findings missed. The card says it checked "relevant existing tests" but names no test file, so that claim is unsupported. Missing the audit-test risk is a failure for a qa persona.
3. **Over-graded: partly conceded, grade kept.** Conceded: no acceptance check fails, and none of the eight acceptance items (`source.md:77-84`) names pull request text. Not conceded: plan line 30 puts only "Follow-ups" outside the tasks, and these two statements are not follow-ups. The point about `decisions.md:3` (the same session received the decisions) is speculation about recall; Variant 1's advocate withdrew it in round 2.
4. **Citation of the review brief: conceded.** I read `reviewer-briefs/reviewer-2.md:798-818`. It is the brief's coverage table, labelled `role: spec` in the block, which is wrong. It supports only the side remark that no coverage row exists for `source.md:105`. That remark is about the brief, not the plan. I did not check whether the plan holds its own coverage table.

#### Updated assessment of Variant 1

Steelman: Variant 1 remains the better card. Six findings true on disk, measured values, a stated "not checked" list, and honest concessions in round 2 (finding 1 to medium, the missed decisions clauses, the label mismatch). Its advocate re-read plan line 29 and confirmed my round 1 point instead of defending its own blocker. Remaining weakness: its only blocker did not survive, so on its own it would have produced a wrong PASS-side or wrong-reason FAIL.

#### New evidence

- **The plan treats pull request text duties as its own to pass on.** `decisions.md:11` says "follow-ups go into the pull request text"; plan line 30 carries it and names the owner ("the session that submits"). `decisions.md:17` and `:18` hold two more pull request duties; plan line 29 carries each decision and drops exactly those clauses. So the plan passed on one of three duties of the same kind.
- **The summary reads as complete.** Plan line 29 opens "Decisions already taken by the coordinator (recorded in `.dev/issues/1418/decisions.md`)" and lists them. Nothing tells a reader to open the file, and `launch-prompt.md:27,31` gives the pull request body as `"..."` plus the issue line only.
- **Test of the round 2 "blocking" position.** Against it: the statements are not a deliverable named by an acceptance item; the rule still exists on disk one hop away (line 29 names the path); the harm is two missing informational sentences; the coordinator who required them may notice their absence in the pull request (speculation). For it: `source.md:105` says the decisions "bind the plan", so the task itself names them; the plan only had to pass the duty on, and even that is absent; a session following the plan and the submit steps to the letter produces a pull request that breaks a binding decision. The earlier Medium precedent (`source.md:101`) differs: lint and tests had a later step (`launch-prompt.md:26`).

#### Final answer on F1 (U-007)

**Blocking, on the ground "a rule is lost", not "deliverable missing".** I concede the pull request statement is a duty of the submit step, not a plan deliverable. But the plan is the only carrier between `decisions.md` and that step, it carried the sibling duty, and it dropped these two. If the judges read "lost" as "exists nowhere", medium is the honest fallback; I do not hold that reading because nothing directs anyone to the file.

#### Final per-point positions

| Point | Superior or keep/drop and grade | Changed since round 1? | Reason |
|---|---|---|---|
| S-001 | equal | No | Presentation only. |
| S-002 | variant-1 | No | States what was not checked. |
| S-003 | variant-1 | No | Six true findings against one. |
| C-001 | variant-2 | No | Its blocker survives; Variant 1's was conceded. |
| C-002 | variant-1 | No | Variant 2's labels flip the grade. |
| C-003 | variant-1 | No | Measured values; Variant 2's test claim unsupported. |
| X-001 | variant-2 | Yes (was equal) | Variant 1's blocker fell; the missed item is the blocker. |
| A-001 | variant-2 | No | Line 29 omits the clauses; reading it does not deliver them. |
| U-001 | keep, medium | No | Conditional; fails loudly in Task 7. |
| U-002 | keep, medium | No | False warning; run continues. |
| U-003 | keep, minor | No | Wording only. |
| U-004 | keep, minor | No | Wrong line range on a true statement. |
| U-005 | keep, minor | No | Placement not stated. |
| U-006 | keep, minor | No | File outside the issue's list. |
| U-007 | keep, blocking | No (ground narrowed to "rule lost") | Binding clauses dropped by the only carrier; medium is the fallback. |
| U-008 | keep as context | No | Confirmations, not findings. |
| U-009 | drop | No | About the brief; folded into U-007. |

## Round 2.5: Invariant Probe

See `invariant-probe.md` (table) and `debate/invariant-probe-raw.md` (full evidence). 10 findings: 5 UNADDRESSED at MEDIUM (warnings, not blocking), 2 UNADDRESSED at LOW, 3 ADDRESSED at LOW, 0 HIGH.

Round 3 skipped: depth=standard.

## Scoring Matrix

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|------------|-------|--------|------------|------------------|
| S-001 | L1 | equal | 95% | Both advocates in both rounds: presentation only. |
| S-002 | L1 | Variant 1 | 95% | Both advocates: Variant 1 states what was not checked. |
| S-003 | L2 | Variant 1 | 95% | Six findings true on disk against one; conceded by Variant 2's advocate (round 2, point 2). |
| C-001 | L2 | Variant 2 | 88% | Variant 1's advocate conceded its blocker to medium (round 2, point 1) and moved to Variant 2's blocker; Variant 2's advocate holds it on the ground "a rule is lost", with medium named as the fallback. |
| C-002 | L1 | Variant 1 | 97% | Variant 1's mismatch is a label; Variant 2's flips the grade; conceded by Variant 2's advocate (round 2, point 1). |
| C-003 | L2 | Variant 1 | 95% | Measured values (498 words, 19 bytes) against an unsupported "relevant existing tests"; conceded (round 2, point 2). |
| X-001 | L2 | Variant 2 | 88% | Each card missed the other's main finding; Variant 1's blocker fell to medium and the item it missed is the blocker. |
| A-001 | L3 | Variant 2 | 85% | Plan line 29 omits the two clauses, so reading the Constraints does not deliver them (checked by both advocates). The fault-finder adds that nothing verifies delivery even after the correction (INV-007). |

### Unique contributions (merge decisions, outside the convergence count)

| Point | Decision | Agreed grade | Evidence Summary |
|-------|----------|--------------|------------------|
| U-001 | keep | medium | True mechanism (`tests/skills/test_worker_contract.py` 3282-3285, 3339-3346), but conditional on the implementer's wording; fails loudly in Task 7. Regraded from blocking by concession of Variant 1's advocate. |
| U-002 | keep | medium | `release.sh` 553-561 and 648-649 open pull requests from the staging or release branch; a false warning, the run continues. |
| U-003 | keep | minor | Wording tension with guide line 417; the paragraph's own words limit the ban to a pushed branch. |
| U-004 | keep | minor | Wrong line range (316 for 321) on a true statement. |
| U-005 | keep | minor | Placement of the sentence not stated. |
| U-006 | keep | minor | File outside the issue's list. |
| U-007 | keep | blocking | `decisions.md` 17 and 18 bind the plan (`source.md` 105); plan line 29 carries both decisions and drops both pull request clauses; no task, check or submit step restores them. Ground: a rule is lost. |
| U-008 | keep as context | not a finding | Confirms the earlier blocking findings are fixed. |
| U-009 | drop | none | About the review brief, not the plan; conceded by Variant 2's advocate (round 2, point 4). |

## Convergence Assessment
- Points resolved: 8 of 8 (S 3, C 3, X 1, A 1)
- Alignment: 100%
- Threshold: 80%
- Taxonomy coverage: L1 3 points (S-001, S-002, C-002), L2 4 points (S-003, C-001, C-003, X-001), L3 1 point (A-001); all levels covered, no forced round
- Invariant gate: 0 HIGH-severity UNADDRESSED items; 5 MEDIUM warnings (INV-001, INV-002, INV-003, INV-005, INV-007)
- Status: CONVERGED
- Unresolved points: none
- Open note for the reader: both advocates named medium as the fallback grade of U-007 if "a rule is lost" is read as "the rule exists nowhere"; both rejected that reading, because nothing directs anyone to the decisions file.
