# Round 1 advocate: Variant A (architect)

All `file:line` references were re-read in the worktree at d865ad2fc. "Design" means `docs/designs/issue-watcher.md`.

## Position summary
Variant A is the right base: one pure function with a single eligibility seam, a proof built on the design's at-most-once argument, and a 24-hour age clause that keeps every dropped `failed` entry out of backoff. One amendment I concede now: the `attempts_exhausted` tombstone must be protected, because it is a launch block the design reserves for a person's `reset`. With that change A drops only stale, undiscovered, launch-free `failed` entries, meets the criterion in a fixture and says plainly that real stores of `claimed` entries stay unbounded.

## Steelman of each opposing variant
**Variant B.** The same proof as A with less machinery: no clock, one audit reason. Its comparison of four ways to retire a `claimed` entry (B section 2) is the best source-grounded argument for why `claimed` stays. Its correction that the tombstone "is a launch block, not only a record" is right; I confirmed a tombstone goes to `_reclaim`, which only claims or skips and never launches (`cycle.py:1473-1485`, `1643-1644`).

**Variant C.** Honesty under criterion (1): when in doubt, keep the entry. It is right that the tombstone "still blocks a fresh launch" (C section 2), and its REQ-W13-010 refusal to let observation pose as a finished bound is a real safeguard. Its byte-exact tests at 1,048,575, 1,048,576 and 1,048,577 bytes are the sharpest boundary tests offered.

## Strengths claimed
1. **The proof is the design's own at-most-once argument.** A clause 2 requires `launches == 0` and null `consumed_at` and `pending_at`. Design:551: "At no point can a rerun see `launches == 0` for an issue whose spawn may have started, which is the at-most-once argument." `mark_pending` is the only writer of all three (`record.py:662-675`); validation forbids `failed` with `launches != 0` (`record.py:237-238`).
2. **The 24-hour age clause closes a gap B leaves open.** Backoff is 10 minutes (`record.py:515`) and `backoff_elapsed` needs `attempts < 3` plus 10 minutes (`record.py:635`). An entry 24 hours old is never mid-backoff, so dropping it cannot release an issue early; the design treats "no entry (or `failed`)" alike: "re-evaluates normally; may launch once" (design:545).
3. **One seam for later work.** `trim_eligible` is the single place a future completion proof plugs in; caller, size check and warnings stay unchanged.
4. **Purity matches the design.** `now` is passed in, as for `prune_consumed_log` (`cycle.py:2164`); design:510: "Every function takes the document and `now` and returns a new `StoreDoc`". A adds row T-16 to design 7.4 ("one function and one test each", design:490), which ends at T-15 (design:508).
5. **Failure ordering is right.** Warnings follow `save`, so a failed write (`cycle.py:2147-2148`) never logs a trim that did not land; A still measures and warns when `discovered is None`.
6. **Every risk row names its guard** (A section 8), and `serialize` makes measured and written bytes one source (`record.py:452-454`).

## Weaknesses identified in the other variants
1. **B drops the tombstone and admits it** "relaxes a launch block" (B section 8). Design T-13 lets an `abandoned` entry leave only by `reset N --forfeit-guarantee` (design:486, 506). That breaks criterion (1). A shares this flaw (Concessions).
2. **B has no age clause**: a `failed` entry inside its 10-minute backoff can be dropped if discovery misses it once, and the issue then skips backoff when it returns.
3. **B's `TrimReport` is a new type** for four values; B's 14.0 hours exceed A's 10.25 for the same set.
4. **C keeps `failed` on a retry-policy argument, not launch safety.** "Its attempt count affects the eventual refusal" is true (`record.py:615`), but a past-backoff `failed` entry blocks no launch (design:545), no claimed listing (`discover.py:216-219` lists only `claimed`) and no day-cap count (`consumed_at` null). Keeping it gives up criterion (2) for no gain under (1).
5. **C conflates "not completion proof" with "not deletion proof".** A and B use absence only to show `_examine` will not read the entry now (`github.py:291-309`); the launch-free fields carry the safety proof.
6. **C's `status` object adds a full serialization to every read-only poll** (`cycle.py:2515-2527`), where a commit-time `len()` on the bytes being saved is free.

## Concessions about my variant
1. **The tombstone must not be eligible.** It sends the issue to `_reclaim(c, "already_dispatched")` (`cycle.py:1643-1644`), which never launches (`cycle.py:1473-1485`), and removing an `abandoned` entry is the person's T-13 decision (design:506). A cites that rule for the `pending_at` forms and then exempts the tombstone: inconsistent. Amendment: clause 1 becomes `state == "failed"`. C wins C-007 and X-001.
2. Real-world yield is then small (stale `failed` entries of closed or unassigned issues); A already says the trim "often frees little" (section 1 item 7).
3. Two audit reasons are one more than needed; B's single reason suffices.
4. `operation_id is None` is redundant for `failed`; defence in depth only.
5. A lacks C's byte-exact 1 MiB fixtures; its `limit = len(serialize(d))` test is equivalent only at function level.

## Shared assumption responses (A-003..A-006)
- **A-003: QUALIFY.** "Blocks a second launch" does rest on `launches == 1` for at-most-once (design:551), but "launch-blocking entry" in judging rule (1) must also cover the tombstone, which blocks a first launch until a person resets it (`cycle.py:1643-1644`, design:506). It does not cover a `failed` entry past backoff, which the design treats like no entry (design:545).
- **A-004: QUALIFY.** Building now is justified: FU-11 (design:905) asks for it and the amended change is small and reuses existing code. But the criterion is then met only by a synthetic fixture, and the spec must say so plainly, as A section 1 item 7 and B section 4 do.
- **A-005: QUALIFY.** `_commit_store` saves only when `changed` (`cycle.py:2155-2166`), so a non-saving cycle measures nothing. A dirty stopped cycle still saves, and A still measures and warns; only removal needs `discovered is not None` (`cycle.py:1328-1333`), and discovery fails closed at 100 (`github.py:1416-1417`).
- **A-006: QUALIFY.** The precedent is real: `discovery_count` warns every cycle at 80 or more issues (`cycle.py:47`, `1335-1336`), and the log rotates at 5 MiB x 4 (`audit.py:133-134`). Not verified: whether repeated lines crowd the small `status` tail budget (`audit.py:136-139`).

## Per-point positions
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

## Factual errors found
1. **Diff analysis A-005** says a cycle whose discovery failed "never measures". Under A, `trim_entries` returns the size when `discovered is None` and `_commit_store` still warns on a saving cycle (A section 3). Only removal is skipped.
2. **Variant A section 2, open question 2**: "a launch after the issue returns is its first" is true about `launches` but hides that a dropped tombstone was blocking that first launch (`cycle.py:1643-1644`); A's own risk table admits it.
3. **Variant B section 2, clause 4** cites `cycle.py:1333` for the stop on a truncated read; the stop is `cycle.py:1331` (`raise _Stop(read.reason)`); 1333 is the assignment of `self.discovered`.
4. **Variant C section 8**: "Delete elapsed failures ... Bypasses retry refusal". For an elapsed `failed` entry no refusal exists yet: refusal comes only at 3 attempts, when the entry becomes the tombstone (`record.py:615-623`). The row is correct for the tombstone only.
5. Checked and correct: A's `github.py:747-748`, `record.py:817-857`, `approval_record.py:44-45`, `WORKER-CONTRACT.md:478` (under `src/superclaude/core/`); B's adoption-state correction; C's tombstone claim.
