# Round 1 advocate: Variant B (refactorer)

Checked myself in the worktree: record.py:225-239 and 603-674, cycle.py:1473-1485, 1605-1665, 2138-2166, predicates.py:590-607.

## Position summary

Variant B is the smallest change that still delivers the bound the issue asks for. It adds one pure function and one shared serializer. It needs no clock, no age rule, no extra helper seam and no schema change. Every dropped entry is proven launch-free by fields the validator already enforces (record.py:235-238), and everything else stays.

## Steelman of each opposing variant

**Variant A.** The strongest case is that A is B plus two safety clauses. The 24 hour age clause stops a flapping discovery list from repeatedly resetting a `failed` entry's attempt counter. The risk table has a Guard column. A also says plainly that dropping the `attempts_exhausted` tombstone is an "Owner-visible change; flag it in the PR" (A section 8). A's estimate (10.25 h) is also more proportionate than mine (14 h). A has more tests, each tied to a requirement.

**Variant C.** The strongest case is the ranking in the brief: first, never lose a launch-blocking entry. C reads that strictly. The tombstone does block a launch. `cycle.py:1643-1644` sends `attempts_exhausted` to `_reclaim`, and if no marker hits, `_reclaim` ends in `raise _Skip(fallback)` (cycle.py:1483-1485). With no entry, the same path runs on to the launch checks (cycle.py:1647 on). So deleting the tombstone does change behaviour. C is right about that, and it is the best point against A and B. C is also right that an observation-only change must not be passed off as the finished bound (REQ-010), and its byte-exact threshold tests (1,048,575 / 1,048,576 / 1,048,577) and lock test are good.

## Strengths claimed

1. **Proof comes from validated fields, not age.** Validation forces `launches == 1` to carry `consumed_at` and `pending_at` (record.py:235-236) and `failed` to have `launches == 0` (record.py:237-238). `mark_pending` is the only writer of the launch fields (record.py:662-669). So five null or zero fields mean no session was ever started. This matches the brief's "durable proof, not age" (seed brief, Constraints).
2. **No clock input.** `trim_store(doc, discovered, limit)` is a pure `doc -> doc` function with nothing time-dependent. The day-cap result is equal by construction, because only entries with `consumed_at is None` go and `consumed_log` is never touched. A's `now` parameter and age clause add a second thing to test for little gain. A tombstone's `updated_at` is already old, so the age clause rarely changes the outcome there.
3. **Smallest overflow channel.** One warning, `store_size_limit`, with two integers. A adds two reasons and C adds a new status contract. The design's `status` contract (design 10.2) is left alone.
4. **Honest about claimed entries.** B weighs four ways to retire a `claimed` entry and rejects each with a source reason (B section 2). The reopen case is the best one: without the entry, a re-approval leaves the old marker earlier than the new `approved_at` (predicates.py:607), so the issue would launch again. B is the only variant that shows that this makes behaviour depend on file size.
5. **Corrections that matter.** B notes `unknown` is replayed with no discovery filter (cycle.py:1997-2001), which is why it is protected. A's claim that absence means `_examine` never reads the entry is therefore only part of the picture.
6. **Failure ordering.** The warning is added only after `save` returns, so a failed write never reports a trim that did not happen. The dry run goes to `_commit_shadow` and never reaches the trim (cycle.py:2143-2146).

## Weaknesses identified in the other variants

1. **C does not meet the issue's acceptance criterion, and its reason is wrong.** C says "The requested mixed-store shrinking release is blocked" and that the source "does not supply" an eligible class. Source does supply one: a `failed` entry cannot have `launches == 1` (record.py:237-238), and `fail()` writes the tombstone with no launch fields (record.py:616-624). A and B both seed a mixed fixture and pass the criterion. C's own REQ-010 then fails its own deliverable.
2. **C keeps every `failed` entry on the argument that attempts matter.** The attempt counter only matters if the issue comes back. Losing it restarts retry from 0. It cannot start a second launch, hide claimed work, or touch the day cap. By the order of judgement, that loss is lower priority than the bound.
3. **C's status object widens a contract and nobody reads it.** `store_size` goes into status output, but there is no audit line, so a cron-run watcher leaves no record of overflow. The brief offered "an audit reason and a status field" as examples; C chooses only the one that leaves no history.
4. **A's age clause is a clock dependency for a narrow case.** It only helps `failed` entries. It makes `trim_eligible` take `now`, and the helper is justified as "the single seam where a later proof would be added" (A section 1, point 7). That is speculative code for a proof the brief says needs an owner decision.
5. **A's two warnings.** `store_trimmed` and `store_over_bound` are two reasons, two key sets and more test surface for the same fact that one line carries.
6. **A's test claim is wrong in one place.** A says "A discovery that flaps... at most once a day". True only for `failed`. A trim runs only above 1 MiB, so flapping is already rare. The clause costs more than it saves.

## Concessions about my variant

