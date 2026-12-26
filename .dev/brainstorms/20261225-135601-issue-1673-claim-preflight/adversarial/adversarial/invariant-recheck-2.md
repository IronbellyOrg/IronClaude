# Second re-check

Words used here: "T" is the claim moment. "Side B" is the new script. A "hold" is the answer "needs a look". "Section" and "D1 to D8" (the eight deliverables) refer to `merged-output.md`.

| ID | Status | Proof or what is missing |
|----|--------|--------------------------|
| NEW-001 | CLOSED | Section 2.5: "Only a pull request's commit or file list that is unreadable gives 'needs a look'. Any other unreadable or incomplete list ... gives 'unknown'". Section 2.8 and the D5 test "a failed pull request list read: unknown, not needs a look" agree. |
| NEW-002 | CLOSED | Section 6, time per case: "one read of the list of open pull requests, and one file list read for each pull request that was open at T ... the collector times the two live calls separately". A smaller gap in the same list is C2-004. |
| NEW-003 | CLOSED | Section 2.4: "A plain mention from a pull request that was merged or closed by T gives nothing", with the matching D5 test. It leaves one overlap with the branch-name rule, see C2-002. |
| NEW-004 | CLOSED | Section 2.6: a drawn claim whose final label is not "good" "is skipped, does not count toward the 60, and the next claim in the seeded order is taken". |
| NEW-005 | CLOSED | Section 2.6: "the number of the delivering pull request, which is saved in `labels.jsonl`". How D6 then uses it is C2-001. |
| NEW-006 | CLOSED | Section 2.6: a reader that gets a made-up history wrong "is swapped under the same rule", and "If no allowed pair passes, the experiment ends in FAIL". The route it names does not fit, see C2-003. |
| NEW-007 | CLOSED | Section 2.6: "one fixed case file per claim, built by the collector in round 1", with its contents listed, and D2 "builds the reader case files". One limit remains: only `integration` commits whose message carries the issue number are shown, so a fix committed under another number is visible to readers only if a comment or close reason says so. |
| NEW-008 | CLOSED | Section 4 and D1: `plan.md` holds sections 1, 2, 3, 5 and 6, "the case rules of this section" and "the early stop rule of D4". |
| NEW-009 | CLOSED | Section 5: "A rerun keeps the original collection date and claim list, keeps the labels of claims whose collected history is unchanged, has the others read again, and redoes the draw from the same seed." |
| NEW-010 | CLOSED | Section 2.5 lists "assigned, unassigned" and says assignment at T "is rebuilt from both"; D2 tests "an assigned and then unassigned person is not assigned at T". |

## New contradictions

| ID | Severity | The two places | The one rule that closes it |
|----|----------|----------------|-----------------------------|
| C2-001 | HIGH | Section 6 definitions: a "refused good start" is side B answering "skip", "close as fixed" or "unknown". D6 test: "a good start whose delivering pull request was created before T counts as refused", with no condition on side B's answer. Section 6 also says such a case "is answered 'skip' by the branch rule", which is true only if the pull request's branch name or closing word names the issue. If it only mentions the issue, side B answers "needs a look" or "claim": section 6 says not refused, the D6 test says refused. Only one refusal is allowed, so the verdict can flip. "Created before T" (D6) is also not the same as "open at T" (section 6 and open decision 6). | A good start counts as refused only by side B's answer; "finished an already open pull request" is a label on the case (delivering pull request open at T) that never turns "claim" or "needs a look" into a refusal, and decides only, per open decision 6, whether a refusal of that case counts. |
| C2-002 | MEDIUM | Section 2.4: "A plain mention from a pull request that was merged or closed by T gives nothing." Same section and step 6: "A merged pull request known only by its branch name gives 'needs a look'." A merged pull request on an `issue-<N>` branch whose text says "part of #N" without a closing word is both readings, so it gets "claim" under one and a hold under the other. The same applies to a merged pull request with a closing word when the issue was reopened afterwards (the D5 test says only "no close as fixed"). Holds on good starts count toward pass line 5. | A merged pull request whose branch carries `issue-<N>` and that does not meet the three "close as fixed" conditions gives "needs a look", whatever its text or cross-reference says. |
| C2-003 | LOW | Section 2.6: with no passing reader pair the experiment ends in FAIL "by the early-stop path of D4". D4 early stop: "every remaining claim is read" first, then the counts are reported and the labels are hashed. With no passing pair nobody can read the claims, and there are no counts. The verdict (FAIL) is still clear. | With no passing reader pair, skip the reading step: hash the plan, the claim list and any trial labels, mark every pass line "not measured", and end in FAIL. |
| C2-004 | LOW | Section 6 times "the GitHub reads a live check would make" but lists only the issue, timeline, blockers, open pull request list and open file lists. Section 2.4 also needs, live, the text of merged pull requests (for "close as fixed") and last text edit times. The time is therefore not the "high estimate" the section calls it, though a few extra reads are unlikely to reach 60 seconds. | Add to each case's time one recorded read for each pull request the issue timeline cross-references, covering its text, state and last edit time. |

What I checked: the whole specification against sections 1 to 6; the hours (3 + 8 + 3 + 6 + 4 + 4 + 2 + 2 = 32, and D5 to D8 = 12); the pass-line limits in the D6 tests (3 of 6, 4 of 7, and 10 holds of 40 or 43 good starts all add up); the order of deliverables (none needs something a later one produces); and the D2, D5 and D6 test lists against the rules they test.

## Verdict

FAIL (one HIGH item open: C2-001, the D6 test counts a refusal by the pull request's age instead of by side B's answer; NEW-001 to NEW-010 are all closed).
