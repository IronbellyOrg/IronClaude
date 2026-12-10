# Qualitative scoring, pass 2 (reverse order: V3, V2, V1)

Evaluator: independent, pass 2 of the qualitative layer (50% weight). Order of evaluation: V3 (variant-3-haiku-qa), V2 (variant-2-sonnet-refactorer), V1 (variant-1-opus-architect). Rubric: 30 binary criteria, Claim-Evidence-Verdict. Source standard: seed-brief.md, brief 03 section 2 (nine items), shared context section 3.

Line references are to the variant files as read in this pass.

## Completeness (C1 to C5)

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| C1 all explicit requirements | V3 | Sections 1 to 9 map one to one to the nine brief items: "1. Refusal rule and the exact-commit check", "Verdicts on G1 to G9", "N-1 to N-10" never-do table, "4. Stops, who decides", "5. The evidence record", "6. Abort and rollback" (P0 to P3), "7. Coder" with the four-part bump verdict, "8. Rehearsal and dry run", "9. Docs, tests, registration and sizes". Version choice is carried by the page: "Step 1: Choose the version | unchanged rule, plus: the version is fixed before the promotion" (9a table). | MET |
| C1 | V2 | Sections 1 to 9 follow the nine items; version choice: "Step 1 Choose the version ... checks it is higher than the newest v* tag and not yet a tag (C5)" (2.2 table); release-prep in 2.1 (two version places, third cut with a stated reason); G1 to G9 verdicts in 2.3; Coder in 7; rehearsal and `--check` in 8; page and test edits in 9. | MET |
| C1 | V1 | Sections 1 to 9 follow the nine items; version choice: `verify.sh check-version X.Y.Z` in R-2.5; release-prep via `prep` mode (R-2.4, R-2.5); G1 to G9 table in 2.4; never-do table in 3.2; Coder in 7; rehearsal and `--dry-run` in 8; docs and tests in 9. | MET |
| C2 edge cases and failure scenarios | V3 | "Edge cases the written procedure misses" table of 15 rows (wrong-head merge, RELEASE moves, tag substring `v1.4.1` vs `v1.4.10`, `no checks reported`, tag pushed in one line); start-time refusals in R-1.7. | MET |
| C2 | V2 | R-4.1 lists 14 `E-` stop codes; R-4.5 "A missing approval is a stop, not a loop"; R-4.6 resume states; R-8.3 six seeded-failure cycles. | MET |
| C2 | V1 | R-4.2 stop table (about 25 codes); R-6.1 seven resume phases; R-2.9 `E-MERGEBACK-CONTENT` and `E-MERGEBACK-CONFLICT`; R-8.4 cases C2 to C11 each with an expected stop. | MET |
| C3 dependencies and prerequisites | V3 | "Cross-brief handoffs this spec depends on ... H1 ... H5" (record form, scorecard non-waivable checks, post-release exact tag match, `test.yml` and STAGING ruleset, identity file format); 9c registration list; scratch repo prerequisites in item 8. | MET |
| C3 | V2 | "Asks to the other briefs" paragraph (Brief 1, 2, 4 asks); R-9.9 "Dependencies the skill cannot fix"; R-9.5 registration list; R-9.8 order of work. | MET |
| C3 | V1 | HANDOFF markers in R-1.2, R-2.11, R-3.2; R-9.7 registration list; R-8.3 scratch prerequisites; Q-10 "Order of work". | MET |
| C4 success or completion criteria | V3 | R-5.2 "`status: complete` means all keys pass"; R-5.1 a key is PASS only when the script read the value back; R-8.1 each rehearsal cycle ends with a posted block and `release.sh check` passing. | MET |
| C4 | V2 | R-5.1 block with `status: complete \| partial \| stopped \| checked`; R-8.3 "Proves" column per cycle; R-2.8 tag proof pass rule. | MET |
| C4 | V1 | R-5.4 first line "Release vX.Y.Z complete: tag on <sha>, merge-back merged"; R-6.1 `done` phase (RELEASE tip ancestor of DAILY); R-8.4 C1 "evidence `complete`". | MET |
| C5 explicit out of scope | V3 | "## Deliberately left out" (line 376): write-step dry run, second script, re-running G5 to G8, post-merge G2 wait, hook, Coder calls, auto revert, lock, calendar, plugin mirror. | MET |
| C5 | V2 | "## 12. Deliberately left out" (line 387): script that does the writes, hook, `--dry-run`, post-merge CI wait, revert helper, plugin mirror, each with what would bring it back. | MET |
| C5 | V1 | "## 12. Deliberately left out" (line 403): calendar and approvals workflow, G5 to G8, post-merge wait, state file, hook, Coder access, extra flags, release-type framework. | MET |

