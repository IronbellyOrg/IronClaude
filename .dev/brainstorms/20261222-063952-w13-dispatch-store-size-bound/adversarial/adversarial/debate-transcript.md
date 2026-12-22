# Adversarial Debate Transcript

Variants are blind (A, B, C); the mapping to agent specs is kept outside the debate in `blind-map.json`. Round files are copied verbatim (first heading removed, remaining headings demoted). Sources: `round1-advocate-*.md`, `round2-rebuttal-*.md`, `invariant-probe.md`, `round1-tally.md`.

## Metadata
- Depth: standard
- Rounds completed: 2 (plus Round 2.5 invariant probe; Round 3 runs only at depth deep)
- Convergence achieved: 100% (21 of 21 diff points have at least 2 of 3 advocates on one winner)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3
- Round 1 convergence: 47.6% (10 of 21); see `round1-tally.md`
- Advocate A persona: architect; Advocate B persona: refactorer; Advocate C persona: qa

## Round 1: Advocate Statements

### Variant A Advocate (persona: architect)

All `file:line` references were re-read in the worktree at d865ad2fc. "Design" means `docs/designs/issue-watcher.md`.

#### Position summary
Variant A is the right base: one pure function with a single eligibility seam, a proof built on the design's at-most-once argument, and a 24-hour age clause that keeps every dropped `failed` entry out of backoff. One amendment I concede now: the `attempts_exhausted` tombstone must be protected, because it is a launch block the design reserves for a person's `reset`. With that change A drops only stale, undiscovered, launch-free `failed` entries, meets the criterion in a fixture and says plainly that real stores of `claimed` entries stay unbounded.

#### Steelman of each opposing variant
**Variant B.** The same proof as A with less machinery: no clock, one audit reason. Its comparison of four ways to retire a `claimed` entry (B section 2) is the best source-grounded argument for why `claimed` stays. Its correction that the tombstone "is a launch block, not only a record" is right; I confirmed a tombstone goes to `_reclaim`, which only claims or skips and never launches (`cycle.py:1473-1485`, `1643-1644`).

**Variant C.** Honesty under criterion (1): when in doubt, keep the entry. It is right that the tombstone "still blocks a fresh launch" (C section 2), and its REQ-W13-010 refusal to let observation pose as a finished bound is a real safeguard. Its byte-exact tests at 1,048,575, 1,048,576 and 1,048,577 bytes are the sharpest boundary tests offered.

#### Strengths claimed
1. **The proof is the design's own at-most-once argument.** A clause 2 requires `launches == 0` and null `consumed_at` and `pending_at`. Design:551: "At no point can a rerun see `launches == 0` for an issue whose spawn may have started, which is the at-most-once argument." `mark_pending` is the only writer of all three (`record.py:662-675`); validation forbids `failed` with `launches != 0` (`record.py:237-238`).
2. **The 24-hour age clause closes a gap B leaves open.** Backoff is 10 minutes (`record.py:515`) and `backoff_elapsed` needs `attempts < 3` plus 10 minutes (`record.py:635`). An entry 24 hours old is never mid-backoff, so dropping it cannot release an issue early; the design treats "no entry (or `failed`)" alike: "re-evaluates normally; may launch once" (design:545).
3. **One seam for later work.** `trim_eligible` is the single place a future completion proof plugs in; caller, size check and warnings stay unchanged.
4. **Purity matches the design.** `now` is passed in, as for `prune_consumed_log` (`cycle.py:2164`); design:510: "Every function takes the document and `now` and returns a new `StoreDoc`". A adds row T-16 to design 7.4 ("one function and one test each", design:490), which ends at T-15 (design:508).
5. **Failure ordering is right.** Warnings follow `save`, so a failed write (`cycle.py:2147-2148`) never logs a trim that did not land; A still measures and warns when `discovered is None`.
6. **Every risk row names its guard** (A section 8), and `serialize` makes measured and written bytes one source (`record.py:452-454`).

#### Weaknesses identified in the other variants
1. **B drops the tombstone and admits it** "relaxes a launch block" (B section 8). Design T-13 lets an `abandoned` entry leave only by `reset N --forfeit-guarantee` (design:486, 506). That breaks criterion (1). A shares this flaw (Concessions).
2. **B has no age clause**: a `failed` entry inside its 10-minute backoff can be dropped if discovery misses it once, and the issue then skips backoff when it returns.
3. **B's `TrimReport` is a new type** for four values; B's 14.0 hours exceed A's 10.25 for the same set.
4. **C keeps `failed` on a retry-policy argument, not launch safety.** "Its attempt count affects the eventual refusal" is true (`record.py:615`), but a past-backoff `failed` entry blocks no launch (design:545), no claimed listing (`discover.py:216-219` lists only `claimed`) and no day-cap count (`consumed_at` null). Keeping it gives up criterion (2) for no gain under (1).
5. **C conflates "not completion proof" with "not deletion proof".** A and B use absence only to show `_examine` will not read the entry now (`github.py:291-309`); the launch-free fields carry the safety proof.
6. **C's `status` object adds a full serialization to every read-only poll** (`cycle.py:2515-2527`), where a commit-time `len()` on the bytes being saved is free.

#### Concessions about my variant
1. **The tombstone must not be eligible.** It sends the issue to `_reclaim(c, "already_dispatched")` (`cycle.py:1643-1644`), which never launches (`cycle.py:1473-1485`), and removing an `abandoned` entry is the person's T-13 decision (design:506). A cites that rule for the `pending_at` forms and then exempts the tombstone: inconsistent. Amendment: clause 1 becomes `state == "failed"`. C wins C-007 and X-001.
2. Real-world yield is then small (stale `failed` entries of closed or unassigned issues); A already says the trim "often frees little" (section 1 item 7).
3. Two audit reasons are one more than needed; B's single reason suffices.
4. `operation_id is None` is redundant for `failed`; defence in depth only.
5. A lacks C's byte-exact 1 MiB fixtures; its `limit = len(serialize(d))` test is equivalent only at function level.

#### Shared assumption responses (A-003..A-006)
- **A-003: QUALIFY.** "Blocks a second launch" does rest on `launches == 1` for at-most-once (design:551), but "launch-blocking entry" in judging rule (1) must also cover the tombstone, which blocks a first launch until a person resets it (`cycle.py:1643-1644`, design:506). It does not cover a `failed` entry past backoff, which the design treats like no entry (design:545).
- **A-004: QUALIFY.** Building now is justified: FU-11 (design:905) asks for it and the amended change is small and reuses existing code. But the criterion is then met only by a synthetic fixture, and the spec must say so plainly, as A section 1 item 7 and B section 4 do.
- **A-005: QUALIFY.** `_commit_store` saves only when `changed` (`cycle.py:2155-2166`), so a non-saving cycle measures nothing. A dirty stopped cycle still saves, and A still measures and warns; only removal needs `discovered is not None` (`cycle.py:1328-1333`), and discovery fails closed at 100 (`github.py:1416-1417`).
- **A-006: QUALIFY.** The precedent is real: `discovery_count` warns every cycle at 80 or more issues (`cycle.py:47`, `1335-1336`), and the log rotates at 5 MiB x 4 (`audit.py:133-134`). Not verified: whether repeated lines crowd the small `status` tail budget (`audit.py:136-139`).

