# Adversarial Debate Transcript

## Metadata
- Depth: standard
- Rounds completed: 2 (Round 1 parallel statements, Round 2 sequential rebuttals) plus Round 2.5 invariant probe
- Convergence achieved: 100% of diff points (16 of 16) after Round 2; 94% (15 of 16) after Round 1
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (labels opus:architect, sonnet:refactorer, haiku:qa; every agent ran as the session model, no model override was set)
- Full statements are kept in the round files named below. This transcript indexes them and holds the per-point scoring matrix.

## Round 1: Advocate Statements
Files (verbatim, same folder): `round-1-advocate-1.md` (Variant 1, architect), `round-1-advocate-2.md` (Variant 2, refactorer), `round-1-advocate-3.md` (Variant 3, qa). Each steelmanned both opponents, listed strengths, weaknesses and concessions, answered A-001 to A-004 (no omissions), and gave a per-point verdict.

Shared-assumption responses (Round 1):

| Id | Advocate 1 | Advocate 2 | Advocate 3 | Outcome |
|---|---|---|---|---|
| A-001 default branch stays daily | QUALIFY | QUALIFY | QUALIFY | Record as a plan precondition with a trigger; no identity-file read |
| A-002 owner accepts losing D and E in a generic skill | QUALIFY | QUALIFY | QUALIFY | Put to the owner as an explicit question; `git revert` is the way back |
| A-003 tag visible locally in Wave 0 | REJECT | REJECT | REJECT | Real hole; fixed by a read-only remote check (Round 2) |
| A-004 nothing parses the manifest template or compares routing-row text | QUALIFY | ACCEPT | QUALIFY | Run the named tests after the edit; add a template parse test |

Notable Round 1 concessions: advocate 1 dropped its carry-forward rule (S8), schema bump, retirement lines, line-neutral rule and leading-v tolerance. Advocate 2 conceded the tag-visibility hole in its own variant and dropped its edit of `additive-diff.md:13`. Advocate 3 conceded that its T4 regex matches the word "are" (25 hits), that its `tag: none` manifest broke its own baseline rule, and that its SKILL:96 cite should be :95.

## Round 2: Rebuttals
Files: `round-2-advocate-1.md`, `round-2-advocate-2.md`, `round-2-advocate-3.md` (sequential; each read the earlier ones). The lead supplied two verified facts: the in-flight PR 1258 manifest has `tag` null and `tag_commit` null (version label `master-51f0c9a1`, `previous_tag` v6.1.0), and the v6.0.0 manifest has `tag` v6.0.0 and `tag_commit` 3f3b34a2.

Movements: advocate 1 moved from "leave the untagged route" to "delete it" (68). Advocate 2 moved from `git fetch` to read-only `git ls-remote` (80). Advocate 3 conceded the untagged route (78) and accepted no edit at SKILL:74 (78). Advocate 3 raised one new rule (no manifest names a tag), which the lead resolved in the shorter form "ground-up" instead of a git-tag fallback.

## Round 2.5: Invariant probe
File: `invariant-probe.md`, 26 findings, 8 ADDRESSED, 18 UNADDRESSED (HIGH 0, MEDIUM 10, LOW 8). Gate result: no HIGH UNADDRESSED, so convergence is not blocked. The MEDIUM items are listed in the merge log with the action taken for each.

## Scoring Matrix

| Diff point | Winner | Confidence | Evidence summary |
|---|---|---|---|
| S-001 edit-list grain | Per-file rows (V2 and V3) | 70% | Two of three advocates prefer per-file rows; A1 agreed the stakes are low |
| S-002 line stability of SKILL.md | No rule; cite by phrase (V2, V3) | 90% | Unanimous; the only cite of "line 74" is prose on piece 3's page, which it rewrites; no test pins a line number |
| C-001 workstream C | Keep unchanged (V2, V3) | 90% | Unanimous after A1 conceded S8; `record.sh` unbuilt, IronClaude-only fact in a generic skill, `additive-diff.md:42` already allows carry-forward |
| C-002 untagged version | Delete the route (V2) | 85% | A1 and A3 conceded in Round 2; SKILL:91 anchors every read to a tag; PR 1258 improvised; tagged-only matches piece 3's Q1 |
| C-003 exact tag mechanics | Read-only `ls-remote` plus local list, exact by name (V3 idea, A1 mechanism) | 88% | Fixes A-003 without a Wave 0 write; SKILL:91 fetches in Wave 1 |
| C-004 baseline | Highest `tag` strictly below `<version>` among manifests that name a tag, else ground-up; edit SKILL:76, :95, :99 and additive-diff:14; leave additive-diff:13 and the field names | 88% | Unanimous after the PR 1258 fact; over-scoping is safe, under-scoping is not (SKILL:101) |
| C-005 SKILL:74 wording | No edit | 85% | "tree" appears at :59, :74, :91 (pinned) and :304; editing one contradicts the rest |
| C-006 report-header sha | Skip | 85% | No piece asks for it; the tag peels to the merge commit |
| C-007 schema bump | No bump | 90% | Nothing reads the field |
| C-008 retire D and E | Delete outright | 90% | Fifteen live "five workstreams" lines make a retirement note a trap |
| C-009 tests | Five tests plus the probe's amendments | 80% | Sweep must be case-sensitive; scope and named exceptions fixed by the probe |
| C-010 asks of piece 3 | Drop "human-run test guides" and the "line 74" cite; re-copy the plugin file; land after pieces 2 and 3 | 85% | Unanimous |
| A-001 | QUALIFY: precondition with trigger | 80% | Holds today (`git ls-remote --symref origin HEAD` prints the daily branch) |
| A-002 | QUALIFY: owner question | 85% | Generic skill loses guide generation |
| A-003 | REJECT: fix the hole | 95% | `grep -n fetch SKILL.md` has one hit, line 91 |
| A-004 | QUALIFY: run named tests | 80% | Row 353 must keep the six S13 phrases (probe INV-019) |

## Convergence Assessment
- Points resolved: 16 of 16
- Alignment: 100% (Round 1: 94%)
- Threshold: 75%
- Taxonomy coverage: L1 (S-001, C-008), L2 (S-002, C-001, C-002, C-004, C-006, C-007, C-009, C-010, A-002), L3 (C-003, C-005, A-001, A-003, A-004) all addressed
- Invariant gate: HIGH UNADDRESSED = 0
- Status: CONVERGED
- Caution on the 100%: agreement rose because two advocates conceded on cited evidence (SKILL:91 needs a tag; the PR 1258 manifest has no tag), not by default. Five owner questions remain genuinely open (section 10 of the merged spec); they are decisions that belong to the owner, not diff points the advocates failed to settle.
- Unresolved points: none