## Correctness (K1 to K5)

Spot checks made against the repo in this worktree (read only): `tests/docs/test_release_procedure.py` lines 19-50 and 189-210, `package.json:3`, `.claude-plugin/plugin.json:3`, `pyproject.toml:7`, `src/superclaude/__init__.py:8`, `install_retired_data.py:11`, `.github/workflows/test.yml:5,7`, `.github/rulesets/*.json`, `test_worker_contract.py:978,2822`, `src/superclaude/cli/main.py:19`, `scripts/gen_retired_install_data.py`.

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| K1 no factual errors | V3 | Every cited fact I re-checked is right: "the 29-entry tuple at `:19-50`" (29 entries: lines 30-31 are one string), "8 Contents anchors and 9 H2 headings" (`:194`, `:208`), `package.json:3` 4.1.7, `plugin.json:3` 4.3.0, `SOURCE_TAGS` at `install_retired_data.py:11`, `WRITE_VERB_RE` near `:2822`, `NEVER_AS_WORKER` at `:978`, `test.yml:3-8` two branches. No error found. | MET |
| K1 | V2 | Re-checked and right: `main.py:19` prints `__version__`; `protect-master.json` has no `allowed_merge_methods` and `dismiss_stale_reviews_on_push` at `:16`; `test_release_procedure.py:189-210` uses `startswith` and counts 8 anchors and 9 H2s; `WRITE_VERB_RE` at `:2822`, tuple at `:978`; the 7 rows naming a branch (`:20,21,22,35,40,41,44`) are right once the deleted `gh run list` row is excluded. No error found. | MET |
| K1 | V1 | Line 21: "The test pins 30 commands (lines 19-50)". The tuple at lines 19-50 holds 29 entries (lines 30-31 are one concatenated string); V3 states 29 correctly. A stated count of the thing the design edits is wrong. (Other checks right: `allowed_merge_methods` absent from `.github`, `WRITE_VERB_RE` `:2822`, banned tuple at `:52`.) | NOT MET |
| K2 approaches feasible within the constraints | V3 | P1 row (item 6 table): "a fix PR into STAGING, release-testing issues a new record, a new release PR merges on top". R-1.7 `PRE_ANCESTOR` refuses at start when RELEASE is not an ancestor of STAGING. After a bad untagged merge M, M is on RELEASE but not in STAGING, so the new run is refused; the merge-back that would carry M to DAILY and then STAGING is not part of the P1 path (it appears only as P3). The default recovery path as written cannot start. | NOT MET |
| K2 | V2 | Sizes fit the ceilings ("Four files in the skill folder against closeout's 13", SKILL.md at most 120). Recovery is workable: R-6.2 "Do the merge-back anyway: if DAILY lacks `<merge-sha>`, the next release stops at R-1.5"; R-4.6 `verify.sh state` resumes by phase; `allowed_merge_methods` is marked UNVERIFIED and "a bonus layer, not a dependency" (R-9.8). | MET |
| K2 | V1 | Sizes fit ("Files: 11 in the skill directory, closeout has 13"; SKILL.md at most 127). R-6.1 `verify.sh phase` resumes from git and GitHub state; R-6.3 path B joins DAILY and RELEASE by merge-back before the next `cut`; `ghr` and `ghapi` wrappers handle `gh api` having no `--repo`. | MET |
| K3 terminology consistent and accurate | V3 | The four rollback stages are "P0 ... P3" in the rollback table but "item 6 phase 2" (for `VERIFY_*`, which is P1) and "item 6 phase 3" (for `TAG_FAIL`, which is P2) in the stops table. "Step" is used for the skill's steps 0 to 9 (section 2 table) and for the page's "Step 1 ... Step 6" (9a), and page Step 3 spans skill steps 4 and 5. | NOT MET |
| K3 | V2 | The two numberings are kept apart on purpose: 2.2 table has "Page step" and "Skill wave" columns; C1 to C9 name only the read-only checks (R-2.4) and rehearsal cycles are numbered 1 to 6 (R-8.3); role words DAILY, STAGING, RELEASE used throughout. | MET |
| K3 | V1 | "C1 ... C9" are the cut steps (R-2.3) and "C1 ... C11" are the rehearsal cases (R-8.4); R-1.5 "rehearsal case C5" and R-2.9 "rehearsal cases C7 and C8" collide with step C5 (ask the owner), C7 (tag) and C8 (merge-back). `verdict` is both the record field (R-1.3) and the G-gate "Verdict" column (2.4). | NOT MET |
| K4 no internal contradictions | V3 | Line 27 `release.sh` is "The only place a write command is typed" with subcommands `open`, `merge`, `tag`, `mergeback`, `evidence`; line 335 (9d) says "Scripts only where a step must be deterministic: the refusal, the pin, the capture and the tag guard". The two statements about what the script covers differ. | NOT MET |
| K4 | V2 | Line 18: "Land it in two PRs." Line 302: "Lowest-risk order: three small PRs, each green alone" (PR A, PR B, PR C). Q9 also names only PR A and PR B. | NOT MET |
| K4 | V1 | No contradiction found. Cross-checked: three scripts in 0.1 vs `common.sh`, `verify.sh`, `act.sh` in R-10.2; "Three flags" vs R-10.1 usage and R-9.5 flag test; Contents "11 anchors" (R-9.1) vs `len(expected) - 1` with 12 headings (R-9.4 item 7); file count 11 (R-10.2) vs at most 13 (R-9.8); one go (R-4.3) vs R-2.12 resume go text. | MET |
| K5 claims supported by evidence or rationale | V3 | Header "Facts I read in the files this session (each cited again where used)"; every requirement carries "Failing case:" and "Check:"; verdicts on G1 to G9 cite catch history. | MET |
| K5 | V2 | "Facts I checked in files this session" list with file:line; 2.3 column "Why, and how it ever helped" per gate; R-3.2 table "What it cannot catch" with reasons. | MET |
| K5 | V1 | 0.2 table "Fact / Where" with live reads and file:line; 2.4 column "Reason (evidence)"; R-4.3 gives "Why one go and not two". | MET |

