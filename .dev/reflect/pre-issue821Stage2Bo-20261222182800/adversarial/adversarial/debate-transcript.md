# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (Round 1 advocate statements, Round 2 rebuttals), plus Round 2.5 invariant probe
- Convergence achieved: 88.9% on diff points (16 of 18) after Round 1 and again after Round 2; the invariant gate then blocked convergence until two HIGH items were resolved (see below)
- Convergence threshold: 80%
- Focus areas: correctness, coverage, deviation-classification
- Advocate count: 2 (sonnet class; scoring passes and the probe ran on opus, the merge on sonnet)

## Round 1: Advocate Statements

### Variant 1 Advocate (reviewer 1 card, analyzer lens)

#### Round 1 advocate statement: variant 1 (reviewer 1, analyzer lens)

##### Position summary

Variant 1 finds the defects that matter most for the thing the source says is at risk: a second launch, a lost launch guard, and hidden coordinator work (source.md:21). Variant 2 verified the surrounding tests carefully but passed the task order and the retention clock without comment. I defend variant 1's findings R1-F1 to R1-F4 and admit that R1-F5 is narrow and that the grades on R1-F3 and R1-F2 are arguable. I also concede that variant 1 wrongly dismissed card finding F-08.

Method: I read the plan, source.md and the code. I ran no tests (A-002).

##### Steelman of variant 2

Variant 2 is a QA pass that checks the plan's claims against the files and reports only what it confirmed. It found the one defect both cards agree on (R2-F1). It then checked the other PR 1611 cycle tests and found they stay green. It checked that `StoreDoc` keyword constructions survive a defaulted last field. It found a real gap in Task 1's test list: `tests/issue_watch/test_dispatch.py` is not named, though the criterion says it covers `dispatch.py` (plan:41). It also noticed that the design-doc lines at `docs/designs/issue-watcher.md:486-487` ("claimed: terminal", reset as the only exit) and `:125` stay unchanged because Task 11 says "No other line of either document changes" (plan:189). It also correctly says the owner decides where the completion record lives (source.md:20), and the plan does not flag that choice (plan:20 flags only the three constants).

##### Strengths claimed

1. R1-F1 is verified. Test `...warns_and_exits_as_before__w13` seeds tombstone 600 and claimed 500 at limit plus 1 byte (test_cycle.py:10659, helper at :10559-10590, claimed entries are 2 days old so only the tombstone compacts). The tombstone becomes a row at once (plan:20, :68). The file drops under the limit, so `saved > LIMIT` (:10667) and `entries == before` (:10669) both fail, against plan:123 "tests unchanged".
2. R1-F2: `_candidates` reads `self.doc.entries.get(n)` (cycle.py:1348), so an issue with only a row looks new. The transitions agree: `fail`, `mark_pending` and `mark_claimed` accept "no entry" (record.py:622, :657, :885). Task 7 depends on Task 6 (plan:127) although it needs only Task 2's `rehydrate`. Swapping the order costs nothing and removes the unsafe interim state. Variant 2 checked that the edges exist, not that their direction is safe.
3. R1-F3: Task 3 sets `since=entry.updated_at` with no upper bound on age (plan:68). Task 4 evicts when `now - row.since >= 365 days` in the same call (plan:85). A tombstone or claim older than a year is compacted and evicted in one commit, so it never gets row-form protection.
4. R1-F4: source.md:25 and :36 require that the coordinator "can still find claimed work". The plan removes compacted claims from `claims()` (discover.py:216-228 iterates `doc.entries` only), and Task 10 pins that disappearance. Plan:22 admits it, but an admitted contradiction of the stated requirement is still a contradiction.
5. R1-F5 is real for one verb: `mark_retry_closed` needs state `unknown` (record.py:787), so plan:54 cannot hold for it.

##### Weaknesses identified in variant 2

1. "The Depends on chains are correct" is true about edges and misses the safety effect of their direction (strength 2).
2. It is silent on C-003 and C-004 although it cites plan:68 and :85 for R2-F2.
3. R2-F2 cites the label "D-14" (a label from an outside document, not found in `docs/`; my grep of `docs/` found none). The true issue, stale lines 486-487 and :125, is the same as the card's F-11 Note, which variant 1 already confirmed. Medium is generous.

##### Concessions

