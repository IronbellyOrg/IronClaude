# Round 2 rebuttal by advocate 1 (variant 1, reviewer card with verdict FAIL, analyzer lens)

- Variant defended: 1 (reviewer t5a-1, persona analyzer, FAIL)
- Opposing variant: 2 (reviewer t5b-1, persona qa, PASS)
- Round: 2 (rebuttals, sequential; advocate 1 goes first)
- Live files re-read in this round (read-only):
  - plan lines 14-41 and 118-153 of `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md`
  - `source.md` lines 36-65 in the same folder
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1301/src/superclaude/core/ISSUE-FULL.md` lines 258-313
  - `/home/coder/workspaces/worktrees/IronClaude/issue-1301/src/superclaude/core/ISSUE-STANDARD.md` lines 56-75 and the heading and bold-line lists of ISSUE-BACKLOG.md, ISSUE-HANDOFF.md and the four create templates
  - the reader `/home/coder/workspaces/worktrees/IronClaude/issue-1301/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py` lines 74-89 and 156-181
- Not run: no checker, no test, no behaviour of `/sc:implement` was executed or read. Every "would fail" below is a reading, not an observed run.

<!-- sections appended below: 1 criticisms and answers, 2 variant 2 reassessed, 3 new evidence, 4 agreements and disputes, 5 merged verdict -->

## 1. Criticisms of variant 1 from round 1, with my answers

### 1.1 Calibrator remark A: bold full-line labels after Pick-up note could also be counted

Verified, and it is real. The reader's `_classify` (`issue_criteria.py:173-181`) returns `("heading", level, norm)` for a `#` line and `("bold", 0, norm)` for a whole-line bold label (`_BOLD_LINE`, line 76, which allows a trailing colon). Task 1 (plan line 34) tells the implementer to classify every visible line with `_classify`, and the same classification loop already treats bold labels as section starts for the criteria rule (`source.md:48`, rule L2: "heading or bold-label names"). It never says to keep only kind `heading` for the closing-set rule.

Live whole-line bold labels that sit after where Priority will go:
- `ISSUE-STANDARD.md:66`: `**Forbidden, and stop and ask the owner when:**` (inside `## Pick-up note` at line 58). This is the label the calibrator quoted.
- `ISSUE-FULL.md:284`: `**Forbidden (a "do not" list for any agent):**` (inside `## Pick-up note` at line 265).
- Not counted: `**Re-check first** (read-only; ...)` (STANDARD line 62) and `**Not verified ...**` (STANDARD line 74) have trailing text, so `_BOLD_LINE` does not match. The other bold lines in FULL's Pick-up note (lines 280, 282) also carry trailing text.
- Create templates, ISSUE-BACKLOG.md and ISSUE-HANDOFF.md: only `##` headings, no whole-line bold labels after Priority (checked by listing every heading and bold line).

What this does to my case:
- It strengthens the central point. The plan's closing-set sentence has two unconstrained over-count paths (level-3 headings and whole-line bold labels), and the spec sentence it came from (`source.md:48`, "non-wrapper level-2 headings") closes both with one word.
- It corrects my own round 1 blast-radius claim (C-007, K4). I said only FULL is affected and that listing Task 7 was an overreach. Under the bold reading STANDARD is affected too, because of line 66. Variant 1's card said "only FULL is affected" because it looked for level-3 headings only. The card's statement is incomplete, and I withdraw my K4 concession: Task 7 is a legitimate mention, just not for the reason the card gave.
- Honest limit: the plan says "headings", and a whole-line bold label is not a heading by name. A careful implementer would keep kind `heading` and drop the bold lines. So the bold path is a smaller risk than the `###` path. The `###` headings are headings by any reading; bold labels are an ambiguity.

### 1.2 Calibrator remark B: plan line 21 points to source section 3, which holds the level-2 limit. Does the blocking grade still hold?

Verified: plan line 21 opens "Layout contract (section 3 of `./source.md`)", and `source.md:48` (inside section 3) says "non-wrapper level-2 headings". Task 1 (plan line 34) also says "following section 4 of `./source.md`", and section 4 refers back to section 3's contract. So an implementer who reads the cited section gets the limit.