## Structure (S1 to S5)

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| S1 logical ordering | V3 | Shape of the skill, then sections 1 to 9 in the brief's item order (refusal, steps, never-do, stops, evidence, rollback, Coder, rehearsal, docs), then edge cases, open questions, left out. | MET |
| S1 | V2 | Section 0 idea, sections 1 to 9 in item order, then 10 file layout, 11 open questions, 12 left out. | MET |
| S1 | V1 | Section 0 reading guide, sections 1 to 9 in item order, then 10 file layout, 11 open questions, 12 left out. | MET |
| S2 consistent hierarchy | V3 | H2 for every section; H3 only inside section 9 ("9a" to "9d"); requirements are uniform `R-<item>.<n>` bullets. | MET |
| S2 | V2 | H2 per section, H3 only where a section splits (2.1 to 2.4, 9.1 to 9.3); uniform `R-<n>.<m>` bullets and tables. | MET |
| S2 | V1 | H2 per section, H3 where a section splits (0.1 to 0.3, 2.1 to 2.4, 9.1 to 9.5); uniform `R-<n>.<m>` bullets. | MET |
| S3 separation of concerns | V3 | One section per brief item; mechanisms M1 to M6 defined apart from the never-do table; edge cases and open questions kept in their own sections. | MET |
| S3 | V2 | One section per brief item; M-SERVER, M-CHECK, M-PIN named apart from the table that uses them; file layout in its own section 10. | MET |
| S3 | V1 | One section per brief item; mechanisms defined at the head of section 3; readers (`verify.sh`) split from writers (`act.sh`) in 0.1 and R-3.1. | MET |
| S4 navigation aids | V3 | No table of contents, but cross-references throughout: "see open question 8", "handoff point H1 in the list at the end of item 9", "(R-4.2)", "(item 9)". | MET |
| S4 | V2 | "0. The idea in one screen" summary plus cross-references ("(R-3.2)", "(R-9.6)", "trigger written in section 12"). | MET |
| S4 | V1 | "0. Reading guide" with "0.1 Shape in six lines" plus cross-references ("see 11, Q-1", "R-9.5 test 6"). | MET |
| S5 artifact-type conventions | V3 | Requirement IDs each ending in `Check:`; UNVERIFIED marks; role words; open questions each with a recommendation and an answer per option (inline); ends with "Deliberately left out" as the shared context requires. | MET |
| S5 | V2 | Front matter (variant, persona, lens), requirement IDs with `Check:`, UNVERIFIED marks, Q1 to Q11 with a bullet per answer, ends with the left-out list. | MET |
| S5 | V1 | Requirement IDs with `Check:`, UNVERIFIED marks, Q-1 to Q-10 with a bullet per answer, ends with the left-out list. | MET |

