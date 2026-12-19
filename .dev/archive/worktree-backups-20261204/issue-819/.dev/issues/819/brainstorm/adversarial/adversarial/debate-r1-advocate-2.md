# Round 1 advocate for Variant 2 (sonnet:refactorer), W11 one retry of an unknown launch

Evidence labels: "read" means I read the line in this session (variant files, `diff-analysis.md`, or `src/superclaude/cli/issue_watch/{launch,cycle,record}.py`). I ran no Orca call and edited no existing file.

## Position summary

Variant 2 is the smallest safe change. It reuses `retry_argv`, `mark_unknown`, the stored `launch_cwd` and the kept prompt, and it keeps the same safety core as the other two (marker first, spent mark saved before the call, no day-cap charge, never `failed`). It is not the best on every point. Variant 1 has a better record design and a master switch, and Variant 3 has better coverage of entries the cycle no longer discovers and of hostile replies. I argue V2 as the base, with those parts borrowed.

## Steelman

### Variant 1 (opus:architect)

Strongest version: a one-shot recovery that can cause a second Orca session should be explicit everywhere. V1 has a code-constant gate `AUTO_RETRY_ALLOWED = False`, like `GOVERNED_LEVELS_ALLOWED` (V1 3.4, cites `launch.py:49-62`). It has an explicit `retry_at` field, because `validate` checks `last_reason` only as a string or null (`record.py:240-242`, read), so reusing it enforces nothing. It has a settle wait, an age limit and one pure `retry_due(entry, now)` that holds every rule. It has a closed `retry_outcome_of` mapper that checks the returned id against the stored id. It is also the only variant that got the id-path effect right: today's mismatch makes the stored id null, so the retry never fires (V1 section 4). I confirmed that in `launch.py:399-401` and `361-373`: no path hit gives `no_operation_id`, and `_unknown_id` reads the same paths. V1 gets right that "explicit and gated" is cheap insurance when the whole design rests on one unverified Orca promise (U1).

### Variant 3 (haiku:qa)

Strongest version: the dangerous failures sit at the edges, not on the happy path. V3 is the only variant that:
- recovers `unknown` entries the cycle no longer discovers (`cycle.py:854-858` builds candidates only from discovered issues, read);
- says a zero-exit error reply is not success and a returned recovery command is never executed;
- defers without spending when the marker read fails;
- keeps legacy entries without saved host and request evidence inspection-only;
- tests a crash-boundary matrix and a "no fresh relaunch" property.

V3 treats "marker absent" as weak evidence (FR-2: "Marker absence is not proof"). The spec describes a recovery path where the safety guarantee lives in Orca, so being conservative about everything the watcher cannot see is the right posture.

## Strengths claimed

1. **Smallest diff that reuses what exists.** V2 3.4 adds `Launcher.retry`/`OrcaLauncher.retry` over `retry_argv` (V2 FR-3 cites `launch.py:169-182`), two small record functions and one cycle step. It leaves `outcome_of` and `_launch` alone. `OrcaLauncher.launch` already passes `cwd=str(worktree)` (`launch.py:413-425`, read), so the retry can copy that pattern. Fewer touched lines means fewer new failure paths for a feature whose main risk is a second session.
2. **No schema bump in the first cut, with a stated fallback ladder.** V2 3.2 reuses `last_reason` ("spent" means not `launch_unknown`) and names `retry_spent: bool` plus a `SCHEMA_VERSION` 2 to 3 migration as the fallback (`record.py:31` is `SCHEMA_VERSION = 2`, read). A smaller step first is defensible refactorer practice. I concede below that the field is the better end state.
3. **A real `unknown` to `launched` edge, named and table-tested.** V2 3.3 adds T-14 and `test_t14_table`, which checks that every other new state pair still raises `TransitionError` (U-008). I read `record.py:615-652`: `mark_launched` goes only through `_pending_to`, which requires `pending` (`record.py:610-611`), so a new edge is needed in any variant. V2 says so and tests the negative space.
4. **`failed` is handled correctly and briefly.** V2 3.5 cites `record.py:227` (`failed` with `launches` 1 is invalid, read at `record.py:225-228`) and routes a proven failure to `abandoned`. That is the same conclusion as V1, with fewer new states than V3's spent-`unknown` design.
5. **The cheap detail guard idea.** V2 section 4 separates "no id because the reply was unreadable" from "no id because it was lost" (U-007). The idea is sound. The implementation as written has a gap (see Concessions).
6. **Explicit refusal split.** V2 3.3 separates `unknown`/`expired` (`retry_refused_unknown`) from `unsupported` (`retry_unsupported`), and routes every unclassifiable reply to the safe side (assumption c: "Treat every refusal as `unknown`, never `failed`").
7. **Honest Q2 options.** V2 option C "keep the manual retry; W11 closes as not done" gives the owner a real decline option, which keeps the question a plain choice.