- R1-F5 covers only `mark_retry_closed`. The plan's named test uses `mark_claimed`, and `fail`/`mark_pending` accept a row-only issue. It is closer to Medium than Blocking.
- R1-F3 depends on whether "a year" counts from finishing (updated_at) or from compaction. Plan:20 supports the first reading, so Blocking (Safety) is over-graded. I defend it as High, with the fix `since = now` at compaction.
- R1-F2 exists only between tasks of one PR. It is Blocking only if tasks are committed or run live separately. I defend it as High.
- Variant 1 rejected card F-08 wrongly. `_resolve` uses a kept prompt line when `launch_prompt` is None (discover.py:126, :131-140), and production keeps one at every launch (`_remember_prompt`, cycle.py:2328). A rehydrated claim with a kept line is listed as `governed` or `unadopted`, not `report`, so Task 10's "listed as a report row" overclaims. Card F-08 stands.
- Variant 1 has nothing on the unnamed schema pins, the gate logs or the unowned decision.

##### Shared assumptions

- A-001: QUALIFY. Taking the 30 and 365 day values as the plan's design is fine. R1-F3 and R1-F4 are not about those values but about the plan contradicting its own Goal and source.md:25, which owner-reviewable labels do not cure.
- A-002: ACCEPT. Neither of us ran tests. My reading of test_cycle.py:10659-10669 is a code read, not a run, and implement will confirm it.
- A-003: QUALIFY. The source itself ranks second launch, hidden coordinator work and day-cap drift as the risks (source.md:21), so launch safety outranks the rest for shipped behaviour. A state that exists only between tasks of one PR deserves High, not automatically Blocking.

##### Per-point positions

| Point | Better | Confidence | Evidence |
|---|---|---|---|
| S-001 | V1 | 60 | Safety findings are real; grades on F2/F3 over-high |
| S-002 | V2 | 55 | V2's rulings rest on more checked tests |
| S-003 | Neither | 50 | Form only |
| C-001 | Both | 95 | Verified: test_cycle.py:10659-10669 vs plan:123 |
| C-002 | V1 | 85 | cycle.py:1348, record.py:622/657, plan:127 |
| C-003 | V1 | 65 | plan:68, :85; grade arguable |
| C-004 | V1 | 65 | source.md:25/36, discover.py:216-228 |
| C-005 | V1 | 70 | record.py:787; narrow, one verb |
| C-006 | V2 | 70 | Not verified by me; V1 silent |
| C-007 | V2 | 60 | Not verified by me; V1 silent |
| C-008 | V2 | 75 | Only Task 12 names `./artifacts/`; no task writes logs |
| C-009 | V2 | 65 | discover.py:131-140 shows V1's rejection is wrong |
| X-001 | V1 | 80 | Same as C-002 |
| X-002 | V2 | 60 | V1 did not examine; issue-watcher.md:125, :486-487 stay |
| X-003 | V2 | 65 | source.md:20 gives location to owner; plan:20 omits it |
| U-001 | V1 | 70 | Narrow but real |
| U-002 | V1 | 75 | Launch-safety reading holds |
| U-003 | V2 | 80 | plan:41 omits test_dispatch.py; low value |
| U-004 | V2 | 55 | Real gap, Note-level overlap with F-11 |
| U-005 | V2 | 70 | Useful negative checks |

### Variant 2 Advocate (reviewer 2 card, qa lens)

#### Round 1 statement: advocate for variant 2 (reviewer 2, opus class, qa lens)

##### Position summary

Variant 2 is the better-calibrated card; variant 1 is the better-covered card. Both agree on the one finding I could prove by reading (Task 6 cannot keep the PR 1611 tests "unchanged": the test at tests/issue_watch/test_cycle.py:10659-10669 seeds tombstone 600, runs a complete empty discovery read, and asserts `entries == before`, which compaction breaks). Variant 1 found four more real defects that variant 2 missed (C-002 to C-005), but it graded all of them Blocking. After reading the code, I rate them Medium to High. Variant 2 found a recorded-decision gap (X-002) and a schema-pin gap (C-006) that variant 1 missed. A merged review needs the union, with variant 2's grades.

##### Steelman of variant 1

Its strongest form: the source says "do not drop a protected record just to hit a byte target" (source.md:21) and the coordinator "can still find claimed work" (source.md:25, :36). The plan (a) saves rows one task before the reader that turns them back (plan:110, :127), (b) can evict a row in the same call that created it (plan:68, :85), and (c) removes old claimed entries from the coordinator's list on a 30-day proof the source itself calls weaker (source.md:20). Variant 1 reads the plan against the safety property, not against its own tests, and it cites exact lines. Its calibrated score (0.84) beats mine (0.76), and its checks on the migration chain and the daily count are sound.

