# Refactoring Plan

## Overview
- Base: Variant 2 (sonnet:analyzer), file `variant-2-sonnet-analyzer.md`.
- Incorporated from: Variant 1 (opus:architect) `variant-1-opus-architect.md`; Variant 3 (haiku:backend) `variant-3-haiku-backend.md`; the debate files `round1-*`, `round2-*`; the probe `invariant-probe.md`.
- Changes planned: 16. Changes not made: 7. Overall risk: Medium (the plan rewrites two decisions and adds one sweep change as a prerequisite).
- Output: `../merged-output.md` (relative to this folder), a requirements spec of 150 to 260 lines, plain-English owner questions kept.

## Planned Changes

### Change 1: correct the data-source premise (base fact error; probe INV-001, INV-013)
- Source: probe INV-001, `sweep/commands.py:155-209,317-320`.
- Target: V2 sections 1, 2.1, 3 FR-2.
- Approach: replace. The sweep writes only `<stem>.md`; JSON v1 goes to stdout. Option (a) now reads "the sweep also writes `<stem>.json` beside the report (same atomic publish), the observer reads the newest one". Add prerequisite P-1 (sweep writes the JSON file; newest chosen by modification time, never by name order, ignoring `.tmp`) and prerequisite P-2 (who runs the sweep, how often; open owner fact).
- Risk: Medium. Adds a sweep change inside a package that tests as read-only (`tests/sweep/test_readonly.py`); state that the new write goes through the same publish function.

### Change 2: separate owner questions for the file source and the four keys (V1 U-001; debate S-003)
- Target: V2 section 2.1 and section 7.
- Approach: insert. Four lines: (i) which source (a/b/c/d); (ii) "may the observer read one local file besides Orca"; (iii) "may the four filled dimensions (lifecycle, health, result, freshness) become JSON keys, reversing the OQ-11 rule"; (iv) who runs the sweep. Each has one line per answer.
- Risk: Low.

### Change 3: summary built deterministically (concession of V2 FR-4; probe INV-007)
- Target: V2 FR-4.
- Approach: replace. One string from `class`, `rule` and `evidence`; no free text, no advice. State that `evidence` is machine wording (paths, ids, worker outcome), so item 2's "plain-English summary" is only partly met until a wording step is specified and the owner accepts that.
- Risk: Medium.

### Change 4: named steps blocked, lifecycle only (debate C-002 unanimous; probe INV-004)
- Target: V2 FR-6 and the blocked table.
- Approach: replace. Only `lifecycle`, `health`, `result` have a producer for Orca rows (`classify.py:935-937`); `freshness` is set only on `transcript:` rows (`classify.py:969`); `phase`, `approval`, `admission`, `evidence_packet`, `tests_review` are never set. Item 4 BLOCKED; show `lifecycle` as one coarse state; keep V3's step contract (id, order, six states, success never implies acceptance) as the later target.
- Risk: Low.

### Change 5: join rule (V1 corrected; debate; probe INV-008, INV-009, INV-010)
- Target: new FR group after V2 FR-3.
- Approach: insert. Join sweep row `row_id` `orca:<dispatch>` to the observer's dispatch id; an empty or unknown id never joins; the sweep already merges duplicate dispatches into one row with a note (`classify.py:553-570,944-945`), so show that note instead of a quarantine rule; unmatched rows print "unknown (no sweep row)"; compare `scope.runs` and `scope.root` with the observer's Runs and mark others "unknown (outside sweep scope)"; show observer and sweep row counts and say when the sweep was cut (`bound_reached`, `total_is_lower_bound`). Join still gated on a live check (V-8).
- Risk: Medium.

### Change 6: file safety block, reduced from V3 (V3 FR-27 to FR-34, FR-40; probe INV-002, INV-005, INV-011)
- Approach: insert. Atomic publish; open the file once, check it is regular on the opened handle, read bounded from that handle; failed read or schema mismatch shows "sweep data unavailable" and leaves Orca facts untouched (V2 FR-9); last-good data stays visible labelled stale with an expiry and tied to the Run scope it was read for; age is computed from `collected.end`, a future timestamp shows "clock skew"; the limits (size, age) are set from the real sweep cadence and from a 100-session fixture, not from numbers in this spec. No whole-file rejection for one bad row; duplicate JSON object keys reject the file.
- Risk: Medium.

### Change 7: sanitizer and export allow-list (V3 FR-36 to FR-39; probe INV-006, INV-015)
- Approach: insert. Every string read from the file (including `report_path` and paths) passes the observer's sanitizer before display, export or log; exports and logs use an allow-list of fields; question text stays on screen only; error messages never quote file content.
- Risk: Low. Closes a HIGH finding (INV-006).

