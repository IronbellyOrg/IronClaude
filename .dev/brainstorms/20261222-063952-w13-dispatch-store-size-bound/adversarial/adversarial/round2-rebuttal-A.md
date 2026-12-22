# Round 2 rebuttal: Variant A (architect)

Every `file:line` below was re-read this round at d865ad2fc. "Design" means `docs/designs/issue-watcher.md`.

## 1. Responses to criticisms of Variant A

Steelman: C's best point is that a `failed` entry carries future retry policy, not only history. B's best point is that every extra clause is test surface the brief did not ask for.

1. **Tombstone eligible (B, C).** Conceded in Round 1 and kept. `cycle.py:1643-1644` sends it to `_reclaim`, which claims or skips and never launches (`cycle.py:1473-1485`). Only a T-13 reset removes it (design:506).
2. **"Age clause is a clock dependency for a narrow case" (B).** Counter, with a better reason than my Round 1 one. A `failed` entry still in backoff blocks a launch now: `cycle.py:1645-1646` sends it to `_reclaim(c, "in_backoff")`. With no guard, B drops it after one missed discovery, and the returning issue can launch inside its backoff (B concession 5). The guard makes the entry non-blocking at drop time. It is not a proof of completion.
3. **"`trim_eligible` seam is speculative" (B).** Conceded as a justification. The predicate stays only because the parametrized test calls it.
4. **Two warnings (B).** Conceded. Use B's single `store_size_limit`.
5. **"No prior launch does not mean no policy remains" (C).** Partly conceded. A `failed` entry at `attempts` 2 is one failure away from the tombstone (`record.py:614-623`). Dropping it restarts the count, which can postpone that future block. Counter: it removes no block that exists at drop time, and any later launch must pass every check, as T-2 and T-4 already allow (design:495, 497). The PR must flag it as owner-visible.
6. **"Fixtures exclude the counterexample" (C).** Accepted. Tests must show the tombstone and an in-backoff `failed` entry survive.
7. **"Failed-write test too broad" (C).** Accepted. The failure must be injected before the replace (see section 2).
8. **"A marks FU-11 done" (C).** Conceded.

## 2. Facts re-verified this round

- `cycle.py:1643-1646`: `abandoned` goes to `_reclaim(..., "already_dispatched")`; a `failed` entry not past backoff goes to `_reclaim(..., "in_backoff")`. `cycle.py:1473-1485`: `_reclaim` ends in `_claim` or `raise _Skip(fallback)`.
- `cycle.py:1328-1336`: a failed discovery raises before `self.discovered` is set; `discovery_count` warns on every discovery at or above the threshold.
- `cycle.py:2155-2166`: `set_last_completed` sets `changed = True` on every cycle with no stop and exit 0, so every healthy cycle saves.
- `cycle.py:1997-2001`: unknown replay selects from all entries with no discovery filter.
- `cycle.py:2330-2342`, `2408-2409`: `status` calls `log.read_tail()` once; a cut window is reported as `limited`.
- design:545: crash point C1, "no entry (or `failed`)", "re-evaluates normally; may launch once". design:551: at-most-once rests on `launches == 0`. design:495, 497: T-2 and T-4.
- `record.py:603-635`: `fail` runs from none or `failed`, increments `attempts`, becomes `attempts_exhausted` at 3; `backoff_elapsed` needs `attempts < 3` and 10 minutes, and raises for any other state. `record.py:235-238`: `failed` must have `launches == 0`.
- `record.py:448-456` with `swarm/atomic.py:22-38`: temporary file written and synced, `os.replace`, then `os.chmod`, then `_fsync_dir`. A failure before the replace keeps the old file; a failure in `chmod` or the directory sync leaves the new file on disk.
- `audit.py:121-126`: warning reasons. `audit.py:133-134`: rotate at 5 MiB, 4 old files. `audit.py:143`: status tail budget 256 KiB. `audit.py:276-287`: `read_tail` reads only `audit.jsonl` and `.1`, newest first, within that budget.

