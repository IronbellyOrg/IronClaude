# Round 2.5 invariant probe (independent fault-finder)

Generated: 2026-12-18T00:09:47Z
Inputs read: fault-finder-brief.md, consensus-summary.md, debate-transcript.md, variant-2-original.md, plan, source.md, and the repo files named in each finding.
Method: read-only; no tests, replay or type checker were run (the brief forbids writes and I did not run `uv run`). Every finding cites a line I read, or is tagged [INFERRED].
Paths: PKG = /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-remediationSourc-20261217-232437; "plan" = PKG/TASK-WF-remediationSourc-20261217-232437.md; "spec" = PKG/source.md. Repo files are cited from the repo root /home/coder/workspaces/worktrees/IronClaude/issue-1443.

## Summary

- 13 findings (INV-001 to INV-013). None raises a merged finding to a higher grade and none lowers C-001 or C-002 below Blocking, so the emerging verdict FAIL stands.
- Two NEW defects the cards and the debate missed, both Medium at most (nothing named rests on them): INV-003 (`cleaned` means "the exemption applied", not "the contract was unreadable", so Part B can swallow a real change) and INV-004 (the live payload repeats the same gone source for one dispatch, and no planned test pins that shape).
- The consensus fix for C-001 (classifier rows through `report.to_json` in tests/sweep/test_classify.py) passes every gate I traced (INV-001). The replay acceptance at source.md:29 passes every gate on the reduced payload (INV-002 and the gate table at the end).
- Residual, not a plan defect: the replay proves seeding on a reduced copy only. A real host that still has an `outside root` row, a removed worker whose Orca outcome is not settled, or an unscanned transcript source will keep returning `not_seeded` by design (INV-005).
- Confirmed true and needing no change: the counts (23 rows, 11 + 2 = 13, 13 members), STUCK_TICKS 6 versus "more than", 300 s versus 240 s, the non-string lifecycle guard, the exit-note drop and the quiet-fingerprint interaction (INV-006 to INV-011).

## Findings

ID: INV-001
CATEGORY: sufficiency_challenge
ASSUMPTION: Once plan line 66 is replaced with "stop and ask" and a classifier-to-`to_json` test is added, the producer pin at source.md:30 is met. Also that the plan as written is not already enough.
STATUS: ADDRESSED (by the consensus fix; UNADDRESSED in the plan as written)
SEVERITY: HIGH (it is the reason for the FAIL verdict; the check confirms it, it does not change it)
EVIDENCE:
- The plan as written does not meet the pin. Task 3 puts the contract test on the existing `payload` fixture (plan line 60), and that fixture is one person transcript session (tests/sweep/test_watch_contract.py:30-59, 57-59). A transcript row has `orca=None` (src/superclaude/cli/sweep/classify.py:1086-1089), and `_lifecycle` returns "unknown" when `orca is None` (classify.py:949-954). So every row of that payload reads "unknown", the allowed set "settled, running or unknown" is met trivially, and a settled value never goes through `to_json` there. The classifier test in plan line 62 stops at `row.lifecycle` and never calls `to_json`.
- The consensus route is sound. A settled outcome comes from `_SETTLED_OUTCOMES = ("succeeded", "partial", "failed")` (classify.py:106, 121-122); `classify_all` sets `lifecycle=_lifecycle(o)` (classify.py:1060); `_row_detail` writes it to `detail.dimensions.lifecycle` (src/superclaude/cli/sweep/report.py:886-891); `to_json(result, ctx, report_path)` puts `detail` on every row (report.py:958-960, 1005). The helpers `make_ctx`, `orca`, `sweep_input`, `run` exist (tests/sweep/test_classify.py:137-151, 218-257). `to_json` is already called on `classify_all` results elsewhere (tests/sweep/test_report.py:615, 1257). The scratch script probe-lifecycle.py (same folder) is exactly this call and the debate's fact F1 records its output.
- Gate not covered by the pin: the collection side (probes turning Orca JSON into `OrcaObservation.outcome`). source.md:30 does not ask for it, so this is not a gap against the spec.
EFFECT ON GRADES: confirms C-001 as Blocking (Missing). No change. No new finding.

