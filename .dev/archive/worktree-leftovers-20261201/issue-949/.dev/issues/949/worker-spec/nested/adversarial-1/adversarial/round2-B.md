# Round 2: rebuttal for Variant B (analyzer)

## 1. Answers to criticisms of B

**"Two start mechanisms; the coordinator-owned agent is not Run-bound" (A, C).** Steelman: one supervised path, `worker-start`, gives sweep supervision and a fresh nonce per agent. Partly conceded. Run-binding is a real gap and B only defers it (section 2, section 10). But B does not add a mechanism. `WORKER-CONTRACT.md:314` and `:316` already hold both paths, split by level. B changes who owns the worktree and leaves how the agent starts alone. A's own round 2 grants that completion already reads a launched agent's `result.md`, so the supervision loss is smaller than A's round 1 claimed.

**"FR-1 moves `full --submit` without saying who opens the PR" (A, C).** Answered with source. In `orca_worktree.py`, `--submit` is only a flag on `prompt` and `launch` (lines 1923, 1934), is legal only with level `full` (line 1950), and only adds a `submit` block to the rendered prompt (line 796). The launched agent opens the PR, whoever calls `launch`. Moving the caller changes nothing about the PR. Leaving `full --submit` on the claim path would keep two owners at a governed level, which is the bug. I now count X-002 for B, with limited confidence, because the owner never said whether submit counts as `full`.

**"`already_launched` is not a single guard" (C).** Conceded. A confirmed the same lines I had: the check precedes the write (the check near `:1757`, `record_launch` at `:1863`), so "the single guard" is overstated. B's narrower reply is that the race needs two simultaneous callers. B has one launcher, the coordinator, serialized by the `adopt-create` row. A and C both flagged that serialization as unverified (A-003), so I do not claim it. The wording should say "guard plus a serialized adoption row".

**"No approval recheck" (A, C).** Conceded (C-015). One line in FR-3 fixes it: the coordinator rechecks claim eligibility before `launch`.

**"Cleanup is only a 'may'" (A).** Partly conceded. B has no initial agent, so nothing needs a session release. The claim terminal stays open when the handle is unknown. That is hygiene, not a correctness gap, but the issue does ask for earlier agents to be closed, and B does not require it.

**"No write-integrity rules" (C).** Conceded (A-002). `handoff.md` has four fixed lines and the truth sits in `worktree.json`, but a torn file is not detected. Adopt an atomic replace. The hashes, lock and revision in C are more than a ready flag needs.

**"No roles table or sequence" (A).** Conceded (S-001, S-005).

## 2. Updated view of A and C

**A:** Its concessions (unlink-and-retry, no approval recheck, `retire` automating a person's step, setup scope resting only on the prompt) removed most of what I attacked. What remains is a third agent, a new verb and a brief change. A's design is the right base if the owner insists on an initial agent. Its roles table and sequence are the clearest artifacts in the set.

**C:** Its controls fit the code (lost-reply reconciliation, ambiguous startup blocking retry, persisted nonce). A also showed that the contract's "nothing starts while its coordinator is down" makes C's availability check a defect fix against an initial agent that starts regardless. That check is unnecessary in B, because no agent starts until the coordinator wakes. C's cost is bundled FRs, two files and a `cleanup-blocked` path that is likely to be the usual result. If the owner wants the initial agent, C plus A's sequence is the strongest.

## 3. New evidence

1. `--submit` is a prompt flag tied to level `full` (`orca_worktree.py:796, 1923, 1934, 1950`), so submit ownership follows the launched agent, not the caller.
2. The contract's "nothing starts while the coordinator is down" is met by B's design with no extra check. That moves C-011 to B.
3. The launched/failed save comment at `:1744` shows `launch` already records its own outcome. B's "coordinator records the result" needs no new store.

## 4. Table

Changed from round 1: **S-001 B→A, C-011 C→B, C-017 B→C, X-002 A→B, A-009 B→C, A-011 B→C**. Lowered confidence: C-001, C-005, C-006, X-001, X-004.

| point ID | superior variant | confidence |
|---|---|---|
| S-001 | A | 60 |
| S-002 | B | 85 |
| S-003 | A | 75 |
| S-004 | A | 65 |
| S-005 | A | 85 |
| S-006 | A | 60 |
| S-007 | C | 70 |
| S-008 | B | 95 |
| S-009 | A | 75 |
| S-010 | C | 55 |
| C-001 | B | 55 |
| C-002 | B | 55 |
| C-003 | A | 55 |
| C-004 | B | 80 |
| C-005 | B | 60 |
| C-006 | B | 55 |
| C-007 | C | 75 |
| C-008 | C | 80 |
| C-009 | C | 80 |
| C-010 | C | 75 |
| C-011 | B | 60 |
| C-012 | B | 55 |
| C-013 | B | 60 |
| C-014 | B | 90 |
| C-015 | C | 90 |
| C-016 | B | 55 |
| C-017 | C | 60 |
| C-018 | B | 75 |
| X-001 | B | 60 |
| X-002 | B | 55 |
| X-003 | B | 55 |
| X-004 | B | 55 |
| X-005 | C | 90 |
| X-006 | C | 85 |
| X-007 | C | 80 |
| X-008 | B | 55 |
| A-001 | C | 60 |
| A-002 | C | 80 |
| A-003 | C | 70 |
| A-004 | C | 90 |
| A-005 | B | 55 |
| A-006 | A | 65 |
| A-007 | B | 60 |
| A-008 | B | 65 |
| A-009 | C | 60 |
| A-010 | C | 90 |
| A-011 | C | 55 |
