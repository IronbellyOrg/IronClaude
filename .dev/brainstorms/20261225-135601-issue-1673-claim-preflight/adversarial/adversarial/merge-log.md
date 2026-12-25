# Merge log

- Merged text: `/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/adversarial/merged-output.md`
- Base: `variant-2-sonnet-refactorer.md` (V2). Plan: `refactor-plan.md`. Also read: `variant-1-opus-architect.md` (V1), `variant-3-haiku-qa.md` (V3), `point-tally.md`. Not used: `consensus-summary.md`.
- Section numbers below are those of the merged text. "T" is the claim moment. A "hold" is the answer "needs a look".

## Changes applied

| Change | Where applied in the merged text | Status | Note |
|---|---|---|---|
| R1 | Section 1 (Claim moment); 2.5 first bullet; D2 tests; risk table row on the late claim comment | applied | The base's definition (creation time of the first claim comment) was removed. The comment's creation time now appears only as the fallback and as the rejected option. |
| R2 | 2.4 (merged rule, edit-date rule, answer order steps 3 and 6); D5 tests | applied | The base sentence "A pull request merged before the claim moment that meets rule 1 or 2 gives close as fixed" was removed. Written as "merged at or before T", following R1's rule that a fact dated exactly at T counts as known. |
| R3 | 2.4 (open definition, same repository, list of refusals on a branch name alone); section 6 result list; D5 test | applied | Branch rule itself kept unchanged from the base. |
| R4 | 2.2 second bullet and first rejected option; 2.4 answer order steps 5 and 6; 2.5 bullets | applied | Removed from the base: "the case cannot be rebuilt" for edited issue text, the term "not rebuildable", and the rejected option "scoring rebuild gaps as unknown" (R4 now gives "unknown" for other lost facts). |
| R5 | Section 3 (six questions and the bullets under them) | applied | The base's six questions were removed. "Lost later" and "cannot tell" are kept as reasons under "neither". |
| R6 | Section 6 (pass line 5 and "Rules for line 5"); 2.3 consequence; D6 tests; section 9 decision 1 | applied | See conflict 1 (what a hold is) and conflict 4 (which holds are exempt). |
| R7 | Section 6 (fourth clarification, result list); D2 accept | applied | The base's time rule (collector seconds for the issue plus one timed read of the current open pull requests) was removed and is kept only as a rejected option in a shorter form. |
| R8 | 2.7 (two rounds); section 4 (`collect.py`, `cases.jsonl`, `prs.jsonl`); D3 (round 1); D7 (round 2) | applied | "runs it once" became "once per round". The round 1 list also names the blockers, because R7 lists them among the reads a live check needs. See conflict 5 for where the claim list is stored. |
| R9 | D4 (Early stop); section 5 (Early stop bullet); section 6 line 1; risk table | applied | The meaning of "too rare" and "not measurable" is taken from point-tally A-003. |
| R10 | 2.6 (the draw); section 4 (last paragraph on cases); D2 tests; D4 accept | applied | The base's "The 60 are all scoreable wasted starts plus good starts" was removed. The 30-claim check of the presumed-good filter is kept from point-tally C-008, because the plan's R10 is shorter than the agreed rule. |
| R11 | Section 6 (fifth clarification); D2 (shuffle test); D5 (reordering test); D6 (reordering test) | applied | The shuffle test sits in D2, because the draw code is in `collect.py`, which D2 builds. The plan named D5 and D6 only. |
| R12 | D6 tests; D1 accept (one passing and one failing case set per pass line) | applied | The quarter line is tested at 10 against 11 holds of 40 and of 43 good starts (43 shows the rounding down). |
| R13 | 2.5 (first paragraph and bullets); D2 tests and accept; D3 (trial); risk table (two rows); section 6 result list | applied | The base's force-push rule ("no trusted file list") was removed in favour of "lost only when no commit dated at or before T remains". |
| R14 | 2.2 (path cleaning); 2.4 (open intervals); D2 tests | applied | |
| R15 | 2.1 (bullets 3 and 4, first rejected option); section 6 result list; D5 test | applied | Side B answers "unknown" on a failed blocker read, from point-tally "Agreed outside the 29 points" and V1 deliverable 4. |
| R16 | Section 5 (Plan changes, Collector, Full freeze); D2 accept; D7 accept; D8 accept | applied | Made-up examples inside `plan.md` or a test file are covered by that file's hash; only examples kept in a file of their own are listed separately. Consequence written out: a collector that changes after round 1 means round 1 is run again. |
| R17 | Section 5 (No early run); D5 accept; risk table | applied | Consequence written out: the session that writes D5 does not do D7, because D7 handles `raw/`. |
| R18 | 2.6 (first paragraph, first bullet, first rejected option); section 3 ("undecided"); D1 accept; section 9 decision 4 | applied | The base's "replace that reader with the person" was removed. Models named: Claude Haiku, GPT 6 Luna, Muse Ember, a small Flash model. |
| R19 | 2.2 (third and fourth bullets); 2.4 answer order step 6; section 6 result list; D5 test | applied | The base reason text "file check not run: no file named" became "files not compared" with its reason. See conflict 6. |
| R20 | Section 6 (catch definition, result list); D6 test | applied | |
| R21 | Section 6 (third clarification, result list); section 3 question 1; D6 test; section 9 decision 6 | applied | |
| R22 | Section 7 opening paragraph; each deliverable heading | applied | Hours are 3 + 8 + 3 + 6 + 4 + 4 + 2 + 2 = 32. The base's "about 22 in all" was removed. The draw moved to D4. The hour figures are the merge's own estimates. |
| R23 | "Tests first" of D1, D3, D4, D7, D8 | applied | Named checks: plan hash check, count check, label completeness check, raw hash check, manifest check. No "Tests first: none" remains. |
| R24 | Section 8 table | applied | Likelihood and impact columns added, sorted by likelihood and then impact. The ratings are the merge's own judgement. |

