# Round 2 rebuttal: Variant C, quality assurance

## 1. Responses and the converged removal rule
**Steelman.** A now protects existing refusals. B now reuses the existing retry-wait check. This is safer and smaller than either original proposal.

**Empty deletion set and acceptance claim, criticized by both rounds:** partly conceded. A past-backoff failure has no current refusal; the design's crash table treats it like no entry. My claim that no narrower candidate class exists was too strong. Neither fact proves unchanged future refusals.

**Counterexample to unqualified safety:** seed a launch-free `failed` entry updated at 10:00, attempts 1, all proposed null fields, absent from complete discovery. At 10:10 an oversized store drops it. The clock moves back to 10:09; discovery now includes the issue. With unchanged approval, no marker, no rate-limit wait, room under the daily cap and all other checks passing, the untrimmed store refuses in backoff; the trimmed store can launch. The wait is recomputed from time, not permanently discharged: /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:628-635 and /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1645-1659. Direct clock reads and warning-only skew handling are in /home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1014-1015,1295-1300. This is a source-derived scenario, not an executed test. No block exists at deletion; afterward the missing entry would again block. I found no claimed-work or daily-count counterexample with every guard intact.

**Attempts criticism:** concede the immediate distinction, counter blanket equivalence. Attempts 2, deletion, then another pre-launch failure yields attempts 1 instead of the exhausted-attempt refusal. Both advocates now acknowledge this delayed policy change.

**Status criticism:** concede the extra output contract, serialization cost and missing audit history. Accept one warning without a status addition. Contest B's dismissal of retention cost: rotation cannot stop extra lines consuming the 256 KiB status window.

Accept both movements on retaining exhausted-attempt records, replacing 24 hours with the existing wait check, tuples, honest partial delivery, `Refs`, and pre-replacement failure wording. Accept dropping my duplicate lock test because existing coverage checks refusal and unchanged files. Contest unconditional paired-test equivalence, A's final-size-only warning trigger, and both advocates' unqualified future launch-safety claim.

## 2. Facts re-verified this round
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

## 3. Rules for the five open disputes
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

## 4. Final positions on the unresolved points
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

## 5. What changed my mind
A narrower class is non-blocking at deletion time. Observation alone need not be shipped as my proposed status object. One audit warning is sufficient despite its real retention cost. Existing lock coverage is enough. The 24-hour clause is unnecessary. The remaining disagreement is future refusal preservation, not whether every elapsed failure blocks immediately.

## 6. Grounds for refusal
Refuse an unconditional safety claim that ignores the clock counterexample or retry-history divergence; removal of exhausted-attempt records or claimed/launch/accounting protection; trimming without the existing lock, complete discovery or real-write mode; unsupported whole-save rollback promises; new schema, concurrency cap or sibling work; or calling blocked acceptance complete.

Static inspection only. No tests, network, live-state inspection or source changes; the backward-clock scenario still needs execution.
