---
topic: "Issue watcher W13: a size bound for the dispatch store that trims only entries proven safe to drop, never one that prevents a duplicate launch or counts toward the in-flight limit @.dev/issues/821/issue-summary.md"
domain: code
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-22T06:52:00Z
---

# Seed Brief: w13-dispatch-store-size-bound

## Problem Statement

The issue watcher keeps `dispatch.json` (one file per project under `~/.local/state/superclaude/issue-watch/<project>/`). Its `entries` map gains one record per issue the watcher ever acted on and never loses one except through `reset_entry` (abandoned or unknown only) and `rearm` (claimed only, on a person's move to Implement). Nothing bounds the file. Design follow-up FU-11 ("Tombstone bound for `entries`", `docs/designs/issue-watcher.md:905`) defers a bound until the serialized store passes 1 MiB (1,048,576 bytes). Issue 821 asks for that bound: trim finished entries above 1 MiB without losing any entry that blocks a second launch. The risk is a wrong deletion that starts an issue twice, hides claimed work from the coordinator, or lowers the daily launch count.

## Known Context

All facts below were read from source at `origin/integration` d865ad2fc (this worktree), not taken from the issue text.

- **Store shape** (`record.py:33-110`, schema 3): `entries`, `considered`, `consumed_log`, `seen_status`, `rearmed`, plus scalars. Entry states: `pending`, `launched`, `unknown`, `failed`, `abandoned`, `claimed` (`record.py:39-41`). There is no state named "finished"; the issue's word "finished tombstone" has no field behind it.
- **Only `entries` is unbounded.** `considered`, `seen_status` and `rearmed` are pruned to the discovered issue set (`record.py:1004-1011`, `950-971`). `consumed_log` is pruned to 24 hours (`record.py:899-902`).
- **Serialization** (`record.py:448-456`): `json.dumps(sort_keys=True, indent=2, ensure_ascii=True)` plus a trailing newline, written atomically, mode 0600. The 1 MiB test must measure those exact bytes. Round-1 estimate in `.dev/issuecleanup/b/12/821/findings.md`: about 619 bytes per entry, so roughly 1,700 entries reach 1 MiB. Live IronClaude store on 2026-12-22: 33,465 bytes (below the trigger; preventive work).
- **Who reads entries (what a removal can break):**
  - Launch gate, `cycle.py:1605-1692` (`_examine`): `pending` skips as `already_dispatched`; `claimed` is re-read from GitHub each cycle and skips unless the Project Status is Implement; `launched`/`unknown`/`abandoned-with-pending_at` consult the claim marker comment; `abandoned` without `pending_at` (the `attempts_exhausted` tombstone, `docs/designs/issue-watcher.md:510`) goes to `_reclaim`; `failed` enforces backoff. With no entry, an eligible issue takes the full launch path.
  - Daily cap, `record.py:905-909`: `day_cap_count` sums every `entries[*].consumed_at` plus `consumed_log` in the last 24 hours. Deleting an entry loses its `consumed_at` unless it first moves to `consumed_log`, as `reset_entry` and `rearm` do (`record.py:924-925`, `942-943`).
  - Replay of an unknown launch, `cycle.py:1997-2001`: entries with `retry_due` and `launch_cwd` equal to the configured worktree; needs `launch_prompt` and `operation_id`.
  - Coordinator discovery, `issue_pipeline/discover.py:201-228, 396-403`: every `claimed` entry is listed as unadopted, adopted, governed or report, and counted. `launch_cwd`, `launch_prompt`, `approval_event_id` and `updated_at` are read from it. Round 1 also records that `issue-pipeline complete` takes `--run` from the entry (`WORKER-CONTRACT.md`, line numbers drifted; re-verify during design).
  - Status and slo reporting: `cycle.py:2535-2605`, `2805`, `dispatch.py:231-238` (open states for the sweep loop).
- **Discovery filter** (`github.py:291-309`): only issues that are open, carry the trigger label and are assigned to the login are examined. A closed issue's entry is therefore never read until the issue is reopened.
- **Claim marker comment as a second guard** (`predicates.py:590-607`): with no `pending_at`, an own-login marker counts only when strictly later than the approval time. A surviving old marker re-creates a `claimed` entry (T-11) instead of launching, but a fresh approval after a reopen makes the old marker too early, and the issue would launch again.
- **Re-arm** (`cycle.py:1527-1576`, `record.py:929-947`): a person's move to Implement removes the claimed entry, keeps the daily count through `consumed_log`, and records `rearmed[n]` as the marker floor. A trim must not break this path or lose `rearmed` floors for issues still discovered.
- **Out of scope per the claim analysis** (`.dev/issues/821/analysis/analyze-record.py.md`): the old concurrent-work (in-flight) cap of the unification plan is not implemented and must not be added (owner direction quoted in `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64`); the filesystem check (W14) and runbook rewrite (W15) are leaked sibling text. The task wording "counts toward the in-flight limit" therefore means: keep any entry whose retention supports the day-cap count, claimed-work discovery or at-most-once; do not build a new in-flight counter.
- **Dry-run** (`cycle.py:2168+`): a dry run writes only a shadow file; a trim must not write the real store in dry-run.
- **Live stores are read-only for this issue.** Tests seed their own store in a temporary folder. Nothing may trim the real store.

## Constraints

- Watcher-only change: `record.py`, the commit point in `cycle.py:2150-2166`, and tests. No schema migration (a schema bump would reclassify the work as complex). Reuse atomic save and `prune_consumed_log`.
- Every state transition is a pure function `doc -> doc` (design section 7.4). A trim must be one too, with a test row.
- Never discard an entry merely to hit a byte target. If protected entries alone exceed 1 MiB, the file stays above the threshold with a documented, observable outcome (for example an audit reason and a status field).
- Eligibility must come from durable proof, not age and not a finished-looking state alone.
- The store is shared by concurrent processes under a lock; a trim happens inside the existing locked commit.
- Quality: `uv run pytest tests/issue_watch tests/issue_pipeline`, `make lint`, `make test`.

## Success Criteria

- A test seeds a real serialized store above 1,048,576 bytes with eligible and protected entries, runs the trim, and shows every launch-blocking entry survives and the file shrinks.
- Below-threshold and exact-threshold stores are untouched; repeated trimming is idempotent; a protected-only oversized store is left intact with the overflow reported.
- `day_cap_count` is identical before and after a trim at the 24-hour boundary.
- Cycle tests: a trim never permits a second launch, never breaks Implement re-arm or unknown-outcome retry, writes nothing in dry-run, and coordinator discovery still lists every unfinished claimed entry.
- A failed write leaves the prior file intact (atomic write already exists).

## Open Questions

1. **Eligibility rule.** What durable proof makes an entry safe to drop? Candidates: (a) the `claimed` entry's issue is closed on GitHub plus the coordinator has finished it; (b) the issue is no longer discovered for N consecutive cycles; (c) a new on-disk "completed" tombstone written by the coordinator `complete` verb; (d) only `failed` entries and `attempts_exhausted` tombstones. Which is provable without a new schema field?
2. **Reopen and re-approve.** If a trimmed issue is reopened and re-approved, does the at-most-once guarantee require a block, or is a new launch an authorized new approval? The marker window rule (`when > approved_at`) suggests a fresh approval launches again.
3. **Compaction versus deletion.** Could a trim replace a full entry with a compact tombstone (issue number, state, `consumed_at`) that still blocks relaunch, instead of removing it? That changes the on-disk shape (validation `_entry`, `_ENTRY_KEYS`) and may need a schema version.
4. **Where does the trim run?** At commit in every cycle (cheap size check on the serialized bytes) or in a separate verb? Does it need GitHub reads, given `_examine` already reads the Project item of each claimed issue per cycle?
5. **Overflow outcome** when protected entries alone exceed 1 MiB: log only, `status` field, or audit reason?
6. **Coordinator completion.** Does the coordinator need the claimed entry after `complete` (the `--run` source), and is there an on-disk adoption row (`approval_record`, states recorded/instructed/acked/revoked) that proves the coordinator is done?

## Enrichment Context

- Codebase enrichment ran (quality_tier primary); full note at `.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/enrichment/codebase-context.md`. It confirms the single commit point (`cycle.py:2150-2166`), the two existing deletion functions that preserve the day-cap count (`record.reset_entry`, `record.rearm`) and the discovery filter (open, labelled, assigned issues only).
- Research enrichment skipped: the topic names no external framework or library (quality_tier skipped).
