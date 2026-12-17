# Round 1: Advocate statement for Variant A (architect)

## Position summary

A gives every governed level one adoption path (the existing `none` path, level as a parameter), with a versioned handoff module and an idempotent `retire` verb, so a later level or check is a new field or row, not a new code path. It needs two fixes from C (timeout handling, approval recheck), not a redesign.

## Steelman of B

B is the smallest correct change: the claim stops after Wave 7 and the coordinator calls `cmd_launch` unchanged, so preflight, L2, nonce and `already_launched` stay as tested, and no third agent needs closing. Its root cause ("split by level, not by actor") is the best diagnosis, and its channel comparison the only real weighing of alternatives.
**Critique:** B keeps two start mechanisms (`worker-start` at `none`, `orca agent launch` otherwise), so the coordinator owns an agent it does not supervise; B's §10 admits "not Run-bound; no sweep supervision".

## Steelman of C

C is the most rigorous about failure. It alone sees that `cmd_launch` checks the launch entry (`orca_worktree.py:1757`) but writes it after launch (`:1863`), and that a timeout unlinks the pending record though "an agent may have started" (`:1832`-`1834`); I confirmed both in source. Its revision checks, `worker-list` reconciliation and approval recheck are correct.
**Critique:** these controls sit in eight paragraph-length FRs that cannot be tested one by one, state is split over two files ("Multiple files are not one transaction"), no module owns the schema, and the execution start command is never named.

## Strengths claimed

1. **One path.** A's §1 and FR-9 put "all levels on one adoption path". A reuses `worker-start` and the brief's existing nonce marker (`brief.py:74`-`80`).
2. **Clear points for extension.** `issue_pipeline/handoff.py` offers `read`/`validate`/`transition`. The schema is versioned (`sc-handoff/v1`), and FR-8 refuses an unknown version, an unknown state or a backward state move.
3. **Bounded cleanup.** `retire` closes "only handles recorded in `handoff.json`". It is idempotent (`already_retired`), and it must finish before `pending` runs, so "at most one live nonce-bound agent" exists at any time (§6, §7).
4. **Intent recorded before launch.** FR-3 writes `state: "requested"` before `orca agent launch`, and §8 makes any entry other than `failed` return `already_launched`. For the setup launch, this closes the check-then-write gap that C identifies.
5. **Testable regressions.** AC-4 requires byte-identical `brief.build(N, "plan")` output, and AC-6 requires an unchanged argv snapshot for `full --submit`.
6. **Honest risks.** R-4 (whether the `result` block works with `worker_done`) and R-5 (OB-H1 does not yet cover agents started by `worker-start`) appear in no other variant.

## Weaknesses identified in B and C

1. **B:** two start mechanisms; the coordinator-owned agent is not Run-bound (§2, §10).
2. **B:** cleanup is only a "may" (FR-9), though the issue asks for earlier agents to be closed.
3. **B:** FR-1 moves `full --submit` without saying who opens the PR.
4. **C:** `handoff.json` and `coordinator-handoff.json` duplicate state, and FR-4 admits the pair is not atomic.
5. **C:** "verify the primary coordinator is available" (FR-1) has no mechanism and is redundant with its own file queue.

## Concessions

1. A's §8 "re-running the claim is safe" is wrong after a timeout (`orca_worktree.py:1832`-`1834`) and contradicts FR-3's pre-launch write. Fix: keep `requested` on timeout and adopt C's "ambiguous startup blocks another attempt".
2. A does not recheck approval at the coordinator's wake (C-015).
3. R-1 automates a person's release step; C's `cleanup-blocked` escalation is safer until the owner decides.
4. A accepts the issue's premises unchecked; B's correction is better.

## Shared-assumption responses

- **A-001 QUALIFY:** this holds under WORKER-CONTRACT; the spec must still say how the primary coordinator is identified.
- **A-002 QUALIFY:** this holds only with an atomic replace; A already requires one, and C's fsync should be added.
- **A-003 QUALIFY:** `created`-only authorization works; the spec must state that the adoption store serializes concurrent callers.
- **A-004 REJECT:** the code shows the check-then-write gap; a start-intent entry written before the launch is required.
- **A-005 ACCEPT:** the watcher's argv stays unchanged; A's regression tests pin it.
- **A-006 ACCEPT:** byte-identical tests guard level `none`.
- **A-007 ACCEPT:** all three flag it; OB-H1 observation is required before rollout.
- **A-008 ACCEPT:** a closed `checks` list and closed fields carry no issue text.
- **A-009 QUALIFY:** a reused worktree must also be checked for a leftover pending record or agent.
- **A-010 REJECT:** approval can go stale between the claim and the wake; recheck it at `adopt-create`.
- **A-011 QUALIFY:** `retire` closes the claim terminal, which stops a resume; the spec should state this.

## Per-point table

| ID | Superior | Reason |
|---|---|---|
| S-001 | A | Sequence and roles make the actors traceable |
| S-002 | B | Root cause grounds the design |
| S-003 | A | One-line FRs map to single tests |
| S-004 | A | Stubbed and snapshot ACs are executable |
| S-005 | A | Only variant with a roles table and sequence |
| S-006 | A | Named, actionable risks, not just unknowns |
| S-007 | A | Explicit forward-only states in one module |
| S-008 | B | Only variant that weighs alternatives |
| S-009 | A | Explicit non-goals prevent scope creep |
| S-010 | A | Relative paths survive in other checkouts |
| C-001 | A | Setup agent is bounded and retired by design |
| C-002 | A | One start path, `worker-start`, for every level |
| C-003 | A | Versioned single file; C duplicates state |
| C-004 | B | Best-argued channel choice |
| C-005 | A | Recorded-handle, idempotent `retire` |
| C-006 | C | Escalation beats automating a person's step |
| C-007 | C | Persisted execution nonce survives retries |
| C-008 | C | Revision checks plus fsync are stronger |
| C-009 | C | Blocks ambiguous restarts |
| C-010 | C | Lost-reply reconciliation is explicit |
| C-011 | B | File queue already covers coordinator absence |
| C-012 | A | Concrete level, row and nonce contract |
| C-013 | A | One role flag, smallest seam |
| C-014 | B | Corrects the issue's wrong premises |
| C-015 | C | Only variant that rechecks approval |
| C-016 | A | Continuation reaches the supervised worker unchanged |
| C-017 | C | Crash-injection tests cover real gaps |
| C-018 | A | New module isolates the schema |
| X-001 | A | Issue requests a restricted initial agent |
| X-002 | A | Submit path stays unchanged under the owner rules |
| X-003 | A | One supervised start path |
| X-004 | A | Required, recorded-only closure |
| X-005 | C | Timeout may leave a running agent |
| X-006 | C | Gap is real in the code |
| X-007 | C | Person-only release stays until the owner rules |
| X-008 | A | Needed for one adoption path |
| A-001 | A | Coordinator path matches the existing contract |
| A-002 | C | Covers torn writes |
| A-003 | C | Adds explicit serialization |
| A-004 | C | Identified the contradiction |
| A-005 | A | Watcher argv regression test |
| A-006 | A | Byte-identical test |
| A-007 | A | Names the `worker-start` coverage gap |
| A-008 | B | "No issue text enters the file" is strictest |
| A-009 | C | Persists canonical worktree identity |
| A-010 | C | Rechecks eligibility |
| A-011 | A | `retire` closes the claim terminal |