Also done from the plan outside R1 to R24: deliverables recut to D1 to D8; new section 9 with the six open decisions; none of the "Changes NOT being made" was applied.

## Conflicts found and how each was settled

1. What a hold is. The plan's Metadata says a hold is "needs a look". `point-tally.md` says a hold is "needs a look" or "unknown". The plan wins: a hold is "needs a look" only, and "unknown" on a good start is a refusal (pass line 3). This matches point-tally X-001.
2. Reader that fails the trial. Point-tally C-014 and the base say the person takes the reader's place. R18 says another small model takes it. The plan wins; the old rule is listed as rejected in 2.6.
3. Edited issue text. The base drops the case; R4 and point-tally keep it. The plan wins.
4. Which holds are exempt in pass line 5. R6 exempts a hold "only when the answer would be claim without the lost fact". R4 defines a lost file list as one with no commit dated at or before T remaining. R13 separately speaks of lists that are "unreadable". The merged text exempts only the lost list of R4, so a hold caused by an unreadable list counts. This is the narrower reading and the harder one for side B. The team lead should confirm it or widen it.
5. Collection rounds and files. The base has a single collection and writes the 60 cases into `cases.jsonl` at collection time. R8 and R10 need a claim list after round 1 and a draw after labelling, and R9 hashes "the claim list". To avoid a new file, `cases.jsonl` holds one line per first claim after round 1, and the draw marks the lines of the scored set. Round 2 adds the file lists to `prs.jsonl`.
6. No path to compare. R19 says an unreadable file list adds no hold when the issue names no path. The merged text applies the same to an issue that names only paths under `.dev/`, because R19 lists that as a reason for "files not compared" and point-tally X-005 treats the two alike.
7. Base rejected option "scoring rebuild gaps as unknown" against R4 ("any other lost fact gives unknown"). The plan wins; the rejected option was removed.
8. Base section 2.3 and the risk table say the file check and a late commit change no pass number. With R6 a hold can now count against side B. Both places now say a hold can only make PASS harder and never earns a catch (point-tally X-006).
9. Point-tally C-010 calls the hold line "a fourth pass line". The plan (R6) and the merge brief make it line 5. Line 5 is used.
10. Deliverable order. The base's D6 (scorer) needs only D1 and runs beside D2. The plan's cut starts D6 only after D4 passes the early stop. The plan wins.

Points written by the merge that no input states word for word (kept small, listed so they can be struck):

- D3 runs the trial on unmerged pull requests before round 1, so that a collector fix lands before the round 1 hash (follows from R16).
- Round 2 also reads which pull requests were open at T for each drawn case, since the file lists cannot be read without it.
- D4's label completeness check gates the draw (needed for R23).
- Risk table row "Too few wasted starts are found" (summarises R9), and row "GitHub no longer returns the commits of pull requests closed without a merge" (from R13 and point-tally A-001).
- Section 9: the one line per answer and each recommendation. The plan lists the six decisions without answers.
- Rejected options added so that each new decision keeps the base's shape: 2.2 (leaving out edited issues), 2.4 (dated link in addition to the branch name), 2.5 (comment time alone; proof of past branch head), 2.6 (drawing only from presumed-good claims; drawing at collection time), 2.7 (single round), section 3 (waste before delivery), section 5 (settings file), section 6 (every hold as a refusal; timing on saved data alone). Each is a position the plan or point-tally records as rejected.