1. **The tombstone drop is a real change.** The `attempts_exhausted` tombstone does block a launch (cycle.py:1643-1644). My risk table calls the duplicate-launch case "Possible but low", which is imprecise: the issue never launched, so any later launch is a first launch, not a duplicate. A states this more precisely, and A's "flag it in the PR" is better practice than my wording. I would adopt that flag.
2. **My estimate of 14 h is padded.** A's 10.25 h covers a similar scope.
3. **`TrimReport` is more than needed.** A tuple would do. It is the least necessary piece in B.
4. **I cite `mark_pending` at record.py:660-669.** The writes are at 662-674. Small drift, same conclusion.
5. **No age clause means a transient label or assignee gap drops an eligible entry at once.** The cost is a restarted counter, only above 1 MiB.
6. **Real stores are mostly `claimed`.** The trim may free little. B says so (section 4).

## Shared assumption responses

- **A-003 QUALIFY.** "Second launch" fits `failed` entries fully: they never launched and cannot cause a duplicate. It does not fit the tombstone cleanly, since it blocks a first launch under a standing approval. Keep the drop, but require the owner-visible flag in the PR (A's wording) and a test that shows the relaxed behaviour.
- **A-004 QUALIFY.** Building the bound is justified because the live store is only 3.2 percent of the trigger and this is preventive work. But the criterion is then met only by a synthetic fixture, and the PR must say that plainly. C's REQ-010 honesty point is right here; its remedy (do nothing) is not.
- **A-005 ACCEPT.** Trim needs `discovered is not None` (cycle.py:2156) and a `changed` commit (cycle.py:2163). A stopped cycle after discovery can still trim. A store that gets no writes cannot grow either, so an over-limit store is rechecked at the next saving cycle.
- **A-006 QUALIFY.** One line per saving cycle is acceptable on the `discovery_count` precedent, but only if the line is one, not two. I did not read the audit rotation code, so I rely on B's cite (audit.py:133) for rotation. If volume worries the owner, the fallback is to warn only when the over-limit size changes.

## Per-point positions

| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | TIE | 60 | Layout differs only in where Corrections sits. No effect on the work. |
| S-002 | TIE | 55 | A's Guard column is useful; B's clause list makes the proof easier to test. |
| S-003 | TIE | 55 | A has more tests; C has the byte-exact threshold test; B's parametrized "fails any clause" test covers each field. |
| S-004 | B | 55 | B's REQ-013 (MUST NOT) states scope limits in the list itself. |
| C-001 | TIE | 80 | A and B share the same set; both beat C, whose empty set cannot satisfy the criterion. |
| C-002 | B | 60 | Brief says "not age" (Constraints). The age clause adds a clock and helps only `failed`. |
| C-003 | B | 60 | B needs no `now` and no helper; C builds no deletion path so cannot meet the criterion. `TrimReport` is a minor excess. |
| C-004 | B | 65 | One warning is the smallest closed channel; C leaves no audit trail (C section 4), A needs two reasons. |
| C-005 | TIE | 75 | A and B meet the criterion on a fixture and say real stores gain little. C fails it. |
| C-006 | TIE | 70 | A and B drop `failed` safely: record.py:237-238 makes it launch-free. C's reason is retry policy, not safety. |
| C-007 | A | 60 | The tombstone does block a launch (cycle.py:1643-1644, 1483-1485). A flags it as owner-visible; B understates it. C is safest but gives up the bound. |
| C-008 | A | 60 | 10.25 h for the same deliverable is more proportionate than B's 14 h. C's 9 h buys no bound. |
| C-009 | TIE | 55 | Both update FU-11; A's T-16 row is slightly more complete. |
| X-001 | A | 60 | A says "may launch once on its standing approval"; B's "duplicate launch" is the wrong label. |
| X-002 | TIE | 75 | A and B agree and are right: a launch-free `failed` entry costs only the counter. C is too strict. |
| X-003 | B | 60 | B ties absence to a complete read (github.py:1416-1417) and keeps `unknown` because replay ignores discovery (cycle.py:1997-2001). |
| X-004 | TIE | 65 | A and B agree on no status key; C widens the status contract for no audit history. |
| A-003 | TIE | 60 | A and B hold for `failed`; tombstone needs the owner flag A gives. |
| A-004 | TIE | 65 | A and B build the bound and say real stores are mostly `claimed`; C rejects building it. |
| A-005 | TIE | 70 | Trim runs on any saving cycle with discovery (cycle.py:2156-2163); a quiet store does not grow. |
| A-006 | B | 60 | One warning line per saving cycle is less volume than A's two. |

## Factual errors found

1. **Variant B (mine):** `mark_pending` writes are cited as record.py:660-669; they are at 662-674. Minor.
2. **Variant B:** the risk table calls a later launch after dropping the tombstone a "Duplicate launch"; the issue never launched. It is a first launch that the tombstone would have blocked.
3. **Variant B:** "the audit tail is already read by `status`" (section 4) is not checked by me. Treat as unverified.
4. **Variant C:** says the source supplies no eligible class. record.py:237-238 and 616-624 show a launch-free class exists.
5. **Variant C:** says "Absence for any number of discovery cycles is rejected because absence has several causes". That is true for claimed work but not for launch-free entries, where a wrong absence costs only a counter reset.
6. **Variant A:** "Absent means closed... so `_examine` will not read the entry" omits that `unknown` entries are replayed without a discovery filter (cycle.py:1997-2001). A protects `unknown` anyway, so the outcome is correct; the reasoning is incomplete.

I did not run tests or read the audit code; line cites for audit.py come from the variants.
