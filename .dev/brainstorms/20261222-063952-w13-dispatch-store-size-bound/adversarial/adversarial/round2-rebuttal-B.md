# Round 2 rebuttal: Variant B (refactorer)

All lines below were re-read in the worktree at d865ad2fc. "Design" is `docs/designs/issue-watcher.md`.

## 1. Responses to criticisms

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

## 2. Facts re-verified this round

- `cycle.py:1643-1644` (tombstone to `_reclaim`), `1645-1646` (in-backoff to `_reclaim`), `1473-1485` (`_reclaim` claims or skips, never launches).
- `cycle.py:1328-1336`: failed discovery raises before `self.discovered` is set; `discovery_count` warns every discovery at 80 or more.
- `cycle.py:2150-2166`: `changed = self.dirty` has no stop check, so a stopped dirty cycle saves. `2160-2162`: `set_last_completed` runs when `stop_reason is None` and exit is 0, and sets `changed = True`. A's claim holds: every healthy cycle saves.
- `cycle.py:2200-2225`: every cycle already appends its decision lines plus one cycle line; warnings are appended before the cycle line.
- `record.py:235-238`: `launches == 1` needs `consumed_at` and `pending_at`; `failed` needs `launches == 0`. `record.py:603-635`: `fail` counts attempts and writes the tombstone at 3; `backoff_elapsed` raises for non-`failed` states. `record.py:638-675`: `mark_pending` is the only writer of `launches`, `consumed_at`, `pending_at`.
- `record.py:448-456`: serialize, `write_prepared_bytes`, `chmod`, directory sync.
- Design:545 (C1 "no entry (or `failed`)": "may launch once"), :551 (at-most-once argument), :495-497, :506, :905 (FU-11). Design:490 says each transition gets "one function and one test", so a trim needs a T-16 row.
- `audit.py:121-129`: closed warning reasons. `133-134`: rotate at 5 MiB, 4 old files. `143`: `STATUS_TAIL_BYTES = 256 KiB`. `276-287`: `read_tail` reads only `audit.jsonl` and `.1`. `174-175, 357-358`: `exhausted` is set when the budget stops the reader before the start of a file; `cycle.py:2406-2409` reports that as `limited`.

**Audit volume decision.** One warning per saving cycle while over the limit is acceptable. A healthy cycle already writes a cycle line, so this adds one line of similar size, the same rate as `discovery_count`. The log rotates, and `limited` is the normal report once the current file exceeds 256 KiB (I did not measure a live log, so I do not claim how often that is). Throttling needs the last size or time stored (a new field) or an audit read inside the cycle. Both are worse. A protected-only store over 1 MiB is the condition the owner should see every cycle.

## 3. Disputes D1 to D5

**D1 (removal set).** Removable only when `state == "failed"`, `launches == 0`, `consumed_at`, `pending_at` and `operation_id` are null, `backoff_elapsed(entry, now)` is true, `discovered is not None` and the issue is not in it. The tombstone and every other state stay. I **no longer defend dropping the `attempts_exhausted` tombstone**; I concede it plainly. Dropping a `failed` entry is safe under rule (1): it blocks nothing at drop time, and any later launch passes every check. The cost is the restarted attempt count, which can postpone a future tombstone (`record.py:614-623`). The PR names that as an owner-visible retry-policy change.

**D2 (age).** No age clause. The proof is the validated fields plus a complete discovery read. `backoff_elapsed` is a guard against dropping a present block, not a proof of completion, so the seed's "not age" is kept in spirit. No new constant.

**D3 (overflow signal).** One closed warning, `store_size_limit`, with `store_bytes` (after the trim) and `trimmed_entries`, written after `save` returns, whenever the size before the trim was above 1,048,576. No `status` key, no stored throttle. If the owner finds it noisy, a throttle is a follow-up.

**D4 (honesty).** The PR says `Refs #821`, not `Fixes`, and carries: "This change removes only launch-free `failed` entries past their backoff and absent from a complete discovery read. It does not bound a store made mostly of `claimed` entries, which keeps growing and is reported by the `store_size_limit` warning. The 1 MiB acceptance test passes on a synthetic mixed store, not on any real store." The spec names the follow-up (a durable completion record, an owner decision) and does not file it.

**D5 (tests).** Keep: one byte-exact test at 1,048,575, 1,048,576 and 1,048,577 bytes through the real `FileStore.save` (C); a backoff boundary test (one second before and at `updated_at + 10 min`, A's idea retargeted); the day-cap test at the 24-hour boundary; B's validate-and-load round trip; a parametrized "keeps any entry failing a clause" test that includes the tombstone, an in-backoff `failed` entry and a discovered issue; dry run, no discovery, idempotence; and a **paired cycle test**: the same returning issue, run against the trimmed and the untrimmed store, makes the same launcher calls (this is the test C said both deletion variants lacked). The failed-write test patches `write_prepared_bytes` to raise before the replace, and the spec says a later `chmod` or directory-sync failure can leave a trimmed file with no warning. Drop C's lock test: `_commit_store` runs inside the existing lock (`cycle.py:1162-1177`) and no locking changes.

## 4. Final positions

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

## 5. What I changed my mind about

1. The tombstone must stay. Rule (1) says never lose a launch-blocking entry, and the code shows it blocks.
2. A time guard is needed, because an in-backoff `failed` entry is a block now. I wrongly saw only the counter cost. The right guard is the existing `backoff_elapsed`, not 24 hours and not nothing.
3. "No clock" was a style preference, not a requirement; `now` is fine.
4. `TrimReport` and the 14 h estimate go.
5. B's "prior file survives a failed save" was too broad.
6. B's REQ-011 was worded so that it hid the tombstone case. A paired trimmed-versus-untrimmed test replaces it.

## 6. What would still make me refuse the merged spec

1. Any entry with `launches` 1, `consumed_at`, `pending_at` or `operation_id` set, any `pending`, `launched`, `unknown`, `claimed` or `abandoned` entry, or the tombstone, is removable under any flag.
2. A `failed` entry can go before its backoff has elapsed.
3. Removal runs with `discovered is None`, outside `_commit_store` under the lock, or in a dry run.
4. The PR or FU-11 says the store is bounded, or the PR uses `Fixes #821`, without the D4 sentence.
5. The spec adds a stored field, a schema bump, a `status` key, a throttle that needs saved state, an in-flight cap, or W14 or W15 work.
6. The spec takes C's empty set but still says the acceptance criterion is met.