## Weaknesses identified in others

1. **V1 adds the most new surface.** Schema 3, `retry_at`, `RETRY_SETTLE`, `RETRY_MAX_AGE`, `retry_due`, `retry_outcome_of`, `AUTO_RETRY_ALLOWED`, T-14 and T-15, and six or seven new audit reasons. Each is defensible alone, but together they are the largest diff on an unverified Orca promise. The settle wait (10 min) and age limit (24 h) are numbers V1 itself marks as proposals with no evidence behind them. V1's `RETRY_MAX_AGE` is justified by matching `STALE_AGE_S`, but the replay window (about 48 h) is UNVERIFIED (V1 U6).
2. **V1 places the hook only inside `_examine`.** That hook sits at `cycle.py:1117-1128`, and `_examine` runs only for discovered issues (`cycle.py:854-858`, read). An `unknown` entry whose issue has left discovery is never retried, and V1 never says so. This is A-004, and V3 catches it.
3. **V3 adds the most new state.** It adds `retry_spent`, `retry_result`, saved original host and a request identity, all before the first call (V3 "Durable memory"). The spec also requires persisting context "before the initial call", which changes the first-launch path that today is the proven one. The brief asked for one retry, and this changes the original launch write.
4. **V3 keeps a proven failure in `unknown`.** A definitively failed replay then sits in the state that the cycle keeps examining at `cycle.py:1117-1128`, with `already_dispatched` skips each cycle. `abandoned` (V1, V2) is a terminal state with a single exit, `reset`. V3's reasoning is sound (avoid a new terminal state), but the result is a permanent `unknown` that looks like the unresolved ones.
5. **V3 states requirements without naming functions, constants or thresholds.** "Durably reserve", "bounded result category", "deterministic issue order" leave the implementer to design the record transitions. V3 has no transition table (S-003).
6. **Both V1 and V3 leave an open question that V2 states plainly.** The `failed` conflict with `launches` 1 is in all three, but only V2 shows the exact line (`record.py:227`) and the exact cost of ignoring it (handing back a day-cap slot and allowing a fresh launch).

## Concessions

1. **V2 reuses `last_reason`, and that is weaker than V1's field.** `validate` checks it only as a string or null (`record.py:240-242`, read), so a wrong value is accepted silently. "Spent means not `launch_unknown`" also breaks if any other writer changes `last_reason` on an `unknown` entry. V2 admits this in its risks. I accept V1's explicit `retry_at` as the better end state (C-001, X-003).
2. **V2's detail guard (`timeout` or `op_unknown` only) cannot be built as written.** `mark_unknown` stores only `operation_id` and `last_reason="launch_unknown"` (`record.py:644-652`, read). The `LaunchOutcome.detail` is not saved in the entry. The guard would need a new stored field, so the "no schema bump" claim is partly false. With a valid stored id the guard is also redundant: an id only exists if `_unknown_id` found one.
3. **V2 has no master switch.** V1's `AUTO_RETRY_ALLOWED` constant is a real safeguard, and V2's reliance on "FU-1 and Q2 gate the build" is a process gate, not a code gate. V2 should adopt the constant.
4. **V2 is unclear on entries the cycle no longer discovers.** Its "one new step before discovery of new work: for each eligible `unknown` entry" can be read either way. V3 is explicit and correct (X-004).
5. **V2 lacks the id-match check on a successful replay and the hostile-reply rules.** A returned id that differs from the stored id (V1, V3) and a zero-exit error (V3) are not covered (C-008).
6. **V2 has no settle wait.** It relies on the marker-first read alone. A session that did start but has not yet posted its marker would be replayed. V1's settle wait and V3's "marker absence is not proof" both address a real gap.
7. **V2 has no transition table and no crash-boundary matrix.** V2's tests are named cases without a table of states. V1 and V3 are better here.

## Shared assumptions

- **A-002 (claim marker absent after a wait means no session is running): QUALIFY.** Marker absence is evidence, not proof. `_hit(markers, e.pending_at, ...)` at `cycle.py:1126` reads only the issue's marker comments. A session that started but has not commented yet, or a failed marker read, looks the same as "no session". V2's own FR-2 treats the marker read as a cheap shortcut; the real safety guarantee is Orca's replay idempotence (A-001). So the spec should say the marker read only avoids a pointless replay, add V1's settle wait, and adopt V3's rule that a failed marker read defers without spending the retry.
- **A-003 (a lost reply leaves the watcher holding an id, including after the watcher kills Orca at 120 s): QUALIFY.** `outcome_of` handles `timed_out` by parsing whatever stdout was captured (`launch.py:390-391` and `361-373`, read). If Orca prints the id only at the end, a killed process gives a null id, and every variant then correctly does not retry (V2 FR-9). So the assumption is fail-safe: if false, the retry does nothing, not harm. Its cost is that the headline timeout case may recover nothing. FU-1 needs a forced-timeout run that records whether an id is printed. V2's `timeout` guard value should not be assumed to produce retries.
- **A-004 (an `unknown` entry is examined every cycle until it leaves `unknown`): REJECT.** `_candidates` builds `_Cand` only from `by_number[n]` for discovered issues (`cycle.py:854-858`, read), and the marker/skip branch is inside `_examine` (`cycle.py:1117-1128`). An entry for an issue that left discovery is not examined. This is a coverage gap, not a safety hole (the entry stays `unknown` and `status` still lists it). The fix is small: loop over `doc.entries` in `unknown` state at the start of the retry step, with a fresh approval and origin check. V2 should say this, and I take V3's position on it.

