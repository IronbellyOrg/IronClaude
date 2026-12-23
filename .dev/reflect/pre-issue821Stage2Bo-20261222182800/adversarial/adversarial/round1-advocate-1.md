# Round 1 advocate statement: variant 1 (reviewer 1, analyzer lens)

## Position summary

Variant 1 finds the defects that matter most for the thing the source says is at risk: a second launch, a lost launch guard, and hidden coordinator work (source.md:21). Variant 2 verified the surrounding tests carefully but passed the task order and the retention clock without comment. I defend variant 1's findings R1-F1 to R1-F4 and admit that R1-F5 is narrow and that the grades on R1-F3 and R1-F2 are arguable. I also concede that variant 1 wrongly dismissed card finding F-08.

Method: I read the plan, source.md and the code. I ran no tests (A-002).

## Steelman of variant 2

Variant 2 is a QA pass that checks the plan's claims against the files and reports only what it confirmed. It found the one defect both cards agree on (R2-F1). It then checked the other PR 1611 cycle tests and found they stay green. It checked that `StoreDoc` keyword constructions survive a defaulted last field. It found a real gap in Task 1's test list: `tests/issue_watch/test_dispatch.py` is not named, though the criterion says it covers `dispatch.py` (plan:41). It also noticed that the design-doc lines at `docs/designs/issue-watcher.md:486-487` ("claimed: terminal", reset as the only exit) and `:125` stay unchanged because Task 11 says "No other line of either document changes" (plan:189). It also correctly says the owner decides where the completion record lives (source.md:20), and the plan does not flag that choice (plan:20 flags only the three constants).

## Strengths claimed

1. R1-F1 is verified. Test `...warns_and_exits_as_before__w13` seeds tombstone 600 and claimed 500 at limit plus 1 byte (test_cycle.py:10659, helper at :10559-10590, claimed entries are 2 days old so only the tombstone compacts). The tombstone becomes a row at once (plan:20, :68). The file drops under the limit, so `saved > LIMIT` (:10667) and `entries == before` (:10669) both fail, against plan:123 "tests unchanged".
2. R1-F2: `_candidates` reads `self.doc.entries.get(n)` (cycle.py:1348), so an issue with only a row looks new. The transitions agree: `fail`, `mark_pending` and `mark_claimed` accept "no entry" (record.py:622, :657, :885). Task 7 depends on Task 6 (plan:127) although it needs only Task 2's `rehydrate`. Swapping the order costs nothing and removes the unsafe interim state. Variant 2 checked that the edges exist, not that their direction is safe.
3. R1-F3: Task 3 sets `since=entry.updated_at` with no upper bound on age (plan:68). Task 4 evicts when `now - row.since >= 365 days` in the same call (plan:85). A tombstone or claim older than a year is compacted and evicted in one commit, so it never gets row-form protection.
4. R1-F4: source.md:25 and :36 require that the coordinator "can still find claimed work". The plan removes compacted claims from `claims()` (discover.py:216-228 iterates `doc.entries` only), and Task 10 pins that disappearance. Plan:22 admits it, but an admitted contradiction of the stated requirement is still a contradiction.
5. R1-F5 is real for one verb: `mark_retry_closed` needs state `unknown` (record.py:787), so plan:54 cannot hold for it.

## Weaknesses identified in variant 2

1. "The Depends on chains are correct" is true about edges and misses the safety effect of their direction (strength 2).
2. It is silent on C-003 and C-004 although it cites plan:68 and :85 for R2-F2.
3. R2-F2 cites the label "D-14" (a label from an outside document, not found in `docs/`; my grep of `docs/` found none). The true issue, stale lines 486-487 and :125, is the same as the card's F-11 Note, which variant 1 already confirmed. Medium is generous.

## Concessions

- R1-F5 covers only `mark_retry_closed`. The plan's named test uses `mark_claimed`, and `fail`/`mark_pending` accept a row-only issue. It is closer to Medium than Blocking.
- R1-F3 depends on whether "a year" counts from finishing (updated_at) or from compaction. Plan:20 supports the first reading, so Blocking (Safety) is over-graded. I defend it as High, with the fix `since = now` at compaction.
- R1-F2 exists only between tasks of one PR. It is Blocking only if tasks are committed or run live separately. I defend it as High.
- Variant 1 rejected card F-08 wrongly. `_resolve` uses a kept prompt line when `launch_prompt` is None (discover.py:126, :131-140), and production keeps one at every launch (`_remember_prompt`, cycle.py:2328). A rehydrated claim with a kept line is listed as `governed` or `unadopted`, not `report`, so Task 10's "listed as a report row" overclaims. Card F-08 stands.
- Variant 1 has nothing on the unnamed schema pins, the gate logs or the unowned decision.

## Shared assumptions

- A-001: QUALIFY. Taking the 30 and 365 day values as the plan's design is fine. R1-F3 and R1-F4 are not about those values but about the plan contradicting its own Goal and source.md:25, which owner-reviewable labels do not cure.
- A-002: ACCEPT. Neither of us ran tests. My reading of test_cycle.py:10659-10669 is a code read, not a run, and implement will confirm it.
- A-003: QUALIFY. The source itself ranks second launch, hidden coordinator work and day-cap drift as the risks (source.md:21), so launch safety outranks the rest for shipped behaviour. A state that exists only between tasks of one PR deserves High, not automatically Blocking.

## Per-point positions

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