My answer, in three parts:
1. The "cannot pass" headline of the card is overstated. A correct implementation can pass, and the plan hands it the source that says how. I concede this; it is the same point advocate 2 made as weakness 1 and I conceded as K1. The failure is also loud, not silent: the FULL T-real case would go red at Task 8 and the implementer would then look for the cause.
2. The pointer only helps the author of the checker (Task 1). It does not help whoever judges Task 7 or Task 8 against their own acceptance lines. Plan line 123 says `Pick-up note` is "the only non-wrapper heading after Priority" and line 136 repeats it for FULL. Those two sentences are false for FULL as written in plain English (six `###` headings at ISSUE-FULL.md lines 267, 271, 278, 293, 297, 301) and, under the bold reading, for STANDARD (one bold label at line 66). The plan says `/sc:implement` runs per-task compliance QA against the acceptance text. I did not read that protocol in this round, so this mechanism is an inference: a literal QA pass on line 136 would mark a correct FULL edit as failing and send it to retry. That is the strongest remaining reason to block.
3. The coverage matrix row INF-014 (`coverage-matrix.json:277-288`) shows the qualifier was lost in restatement without any signal. Plan line 21 is a restatement presented as the contract, in four places (plan 21, 34, 123, 136), not one slip.

Grade, stated plainly: the blocking grade holds only in a narrow form. It applies to the wording of the checker instruction and the two acceptance lines (plan 21, 34, 123, 136), because they are the text that executors and reviewers apply, and a one-word edit repairs all four. It does not hold as "the plan cannot be executed". My confidence that a rubric asking "can a correct implementation satisfy the written check" would call it blocking is about 60 to 65 percent. If the merged rubric reserves blocking for "no correct implementation can pass", the right grade is Medium, with a must-fix-before-`/sc:implement` note. I would not argue past that.

### 1.3 Other criticisms and answers

| # | Criticism (source) | Answer |
|---|---|---|
| a | The "cannot pass" opening needs a condition (advocate 2, weakness 1) | Concede the headline. The body of the card states the condition ("an implementer who counts every heading level"). Kept: the condition is likely, not exotic, because `_classify` returns every level and the plan never filters. |
| b | The commit finding overstates the link to push and staging (advocate 2, weakness 2) | Concede. A local commit does not contradict "push nothing". I also found a small slip in the card: it says "the next bullet says the coordinator stages", but staging is in plan line 20, before the commit sentence at line 26, not the next bullet. The finding itself stands: plan line 26 adds "committed" and `source.md:97` has no commit instruction. Weight: Note. The card's MAJOR label for it was too high. |
| c | Task 7 / Standard is not a demonstrated failing case (advocate 2, weakness 3; my K4) | Partly reversed. Not demonstrated by `###` headings, but demonstrated by the bold label at STANDARD line 66 under a classify-everything reading (see 1.1). The card did not give that reason. |
| d | Variant 1 does not replace the coverage-record audit (advocate 2, weakness 4) | Concede. Variant 1 never opened the matrix. Its four omissions are true and I do not contest them (C-004, U-007). |
| e | Label mismatch "Medium" versus MAJOR (S-004; my K3) | Concede. Cosmetic, but the card's own two labels disagree. |
| f | Counts and "all levels fails FULL" are reading, not a run (A-005, K5) | Concede. Nobody ran the checker. The failure follows from the reader returning every level (`issue_criteria.py:173-177`) plus the plan not filtering. |
| g | The card did not recount the other seven templates (advocate 2, C-007 at 83 percent) | I recounted this round: create templates, BACKLOG and HANDOFF have no `###` and no whole-line bold labels after their Priority or closing heading position; STANDARD has one bold label; FULL has six `###` and one bold label. So the card was right about `###`, wrong by omission on bold. |
| h | The spec is itself uneven: `source.md:89` omits the level (my K2) | Still true. It means the spec's prose section (tiers guide) also carries "only the route's closing headings follow" with no level, and Task 9 copies it (plan line 146). That is prose, not a check, so Note level. |

## 2. Variant 2 reassessed

What I now credit variant 2 with:
- Its one finding is true on all four items (source lines 28, 52, 66, 93 each have a plan line that carries them: plan 22-23, 34, 61, 159). Advocate 2 and I agree on this.
- Advocate 2 conceded the verdict to variant 1 in round 1. The remaining disagreement between the two advocates is therefore about weights and wording, not about the verdict.
- Its item on `source.md:52` (use the reader to identify headings and criteria sections) is more important than variant 2 itself made it. That sentence is the mechanism that returns both heading and bold kinds. The matrix had no row for it, so nobody asked what `_classify` returns for non-heading lines. Variant 2 spotted the missing row but not the consequence.