ID: INV-002
CATEGORY: sufficiency_challenge
ASSUMPTION: The plan, as written and after the suggested fixes, ALONE makes the replay at source.md:29 print `complete = True` and `tick outcome = None`.
STATUS: ADDRESSED (for the reduced payload)
SEVERITY: MEDIUM
EVIDENCE: I traced every gate between the fix site (`_unread_rows`, observation.py:170-198) and the assertion (`pending.tick`, pending.py:402-451) against the reduced payload; the table is in the last section. Every gate passes. The one gate the replay cannot test is the module-level path (coordinator Run lookup, `ctx.upstream`), which only the Task 2 tick cases cover (tests/coord_watch/test_module.py:99-110). The replay script passes `root` taken from the payload itself (artifacts/replay_tick.py:11-12), so the scope-root gate (observation.py:230-234) is satisfied by construction and proves nothing about a real root.
EFFECT ON GRADES: none. No new finding. Confirms A-002.

ID: INV-003
CATEGORY: state_variables
ASSUMPTION: `Row.cleaned` (plan line 106: settled, dispatch in `gone_only`, nothing else keeps it unread) means "the worker was cleaned up and its contract is gone", so returning `[]` for every fingerprint field is safe.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE:
- `cleaned` is true when the exemption applied, which is a statement about unscanned SOURCE texts only. In src/superclaude/cli/sweep/probes.py:2280-2326 a dispatch with two contract candidates can have one candidate read (`found = True`, a "read" source) and another candidate gone: the held list then keeps the gone `unscanned` row (`sources.extend(held)` at 2326, because `not found` is False at 2318). The live payload shows dispatches with duplicated gone sources (artifacts/live-payload-reduced.json:79-89, 91-101, 127-137), so multi-candidate dispatches are real. For such a row `_unscanned()` yields only the gone text (observation.py:162-167), so the dispatch is in `gone_only` and, being settled, the row is `cleaned`, although a contract WAS read and `result` is real (`_result(contract)`, classify.py:965-970).
- Part B then returns `[]` for all six fields (plan line 106; observation.py:280-283 is where the early return goes), so a genuine `result_changed` on such a row (for example succeeded to failed in the readable contract) is swallowed, not only the cleanup artefact.
- Other forced notes that are not in `UNREAD_NOTES` (observation.py:37-48) can sit beside the gone source: `NOTE_DUPLICATE_DISPATCH` (classify.py:80, 1069-1070) and `NOTE_KEPT_CONFLICT` (classify.py:82, 521-522). Neither blocks the exemption, so a row with a duplicate-dispatch conflict is `cleaned` too. The plan's phrase "nothing else keeps it unread" only measures the unread rules.
- Both effects need a baseline class of `finished` first (plan line 106), which narrows the exposure. The change would be a quiet false negative, not a false wake.
SUGGESTED FIX (one line): set `cleaned` only when the row's fields equal the cleanup shape, for example `class_name == "could not determine"` and `result == "unknown"` (the shape in plan line 94), or restrict the guard to the fields `class` and `result` going to that exact pair.
EFFECT ON GRADES: adds a new Medium finding the cards missed. Changes no existing grade. Not Blocking: nothing the plan names rests on it, and spec line 28 only demands the cleaned-after-finished case.

ID: INV-004
CATEGORY: collection_boundaries
ASSUMPTION: The planned test matrix covers the shapes of the live payload, so a passing matrix means the real payload seeds.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE:
- The live payload has 14 gone source rows for 11 dispatches: ctx_57e499ca87cc, ctx_ae2de7d92e38 and ctx_bd76bb6b1950 each appear twice (artifacts/live-payload-reduced.json:78-89, 90-101, 126-137). The design handles it, since `reasons` is a SET of texts per dispatch (plan line 79).
- No planned case pins "the same gone reason twice for one dispatch". Task 1 builds the live-shaped case from "11 settled gone rows" through a one-source `gone(dispatch)` helper (plan lines 30, 32); the mixed-reason case uses a DIFFERENT second reason (plan line 34); Task 2 and the 13-member list (plan lines 51, 119) do not name it. An implementation that counted sources, or compared a list instead of a set, would pass every planned unit case and fail only on the Task 4 replay.
- Mitigation that exists: the Task 4 acceptance replays the real shape (plan line 84), so the defect would be caught before merge, which is why this is not Blocking.
SUGGESTED FIX: add one case to Task 1: a settled row, `NOTE_CONTRACT_UNREADABLE`, two identical `gone(d)` sources, expect read and `complete` True; add it to the Task 7 member list.
EFFECT ON GRADES: adds a new finding (Note, Medium at most). No existing grade changes.