## 3. Answers to disputes D1 to D5

**D1, removal set.** Remove an entry only when `state == "failed"`, `launches == 0`, `consumed_at`, `pending_at` and `operation_id` are null, `record.backoff_elapsed(entry, now)` is true, discovery is complete (`discovered is not None`) and the issue is absent from it. Everything else stays, the tombstone included. At drop time the entry blocks nothing (design:495), and any later launch is a first launch that passes every check (design:545, 551). The cost is a restarted attempt count, flagged in the PR. If the panel rules that a postponed future block counts as losing a launch-blocking entry, I accept C's empty set with C's honesty requirement. I reject B's tombstone drop under any flag.

**D2, age clause.** The fields and the complete discovery read are the proof; time is only a guard. A guard is still required, because an in-backoff `failed` entry blocks a launch now. Rule: reuse `record.backoff_elapsed`; no new constant. I drop my 24-hour clause, which only rate-limited counter resets.

**D3, overflow signal.** One closed warning, `store_size_limit`, with `store_bytes` and `trimmed_entries`, appended after `save` returns, on each saving cycle whose saved size is above 1,048,576 bytes. No `status` key. Since every healthy cycle saves (`cycle.py:2160-2162`), that is one line per healthy cycle while over the limit, the same rate as `discovery_count`. Volume: rotation caps the log at 5 MiB times 5 files; `status` reads a fixed 256 KiB byte budget, so each line shortens the `status` window by its own length, and a cut window shows as `limited`. Once per day, or only when the size changes, needs the last size or last warning time: a new store field (schema change) or an audit read inside the cycle. I reject both. A throttle is a follow-up if the owner asks.

**D4, acceptance honesty.** The PR uses `Refs #821`, not `Fixes`, and carries: "This change removes only launch-free `failed` entries past their backoff. It does not bound a store made mostly of `claimed` entries, which keeps growing and is reported by the `store_size_limit` warning. The 1 MiB acceptance test passes on a synthetic mixed store, not on any real store." The spec names a follow-up (a durable completion record, an owner decision) without filing it.

**D5, tests.** Keep C's byte-exact stores at 1,048,575, 1,048,576 and 1,048,577 bytes; a parametrized "fails any clause" test over every state, including the tombstone and an in-backoff `failed` entry; a backoff boundary test (one second before, and at, `updated_at` plus 10 minutes); the day-cap test at the 24-hour boundary; B's validate-and-load round trip; the mixed store above 1 MiB; dry run, no discovery, idempotence, only `entries` change; cycle tests for re-arm, unknown replay, no launch for protected entries, and coordinator claims before and after. The failed-write test makes `write_prepared_bytes` raise before the replace and asserts old bytes and no warning. The spec states that a `chmod` or directory-sync failure leaves the trimmed file with no warning line. Drop C's lock test: the trim sits inside the existing locked `_commit_store`.

## 4. Final positions on the 11 unresolved points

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

## 5. What I changed my mind about

The 24-hour clause (replaced by `backoff_elapsed`); "a restarted count is free" (it can postpone a tombstone); two warnings (now one); FU-11 "done" (now partly built); failed-write wording (a trim can land unlogged); audit volume (now checked).

## 6. What would still make me refuse the merged spec

1. The tombstone, any `abandoned` entry, or any entry with `launches` 1 or a non-null `consumed_at`, `pending_at` or `operation_id` is eligible, under any flag.
2. A `failed` entry can be removed before its backoff has elapsed.
3. Removal runs with `discovered is None`, outside the locked `_commit_store`, or in a dry run.
4. The PR or FU-11 says the store is bounded, or uses `Fixes #821`, without the D4 sentence.
5. A new stored field, schema bump, `status` key, stateful throttle, in-flight cap, or W14 or W15 work.
6. C's empty set is chosen but the spec still claims to meet the acceptance criterion.