What I still hold against variant 2:
- Its blanket claim "the plan already includes the missing obligations" is true for its four items and false for the closing-set rule (plan 21, 34, 123, 136 against `source.md:48`).
- It says it checked "template edits" and "preserved content", yet it cites no heading-structure evidence. The two templates that actually contain the risky lines (STANDARD line 66, FULL lines 267-301 and 284) are not mentioned.
- Its correction is stated without a file, line or wording.
- Variant 2's PASS cannot be kept, but its finding should be kept as a Note (see section 5).

## 3. New evidence this round

1. Bold whole-line labels after the Pick-up note heading exist in exactly two core templates: `ISSUE-STANDARD.md:66` and `ISSUE-FULL.md:284` (details in 1.1). The six create templates, BACKLOG and HANDOFF have none. So the affected set is two files, FULL (level-3 headings and a bold label) and STANDARD (bold label only), not one.
2. Plan line 34 asks the implementer to use the reader's `_classify` for every visible line, and the criteria-source rule (L2) legitimately counts bold labels. The closing-set rule (L4) is the one place where the same loop must be told to ignore bold lines and deeper headings, and the plan does not say so. This is the concrete mechanism behind the lost qualifier.
3. Plan 21 does point to section 3, so the card's "unpassable" wording should be softened (1.2). That is a correction of the card, not of the finding.
4. Card slip: variant 1 said the staging sentence is "the next bullet" after the commit sentence. It is plan line 20, before it. Trivial, but it is another reason F2 is a Note.
5. Spec limit: `source.md:89` and plan line 146 (Task 9 prose) repeat "only the route's closing headings follow" with no level. It is prose, not a gate, so I do not raise it above Note.
6. Not verified: `/sc:implement` per-task QA behaviour; any checker run; whether a future implementer would keep kind `heading` only (likely for a careful one).

## 4. Agreement and dispute by point

### 4.1 Points where I now agree with variant 2 (or with advocate 2's position)

| Point | Where I agree | Reason |
|---|---|---|
| S-001 | Neither card is better | Identity metadata proves nothing about the plan. |
| S-002 | Neither | Finding count gives no advantage. |
| S-004 | Variant 2 | Its labels are consistent; variant 1's second finding says "Medium" in the text and MAJOR in the block. Cosmetic. |
| C-004 | Variant 2 | Its four omissions are true. |
| C-003 / X-003 | Variant 1 is right on the fact, but I agree with advocate 2 that the weight is a Note and that the "contradicts push nothing" reasoning is imprecise | Plan 26 adds "committed"; `source.md:97` does not; a local commit does not conflict with no push. |
| U-007 | Variant 2 | Audit of the matrix, verified. |
| U-008 | Variant 2 | Discloses the failed first path and that no test ran. |
| U-009 | Variant 2 | Source-to-plan pairing makes the claim checkable. |
| X-004 | Variant 2 locally, variant 1 overall | Variant 2's sentence is true for its four items; it cannot show that no other obligation changed. |
| A-001 | Neither | Scope is stated in both documents; I did not diff excluded files against the base. |
| A-002 | Neither | Nobody compared the snapshot to the requirements file. |
| A-003 | Neither (accept as held at read time) | Citations match this round's reads. |
| A-004 | Neither (accept) | Counts are predictions with a stop rule. |
| A-008 | Neither (accept) | The reader helpers exist and the fallback is kept. |
| A-009 | Reject (both advocates) | Four omissions do not exhaust the matrix problem: sparse parsing, 20 unmapped rows, INF-014 false match. |
| C-007 | I now agree with the doubt advocate 2 gave (83 percent) | The card's FULL-only claim is incomplete: STANDARD is also at risk through its bold label. |
| U-006 | Equal, Note | The Task 4 edge row does not name its opening criteria heading; low risk. |

### 4.2 Points still disputed or where my final position differs