#### Per-point positions
| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | TIE | 55 | Placement of the corrections list changes nothing a reviewer or implementer does. |
| S-002 | A | 65 | A's `Guard` column ties each failure mode to a clause and a test; B and C list risks without the control. |
| S-003 | A | 60 | A's 20 tests map one-to-one to REQ ids per file; C's byte-exact padding tests are better for the boundary and should be merged in. |
| S-004 | A | 55 | MUST/SHOULD tags on every requirement make the acceptance gate mechanical; B's MUST NOT scope line is worth adding. |
| C-001 | A | 55 | Only with my amendment (drop `failed` only): launch-free and past backoff is provably non-blocking (design:545, 551); the tombstone is not (`cycle.py:1643-1644`). |
| C-002 | A | 75 | 24 h guarantees the 10-minute backoff has elapsed (`record.py:515`, `635`), so no drop releases an issue early; B lacks this and C rejects it without that argument. |
| C-003 | A | 65 | `trim_eligible` is the one seam for a later completion proof, and passing `now` follows design:510; B's `TrimReport` is an extra type for four values. |
| C-004 | B | 60 | One reason with `store_bytes` and a count carries everything A's two reasons do, with half the `audit.py` table change. |
| C-005 | TIE | 60 | A (section 1 item 7) and B (section 4) both meet it in a fixture and say plainly that `claimed`-heavy stores stay unbounded; C gives up the part that can be met safely. |
| C-006 | A | 70 | A past-backoff `failed` entry blocks nothing (design:545, `record.py:635`); A's age clause guarantees past-backoff, B's does not. |
| C-007 | C | 75 | The tombstone routes to `_reclaim`, which never launches (`cycle.py:1473-1485`), and only T-13 reset may remove it (design:506). |
| C-008 | A | 60 | Among variants that build the bound, A's 10.25 h is smaller than B's 14.0 h; C's 9 h buys observation only. |
| C-009 | A | 65 | The seed requires a test row in design 7.4, which ends at T-15 (design:508); A adds T-16. |
| X-001 | C | 75 | Dropping the tombstone removes a block the design gives only to a person; A and B both admit it may then launch. |
| X-002 | A | 70 | `fail` and validation keep `failed` at `launches == 0` (`record.py:237-238`, `610-613`); the only loss is the attempt count, which C calls a retry-policy cost, not a launch block. |
| X-003 | A | 65 | Absence is used only to show `_examine` will not read the entry (`github.py:291-309`); the launch-free fields are the proof, and discovery fails closed (`github.py:1416-1417`). |
| X-004 | TIE | 60 | A and B equally avoid widening the read-only `status` contract; the audit channel already exists (`audit.py:121`). |
| A-003 | C | 60 | The tombstone blocks a first launch, so the assumption is too narrow; for `failed` entries it holds (design:545). |
| A-004 | A | 60 | FU-11 asks for the bound (design:905) and the amended change is small, provided the fixture-only pass is stated plainly. |
| A-005 | A | 65 | A measures on every saving cycle even with `discovered is None` and trims only with a complete list (`cycle.py:1328-1333`, `2155-2166`). |
| A-006 | TIE | 55 | A and B both warn once per saving cycle; rotation at 5 MiB x 4 (`audit.py:133-134`) bounds the volume. |

#### Factual errors found
1. **Diff analysis A-005** says a cycle whose discovery failed "never measures". Under A, `trim_entries` returns the size when `discovered is None` and `_commit_store` still warns on a saving cycle (A section 3). Only removal is skipped.
2. **Variant A section 2, open question 2**: "a launch after the issue returns is its first" is true about `launches` but hides that a dropped tombstone was blocking that first launch (`cycle.py:1643-1644`); A's own risk table admits it.
3. **Variant B section 2, clause 4** cites `cycle.py:1333` for the stop on a truncated read; the stop is `cycle.py:1331` (`raise _Stop(read.reason)`); 1333 is the assignment of `self.discovered`.
4. **Variant C section 8**: "Delete elapsed failures ... Bypasses retry refusal". For an elapsed `failed` entry no refusal exists yet: refusal comes only at 3 attempts, when the entry becomes the tombstone (`record.py:615-623`). The row is correct for the tombstone only.
5. Checked and correct: A's `github.py:747-748`, `record.py:817-857`, `approval_record.py:44-45`, `WORKER-CONTRACT.md:478` (under `src/superclaude/core/`); B's adoption-state correction; C's tombstone claim.

### Variant B Advocate (persona: refactorer)

Checked myself in the worktree: record.py:225-239 and 603-674, cycle.py:1473-1485, 1605-1665, 2138-2166, predicates.py:590-607.

#### Position summary

Variant B is the smallest change that still delivers the bound the issue asks for. It adds one pure function and one shared serializer. It needs no clock, no age rule, no extra helper seam and no schema change. Every dropped entry is proven launch-free by fields the validator already enforces (record.py:235-238), and everything else stays.

#### Steelman of each opposing variant

**Variant A.** The strongest case is that A is B plus two safety clauses. The 24 hour age clause stops a flapping discovery list from repeatedly resetting a `failed` entry's attempt counter. The risk table has a Guard column. A also says plainly that dropping the `attempts_exhausted` tombstone is an "Owner-visible change; flag it in the PR" (A section 8). A's estimate (10.25 h) is also more proportionate than mine (14 h). A has more tests, each tied to a requirement.

**Variant C.** The strongest case is the ranking in the brief: first, never lose a launch-blocking entry. C reads that strictly. The tombstone does block a launch. `cycle.py:1643-1644` sends `attempts_exhausted` to `_reclaim`, and if no marker hits, `_reclaim` ends in `raise _Skip(fallback)` (cycle.py:1483-1485). With no entry, the same path runs on to the launch checks (cycle.py:1647 on). So deleting the tombstone does change behaviour. C is right about that, and it is the best point against A and B. C is also right that an observation-only change must not be passed off as the finished bound (REQ-010), and its byte-exact threshold tests (1,048,575 / 1,048,576 / 1,048,577) and lock test are good.

#### Strengths claimed

1. **Proof comes from validated fields, not age.** Validation forces `launches == 1` to carry `consumed_at` and `pending_at` (record.py:235-236) and `failed` to have `launches == 0` (record.py:237-238). `mark_pending` is the only writer of the launch fields (record.py:662-669). So five null or zero fields mean no session was ever started. This matches the brief's "durable proof, not age" (seed brief, Constraints).
2. **No clock input.** `trim_store(doc, discovered, limit)` is a pure `doc -> doc` function with nothing time-dependent. The day-cap result is equal by construction, because only entries with `consumed_at is None` go and `consumed_log` is never touched. A's `now` parameter and age clause add a second thing to test for little gain. A tombstone's `updated_at` is already old, so the age clause rarely changes the outcome there.
3. **Smallest overflow channel.** One warning, `store_size_limit`, with two integers. A adds two reasons and C adds a new status contract. The design's `status` contract (design 10.2) is left alone.
4. **Honest about claimed entries.** B weighs four ways to retire a `claimed` entry and rejects each with a source reason (B section 2). The reopen case is the best one: without the entry, a re-approval leaves the old marker earlier than the new `approved_at` (predicates.py:607), so the issue would launch again. B is the only variant that shows that this makes behaviour depend on file size.
5. **Corrections that matter.** B notes `unknown` is replayed with no discovery filter (cycle.py:1997-2001), which is why it is protected. A's claim that absence means `_examine` never reads the entry is therefore only part of the picture.
6. **Failure ordering.** The warning is added only after `save` returns, so a failed write never reports a trim that did not happen. The dry run goes to `_commit_shadow` and never reaches the trim (cycle.py:2143-2146).

#### Weaknesses identified in the other variants

