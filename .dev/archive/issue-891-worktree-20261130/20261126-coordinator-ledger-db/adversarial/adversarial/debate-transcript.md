# Adversarial Debate Transcript
## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel, Round 2 sequential) plus Round 2.5 invariant probe
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (V1 sonnet:architect, V2 haiku:analyzer, V3 sonnet:backend)
- Note: Round 1 statements are condensed by the orchestrator to the claims, evidence and verdicts each advocate made; nothing was added.

## Round 1: Advocate Statements

### V1 advocate (sonnet:architect)
Position: V1 is the best base because it sits behind the existing `Store` Protocol (`record.py` 318-329), keeps T-1..T-13, runs one contract test against `FileStore` and `SqliteStore`, and sizes latency to WC-16 (sweep at most once every 5 minutes). Graft V2's identity-first order, `recovery_hold`, action states; V3's token, `github_writes` intent then verify, epoch fencing.
Steelman V2: most defects are missing identity not storage; honest about lossy recovery. Critique: 5 s loop has no basis in WC-16; `dispatch(entry_json)` blob keeps no CHECKs and does not fix M-06 per row; identity alone cannot stop a resend without a unique constraint; phase 1 has nowhere to store the run id durably.
Steelman V3: cross-checkout failures need one reachable path; idempotent verbs give at-least-once delivery with exactly-once effect. Critique: central file widens blast radius (V3 admits it); dropping flock and atomic write discards proven discipline; "any non-pending differing Status is a person's" is wrong after a crash between GitHub write and ledger confirm (X-004); a token in a launch prompt is a bearer secret in transcripts.
Concessions: no per-run token, no intent-then-verified step, phase 1 alone fixes only M-06, advisory lease, actor attribution depends on an unverified GitHub timeline actor.
Verdicts: S-001 tie; S-002 V1; S-003 merge; C-001 V1; C-002 merge (files plus ingest default); C-003 merge; C-004 merge; C-005 V1; C-006 combine flock plus epoch; C-007 V1; C-008 merge; X-001 V1/V3; X-002 V1; X-003 V1/V2; X-004 merge (V2's ambiguity rule). A-002 QUALIFY (run ids alone fix stale files; unique constraint needs a store); A-004 QUALIFY; A-005 REJECT; A-006 QUALIFY.

### V2 advocate (haiku:analyzer)
Position: fix run identity and authorization before storage; "A database supplies transactions; explicit ownership and identifiers supply correctness". Use V2 as merge baseline with the scheduler claim corrected.
Steelman V1: low-risk integration via Store seam and contract tests. Critique: V1's rollback flag restores modification-time rules, which reinstates the defect. Steelman V3: explicit repeatable operations, tokens, epochs. Critique: one machine-wide path does not require one shared database; a per-repo absolute path also crosses worktrees.
Concessions: the 5 s wake loop is unsupported (WC-16); needs a concrete lifetime-lock holder, verified agent storage access, fuller constraints; the report operation is application validation not protection against malicious same-user processes.
Verdicts: S-001 V2; S-002 merge; S-003 V2; C-001 V2; C-002 merge; C-003 V2; C-004 V2; C-005 V1; C-006 merge; C-007 V2; C-008 merge; X-001 V1; X-002 V2; X-003 merge; X-004 V2. A-002 REJECT (run-bound closed files plus durable send records can fix defects without SQL); A-004 QUALIFY; A-005 REJECT; A-006 QUALIFY.

### V3 advocate (sonnet:backend)
Position: V3 is the only variant that enforces safety in the database (unique idempotency key, per-run token, fencing epoch, intent then `verified_at`); would trade the central file for per-repo files.
Steelman V1: least change, same placement as ownership, no shared DB handle in agents. Critique: files-only keeps `.md` ingest and two sources of truth; advisory lease; relies on the timeline actor. Steelman V2: identity-only phase 1, `recovery_hold`, flock. Critique: 5 s poll unfounded; JSON blob has no CHECKs; a lifetime flock gives no fencing on verbs; nothing stores run identity durably until phase 3; `actions UNIQUE(run_id, stage_no, kind)` blocks a legitimate re-send after a new plan hash.
Concessions: central file has the largest blast radius; the one-coordinator-per-project rule means `repo_id` buys little; the sandbox risk makes `.md` fallback necessary; replacing the flock is more aggressive than needed; the token is a convenience not a security boundary.
Verdicts: S-001 tie; S-002 V3; S-003 merge; C-001 per-repo (V1/V2); C-002 V3 with `.md` fallback; C-003 merge; C-004 V3 qualified; C-005 V3; C-006 V3; C-007 V1/V3; C-008 V3 plus V2 recovery_hold; X-001 V3/V1; X-002 V1; X-003 V1; X-004 merge. A-002 ACCEPT (run ids plus rename give no unique constraint or atomic entry+run+event write); A-004 QUALIFY; A-005 REJECT; A-006 REJECT as stated.

## Per-round scoring (Round 1)

| Diff point | Level | Result after Round 1 | Agreed |
|---|---|---|---|
| S-001 | L1 | tie, keep the 10 headings | yes |
| S-002 | L2 | merge: V1 CHECKs plus V3 append-only triggers, validate any retained JSON | yes |
| S-003 | L2 | merge: V2 identity-first phase 1, then V1/V3 storage phases | yes |
| C-001 | L2 | per-repo state dir (V1, V2, V3 conceded) | yes 3/3 |
| C-002 | L3 | merge: report verb with token, closed-file fallback ingest | yes 3/3 |
| C-003 | L3 | merge: integer or ULID run id, plus instance id and generation | yes 3/3 |
| C-004 | L3 | merge: intent then verify, V2 ambiguity hold, marker comment until timeline actor proven | yes 3/3 |
| C-005 | L2 | poll at existing wake; optional `--wait` | yes 3/3 |
| C-006 | L3 | flock to exclude plus epoch to fence | yes 3/3 |
| C-007 | L2 | export-only, drop the JSON blob | yes 2/3 |
| C-008 | L2 | merge: backups plus `recovery_hold` | yes 3/3 |
| X-001 | L3 | V2's 5 s loop rejected | yes 3/3 |
| X-002 | L3 | keep the watcher flock | yes 3/3 |
| X-003 | L1 | keep atomic write for exports and run files | yes 3/3 |
| X-004 | L3 | no actor assumption; ambiguity needs renewed authorization | yes 3/3 |
| A-002 | L3 | ACCEPT / QUALIFY / REJECT | NO (split) |
| A-004 | L3 | QUALIFY x3 | yes |
| A-005 | L3 | REJECT x3 | yes |
| A-006 | L3 | QUALIFY / REJECT / QUALIFY: not as stated | yes |

Round 1 convergence: 18 of 19 = 94.7% (threshold 75%). Taxonomy levels L1, L2, L3 all covered. The one open point is A-002, whether the defects need a store at all; it is also the question the md-vs-db run tests.

## Round 2: Rebuttals (sequential: V1, V2, V3; condensed by the orchestrator)

### V1 advocate
- Conceded: V1 phase 1 fixes only M-06; adopt V2's identity-first order (run id in an atomically written `.dev/issues/<N>/run.json` before any storage); the `ledger_run_checks: off` flag would reinstate mtime, so replace it with fail-closed rejection and revert-the-release as the rollback; the advisory lease is replaced by flock to exclude plus an epoch to fence.
- A-002 moved from QUALIFY to REJECT: the defects do not need a store. Resend guard = `os.open(O_CREAT|O_EXCL)` on `runs/<run_id>/implement.sent` (a unique constraint without SQL); the atomic entry+run+event write is replaced by write order (run file first, then the `dispatch.json` entry; T-8 sweeps orphans). The one failure named (crash between the GitHub write and the confirm) is not prevented by a database either (V1 section 9). SQLite buys queries, CHECK constraints and an ordered event cursor, "convenience, not correctness" at the 6-per-day cap.
- Minimum release: watcher mints run id at `pending` and writes `run.json`; ingestor accepts a result or stage file only on matching ids, consumes by rename, logs `stale_file_rejected`; `implement.sent` marker created with `O_EXCL`; mtime comparisons deleted; flock plus epoch; `recovery_hold`.
- Event driving /sc:implement: live Project read Status == Implement, matched to an open run with an acked plan-hash approval row, no `implement.sent`; claim-time approval does not count.
- New evidence: `complete.py` already takes `--run <approval event id>`; `approval_record.py` (416 lines) already persists planned-then-settled rows; no SQLite precedent in `issue_watch` or `issue_pipeline`.

### V2 advocate
- Corrections to V2: persist run and instance ids before launch under the watcher lock; drop `entry_json` as authoritative storage; add an ownership epoch checked on every mutation (a lifetime flock does not invalidate stale helpers); replace `UNIQUE(run_id, stage_no, kind)` with an instruction identity covering plan hash and authorization revision.
- Cases where files are not enough: several coordinator processes (needs one shared dir and lock); person-started sessions (explicit registration either way); cross-worktree discovery (shared registry); consistent multi-fact queries (an unlocked scan mixes moments); multi-fact atomic visibility and history. The seed names cross-checkout confusion, restarts, person sessions, resend loops and missing action history; concurrent active coordinators and complex interactive queries are not established requirements.
- A "sent" marker made before transport means a crash can leave an unsent instruction: it is "attempt reserved/uncertain", never proof of delivery.
- A-002 final: REJECT. SQLite is a consolidation choice, not a correctness prerequisite. Driving event: a validated, run-bound, current-plan authorization event; status observations and Plan completion only prompt evaluation; live recheck before send; never auto-resend an uncertain attempt.

### V3 advocate
- Conceded most of it: run id at pending, ingest check, rename, `O_EXCL`, write order and flock plus epoch fix M-01, M-02, M-04 without a store; `O_EXCL` on a name encoding `(run_id, stage_no, kind, plan_hash, auth_rev)` is a unique constraint; V2's two corrections are right.
- Six pain points: five are fixed by files plus run id; the sixth (person's move vs the coordinator's) is fixed by neither engine alone: it needs intent before the GitHub write, verify after, and the no-actor-assumption ambiguity rule; in files that is two ordered writes with a crash window that `recovery_hold` covers.
- Only a database gives: consistent multi-fact snapshots, atomic multi-row visibility, queryable action history, a change cursor. A JSONL log with offsets gives a cursor and history cheaply.
- A-002 final: QUALIFY leaning REJECT for phase 1. Flip to ACCEPT if: three or more concurrent reader/writer processes (coordinator, watcher, dashboard #718, more than one coordinator); torn or mixed-moment state seen despite flock and write order; cross-run audit queries routinely needed; event volume over a few hundred a day; the dashboard needs a push or cursor feed; person-started sessions need a shared registry.
- If built: SQLite WAL, one file per repo in an absolute state dir outside the worktrees on local disk, one writer module behind the `Store` Protocol, agents report by CLI verb with closed-file fallback; first slice `runs` plus append-only `actions` with the unique key, an epoch column, a `reserved/uncertain/confirmed` state and a change cursor; exports stay files.

## Round 2 scoring
A-002 is now REJECT (V1), REJECT (V2), QUALIFY-leaning-REJECT (V3): majority agreed that no store is needed for correctness of M-01, M-02, M-04 and phase 1. All other points were agreed in Round 1 and V3's concessions (central file dropped, token a convenience) hold. Round 2 convergence: 19 of 19 = 100% (A-002 agreed on "files plus ids first, SQLite per repo behind `Store` later if flip conditions hit"). Agreement reached after one round with all three advocates moving toward the same position; the invariant probe below checks whether that consensus is too easy.