ID: INV-005
CATEGORY: sufficiency_challenge
ASSUMPTION: The goal "the watcher completes its first scan and seeds" (plan line 15) holds on the real host once the plan is done, not just on the reduced copy.
STATUS: UNADDRESSED (residual, by design)
SEVERITY: LOW
EVIDENCE: Three downstream conditions would keep a real host at `not_seeded` although the plan is implemented correctly:
(a) A removed worker whose Orca outcome is not settled: `_lifecycle` returns "unknown" or "running" (classify.py:949-954), the exemption needs exact "settled" (plan line 79), the row stays unread. Intended.
(b) A contract gap of `outside root`. The older payload of 2026-12-13 had one such failed, exited row; the prototype left it unread (.dev/troubleshoot/bug-coord_watch-never-seeds-removed-worker-20261217222904/tier1-observation.md:43, 144). Intended (plan line 34, negative witness).
(c) An unscanned `claude project ...` or `transcript ...` source: the watcher's gap rule (observation.py:251-254) uses `ASK_SOURCE_PREFIXES = ("claude project ", "transcript ")` (report.py:88) and has no equivalent of the ask-coverage exclusion for stale scan-cap sources (report.py:903-916). Unchanged by the plan (plan line 21, REQ-1443005).
The live payload of 2026-12-17 had no gap source (tier1-observation.md:77, "gap source count: 0") and the positive witness is taken on the REDUCED copy (source.md:29), so no run on the full 411-row payload after the fix is required. The prototype run on the full payload gave "unread before 13 after 0, gap False" (tier1-observation.md:141), which is the nearest evidence and is consistent.
EFFECT ON GRADES: none. It is a caveat for the pull request text, not a defect. No new finding.

ID: INV-006
CATEGORY: count_divergence
ASSUMPTION: The counts in the plan and spec agree: 13 members, 23 rows, "13 of 411", 11 + 2.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE:
- 23 rows in the reduced payload (row ids at live-payload-reduced.json:141, 158, 176, 195, 212, 231, 249, 268, 286, 304, 323, 342, 361, 379, 396, 414, 432, 451, 469, 487, 506, 525, 543). 11 rows carry `unscanned: contract not readable` (lines 185, 221, 258, 276, 313, 332, 351, 404, 441, 496, 515) and all 11 are lifecycle settled; 2 rows carry the exit note (lines 293, 421) and both are settled (299, 427). So 13 of 23 is the right pair for plan line 84, and "13 of 411" (source.md:7) is the same 13 on the full payload (tier1-observation.md:73). 4 rows are `running` (153, 374, 482, 555) and 6 settled rows carry no unread note, which sums to 23.
- 13 members (plan line 119): 2 exempted notes + 5 reason variants + 4 stay-unread notes + cut worker-show + transcript rule = 13. Agrees with the spec's "thirteen sibling members".
- Wording nit only: the member `absent` is "not a source" (plan line 119; probes.py:2293-2299 adds neither a source nor a note for it), so the only planned test that maps to it is "note with no matching source" (plan line 34), which is a different shape. Mapping it in Task 7 needs a sentence.
EFFECT ON GRADES: none. Confirms C-008 and C-009 verified_ok.

ID: INV-007
CATEGORY: count_divergence
ASSUMPTION: "more than STUCK_TICKS scans" and "at least 300 seconds apart" are consistent with the production constants and prove what they claim.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE:
- `stuck` triggers at `unread_ticks[row_id] >= STUCK_TICKS` with STUCK_TICKS = 6 (changes.py:39, 268), and the existing test uses exactly STUCK_TICKS scans (tests/coord_watch/test_module.py:333-335). "More than" is stricter and harmless. A cleaned row is never unread (changes.py:266-271), so the count could be anything for that counter.
- HYSTERESIS_S = 240 (changes.py:36-38); `confirmed` needs `at - first >= 240` and a different `observed_at` (changes.py:238-244). 300 satisfies it. The first scan seeds, the second creates the candidate (changes.py:312-314), the third at least 300 s later confirms, so three scans suffice and the plan's wording covers it.
- Vacuity risk: `scan()` fixes `observed_at` at "2026-12-14T10:00:00Z" (test_module.py:44). If a test forgot to vary it, no candidate could ever confirm and the "no false wake" test would pass without Part B. The plan guards this twice: the acceptance demands the guard cases FAIL on Task 4 code (plan line 99), and the working-baseline control still sends its change (plan line 96).
EFFECT ON GRADES: none. Confirms the plan's own check; no new finding.