1. **C does not meet the issue's acceptance criterion, and its reason is wrong.** C says "The requested mixed-store shrinking release is blocked" and that the source "does not supply" an eligible class. Source does supply one: a `failed` entry cannot have `launches == 1` (record.py:237-238), and `fail()` writes the tombstone with no launch fields (record.py:616-624). A and B both seed a mixed fixture and pass the criterion. C's own REQ-010 then fails its own deliverable.
2. **C keeps every `failed` entry on the argument that attempts matter.** The attempt counter only matters if the issue comes back. Losing it restarts retry from 0. It cannot start a second launch, hide claimed work, or touch the day cap. By the order of judgement, that loss is lower priority than the bound.
3. **C's status object widens a contract and nobody reads it.** `store_size` goes into status output, but there is no audit line, so a cron-run watcher leaves no record of overflow. The brief offered "an audit reason and a status field" as examples; C chooses only the one that leaves no history.
4. **A's age clause is a clock dependency for a narrow case.** It only helps `failed` entries. It makes `trim_eligible` take `now`, and the helper is justified as "the single seam where a later proof would be added" (A section 1, point 7). That is speculative code for a proof the brief says needs an owner decision.
5. **A's two warnings.** `store_trimmed` and `store_over_bound` are two reasons, two key sets and more test surface for the same fact that one line carries.
6. **A's test claim is wrong in one place.** A says "A discovery that flaps... at most once a day". True only for `failed`. A trim runs only above 1 MiB, so flapping is already rare. The clause costs more than it saves.

#### Concessions about my variant

1. **The tombstone drop is a real change.** The `attempts_exhausted` tombstone does block a launch (cycle.py:1643-1644). My risk table calls the duplicate-launch case "Possible but low", which is imprecise: the issue never launched, so any later launch is a first launch, not a duplicate. A states this more precisely, and A's "flag it in the PR" is better practice than my wording. I would adopt that flag.
2. **My estimate of 14 h is padded.** A's 10.25 h covers a similar scope.
3. **`TrimReport` is more than needed.** A tuple would do. It is the least necessary piece in B.
4. **I cite `mark_pending` at record.py:660-669.** The writes are at 662-674. Small drift, same conclusion.
5. **No age clause means a transient label or assignee gap drops an eligible entry at once.** The cost is a restarted counter, only above 1 MiB.
6. **Real stores are mostly `claimed`.** The trim may free little. B says so (section 4).

#### Shared assumption responses