## Clarity (L1 to L5)

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| L1 unambiguous language | V3 | Exact codes and rules: R-1.1 "`REC_SHA_FORM` `candidate_sha` is not 40 hex"; R-1.2 "the remote STAGING tip, the record's `candidate_sha` and the release PR's `headRefOid` are the same 40 characters"; R-1.3 "The merge pin is `candidate_sha` from the record. It is never read back from the PR." | MET |
| L1 | V2 | R-1.4 says "three equal values, checked at three moments" but its Check compares only (a) and (b) "before the PR exists" and (c) "with the capture" (after the merge, R-2.7). The merge line pins `<reviewed-head-sha>`, read from the PR at line 112, while the record's value is named `commit`; no sentence says the two must be equal before the merge. A reader cannot tell whether a moved PR head is caught before or after the merge. | NOT MET |
| L1 | V1 | R-1.4 lists six predicates with one command each; "Once the release PR exists, the PR's `headRefOid` must equal `record.commit` instead"; C3 "(must equal record.commit)"; stop table gives code, moment, who decides. | MET |
| L2 concrete not abstract | V3 | Full command block "Exact command lines" (lines 109-146) with literal `gh` and `git` lines; named test per requirement (`test_tip_reread_before_each_outward_step`). | MET |
| L2 | V2 | Full command block in 2.4; R-5.1 literal YAML result block; named tests per check. | MET |
| L2 | V1 | C1 to C9 block with the literal commands; R-5.3 evidence field table; named `verify.sh` and `act.sh` subcommands. | MET |
| L3 clear purpose per section | V3 | Each H2 opens with its purpose, for example "7. Coder: report or help ... Decision: report only." and "Where release-prep lands (the decision everything else hangs on)". | MET |
| L3 | V2 | "0. The idea in one screen"; "2.1 Where release-prep lands (the question that decides the rest)"; each section opens with its decision. | MET |
| L3 | V1 | "0.1 Shape in six lines"; "2.1 Where release-prep lands (the answer first)"; section 7 opens "Decision: `release` reports and does not help." | MET |
| L4 terms defined on first use | V3 | "Conventions" paragraph defines roles, `<tag>`, `R-<item>.<n>`; mechanisms "M1 ... M6" defined before the table; "worker contract WC-9" glossed where first used; UNVERIFIED explained in the header. | MET |
| L4 | V2 | C1 to C9 defined at R-2.4; M-SERVER, M-CHECK, M-PIN named in the table row where used; "WC-9, `WORKER-CONTRACT.md:42`" glossed by file; role words stated in section 0. | MET |
| L4 | V1 | Mechanisms "M-RULESET ... M-CONTRACT" defined at the head of section 3; `ghr` defined in the mechanism list; "WC-9" and "FSM" are not glossed at first use (minor; the WORKER-CONTRACT file is cited in 0.2). | MET |
| L5 actionable next steps and decision points | V3 | "Open questions" 1 to 10, each with a recommendation first; handoffs H1 to H5; rehearsal log attached to the PR "cannot merge without it". | MET |
| L5 | V2 | Q1 to Q11 each with a recommendation and a line per answer; "Asks to the other briefs"; R-9.8 order of three PRs. | MET |
| L5 | V1 | Q-1 to Q-10 each with a recommendation and a bullet per answer; HANDOFF markers; Q-10 order of work. | MET |