### Change 8: issue link and repository source (V1 correction; probe INV-016)
- Approach: replace V2 FR-5 text. Issue number only from the exact `<login>/issue-<N>` branch pattern, labelled "from branch name", never called a verified association; a URL is built only when the repository is `IronbellyOrg/IronClaude` taken from the `origin` remote, never from Orca's project id (25 older worktrees report the upstream). Because the observer never runs git, the sweep (which already reads git) adds one top-level `repository` key from `origin`; without it no URL is shown. PR link null until a source is verified; any supplied link must be HTTPS and match the repository (V3 FR-16, FR-17).
- Risk: Medium. Closes a HIGH finding (INV-016).

### Change 9: last-scan line (debate X-004)
- Approach: replace V2 item 7 text. Show `safety_net.last_scan_at` only as "ask relay: last complete scan" and its `lapsed` flag only as an ask-delivery warning; list watcher state with the unavailable facts; never describe either as sweep freshness or watcher health.
- Risk: Low.

### Change 10: item 7 and item 5 wording (debate X-001, C-006; V1 FR-10)
- Approach: keep V2 facts-only item 7; item 5 shows "cannot open sessions from here" plus the copyable worktree path plus the dispatch id.
- Risk: Low.

### Change 11: read-only wording (debate X-003)
- Approach: replace the two labels with one boundary: "read-only in this issue; stable ids only; no action code; #727 decides writing".
- Risk: Low.

### Change 12: key layout (debate C-003, 2 of 3)
- Approach: one namespaced per-row object (name chosen at design time) holding the new fields, a per-field source tag, existing top-level `sources` kept; flat keys named as the minority view.
- Risk: Low.

### Change 13: shortfall statement for the owner (probe INV-018)
- Approach: insert at the top of the decision section. State plainly: with these answers, item 3 delivers an issue number and no PR link, item 4 delivers a lifecycle word and no named steps, item 5 delivers a disclosure, item 2 delivers machine wording. The owner approves that, or items 3 to 5 stay open.
- Risk: Low.

### Change 14: scale test dimension (probe INV-019; item 6 independent)
- Approach: add to C-5 and the verification list: the 5/8/10 by 50/80/100 grid also covers sweep-file cases (absent, stale, oversize, ambiguous join) at 160, 116, 80 columns, NO_COLOR and ASCII.
- Risk: Low.

### Change 15: verification list (V1 U-002, V3 V-9, debate A-003 to A-005)
- Approach: extend V2 section 6 with: v1 key-and-type survival test; grep test that `adapter.py` gains no template; marker-leak test for question text in export, snapshot and log; the report-section-to-JSON-key parity inventory (A-005); P-1 and P-2 as release gates; join check V-8; run of every other reader of the sweep JSON (the ask relay) against the new keys.
- Risk: Low.

### Change 16: package answer and blocked table (V2 section 5 and 7, updated)
- Approach: update the blocked table (items 2 to 5, 7, plus P-1, P-2, the origin repository key) and the one-line package answer to include the new questions. Preserve V2's root-cause section, with the corrected premise.
- Risk: Low.

## Changes NOT Being Made
| Diff point | Non-base approach | Why rejected (debate evidence) |
|---|---|---|
| X-001 | V3: deterministic suggestion text with a "Suggestion only" label | V3 withdrew it in round 2; no producer exists; the sweep recommends nothing |
| C-002 | V1: steps from `phase`; V3: full step list now | `phase` is never set; no producer; kept as later target only |
| C-004 | V1: `safety_net.limit_seconds` as staleness limit; V3: 45 s | The first is the 600 s ask limit; the second has no evidence; V3 withdrew it |
| S-001 | V3: 40 requirements and whole-snapshot invalidation on a duplicate id | Both V1 and V2 objected, V3 conceded; the sweep merges duplicates into one row |
| C-003 | V1: new `session_id` key | `row_id` already holds `orca:<dispatch>` (`classify.py:934`) |
| X-003 | V3: "prepare for two-way" option label | V3 conceded it adds nothing beyond the shared wording |
| C-001 | V2 and V3: free `summary` or `summary_text` text | Replaced by the deterministic string of Change 3 |

## Risk Summary
| Change | Risk | Impact if wrong | Rollback |
|---|---|---|---|
| 1 | Medium | Sweep gains a JSON file; tests of the read-only sweep must still pass | Revert to option (c) or (d) in the owner question |
| 3, 5, 6, 8 | Medium | Wrong join or link shown | Unknown is shown instead; checks V-8 and the marker tests |
| Others | Low | Wording only | Edit |

## Review Status
Auto-approved (non-interactive run).