##### Strengths claimed

1. Every variant 2 citation I re-read holds: record.py:906, :916-920, :923-974, :977-991 and cycle.py:2150-2179 match the plan. Variant 2 also confirmed that the other PR 1611 cycle tests stay green, which variant 1 never tested.
2. C-006 holds. test_record.py pins schema 3 at :185, :467, :566, :2464, :2469 and :2499. Task 1 names only :133/:136, :482 and :1823 (plan:35). Task 1's own pytest run would catch them, but the plan hides the work.
3. X-002 holds in substance. source.md:49 quotes "Only `reset_entry` removes `abandoned`/`unknown`". The plan removes tombstones through `compact_store` and eviction (plan:68, :85). Task 11 changes "no other line" (plan:189), so the diagram at issue-watcher.md:486 and the reset row at :125 ("entry not abandoned/unknown") go stale.
4. Variant 2's grades stay inside what the code proves. It graded only the unprovable-as-written acceptance line Blocking.

##### Weaknesses identified in variant 1

1. C-002 is real but over-graded. The unsafe state exists only between two tasks of one unmerged plan. `_candidates` reads `self.doc.entries.get(n)` (cycle.py:1348), so a row-only issue looks new; but nothing ships between tasks. The right fix is cheap: Task 7 needs only Task 2 (rehydrate), not Task 6 (plan:127). That is Medium (ordering), not Blocking (Safety).
2. C-003 is real but the plan discloses it. Task 4 calls eviction "the accepted loss of this plan" (plan:85) and Task 12 repeats it. `since` copies `updated_at` (plan:68), so an idle 400-day entry is compacted and evicted in one call only while the file is still over 1 MiB. It needs absence from a complete read. Medium (Decision).
3. C-005 reads plan:54 too widely. A row-only issue has no entry (plan:21 invariant), so `mark_retry_closed` refuses it (record.py:787). But the line tests `_with_entry`'s defensive drop, which a hand-built document with both an unknown entry and a row can satisfy. Medium (acceptance wording), not Blocking.
4. C-009: the rejection is half right. Task 10's test (plan:174) covers an entry with no kept prompt. But plan:178 says unconditionally "listed as a report row". With a kept prompt line and `launch_cwd` None, `_resolve` returns the kept line (discover.py:131-140), and `_classify` gives `governed` or `unadopted` with `ready=False` (discover.py:157-183). The card finding F-08 survives as Medium on the acceptance line.
5. Five Blocking grades of five findings leave no signal. Its R1-F4 asks for a change the plan already puts to the owner (plan:20, :22).

##### Concessions

- Variant 2 never ruled on F-03, F-04, F-05, F-08, F-10, F-11, F-14. Its "Depends on chains are correct" (X-001) is wrong in spirit: the chain is acyclic but unsafe in order.
- R2-F2 cites issue-watcher.md:486 and :125 as lines that "state D-14". I grepped docs/designs for "D-14" and found no match, so the label is not there; only the rule is.
- R2-F1 mixes grade and category, as the calibrator said. Variant 2 also never checked whether `validate` accepts a claimed entry with `consumed_at` after `updated_at`.
- Neither card saw that `status` counts states from `entries` only (cycle.py:2548-2549), so compacted claimed entries leave those counts too. I did not grade this.

##### Shared assumptions

- A-001: QUALIFY. The plan makes the owner decision itself (plan:20) and calls it conservative; a reviewer must still test whether a 30-day-plus-absence proof is the weaker proof that source.md:20 warns about. F-04 and F-05 depend on that test.
- A-002: ACCEPT. Both cards read code and ran nothing; so did I. The runtime claims in C-002, C-005 and C-009 are code-path reads, and I checked them against the lines cited. F-01 is checkable by reading test_cycle.py:10659-10669.
- A-003: QUALIFY. Launch safety does outrank the rest, but "Blocking (Safety)" needs a path that ships. C-002 does not ship, and C-003 is a disclosed trade-off with a precondition.

##### Per-point positions

