# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | Claim time T is "the GitHub assignment event of the first claim". This assumes such an event always exists and sits next to the claim; the agreed rule has no time window and no fallback, so a missing event leaves T undefined and an earlier assignment by hand moves T days back. | UNADDRESSED | HIGH | consensus-summary.md C-004. variant-1-opus-architect.md 2.5 had a two-hour window and fell back to the comment's creation time; both limits were dropped. |
| INV-002 | state_variables | A fixed seed is assumed to give the same 60 cases. The draw also depends on the order of the input list, and no sort key is fixed. The only reordering test covers scoring, not the draw. | UNADDRESSED | MEDIUM | consensus-summary.md C-011 and C-015. variant-1-opus-architect.md 2.6 step 3 names the seed but no sort key. |
| INV-003 | state_variables | The 60 second rule assumes per-read times are saved during the one collection. The consensus has no time rule at all and only says the replay reads saved evidence, so the times may never be recorded and the required line cannot be measured afterwards. | UNADDRESSED | HIGH | consensus-summary.md A-003 and "Other agreed content" (no time line). diff-analysis.md C-011 was debated (two advocates for variant 1 in round 1) and is missing from the summary. issue-body.md Pass rule requires under 60 seconds and no model call. |
| INV-004 | state_variables | The plan hash taken before any collection is assumed to stay valid. The collection is also where GitHub assumptions are first checked and where the reader trial may change instructions, and no rule says how the plan is amended. Nothing requires the manifest or its own hash to be committed, so a regenerated manifest would pass the check. | UNADDRESSED | MEDIUM | consensus-summary.md C-012 and C-009. variant-1-opus-architect.md deliverables 2 and 3 expect plan changes. debate-round2-v2.md split point C-012 ("committed with its own hash") is not in the summary. |
| INV-005 | state_variables | The decision code is assumed to be written without sight of real labels or cases, and nobody is assumed to run either side on a real case before the freeze. Neither rule is in the consensus, and the text-matching rules inside the collector run on real cases before the freeze. | UNADDRESSED | MEDIUM | consensus-summary.md (no such rule). variant-1-opus-architect.md section 4 last rules and variant-2-sonnet-refactorer.md D5 and section 4 both had them. |
| INV-006 | state_variables | Saved evidence is assumed unchanged between the freeze and the end of the run, and the replay is assumed to read nothing else. Checked: the full list is hashed and checked before and after, and the replay calls no model and no network. | ADDRESSED | LOW | consensus-summary.md C-012 and A-003. |
| INV-007 | guard_conditions | The first label question, "is there evidence that work started, else neither", assumes a wasted start leaves a branch, commit, pull request or comment. A worker who finds the issue already fixed or covered may stop and leave nothing, so the clearest wasted starts are labelled neither, which pushes the count under 6. | UNADDRESSED | HIGH | consensus-summary.md C-010. debate-round1-v1.md Shared assumptions A-002 proposed the question with no test against silent stops. |
| INV-008 | guard_conditions | The consensus says a merged pull request that closes the issue or carries its number in the branch name counts as "already fixed". All three advocates agreed the opposite for the branch name alone (needs a look, because one issue can need several pull requests), and the condition "issue not reopened after the merge" is gone. A second, needed claim would be refused. | UNADDRESSED | HIGH | consensus-summary.md C-006. Against it: variant-1-opus-architect.md 2.4; debate-round1-v1.md C-004; debate-round1-v2.md C-004 and concession 2; debate-round1-v3.md C-004. |
| INV-009 | guard_conditions | "Closes it" and "branch name carries the issue number" assume the guards that make them safe. The summary drops the dated cross-reference, "text not edited after T", the digit boundary (issue-16730 must not match 1673) and the same-repository check. Later-edited pull request text could then produce a stop from later knowledge. | UNADDRESSED | HIGH | consensus-summary.md C-006 and X-001. variant-1-opus-architect.md 2.4 and deliverable 4 tests; variant-3-haiku-qa.md decision 4. |
| INV-010 | guard_conditions | "Predicted files come only from the issue text as it stood at T" assumes an old copy of the text exists. For an edited issue it may not; the general rule then turns the lost fact into unknown, and unknown on a good start is a refusal. The earlier agreement was to keep such cases and use today's text for warnings only. | UNADDRESSED | HIGH | consensus-summary.md C-003, C-005, C-007. debate-round1-v2.md concession 1; debate-round1-v1.md weakness V2 number 2; variant-1-opus-architect.md 2.5. |
| INV-011 | guard_conditions | "Commit date" is assumed to survive a rebase. The committer date does not and the author date usually does, and the rule does not say which. With the committer date, a rebase after T leaves "no commit from before T" for the whole pull request. | UNADDRESSED | MEDIUM | consensus-summary.md X-006 and C-005. variant-1-opus-architect.md 2.5 says author date (marked as an assumption). |
| INV-012 | guard_conditions | Labelling assumes a rule for reader disagreement, a named person, and a pass mark for the 5-case trial. The consensus has none of the three, and if a failed reader is replaced by the person, that person is both a reader and the checker. | UNADDRESSED | MEDIUM | consensus-summary.md C-008 and C-009. variant-1-opus-architect.md 2.6; variant-2-sonnet-refactorer.md 2.6 (person settles splits, 2 or more misses fails a reader). |
| INV-013 | count_divergence | The consensus pass rule says at least two thirds of missed wasted starts, and no more refused good starts than side A. The issue, the seed brief and all three variants say at least half and at least 3, and at most 1 refused good start. No debate point proposes the change. The minimum of 3 catches, the 60 second limit and "calls no model" are gone. | UNADDRESSED | HIGH | consensus-summary.md "Other agreed content", first bullet. issue-body.md Pass rule; seed-brief.md Constraints; variant-1 section 5; variant-2 section 6; variant-3 "Freeze and pass rule". A text search of the brainstorm and issue folders finds "two thirds" only in the summary. |
| INV-014 | count_divergence | "Or equals side A where side A caught all" passes the catch line with nothing caught when side A missed no wasted start. The minimum of 6 counts all wasted starts, not the ones side A missed, so it does not prevent this. | UNADDRESSED | HIGH | consensus-summary.md C-017 and "Other agreed content". variant-3-haiku-qa.md pass rule: "A zero denominator cannot pass the three-case requirement." |
| INV-015 | count_divergence | "No more than one quarter of the good starts" assumes an agreed denominator (all good starts, or those side A let through), an agreed rounding, and whether exempt holds leave the denominator too. A hold with two causes (lost history and a real shared file) has no rule for which count it joins. | UNADDRESSED | MEDIUM | consensus-summary.md "Other agreed content" and C-005. variant-1-opus-architect.md section 5 line 4 counts only good starts side A let through. |
| INV-016 | count_divergence | "Fewer than 6 confirmed wasted starts" ends in FAIL while most presumed-good claims are unread. The confirmed number is only a minimum, and 30 clean checks do not show the unread claims hold none, so the FAIL "too rare" can be false. | UNADDRESSED | HIGH | consensus-summary.md C-008, C-017 and the "reported as a minimum" bullet. debate-round2-v2.md point 5 argues only that no false PASS results, not that no false FAIL results. |
| INV-017 | count_divergence | "29 of 29 debated points" assumes the summary's table is the debated list. Its ids do not match diff-analysis.md, case unit with the 7 day age rule and the time measure have no row, and the "same reason" catch rule is credited to variant 2, which argued that matching reasons would need judgement. A merged spec written from this table would omit and invent rules. | UNADDRESSED | HIGH | consensus-summary.md table rows C-003 to C-017, X-001, X-004, A-002, A-003 against the diff-analysis.md tables with the same ids. debate-round1-v2.md X-003. |
| INV-018 | collection_boundaries | Every list from GitHub is assumed complete. A cut-off list of open pull requests, commits or changed files (page limits) reads as "no overlap" and gives "claim". Only an unreadable list is handled, not a partial one. | UNADDRESSED | MEDIUM | consensus-summary.md A-001. variant-3-haiku-qa.md deliverable 2 had a failing test for an incomplete page; it was not carried over. |
| INV-019 | collection_boundaries | An empty file collection is assumed to mean one thing. It can mean the issue names no path, all named paths are under .dev/, or every commit of a pull request was a skipped merge commit. The summary calls the first "no overlap found", which hides that nothing was compared, and does not say whether an unreadable pull request list still warns when the issue names no file. | UNADDRESSED | MEDIUM | consensus-summary.md X-005, C-014 and the merge commit bullet. debate-round1-v1.md X-005 and variant-2 2.2 ("file check not run", counted). |
| INV-020 | collection_boundaries | The sample assumes at least 30 good starts, at least 30 presumed-good claims and no case leaving. No rule covers fewer than 60 cases, or a case leaving that takes the wasted count from 6 to 5 after GO. | UNADDRESSED | MEDIUM | consensus-summary.md C-005, C-008, C-011, C-017. variant-3-haiku-qa.md (unsuitable sample is FAIL) and variant-1 deliverable 6 ("or fewer with the reason") disagree. |
| INV-021 | collection_boundaries | Awkward pull request records: reopened pull requests, those closed without a merge, and unreadable file lists. Checked: open intervals are replayed, at least 3 unmerged ones are tried first, and an unreadable list is counted and warns. | ADDRESSED | LOW | consensus-summary.md A-001 and the reopened pull request bullet. |
| INV-022 | interaction_effects | Stop-only credit plus the same-reason rule assumes side B can stop each kind of wasted start. It has no stop for "stopped by other work" (a shared file only warns, and blockers are already side A's), and it stops "already fixed" only through a matching merged pull request. If over a third of missed wasted starts are of the first kind, two thirds is impossible. | UNADDRESSED | HIGH | consensus-summary.md X-003, X-004, C-006 and the pass rule. variant-1-opus-architect.md 2.3 and section 3 question 4. |
| INV-023 | interaction_effects | A claim made to finish one's own or another's open pull request is labelled good, but the branch name rule answers skip. With no more refusals than side A allowed, one such case fails the experiment. The summary lists branch-name refusals and does not say how they count. | UNADDRESSED | MEDIUM | consensus-summary.md X-002 and pass rule. variant-1-opus-architect.md section 3 question 1; debate-round1-v1.md concession 10. |
| INV-024 | interaction_effects | Two collection rounds assume labels need only the first, cheap inventory. The filter and the readers need pull request history for every claim before any case is selected, and another agreed rule says the collection is run once. | UNADDRESSED | MEDIUM | consensus-summary.md C-008, C-013 and A-002. variant-1-opus-architect.md deliverables 2 and 6 (pull request details come only after labelling). |
| INV-025 | interaction_effects | Leaving "no commit from before T" holds out of the quarter limit assumes they are rare. One such pull request marks every case made while it was open, so the limit can be met while most good starts are held. | UNADDRESSED | MEDIUM | consensus-summary.md C-005 and the hold limit bullet. debate-round1-v1.md concession 9. |
| INV-026 | interaction_effects | The wasted count, the 30 presumed-good checks and the case draw are assumed to stay consistent in order. Good starts drawn from all claims are read during the draw and may turn out wasted, and no rule says whether that forces full reading, changes the count or reopens an early stop. | UNADDRESSED | MEDIUM | consensus-summary.md C-008, C-011, C-017. variant-1-opus-architect.md 2.6 step 3. |
| INV-027 | sufficiency_challenge | Claim probed: the consensus design alone gives a trustworthy PASS or FAIL. It is false if side A missed no wasted start (PASS with no catch), or if one good start was a claim to finish an open pull request (FAIL whatever the script is worth), or if silent stops were labelled neither (FAIL as too rare). | UNADDRESSED | HIGH | Gate by gate. Script answer: claim and skip reachable, a shared file can only warn. Labels: not shown passable, the files read give no count of wasted starts and INV-007 removes some. Case selection: likely passable (374 claimed issues for 60 cases), draw order unfixed. Same reason: reachable for "covered", not for "stopped by other work" (INV-022). Good starts at side A level: not shown, any one unknown or branch refusal fails. Hold limit: not shown, no overlap rate measured. Freeze: passable if the plan never needs amending (INV-004). Sources: consensus-summary.md, seed-brief.md Known Context. |

## Proposed handling

INV-001: T is the claimer's last assignment event in the two hours before the first claim comment, otherwise the comment's creation time, and a fact dated exactly at T counts as known.

INV-002: Before the seeded draw, candidates are sorted by claim time and then issue number, and a test shows that shuffling the input gives the same 60 cases.

INV-003: The collector records the time of each read, a case's time is the sum of the reads a live check would need plus the decision, and every case must be under 60 seconds with no model call.

INV-004: A plan change before the first scored run is a new commit with a dated reason and a new plan hash, and the manifest and its own hash are committed before that run.

INV-005: The decision code is written from the plan and made-up examples without opening labels or cases, neither side runs on a real case before the freeze, and the collector's text rules are frozen as part of side B.

INV-007: A claim is labelled neither for "no work started" only when no record shows that the work was already fixed, covered or blocked at T.

INV-008: A merged pull request gives "close as fixed" only with a dated cross-reference, a closing word and no later reopening; a merged one known only by its branch name gives "needs a look".

INV-009: A closing word counts only with a dated cross-reference from the same repository and text not edited after T, and a branch match requires `issue-<N>` followed by the end of the name or a non-digit.

INV-010: An edited or undated issue text is used as it is today, marked "may be later", can only produce "needs a look", and never makes the answer unknown.

INV-011: The rule uses the author date and the result states that a late upload of an earlier-dated commit can only add a warning.

INV-012: A named person who is not one of the two readers settles every split (unsettled cases are "undecided" and left out), and a reader that differs from the person on 2 or more of the 5 trial cases is replaced by another small model.

INV-013: The pass rule is the issue's own (at least half of missed wasted starts, rounded up, and at least 3; at most 1 refused good start; under 60 seconds; no model call; at least 6 wasted starts), with the quarter hold limit as the one proposed addition that the owner must approve.

INV-014: The catch line needs at least 3 catches in every case, so fewer than 3 missed wasted starts cannot pass.

INV-015: The hold limit is one quarter, rounded down, of the good starts side A let through, and a hold is exempt only when the answer would be "claim" without the lost fact.

INV-016: Before an early FAIL for fewer than 6 wasted starts, every remaining claim is read.

INV-017: Rebuild the consensus table from the ids and topics in diff-analysis.md, give rows to the case unit with its 7 day age rule and to the time measure, and drop the "same reason" rule unless the debate record shows it was adopted.

INV-018: Every list is read to its last page, and a list that hits a limit or cannot be shown complete counts as unreadable.

INV-019: The result reports "files not compared" with its reason apart from "no overlap", and the plan states whether an unreadable pull request file list warns when the issue names no file.

INV-020: With fewer than 60 labelled cases all available ones are scored and the shortfall is reported, and if fewer than 6 wasted cases remain in the scored set the verdict is FAIL.

INV-022: Every pass line is computed on stops alone without matching reasons (mismatched reasons are listed), and catches and misses are also reported per kind of waste.

INV-023: The plan states before labelling that a claim made to finish an already open pull request is listed as its own kind and is not counted as a refused good start.

INV-024: The first round collects the full dated history, including pull request times, branches and cross-references, for every claim; only per-commit file lists wait for the second round, and "run once" reads "once per round".

INV-025: The result reports how many good starts carry an exempt hold, and if they exceed one quarter of the good starts the hold line is "not met".

INV-026: Any wasted label found during the draw on a presumed-good claim forces full reading, and the draw starts again from the same seed.

INV-027: Before the freeze, the plan gives for each pass line a made-up case set that passes it and one that fails it, and the result says "not testable" for a kind of waste that side B has no stop for.

## Summary

- **Total findings**: 27
- **ADDRESSED**: 2
- **UNADDRESSED**: 25
  - HIGH: 12
  - MEDIUM: 13
  - LOW: 0

## Re-check after the merge

The table above was written against consensus-summary.md, a hand-written summary that is now marked superseded because it mislabelled points and misstated the pass rule. An independent checker then tested every finding against the merged text (invariant-recheck.md):

- ADDRESSED: 27 of 27 (each with a quoted rule from the merged text).
- UNADDRESSED: 0 (HIGH 0, MEDIUM 0, LOW 0).
- New findings from the same pass: 10 (HIGH 2, MEDIUM 7, LOW 1). Each was fixed in the merged text; the fixes are listed in merge-log.md under "Fixes after the merge", and a second checker tested them (invariant-recheck-2.md).

Gate result: no finding of high severity remains unhandled, so convergence is not blocked.
