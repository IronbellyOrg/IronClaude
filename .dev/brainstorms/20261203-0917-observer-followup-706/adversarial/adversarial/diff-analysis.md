# Diff Analysis: spec Comparison (issue 706 owner decisions)

## Metadata
- Generated: 2026-12-03T09:40:00Z
- Variants compared: 3 (V1 opus:architect, V2 sonnet:analyzer, V3 haiku:backend)
- Total differences found: 16 debate points (structural 3, content 6, contradictions 4, shared assumptions promoted 3) plus 9 unique contributions
- Categories: structural (3), content (6), contradictions (4), unique (9), shared assumptions (6 listed, 3 promoted)
- Agreement (not debated): all three recommend item 1 = (a) sweep JSON v1 plus additive keys, read from a file, never by running the sweep; item 5 = (b) disclose that the view cannot open sessions; the observer stays without any write path in this issue.

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|------|----|----|----|----------|
| S-001 | Size and granularity of requirements | 12 FR, 6 constraints, 9 checks | 13 FR, 6 constraints, 10 checks | 40 FR, 8 constraints, 14 checks, with an integrity and operations block | Medium |
| S-002 | How evidence is shown | Fact table E1-E12, each VERIFIED or UNVERIFIED with file:line | Root-cause section plus evidence table | Plain list E1-E6 plus a status list | Low |
| S-003 | Owner answer format | One lettered line per answer; item 1 split into two questions | One question per decision, a four-letter package at the end | Lettered answers; "choose one of a/b and one of c/d" | Low |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|-------|----|----|----|----------|
| C-001 | Where the per-session summary (item 2) comes from | Observer composes it from `class`, `rule`, `evidence` and the nine dimensions; no new text key | Sweep adds a `summary` string per row | Sweep adds `summary_text` inside `observer_detail`; deterministic template | Medium |
| C-002 | Data for named steps with state colours (item 4) | Derived from the `phase` and `lifecycle` dimensions; no new list | Sweep adds an ordered `steps` list of name and state | Sweep adds `steps` with id, order, six named states and provenance | High |
| C-003 | Shape of the new JSON keys | Flat keys (`session_id`, `worktree_path`, `branch`, `links`) plus a `dimensions` object | Flat keys (`worktree_path`, `summary`, `links`, `steps`) | One `observer_detail` object per row holding everything, with provenance per field | Medium |
| C-004 | When sweep data counts as stale | Age against the sweep's own `safety_net.limit_seconds` | A limit chosen at design time | 45 seconds, keep last good data with a stale label, reject future timestamps | Medium |
| C-005 | Pull request link source (item 3) | Always null until a source is verified | Null unless a source is verified | Link kind `pull_request` accepted from explicit association fields; no source named | Medium |
| C-006 | What item 5 shows instead of opening | Worktree path to copy | Worktree path to copy | Session identifiers only | Low |

## Contradictions

| # | Point of Conflict | V1 | V2 | V3 | Impact |
|---|-------------------|----|----|----|--------|
| X-001 | Item 7: recommendation text | No advice text; facts only (a) | No advice text; facts only (a) | Show deterministic suggestion text with "Suggestion only; no action taken" (b) | High |
| X-002 | Item 3: issue link from the branch name | Set only when the branch matches `issue-<N>` (FR-3) | Same, pattern `<login>/issue-<N>` (FR-5) | Forbidden: "shall not be guessed from branch names" (FR-13) | Medium |
| X-003 | Read-only rule | (a) keep read-only, stable ids only | (a) keep read-only | (b) "prepare for two-way", limited to documenting the separation | Medium |
| X-004 | Show a last-scan line | Show `safety_net.last_scan_at` and `lapsed` as "last sweep scan" | List "watcher state" as unavailable; show nothing | Never derive watcher state from report age; omit entirely (FR-26) | Medium |

Intra-variant notes: V1 joins on `session_id` (FR-6) while its own E12 says the id relation is UNVERIFIED (gated by V-2). V2 says no new sentences are written, yet FR-4 adds a `summary` string. V3 FR-16 requires pull request links but names no source.

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | V1 | Separate follow-up question: may the observer read one local file besides Orca? | High |
| U-002 | V1 | Test that every v1 key survives with the same type, and a grep test that `adapter.py` gains no template | Medium |
| U-003 | V1 | Adding an Orca command later means exactly one new template; the forbidden set never shrinks | Low |
| U-004 | V2 | Root-cause framing: the real question behind item 1 is "may the observer read one file the sweep wrote" | Medium |
| U-005 | V2 | Table of what stays blocked with a fallback for each item | High |
| U-006 | V2 | A failed read shows "sweep data unavailable" and leaves every Orca fact untouched | Medium |
| U-007 | V3 | Integrity rules: atomic publish, size limit, duplicate-key and symlink rejection, no sweep launch on refresh | Medium |
| U-008 | V3 | Provenance per field, with synthetic fixtures labelled `fixture` | Medium |
| U-009 | V3 | Question text never copied into exports, snapshots or logs; step success never implies acceptance | Medium |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | Item 1 (a), all variants | The sweep JSON is written to a stable path another process can read | STATED (V1 E11, UNVERIFIED) | No |
| A-002 | Item 1 (a), all variants | A sweep row id equals the Orca worker id the observer lists | STATED (V1 E12, V2 section 1, UNVERIFIED) | No |
| A-003 | Item 1 (a), all variants | Someone runs the sweep often enough that a fresh file exists; none of the three says who runs it or how often, yet all say the observer never runs it. The freshness state of every new fact rests on this | UNSTATED | Yes |
| A-004 | Item 1 (a), all variants | The sweep's scope (its project root and Runs) covers the same sessions the observer lists, so the join has no boundary gap | UNSTATED | Yes |
| A-005 | Item 1, "same facts as the sweep" | JSON v1 plus the new keys is enough for parity with every section of the sweep report; nobody checked the report sections against the JSON keys | UNSTATED | Yes |
| A-006 | Item 1 (a), all variants | The owner accepts that "the observer reads Orca only" becomes "Orca plus one local file" | STATED (V1 follow-up, V2 risk 1, V3 C-2) | No |

## Summary
- Total structural differences: 3
- Total content differences: 6
- Total contradictions: 4
- Total unique contributions: 9
- Total shared assumptions surfaced: 6 (UNSTATED: 3, STATED: 3, CONTRADICTED: 0)
- Highest-severity items: X-001, C-002
- Taxonomy: L1 = S-002, S-003, C-006. L2 = S-001, C-001, C-003, C-005, X-001, X-002, X-003, A-005. L3 = C-002, C-004, X-004, A-003, A-004.
- debate points for convergence: 3 + 6 + 4 + 3 promoted = 16