ID: INV-008
CATEGORY: guard_conditions
ASSUMPTION: A non-string, absent or oddly cased lifecycle can never exempt a row or make the payload unusable; the dispatch id derived from `row_id` matches the source name; the gone text is exact.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE:
- `dims.get("lifecycle")` goes in the field dict but not in the validity clause `ok` (observation.py:134-158; plan line 78). `row.get("lifecycle") == "settled"` is False for 5, a list, a dict, None and "Settled" without raising; the value is never hashed.
- `dispatch = row_id.removeprefix("orca:")` (observation.py:189) agrees with how the producer writes both sides: row id `f"orca:{o.dispatch}"` (classify.py:1059) and source name `f"contract {obs.dispatch}"` (probes.py:2273); both are run through `sanitize` in `to_json` (report.py:981, 990). A transcript row has no dispatch and its lifecycle is "unknown", so it never reaches the exemption.
- The reason text: the producer's constant is probes.py:2133, the equality pin is Task 1 (plan line 38; source.md:30). `sanitize` leaves the ASCII text unchanged (it appears verbatim at live-payload-reduced.json:58). An empty reason set is never `== {gone}`, and a row with the contract note and no matching source stays unread (plan line 34).
- One [INFERRED] edge: "gone" is decided by `Path(obs.worktree_path).is_dir()` being False (probes.py:2138-2141). A volume that is briefly unavailable would read as gone, so the watcher would treat the row as read. Intended risk of the design, small.
EFFECT ON GRADES: none. Supports A-005 QUALIFY (exact equality is what keeps the guarantee).

ID: INV-009
CATEGORY: guard_conditions
ASSUMPTION: Dropping `NOTE_EXITED_UNREADABLE` for a settled row can never hide a transcript that really was unreadable.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `_exit_proof` attaches the exit note when `fenced_evidence == "unreadable"` OR `transcript_readable is False` (classify.py:272-275). The second cause also adds `NOTE_TRANSCRIPT_UNREADABLE` through `classify` (classify.py:523-524), and that note is in `UNREAD_NOTES` (observation.py:39) and is not dropped (plan line 79 drops only the exit note and, conditionally, the contract note). So an unreadable transcript still keeps the row unread. The claim that the sweep never fills in `fenced_evidence` is true: the default is "unreadable" (models.py:185) and a search of src/superclaude/cli/sweep found no other writer (Grep for `fenced_evidence` listed only classify.py reads and models.py:185).
EFFECT ON GRADES: none. Supports ACCEPT of A-002 and A-005.

ID: INV-010
CATEGORY: interaction_effects
ASSUMPTION: Leaving `lifecycle` out of `WATCH_CONSUMED_FIELDS` (and so out of the quiet fingerprint) cannot make the watcher read a stale lifecycle.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: The fingerprint is over `QUIET_FINGERPRINT_FIELDS`, the watched paths minus `observed_at` (src/superclaude/cli/sweep/contract.py:44-67), and lifecycle is not in it. A quiet tick skips only the NEW REPORT PAIR: `quiet_step` re-publishes `latest.json` from the fresh scan, `{**data, "report_path": ...}` (src/superclaude/cli/sweep/module.py:218-234, 309-312), and the module's payload is read back from that (module.py:330). So the watcher sees the current rows, including `detail.dimensions.lifecycle` (report.py:1005), on every tick. A lifecycle-only flip simply does not by itself force a new report pair, which is harmless here because it always comes with a notes or class change. Second effect, also fine: `test_every_watched_field_has_a_reader_type` requires `set(TYPES) == set(contract.WATCH_CONSUMED_FIELDS)` (tests/sweep/test_watch_contract.py:127-130), so the plan's local pin must NOT add a TYPES entry; it does not (plan line 60). The cost is that contract.py's statement that it "is the one place that names" the consumed paths (contract.py:1-8) stops being true for this one field; the plan states why (plan line 60).
EFFECT ON GRADES: none. No new finding (at most a Note).