| Point | Better | Conf. | Evidence |
|---|---|---|---|
| S-001 | V1 on coverage, V2 on grading | 55% | V1 found 4 more defects; its grades exceed the code (see C-002, C-003, C-005) |
| S-002 | Tie | 90% | Each ruled on 8 of 15; the union covers all 15 |
| S-003 | Tie | 95% | Same sections |
| C-001 | Tie | 95% | test_cycle.py:10659-10669 |
| C-002 | V1 | 65% | cycle.py:1348, plan:127; real, grade Medium |
| C-003 | V1 | 70% | plan:68, :85; real, disclosed at plan:85, Medium |
| C-004 | V1 | 65% | source.md:25, plan:22, discover.py:216-228; real, plan flags it for the owner |
| C-005 | V1 | 55% | record.py:787, plan:54; real wording defect, Medium |
| C-006 | V2 | 85% | test_record.py:185, :467, :566, :2464, :2469, :2499 vs plan:35 |
| C-007 | V2 | 60% | Not re-read by me; plan:116 pairs tests, claimed pair may compact nothing |
| C-008 | V2 | 70% | plan:204 cites `./artifacts/` logs no task writes |
| C-009 | V1 on the test, V2 on the finding | 60% | discover.py:131-183 vs plan:174, :178 |
| X-001 | V1 | 65% | V2's "chains correct" misses the order risk; severity Medium |
| X-002 | V2 | 70% | source.md:49, plan:189; label absent from docs (grep) |
| X-003 | V2 | 60% | source.md:20 gives record location to the owner; plan decides silently at plan:20 |
| U-001 | V1 | 55% | Real, Medium |
| U-002 | V1 | 65% | Real, over-graded |
| U-003 | V2 | 50% | Note only; I did not re-read test_dispatch.py |
| U-004 | V2 | 70% | See X-002 |
| U-005 | V2 | 60% | Not re-read by me; Task 1 criteria do rely on it (plan:33) |

## Round 2: Rebuttals

### Variant 1 Advocate

#### Round 2 rebuttal: advocate for variant 1 (reviewer 1, analyzer lens)

##### Answers to the criticisms of variant 1

Grading rule used throughout: Blocking only if correcting the text changes a named decision, required behaviour, acceptance check or number the plan rests on, a required deliverable is absent, or following the plan loses data or breaks a safety boundary.

**1. R1-F2 (Task 6 before Task 7), over-graded: conceded.** The other advocate is right that nothing ships between tasks of one plan. The unsafe reading is real: `_candidates` builds `_Cand(n, ..., self.doc.entries.get(n))` (cycle.py:1348), and Task 7 depends on Task 6 (plan line 127) though it needs only Task 2's `rehydrate`. But the final gate runs after Task 12, no named decision or number changes when the order is swapped, and no shipped state breaks a boundary. New grade: **Medium**. Variant 2's "Depends on chains are correct" is still wrong in spirit: the chain is acyclic, not safe.

**2. R1-F3 (eviction clock), over-graded: conceded.** Task 4 itself calls the loss "the accepted loss of this plan" (plan Task 4 text), and eviction runs only while the file is still over the limit after compaction. The clock, `since=entry.updated_at`, is a chosen default the plan tells the owner to review (Constraints, "Chosen defaults"). It is a real defect: an entry idle for 400 days is compacted and evicted in one call, so it never gets its year as a row. Fixing it (`since = now` at compaction) changes one named number, but the plan discloses the trade-off and no safety boundary is crossed silently. New grade: **Medium (Decision)**.