- **A-003 QUALIFY.** "Second launch" fits `failed` entries fully: they never launched and cannot cause a duplicate. It does not fit the tombstone cleanly, since it blocks a first launch under a standing approval. Keep the drop, but require the owner-visible flag in the PR (A's wording) and a test that shows the relaxed behaviour.
- **A-004 QUALIFY.** Building the bound is justified because the live store is only 3.2 percent of the trigger and this is preventive work. But the criterion is then met only by a synthetic fixture, and the PR must say that plainly. C's REQ-010 honesty point is right here; its remedy (do nothing) is not.
- **A-005 ACCEPT.** Trim needs `discovered is not None` (cycle.py:2156) and a `changed` commit (cycle.py:2163). A stopped cycle after discovery can still trim. A store that gets no writes cannot grow either, so an over-limit store is rechecked at the next saving cycle.
- **A-006 QUALIFY.** One line per saving cycle is acceptable on the `discovery_count` precedent, but only if the line is one, not two. I did not read the audit rotation code, so I rely on B's cite (audit.py:133) for rotation. If volume worries the owner, the fallback is to warn only when the over-limit size changes.

#### Per-point positions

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

#### Factual errors found

1. **Variant B (mine):** `mark_pending` writes are cited as record.py:660-669; they are at 662-674. Minor.
2. **Variant B:** the risk table calls a later launch after dropping the tombstone a "Duplicate launch"; the issue never launched. It is a first launch that the tombstone would have blocked.
3. **Variant B:** "the audit tail is already read by `status`" (section 4) is not checked by me. Treat as unverified.
4. **Variant C:** says the source supplies no eligible class. record.py:237-238 and 616-624 show a launch-free class exists.
5. **Variant C:** says "Absence for any number of discovery cycles is rejected because absence has several causes". That is true for claimed work but not for launch-free entries, where a wrong absence costs only a counter reset.
6. **Variant A:** "Absent means closed... so `_examine` will not read the entry" omits that `unknown` entries are replayed without a discovery filter (cycle.py:1997-2001). A protects `unknown` anyway, so the outcome is correct; the reasoning is incomplete.

I did not run tests or read the audit code; line cites for audit.py come from the variants.

### Variant C Advocate (persona: qa)

<!-- Structure: artifact-templates.md Section 2, advocate statement and scoring matrix, with the task's required sections. -->

#### Position summary
[Variant C, the preserve-and-measure proposal](/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/adversarial/adversarial/blind/variant-C.md), wins on the first-ranked safety rule: deleting an exhausted-attempt record removes a real launch refusal, even when the watcher has never launched that issue (Variant B §2, Corrections; Variant C §2). Its observation-only change is not the requested size bound, and its explicit release blocker must remain (Variant C §6, final requirement).

#### Steelman of each opposing variant
**[Variant A, deletion with a waiting period](/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/adversarial/adversarial/blind/variant-A.md).** Its strongest argument is that the saved reservation precedes launching, so records with no reservation, launch count, accounting timestamp or operation identifier cannot represent a watcher launch. It protects claims, preserves daily accounting, exercises integration paths, and openly identifies the exhausted-attempt reset as a behavior change (Variant A §§2, 5, 7, 8).

**[Variant B, deletion without a waiting period](/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/adversarial/adversarial/blind/variant-B.md).** Its strongest argument removes an arbitrary clock dependency while using the same reservation proof. It explicitly recognizes that exhausted-attempt records block launching, rejects unsupported completion evidence, and requires saved results to pass validation and load again (Variant B §§2, 6, 7).

#### Strengths claimed
1. **It preserves actual refusal behavior.** The [launch gate](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1643) sends an exhausted-attempt record to a marker-only recovery path; [that path](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1473) either records a claim or refuses. Deleting that record permits the ordinary launch checks instead, directly violating the task's first-ranked rule.
2. **Its tests address hidden losses, not just smaller files.** Variant C §7 checks all claim classifications and result-file rows, duplicate accounting timestamps, exact byte boundaries, replay allowances and a competing lock holder. The [daily counter](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:905) counts each timestamp occurrence, so preserving duplicates matters.
3. **It keeps acceptance honest.** Variant C §§6-7 explicitly blocks a deletion release instead of calling observation a completed bound; its serializer reuses existing save bytes and its deletion machinery is deliberately absent (§3).

#### Weaknesses identified in the other variants
1. **Both deletion proposals accept a forbidden change.** Variant A §8 admits a returning exhausted issue may launch on its standing approval instead of waiting for reset. Variant B §8 calls relaxing that launch block low risk; neither supplies the paired regression test that would compare this returning issue against the untrimmed refusal.
2. **No prior watcher launch does not mean no policy remains.** Variant A §2 says deletion loses “only” attempts and backoff; Variant B §2 accepts restarting attempts. The [failure transition](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:603) preserves and increments attempts until refusal, and elapsed backoff does not erase them. A's extra waiting period delays this policy change without proving it safe.
3. **Their successful fixtures do not settle the disputed safety condition.** Variant A §7 checks that previously launched states survive; Variant B §6 narrows its launch-preservation requirement to a “previously launched issue.” Both exclude the exhausted-attempt counterexample their own risk sections acknowledge.

#### Concessions about my variant
- **C does not solve growth.** Its own §§4, 8 and 10 say the mixed-store shrink criterion remains blocked; nine hours covers an interim observation change, not a comparable completed deletion feature.
- **C protects more than the immediate launch-block rule requires.** An elapsed failure below the attempt limit can already retry; keeping it preserves future retry policy rather than a permanent current refusal (Variant C §2; failure transition cited above). That alone would not prove every possible deletion unsafe.
- **Borrow B's explicit validation-and-load check and honest documentation update.** Variant B §§6-7 requires both; C §7 tests serialization round trips but does not explicitly require validation after every housekeeping fixture, and C has no design update.
- **Status expands an output contract and uses full serialization memory.** C §§4 and 8 acknowledge the chosen surface and memory cost. A/B's audit approach is a defensible alternative if its log-retention cost is accepted.

#### Shared assumption responses
- **Launch-block interpretation (A-003): REJECT.** The task forbids losing any launch-blocking entry, not just a record of a previous watcher launch; A §8 and B's Corrections admit exhausted-attempt records block first launches too.
- **Value of shipping now (A-004): QUALIFY.** Synthetic large stores are appropriate preventive tests, but cannot excuse weakening a refusal or pretending dominant protected records become bounded (A/B §4). The seed's live-size figure is historical supplied evidence, not independently checked live state.
- **Checking only healthy saving cycles (A-005): REJECT.** The [final commit](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:2150) can save a dirty document despite a stop; the [locked body](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1172) commits after catching a stop. A/B §3 measure before testing discovery availability; C §4 also adds independent status observation.
- **Harmless repeated warnings (A-006): REJECT.** Extra lines consume a finite [audit budget](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/audit.py:133), including a 256 KiB status tail. Existing discovery warnings establish precedent, not proof that another recurring warning cannot displace useful history.

#### Per-point positions
| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| Layout (S-001) | TIE | 95 | All preserve the required sections; moving corrections changes no test obligation. |
| Rule and risk presentation (S-002) | A | 80 | A §§2, 8 links each risk to a guard, making review easier despite the disputed deletion rule. |
| Test layout and coverage (S-003) | C | 85 | C §7 includes actual byte boundaries, duplicate times and lock contention, not merely more named tests. |
| Requirement form (S-004) | C | 85 | C §6 makes incomplete acceptance an explicit release blocker. |
| Deletion set (C-001) | C | 95 | A §8 and B's Corrections admit their eligible set contains a launch blocker. |
| Waiting period (C-002) | B | 85 | B §3 avoids an extra clock condition; A §2's 24-hour wait does not prove deletion safe. |
| Helper interface (C-003) | C | 90 | C §3 adds only shared serialization instead of an unsafe deletion path or unused extension point. |
| Overflow signal (C-004) | C | 80 | C §4 exposes current size without adding recurring audit lines. |
| Acceptance honesty (C-005) | C | 90 | C §7 explicitly fails shrinking acceptance; A/B's fixture passes do not preserve exhausted-attempt refusals. |
| Failure records (C-006) | C | 85 | C §2 preserves attempt history; A/B §2 explicitly discard it. |
| Exhausted-attempt records (C-007) | C | 95 | B's Corrections confirms these records block launching, exactly what C retains. |
| Effort estimate (C-008) | TIE | 90 | All §10 estimates describe different scope; C excludes deletion entirely. |
| Documentation (C-009) | B | 90 | B §6 documents what remains deferred; A marks the bound done and C omits the update. |
| Unintended launch (X-001) | C | 95 | C §8 recognizes retry refusal as safety, rather than A's no-prior-launch defense or B's low-risk acceptance. |
| Failure deletion safety (X-002) | C | 85 | C §2 preserves retry limits; A/B acknowledge resetting them without authorization. |
| Missing discovery as proof (X-003) | C | 90 | C §§2, 5 rejects absence as completion; A §8 admits returning issues can bypass reset. |
| Status visibility (X-004) | C | 80 | C §4 makes overflow directly queryable; A/B §4 choose committing-cycle warnings instead. |
| Meaning of launch blocker (A-003) | C | 95 | C §2 and B's Corrections recognize exhausted records as launch refusals regardless of prior launches. |
| Preventive value (A-004) | C | 80 | C §§4, 7 separates useful observation from falsely completed shrinking acceptance. |
| Stopped-cycle observation (A-005) | C | 85 | C §4's read-only status observation is independent of a committing cycle; the stated shared assumption is otherwise false. |
| Recurring warning volume (A-006) | C | 85 | C §4 adds no audit line; A/B §4 require recurring warnings without testing retention impact. |

#### Factual errors found
1. **B §3 overstates failed-write protection; A §7 needs a narrower injected failure.** The [save implementation](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:448) replaces bytes before changing permissions and synchronizing the directory. An error in those later operations does not restore the old bytes. C §7 correctly limits its old-file assertion to failure before replacement.
2. **The diff analysis misstates checking on stopped cycles.** Its promoted saving-cycle assumption is contradicted by the commit source cited above and by A/B's measurement-first algorithms (§3); no discovery prevents deletion, not necessarily measurement.
3. **The seed overstates closed-issue invisibility.** Its Known Context says a closed entry is “never read until” reopening, but coordinator discovery reads claimed entries independently of that filter; B's Corrections and C §5 correctly reject the broad statement.
4. **C's universal impossibility wording is too strong.** C §§1-2 and 7 establish no selected deletion class, not a mathematical proof that no safe subset of elapsed failures can exist. The exhausted-record counterexample defeats A/B as written; it does not settle every narrower proposal.

Static inspection only. No tests, network calls, live-state inspection or source changes were performed; growth remains unresolved.

## Round 2: Rebuttals

### Variant A Rebuttal

Every `file:line` below was re-read this round at d865ad2fc. "Design" means `docs/designs/issue-watcher.md`.

#### 1. Responses to criticisms of Variant A

Steelman: C's best point is that a `failed` entry carries future retry policy, not only history. B's best point is that every extra clause is test surface the brief did not ask for.

1. **Tombstone eligible (B, C).** Conceded in Round 1 and kept. `cycle.py:1643-1644` sends it to `_reclaim`, which claims or skips and never launches (`cycle.py:1473-1485`). Only a T-13 reset removes it (design:506).
2. **"Age clause is a clock dependency for a narrow case" (B).** Counter, with a better reason than my Round 1 one. A `failed` entry still in backoff blocks a launch now: `cycle.py:1645-1646` sends it to `_reclaim(c, "in_backoff")`. With no guard, B drops it after one missed discovery, and the returning issue can launch inside its backoff (B concession 5). The guard makes the entry non-blocking at drop time. It is not a proof of completion.
3. **"`trim_eligible` seam is speculative" (B).** Conceded as a justification. The predicate stays only because the parametrized test calls it.
4. **Two warnings (B).** Conceded. Use B's single `store_size_limit`.
5. **"No prior launch does not mean no policy remains" (C).** Partly conceded. A `failed` entry at `attempts` 2 is one failure away from the tombstone (`record.py:614-623`). Dropping it restarts the count, which can postpone that future block. Counter: it removes no block that exists at drop time, and any later launch must pass every check, as T-2 and T-4 already allow (design:495, 497). The PR must flag it as owner-visible.
6. **"Fixtures exclude the counterexample" (C).** Accepted. Tests must show the tombstone and an in-backoff `failed` entry survive.
7. **"Failed-write test too broad" (C).** Accepted. The failure must be injected before the replace (see section 2).
8. **"A marks FU-11 done" (C).** Conceded.

#### 2. Facts re-verified this round

- `cycle.py:1643-1646`: `abandoned` goes to `_reclaim(..., "already_dispatched")`; a `failed` entry not past backoff goes to `_reclaim(..., "in_backoff")`. `cycle.py:1473-1485`: `_reclaim` ends in `_claim` or `raise _Skip(fallback)`.
- `cycle.py:1328-1336`: a failed discovery raises before `self.discovered` is set; `discovery_count` warns on every discovery at or above the threshold.
- `cycle.py:2155-2166`: `set_last_completed` sets `changed = True` on every cycle with no stop and exit 0, so every healthy cycle saves.
- `cycle.py:1997-2001`: unknown replay selects from all entries with no discovery filter.
- `cycle.py:2330-2342`, `2408-2409`: `status` calls `log.read_tail()` once; a cut window is reported as `limited`.
- design:545: crash point C1, "no entry (or `failed`)", "re-evaluates normally; may launch once". design:551: at-most-once rests on `launches == 0`. design:495, 497: T-2 and T-4.
- `record.py:603-635`: `fail` runs from none or `failed`, increments `attempts`, becomes `attempts_exhausted` at 3; `backoff_elapsed` needs `attempts < 3` and 10 minutes, and raises for any other state. `record.py:235-238`: `failed` must have `launches == 0`.
- `record.py:448-456` with `swarm/atomic.py:22-38`: temporary file written and synced, `os.replace`, then `os.chmod`, then `_fsync_dir`. A failure before the replace keeps the old file; a failure in `chmod` or the directory sync leaves the new file on disk.
- `audit.py:121-126`: warning reasons. `audit.py:133-134`: rotate at 5 MiB, 4 old files. `audit.py:143`: status tail budget 256 KiB. `audit.py:276-287`: `read_tail` reads only `audit.jsonl` and `.1`, newest first, within that budget.

#### 3. Answers to disputes D1 to D5

**D1, removal set.** Remove an entry only when `state == "failed"`, `launches == 0`, `consumed_at`, `pending_at` and `operation_id` are null, `record.backoff_elapsed(entry, now)` is true, discovery is complete (`discovered is not None`) and the issue is absent from it. Everything else stays, the tombstone included. At drop time the entry blocks nothing (design:495), and any later launch is a first launch that passes every check (design:545, 551). The cost is a restarted attempt count, flagged in the PR. If the panel rules that a postponed future block counts as losing a launch-blocking entry, I accept C's empty set with C's honesty requirement. I reject B's tombstone drop under any flag.

**D2, age clause.** The fields and the complete discovery read are the proof; time is only a guard. A guard is still required, because an in-backoff `failed` entry blocks a launch now. Rule: reuse `record.backoff_elapsed`; no new constant. I drop my 24-hour clause, which only rate-limited counter resets.

**D3, overflow signal.** One closed warning, `store_size_limit`, with `store_bytes` and `trimmed_entries`, appended after `save` returns, on each saving cycle whose saved size is above 1,048,576 bytes. No `status` key. Since every healthy cycle saves (`cycle.py:2160-2162`), that is one line per healthy cycle while over the limit, the same rate as `discovery_count`. Volume: rotation caps the log at 5 MiB times 5 files; `status` reads a fixed 256 KiB byte budget, so each line shortens the `status` window by its own length, and a cut window shows as `limited`. Once per day, or only when the size changes, needs the last size or last warning time: a new store field (schema change) or an audit read inside the cycle. I reject both. A throttle is a follow-up if the owner asks.

**D4, acceptance honesty.** The PR uses `Refs #821`, not `Fixes`, and carries: "This change removes only launch-free `failed` entries past their backoff. It does not bound a store made mostly of `claimed` entries, which keeps growing and is reported by the `store_size_limit` warning. The 1 MiB acceptance test passes on a synthetic mixed store, not on any real store." The spec names a follow-up (a durable completion record, an owner decision) without filing it.

**D5, tests.** Keep C's byte-exact stores at 1,048,575, 1,048,576 and 1,048,577 bytes; a parametrized "fails any clause" test over every state, including the tombstone and an in-backoff `failed` entry; a backoff boundary test (one second before, and at, `updated_at` plus 10 minutes); the day-cap test at the 24-hour boundary; B's validate-and-load round trip; the mixed store above 1 MiB; dry run, no discovery, idempotence, only `entries` change; cycle tests for re-arm, unknown replay, no launch for protected entries, and coordinator claims before and after. The failed-write test makes `write_prepared_bytes` raise before the replace and asserts old bytes and no warning. The spec states that a `chmod` or directory-sync failure leaves the trimmed file with no warning line. Drop C's lock test: the trim sits inside the existing locked `_commit_store`.

#### 4. Final positions on the 11 unresolved points

| Point | Winner | Conf. | Merged-spec wording |
|---|---|---|---|
| S-003 | A | 60 | "One test table per file, each test mapped to a requirement, including C's three byte-exact stores." |
| S-004 | TIE | 55 | "Requirements tagged MUST, SHOULD or MUST NOT, including a MUST NOT for the in-flight cap, W14 and W15." |
| C-001 | A | 65 | "Only launch-free `failed` entries past backoff and absent from a complete discovery read may be removed; the tombstone stays." |
| C-003 | A | 55 | "`serialize_store` feeds `save` and the size check; `trim_store(doc, discovered, now, limit)` returns `(doc, removed, size)` and checks state before `backoff_elapsed`." |
| C-006 | A | 60 | "A `failed` entry is removed only when `backoff_elapsed` is true; the restarted attempt count is named in the PR." |
| C-009 | B | 60 | "Add design row T-16; FU-11 becomes 'partly built by issue 821: `failed` entries trimmed; `claimed` unbounded'." |
| X-002 | A | 60 | "Removing a past-backoff launch-free `failed` entry permits no launch that current checks refuse, but can postpone a future tombstone." |
| X-003 | TIE | 60 | "Absence from a complete read shows only that `_examine` will not read the entry; the fields are the proof; `unknown` stays." |
| A-004 | A | 65 | "Built now as preventive work; the acceptance test passes on a synthetic store, stated in a `Refs` PR." |
| A-005 | TIE | 70 | "Size is measured on every saving commit; removal needs a complete discovery read." |
| A-006 | B | 60 | "One `store_size_limit` line per saving cycle while over the limit; no stored throttle state." |

#### 5. What I changed my mind about

The 24-hour clause (replaced by `backoff_elapsed`); "a restarted count is free" (it can postpone a tombstone); two warnings (now one); FU-11 "done" (now partly built); failed-write wording (a trim can land unlogged); audit volume (now checked).

#### 6. What would still make me refuse the merged spec

1. The tombstone, any `abandoned` entry, or any entry with `launches` 1 or a non-null `consumed_at`, `pending_at` or `operation_id` is eligible, under any flag.
2. A `failed` entry can be removed before its backoff has elapsed.
3. Removal runs with `discovered is None`, outside the locked `_commit_store`, or in a dry run.
4. The PR or FU-11 says the store is bounded, or uses `Fixes #821`, without the D4 sentence.
5. A new stored field, schema bump, `status` key, stateful throttle, in-flight cap, or W14 or W15 work.
6. C's empty set is chosen but the spec still claims to meet the acceptance criterion.

### Variant B Rebuttal

All lines below were re-read in the worktree at d865ad2fc. "Design" is `docs/designs/issue-watcher.md`.

#### 1. Responses to criticisms

Steelman first. A's strongest point: an in-backoff `failed` entry is a launch block today, so my "no age clause" was wrong. C's strongest point: judging rule (1) says never lose a launch-blocking entry, and the tombstone is one.

1. **Tombstone (A, C): conceded, and I now drop it from B.** `cycle.py:1643-1644` sends it to `_reclaim`, which claims or raises `_Skip` and never launches (`cycle.py:1473-1485`). Only `reset` removes it (design:506). Dropping it also removes a clause (`failed` only), which is simpler.
2. **No guard for an in-backoff `failed` entry (A): conceded.** `cycle.py:1645-1646` sends it to `_reclaim(c, "in_backoff")`, the same no-launch path. My Round 1 only saw the counter reset, not this.
3. **A's 24-hour clause: still contested; A's replacement accepted.** Time is a guard here, not proof, but 24 hours is a new constant. `record.backoff_elapsed` (`record.py:628-635`) already says "this entry blocks nothing now". I take it, so my "no clock" claim goes: `trim_store` takes `now`, as design:510 says every transition does.
4. **`TrimReport` (A): conceded.** A tuple `(doc, removed, size)` is enough: warn when `removed` is non-empty or `size` is above the limit. That equals "size before trim above the limit".
5. **14 h estimate (A): conceded.** About 10 h.
6. **B's failed-write wording (C): conceded.** `save` replaces the file at `record.py:454`, then runs `chmod` (455) and the directory sync (456). A failure there leaves the trimmed file on disk with no warning. "The prior file survives" is true only for a failure before the replace.
7. **`cycle.py:1333` cite (A): conceded.** The stop is `cycle.py:1331`; line 1333 assigns `self.discovered`. Also `mark_pending` writes are `record.py:662-675`.
8. **REQ-011 wording "previously launched issue" (C): conceded.** It excluded the very counterexample (the tombstone) B's risk table named. The merged requirement is a paired test (D5).
9. **"The audit tail is already read by status" (my own unverified line): now verified.** `cycle.py:2340` calls `log.read_tail()`.
10. **C's status object: still contested.** It leaves no history, and C's own concession says it costs a full serialization on every read-only poll.
11. **C's empty set: contested.** A launch-free, past-backoff `failed` entry blocks nothing (`cycle.py:1645` falls through to the full checks; design:495 "re-runs every check"). Keeping it gives up rule (2) for no gain under rule (1).

**A's Round 2 movements.** Accepted: drop the 24-hour clause for `backoff_elapsed`; one warning named `store_size_limit`; FU-11 reads "partly built"; the PR flags the restarted attempt count; the failed-write wording; dropping C's lock test. Contested: A's fallback "if a postponed future block counts as losing a launch-blocking entry, I accept C's empty set". It does not count. A block that does not exist yet cannot be lost, and a dropped entry never permits a launch current checks refuse. Also contested: A's "each line shortens the window status sees" as a cost. See section 2.

#### 2. Facts re-verified this round

- `cycle.py:1643-1644` (tombstone to `_reclaim`), `1645-1646` (in-backoff to `_reclaim`), `1473-1485` (`_reclaim` claims or skips, never launches).
- `cycle.py:1328-1336`: failed discovery raises before `self.discovered` is set; `discovery_count` warns every discovery at 80 or more.
- `cycle.py:2150-2166`: `changed = self.dirty` has no stop check, so a stopped dirty cycle saves. `2160-2162`: `set_last_completed` runs when `stop_reason is None` and exit is 0, and sets `changed = True`. A's claim holds: every healthy cycle saves.
- `cycle.py:2200-2225`: every cycle already appends its decision lines plus one cycle line; warnings are appended before the cycle line.
- `record.py:235-238`: `launches == 1` needs `consumed_at` and `pending_at`; `failed` needs `launches == 0`. `record.py:603-635`: `fail` counts attempts and writes the tombstone at 3; `backoff_elapsed` raises for non-`failed` states. `record.py:638-675`: `mark_pending` is the only writer of `launches`, `consumed_at`, `pending_at`.
- `record.py:448-456`: serialize, `write_prepared_bytes`, `chmod`, directory sync.
- Design:545 (C1 "no entry (or `failed`)": "may launch once"), :551 (at-most-once argument), :495-497, :506, :905 (FU-11). Design:490 says each transition gets "one function and one test", so a trim needs a T-16 row.
- `audit.py:121-129`: closed warning reasons. `133-134`: rotate at 5 MiB, 4 old files. `143`: `STATUS_TAIL_BYTES = 256 KiB`. `276-287`: `read_tail` reads only `audit.jsonl` and `.1`. `174-175, 357-358`: `exhausted` is set when the budget stops the reader before the start of a file; `cycle.py:2406-2409` reports that as `limited`.

**Audit volume decision.** One warning per saving cycle while over the limit is acceptable. A healthy cycle already writes a cycle line, so this adds one line of similar size, the same rate as `discovery_count`. The log rotates, and `limited` is the normal report once the current file exceeds 256 KiB (I did not measure a live log, so I do not claim how often that is). Throttling needs the last size or time stored (a new field) or an audit read inside the cycle. Both are worse. A protected-only store over 1 MiB is the condition the owner should see every cycle.

#### 3. Disputes D1 to D5

**D1 (removal set).** Removable only when `state == "failed"`, `launches == 0`, `consumed_at`, `pending_at` and `operation_id` are null, `backoff_elapsed(entry, now)` is true, `discovered is not None` and the issue is not in it. The tombstone and every other state stay. I **no longer defend dropping the `attempts_exhausted` tombstone**; I concede it plainly. Dropping a `failed` entry is safe under rule (1): it blocks nothing at drop time, and any later launch passes every check. The cost is the restarted attempt count, which can postpone a future tombstone (`record.py:614-623`). The PR names that as an owner-visible retry-policy change.

**D2 (age).** No age clause. The proof is the validated fields plus a complete discovery read. `backoff_elapsed` is a guard against dropping a present block, not a proof of completion, so the seed's "not age" is kept in spirit. No new constant.

**D3 (overflow signal).** One closed warning, `store_size_limit`, with `store_bytes` (after the trim) and `trimmed_entries`, written after `save` returns, whenever the size before the trim was above 1,048,576. No `status` key, no stored throttle. If the owner finds it noisy, a throttle is a follow-up.

**D4 (honesty).** The PR says `Refs #821`, not `Fixes`, and carries: "This change removes only launch-free `failed` entries past their backoff and absent from a complete discovery read. It does not bound a store made mostly of `claimed` entries, which keeps growing and is reported by the `store_size_limit` warning. The 1 MiB acceptance test passes on a synthetic mixed store, not on any real store." The spec names the follow-up (a durable completion record, an owner decision) and does not file it.

**D5 (tests).** Keep: one byte-exact test at 1,048,575, 1,048,576 and 1,048,577 bytes through the real `FileStore.save` (C); a backoff boundary test (one second before and at `updated_at + 10 min`, A's idea retargeted); the day-cap test at the 24-hour boundary; B's validate-and-load round trip; a parametrized "keeps any entry failing a clause" test that includes the tombstone, an in-backoff `failed` entry and a discovered issue; dry run, no discovery, idempotence; and a **paired cycle test**: the same returning issue, run against the trimmed and the untrimmed store, makes the same launcher calls (this is the test C said both deletion variants lacked). The failed-write test patches `write_prepared_bytes` to raise before the replace, and the spec says a later `chmod` or directory-sync failure can leave a trimmed file with no warning. Drop C's lock test: `_commit_store` runs inside the existing lock (`cycle.py:1162-1177`) and no locking changes.

#### 4. Final positions

| Point | Winner | Conf. | Merged-spec wording |
|---|---|---|---|
| S-003 | A | 55 | "One table per test file, each test tied to a requirement, plus one byte-exact threshold test at 1,048,575, 1,048,576 and 1,048,577 bytes." |
| S-004 | TIE | 55 | "Requirements are tagged MUST, SHOULD or MUST NOT, with MUST NOT lines for the in-flight cap, W14 and W15, and a MUST that the change is not described as bounding a `claimed`-heavy store." |
| C-001 | A | 70 | "Only a launch-free `failed` entry past its backoff and absent from a complete discovery read may be removed; every other entry, including the `attempts_exhausted` tombstone, stays." |
| C-003 | A | 60 | "`serialize_store(doc)` is shared by `save` and the check; `trim_store(doc, discovered, now, limit)` returns `(doc, removed, size)`; no report type." |
| C-006 | A | 65 | "A `failed` entry goes only when `backoff_elapsed` is true; the restarted attempt count is an owner-visible change named in the PR." |
| C-009 | TIE | 60 | "Add design row T-16 for `trim_store`, and change FU-11 to partly built: `failed` entries trimmed above 1 MiB, `claimed` entries unbounded pending a completion record." |
| X-002 | A | 65 | "Removing a launch-free `failed` entry past its backoff cannot cause a launch current checks refuse; it can postpone a future `attempts_exhausted` block." |
| X-003 | TIE | 60 | "Absence from a complete discovery read shows only that `_examine` will not read the entry this cycle; the launch-free fields are the safety proof, and `unknown` stays because replay ignores discovery (`cycle.py:1997-2001`)." |
| A-004 | A | 60 | "The bound is built now as preventive work; its acceptance test passes on a synthetic mixed store, and the PR says so and uses `Refs`, not `Fixes`." |
| A-005 | TIE | 70 | "Size is measured on every saving commit, including a dirty stopped cycle; removal needs a complete discovery read." |
| A-006 | B | 65 | "One `store_size_limit` warning per saving cycle while the size before the trim is above the limit; no new stored state to throttle it." |

#### 5. What I changed my mind about

1. The tombstone must stay. Rule (1) says never lose a launch-blocking entry, and the code shows it blocks.
2. A time guard is needed, because an in-backoff `failed` entry is a block now. I wrongly saw only the counter cost. The right guard is the existing `backoff_elapsed`, not 24 hours and not nothing.
3. "No clock" was a style preference, not a requirement; `now` is fine.
4. `TrimReport` and the 14 h estimate go.
5. B's "prior file survives a failed save" was too broad.
6. B's REQ-011 was worded so that it hid the tombstone case. A paired trimmed-versus-untrimmed test replaces it.

#### 6. What would still make me refuse the merged spec

1. Any entry with `launches` 1, `consumed_at`, `pending_at` or `operation_id` set, any `pending`, `launched`, `unknown`, `claimed` or `abandoned` entry, or the tombstone, is removable under any flag.
2. A `failed` entry can go before its backoff has elapsed.
3. Removal runs with `discovered is None`, outside `_commit_store` under the lock, or in a dry run.
4. The PR or FU-11 says the store is bounded, or the PR uses `Fixes #821`, without the D4 sentence.
5. The spec adds a stored field, a schema bump, a `status` key, a throttle that needs saved state, an in-flight cap, or W14 or W15 work.
6. The spec takes C's empty set but still says the acceptance criterion is met.

### Variant C Rebuttal

#### 1. Responses and the converged removal rule
**Steelman.** A now protects existing refusals. B now reuses the existing retry-wait check. This is safer and smaller than either original proposal.

**Empty deletion set and acceptance claim, criticized by both rounds:** partly conceded. A past-backoff failure has no current refusal; the design's crash table treats it like no entry. My claim that no narrower candidate class exists was too strong. Neither fact proves unchanged future refusals.

**Counterexample to unqualified safety:** seed a launch-free `failed` entry updated at 10:00, attempts 1, all proposed null fields, absent from complete discovery. At 10:10 an oversized store drops it. The clock moves back to 10:09; discovery now includes the issue. With unchanged approval, no marker, no rate-limit wait, room under the daily cap and all other checks passing, the untrimmed store refuses in backoff; the trimmed store can launch. The wait is recomputed from time, not permanently discharged: /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:628-635 and /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1645-1659. Direct clock reads and warning-only skew handling are in /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1014-1015,1295-1300. This is a source-derived scenario, not an executed test. No block exists at deletion; afterward the missing entry would again block. I found no claimed-work or daily-count counterexample with every guard intact.

**Attempts criticism:** concede the immediate distinction, counter blanket equivalence. Attempts 2, deletion, then another pre-launch failure yields attempts 1 instead of the exhausted-attempt refusal. Both advocates now acknowledge this delayed policy change.

**Status criticism:** concede the extra output contract, serialization cost and missing audit history. Accept one warning without a status addition. Contest B's dismissal of retention cost: rotation cannot stop extra lines consuming the 256 KiB status window.

Accept both movements on retaining exhausted-attempt records, replacing 24 hours with the existing wait check, tuples, honest partial delivery, `Refs`, and pre-replacement failure wording. Accept dropping my duplicate lock test because existing coverage checks refusal and unchanged files. Contest unconditional paired-test equivalence, A's final-size-only warning trigger, and both advocates' unqualified future launch-safety claim.

#### 2. Facts re-verified this round
Source spans read directly, not borrowed from advocates:

- /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1008-1021,1162-1179,1208-1307,1328-1336,1473-1502,1605-1748,1760-1777,1982-2006,2138-2227,2330-2344,2406-2410. Includes refusal branches at 1643-1646, claim-or-skip recovery at 1473-1485, and saving after stops at 2150-2166.
- /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:193-272,448-497,508-520,603-675,895-972. Includes attempts and wait at 603-635, replace-before-permissions ordering at 448-456, and duplicate-preserving daily counting at 905-909.
- /home/coder/workspaces/worktrees/IronClaude/issue-821/docs/designs/issue-watcher.md:490-554,902-906. Includes normal re-evaluation at 545, not a promise of time-independent eligibility.
- /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/audit.py:121-180,230-294. Warning table, 5 MiB rotation with four backups, 256 KiB status budget, current-file-plus-one-backup reader.
- /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/github.py:1405-1421. Truncated discovery fails closed.
- /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_pipeline/discover.py:201-228,395-423. Only claimed entries feed claim rows and result-file scanning.
- /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/swarm/atomic.py:22-39. Replacement follows temporary-file synchronization.
- /home/coder/workspaces/worktrees/IronClaude/issue-821/tests/issue_watch/test_cycle.py:2170-2201. Existing competing-lock coverage.

The tally, all five advocate statements, corrected comparison, three blind specifications and seed were also read in full. No required source was missing.

#### 3. Rules for the five open disputes
**Removal set (D1).** Retain every entry under the unconditional safety requirement. The converged predicate proves only no refusal at deletion time. Do not silently assume clocks never move backward. If that narrower guarantee is explicitly accepted, allow only launch-free failures past the existing wait and absent from complete discovery, and disclose the restarted attempts. No claimed-work or accounting exception.

**Waiting period (D2).** Reject 24 hours. Under any authorized narrowed rule, call `record.backoff_elapsed` only after checking the state is `failed`; this preserves the attempt-limit guard as well as the 10-minute boundary. Time remains a guard, not durable completion proof.

**Overflow reporting (D3).** One `store_size_limit` warning, meaning the store exceeded the byte threshold, after successful saving when the pre-trim size exceeded 1,048,576; report final bytes and removed count. No saved throttle or status expansion. Accept the shorter audit history explicitly, not as harmless by proof of rotation.

**Acceptance honesty (D4).** Use `Refs #821`, not `Fixes`. Required sentence: "This is not a general store bound: claimed entries remain unbounded; shrinking acceptance is blocked unless the narrower failure-deletion guarantee is accepted, and any resulting pass uses a synthetic store." Describe durable completion evidence as deferred work, without inventing or filing a follow-up number. Add the design transition row only if deletion is authorized; never mark the existing follow-up complete.

**Exact acceptance-test list (D5).** The proposed names below define the merged test inventory; deletion-dependent cases remain release gates, not expected failures counted as success:

- `test_w13_serialized_bytes_match_saved_file`: escaped text, newline, real save/load.
- `test_w13_threshold_is_strict`: valid 1,048,575/576/577-byte stores through saving.
- `test_w13_mixed_store_shrinks`: oversized eligible failures plus every protected state.
- `test_w13_protection_clauses`: each non-null guard, every state, every abandonment reason, attempts at limit, discovered failures.
- `test_w13_backoff_boundary`: failures one second before and exactly at ten minutes.
- `test_w13_clock_rollback_preserves_refusal`: 10:10 deletion followed by 10:09 rediscovery, paired against retained history.
- `test_w13_retry_history_divergence`: attempts 2 plus one later failure, comparing retained and deleted histories.
- `test_w13_no_discovery`: oversized store with failed/truncated discovery.
- `test_w13_pure_idempotent_valid`: reversed insertion order, unchanged input and non-entry fields, second pass, validation and load.
- `test_w13_accounting_boundary_and_duplicates`: entry/log timestamps at cutoff, cutoff plus one second, now, future, repeated timestamps.
- `test_w13_protected_only_overflow`: oversized protected entries, unchanged exit, one valid warning.
- `test_w13_returning_issue`: paired stores, unchanged clock/history, fresh approval, no unauthorized launch.
- `test_w13_preserves_rearm_and_unknown_replay`: authorized/unauthorized moves, retry gate, spent allowance, marker floors and accounting.
- `test_w13_claim_discovery_survives_overflow`: all claim classifications and result-file rows.
- `test_w13_dry_run_preserves_store`: oversized bytes and modification time, existing shadow output allowed.
- `test_w13_save_failure_before_replace`: injected pre-replacement failure, unchanged loadable old bytes, no trim warning; later permission/sync failures do not promise rollback.
- `test_w13_warning_contract`: valid integer keys, successful shrink, residual overflow, dirty stopped save, one warning each.

Retain existing `test_lock_held_is_exit_75_with_zero_calls_and_one_line__fr017_fr020`; do not add another lock test.

#### 4. Final positions on the unresolved points
| Point | Winner | Confidence | Merged-spec sentence |
|---|---|---|---|
| Test coverage (S-003) | C | 90 | Keep byte-exact, accounting, rollback and paired-history tests with explicit seeds. |
| Requirement form (S-004) | TIE | 85 | Use MUST and MUST NOT requirements, including an honest incomplete-acceptance gate. |
| Removal set (C-001) | C | 85 | Keep entries unless the narrower, clock-dependent deletion guarantee is explicitly accepted. |
| Helper interface (C-003) | A | 75 | Share save serialization; any authorized trim takes supplied time and returns a tuple without future-proofing helpers. |
| Failure records (C-006) | C | 85 | Elapsed failure deletion changes retry history and can bypass backoff after clock reversal. |
| Documentation (C-009) | B | 90 | Document exactly what ships and leave claimed-entry bounding deferred. |
| Failure safety (X-002) | C | 85 | No-current-block-at-removal is weaker than unchanged future launch refusals. |
| Missing discovery (X-003) | TIE | 90 | Complete-read absence is a selection guard, never completion proof. |
| Preventive value (A-004) | TIE | 80 | Preventive work is useful but synthetic shrinking does not establish a general bound. |
| Saving-cycle measurement (A-005) | TIE | 95 | Measure every saving commit, including dirty stopped cycles; removal requires complete discovery. |
| Warning volume (A-006) | B | 85 | Emit one warning per oversized saving cycle and acknowledge the reduced history window. |

#### 5. What changed my mind
A narrower class is non-blocking at deletion time. Observation alone need not be shipped as my proposed status object. One audit warning is sufficient despite its real retention cost. Existing lock coverage is enough. The 24-hour clause is unnecessary. The remaining disagreement is future refusal preservation, not whether every elapsed failure blocks immediately.

#### 6. Grounds for refusal
Refuse an unconditional safety claim that ignores the clock counterexample or retry-history divergence; removal of exhausted-attempt records or claimed/launch/accounting protection; trimming without the existing lock, complete discovery or real-write mode; unsupported whole-save rollback promises; new schema, concurrency cap or sibling work; or calling blocked acceptance complete.

Static inspection only. No tests, network, live-state inspection or source changes; the backward-clock scenario still needs execution.

## Round 2.5: Invariant Probe

Full table in `invariant-probe.md`. Result: 26 findings, 16 ADDRESSED, 10 UNADDRESSED (HIGH 0, MEDIUM 5, LOW 5). No HIGH unaddressed item, so the invariant gate does not block convergence. MEDIUM unaddressed items INV-001, INV-002, INV-008, INV-018, INV-023 are logged as warnings and enter the refactoring plan as required additions.

## Scoring Matrix

Winner = the variant whose approach the advocates (by majority of three) judged superior after Round 2, or TIE. Confidence follows the protocol: unanimous with strong evidence 90-100, clear majority 70-89, contested 50-69.

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|------------------|
| S-001 | TIE | 90% | Unanimous in Round 1: layout differs only in where the corrections list sits. |
| S-002 | A | 65% | A and C pick A's guard-linked risk table; B calls it a tie. |
| S-003 | A | 60% | A and B pick A's per-file, requirement-mapped tests; C dissents for its byte-exact and rollback tests, which the merge adds. |
| S-004 | TIE | 75% | Unanimous in Round 2: MUST, SHOULD and MUST NOT tags with MUST NOT scope lines. |
| C-001 | A | 70% | A and B converge on removing only launch-free `failed` entries; C dissents (keep all unless a narrower guarantee is accepted). |
| C-002 | B | 80% | No 24-hour clause; A drops it and keeps `backoff_elapsed` as a guard; C rejects 24 hours. |
| C-003 | A | 85% | Unanimous in Round 2: shared `serialize_store`, tuple return, `now` passed in, no `TrimReport`. |
| C-004 | B | 85% | One `store_size_limit` warning; A moves to it, C accepts it; no status object. |
| C-005 | TIE | 75% | A and B: met in a fixture; C: met only if the narrower guarantee is accepted; all agree on `Refs` and the honesty sentence. |
| C-006 | A | 70% | A and B: drop a `failed` entry only when `backoff_elapsed`; C dissents on the restarted attempt count (documented as owner-visible). |
| C-007 | C | 95% | Unanimous after A and B concede: the `attempts_exhausted` tombstone stays. |
| C-008 | A | 65% | A about 10 h; B about 10 h after dropping `TrimReport`; C's 9 h buys no deletion. |
| C-009 | B | 70% | FU-11 "partly built" and a design T-16 row; A moves to B's wording; C agrees. |
| X-001 | C | 95% | Dropping the tombstone relaxes a block under a standing approval; conceded by A and B. |
| X-002 | A | 65% | A past-backoff `failed` entry blocks nothing at drop time; removal can postpone a later tombstone (INV-001); C dissents. |
| X-003 | TIE | 85% | Unanimous: absence from discovery only selects; the entry's own fields are the safety proof. |
| X-004 | TIE | 85% | No `status` key: A and B agree, and C accepts one audit warning instead. |
| A-003 | C | 85% | "Blocks a second launch" is too narrow: the tombstone blocks a first launch; A and B qualify or concede. |
| A-004 | A | 65% | Build now as preventive work, state the fixture-only pass and use `Refs`; C rates it a TIE. |
| A-005 | TIE | 85% | Measure on every saving commit; removal needs a complete discovery read. |
| A-006 | B | 80% | One warning per saving cycle, no throttle state; unanimous after Round 2. |

## Convergence Assessment
- Points resolved: 21 of 21
- Alignment: 100%
- Threshold: 75%
- Status: CONVERGED
- Taxonomy coverage: L1 (S-001, S-002, C-009), L2 (S-003, S-004, C-003, C-004, C-005, C-008, X-004, A-004) and L3 (C-001, C-002, C-006, C-007, X-001, X-002, X-003, A-003, A-005, A-006) are all covered (AD-5 gate passed).
- Invariant gate (AD-1): 0 HIGH-severity UNADDRESSED items; 5 MEDIUM UNADDRESSED items (INV-001, INV-002, INV-008, INV-018, INV-023) are warnings, not blockers.
- Unresolved points: none
- Residual dissent (a 2 of 3 majority with Variant C opposed): S-003, C-001, C-005, C-006, X-002, A-004. Variant C's condition: keep every entry unless the narrower guarantee (no block at deletion time, clock not moving backwards, attempt count restarts) is explicitly accepted. The merge accepts it and states it in the spec.