ID: INV-011
CATEGORY: interaction_effects
ASSUMPTION: Part A and Part B together keep the detector's counters and candidates consistent, and the `new_decision` guard works.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: For a cleaned row `row.unread` is False, so `unread_ticks` is popped, not advanced (changes.py:266-271), and `stuck_partial` cannot fire. An empty diff runs `candidates.pop(diff_key)` and `continue` (changes.py:305-308), which is the "pending candidate is dropped" behaviour in plan line 96. `new_decision` is evaluated before `diff_fields` (changes.py:298-302), so the guard cannot hide it; a terminal-ask row is skipped before the diff (changes.py:288-289). The baseline is never refreshed for a suppressed row (no `fold` on that path), so it stays `finished`; a later kept copy that makes the row `finished` again then compares equal (classify.py:377-398). One nuance: a contract-gone row is forced to `could not determine` with `waiting_kind = None` (classify.py:490-498, 1131-1132), so the case "a cleaned row that gains `waiting_kind`" can only occur in a hand-built payload. Spec line 28 asks for it anyway, so the test is correct but synthetic.
EFFECT ON GRADES: none. Supports A-003 and A-004 QUALIFY.

ID: INV-012
CATEGORY: collection_boundaries
ASSUMPTION: Empty or one-element inputs behave: rows without a dispatch, empty notes, a payload of only exempted rows, a transcript source gap.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: A `transcript:` row keeps its own rule (observation.py:196-197; plan line 79 "unchanged"), its lifecycle is "unknown", and `dispatch` is None so the contract rules never apply (observation.py:189-195). Empty notes: `any(...)` over `[]` is False (observation.py:190). A payload of only exempted rows is `complete` through `not unread and not gap` (observation.py:273) and `_seed` then seeds (changes.py:164, 177-203); `deliver` writes a quiet seed because `exists` is False (pending.py:309, 374). Planned cases for the transcript and worker-list gaps are in plan line 36.
EFFECT ON GRADES: none. No new finding.

ID: INV-013
CATEGORY: interaction_effects
ASSUMPTION: The task order and the helper changes do not create an untested step (Task 3 pin before Task 4; `Row` gets a defaulted field after a required one).
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `cleaned: bool = False` after `unread: bool` is legal for a frozen dataclass (observation.py:62-74). The only constructor in src is `observe` (observation.py:260-270) and the only caller of `diff_fields` is `detect` (changes.py:305), as plan line 110 says. No test calls `_unread_rows` or `_parse_row` of the watcher directly (Grep of tests found only test names that mention "unscanned"), so changing the return shape of `_unread_rows` in Task 6 breaks no existing test. The scan() helper's missing rule keyword is already C-003; the helper also fixes `detail.dimensions.result` to None (test_module.py:56), so "result unknown" in plan line 94 and 96 needs the same kind of override (a one-line addition to C-003's fix, not a new finding).
EFFECT ON GRADES: none for the cards. Slightly widens the C-003 fix (add `result` next to `rule`).

## Category 6 gate enumeration (inline, no branch-trace.md exists)

Target input: PKG/artifacts/live-payload-reduced.json, replayed by PKG/artifacts/replay_tick.py (observe, then pending.tick). Assertion site: `complete = True` and `tick outcome = None` (source.md:29). Fix site: `_parse_row` and `_unread_rows` (plan lines 78-79).