| Point | My final position | Evidence |
|---|---|---|
| S-003 | Variant 1 | Blocking status rests on the false acceptance lines, but see grade in 5. |
| S-005, S-006, S-007 | Variant 1 | Quoted citations, cited positive checks and specific categories make the findings repeatable. Advocate 2 agrees. |
| C-001 | Variant 1, 80 percent for the FAIL verdict, about 60-65 percent that the finding is blocking rather than Medium | Plan 21, 34, 123, 136 against `source.md:48`; ISSUE-FULL.md 265-301; STANDARD:66. |
| C-002 / X-002 / U-001 | Variant 1, 90 percent | No "level-2" anywhere in the plan; six `###` headings after `## Pick-up note`. Not disputed by advocate 2. |
| C-005 | Variant 1 | Cited, repeatable checks versus an uncited list. |
| C-006 | Variant 1 on fix specificity; the Task 7 mention is now supported by the bold label | Card named lines and wording; its reason for Task 7 was incomplete. |
| X-001 | Variant 1 for FAIL with the softened headline | See 1.2. |
| U-002 | Variant 1, revised | Blast radius is FULL (`###` and bold) plus STANDARD (bold); the Task 9 "all 28 passed" knock-on is a reading, not a run. |
| A-005 | Variant 1 with a qualifier | The reader returns the level and the kind, so the information exists; the plan never tells the implementer to use it for L4. |
| A-006 | Variant 1 | An acceptance line that a literal reviewer would mark failing on a correct file meets the shared threshold, with the QA mechanism flagged as unverified. Advocate 2 qualifies this at 94 percent for variant 1, so the dispute is small. |
| A-007 | Variant 1, low weight | Variant 1 cites old lines; I spot-checked them in round 1. Advocate 2 did not re-read all. |
| A-010 | Variant 1 (both advocates reject the rule) | Matching a phrase does not prove a rule is carried. |
| C-003 weight | Note, not MAJOR | See 1.3 b. |

## 5. What a merged verdict should take from each card

From variant 1:
- Finding F1 (lost "level-2" limit), reworded: "The plan restates rule L4 without the level and kind limits. Plan lines 21, 34, 123 and 136 say headings after `## Priority` are the closing set, but `ISSUE-FULL.md` has six `###` headings (267, 271, 278, 293, 297, 301) and one whole-line bold label (284), and `ISSUE-STANDARD.md` has one whole-line bold label (66), after the point where Priority will sit. Source rule L4 (`source.md:48`) counts only non-wrapper level-2 headings." Fix: add "level-2 (`## `), not `###`, not bold labels" at plan 21 and 34, and the same words in the acceptance lines 123 and 136.
- Keep the quote-backed citations, the file-and-line positive check list and the specific category tags.
- Finding F2 (added "committed"), as a Note.

From variant 2:
- Its single finding as a Note: the matrix lacks rows for source lines 28, 52, 66 and 93, and the plan carries each.
- Add to it the reason it matters: the missing row at `source.md:52` is the one that hid the lost qualifier, and INF-014 shows a false "matched" by containment (0.7273).
- Its disclosure of the first absent path and that no test ran.
- Drop its PASS verdict and its blanket "plan already includes the missing obligations".

Severity for the merged card:

| Finding | Grade | Reason |
|---|---|---|
| Lost level and kind limit in plan 21, 34, 123, 136 (F1 reworded) | Blocking, narrow, about 60-65 percent confidence; Medium if the rubric requires "no correct implementation can pass" | A literal reading of the plan's acceptance lines is false for FULL and (via the bold label) STANDARD; the repair is one phrase in four places; the implementer is pointed to the right source section, so failure is recoverable and loud. |
| Added "committed red" (plan 26 against `source.md:97`) | Note | No acceptance check changes; no conflict with push nothing. |
| Matrix lacks rows for source 28, 52, 66, 93 | Note | The plan carries each; evidence-only. |
| Matrix degraded flag and 20 unmapped rows; INF-014 false match | Note | Neither card raised it; both advocates agree. |
| Task 4 edge row `full_style_nested_criteria` has no opening criteria heading | Note | Low risk; the reader's rules make `## Acceptance Criteria` the natural choice. |
| Tiers prose (`source.md:89`, plan 146) omits the level | Note | Prose, not a gate. |
| Card label slips (Medium versus MAJOR; "next bullet") | Note | Cosmetic. |

Not verified: no run of any checker or test; `/sc:implement` per-task QA behaviour not read; the snapshot was not compared with the requirements file; the 28 and 5 red-run counts remain predictions.