## Risk coverage (R1 to R5)

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| R1 at least 3 risks with probability and impact | V3 | No evidence found, searched all sections and the edge-case table. A search of all three variant files for "probab", "likel", "severity" and "impact" returned no match. Risks appear as "Failing case" rows (PR 658 squash, PR 1223 pattern, PR 601) with history but no likelihood and impact rating. | NOT MET |
| R1 | V2 | No evidence found, searched sections 2.3, 3, 6, 7 and 12. Incidents are cited (PR 658 and 662, the 10 hour wait at 6.0.0, PR 601) and "Rollback is rare (one squash across the three tagged releases)", but no per-risk probability and impact pairing. | NOT MET |
| R1 | V1 | No evidence found, searched sections 0 to 12. Incidents cited (PR 558, PR 601, the 10 hour wait) but no per-risk probability and impact. | NOT MET |
| R2 mitigation for each identified risk | V3 | Section 3 table: each of N-1 to N-10 has "Mechanism" and "Check that catches it"; mechanisms M1 to M6 each list "Cannot catch"; residual risk (hand-typed command) stated in R-3.2 with a named follow-up (open question 2); concurrent runs covered by "one release at a time by convention". | MET |
| R2 | V2 | R-3.2 table: each never-item has "Mechanism (name)" and "What it cannot catch"; residual risks tied to Q2 and Q4 and to the R-3.5 hook trigger. | MET |
| R2 | V1 | R-3.2 table: each never-item has "Mechanisms", "What they can catch" and "What they cannot catch"; R-3.6 "Honest limit" assigns the residual to the owner's chat go (R-4.3). | MET |
| R3 failure modes and recovery | V3 | Section 6 table P0 to P3 (before the merge, after the merge before the tag, after the tag, merge-back stuck) with "What to do" and "Never"; R-6.3 tag peel check before push; `REL_FAIL` retries only the release command. | MET |
| R3 | V2 | R-6.1 to R-6.5 (before merge, after merge two cases, after tag, merge-back revert, Coder bump); R-4.6 resume by state. | MET |
| R3 | V1 | R-6.2 to R-6.6 paths A to D and "What no phase can undo"; R-6.1 `phase` resume; `E-RELEASE-FAILED` rerun. | MET |
| R4 external dependencies and their failure | V3 | Edge row "Workflow does not run on STAGING" (`test.yml:3-8`); `NO_CHECKS` after 30 minutes; R-8.2 rulesets answer HTTP 403 on a private repo; Coder daily monitor 06:00 UTC and bump PR 601 merged with a red check; evidence post failing leaves a chat copy only. | MET |
| R4 | V2 | R-9.9 "Dependencies the skill cannot fix" (`test.yml` triggers, Coder monitor types the RELEASE name, post-release assumption); R-8.4 rulesets 403; `E-REVIEW` on missing approval; wave 0 checks `gh auth status` and `jq`. | MET |
| R4 | V1 | Stop codes `E-GH-AUTH`, `E-NO-JQ`, `E-NO-ROLES`, `E-CI-WAIT`, `E-EVIDENCE`; R-8.5 what cannot be rehearsed; R-7.1 Coder 403 and monitor. | MET |
| R5 monitoring or validation mechanism | V3 | `--preflight` read-only check; M3 capture checks (parents, trees, tag peel); `release.sh check` rejects a malformed evidence block; three layers of proof; `test_every_stop_code_has_a_seeded_case`. | MET |
| R5 | V2 | `verify.sh before`, `merged`, `tagged`, `back` print `CHECK` lines; `--check` dry run; R-5.1 fixed block and its key-set test; six rehearsal cycles. | MET |
| R5 | V1 | `verify.sh preflight`, `merge-proof`, `tag-proof`, `mergeback-check`, `flowback`; `--dry-run`; `test_stop_codes_match_the_scripts`; eleven rehearsal cases. | MET |

