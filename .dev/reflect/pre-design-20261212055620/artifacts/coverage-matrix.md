# Coverage matrix (UC-1, two-pass extraction, Step 1B.0)

Spec: `.dev/tasks/to-do/TASK-WF-design-20261212-054814/source.md` (310 lines). Tasklist: `TASK-WF-design-20261212-054814.md` (15 tasks, 5 phases).

## Pass 1 (parsed, ID_REGEX)

25 distinct IDs, all of the form `R-<n>` (R-1 to R-10, R-12 to R-17, R-23 to R-28, R-32 to R-34). Every one is a citation of a requirement of the earlier brainstorm (`merged-requirements.md`, "MR"), written in section 13 "Changes from the merged requirements" and in prose. None is a requirement defined by this design. The tasklist carries no `R-<n>` token, so all 25 are `match_method: none`.

- parsed_total: 25, parsed_matched: 0, `coverage_pct`: 0.0000
- `unmapped_requirements`: R-1 R-2 R-3 R-4 R-5 R-6 R-7 R-8 R-9 R-10 R-12 R-13 R-14 R-15 R-16 R-17 R-23 R-24 R-25 R-26 R-27 R-28 R-32 R-33 R-34

## Pass 2 (inferred, quote-pinned, containment >= 0.6, script `/tmp/prep-containment.py`)

21 valid rows (INF-021, a quote of the release-tag paragraph, was dropped because that paragraph is the span of parsed R-10). Each quote was checked as a verbatim substring of its cited line before matching.

| id | source.md line | best task | ratio | result |
|---|---|---|---|---|
| INF-001 | 47 | Task 7 | 0.889 | containment |
| INF-002 | 48 | Task 6 | 0.800 | containment |
| INF-003 | 49 | Task 6 | 1.000 | containment |
| INF-004 | 50 | Task 1 | 0.833 | containment |
| INF-005 | 165 | Task 9 | 0.962 | containment |
| INF-006 | 185 | Task 6 | 1.000 | containment |
| INF-007 | 167 | Task 10 | 0.750 | containment |
| INF-008 | 168 | Task 10 | 0.900 | containment |
| INF-009 | 169 | Task 10 | 1.000 | containment |
| INF-010 | 170 | Task 12 | 0.667 | containment |
| INF-011 | 171 | Task 5 | 0.500 | none (quote is the 4 words "byte copy of item 10"; Task 12 holds the byte copy in plain reading) |
| INF-012 | 172 | Task 12 | 0.700 | containment |
| INF-013 | 173 | Task 12 | 0.818 | containment |
| INF-014 | 174 | Task 13 | 0.842 | containment |
| INF-015 | 175 | Task 13 | 0.857 | containment |
| INF-016 | 176 | Task 14 | 0.909 | containment |
| INF-017 | 99 | Task 2 | 1.000 | containment |
| INF-018 | 91 | Task 3 | 1.000 | containment |
| INF-019 | 97 | Task 1 | 1.000 | containment |
| INF-020 | 67 | Task 6 | 1.000 | containment |
| INF-022 | 309 | Task 15 | 0.800 | containment |

- inferred_total: 21, inferred_matched: 20
- union: total 46, matched 20, `coverage_pct_union`: 0.4348, `unmapped_requirements_union`: the 25 parsed IDs plus INF-011
- `coverage_degraded`: not set (inferred_count 21 is below parsed_count 25)
- `S_dev_density` = 26 / 46 = 0.5652
- `implementation_coverage_pct`: null (no Interface, Protocol or abstract class in scope)

## Reading of the numbers

The 25 parsed rows measure how many brainstorm requirement IDs the plan repeats, which is not a design requirement. By content, 20 of 21 inferred rows (95 percent) map to a task, and the one that did not (INF-011) is covered by Task 12's byte-copy instruction. The mechanical result still routes to Tier 2 (rule 5, `S_dev_density` above 0.20).

## Verbatim quotes of the inferred rows (each is a substring of its cited source.md line; checked by script)

- INF-001 (source.md:47): Thin command: usage, two arguments, STOP rules, Will and Will Not, blocking `## Activation`
- INF-002 (source.md:48): Waves 0 to 4, call rules, return, errors, Will Do and Will Not Do
- INF-003 (source.md:49): Read-only checks: `propose` and `check` (section 4)
- INF-004 (source.md:50): One test per refusal token and per `check` leg, stub git and stub `gh`, a Python 3.10 import test
- INF-005 (source.md:165): the closeout command pins that apply (frontmatter, argument hint, options, 70-line cap, STOP rules before Activation, Activation sentences, no Unattended heading, "never a worker", no `src/superclaude/` path, Will bullets equal the skill's)
- INF-006 (source.md:185): at most 80 lines; the folder holds exactly one file
- INF-007 (source.md:167): add `/sc:release-prep` to the never-as-worker sentence; RT and RL add their commands to the same sentence
- INF-008 (source.md:168): the `NEVER_AS_WORKER` tuple (lines 979 to 991), the pinned sentence in `RULE_PHRASES["never-as-worker"]`
- INF-009 (source.md:169): the mirror of the never-as-worker list
- INF-010 (source.md:170): one row in the "Other commands" table (lines 288 to 311; closeout's row is at line 297), saying it is not `/sc:release-split` and naming its place in the order
- INF-011 (source.md:171): byte copy of item 10
- INF-012 (source.md:172): `_OTHER_COMMANDS` (line 27 to 38) must equal the token set of the Other-commands table
- INF-013 (source.md:173): `_POST_REFRESH_ADDITIONS` (line 37): without `release-prep` the test at lines 631 to 662 fails
- INF-014 (source.md:174): line 11 hand count ("ships 38 commands", no test pins it), an index row beside closeout's (line 107) and a section in the pattern of lines 391 to 431
- INF-015 (source.md:175): a short table after closeout's (line 250): `[X.Y.Z]` and `--pr`
- INF-016 (source.md:176): "### New command: `/sc:release-prep` and the `sc-release-prep-protocol` skill (issue <N>)" in the style of line 136
- INF-017 (source.md:99): `no_role`, `origin`, `bad_version`, `not_above`, `tag_exists`, `tag_list_failed`, `open_prep_pr`, `gh_failed`, `role_branch`, `not_merged_back`, `release_pending`, `dirty`, `not_from_development`, `no_entries`
- INF-018 (source.md:91): eight named legs, each `CHECK <leg> pass|fail`
- INF-019 (source.md:97): `RELEASE_PREP <WORD> [version=X.Y.Z] [base=<branch>] [pr=<n>] [commit=<40hex>] [token=<t>|leg=<l>] next: <exact text>`
- INF-020 (source.md:67): on `CHECK_FAILED <leg>` repair that leg and run `check` again, at most 2 repairs, then STOP `E-CHECK` naming the leg
- INF-022 (source.md:309): Whether RT's `templates/result.md` has a `next:` key. How many write-verb rows SKILL.md needs (about 2).
