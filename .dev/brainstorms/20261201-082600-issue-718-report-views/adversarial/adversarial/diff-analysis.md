# Diff Analysis: requirements specification comparison (issue 718, report views D1 to D4)

## Metadata

- Generated: 2026-12-01T08:40:00Z
- Blind mode: on. Variants are labelled A, B and C (A = architect, B = analyzer, C = backend); model names are stripped from the copies in `blind/` (original file names keep them and are not shown to advocates).
- Variants compared: 3 (`blind/variant-A.md`, `blind/variant-B.md`, `blind/variant-C.md`)
- Total differences found: 38 (corrected from 36 after the Round 2.5 probe, INV-008: 5 + 14 + 3 + 10 + 6)
- Categories: structural (5), content (14), contradictions (3), unique (10), shared assumptions (6)
- Facts re-read by the orchestrator before comparing (all hold): techref lines 309, 805, 809, 823; SPEC lines 255, 257, 259, 263, 500, 786; `settle.sh:1037-1062`; `settle.md:99`; `view.py:898-902` (exact dispatch join); `render.py:1-10, 1449-1461`; `sanitize.py:1-26`; `parse.py:280-310`. No `orca://` string exists under `src/` (earlier Grep). The issue-716 C14 record definition was not found in this checkout (UNVERIFIED for every variant).

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Acceptance tests | Table of 11 IDs (AT-D1-1 to AT-D4-1) with columns "runnable today" and "kind" | Short bullet list (AT-D1, AT-D2a to c, none for D3/D4), "none runs today" | Seven grouped tests (AT-1 to AT-7), each mapped to requirement ids, labelled "proposed, not executed" | Medium |
| S-002 | Gates | Table of 8 gates (G1 to G8) with source and state, plus a per-item gate mapping | Table of 7 gates plus one explicit order (#719, #716 C14, #720, D1, D2) | Five numbered prose gates (authority, stage order, producer first, safe restore, failure compatibility) | Medium |
| S-003 | Owner Decisions | Six decisions, one decision per block, each with context, recommendation and answer lines | Four decisions, same shape, shorter context | Heading carries a long parenthetical; four conditional decisions ("ask only the next applicable one"), one with proposed numbers | Medium |
| S-004 | Risks | Table of 8 (id, likelihood, effect, mitigation) | 7 plain bullets, no ranking | 6 bold-labelled bullets with a mitigation each | Low |
| S-005 | Front matter and evidence style | YAML front matter and status table; short relative `path:line` citations | Method line, status table; relative `path:line` citations | No table; absolute-path "Evidence:" lines; closing statement that no test was run | Low |

## Content Differences

| # | Topic | Variant A | Variant B | Variant C | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | D2 home and build-now | Display lives in the observer; split into contract layer (fixture-testable) and wiring layer (gated); recommends not building before an owner go | Observer-side rule and fixture "can be written earlier but built only on the owner's go"; asks whether to write it now (recommend No) | Consumer contract "can be defined now"; fixtures "may be specified and fixture-tested"; asks observer vs report skill (recommend observer) | Medium |
| C-002 | D1 matching key | "Entry exists in `orchestrated/`" (matches techref:309, 809); no repository qualifier | Same as A | Repository-qualified identity; same number in two repositories stays separate | Medium |
| C-003 | D1 unreadable or invalid entries | Folder missing or unreadable: show "could not read entries", exclude nothing | Not stated for D1 (three read states stated for D2 only) | Explicit incomplete-exclusion result; valid unrelated entries still processed | Medium |
| C-004 | D1 waiting-decision continuity | Risk RK-6 and Decision 3 only | One note (R-D1-4) | Own requirement (R-D1-5) and own test (AT-2) | Medium |
| C-005 | D2 session states | Three displays: id (plain text), "no live session: <reason>", "no live session: unknown" | "no live session" plus reason from a fixed list; three read states (empty, zero rows, could not read) | Verified-missing shows "no live session" plus reason; failed or stale read shows "session availability unknown" | High |
| C-006 | D2 link construction and session matching | Plain id text until a live Orca check; matching not specified | Link form UNVERIFIED; matching not specified | Link target validation kept separate from text sanitising; match sessions by authoritative id, citing `view.py:898-902` | Medium |
| C-007 | D2 length cap | Cut through `terminal.clip`; cap value not given | Cap value is an owner input (FR-80, S16) | Proposes 256 per line field, 1,024 per block field, marked "proposals" | Low |
| C-008 | D2 writer-absent mode | Display decides from the presence of entry files in the C14 shape, not by calling `report-entry --help` | Titles and links only while `report-entry` is absent; no detection method | Same fallback; no detection method | Medium |
| C-009 | D3 and D4 owner questions | Decision 4 (record D3 as "not pursued plus note") and Decision 5 (meaning of IronFlow copy) | Decision 3 (not pursued vs closed by reference) | "Do not ask new D3/D4 questions now" | Medium |
| C-010 | D4 mechanism if ever restarted | One-way compare, report differences; any write needs its own go | "Nothing to keep in step while the skill is absent" | Compare, apply approved changes, repeat comparison until stable | Low |
| C-011 | Narrowing or splitting issue 718 | Decision 6 (no change, narrow, or split) | Notes narrowing is the owner's call; no decision block | Not mentioned | Low |
| C-012 | Restore decision | Belongs to issue 720; not asked again here | Folded into D1 hold wording | Asked first: "un-park D1/D2?" with answer lines | Medium |
| C-013 | Test placement and fixtures | `tests/observe/`; one fixture file shared with the entry writer's tests so they cannot drift | Observer fixture test; drift named as a risk | Synthetic fixtures; no placement | Low |
| C-014 | D3 safety text | Safety parts "owned by FR-46 and issue 719", no third owner; invariants listed | Same, plus "what neither covers is where the session lives" | Same plus: migration and rollback only after inspecting chosen locations | Low |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact |
|---|-------------------|--------------------|--------------------|--------------------|--------|
| X-001 | What to show when the record has no session id or no reason | `R-D2-6`: display "no live session: unknown" | `R-D2-6`: "no live session" plus reason; unknown case not covered | `R-D2-4`: never describe stale or unproven absence as "no live session"; show "session availability unknown" | High |
| X-002 | Whether fixture and contract work for D2 may start while the item is held | `R-D2-1..9` "not started without an owner go"; Decision 2 recommends No | Decision 1 recommends No; "fully parked until C14 lands" | "Current work may define fixtures and expected outcomes"; "can be reviewed now" | Medium |
| X-003 | Whether the owner is asked anything about D3 or D4 now | Decisions 4 and 5 ask about D3 and D4 | Decision 3 asks about D3 and D4 | "Do not ask new D3/D4 questions now" | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | A | Shared fixture between the entry writer's tests and the display tests (R-D2-9, test placement) | High |
| U-002 | A | Extension seam: one view-builder function plus one render function; new field means allowlist plus builder only | Medium |
| U-003 | A | Gate table with per-item gate mapping and a "decision may relax G7 for the contract layer only" rule | Medium |
| U-004 | A | Decision 6: narrow or split issue 718 so it has a finish line | Medium |
| U-005 | B | Root-cause framing: removal by PR 700 plus absent writer explains why every item is held, with a build order (#719, #716 C14, #720, D1, D2) | High |
| U-006 | B | Names the techref `human_assignee` field (line 805) and says never guess it from the issue's `assignees` | Medium |
| U-007 | C | Repository-qualified issue identity for D1 | High |
| U-008 | C | Separate current, stale, absent and unknown evidence states for sessions | High |
| U-009 | C | Link validation kept separate from sanitising (sanitising does not validate a target) | Medium |
| U-010 | C | Waiting-decision continuity test (AT-2) and the "do not fake the command" compatibility with `settle.sh` | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|-------|-----------|------------------|----------------|--------|--------|
| A-001 | The issue-716 C14 record will carry the human assignee and coordinator and worker session ids D2 needs | All three build D2 on "the single record" | STATED (each marks field names UNVERIFIED) | High: field list not found in this checkout | Promoted (CONTRADICTED risk: if C14 omits them, D2 changes) |
| A-002 | The living-report entry folder layout (`orchestrated/`, `closed/`, `info/`, one file per issue) of the archived design will return unchanged | All three reuse techref:809 behaviour | UNSTATED (the layout is described as designed, not built) | High | Promoted |
| A-003 | The restore question (issue 720, SPEC:786) will eventually be answered Yes; if No, FR-45, FR-46 and FR-48 are dropped or rewritten and D1 and D2 change shape | All three make D1 and D2 conditional on the restore | UNSTATED | High | Promoted |
| A-004 | The observer is the right host for the D2 display | A recommends it; B and C lean to it | UNSTATED in B and C | Medium | Promoted |
| A-005 | The display can tell "writer absent" from "no entries yet" (state guard) | All three use a "titles and links only while report-entry is absent" fallback (FR-80) | UNSTATED (only A names a detection method) | High: wrong guess hides fields or shows stale ones | Promoted |
| A-006 | Specifying work on a parked issue is allowed and useful even though nothing may be built | All three produce full specifications | UNSTATED | Medium | Promoted |

## Summary

- Total structural differences: 5
- Total content differences: 14
- Total contradictions: 3
- Total unique contributions: 10
- Total shared assumptions surfaced: 6 (UNSTATED: 5, STATED: 1, CONTRADICTED: 0)
- Highest-severity items: C-005, X-001, A-001, A-002, A-003, A-005
- Debate point total for convergence: S 5 + C 14 + X 3 + A 6 = 28
- Taxonomy tags (highest level wins): L3 (state, guard, boundary, invariant): C-003, C-005, C-008, X-001, A-002, A-005; L2 (architecture, component, interface; 17 points, completed after INV-008): S-001, S-002, S-003, C-001, C-002, C-004, C-006, C-009, C-010, C-012, C-013, X-002, X-003, A-001, A-003, A-004, A-006; L1 (naming, formatting, style): S-004, S-005, C-007, C-011, C-014