## Invariant and edge-case coverage (E1 to E5)

Reading used for all three variants: MET when the variant names and handles at least one concrete instance of the category with a citation. A weakness found inside an instance is recorded in the Correctness or Clarity sections, not counted twice here.

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| E1 collection boundaries | V3 | R-2.5 merge-back files "must be empty when `fixes` is empty"; `fixes` "may be empty" (field table); `NO_CHECKS` when no check is listed; `FIX_MISSING` per element of `fixes`; `test_checks_none_then_some`. | MET |
| E1 | V2 | R-2.6 "zero when `fixes: none`" with "unit tests cover none, equal, extra"; R-1.3 two record blocks in one body are refused as ambiguous; `files: k, expected: k`. | MET |
| E1 | V1 | R-2.9 "Fixes already flowed back earlier ... make it 0 files again"; R-1.4(5) `gh pr list ... prints []`; checks "at least one listed" (R-2.3 C4); R-5.3 "Commands run" at most 100 lines. | MET |
| E2 state across boundaries | V3 | R-1.2 remote tip, record sha and PR `headRefOid` equal, with "a fresh remote read, never the local `origin/<STAGING>` ref"; R-4.2 "A change of the STAGING tip after Go A voids it"; RELEASE moving after the tip is recorded (`VERIFY_PARENT1`). | MET |
| E2 | V2 | R-1.4 three values; R-2.7 `^1` equals `<release-tip>` recorded before the merge; R-4.6 five resume states with check scoping ("C5 (tag free) runs only in `none` and `pr_open`"). | MET |
| E2 | V1 | R-1.4 predicates across record, STAGING tip and PR head; R-1.5 STAGING moves after the check; R-2.12 resume go text lists only acts not yet done; R-6.1 seven phases. | MET |
| E3 guard-condition gaps | V3 | R-1.1 `REC_BAD` (field absent or malformed) and `REC_SHA_FORM` ("an abbreviated sha is refused, because an abbreviation can match a different commit"); `PRE_TAG` "compared as the exact ref `refs/tags/<tag>`". | MET |
| E3 | V2 | R-1.3 fails `E-RECORD` for a missing key, a commit that is not 40 hex, two blocks, or a version mismatch; R-2.8 lightweight tag expects `fail`. | MET |
| E3 | V1 | R-1.3 "a missing or wrongly typed one is `E-RECORD-FIELD`"; `type` other than `normal` refused; `tree` when present must equal `<commit>^{tree}`. | MET |
| E4 count divergence | V3 | `^2` present and `^3` absent after the merge (step 5); "tags `v1.4.10` present, releasing `1.4.1` must not report 'tag exists'"; 9a "8 anchors ... 9 H2 headings"; "seven" record fields. | MET |
| E4 | V2 | R-2.7 `^2` prints a hash and `^3` prints nothing; R-9.1 "exactly 9 H2 headings and 8 contents anchors"; R-5.1 merge-back `files: k, expected: k` compared with `fixes`. | MET |
| E4 | V1 | R-9.4 item 7 "replace `assert len(anchors) == 8` with `assert len(anchors) == len(expected) - 1`"; R-9.1 "11 anchors" for 12 H2 rows; `^3` absent in `merge-proof`. | MET |
| E5 interaction effects | V3 | Edge rows "Workflow does not run on STAGING" (CI trigger plus STAGING as PR head), "`--delete-branch` with STAGING as the head" (long-lived head with no ruleset), "Release-prep voids the go"; R-2.7 post-release branch cut from DAILY without the merge-back gives a false integrity finding. | MET |
| E5 | V2 | R-2.3 a later DAILY tip carries other PRs' lines under `[Unreleased]` so G4 fails; R-4.6 an approval wait kills the run and a rerun would open a second PR; R-9.9 STAGING PRs run no CI until the trigger list changes. | MET |
| E5 | V1 | R-2.7 pr-submit's fix loop pushes to the PR head, which is now STAGING, so the release PR is opened by `act.sh`; R-6.3 point 3 reverting a merge then merging RELEASE back applies the revert to DAILY. | MET |

