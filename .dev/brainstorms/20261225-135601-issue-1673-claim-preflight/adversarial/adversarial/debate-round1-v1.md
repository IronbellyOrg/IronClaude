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