## Result of the checks (merge brief rule 10)

- "comment's creation time": found in section 1 and D2 only as the fallback for T and as the trusted time of an edited comment, and in 2.5 as the rejected option. No text still defines T as the comment's creation time.
- "one collection": not found. "single round" appears once, as the rejected option in 2.7.
- "replace": found once, in 2.5, in the explanation of a force push. The rule "replace that reader with the person" is gone.
- "22": not found in the text (one hit inside a provenance comment, "R22"). The stated total is 32 and equals the sum of the eight estimates.
- "unknown" on edited issues: 2.2 says edited issue text never gives "unknown" and never a stop; D5 has a test for it. Other uses of "unknown" agree with each other: issue or timeline unreadable, other lost fact, failed blocker read on side B, and "unknown" on a good start as a refusal. Section 2.8 was corrected during this check so that a lost or unreadable file list gives "needs a look", not "unknown".
- Pass rule: the five lines in section 6 match the merge brief; catch, refused good start and hold are defined once in section 6 and used the same way in sections 1, 2.3, 7 and 9.
- Internal references: sections 2.1 to 2.8, 3, 5, 6 and 9, and D1 to D8, all exist. Section 9's "about 12 hours" equals D5 to D8 (4 + 4 + 2 + 2).
- Provenance: every second-level and third-level heading is followed by one source comment. Every change R1 to R24 appears in a source comment and in the table above.
- Writing: no em dash, no en dash, no pipe character inside a table cell, no leftover placeholder. Models named: Claude Haiku, GPT 6 Luna, Muse Ember, a small Flash model. GLM 5.4 is named once, as forbidden.
- "In plain words": 10 lines, with the three labelled lines.
- Not checked: the GitHub assumptions the base marks as assumptions, the line range in `refs/claim.md`, and the facts about pull request 1663. They were carried over from V1 and V2 as written.

## Line count

The merged text had 380 lines after the merge and has 381 after the fixes below.

## Fixes after the merge (made by the orchestrator, 2026-12-25)

An independent checker re-tested the merged text (invariant-recheck.md). All 27 earlier findings were handled; it raised 10 new ones. Each got the rule the checker proposed, as a small edit in the merged text:

| Finding | Where the fix is |
|---|---|
| NEW-001 (two answers for an unreadable list) | 2.5: only a pull request's commit or file list gives "needs a look"; any other unreadable list gives "unknown"; D2 and D5 tests |
| NEW-002 (time line built from reads a live check does not make) | Section 6 time clarification; 2.5; D2 and D7 accept: the two live calls are timed separately |
| NEW-003 (plain mention from a merged pull request) | 2.4 and answer step 6: only a pull request open at T counts; D5 test |
| NEW-004 (drawn claim that is not good) | 2.6: skipped, next in seeded order; D2 test |
| NEW-005 (which good starts finished an open pull request) | 2.6: the delivering pull request number is saved in `labels.jsonl`; D6 test |
| NEW-006 (reader fails a made-up history) | 2.6: same swap rule; no passing pair ends in FAIL, "not measurable" |
| NEW-007 (what a reader is shown) | 2.6, 2.7 round 1, section 4, D1 and D2: a fixed reader case file built by the collector |
| NEW-008 (rules outside the first hash) | Section 4 `plan.md` bullet and D1 accept: sections 1 to 3, 5, 6, the case rules, the early stop rule |
| NEW-009 (round 1 rerun) | Section 5: keeps date, claim list, unchanged labels, same seed |
| NEW-010 (unassigned events) | 2.5; D2 test |

A second checker (invariant-recheck-2.md) found all ten closed and raised four contradictions caused by the fixes; its verdict was FAIL on one of high severity. All four were then fixed:

| Finding | Where the fix is |
|---|---|
| C2-001, high (a refusal counted by the pull request's age and not by side B's answer) | Section 6 third clarification, 2.6 and the D6 test: only side B's answer makes a refusal; "open at T" replaces "created before T" |
| C2-002, medium (merged pull request on an `issue-<N>` branch with a plain mention) | 2.4: it gives "needs a look" whenever the three "close as fixed" conditions are not met |
| C2-003, low (no passing reader pair) | 2.6: reading is skipped, plan, claim list and trial labels are hashed, every pass line "not measured", FAIL |
| C2-004, low (time line missed the read of cross-referenced pull requests) | Section 6: one read per cross-referenced pull request is added |

A third checker (invariant-recheck-3.md) found C2-001, C2-003 and C2-004 closed and no new contradiction of high severity. It found C2-002 (medium) half done: the ordered answer list in 2.4 still used the old wording. Step 6 of that list and a D5 test were then corrected. That last edit was not re-checked.