## Subtotals

| Dimension | V3 | V2 | V1 |
|---|---|---|---|
| Completeness (C1 to C5) | 5/5 | 5/5 | 5/5 |
| Correctness (K1 to K5) | 2/5 (K1, K5) | 4/5 (K1, K2, K3, K5) | 3/5 (K2, K4, K5) |
| Structure (S1 to S5) | 5/5 | 5/5 | 5/5 |
| Clarity (L1 to L5) | 5/5 | 4/5 (L1 not met) | 5/5 |
| Risk coverage (R1 to R5) | 4/5 (R1 not met) | 4/5 (R1 not met) | 4/5 (R1 not met) |
| Invariant and edge-case (E1 to E5) | 5/5 | 5/5 | 5/5 |

## Totals, qual_score and edge-case floor check

| Measure | V3 | V2 | V1 |
|---|---|---|---|
| Total out of 30 | 26 | 27 | 27 |
| qual_score (total / 30) | 0.867 | 0.900 | 0.900 |
| Edge-case floor (E1 to E5 at least 1 of 5) | PASS (5/5) | PASS (5/5) | PASS (5/5) |

Notes for the reconciler:
- The three variants are close. The spread comes only from Correctness and one Clarity item; Completeness, Structure and Edge-case coverage are equal at the same standard.
- V3's unmet Correctness items: K2 (P1 recovery vs its own `PRE_ANCESTOR` refusal), K3 (phase numbering "item 6 phase 2/3" vs P1/P2, and "step" vs "Step"), K4 (script scope sentence in 9d vs the one-door layout). V3 is otherwise the strongest on exact-commit pinning (R-1.3) and on named failing cases.
- V2's unmet items: K4 (two PRs vs three PRs) and L1 (the exact-commit chain never states that the PR head must equal the record commit before the merge). V2 has the clearest numbering (page step vs skill wave) and the only explicit state-scoped resume rule for checks.
- V1's unmet items: K1 (30 vs 29 pinned commands) and K3 (C1 to C9 reused for rehearsal cases C1 to C11, `verdict` used twice).
- R1 is unmet for all three at the same standard: no variant states a probability and impact per risk (search for probab, likel, severity and impact in all three files found nothing).
- Nothing in this file was posted anywhere; the only file written is this one.

<!-- END -->