| # | Gate (file:line) | What it needs | Does the target pass |
|---|------------------|---------------|----------------------|
| G1 | observation.py:212-215 | payload is a dict, `schema_version` in `{JSON_SCHEMA_VERSION}` (models.py:20 = 1) | Yes: payload line 2 is 1 |
| G2 | observation.py:216-218 | non-empty string `observed_at` | Yes: line 3 |
| G3 | observation.py:219-225, 127-159 | every row well formed: string id, string class and rule, `waiting_kind` and `policy` str or None, `person_started` bool or None, `result` str or None, `notes` a list of strings. The new `lifecycle` entry is outside `ok` (plan line 78) | Yes for the 23 rows (result is "unknown" or a string at the dims blocks, e.g. lines 152, 170, 189) |
| G4 | observation.py:226-227 | unique row ids | Yes: 23 distinct ids (list in INV-006) |
| G5 | observation.py:228-234 | `scope.root` resolves equal to `root` | Yes by construction: replay_tick.py:11-12 passes the payload's own root |
| G6 | observation.py:235-239 | string `window` (no recorded window in the replay) | Yes: line 4 |
| G7 | observation.py:240-245 | `sources` list of dicts, `scope.runs` list of strings | Yes: lines 7-10 and 11-137 |
| G8 | observation.py:190 (changed by plan line 79) | no trigger note left after the two exact-equality drops | 11 contract rows: lifecycle settled (lines 190, 226, 263, 281, 318, 337, 356, 409, 446, 501, 520), dispatch set == {gone} (sources at 55-137, duplicates dedupe), contract note equal, dropped. 2 exit rows: lifecycle settled (299, 427), exit note equal, dropped. Other 10 rows were already read (hc1-negative-witness-unfixed.txt:10-11 counts 13 of 23 unread) |
| G9 | observation.py:192-195 (plan line 79) | not in `cut_shows`; in `contract_gaps` only if settled and `gone_only` | Yes: no `orca worker-show` source (the source list at 12-137 has none); 11 rows are settled and gone_only |
| G10 | observation.py:196-197 | transcript rule | Not reached: no `transcript:` rows |
| G11 | observation.py:251-254 | no unscanned source whose name starts `orca worker-list` or a `ASK_SOURCE_PREFIXES` entry (report.py:88) | Yes: the worker-list source is read (line 13-16); the 3 unscanned sources are `git status ...` (lines 31-35, 43-47, 49-53) and do not match the prefixes |
| G12 | observation.py:273 | `complete = not unread and not gap` | True |
| G13 | pending.py:417-438 and changes.py:222-228 | state file missing, `observed_at` parses as `%Y-%m-%dT%H:%M:%SZ` (changes.py:52, 98-103) | Yes: "2026-12-17T22:34:02Z" |
| G14 | changes.py:164, 177-203 | `_seed` needs `obs.complete`; it seeds every row silently | Passes after G12. `decisions` excludes the two `terminal_ask` rows (`decision` property, observation.py:80-83), so no bootstrap is sent either |
| G15 | pending.py:433-451 | `loaded.status == "missing" and not d.seeded` would return `not_seeded` (pending.py:433-438); here `d.seeded` is True so `deliver` runs and a quiet seed is written (pending.py:309, 374) | `outcome = None`. If a send did happen, `TickResult(None, ...)` is returned on success too (pending.py:396), so the printed outcome is None either way |

Producer-pin gates (source.md:30, first half), same method:

| # | Gate | Does `orca(outcome="succeeded")` pass |
|---|------|--------------------------------------|
| P1 | `sweep_input(now, orca_rows=[orca(outcome=o)])` builds a valid input (tests/sweep/test_classify.py:149-151, 218-243) | Yes |
| P2 | `run(...)` invariants (test_classify.py:246-257) | Yes for any single Orca row (safe worktree never "yes"; classes in CLASSES, models.py:117-126) |
| P3 | `_lifecycle` returns "settled" for succeeded, partial, failed; "unknown" for None; "running" otherwise (classify.py:949-954, 106, 121-122) | Yes |
| P4 | `to_json(result, ctx, "")` needs `result.summary["counts"]`, sources, worktrees (report.py:958-987) | Yes: `classify_all` builds them (classify.py:1145-1164); the same call pattern is used in tests/sweep/test_report.py:615 |
| P5 | `_row_detail` copies `r.row.lifecycle` (report.py:874-891) | Yes: no worktree is needed for the dimensions block |

Downstream conditions that WOULD falsify "the plan alone is enough" (each named in a finding):
1. The plan as written, before the consensus fix: Task 3 pins only "unknown" values through `to_json` and stops at `row.lifecycle` for the classifier (INV-001).
2. A production row that is `cleaned` although a contract was read or a conflict note is present: Part B hides its real change (INV-003).
3. A real host whose scan still holds a non-settled removed worker, an `outside root` row or an unscanned transcript source: the replay still passes on the reduced copy, the host stays at `not_seeded` (INV-005).

Overall effect on the merged verdict: none. FAIL stands on C-001 (Blocking, Missing) and C-002 (Blocking, Decision). New items to add to the merged list: INV-003 (Medium) and INV-004 (Note or Medium).
