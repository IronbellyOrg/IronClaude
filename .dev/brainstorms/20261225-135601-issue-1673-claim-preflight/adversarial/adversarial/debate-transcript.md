# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2, plus the fault-finding round (round 2.5)
- Convergence achieved: 100% of the 29 debated points (17 unanimous, 12 by majority)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3
- Names: V1 = variant-1-opus-architect, V2 = variant-2-sonnet-refactorer, V3 = variant-3-haiku-qa
- Taxonomy coverage: L1 1 point, L2 15 points, L3 13 points; every level was debated, so no forced round was needed.
- The full statements below are copied from the six round files, which stay on disk beside this file.

## Round 1: Advocate Statements

### Variant 1 Advocate (opus:architect)

# Debate round 1: advocate for V1 (opus, architect)

## Position summary
V1 should be the base of the merged spec: it keeps hard cases in the sample, limits how many good issues the script may hold, and has clean boundaries between collecting, deciding and scoring. It should take several rules from V2 (the labelling filter, the person's check of every "wasted" label, "unknown" as a refusal) and the boundary tests from V3. "T" below means the moment of the past claim.

## Steelman of V2
The strongest case for V2 is that it answers the question with the fewest moving parts and is the most candid about what the answer means.

- Section 0 tells the reader first that today's checks "will therefore catch almost nothing" and that "The limit on refused good starts is the bar that matters." V1 waits until section 2.1 to say that side A lets nearly everything through.
- It leaves the issue's pass numbers unchanged and adds only clarifications (section 6). "Unknown" on a good start is a refusal, "So B cannot gain by being unsure."
- Its labelling filter (section 2.6) looks at "what happened to the claim's own work, not at what side B could see", and one miss in 30 drops the filter.
- A person "checks every "wasted" label". Those few labels decide the verdict, so that is the right place to spend a person's time.
- It sees that a wrongly dated commit "can only affect "needs a look", so no pass number changes" (section 8). That is good reasoning about which gaps matter.

## Steelman of V3
The strongest case for V3 is that a replay is only worth as much as its evidence, and V3 has the strictest standard of evidence.

- It is right that "Commit dates alone do not prove when a commit arrived on a branch" (decision 5). V1 and V2 both rely on commit dates.
- Its pass arithmetic is consistent in both directions: a hold can earn a catch on a wasted start and costs a refusal on a good one. A script cannot win by holding everything.
- Reading every candidate removes the risk that "a cheap filter could miss exactly the failures being measured" (decision 6).
- Its scorer tests sit exactly on the limits: "six missed wasted starts with two versus three catches; seven missed with three versus four catches", and "59.999 versus 60 seconds" (deliverable 5). They are the best tests in the three documents.
- It replays reopened pull requests, which V1 only accepts as a rare error (V1 section 7, last row).

## Strengths claimed
1. **Holds have a limit.** Section 5, line 4 lets side B hold "at most one quarter" of good starts. Its reason: "a script that held almost every good issue could still pass." V2 has no such limit, and V3's is so tight that it nearly decides the result in advance (see the first weakness of each).
2. **Hard cases stay in.** Section 2.5: "The case stays in, and a wasted start answered "unknown" counts as missed." It rejects dropping force-push cases because that "would flatter side B".
3. **Text edited later does not cost a case.** Section 2.5 explains why this is safe: "the text is used only for the file comparison, which earns no credit."
4. **A better claim moment.** Section 2.5 uses the assignment event, because "The assignment comes first in a claim". This avoids "crediting side B with a pull request opened while the claim was running". V2 only lists such catches after the fact (section 8).
5. **A careful "close as fixed".** Section 2.4 gives "needs a look" for a merged pull request known only by its branch, "because one issue can need several pull requests". With one refusal allowed, this matters.
6. **Work is not done before it is needed.** Pull request details are collected for the 60 cases only after GO (deliverable 6), so an early stop wastes no second collection.
7. **Boundaries that last, without a framework.** Section 2.8 names one seam, the versioned "state record". A new check is "one function, one list entry and its made-up examples". It also rules out extras: "no plugin system, no settings file and no shared package."
8. **Unproven facts are tested early.** Deliverable 2 must mark each GitHub assumption "confirmed or not on at least 3 real issues", with a fallback for each.
9. **A fair sample.** Section 2.6 draws good starts "from **all** claims, flagged or not", and caps wasted starts at 30 so that at least 30 good ones remain.

## Weaknesses identified in the others
**V2**

1. **It can pass while holding every good issue.** Section 6 says "Needs a look" is neither a catch nor a refusal and is only "reported". A script with enough real catches that answers "needs a look" on every good start meets all four lines. V2 closes the gap for credit but not for harm.
2. **It drops cases against its own rule.** Section 2.5 calls a case not rebuildable "only when a gap could change a pass-rule number", then includes "the issue text changed after the claim". But the issue text feeds only the file check, which gives "needs a look", and that is neither a catch nor a refusal. These cases leave for no reason. Because line 1 counts only "scoreable" wasted starts, this could cause a needless FAIL.
3. **Its force-push rule can flood the results.** Section 2.5 distrusts the whole file list of any pull request force-pushed after the claim, and section 2.4 turns "an unreadable file list" into "needs a look". One such pull request, open for days, marks every otherwise clear claim made in that time. V1 uses the commits that remain and declares the files lost only when none is dated by T.
4. **Merged work is closed too easily.** Section 2.4 gives "close as fixed" for a merged pull request on the branch name alone. A second, needed claim on a partly delivered issue would be refused.
5. **The sample has no clear step.** `collect.py` "draws the sample" (section 4) and D3 delivers `cases.jsonl`, but wasted starts are known only after D4. No deliverable says when the 60 are drawn, and no cap protects the number of good starts.

**V3**

1. **It is close to a guaranteed FAIL.** Decision 2 makes the file check "unknown" when an issue names no path. Decision 8 allows "claim" "only when every required check is complete and clear". The pass rule counts every other answer on a good start as a refusal, with one allowed. Two good issues that name no file are enough to fail, whatever the script is worth.
2. **Its evidence standard makes this worse.** Decision 5 says today's titles, bodies, branch names and file lists "are not historical snapshots", and "No claim decision may rest on an incomplete pull request inventory." The experiment would then measure how well GitHub keeps history, not whether the script helps.
3. **Its labelling cost is out of proportion.** Two people read every claim, "at most 8 hours per batch of 60 candidates". The seed brief counts 385 claim comments, so that is 7 batches, or up to 56 hours. The brief says "no step that is not needed to answer the question".
4. **Recent claims have no settled outcome.** Decision 5 takes claims up to the cutoff and has no age rule, while readers may look only "through the fixed observation cutoff". A claim made that morning can hardly be labelled.
5. **Its time measure proves little.** The 60 seconds starts from "loading its saved case" and leaves out GitHub reads. The document itself calls this "not a promise of live GitHub latency".
6. **One shared file for four jobs.** Side A, side B, scorer and hash checks all sit in `runner.py`, so "only one person edits the shared runner at a time" (deliverable 4). That limits parallel work and mixes the thing measured with the measuring tool.

## Concessions
1. **"Unknown" on a good start.** V2 is right. V1 line 3 counts only stops, so up to a quarter of good starts could be "unknown" from failed reads. The merged rule should count "unknown" as a refusal, except when only lost history caused it, and keep V1's one-quarter limit for "needs a look".
2. **The labelling filter.** V2's is cleaner and stricter. One of V1's signs, a pull request naming the issue that was open at T, is side B's own signal. V1 also accepts one wasted start among 20 unflagged claims, which could mean many missed ones. Keep V1's sampling and cap.
3. **A person should check every "wasted" label.** V1 sends only disagreements to a person after the first 6 claims, so a mistake both readers share would stand.
4. **The reader trial.** V2 has the person label the cases too and gives a rule for replacing a reader. V1 only has a person check the labels.
5. **The extra `out_of_date` number.** It decides nothing and adds collection work. V2 is right to leave it out.
6. **Ignored folders.** V2's `.dev/` alone is better. The project does not commit generated copies under `.claude/`, so V1's exclusion mainly hides `.claude/settings.json`, a real source file.
7. **Closing words.** V1 lists three. V2's list of nine forms in section 1 is more complete.
8. **The quarter is a judgement.** V1 says so itself (section 5). The owner must agree to it before the freeze.
9. **Lost history can hide much.** V1 leaves those holds out of line 4. If they are common, line 4 says little, so their count must stand beside the verdict.
10. **A tension in V1's own rules.** Section 3 calls finishing one's own pull request, already open at T, a good start, while section 2.4 answers "skip" for it. That counts against side B, and the result should list such cases.
11. **V3's tests** on the scorer's limits, reopened pull requests and unsafe paths should be added to V1's deliverables 2, 4 and 5.

## Shared assumptions
- **A-001 (files of every pull request open at T can be obtained): QUALIFY.** This is not safe for pull requests closed without a merge. V1 reads files "from local git" and marks those that "local git no longer has" as lost, so the gap is visible. But that loses exactly the abandoned work the check is meant to find. Deliverable 2 should test this on at least 3 pull requests closed without a merge, and try reading their commits' files from GitHub before calling them lost.
- **A-002 (every claim comment marks a worker start): REJECT.** A claim comment proves an assignment, not that a worker ran. V1's own definition ("assigned an issue and started work on it") assumes too much. Its "neither" label catches some of these claims, but question 2 could still label a claim with no worker as "wasted, already fixed" and inflate the count. Add a first question: is there evidence that work started (a branch, commit, pull request or progress comment)? If not, the label is "neither", with the reason "no worker start seen".
- **A-003 (history shows clearly enough why a start was wasted): QUALIFY.** It is likely for "already fixed" and "already covered", which rest on dated pull requests. It is doubtful for "stopped by other work", which needs somebody to have written it down. The early stop limits the cost, but a FAIL from thin records differs from a FAIL because waste is rare. V2's line 1 says this best: "too rare or not measurable; the result says which". V1 should adopt it and report the "neither" and "undecided" counts beside it.

## Per-point positions

| Point | Best approach | One-line reason |
|---|---|---|
| S-001 | V1 | Numbered decisions, tables and a criteria map make each rule easy to find and check |
| S-002 | V1 | Case details are collected only after GO, and three deliverables can then run side by side |
| S-003 | V1 | Deciding and scoring are separate files, so they can be built and tested apart |
| C-001 | V2 | The extra `out_of_date` number decides nothing and costs collection work |
| C-002 | V1 | Exact paths that existed at T avoid false matches; add V3's path safety rules |
| C-003 | V2 | `.dev/` alone is enough, and `.claude/settings.json` is a real source file |
| C-004 | V1 | A branch name alone does not prove that a merged pull request finished the issue |
| C-005 | V1 | Hard cases stay in and are counted openly, without lost history alone causing refusals |
| C-006 | V1 | The assignment event is closer to the moment of decision than the later comment |
| C-007 | V2 | Same unit and age rule as V1, and the collection date is written in the plan |
| C-008 | V2 | Its filter does not use side B's signals, and one miss drops it; keep V1's sampling and cap |
| C-009 | V1 | Ordered questions that put delivered work first, which makes the test harder for side B |
| C-010 | V1 | The only limit on "needs a look" that is neither absent nor nearly impossible to meet |
| C-011 | V1 | Adds up the reads a live check would need for that case, which gives a high estimate |
| C-012 | V1 | Fixes the rules before labelling, and the full freeze also covers every test file |
| C-013 | V1 | Avoids collecting pull request details that an early stop would make useless |
| C-014 | V2 | The person labels the trial cases too, and there is a rule for replacing a weak reader |
| C-015 | V1 | Three runs of a fast function cost little and check repeatability; add V3's row-order test |
| C-016 | V1 | One place for the numbers prevents the plan and the scorer from drifting apart |
| C-017 | V1 | States the exact output and which deliverables close, and asks the owner to accept it |
| X-001 | V2 | "Unknown" is never permission, so it should count as a refusal unless only lost history caused it |
| X-002 | V1 | Pull request 1663 shows that the branch name is a usable signal where closing references are empty |
| X-003 | V1 | Credit for holds would reward vague warnings; only a stop prevents a start |
| X-004 | V2 | Two small readers plus a person who checks every "wasted" label protects the labels that decide |
| X-005 | V1 | Naming no file is a known fact, not a failed read, and the result counts these cases |
| X-006 | V1 | Uses the dated commits that remain and marks the rest lost; V3 itself expects gaps in its stricter proof |
| A-001 | V1 | Names files missing from local git as lost and counts them, though it should also try GitHub |
| A-002 | V1 | Its "neither" label is counted and listed, but it needs a first question on whether work started |
| A-003 | V2 | It alone makes the result say whether waste was too rare or not measurable |

### Variant 2 Advocate (sonnet:refactorer)

# Round 1 statement: V2 (sonnet, refactorer)

Terms: T is the moment a past claim is replayed. Side A is today's claim checks. Side B is the new script. A "hold" is the answer "needs a look" or "unknown".

## Position summary
V2 is the best base because it answers the question with the fewest moving parts: one collection, one pure function for both sides, and a pass rule where "unknown" on a good start counts against the script. It should still borrow V1's claim time, merged-cover rule, label order, hold limit, cap on wasted cases and handling of edited issue text.

## Steelman of V1
V1's strongest case: a replay is only worth something if later knowledge cannot help the script and the sample cannot hide its mistakes, and V1 guards both. It moves T back to the claimer's assignment so a pull request opened during the claim is not credited (2.5). It draws good starts from all claims, because "Drawing only from unflagged claims would hide the good starts that side B is most likely to refuse" (2.6 step 3). It refuses "close as fixed" on a branch name alone, "because one issue can need several pull requests" (2.4). It sees that a script holding nearly every good issue could still pass, and closes that gap (section 5, line 4). All four are right, and my variant misses or weakens three of them.

## Steelman of V3
V3's strongest case: an experiment that rebuilds the past from today's records will flatter the script, so any fact that cannot be proven dated must count as missing. It is correct that "Commit dates alone do not prove when a commit arrived on a branch" (decision 5). Its pass rule is internally even: a hold with a matching reason can earn a catch, and a hold on a good start always costs a refusal. Its scorer boundary tests (deliverable 5: "59.999 versus 60 seconds", "zero missed waste") are the most thorough of the three.

## Strengths claimed
1. It says up front what the experiment can show: "whether the script beats doing nothing without refusing good issues" (section 0).
2. Refusals are counted strictly where it matters: "skip", "close as fixed" or "unknown" on a good start all count (section 6). This matches the brief's rule that "unknown" is never permission to claim.
3. Holds earn no catch (section 6), so the script cannot win by flagging everything.
4. One pure function serves both sides, so the four stops exist once: separate scripts were rejected as "duplicated stops that could drift apart" (2.8).
5. The text-reading rules are admitted to be part of side B, so `collect.py` is frozen with it (section 4). V1 and V3 also hash the collector, but only V2 says why.
6. Reader cost is small and tested first: a 5-case trial with a stated failure action, and a person checks every "wasted" label and every split (2.6).
7. The filter has a zero-tolerance fallback: "If even one is labelled wasted, the filter is dropped and every claim is read" (2.6).
8. The time rule uses real read time, because "Time on saved data is close to zero and proves nothing" (section 6).
9. Every code deliverable names its failing-first tests, and rollback is one folder delete (sections 7 and 8).

## Weaknesses identified in the others
1. V1: unknown from lost history on a good start is free. Line 3 counts only stops, and line 4 excepts "holds caused only by lost history" (section 5). Such a start is blocked in practice and counted by neither line.
2. V1: it reads files from local git, and "files that local git no longer has are lost" (2.5). Pull requests closed without a merge are the likeliest to be missing, so the abandoned work it should find turns into "unknown".
3. V1: two collection rounds and a second collector command (deliverables 2 and 6), so two waits on the coordinator.
4. V1: a versioned state record and an ordered check list (2.8 "Room to extend"), plus three repeat runs of a function it calls free of randomness (section 5). Neither helps answer PASS or FAIL.
5. V3: the outcome is close to fixed in advance. An issue naming no path makes the overlap check "unknown" (decision 2), any answer but "claim" on a good start is a refusal, and only one is allowed (pass rule). Two good issues that name no file are enough to fail.
6. V3: shared source hubs are not excluded (decision 3), so busy files also produce holds that count as refusals.
7. V3: it needs a trusted old text snapshot and proof of each branch head (decision 5). Its own risk list says "Historical gaps can dominate the result". The run would mostly measure missing records.
8. V3: two humans label every claim in batches of 60 at up to 8 hours a batch (deliverable 3). With the brief's 385 claim comments that is 7 batches, up to 56 hours, before any code is scored. The brief says efficiency matters as much as testing.
9. V3: one `runner.py` holds both sides, scorer and hash checks, so "only one person edits the shared runner at a time" (deliverable 4). It also makes it harder to keep the decision builder away from the scorer's inputs.

## Concessions
1. V2 is wrong to drop cases whose issue text was edited after T (2.5). The issue text only supplies paths (2.2), paths only produce "needs a look" (2.3), and that changes no pass number. V2's own test for exclusion is therefore not met. V1 is right to keep them.
2. V2 returns "close as fixed" for a merged pull request known only by its branch name (2.4). That risks the single allowed refusal. V1's rule is better.
3. V2 sets no limit on holds on good starts. V1's gap is real. The one-quarter figure is unmeasured and needs the owner's agreement.
4. V2 takes T from the comment and only lists late catches afterwards (section 8). V1 prevents the leak.
5. V2's label questions ask "wasted" first (section 3), while its filter presumes good when the claim's own branch merged (2.6). Those two disagree. V1's order (own work delivered first) matches the filter.
6. V2 has no cap on wasted cases. With 60 or more, no good start is left and the refusal limit tests nothing. Take V1's cap of 30.
7. V2 does not say that side A keeps the live "warn and continue" when a blocker read fails. Its "A failed read ... turns into unknown" (2.8) could change side A. V1 and V3 state it.
8. V2 says "about 22" hours, but its seven deliverables add to 24. Its scorer (D6) is also not held back until the early stop passes. V1 gates it.

## Shared assumptions
- A-001 (files of every open pull request can be obtained): **QUALIFY**. V2 collects dated commit file lists from GitHub into `prs.jsonl` (2.5, section 4), so it does not depend on local git, and an unreadable list gives "needs a look" (2.4). That GitHub still returns these for closed, unmerged pull requests is not verified by me or by any variant. The hand check in the collection step should include one such pull request.
- A-002 (every claim comment marks a worker start): **QUALIFY**. The claim is a fair unit, since the check would run before a claim. It does not prove a worker ran. A claim with no sign of work must not count as a good start. V1's "neither" label with a one-line reason handles this best (section 3, question 5).
- A-003 (later history says clearly why a start was wasted): **QUALIFY**. It may not. All three demand dated evidence, so thin records lower the count. V2 makes the result say whether fewer than 6 means "too rare or not measurable" (section 6, line 1).

## Per-point positions
| Point | Best approach | One-line reason |
|---|---|---|
| S-001 | V2 | Words list, then each decision with reason and rejected option, then work and risks. |
| S-002 | V2 | One collection and a separate collector proof; borrow V1's hold on the scorer until labels pass. |
| S-003 | V2 | Three files with clear jobs; no extra rules file and no mixed runner. |
| C-001 | V2 | The extra `out_of_date` number decides nothing. |
| C-002 | V2 | Simplest rule; a loose match can only cause a hold, which earns nothing. |
| C-003 | V2 | `.claude/` is gitignored here apart from settings and cache, so excluding it adds little and hides settings changes. |
| C-004 | V1 | A branch name alone does not prove the whole issue was fixed. |
| C-005 | V2 | Force-push gaps stay out of the pass numbers; its edited-text exclusion should be dropped as V1 does. |
| C-006 | V1 | Using the assignment time stops the script being credited with later pull requests. |
| C-007 | V2 | One case per issue keeps cases independent (same as V1). |
| C-008 | V2 | Outcome-based shortcut, checked by 30 cases, with a full-read fallback on one miss. |
| C-009 | V1 | "Did the claim deliver" first is simpler and stricter on side B. |
| C-010 | V1 | It closes the flag-everything gap, provided the owner accepts the number. |
| C-011 | V2 | One measured current list read is simpler than timing every past pull request. |
| C-012 | V2 | Plan hash is recorded before any data, then one standard manifest. |
| C-013 | V2 | One round means one coordinator run and no second collector command. |
| C-014 | V2 | The trial has a stated pass mark and what happens if it is missed. |
| C-015 | V2 | Repeating a pure function adds nothing; test it instead. |
| C-016 | V2 | One file fewer; boundary tests (V3's list is the fullest) guard the numbers. |
| C-017 | V2 | It puts the owner's acceptance of "not measured" into the first deliverable. |
| X-001 | V2 | Unknown stops real work, so it must count as a refusal. |
| X-002 | V2 | The branch name is fixed at opening; requiring a mention as well misses pull requests that never write `#N`. |
| X-003 | V2 | A hold does not stop a wasted start, and matching reasons would need judgement. |
| X-004 | V2 | Small models with no tools cannot wander into the rules or labels, and a person checks the results. |
| X-005 | V2 | No named file is a known fact, not a failed read (same as V1). |
| X-006 | V2 | Usable from records we have; the date weakness can only cause a hold. |
| A-001 | V2 | It does not depend on local git holding unmerged commits. |
| A-002 | V1 | Its "neither" label records a claim that led to no work. |
| A-003 | V2 | The early-stop result names "not measurable" as its own outcome. |

### Variant 3 Advocate (haiku:qa)

## Position summary
The third proposal has the strongest checks for missing historical evidence, wrong refusals and scoring boundaries, but it should borrow simpler operating choices where its caution does not answer the live-use question (V3, Decisions 5; Freeze and pass rule; deliverable 5). I defend its evidence rules, not its credit for an evidenced warning as a catch or its treatment of an issue naming no file as an unknown.

Citation key: V1 is the architecture proposal at /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/adversarial/adversarial/variant-1-opus-architect.md. V2 is the smaller-change proposal at /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/adversarial/adversarial/variant-2-sonnet-refactorer.md. V3 is the testing proposal at /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/adversarial/adversarial/variant-3-haiku-qa.md. The requirements brief is /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/seed-brief.md. Section names below cite these texts, not independently verified implementation behavior.

## Steelman of V1
The first proposal makes the strongest practical case for separating a warning from a prevented start: "Holds earn side B no credit" (V1, section 2.3). It also recognizes that warnings can still stall useful work, so it adds a hold limit, keeps good cases from both filtered and unfiltered claims, and separates the three code responsibilities for parallel work (V1, sections 2.6, 2.8 and 5; deliverables 4-6). Its assignment-based claim time directly addresses pull requests opened while a claim was running (V1, section 2.5).

## Steelman of V2
The second proposal makes the strongest small-experiment case: one baseline, three code files, no extra rule file, a pure decision function, and explicit collection ownership (V2, sections 2.1, 2.7, 2.8 and 4). It puts the main limitation first: the baseline catches almost nothing among claims that already happened, so refusal of good work matters most (V2, section 0). Its reader filter has a concrete escape hatch: one wasted start among 30 presumed-good checks causes every claim to be read, and a person checks every wasted label (V2, section 2.6).

## Strengths claimed
1. Historical evidence has explicit failure cases. V3 requires proof of the branch head and comparison base, rejects commit dates as proof of branch arrival, replays reopening, and treats same-time ambiguity as unknown (V3, Decision 5). Its collector tests include missing pages, late commits and removed heads (V3, deliverable 2). These are proposed checks, not tests already run.
2. Refusal accounting cannot hide behind wording. "Every good start where B does not explicitly say claim counts as a refusal," including warnings, errors and timeouts (V3, Freeze and pass rule). That closes the unlimited-warning gap left by V2 and avoids V1's separate, judgment-based quarter-of-good-starts allowance (V2, section 6; V1, section 5).
3. The scorer has concrete boundary examples. V3 names two versus three catches out of six missed starts, three versus four out of seven, one versus two refusals, zero missed starts, and 59.999 versus 60 seconds (V3, deliverable 5). Its result checks also reject a missing case, missing measurement or verdict inconsistent with the counts (V3, deliverable 6).
4. Missing inputs do not select the easy cases. V3 keeps selected cases with unknown decision inputs and prohibits replacements; it requires both readers to inspect every candidate before counting waste (V3, Decision 5; Shared labels and reader agreement). This is stronger protection against favorable selection than V2's removal of edited-text cases (V2, section 2.5).
5. File matching has a bounded trust boundary. V3 rejects absolute paths, parent escapes, wildcards, URLs and case mismatches, and excludes only task and experiment records rather than whole development folders (V3, Decisions 2-3; Risks and limits, untrusted text). Its tests explicitly cover unsafe paths and shared source hubs (V3, deliverable 4).
6. Freeze failures are testable. V3 includes raw evidence, tests and comparison trees, checks against a separately recorded original manifest fingerprint, and tests mutation during a run (V3, Freeze and pass rule; deliverable 5). V2's explicit full-freeze list omits its test files, although its tests are separately listed as deliverables (V2, sections 4-5).

## Weaknesses identified in the others
1. V1 correctly tries to avoid costly, unrecoverable historical reconstruction; V2 correctly isolates file warnings from catch credit (V1, section 2.5; V2, sections 2.5 and 6). But both trust dated commits as historical file evidence. V3 identifies the missing distinction: a commit's date does not establish when it reached that branch (V3, Decision 5). An earlier-dated commit uploaded later must be a collector test, not a trusted earlier file list.
2. V1 and V2 correctly use issue-number branches to avoid missing delivered work with no closing-reference entry (V1, section 2.4; V2, section 2.4). Their branch-only skip rule still treats naming as proof of coverage. V1 itself admits that one issue can need several pull requests when explaining merged branches (V1, section 2.4). V3's branch-plus-dated-link requirement is the better open-work test, while still needing wrong-coverage tests (V3, Decision 4; Risks and limits, coverage).
3. V2 correctly distinguishes replay failures from a live script's behavior (V2, section 2.5). But excluding edited issues removes cases based on evidence availability, and "needs a look" is outside its refusal count (V2, sections 2.5 and 6). A real warning still withholds permission under V1's explicit definitions, so V3's single refusal budget better tests whether useful work is blocked (V1, section 1; V3, Freeze and pass rule).
4. V1 correctly caps review burden instead of allowing warnings on everything (V1, section 5). Its quarter-of-good-starts allowance is explicitly "a judgement, not a measured value," and it excludes lost-history holds (V1, section 5). V3 needs fewer scoring exceptions: every non-claim good answer spends the same one-case budget (V3, Freeze and pass rule).
5. V1 correctly protects useful partial delivery by labeling the claim's own delivered work good first; V2 correctly requires evidence of an earlier cause for waste (V1, section 3; V2, section 3). Neither shortcut fully settles independently useful remaining work: any partial delivery can conceal duplication under V1, while V2's earlier-cover question can precede useful delivery. V3 explicitly says partial coverage leaving useful independent work is good unless existing work actually prevented it (V3, Shared labels and reader agreement).
6. V2 correctly tests a filter that saves labeling effort (V2, section 2.6). Its 30 presumed-good checks still cannot establish an exact period-wide wasted-start count without reading the remaining candidates. V3's full reading is stronger for that count, though its greater human workload is a real cost (V3, Shared labels and reader agreement; Risks and limits, effort).

## Concessions
- V1 handles catch credit better. V3 gives an evidenced review request catch credit, but matching a waste category does not prove that a start would actually be prevented. Keep V1's stop-only catch rule and V3's strict good-start refusal budget (V1, sections 2.3 and 5; V3, Freeze and pass rule).
- V1 handles an issue with no named file better. A successful scan finding no literal path is not the same as a failed read; V3's unknown can penalize ordinary issues even with complete available evidence. Report limited file coverage separately instead (V1, section 2.2; V3, Decision 2).
- V1's latency estimate is more relevant to a future live check than V3's offline-only time. It is still an estimate, not historical live latency. V3's disclosure is honest, but cannot establish that reading GitHub would meet the minute limit (V1, section 5; V3, Freeze and pass rule; requirements brief, Constraints).
- V2's separate decision and scorer files support independent testing and parallel edits better than V3's shared runner. V3 itself requires only one runner editor at a time (V2, sections 2.8 and 4; V3, deliverables 4-5).
- V2's no-tool readers, small calibration trial and human review of every wasted label are a better default for limited staffing. V3's two-human requirement depends on unconfirmed availability, and every-candidate reading needs a justified effort estimate (V2, section 2.6; V3, Decisions 6; Risks and limits, effort).
- V1's assignment-based time better addresses events during claim preparation. V3's comment time needs that sensitivity check; its fixed date window and repeated-comment cases also do not prove repeated worker starts (V1, section 2.5; V3, Decision 5; requirements brief, Known Context).
- V1 explicitly protects reopened issues from a merged-cover close recommendation. V3 should state that same rule, not rely on a general reopened-work test. V3 should also freeze rule definitions before labeling, as V2 does before collection, rather than only freezing after labels settle (V1, section 2.4; V2, section 5; V3, Decision 5; Freeze and pass rule; deliverable 4).
- V3's requirement to retain every wasted case creates an unnecessary failure when more than 60 exist. A frozen sampling rule would be a better follow-up than calling a plentiful population unsuitable, but none is adopted here (V3, Shared labels and reader agreement).

## Shared assumptions
- A-001: REJECT. Complete historical file access for every open pull request is not established. V3 explicitly names deleted heads, force pushes and ambiguous comparison bases, requires independent saved evidence to repair gaps, and otherwise retains unknown checks. Acceptance must exercise those failures rather than invent a file list (V3, Decision 5; deliverables 2 and 4).
- A-002: QUALIFY. A claim comment proves a recorded claim, not that a worker ran. V1's assignment event improves timing but still does not prove execution. A future experiment must distinguish evidenced starts from claim-only records before calling its counts worker-start counts; with only the specified evidence, that distinction remains unverified (V1, sections 1 and 2.5; V3, Decision 5; requirements brief, Known Context).
- A-003: QUALIFY. Dated causal records are an eligibility condition, not a guarantee. Keep unresolved labels, both votes and reasons visible. Fewer than six confirmed wasted starts can mean missing evidence rather than genuine rarity; V2 explicitly permits the distinction "too rare or not measurable" (V3, Shared labels and reader agreement; Risks and limits, labels; V2, section 6).

## Per-point positions
| Point | Best approach | One-line reason |
|---|---|---|
| S-001 | V2 | Short decision bullets make rules and exceptions easier to review (V2, section 2). |
| S-002 | V2 | Separate collector, collection, decision and scorer slices support independent checks (V2, deliverables D2-D6). |
| S-003 | V2 | Three code files separate responsibilities without a fourth rule file (V2, sections 2.8 and 4). |
| C-001 | V3 | The result must explicitly disclaim improvement over the newer manual gate (V3, Decision 1). |
| C-002 | V3 | Safe literal paths require a trustworthy earlier snapshot and saved tree (V3, Decision 2). |
| C-003 | V3 | Narrow exclusions preserve checks on real development and configuration files (V3, Decision 3). |
| C-004 | V1 | Merged coverage requires a dated closing signal and no later issue reopening (V1, section 2.4). |
| C-005 | V3 | Missing decision inputs stay visible and cannot cause easier-case replacements (V3, Decision 5). |
| C-006 | V1 | Assignment-based timing addresses pull requests opened during claim preparation (V1, section 2.5). |
| C-007 | V2 | One first claim per issue matches the brief's overwritten-comment limit and reduces repeated-issue weighting (V2, section 4; brief, Known Context). |
| C-008 | V3 | Reading every candidate supports the period-wide waste count without a filter miss (V3, Shared labels and reader agreement). |
| C-009 | V3 | Positive evidence and an explicit partial-useful-work rule avoid both label shortcuts (V3, Shared labels and reader agreement). |
| C-010 | V3 | One refusal budget covers every answer that withholds permission (V3, Freeze and pass rule). |
| C-011 | V1 | Recorded required-read times plus decision time address live-use cost, with estimated status disclosed (V1, section 5). |
| C-012 | V3 | Original-root verification, raw evidence and mutation tests give the strongest full freeze (V3, Freeze and pass rule; deliverable 5). |
| C-013 | V1 | Detailed pull request collection follows the rarity gate instead of being paid upfront in effort (V1, deliverables 2, 3 and 6). |
| C-014 | V2 | A five-case human-calibrated trial has an explicit reader-replacement rule (V2, section 2.6). |
| C-015 | V3 | Input-reordering tests check decision stability beyond repeating identical input (V3, deliverable 4). |
| C-016 | V3 | Plan plus runner avoids another configuration file while testing the exact arithmetic (V3, deliverable 5). |
| C-017 | V3 | Early FAIL explicitly distinguishes unbuilt code and unmeasured checks from a completed replay (V3, Freeze and pass rule; deliverables 5-6). |
| X-001 | V3 | Unknowns and review requests both count as refused good starts (V3, Freeze and pass rule). |
| X-002 | V3 | A branch needs a dated link rather than serving alone as coverage proof (V3, Decision 4). |
| X-003 | V1 | Stop-only catches separate prevented starts from unproven benefits of warnings (V1, sections 2.3 and 5). |
| X-004 | V2 | No-tool small readers, trial calibration and human checks of every wasted label reduce staffing dependence (V2, section 2.6). |
| X-005 | V1 | No named file is a successful empty extraction, not a failed historical read (V1, section 2.2). |
| X-006 | V3 | Historical branch-head and comparison-base evidence is stronger than commit dates alone (V3, Decision 5). |
| A-001 | V3 | Missing heads and unreachable historical files explicitly become unknown, not guessed data (V3, Decision 5). |
| A-002 | V1 | Assignment timing is the closest offered evidence of claim execution, though worker execution remains unproved (V1, section 2.5). |
| A-003 | V2 | The rarity rule explicitly separates rare waste from unmeasurable waste (V2, section 6). |

Scope limit: Only the supplied proposals, comparison and requirements brief were assessed. No code, historical records or tests were checked, so historical feasibility and test outcomes remain unverified.

## Round 2: Rebuttals

### Variant 1 Advocate (opus:architect)

# Debate round 2: advocate for V1 (opus, architect)

"T" is the moment of the past claim. A "hold" is an answer of "needs a look" or "unknown". Section numbers refer to the variant named beside them.

## Response to criticisms
**From V2**

1. **"Unknown" from lost history on a good start is free. Conceded, and my round 1 exception goes too.** V1 line 3 counts only stops and line 4 leaves these cases out, so neither line sees them. The clean fix is V2's: a lost file list gives "needs a look", because the file check can never give more than that. Every "unknown" that remains then counts as a refusal on a good start, with no exception.
2. **Files read from local git lose abandoned pull requests. Conceded.** V1 section 2.5 calls such files lost at once. GitHub should be the source.
3. **Two collection rounds mean two waits. Disputed.** V1's second round (deliverable 6) runs beside the decision function and the scorer, so its wait need not hold up the coding. If the early stop fires, the second round never happens. V3's advocate also prefers this order.
4. **The state record and check list are extra. Partly conceded.** A fixed input format is needed in any case: V2's D5 also fixes "the input and answer format" in the plan. The format version number can go.
5. **Three repeat runs of a function with no randomness. Conceded.** See C-015.

**From V3**

1. **Commit dates do not prove when a commit reached the branch. True, but the harm is limited.** In V1 a commit's files feed only the file check, which gives a hold and never a catch. A late upload therefore cannot help side B pass. It can cause a false hold on a good start, which the one-quarter limit counts. The result should state this limit. Requiring proof of each branch head would turn many cases into "unknown" to guard against an error that earns nothing.
2. **A branch name alone does not prove cover. Partly conceded.** V1 section 2.4 says that one issue can need several pull requests, but uses that only for merged ones. The two cases differ: after a merge the remaining work is free to take, while an open branch for the same issue means somebody is probably still on it. Asking for a dated mention as well would miss pull requests that never write the issue number. The result should list every good start refused on a branch name alone.
3. **The one-quarter limit is a judgement. True, and V1 says so.** V3's alternative is also a judgement: it applies the limit of one refusal to a mere request to look. V1 section 2.3 explains that two pieces of work can share a file and both be needed. The owner must approve the number before the freeze.
4. **Holds from lost history are left out of the limit. Still right, with a condition.** They come from the replay and not from the script. Their count must stand beside the verdict, as I said in round 1.
5. **Label question 1 can hide duplicated work behind a partial delivery. True and deliberate.** It can only take catches away from side B or add refusals, so it never flatters the script. The result should list good starts where another pull request covering the issue was open at T.

## Updated assessment of V2 and V3
**V2 is stronger than I judged in round 1.** Its advocate accepted V1's claim time, merged-cover rule, label order, limit on holds, cap of 30 wasted cases and treatment of edited text. That removes four of my five criticisms, in whole or in most part. What V2 then offers is a smaller shape for the same rules: three code files, numbers in the plan and the scorer, and GitHub as the source of files.

One criticism remains: V2 section 2.5 distrusts the whole file list of any pull request force-pushed after T, even when commits dated before T still exist. V1's narrower test (lost only when no such commit remains) keeps more evidence.

**V3 is less severe than I judged, but still too strict in two places.** Its advocate gave up treating an issue with no named file as "unknown", gave up credit for holds, and accepted small model readers. That weakens my claim that V3 is close to a guaranteed FAIL. Two problems stand:

- "Needs a look" still spends the single allowed refusal, and shared source files are not excluded. Two good issues that share a busy file with an open pull request are enough to fail.
- Its proof of the past branch head (decision 5) may often be missing: its own risk list says "Historical gaps can dominate the result".

V3 is right that V2's freeze list (section 5) leaves out the test files. Its scorer tests on the exact limits and its test on reordered input remain the best of the three.

## New evidence
These points come from rereading the variants and from reasoning. Nothing was run or measured.

1. **V1's own text fails its own path rule.** V1 section 2.3 names `refs/claim.md`, a shortened path. Section 2.2 says "shortened paths do not count". An issue written the same way would be treated as naming no file. V2's ending match would find it.
2. **V1's path rule misses new files.** It requires the file to exist on `integration` at T. If an issue asks for a new file and an open pull request is already adding it, V1 ignores the match, although that is a strong sign of duplicated work.
3. **V1 contradicts itself on the numbers file.** Section 2.8 promises "no settings file", yet `pass_rule.json` is close to one.
4. **Merge commits are a gap in V1 and V2.** Both take a pull request's files from its dated commits. If a branch merged `integration` into itself, the file list of that merge commit can include everything brought in, which would cause false holds. The collector should skip commits with more than one parent, with a made-up example as its test. How GitHub lists files for such commits is not verified here.

## Split points
| Point | Best approach now | Reason, and what the merged spec should say |
|---|---|---|
| C-002 (which issue paths count) | V2 | Moved from V1. It finds shortened paths and new files, and a wrong match costs only a hold. **Spec:** "A path counts when it contains a slash, and it matches a changed file that equals it or ends with a slash followed by it; a trailing line number is removed first, and absolute paths, `..`, wildcards and web addresses are ignored." |
| C-005 (a case whose past cannot be rebuilt) | V2 | Moved from V1. Once V2 drops its edited-text exclusion, as its advocate agreed, it keeps the hard cases like V1 but does not let a lost file list become a refusal. **Spec:** "A case leaves the set only when its issue or timeline could not be read; a pull request with no commit left from before the claim gives 'needs a look', any other lost fact gives 'unknown', neither earns a catch, and no case is swapped for an easier one." |
| C-012 (freeze stages) | V2 | Moved from V1. Its first mark comes before any data is collected, while V1 only requires it before labelling, and it commits the manifest's own hash, which does the job of V3's separate root hash. **Spec:** "The plan's hash is recorded before any collection; the full manifest, including every test file and the list of raw evidence hashes, is committed with its own hash before the scored run and checked before and after it." |
| C-015 (repeat runs) | V3 | Moved from V1. Repeating identical input to a pure function proves little; changing the row order can expose a real fault. **Spec:** "The scored run evaluates each case once, a test shows that reordering the input rows changes no answer, and spread is reported across the 60 cases." |
| C-016 (where the pass numbers live) | V2 | Moved from V1. A few fixed numbers do not need their own file, and tests on the exact limits catch any drift. **Spec:** "The pass numbers are written in `plan.md` and once as named constants in `score.py`, and V3's tests on the exact limits check them." |
| C-017 (early stop output) | V1 | Unchanged. It names the deliverables that close and holds back the scorer, which V2's advocate admits V2 does not. V3's FAIL for more than 60 wasted starts is not needed with the cap of 30. **Spec:** "With fewer than 6 wasted starts, the plan, labels and claim list are hashed, the result files give the counts, say whether waste was too rare or not measurable, state that the full replay never ran, mark the other lines 'not measured: stopped early' and end in FAIL, and the later deliverables are closed." |
| A-001 (files of pull requests closed without a merge) | V2 | Moved from V1. It reads dated commit file lists from GitHub and does not depend on local git holding unmerged commits. **Spec:** "Files come from each pull request's dated commits on GitHub; the collector is first tried on at least 3 pull requests closed without a merge, and a list that cannot be read is counted and gives 'needs a look', never an empty list." |

## Changed positions on other points
- **S-003 (code files): V2, was V1.** With the pass numbers in the plan and the scorer, the layout is V2's three files: `collect.py`, `preflight.py` and `score.py`.

X-001 ("unknown" on a good start) stays with V2, but I withdraw my round 1 exception for lost history. All my other picks are unchanged.

### Variant 2 Advocate (sonnet:refactorer)

# Debate round 2: advocate for V2 (sonnet, refactorer)

"T" is the moment of the past claim. A "hold" is an answer of "needs a look" or "unknown". Section numbers refer to the variant named beside them.

## Response to criticisms
**From V1**

1. **V2 can pass while holding every good issue. Conceded.** V2 section 6 only reports "needs a look". Take V1's limit of one quarter of good starts, with the owner's approval of the number.
2. **V2 drops edited issues against its own rule. Conceded** in round 1. Edited text only feeds the file check, so the case stays.
3. **The force-push rule can flood the results. Conceded.** V2 section 2.5 throws away the whole file list even when commits dated before T remain. Take V1's test: the list is lost only when no such commit remains.
4. **A merged branch name closes too easily. Conceded** in round 1.
5. **The sample has no clear step, and no cap. Conceded.** V2's D3 delivers `cases.jsonl` before D4 has labelled anything, so the wasted cases cannot be known yet. The draw belongs at the end of D4: from saved data and the saved seed, at most 30 wasted cases, good starts from all claims, and every drawn claim read by both readers.
6. **V1's round 2: two collection rounds need not delay coding. Accepted in part.** The second wait can run beside the coding. It is still a second coordinator run and a second command to build, so I keep one round.

**From V3**

1. **A commit date does not show when the commit reached the branch. True, harm limited.** It feeds only holds, so it can never earn B a catch. The replay should state the limit and not demand proof of each branch head.
2. **A branch name alone does not prove cover. Disputed for open pull requests.** An open `issue-<N>` branch means somebody is probably still working on that issue. Also requiring a written mention would miss pull requests that never write the number. List every good start refused on a branch name alone. For merged pull requests I concede.
3. **Excluded edited issues and uncounted warnings. Conceded** (V1 points 1 and 2).
4. **V2 asks about earlier cover before asking what the claim delivered. Conceded** in round 1; take V1's order.
5. **Thirty checks cannot give an exact count of wasted starts. True, but an exact count is not needed.** The rule needs at least 6. A missed wasted start lowers the count, which cannot produce a false PASS, and every claim drawn into the 60 is still read twice. With V1's order, a claim whose own work merged is "good" at question 1, which matches the filter.
6. **The freeze list leaves out the test files. Conceded.** V2 section 5 must list all three.

## Updated assessment of V1 and V3
**V1** is strongest on the rules that protect the verdict: claim time, merged cover, label order, the limit on holds, the cap of 30 and the early stop. Its round 2 gave up local git, the numbers file and the lost-history "unknown", which leaves its rules close to V2's three-file shape. Its path rule remains its weak spot: it misses shortened paths and files that do not exist yet.

**V3** is better than I said. Its advocate gave up credit for warnings, the "unknown" for an issue with no named file, and the two human readers, so my claim of up to 56 human hours no longer applies to the position now defended. Its reordering test and its tests on the exact limits are the best of the three. Two faults remain: "needs a look" spends the single allowed refusal while busy shared files are not excluded, and the required proof of past branch heads may often be missing, which its own risk section admits.

## New evidence
From rereading the variants; nothing was run or measured.

- **Borrowing the hold limit makes two V2 sentences false.** Section 8 says a late-uploaded commit changes no pass number, and section 2.5 implies the same for force pushes. Once holds are limited, both can change a pass number. The merged spec should say a late upload can only make PASS harder, and that holds caused only by lost history are left out of the limit and counted beside the verdict.
- **Merge commits (raised by V1) do apply to V2.** Skipping commits with more than one parent is a cheap fix with one made-up test. It would also skip changes made while resolving a conflict, which can only remove a hold. How GitHub lists files for merge commits is not verified.

## Split points
| Point | Best approach now | Reason, and what the merged spec should say |
|---|---|---|
| C-002 (which issue paths count) | V2 | It finds shortened paths and new files, and a wrong match can only cause a hold. **Spec:** "A path counts when it contains a slash and matches a changed file that equals it or ends with a slash followed by it, after removing a trailing line number and ignoring absolute paths, `..`, wildcards and web addresses." |
| C-005 (a case whose past cannot be rebuilt) | V2 | Hard cases stay in without lost file history becoming a refusal. **Spec:** "A case leaves only when its issue or timeline cannot be read; a pull request with no commit left from before T gives 'needs a look' (not counted in the hold limit, reported beside the verdict), any other lost fact gives 'unknown', and no case is swapped for an easier one." |
| C-012 (freeze stages) | V2 | The first hash comes before any data is collected, which is the earliest protection of the three. **Spec:** "The plan's hash is recorded before collection, and a full manifest including every test file and the raw evidence hashes is committed with its own hash before the scored run and checked before and after it." |
| C-015 (repeat runs) | V3 | Moved from V2. A reordering test is the concrete test I asked for in round 1 but did not name. **Spec:** "The scored run evaluates each case once, a test shows that reordering input rows changes no answer, and the time spread is reported across the 60 cases." |
| C-016 (where the pass numbers live) | V2 | A few fixed numbers need no file of their own. **Spec:** "The pass numbers are written in `plan.md` and once as named constants in `score.py`, and V3's tests on the exact limits check them." |
| C-017 (early stop output) | V1 | Moved from V2. V1 closes all later deliverables, including the scorer that V2 would still build. **Spec:** "With fewer than 6 wasted starts, hash the plan, labels and claim list, write result files that give the counts, say whether waste was too rare or not measurable, mark unrun lines 'not measured: stopped early' (accepted by the owner in the plan), state that the full replay never ran, end in FAIL and close the later deliverables." |
| A-001 (files of pull requests closed without a merge) | V2 | Reading from GitHub avoids depending on local git holding unmerged commits; that GitHub still returns them is unverified. **Spec:** "Files come from each pull request's dated commits on GitHub, the collector is first tried on at least 3 pull requests closed without a merge, and an unreadable list is counted and gives 'needs a look', never an empty list." |

## Changed positions on other points
none

### Variant 3 Advocate (haiku:qa)

# Debate round 2: advocate for V3 (testing)

## Response to criticisms
The first proposal is V1, the smaller-change proposal is V2, and the testing proposal I defend is V3. References below name their numbered sections or decisions. These are proposed rules, not verified working behavior.

1. **No named file causes an automatic failure: conceded to both advocates.** My round 1 already withdrew this rule. A successful extraction finding no path is complete but limited information, not a failed read. Count it separately and continue. Apply the same distinction when every named path is deliberately excluded.
2. **Historical proof can dominate the result: true, but weakening proof changes the question.** V3 decision 5 distinguishes a commit's date from its arrival on a branch. Both rebuttals accept that distinction. V2's round 2 also accepts that false file warnings can change a capped warning count. They can change V3's refusal count too. Report failure caused by missing history separately from failure on complete evidence, but do not call a guessed historical file list proven or silently replace the case.
3. **Two human readers cost too much: conceded.** My round 1 accepted V2's small readers with no tools, a five-case trial and a person checking every wasted label. V2's round 2 correctly withdraws the 56-human-hour criticism of my revised position. I now also accept its checked reading shortcut because the gate needs six confirmed wasted starts, not an exact count across the entire period; report a confirmed minimum, not an exact total.
4. **Recent claims lack settled outcomes: conceded to V1.** Use one first claim per issue and exclude claims under seven days old, as both other variants do. This was already my round 1 choice for the case unit, but V3's fixed cutoff must explicitly yield to that age rule.
5. **Offline timing proves little about live use: conceded to V1.** My round 1 preferred its recorded required-read times plus decision time. Keep offline time as a separate measurement and call the combined figure an estimate, not an observed past live check.
6. **The shared runner mixes deciding with scoring and prevents parallel edits: conceded to both.** My round 1 already chose V2's separate collector, decision and scorer files. Separate synthetic answer records let the scorer be checked without reading the decision builder's real cases.
7. **Busy shared files make the refusal rule too strict: disputed.** V1 section 2.3 and V2 section 2.3 explicitly reject a list of busy files too. Their actual difference is the warning budget, not protection from shared files. A warning is not permission to claim, so two such answers really do withhold two good starts. Keep V3's strict accounting unless a different warning budget is agreed before collection; report review requests separately so their effect is visible.
8. **Warnings should not earn catch credit: conceded.** My round 1 already chose V1's stop-only rule. A matching warning does not prove a prevented start. This concession does not make warnings harmless on good work.
9. **More than 60 wasted starts needlessly ends the study: conceded.** Take V1's fixed-seed cap of 30 wasted cases and draw good cases from all claims, with both readers checking every drawn case. An unusually large wasted population is not evidence that the experiment is unsuitable.

## Updated assessment of V1 and V2
**V1 is strongest on stopping work that is not yet needed.** Its age rule, assignment-based claim time, delayed detailed collection and explicit closure of later deliverables improve the experiment without weakening its evidence. Its advocate's move to GitHub records also removes dependence on unmerged commits remaining locally. I accept the simpler path rule and separate scorer, but not the claim that a false warning cannot affect the verdict.

**V2 now supplies the best small operating structure.** It has conceded edited-text exclusions, merged branch-only coverage, missing test hashes, sample timing and the wasted-case cap. Its checked reading shortcut is enough for the six-case gate if the result stops claiming an exact period-wide count. Its plan fingerprint before collection and its three separate code files are better defaults than V3's single late freeze and shared runner.

**Two evidence cautions remain.** Dated commits retrieved from GitHub are candidate evidence, not proof of past branch membership. Also, both rebuttals allow special treatment of warnings caused by lost history, but a live read error must never be hidden under that exception. Keep historical unavailability, live-style read failure and an actual shared-file warning as distinct reported causes. None of the supplied documents verifies retrieval of abandoned pull request history.

## Split points
| Point | Best approach now | Reason, and what the merged spec should say in one sentence |
|---|---|---|
| C-002 (which issue paths count) | V2 | Shortened paths and proposed new files should not disappear merely because they are absent from the old tree; the spec should accept safe literal paths containing a slash, remove trailing line numbers, match a full changed path or slash-separated ending, reject unsafe paths, and keep unavailable historical text distinct from a successful extraction naming no file. |
| C-005 (a case whose past cannot be rebuilt) | V3 | Missing decision evidence must not select the easier cases; the spec should retain selected cases, mark only affected checks unknown, preserve independently proven stops, award unknowns no catch, count a non-claim answer on good work as a refusal, and report missing-history failures separately without replacements. |
| C-012 (freeze stages) | V2 | Its first fingerprint precedes collection, while V3's full evidence coverage supplies the needed checks; the spec should record the plan fingerprint before collection, then freeze code, tests, fixtures, labels, selected cases and all used evidence under an independently recorded manifest fingerprint before scoring and verify that original fingerprint and its files before and after the run. |
| C-015 (repeat runs) | V3 | Reordering exposes dependence on input order that identical repeats do not; the spec should score each case once, test that reordering case rows and pull request records leaves each case's answer unchanged, and report timing spread across cases. |
| C-016 (where the pass numbers live) | V2 | Its separate scorer is better than V3's combined runner without requiring a settings file; the spec should state the agreed numbers in the plan, implement them once as named scorer constants, and test every exact boundary, including odd denominators and zero missed waste. |
| C-017 (early stop output) | V1 | It explicitly closes later work rather than building a scorer the early failure does not need; the spec should hash the inventory, plan and labels when fewer than six wasted starts are confirmed, write counts and whether evidence or rarity caused the shortfall, mark unrun checks not measured, state that no full replay ran, close later deliverables and end in FAIL. |
| A-001 (files of pull requests closed without a merge) | V2 | GitHub collection avoids dependence on surviving local commits without proving complete historical access; the spec should first try collection on at least three closed unmerged pull requests, save retrieved commit and file evidence with its limits, and record unreadable or historically unproven files as unavailable rather than empty. |

## Changed positions on other points
- C-008 (how many claims are read): V2, previously V3. Accept the outcome-based shortcut, its 30 randomly checked presumed-good claims and full-reading fallback after one missed wasted label, plus two-reader review of every selected case; report the confirmed waste count as a minimum unless every candidate was read.
- All other choices outside the seven split points stay as in my round 1. In particular, I retain strict good-start refusal accounting, narrow folder exclusions and proof of historical branch membership.

Scope limit: I read only the six requested debate and comparison files and the three variants. No commands, code checks, historical retrieval or tests were run; the proposed evidence checks remain unverified.

## Scoring Matrix

Built from point-tally.md (an exact record of each advocate's final pick). Confidence: 90% unanimous, 72% majority, plus 5 when every losing advocate ended on the winning position.

| Diff Point | Level | Winner | Confidence | Evidence Summary |
|---|---|---|---|---|
| S-001 (Document shape) | L1 | V2 | 72% | Majority (picks: V1; V2; V2). Use short decision bullets: a words list, then each decision with its reason and rejected option, then work and risks. |
| S-002 (Deliverable cut) | L2 | V2 | 72% | Majority (picks: V1; V2, borrowing V1's hold on the scorer until labels pass; V2). Cut the work into separate collector, collection, decision and scorer slices with a separate collector proof, and hold back the scorer until the labels pass the early stop. The V2 wording includes "one collection", which clashes with the majority on C-013 (two collection rounds). |
| S-003 (Code files) | L2 | V2 | 95% | Unanimous (picks: V2 (round 2, was V1); V2; V2). Use three code files: `collect.py`, `preflight.py` and `score.py`. There is no extra rules file such as `pass_rule.json` and no combined runner. |
| C-001 (Side A extras) | L2 | V2 | 72% | Majority (picks: V2; V2; V3). Side A is the four code stops only (the item is a pull request, the issue is closed, it is assigned to somebody else, it has an open "blocked by" issue), there is exactly one side A, and the extra `out_of_date` number is not collected or reported. Side A keeps the live "warn and continue" behaviour when a blocker read fails. |
| C-002 (Which issue paths count) | L3 | V2 | 95% | Unanimous (picks: V2 (round 2, was V1); V2; V2 (round 2, was V3)). A path counts when it contains a slash, and it matches a changed file that equals it or ends with a slash followed by it. A trailing line number is removed first, and absolute paths, `..`, wildcards and web addresses are ignored. Unavailable historical text is kept distinct from a successful extraction that names no file (V3's condition). |
| C-003 (Folders left out of the overlap check) | L2 | V2 | 72% | Majority (picks: V2; V2; V3). All paths under `.dev/` are ignored and no other folder or file is left out, so `.claude/` is checked. A shared file gives "needs a look", never "skip", and no list of busy files is kept. |
| C-004 (Merged before T gives "close as fixed" when) | L3 | V1 | 95% | Unanimous (picks: V1; V1; V1). A pull request merged before T gives "close as fixed" only when it has a dated cross-reference and a closing word (close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved) directly before `#<N>` in pull request text not edited after T, and the issue was not reopened after the merge. A merged pull request known only by its branch name gives "needs a look", and if the date of the last text edit cannot be read, the closing words count only as a mention. |
| C-005 (Case whose past cannot be rebuilt) | L3 | V2 | 72% | Majority (picks: V2 (round 2, was V1); V2; V3). A case leaves the set only when its issue or timeline could not be read, and it is listed with its reason; no case is swapped for an easier one, and an issue edited after T stays in. A pull request's files are lost only when no commit dated before T remains; that gives "needs a look", which is not counted in the one-quarter hold limit but is counted beside the verdict. Any other lost fact gives "unknown" (unless another check already gave a stop), and neither answer earns a catch. |
| C-006 (Claim time T) | L3 | V1 | 95% | Unanimous (picks: V1; V1; V1). T is the claimer's last assignment event in the two hours before the first claim comment was created. If there is none, T is that comment's creation time (a later claim edits the comment, so only the creation time is trusted). |
| C-007 (Case unit and period) | L2 | V1 and V2 same position | 95% | Unanimous (picks: V2 (same as V1); V2 (same as V1); V2). There is one case per issue, taken at its first claim, and claims less than 7 days old at collection are left out. The collection date is written in the plan, any fixed cutoff gives way to the age rule, and the history starts on 2026-11-04 (about seven weeks, not two full months). |
| C-008 (How many claims are read) | L2 | V2 | 95% | Unanimous (picks: V2, keeping V1's sampling and cap; V2; V2 (round 2, was V3)). A claim is presumed good when a pull request from its own `issue-<N>` branch, created after T, merged, and the rest are read; 30 randomly chosen presumed-good claims are checked, and if even one is labelled wasted the filter is dropped and every claim is read. At the end of the labelling deliverable, with a saved seed, draw at most 30 wasted cases and draw good starts from all claims to reach 60, with both readers reading every drawn claim; report the wasted count as a confirmed minimum unless every candidate was read (V3's condition). |
| C-009 (Label questions) | L2 | V1 | 72% | Majority (picks: V1; V1; V3). Ask ordered questions and stop at the first yes: (1) did this claim's own work deliver, including finishing a pull request already open at T, where delivered means a merged pull request did at least part of the issue (good); (2) was it already on `integration` at T (wasted, already fixed); (3) did another pull request open at T deliver it (wasted, already covered); (4) did the work stop because of other work already open at T (wasted, stopped by other work); (5) otherwise neither, with one line saying why. Every wasted label needs dated evidence, and the result lists good starts where another pull request covering the issue was open at T, including own unfinished pull requests that side B would answer "skip". |
| C-010 (Extra pass rule line) | L3 | V1 | 72% | Majority (picks: V1; V1; V3). Add a fourth pass line: of the good starts side A let through, side B holds at most one quarter, not counting holds caused only by lost history, which are counted and shown beside the verdict. One quarter is a judgement, not a measured value, and the owner must approve it before the freeze. |
| C-011 (How the 60 seconds is measured) | L2 | V1 | 72% | Majority (picks: V1; V2; V1). A case's time is the sum of the recorded times of the GitHub reads a live check would need (issue, timeline, blockers, list of open pull requests, each pull request open at T) plus the decision, and the slowest case must take under 60 seconds with no model call. The result calls this a high estimate, not an observed past live check, and V3 asks that offline time also be reported separately. |
| C-012 (Freeze stages) | L2 | V2 | 95% | Unanimous (picks: V2 (round 2, was V1); V2; V2 (round 2, was V3)). The plan's hash is recorded before any collection. Before the scored run, a full manifest covering code (including the collector), every test file and made-up example, labels, selected cases, all used evidence and the list of raw evidence hashes is committed with its own separately recorded hash, and that original hash and its files are checked before and after the run. |
| C-013 (Collection in one or two rounds) | L2 | V1 | 72% | Majority (picks: V1; V2 (keeps one round); V1). Round 1 collects only the claim list and histories, and pull request details for the 60 cases are collected only after GO. The second round runs beside the decision function and scorer work, and it never happens if the early stop fires. |
| C-014 (Reader trial) | L2 | V2 | 95% | Unanimous (picks: V2; V2; V2). Start with a trial of 5 cases that a person also labels. If either reader differs from the person on 2 or more, stop and replace that reader with the person (the threshold is an assumption). |
| C-015 (Repeat runs) | L3 | V3 | 95% | Unanimous (picks: V3 (round 2, was V1); V3 (round 2, was V2); V3). The scored run evaluates each case once. A test shows that reordering the input rows (case rows and pull request records) changes no answer, and time spread is reported across the 60 cases. |
| C-016 (Where the pass numbers live) | L2 | V2 | 95% | Unanimous (picks: V2 (round 2, was V1); V2; V2 (round 2, was V3)). The pass numbers are written in `plan.md` and once as named constants in `score.py`, with no settings file. V3's tests on every exact limit check them, including odd denominators and zero missed waste. |
| C-017 (Early stop output) | L2 | V1 | 95% | Unanimous (picks: V1; V1 (round 2, was V2); V1 (round 2, was V3)). With fewer than 6 wasted starts, hash the plan, labels and claim list, and write result files that give the counts, say whether waste was too rare or not measurable (evidence or rarity), state that the full replay never ran, mark unrun lines "not measured: stopped early" (accepted by the owner in the plan) and end in FAIL. Close all later deliverables, including the scorer, and do not add a separate FAIL for having many wasted starts (the cap of 30 handles that). |
| X-001 ("Unknown" on a good start) | L3 | V2 | 72% | Majority (picks: V2; V2; V3). "Unknown" on a good start counts as a refusal, with no exception for lost history (a lost file list gives "needs a look" instead). All three advocates agree on "unknown"; V3 alone also counts "needs a look" as a refusal. |
| X-002 (A branch named `issue-<N>` alone, open at T) | L3 | V1 and V2 same position | 72% | Majority (picks: V1; V2; V3). An open pull request whose branch name contains `issue-<N>` with no further digit after N (followed by the end of the name or a hyphen) covers the issue and gives "skip", even without a written mention. Open means created at or before T and not merged or closed by T, drafts included, and the result lists every good start refused on a branch name alone. |
| X-003 (Is "needs a look" a catch on a wasted start?) | L3 | V1 and V2 same position | 95% | Unanimous (picks: V1; V2; V1). Only "skip" and "close as fixed" count as catches. "Needs a look" and "unknown" earn no catch, and the file check's flags on wasted and good starts are reported separately. |
| X-004 (Who the two readers are) | L2 | V2 | 95% | Unanimous (picks: V2; V2; V2). The readers are two small models of different families with no tools, each giving a label with dated evidence, after the 5-case trial. A person settles every split and checks every "wasted" label. |
| X-005 (Issue names no file) | L3 | V1 and V2 same position | 95% | Unanimous (picks: V1; V2 (same as V1); V1). Naming no file is a known fact, not a failed read, so the script goes on and does not answer "unknown" for it. The result counts these cases, and V3 applies the same rule when every named path is deliberately excluded. |
| X-006 (Files a pull request had changed by T) | L3 | V1 and V2 same position | 72% | Majority (picks: V1; V2; V3). Take files from the pull request's commits dated at or before T (V1's variant uses the author date and assumes a rebase keeps it), read from GitHub, without demanding proof of the past branch head. Skip merge commits (more than one parent) with a made-up test, and state in the result that a commit uploaded late can cause a false hold, so it can only make PASS harder and never earns a catch. |
| A-001 (Files of every pull request open at T can be obtained, including closed unmerged ones) | L3 | V2 | 95% | Unanimous (picks: V2 (round 2, was V1); V2; V2 (round 2, was V3)). Files come from each pull request's dated commits on GitHub, and the collector is first tried on at least 3 pull requests closed without a merge (that GitHub still returns them is unverified). A list that cannot be read is counted and gives "needs a look", never an empty list; V3 words this as recording unreadable or historically unproven files as unavailable, with their limits saved. |
| A-002 (Every claim comment marks a worker start) | L3 | V1 | 95% | Unanimous (picks: V1, plus a first question on whether work started; V1; V1). A claim comment proves a claim, not that a worker ran, so a claim with no sign of work (branch, commit, pull request or progress comment) is labelled "neither" with the reason "no worker start seen" and never counts as a good start. Claim-only records are told apart from evidenced starts before the counts are called worker-start counts. |
| A-003 (Later history records clearly enough why a start was wasted) | L2 | V2 | 95% | Unanimous (picks: V2; V2; V2). A wasted label needs dated evidence, and with fewer than 6 wasted starts the result says whether waste was too rare or not measurable. The neither, undecided or unresolved counts, both reader votes and the reasons stay visible beside it. |

Points won alone: V1 8, V2 15, V3 1. Shared by V1 and V2: 5.

## Convergence Assessment

- Points resolved: 29 of 29
- Alignment: 100%
- Threshold: 75%
- Status: BLOCKED_BY_INVARIANTS at the end of round 2.5, see below
- Unresolved points: none. Dissents that an advocate kept after round 2 are listed in point-tally.md under "Still disputed" (16 entries); the main ones are one or two collection rounds (C-013), whether a branch name alone proves cover (X-002), and whether commit dates prove what a pull request held at T (X-006).

### Fault-finding round

The fault-finder reported 27 findings in invariant-probe.md: 25 not handled, of which 12 are of high severity. A high finding that is not handled blocks convergence under the protocol.

One cause is an error of the orchestrator, stated plainly: the fault-finder was given consensus-summary.md, a summary written by hand that mislabelled several points and misstated the pass rule. point-tally.md replaces it. Several findings (for example the pass rule numbers, the claim time fallback, the guards on closing words and branch names) describe that faulty summary and not what the advocates agreed.

Handling: no round 3 exists at depth standard. Every finding gets a rule in refactor-plan.md, and after the merge a separate checker re-tests each finding against the merged text. Its verdicts are appended to invariant-probe.md, and any high finding still not handled is listed in return-contract.yaml under unaddressed_invariants.
