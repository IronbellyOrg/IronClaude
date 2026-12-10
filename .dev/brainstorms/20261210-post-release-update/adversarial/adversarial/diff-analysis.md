# Diff Analysis: spec comparison (post-release update)

## Metadata
- Generated: 2026-12-10T17:03:00Z
- Variants compared: 3 (V1 = opus:architect, V2 = sonnet:refactorer, V3 = haiku:qa; model tokens are labels only, no model override was applied to any agent)
- Files: `variant-1-opus-architect.md` (119 lines), `variant-2-sonnet-refactorer.md` (150 lines), `variant-3-haiku-qa.md` (84 lines)
- Total differences found: 16 (structural 2, content 10, contradictions 0, unique contributions 5 folded into content rows, shared assumptions 4)
- Categories: structural (2), content (10), contradictions (0), unique (6), shared assumptions (4)

Convergent points (all three agree, so not diff points): D1 names need no edit and the failed ancestry check stays a WARN; SKILL.md:91 and the "Never stage" guardrail (:349) are not edited because two tests pin their exact text; D2 delete workstreams D and E outright, keep letters A, B, C, delete the two guide templates; no new script, flag, file or agent; D5 reads the tag only (merge commit is the tag's own commit, version is the argument, `record.sh check` is not called); exact tag match with the substring fallback removed; baseline of the additive diff is the tag of the newest prior manifest; the same set of about 14 to 16 files; `docs/developer-guide/release-procedure.md` is piece 3's; HOW-WE-WORK plus its plugin copy and the S13 fixture text change; `tests/unit/test_cli_install.py:222-223` loses two lines; CHANGELOG gets one entry.

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| S-001 | Edit-list grain | One row per concern with ids S1..S8, R1..R3, T1..T3, M1, H1..H4, TX | One row per file, 15 rows | One row per file with line sets, 16 rows | Low |
| S-002 | Line stability of SKILL.md | Rule: every edit above line 189 is line-neutral so lines 41, 74, 91 keep their numbers (piece 3 cites them) | Net -10 lines, no stability rule | In-place edits except deletions at 48-49 (moves the WARN bullet from 74 to 72) and asks piece 3 to cite "the WARN bullet of Wave 0" | Medium |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| C-001 | Workstream C (install run on the tag) | Keep, but shrink: ONE fresh scenario when the tag message or notes cite a pre-release record whose tested tree equals `<tag>^{tree}`; other paths `carried-forward` (new rule S8, +3 lines, uses existing `carried_forward_from`); with no record, C runs as today | Keep exactly, zero edit; the existing additive carry-forward covers the overlap | Keep exactly, zero edit; reading the record needs `record.sh` which does not exist and a network read in a read-only phase; carry-forward from a record is the "stale carry-forward" the skill warns about | High |
| C-002 | Untagged version | Keep the confirmed pre-tag route as is (no edit, no formal mode); improvised anchor stays | Delete the route: STOP with a message; three small edits (SKILL:71, :73, :303) | Keep the route and formalize it: user names the commit, run labelled `<version>@<sha7>`, report says `tag: none`, that commit stands for the tag in Wave 1 (edits :73, :303, +test T2) | High |
| C-003 | Exact tag mechanics | Accept with or without leading `v`; a prefix match stops and lists candidates | `git tag --list <version>` and require the printed name to equal the argument; delete only the "whose name contains it" clause | As V2 plus `git fetch origin tag <version>` first, because Wave 0 lists local tags before Wave 1's fetch, so a tag made in another session is invisible and the user could confirm a "pre-tag run" for a tagged release; on no match print the tags that contain it, never pick | Medium |
| C-004 | Baseline of the additive diff | SKILL:76 and :95 (newest = highest `tag`, not file time), additive-diff:13 and :14 (CHANGELOG range), record both baselines when they differ, report names skipped tags | SKILL:76, additive-diff:13 and :14; keep field name `previous_tag` redefined as "last post-released tag"; "highest version below", not file time | SKILL:76, :96, :99; leave additive-diff:13 unchanged because its `<prev_tag>` already means the baseline (line 52) | Medium |
| C-005 | SKILL:74 working-tree wording | Optional S4: "working tree's version metadata" becomes "tagged tree's" so a daily that moved on (new version prep) raises no false finding | No edit | No edit | Medium |
| C-006 | Report header evidence of the merge commit | Not proposed | Not proposed | Report header prints `<tag> at <40 hex>` (template line 9) so a reviewer compares it with the release result's `merge_commit` | Low |
| C-007 | Manifest `schema_version` | Bump 1 to 2 so a missing D or E block reads as retired, not forgotten | Keep 1; grep found no code reading the manifest | Silent; drops keys, older D and E keys are ignored | Low |
| C-008 | How D and E retire in SKILL.md | Two short retirement lines replace the bullets (letters never reused) | Delete outright | Delete outright | Low |
| C-009 | New tests | 4 tests (retired stay retired, exact tag, baseline, no "release gate" wording) | 3 tests (exact tag, guides gone, baseline) | 6 tests T1..T6 including a broad negative regex over the skill folder (T4) and a manifest JSON parse (T5); plus six mechanical acceptance checks for the first real release | Medium |
| C-010 | Asks of piece 3 | Add one repo-specific line to Step 6 saying where the record is (only needed for C-001); drop "human-run test guides" and the "line 74" cite; re-copy HOW-WE-WORK | Drop "human-run test guides" and `--output` "guides" at page L201; land after pieces 2 and 3 | Drop the guides text; cite "WARN bullet of Wave 0" not "line 74"; re-copy plugin file | Medium |

## Contradictions

None on facts: the three variants cite the same files and lines, and the facts they re-ran (`git tag --list` is exact, `carried-forward` and `carried_forward_from` exist, v6.0.0 skipped D and E) agree. The disagreements are conclusions (C-001, C-002).

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | V3 | Fetch the tag before listing it (C-003), found by comparing Wave 0 (:71) with Wave 1 (:91) order | High |
| U-002 | V1 | "Tagged tree" wording at SKILL:74 (C-005) | Medium |
| U-003 | V1 | Line-neutral rule for SKILL.md so piece 3's cites stay true (S-002) | Medium |
| U-004 | V3 | Six mechanical acceptance checks for the first real release, and a "becomes untested" list | High |
| U-005 | V2 | Landing-order note: land after pieces 2 and 3 or re-copy the plugin HOW-WE-WORK; sync-dev does not delete, so verify-sync can flag orphans in a developer's local `.claude/` | Medium |
| U-006 | V1 | New text must not contain the audited git and gh verbs or the worker-contract write-verb audit grows rows (V3 repeats it) | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|---|---|---|---|---|---|
| A-001 | GitHub's default branch stays the daily branch, because both the ancestry check (:91) and the docs-PR base (:348) follow the live default | D1, D5 in all three | STATED (V1 open question 3, V2 section 9, V3 section 4) | A move of the default to the release branch makes the check pass without proving the merge-back | Promoted |
| A-002 | The owner accepts losing hand-test guide generation in this generic skill | D2 in all three | UNSTATED as a risk (PR 1258 wrote 25 guides on 8 Dec; v6.0.0 skipped them by decision 6.6; piece 2 H1 replaces them) | If the owner still wants guides for repos without release-testing, deletion removes the capability for them | Promoted |
| A-003 | The tag is visible in the local clone when Wave 0 resolves it | D4 in V1 and V2 | UNSTATED in V1 and V2, STATED and fixed in V3 | A fresh tag made by the release session is not local; "not tagged" STOP or a wrongly confirmed pre-tag run | Promoted |
| A-004 | Nothing parses the manifest template and no test compares routing-row text with fixture text | edit lists in all three | STATED as UNVERIFIED (V1, V2) | A hidden test fails on the first CI run | Promoted |

## Summary
- Total structural differences: 2
- Total content differences: 10
- Total contradictions: 0
- Total unique contributions: 6
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1 counted with UNVERIFIED notes, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002
- Debate topic levels (auto-tag): L1 surface: S-001, C-008; L2 structural: S-002, C-001, C-002, C-004, C-006, C-007, C-009, C-010, A-002; L3 state mechanics: C-003, C-005, A-001, A-003, A-004. All three levels are covered.