## Per-point positions

| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| S-001 | none | 55 | All three are readable; V1 and V2 both number sections. |
| S-002 | V1 | 65 | V1 3.4 cites line numbers per file (`cycle.py:1117-1128`, `1536-1544`); V3 uses absolute paths only. |
| S-003 | V1 | 80 | V1 3.2 gives a T-14/T-15 table with From, Trigger, To, Fields and function; V3 has none. |
| S-004 | V1 | 60 | V1 has 8 rows including U7 and U8 with an unfavourable-answer column; V2 has 6 rows, V3 a list. |
| S-005 | none | 50 | Placement of Q2 has no effect on correctness. |
| C-001 | V1 | 75 | `validate` checks `last_reason` as str or null only (`record.py:240-242`); an explicit `retry_at` is checkable. |
| C-002 | V2 (tied with V1) | 60 | `abandoned` is a terminal state with one exit (`reset`); V3's spent `unknown` stays in the examined branch (`cycle.py:1117-1128`). |
| C-003 | V1 | 80 | `AUTO_RETRY_ALLOWED` follows the existing `GOVERNED_LEVELS_ALLOWED` pattern (V1 3.4); V2 and V3 have no code gate. |
| C-004 | V1 | 65 | V1 has the settle wait and age limit that cover A-002; V3 adds kill switch and identity checks V1 lacks, so a hybrid is best. |
| C-005 | V3 | 70 | `cycle.py:854-858` builds candidates from discovered issues only, so V1's hook misses retained entries. |
| C-006 | V3 | 65 | V3 halts other dispatch after a replay, matching `c.launching` then `self.halt = True` (`cycle.py:874-875`). |
| C-007 | V1 | 60 | V1 requires the replay id to equal the stored id and sets a fresh lease; V3 is equal, V2 has no id check. |
| C-008 | V3 | 80 | V3 alone covers zero-exit errors, returned recovery text and id conflicts as protocol faults. |
| C-009 | V1 | 55 | V1 has three states with reasons (`pending`, `spent`, `not_possible`); V3's four are comparable. |
| C-010 | V3 | 55 | Legacy `unknown` entries as inspection-only is safe, but saved host and request identity adds schema before the first launch; the gain is modest on one host (V1 U8). |
| C-011 | V1 | 60 | V1's "decide after FU-1 tries both" matches its U7 live step; V2's "close W11" is clearer but less useful to the owner. |
| C-012 | V3 | 65 | V3's crash-boundary and envelope matrices cover the failure edges the others list as single cases. |
| C-013 | none | 50 | All three name the same documents; V2 adds C20 and FR-015 (relevant to Q2), V1 adds the 7.3 note. |
| C-014 | V1 | 85 | `launch.py:399-401` and `361-373`: a path miss gives `no_operation_id` and a null id, so the retry never fires. |
| X-001 | V1 | 90 | Same code evidence as C-014; V2 and V3 describe only the partial-fix case, which V1 also covers. |
| X-002 | V1/V2 | 60 | `abandoned` cannot reach T-4; V3's choice is safe too but leaves the entry in the examined branch. |
| X-003 | V1 | 70 | An explicit field is checked by `validate`; `last_reason` is not (`record.py:240-242`). |
| X-004 | V3 | 65 | V3 retries retained entries with a fresh check; V1 cannot, and V2 is unclear. |
| A-002 | none/hybrid | 70 | QUALIFY: V1's settle wait plus V3's "absence is not proof" together; `_hit` at `cycle.py:1126` reads comments only. |
| A-003 | V3 | 55 | QUALIFY: V3 does not treat `timeout` as retryable by itself, and a null id fails safe in all variants (`launch.py:361-373`). |
| A-004 | V3 | 70 | REJECT: `cycle.py:854-858` shows undiscovered entries are not examined; V3 builds a recovery pass. |

## Recommended merge direction (from the V2 side)

Start from V2's file plan and add four things: V1's explicit `retry_at` field and `AUTO_RETRY_ALLOWED` constant, V1's settle wait, V3's recovery pass over retained `unknown` entries with a fresh eligibility check, and V3's rule that a zero-exit error or a changed id is never success.
