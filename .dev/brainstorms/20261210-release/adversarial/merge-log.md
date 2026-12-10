# Merge log: `/sc:release` requirements (base Variant 2, sonnet:refactorer)

## Metadata

- Base: Variant 2 (sonnet:refactorer), `adversarial/variant-2-sonnet-refactorer.md` (405 lines, 13 H2 sections numbered 0 to 12). Model labels are labels only; no agent had a model set.
- Plan: `adversarial/refactor-plan.md` (38 changes, a Shared terms table, a rejected-alternatives list), auto-approved 2026-12-10, no overrides.
- Executor: merge-executor (team member of the adversarial debate pipeline).
- Output: `adversarial/merged-output.md` (507 lines, 13 H2 sections, same outline as the base; target was 450 to 560, hard maximum 620).
- Changes planned: 38. Applied: 35. Partial: 3 (#15, #27, #29; one detail each kept as the base had it because the plan detail did not match the file on disk). Skipped: 0.
- Status: COMPLETE with 3 notes for the orchestrator (see "Notes for the orchestrator" under Summary).
- Timestamp: 2026-12-10.

## Changes Applied

Format per change: status, before, after, provenance tag used, validation note. "R-ids" are in `merged-output.md`.

### A. Shape of the design

| # | Status | Before (base) | After (merged) | Provenance tag | Validation |
|---|---|---|---|---|---|
| 1 | APPLIED | "no write script"; one read-only `verify.sh` | one `release.sh`, read-only `state`/`before`/`merged`/`tagged`/`back` plus two writers `merge` and `tag`; plain statement that a raw typed banned command is not stopped (section 0, R-2.9, R-2.10, R-3.2, R-10.2) | Base (original, modified), Change #1 | `release.sh` appears, `verify.sh` does not (grep: no hit) |
| 2 | APPLIED | writer took "PR number, digits only" | writers take only `<version>` and `--record <issue>`; R-1.8 defines `find_pr` | Debate round 2.5 / probe INV-006, Change #2 | no writer takes a PR number (grep: only negatives) |
| 3 | APPLIED | R-2.7 "`^1` equals the recorded RELEASE tip" | R-2.7 defines SHAPE once and names its four places; pre-merge tip printed as `last_good_pin`, no check uses it | Debate round 2.5 / probe INV-001, 003, 018, Change #3 | "recorded RELEASE tip" only in section 12 |
| 4 | APPLIED | all lines typed from the page | R-2.11 lists what stays typed and why the release PR is not opened with `/sc:pr-submit` | Base (modified), Change #4 | page-test pin named (R-2.11, R-9.2) |
| 5 | APPLIED | R-1.4 and Step 4 merge line from a PR head | R-2.9 `merge` in order (GO line, fetch, `find_pr`, tip equality, fresh RELEASE ancestor, allowlists, pinned merge, SHAPE, `already_final`); window "seconds, not zero" stated | Variant 3 R-1.2/R-1.3 with INV-019, 005, 007, Change #5 | every `gh pr merge` command line carries `--merge --match-head-commit` |
| 6 | APPLIED | tag line `create && push` | R-2.10 `tag` in order: GO, remote-only read, two-way merge-commit find, SHAPE, local tag handling, create, compare, push | Variant 3 R-6.3 with INV-018, 021, 003, Change #6 | order create, compare, push in all 4 places it appears |

### B. Record, go, stops, state

| # | Status | Before | After | Provenance tag | Validation |
|---|---|---|---|---|---|
| 7 | APPLIED | six keys incl. `decided_by`, `decided_at`; fenced block in issue body | one comment, marker line, five keys (`version`, `commit`, `decision`, `fixes`, `results`); newest by `createdAt`; `--record` must be an issue (R-1.2, R-1.3); the field-count flag from the plan is carried | Base (modified), Change #7 | `decided_by`/`decided_at` absent as keys (grep) |
| 8 | APPLIED | go only in chat | R-4.7 GO line `GO <40-hex commit> merge,tag,release,merge-back`, newest `createdAt`, signed-in account, evidence not authority; `--go <sha>` and author allowlist not adopted | Debate round 2.5 / probe INV-002, 005, Change #8 | see note 3 (the account lookup is the one `gh` call without `--repo`) |
| 9 | APPLIED | R-2.4 C9 printed squash/rebase "not judged" | allowlists: `squash`, `rebase`, `auto` equal `false`, `merge` equals `true`; `reviewDecision` equals `APPROVED`; `mergeStateStatus` equals `CLEAN`; null stops (R-2.4, R-2.9) | probe INV-007, Change #9 | no denylist wording left |
| 10 | APPLIED | G2 via `gh pr checks --watch` exit | `CHECKS` needs `Test Summary` listed for the exact head with bucket `pass`; `skipping`, `cancelled`, `fail`, `pending` not a pass; constant plus a one-line test (R-2.9, R-3.7, G2 row) | probe INV-008, Change #10 | `name: Test Summary` confirmed at `test.yml:192` by grep |
| 11 | APPLIED | 14 `E-` codes | the 14 codes of the plan, one failing case each, table in R-4.1 | Base (modified), Change #11 | 14 table rows, each code once (script count) |
| 12 | APPLIED | five states | seven `state` words, first call of every run (R-4.6) | probe INV-004, Change #12 | "five states" absent |
| 13 | APPLIED | go asked after CI and approval | R-4.3 go prompt contents and fixed sentence; bare "yes" does not count; tip change voids the go; one go | Base (modified), V1 R-4.5, Change #13 | "one go"; no "Go A"/"Go B" |
| 14 | APPLIED | `E-REVIEW` stop only | R-4.5 adds the owner's way out (approval, or hand merge with the pinned line and a comment; `state` accepts it only if SHAPE passes); skill never types the bypass; Q2 asked | Base (modified), Change #14 | stub test named |

### C. Gates, prep, checks

| # | Status | Before | After | Provenance tag | Validation |
|---|---|---|---|---|---|
| 15 | PARTIAL | verdict table with C-numbers | section 2.3 table with evidence and catch history; G2 before the merge plus SHAPE; G3 and G4 in `PREP`; G5 and G7 result lines shown; G6 dropped; G9 information line; G5 and G7 not made non-waivable. Detail not applied as written: the plan says "G1 stays (version check)", but the page, V1 and V2 all define G1 as the fork target (`release-procedure.md:125`), so G1 stays as `ORIGIN`; the version check is G3 (in `PREP`) | Variant 1 section 2.4, Change #15 | G1 to G9 each have one row |
| 16 | APPLIED | R-2.1 to R-2.3 | kept; promoted commit is the prep PR's merge commit; R-2.2 adds the changelog exception (`[X.Y.Z]` not `[Unreleased]`) and the expected `CHANGELOG.md` merge-back conflict | Base (modified), probe INV-015, Change #16 | R-2.2 check names a grep |
| 17 | APPLIED | C7 retire leg | `PREP` leg: `SOURCE_TAGS` read by `git show`, newest `v*` tag from `git ls-remote --refs --tags origin 'v*'` with `sort -V`, argument `X.Y.Z` and above it, empty list is a stop; equality test skipped where tags are absent (inferred); `fetch-tags` try in PR C; no generator run | probe INV-011, 024, Change #17 | Q4 and Q10 carry it |
| 18 | APPLIED | notes line read from the working tree | R-2.12 two fenced lines (`git show ... > <notes-file>`, then `gh release create ... --verify-tag ... --notes-file`) | probe INV-022, Change #18 | `test_verify_tag_on_the_release_line` still finds a fenced line starting `gh release create` |
| 19 | APPLIED | R-4.6 only | R-4.8 long waits: typed read-only `--watch` in the background, `merge` reads checks itself, `REVIEW` ends the run, no poll loop | R2-A3 section 5, Change #19 | present |

### D. Never-do list and enforcement

| # | Status | Before | After | Provenance tag | Validation |
|---|---|---|---|---|---|
| 20 | APPLIED | M-SERVER `allowed_merge_methods` as main control; no code scan | list unchanged; stack strongest first: repository settings off (owner, read as allowlists), two writers, SHAPE and peel, two text scans (page fenced scan plus raw-line scan of `release.sh` with the extended tuple), no hook now with a named trigger; the `apply_org_rulesets.py:123-130` correction; admin bypass UNVERIFIED until the scratch attempt (R-3.1 to R-3.6) | Base (modified), Change #20 | banned flags appear only in the never-do text (section 3), in "never uses" sentences, and in the left-out and open-question text |
| 21 | APPLIED | R-3.4 | kept (R-3.4); ask form `DECISION NEEDED:` in R-4.4 | Base (original) | present |

### E. Merge-back, evidence, rollback, Coder

| # | Status | Before | After | Provenance tag | Validation |
|---|---|---|---|---|---|
| 22 | APPLIED | "changed files equal the fixes list" via `gh pr view --json files` | R-2.6 subset rule; local `git diff --name-only origin/<DAILY>...origin/<RELEASE>`; fixes read with `git diff --name-only --no-renames <sha>^1 <sha>`; zero files when `none`; `DONE` skip | Variant 3 R-2.5 with INV-009, 012, Change #22 | numbers (137 of 100, 3 versus 214) carried with source |
| 23 | APPLIED | evidence as a comment on the release PR | R-5.1 to R-5.4: `CHECK ... key=value` lines under one template, printed to chat first, best-effort comment on the record issue, tag message ends with the record issue; contents list includes `last_good_pin` | S-004 (V3, V1), probe INV-017, Change #23 | the template key set differs from the base (no decided-by keys) |
| 24 | APPLIED | R-6.2 revert for wrong shape | R-6.2 fix forward by default with the sequence and the `NOT_ANCESTOR` consequence; revert only the owner's separate decision with two warnings; one-parent squash exception kept; R-6.1, R-6.3 to R-6.5 kept | Variant 3 P1 to P4, V1 R-6.3, Change #24 | R-6 intro and Q1 agree that untagged is normal |
| 25 | APPLIED | fixed sentence with a condition; four-part table | R-7.1 fixed line with two values plus `last_good_pin`; R-7.2 drops the four-part rule, keeps the dependency note, lists the owner's monitor-text edit | R2-A3 C-012, V1 U-007, Change #25 | no Coder repo call in the document |

### F. Rehearsal, docs, tests, registration, sizes

| # | Status | Before | After | Provenance tag | Validation |
|---|---|---|---|---|---|
| 26 | APPLIED | six cycles | R-8.1 `--check` real read half, no write dry run; R-8.2 name-swapped copy with the third branch, stub record with GO line, seeded fix; R-8.3 stub layer plus seven live cycles; known 826 findings reused. Cycle 4 is worded "`NOT_ANCESTOR` or, inside the window, `MERGE_SHAPE`" (the plan says `MERGE_SHAPE`; the wider wording matches R-2.9) | Variant 3 R-8.3, debate C-013, Change #26 | seven cycles listed |
| 27 | PARTIAL | R-9.1 to R-9.4 | page keeps nine H2 headings and eight anchors; PR A lists the test rows (`:20,21,22,30-31,35,40,41,44,129`); role words; notes lines; new page test. Detail not applied as written: the plan cites `post-release.md:13`, but a grep on disk finds the "release gate tags the version" text at `post-release.md:3,15` and SKILL line 41 (as the base had it), so those lines are kept | probe INV-022, Change #27 | line numbers re-opened by grep |
| 28 | APPLIED | R-3.6 test list | R-3.6 and R-3.7: raw-line scan, page-equals-script substring check, `Test Summary` exists, 14 codes in script and stub tests, GO stub test, no write verb in SKILL.md and command, command at most 100 lines | Base (modified), Change #28 | present |
| 29 | PARTIAL | R-9.5 list | list kept and extended (user guide, developer-guide mirror, `CHANGELOG.md`, routing tables, worker contract); plugin mirror optional and not built. Detail not applied as written: the plan puts `test_how_we_work_routing_table.py` and `test_routing_refresh.py` under `tests/skills/`; a glob on disk finds them at `tests/core/` and `tests/recommend/` (the base's paths), so the base paths are kept | Base (original, modified), Change #29 | paths opened by glob |
| 30 | APPLIED | "about two rows" | R-9.6 real cost: one row per distinct matching line, prose included; stale row fails; closeout 15 rows; expect 10 to 25 rows for PR B (UNVERIFIED) | probe INV-022, Change #30 | present |
| 31 | APPLIED | sizes, "two PRs" | R-9.7 sizes (SKILL.md at most 120, command at most 100, `release.sh` about 300 to 380, two templates); R-9.8 three PRs, PR C before the first real run | Base (modified), Change #31 | "two PRs" absent |
| 32 | APPLIED | `verify.sh`, two templates incl. `pr-body.md`, command | R-10.2: command, `SKILL.md`, `release.sh`, `go-prompt.md`, `result.md`; no refs folder, second script, facts file or banned-options file; R-10.4 models and what is not copied | Base (modified), Change #32 | skill folder at most 4 files |

### G. Edge cases, handoffs, open questions, left out

| # | Status | Before | After | Provenance tag | Validation |
|---|---|---|---|---|---|
| 33 | APPLIED | none | section 4.1: 15 rows with a "Covered by" column plus three honest gaps | Variant 3 U-016, R2-A3 section 6, Change #33 | no new H2 |
| 34 | APPLIED | "asks" paragraph | section 11.1 handoff table (brief 1, 2, 4, DAILY, owner and Coder) | Variant 3 U-020, Change #34 | no new H2 |
| 35 | APPLIED | Q1 to Q11 | Q1 to Q11 rewritten: the seven plan questions first (Q1 to Q7), then Q8 prep commit, Q9 public scratch repo, Q10 retire leg, Q11 PR order; each has a Rec and one line per answer; dropped as settled: record location, one go or two, plugin mirror, `allowed_merge_methods` key | Base (modified), Change #35 | Q1 to Q11 all defined and referenced |
| 36 | APPLIED | section 12 | merged list of about 28 bullets from the three variants and the plan's rejected list, each with a reason and a "back if" trigger where one exists | Base (modified), Change #36 | section exists |
| 37 | APPLIED | three internal slips | "two PRs" becomes three; R-1.6 scan wording; R-1.4 PR head must equal the record commit before the merge (inside `merge`); section 6 and Q1 agree on untagged | Base (modified), Change #37 | greps (c) |
| 38 | APPLIED | none | "How to read this" paragraph, header comments, per-section and per-block provenance tags (30), "The nine answers in one screen" table, Shared terms table | Base (modified), Change #38 | answers table has 9 rows |

## Post-Merge Validation

Method: read-only greps and counts on `merged-output.md` in a private temporary script (run three times, results below are from the last run, after all edits). Result: clean, with the residue listed at the end.

### a. Structure

- 13 H2 headings, numbered 0 to 12, same titles as the base. H1 once, then H2; H3 only under an H2 (0: Shared terms, nine answers; 2: 2.1 to 2.4; 4: 4.1; 9: 9.1 to 9.3; 11: 11.1); no H4; no orphan H3; no gap in levels.
- Leftover stub placeholders: 0. File length 507 lines (target 450 to 560; hard maximum 620; base 405).
- Result: PASS.

### b. References

- `R-n.n` references: 218 occurrences, 64 distinct, 64 definitions, 0 broken, 0 duplicated definitions, every definition referenced at least once.
- `Q` references: Q1 to Q11 all defined (section 11) and referenced; 0 broken.
- "section n" references (internal ones: 2.3, 2.4, 3, 5, 6, 7, 9.2, 10, 11, 11.1, 12): all resolve to a heading. References to other documents ("history section 2", "enrichment section 5", "brief 3 section 2 item 5") are labelled as external.
- Every `R-n.n` bullet carries a `Check:` (52 on the first line, the other 12 multi-line bullets carry it on a later line of the same bullet).
- A second pass over `gh` lines: every `gh` command line in the fenced block and inline carries `--repo IronbellyOrg/IronClaude` (or `gh api repos/IronbellyOrg/IronClaude`), with one flagged exception (note 3).
- Result: PASS (218 total, 218 resolved, 0 broken).

### c. Contradiction re-scan (each grep printed what was expected)

| Grep | Expected | Found |
|---|---|---|
| `two PRs` | none | none (R-9.8 now says "two-PR plan is replaced: it is three") |
| `recorded RELEASE tip` as a check | only in the left-out list | one hit, section 12 |
| `five states`, `about five` | none | none |
| a writer taking a PR number | none | only negatives ("no PR number", `find_pr`) and the R-4.5 stop message text |
| `decided_by`, `decided_at` | none as keys | none; `scorecard` appears only in section 12 (left-out); `promoted_from` appears only in section 12 |
| 14 stop codes | 14 listed, each once in the failing-case table | R-4.1 sentence lists 14; the table has 14 rows; each code occurs once as a table row (script count 1 each) |
| tag order | create, compare, push everywhere | 4 places (R-2.10, R-2.11, section 3 table, edge row 10), all "create, compare, push" |
| `one go` | no `Go A` or `Go B` | none; "two goes" and "second go" appear only in R-4.3 (as the reason) and section 12 |
| every `gh pr merge` command | carries `--merge --match-head-commit` | 4 command lines, all pinned; prose mentions of the merge call were reworded so no bare `gh pr merge` remains outside a command |
| `--admin`, `--squash`, `--rebase`, `--auto`, `--delete-branch` as a command | only in the never-do list or the rejected list | never used as a command; named in R-3.1, the section 3 table, R-4.5 and R-6.1 ("never"), edge row 11 ("never pass"), R-9.2 (the page's owner-only `--admin` prose line), Q2 (the answers about it) |
| em dash or en dash | none | 0 in `merged-output.md` (and see the merge-log check below) |
| stale terms (`verify.sh`, `E-` codes, `C1` to `C9`, `MB_OPEN`, `NO_CHECKS`) | none | none (the only regex hits were `RELEASE-CANDIDATE-RECORD` and `HOW-WE-WORK`) |

Result: PASS.

### d. Coverage

- The nine items of brief section 2: section 1 (refusal, R-1.1 to R-1.8), 2 (steps, G1 to G9, prep), 3 (never-do), 4 (stops, who decides), 5 (evidence), 6 (rollback), 7 (Coder), 8 (rehearsal, dry-run), 9 (docs and tests); each section has `Check:` lines.
- "Deliberately left out" list: section 12, 28 bullets.
- Registration list: R-9.5 (8 items).
- Open questions: Q1 to Q11, each with a Rec and one line per answer.
- Handoff table: section 11.1.
- Result: PASS.

### e. The four HIGH probe findings and where each is met

| Probe finding | Requirement(s) in `merged-output.md` |
|---|---|
| INV-001 (pre-merge RELEASE tip lives in one process) | R-2.7 (SHAPE, stateless, no stored tip; run in `merge`, on `already_final`, in `merged`, in `tag`, in `state`); R-2.9 step 6; the tip is printed only as `last_good_pin` (R-5.1, R-7.1) |
| INV-005 (record can change after the go) | R-4.7 (GO line, newest `createdAt`, must name the record commit and include the verb, stop `NO_GO`); R-2.9 step 1; R-1.2 (newest record by `createdAt`); R-1.4 (three equal values before the merge) |
| INV-018 (`tag` trusts a derived sha) | R-2.10 steps 3 and 4 (first-parent walk plus `mergeCommit.oid` must agree, then SHAPE before `git tag`, never skipped on a resume); R-2.7; stop `MERGE_SHAPE` in R-4.1 |
| INV-019 (RELEASE moves before the merge) | R-2.9 step 3 (fresh RELEASE tip must be an ancestor, immediately before the merge, window stated as seconds and not zero); R-1.5; R-4.1 `NOT_ANCESTOR`; edge row 2 |

Result: PASS (4 of 4 mapped).

### Residue

- No residue from the greps. Three plan details could not be applied as written; they are listed as notes for the orchestrator under Summary.

## Summary

- Planned: 38. Applied: 35. Partial: 3 (#15, #27, #29). Skipped: 0.
- Output size: 507 lines against a base of 405 (target 450 to 560). Growth came from the stop-code table (14 rows), the edge-case table (15 rows), the handoff table, the seven cycles and the two writers' ordered steps; the base's section 3 table, the four-part bump table, the old six-cycle table and the old Q list were replaced, not kept beside the new text.
- Unverified marks carried over from the sources: second approver account, which accounts post records, admin bypass of a settings restriction, `apply_org_rulesets.py` pointing at this repository, `release.sh` size and the 10 to 25 audit rows, whether a public free repository accepts rulesets, the second `gh pr create` or `gh release create` rerun behaviour, post-release's substring fallback, line numbers for `docs/user-guide/commands.md` and `CHANGELOG.md`, and how brief 1 delivers names to scripts.

### Notes for the orchestrator (plan details that did not match the file on disk or were silent)

1. G1 (plan Change 15). The plan says "G1 stays (version check)". On the page (`docs/developer-guide/release-procedure.md:125`) and in V1 and V2, G1 is the fork-target check and G3 is the version check. The merge keeps G1 as the fork target (stop `ORIGIN`) and keeps the version check in `PREP` (G3). If the plan meant otherwise, section 2.3 and R-2.4 need one row changed.
2. Test file paths and line numbers (plan Changes 27 and 29). The plan lists the routing tests under `tests/skills/` and the "release gate tags the version" text at `post-release.md:13`. A glob finds `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py`, and a grep finds the text at `post-release.md:3,15` and in SKILL.md line 41. The merge kept the base's paths and lines.
3. The signed-in account lookup (plan Change 8, "by the signed-in account"). The way to read that account is `gh api user --jq .login`, a `gh` call that names no repository. That conflicts with the rule that every `gh` line names the fork. The merge states the exception in R-4.7 (the extended fork-flag scan must allow that one call by name) and says the debate did not discuss it; the owner or the orchestrator should decide whether to accept it.

Minor wording choices where the plan was silent: the tag message ends with `(record issue #<n>)` (the base had `(release PR #<n>)`, which no longer fits because the evidence moved to the record issue); check names in `CHECK <name>` lines are the stop codes in lower case, replacing the base's C1 to C9 labels (which V1's scoring had flagged as reused).

## Fix cycle 1

Finding B-1 of `qa-review.md` (blocking): R-4.6 promised a resume from all seven `state` words, but `before` ran its legs in every state, so after `tag` pushed `vX.Y.Z` the `PREP` newest-tag legs failed by construction, and after the merge the PR-bound legs read a merged PR. Only B-1 was fixed; the 14 stop codes, the 7 state words and everything else are unchanged.

What changed in `merged-output.md` (line numbers after the fix; file is now 524 lines, was 507):

- R-4.6 (line 231, table at lines 233 to 246, closing paragraph at 248): the sentence "`NOT_ANCESTOR` and `TAG_EXISTS` apply only in `NO_PR`" is removed; a table "which `before` legs run in which state" is added (12 legs by 7 states, run or skip), with the reason for each group. The Check now says that for each of the seven words a stub test runs wave 1 (`state` then `before`) and expects no stop.
- R-1.5 (line 81): "skipped once `state` is past `NO_PR`" replaced by a reference to the R-4.6 table; its stub test uses `state` `MERGED`.
- R-2.4 (line 113, `tag_exists`; line 114, `prep`): "checked only while `state` is `NO_PR`" replaced by a reference to the table; one sentence added that the two newest-tag legs run only while no tag `vX.Y.Z` exists.
- R-4.1 table (line 214 `NOT_ANCESTOR`, line 215 `TAG_EXISTS`): the two sentences that became false now point to the table.
- Section 8 cycle 7 (line 342): says wave 1 must pass in each of the seven states and that no false stop is expected.

Where the logic differs from the lead's instruction, and why: `SETTINGS` runs in `NO_PR` as well as `PR_OPEN` (the lead's logic said `PR_OPEN` only). The document's own steps need it: `--check` runs `state` then `before` before any PR exists, and R-9.8 and R-4.1 say `--check` shows the `SETTINGS` stop. `TAG_EXISTS`, `TIP_MOVED`, `NOT_ANCESTOR` run in `NO_PR` and `PR_OPEN`, as instructed. The `NO_GO` row says the GO line is read and shown, and the stop is raised by the writer that needs the verb, because the go is asked after the PR is open and a missing line at `PR_OPEN` must mean "ask", not a stop.

Grep results after the fix: 13 H2, 11 H3, 0 H4; placeholder count 0; em or en dash 0 in both files; "skipped once" 0; "past `NO_PR`" 0; `R-n.n` 64 defined, 226 references, 0 broken; Q references 0 broken; each of the 14 stop codes occurs exactly once as a table row (14 rows); the state table has all 7 words in its header and 12 leg rows.

<!-- END -->