**3. R1-F4 (claimed entries leave the coordinator's list): I keep Blocking (Missing), with lower confidence.** The other advocate says the plan already puts this to the owner. It does, but source.md:25 ("the coordinator can still find claimed work") and :36 ("Must keep finding unfinished work") are requirements, not owner options, and the plan's Constraints line says it removes the entry from `discover.py:216-228`. A disclosed breach of a stated requirement is still a breach. Correcting it changes a named decision (compact claimed entries at all, and "discover.py is not changed"). New evidence: `status` counts states from `doc.entries` only (cycle.py:2548-2549), so a compacted claim also disappears from `status`. The other advocate saw this and did not grade it. If the judge treats "owner-reviewable" as satisfying the requirement, the fallback grade is Medium.

**4. R1-F5 (Task 2 names `mark_retry_closed` on a row-only issue): conceded to Medium.** `mark_retry_closed` needs an entry in state `unknown` (record.py:787), and the plan's invariant (one issue is in at most one map) means a row-only issue has no entry, so that verb is refused. But the named tests use `mark_claimed`, and the acceptance line (plan Task 2) can be met for the verbs that accept a missing entry. This is wrong wording in one clause, not an impossible check as in F-01. New grade: **Medium**.

**5. R1-F1 (PR 1611 tests unchanged): both cards agree.** I re-read test_cycle.py:10659-10669 and it still holds. Blocking (Decision).

**6. Card F-08 rejection: conceded.** `_resolve` returns a kept prompt line when `launch_prompt` is None (discover.py:131-140), so a rehydrated claim with a kept line is not a "report row". Card F-08 stands as Medium. I was wrong to reject it.

**7. "Five Blocking grades give no signal":** fair for F-2, F-3 and F-5 after the regrades above. Two Blocking grades remain, F-1 and F-4.

##### Updated assessment of variant 2

Variant 2 improved in the defence. Its schema-pin point holds: I re-read test_record.py and `"schema_version": 3` is pinned at :136, :185, :467 and :566, while Task 1 names only :133/:136, :482 and :1823. Task 1's own pytest line would catch the rest, so it is Medium (hidden work), not Blocking. R2-F2 is sound in substance (source.md:49 states the rule, Task 11 leaves the lines that carry it) but the label "D-14" is not in `docs/`, so Medium at most. R2-F1 mixes grade and category. Variant 2 still missed four real defects, and its "chains are correct" is a false reassurance. I still rate variant 1 the better card on coverage and variant 2 the better card on grading discipline.

##### Final per-point positions

| Point | Better | Confidence |
|---|---|---|
| S-001 | V1 (coverage); grades now 2 Blocking, 3 Medium | 60% |
| S-002 | V2 | 55% |
| S-003 | Neither | 50% |
| C-001 | Both | 95% |
| C-002 | V1 (finding real, grade Medium) | 80% |
| C-003 | V1 (finding real, grade Medium) | 65% |
| C-004 | V1 (Blocking, fallback Medium) | 60% |
| C-005 | V1 (grade Medium) | 60% |
| C-006 | V2 (Medium) | 75% |
| C-007 | V2 | 55% |
| C-008 | V2 | 70% |
| C-009 | V2 (finding stands as Medium) | 70% |
| X-001 | V1 | 75% |
| X-002 | V2 (Medium) | 60% |
| X-003 | V2 | 65% |
| U-001 | V1 (Medium) | 60% |
| U-002 | V1 | 70% |
| U-003 | V2 (Note) | 75% |
| U-004 | V2 | 55% |
| U-005 | V2 | 65% |

No tests were run. Every claim above is a code read.

### Variant 2 Advocate

#### Round 2 rebuttal: advocate for variant 2 (reviewer 2, opus class, qa lens)

Grade rule used: Blocking only if correcting the text changes a named decision, required behaviour, acceptance check or number the plan rests on, a required deliverable is absent, or following the plan would lose data or break a safety boundary. Medium is a real defect nothing named rests on. Note is form only. No tests were run; every claim is a code read.

##### Answers to the criticisms of variant 2

1. **"The Depends on chains are correct" is false reassurance: conceded.** Task 7 depends on Task 6 (plan line 127) but needs only Task 2's `rehydrate`, and `_candidates` reads `self.doc.entries.get(n)` (cycle.py:1348). The chain is acyclic but its direction is unsafe. Variant 1 has already conceded the grade, and I agree: card F-03 is **Medium**. Swapping the order changes no named decision, number or acceptance check, and nothing ships between tasks.

2. **Variant 2 missed F-03, F-04, F-05: conceded as a coverage gap.** Silence on three real defects is a weakness of the card. I do not concede the grades. F-04 (eviction clock) is **Medium**: plan Task 4 itself calls the loss "the accepted loss of this plan", the constants are listed as owner-reviewable (plan Constraints, "Chosen defaults"), and eviction needs a file still over 1 MiB after compaction. Its fix (stamp `since` at compaction) moves no required number.

3. **F-05 (claimed entry leaves the coordinator's list): I still say Medium, and it is the closest call.** Variant 1 holds Blocking (Missing) on source.md:25 and :36. I read source.md:18-20. The spec's own "What each answer does" says a weaker proof of finished "risks a second launch or hidden coordinator work", and gives the choice of proof to the owner. The plan makes the weaker choice, names the loss (Constraints, "Known lost evidence"), tests it (Task 10) and puts it in the owner list. The card's fix is a sentence in the PR body; it changes no decision. Blocking would be right only if the judge reads source.md:25 as not waivable by the owner, and then source.md:20 contradicts it. Variant 1's new point holds and I add it: `status` counts states from `doc.entries` only (cycle.py:2548-2549), so compacted claims also leave `status` counts. That is more owner-visible text for the same finding, not a new grade.

4. **R2-F2 (D-14) rests on a label absent from `docs/`: conceded in part.** I grepped `docs/designs/issue-watcher.md` for "D-14" and found nothing. The quote is from source.md:49 and reads: "Only `reset_entry` removes `abandoned`/`unknown`", "Deferred 'when the store is above 1 MiB'". The second half says the deferral is the work being done, so the plan does not contradict the spec. What stays is stale design text: issue-watcher.md:125 (reset row) and :487 ("claimed: terminal") survive Task 11's "No other line of either document changes". That is card F-11. New grade for R2-F2: **Note**, merged into F-11.

5. **R2-F1 mixes grade and category: conceded as form.** The grade itself holds: **Blocking (Decision)**. The test at test_cycle.py:10659-10669 and plan line 123 cannot both hold, and the acceptance check cannot pass.

6. **Variant 2 never ruled on F-03, F-04, F-05, F-08, F-10, F-11, F-14: conceded.** Variant 1 covered the safety cluster, so the union is complete.

##### Updated assessment of variant 1

Variant 1 improved its position by conceding R1-F2, R1-F3 and R1-F5 to Medium and card F-08 to Medium, leaving R1-F1 and R1-F4 Blocking. Its remaining Blocking on R1-F4 is the only grade I still dispute, and only on the source.md:20 ground above. Variant 1 is the better card for coverage (four defects variant 2 missed, plus one new acceptance-wording defect, R1-F5). Variant 2 is better on grading discipline and on checked negatives (the other PR 1611 tests stay green; `StoreDoc` keyword constructions survive a defaulted field). Both cards ruled on only 8 of 15 card findings.

##### New evidence

None beyond what variant 1 and I already cited. Plan Task 6 line 116 already names a replacement test (`test_a_protected_only_store_over_the_limit_reports_zero_counts__w13s2`), so the fix for F-01 is to say the old `__w13` test is rewritten and the tombstone case moves to the new one.

##### Final per-point positions

| Point | Better variant | Confidence |
|---|---|---|
| S-001 | V1 on coverage, V2 on grading | 55% |
| S-002 | Tie | 85% |
| S-003 | Tie | 95% |
| C-001 | Tie | 95% |
| C-002 | V1 (finding real, Medium) | 80% |
| C-003 | V1 (Medium) | 65% |
| C-004 | V1 (finding real, Medium) | 55% |
| C-005 | V1 (Medium) | 60% |
| C-006 | V2 | 80% |
| C-007 | V2 | 60% |
| C-008 | V2 | 70% |
| C-009 | V2 | 75% |
| X-001 | V1 | 75% |
| X-002 | V2 in substance, Note only | 55% |
| X-003 | V2 | 65% |
| U-001 | V1 (Medium) | 60% |
| U-002 | V1 | 70% |
| U-003 | V2 (Note) | 70% |
| U-004 | V2 (Note) | 55% |
| U-005 | V2 | 65% |

##### Findings for the merged result, with my grade

| Finding | Grade | Source |
|---|---|---|
| F-01 / R1-F1 / R2-F1: "tests unchanged" cannot hold | Blocking (Decision) | both cards |
| F-02: unnamed schema pins in test_record.py (:185, :467, :566, :2464, :2469, :2499 and others) | Medium | card, R2 confirm, V1 re-read |
| F-03 / R1-F2: Task 6 before Task 7 | Medium | R1 |
| F-04 / R1-F3: eviction clock from `updated_at` | Medium (Decision) | R1 |
| F-05 / R1-F4: compacted claim leaves coordinator list and `status` counts | Medium (Blocking only if source.md:25 is held non-waivable) | R1 |
| R1-F5: Task 2 line 54 names `mark_retry_closed` on a row-only issue (record.py:787) | Medium | R1 |
| F-06: Task 8 claimed pair compacts nothing at 10 minutes of age | Medium | R2 confirm |
| F-07: gate logs in `./artifacts/` produced by no task | Medium | R2 confirm |
| F-08: Task 10 "report row" fails with a kept prompt line (discover.py:131-140) | Medium | card; R1 conceded |
| F-14: `sized_store` has nothing compactable, so the threshold test cannot catch `>` against `>=` | Medium | R1 regrade |
| F-15: record location is an owner decision made silently (source.md:20) | Medium | R2 regrade |
| F-09, F-10, F-12, F-13 | Note | card |
| F-11 plus R2-F2: stale design lines (issue-watcher.md:125, :487) | Note | card, R2 |
| R2-F3: `test_dispatch.py` missing from Task 1's list | Note | R2 |

Result: 1 Blocking, 10 Medium, 6 Note.

## Round 2.5: Invariant Probe

Full table in `invariant-probe.md`: 15 findings, 11 ADDRESSED, 4 UNADDRESSED (INV-003 HIGH, INV-004 HIGH, INV-002 MEDIUM, INV-012 MEDIUM).

## Invariant Gate and Resolution

CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariant(s) detected. Blocking items: INV-003, INV-004. WARNING: 2 MEDIUM items (INV-002, INV-012) do not block.

Resolution (orchestrator, with the evidence re-read before ruling; recorded in `invariant-resolution.md`):

- INV-004. The probe is right. `source.md:21` says "Do not drop a protected record just to hit a byte target" and `source.md:49` ("Done when" of REQ-821001) says the store is trimmed "without losing any entry that blocks a second launch". Task 4 drops the row that refuses a second launch only while the file is still above the limit (plan Task 4 text, line 85). Both advocates had graded only the eviction clock (F-04, Medium). Final grade: Blocking (Safety), merged with F-04.
- INV-003. The probe is right on the undisclosed part. `discover.py:402-403` feeds the file scan only with issues of `claimed` entries, so a compacted claim also takes its `result.md` and `stage.md` out of the coordinator's `files`. The plan discloses only the pending list (Constraints line 22) and says the reader needs no code change (Constraints line 19; Task 10). `source.md:25` and `:36` require that the coordinator can still find claimed work. Final grade: Blocking (Missing), merged with F-05 (both advocates had graded it Medium because the loss is disclosed; the undisclosed part removes that ground).
- INV-002 (the approval event id lost with the entry; Medium) and INV-012 (Task 1's acceptance run includes a test that fails in an uncommitted tree; Medium) are accepted as new Medium findings.

The gate condition is met once these two items sit in the merged result as Blocking: no HIGH invariant remains unaddressed.

## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | split | 55% | Variant 1 covers more defects, variant 2 grades more carefully |
| S-002 | tie | 55% | Each card ruled on 8 of 15 Tier 1 findings |
| S-003 | tie | 95% | Same sections |
| C-001 | tie | 95% | Both: `test_cycle.py:10659-10669` against plan line 123 |
| C-002 | Variant 1 | 80% | `cycle.py:1348`, plan line 127; real, Medium after debate |
| C-003 | Variant 1 | 65% | plan lines 68 and 85; real, folded into the eviction Blocking after the probe |
| C-004 | Variant 1 | 65% | `source.md:25`, `discover.py:216-228`, `:402-403`; Blocking after the probe |
| C-005 | Variant 1 | 60% | `record.py:787`; Medium |
| C-006 | Variant 2 | 80% | `test_record.py` pins at `:185`, `:467`, `:566`, `:2464`, `:2469`, `:2499` |
| C-007 | Variant 2 | 60% | `_claimed_run` ages the claim at 10 minutes |
| C-008 | Variant 2 | 70% | no task writes the gate logs Task 12 cites |
| C-009 | Variant 2 | 70% | `discover.py:131-183`; variant 1 conceded |
| X-001 | Variant 1 | 75% | "chains are correct" is false in spirit |
| X-002 | Variant 2 | 55% | stale design lines `issue-watcher.md:125`, `:487`; label "D-14" absent, so Note |
| X-003 | Variant 2 | 65% | `source.md:20` gives the record location to the owner |
| A-001 | all QUALIFY | 90% | constants are the plan's design, still to be tested against `source.md:20` |
| A-002 | all ACCEPT | 95% | nothing was run |
| A-003 | all QUALIFY | 85% | launch safety outranks, a state between tasks of one PR is not shipped |

## Convergence Assessment

- Points resolved: 16 of 18 (S-001 and S-002 stay split)
- Alignment: 88.9%
- Threshold: 80%
- Status: CONVERGED after the invariant gate was resolved above (BLOCKED_BY_INVARIANTS until then)
- Unresolved points: S-001, S-002 (no effect on the findings)
