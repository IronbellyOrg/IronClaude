# Qualitative scoring, pass 1 (evaluation order V1, V2, V3)

Variants: V1 = variant-1-opus-architect.md, V2 = variant-2-sonnet-refactorer.md, V3 = variant-3-haiku-qa.md.
Rubric: 30 binary criteria (C1-C5, K1-K5, S1-S5, L1-L5, R1-R5, E1-E5). Each row: Criterion | Variant | Evidence | Verdict.

## Completeness (C1-C5)

Spot checks against the repo were done for facts that carry weight (page headings, test line numbers, ruleset JSON, version files). Results are used under Correctness.

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| C1 covers all explicit requirements | V1 | Sections 1 to 9 map to brief items 1 to 9: "## 1. Refusal rule and the exact-commit check", "## 2. The steps in order, G1 to G9 verdicts", "## 3. The never-do list and its enforcement", "## 4. Stops, who decides", "## 5. The evidence record", "## 6. Abort and rollback", "## 7. Coder: report only, and the bump rule", "## 8. Rehearsal and dry-run", "## 9. Docs, tests, registration, sizes" | MET |
| C1 | V2 | Same nine items: "## 1. Refusal rule", "## 2. Steps in order, verdict on G1 to G9", "## 3. Never-do list", "## 4. Stops", "## 5. Evidence record", "## 6. Abort and rollback", "## 7. Coder", "## 8. Rehearsal and dry-run", "## 9. Docs, test, registration and sizes" | MET |
| C1 | V3 | Items 1 to 9 each have a numbered section (lines 38, 70, 152, 178, 198, 219, 235, 254, 278); item 8 answers dry run with "`--preflight` runs steps 0 and 1 (read only)"; item 7 with "Decision: report only" | MET |
| C2 addresses edge cases and failure scenarios | V1 | Stop table R-4.2 (E-STAGING-MOVED, E-MERGE-PROOF, E-TAG-PROOF, E-RELEASE-FAILED, E-MERGEBACK-CONFLICT) and rehearsal cases C2 to C11 (R-8.4) | MET |
| C2 | V2 | R-4.1 stop codes "E-RECORD, E-COMMIT, E-ANCESTRY, E-TAG ... E-SHAPE, E-BACKMERGE, E-REVIEW" and R-8.3 six seeded cycles | MET |
| C2 | V3 | Whole section "## Edge cases the written procedure misses" (15 rows, for example "Wrong-head merge", "RELEASE moves", "Substring tag match, `v1.4.1` and `v1.4.10`") | MET |
| C3 dependencies and prerequisites | V1 | "HANDOFF to brief 2 (see 11, Q-1)", "No STAGING branch exists on the remote yet" (0.2), Q-10 "brief 1's first slice first (STAGING exists, its ruleset, workflow triggers on it, the identity file)" | MET |
| C3 | V2 | "R-9.9 Dependencies the skill cannot fix. (1) `test.yml` and the two path-filtered workflows list only the two current long-lived branches"; "Asks to the other briefs. Brief 1: ... Brief 2: ... Brief 4:" | MET |
| C3 | V3 | "Cross-brief handoffs this spec depends on ... H1 the Release Candidate Record form ... H2 ... H3 ... H4 `test.yml`, `boundary-guard.yml` and the STAGING ruleset ... H5 the identity file's format" | MET |
| C4 success or completion criteria | V1 | Every requirement ends in "Check:"; run status "(`complete`, `partial`, `stopped`)" (R-5.3); "`done` (RELEASE tip is an ancestor of DAILY)" (R-6.1); R-5.4 "Release vX.Y.Z complete: tag on `<sha>`, merge-back merged" | MET |
| C4 | V2 | "`status: complete / partial / stopped / checked`" in the result block (R-5.1) and R-9.5 "Check: `make verify-sync` and `uv run pytest ... -q` pass" | MET |
| C4 | V3 | R-5.2 "`status: complete` means all keys pass" and R-8.1 "Cycles A to D each end with the evidence block posted ... and `release.sh check` passing" | MET |
| C5 explicit out of scope | V1 | "## 12. Deliberately left out" (13 bullets, for example "A release calendar, an approvals workflow, a notification or reviewer-pinging system, and old-release maintenance") | MET |
| C5 | V2 | "## 12. Deliberately left out" with a "what would bring it back" clause on most lines | MET |
| C5 | V3 | "## Deliberately left out" (14 bullets, for example "A write-step dry-run mode", "A lock against two concurrent release runs") | MET |

## Correctness (K1-K5)

Repo facts checked in the worktree during scoring: `docs/developer-guide/release-procedure.md` has 9 H2 headings with post-release at "## Step 6: Post-release follow-through" (line 186) and no Step 7; the tag and push are on one line at line 147 with the checks after (lines 148-149); `package.json:3` is 4.1.7, `.claude-plugin/plugin.json:3` is 4.3.0, `VERSION` is 3.7; `protect-master.json` has no `allowed_merge_methods` and has `dismiss_stale_reviews_on_push` at line 16; `main.py:19` uses `version_option(version=__version__)`.

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| K1 no factual errors or hallucinated claims | V1 | R-2.11 says post-release runs "from a branch cut from DAILY after the merge-back (page Step 7, as today)" and R-9.1 lists "Step 7: Post-release follow-through ... unchanged in shape". The page has no Step 7 (post-release is Step 6, line 186) and V1's own 0.2 says "The page is 220 lines, 6 steps". A factual error about the document it edits | NOT MET |
| K1 | V2 | Cites checked true: `main.py:19` prints `__version__`; `protect-master.json:16` `dismiss_stale_reviews_on_push`; one bypass actor at line 8; `test.yml:47,102,123,131,135`; "The structure test matches headings with `startswith` and counts 8 anchors and 9 H2s"; closeout 127 and 99 lines. No error found | MET |
| K1 | V3 | Cites checked true: "`package.json:3` says `4.1.7`, `.claude-plugin/plugin.json:3` says `4.3.0` and `VERSION` says `3.7`"; "`release-procedure.md:148-154` creates and pushes the tag in one line and checks the tag commit only after the push"; `git tag --points-at 64dfc0e86` prints `v6.1.0`; `:194` and `:208` pin 8 anchors and 9 headings. No error found | MET |
| K2 technical approaches feasible within stated constraints | V1 | "11 files in the skill directory (R-10.2), closeout has 13"; SKILL.md at most 127, command about 100; three scripts about 620 lines in total; `ghr() { refuse_banned "$@"; gh "$@" --repo "$REPO"; }` with a separate `ghapi` for `gh api`; read-only `git show <commit>:<path>` for `check-prep` | MET |
| K2 | V2 | "Four files in the skill folder against closeout's 13, one script against its two", `verify.sh` about 200 lines read-only; writes stay as page lines, so SKILL.md holds no `WRITE_VERB_RE` verb (R-3.2, R-9.6) | MET |
| K2 | V3 | One script `release.sh` "roughly 350 to 450 lines (closeout's `settle.sh` is 1338)", SKILL.md at most 127, command about 95; stub `gh` plus temp git repo tests (9b) are buildable with existing patterns | MET |
| K3 terminology consistent and accurate | V1 | Label collision: step "C5  ask the owner (R-4.3)" (section 2.3) and "C1 ... C9" steps versus rehearsal "| C5 | STAGING gets a push after the release PR opened |" and "passing C1 to C11 run" (R-8.1); R-1.5 "rehearsal case C5" next to step C5. Also "page Step 7" for a 6-step page | NOT MET |
| K3 | V2 | Page steps and skill waves are kept apart by a table with "Page step" and "Skill wave" columns (2.2); checks are C1 to C9 only; rehearsal runs are numbered 1 to 6 (R-8.3); "Role words: DAILY, STAGING, RELEASE" used throughout | MET |
| K3 | V3 | Script steps 0 to 9 (table at line 80) and page "Step 1" to "Step 6" (line 284) share the word: "Step 2: `gh pr checks` lists at least one check" (script step 2, line 98) but `test_merge_steps_read_the_review_state_before_the_merge` "takes (`Step 3`, `<n>`) instead of Step 2" (page steps, line 299); script step 3 is Go A and page Step 3 is the merge. Lowercase "step 5" and capital "Step 2" are mixed | NOT MET |
| K4 no internal contradictions | V1 | R-3.2 tag row: M-ACT "checks `git rev-parse vX.Y.Z^{commit}` equals `<merge-sha>` BEFORE the push", but C7 is "git tag -a vX.Y.Z <merge-sha> ... && git push origin vX.Y.Z" with `verify.sh tag-proof` after it, and R-4.2 says `E-TAG-PROOF` means "the tag object is pushed and permanent". Plus "6 steps" versus "page Step 7" | NOT MET |
| K4 | V2 | Checked for clashes and found none: "Six fields only" matches six keys; "Keep exactly 9 H2 headings and 8 contents anchors" matches the R-9.1 table; `--check` in R-8.1 matches "No ... `--dry-run`" in R-10.1; stop codes in R-4.1 match checks C1 to C9; R-4.6 `C5` matches R-2.4 `C5` | MET |
| K4 | V3 | Checked for clashes and found none: two goes in the step table, R-4.2 and Q10; merge pin is the record sha in R-1.3 and "no `reviewed-head-sha` left" in R-9.3; tag peel before push in R-6.3 and in the step 7 code block; `--preflight` only, no write dry-run, in both Shape and section 8 | MET |
| K5 claims supported by evidence or rationale | V1 | R-1.2 "Why not a file: a file committed on STAGING changes the tree of the very commit it describes"; section 0.2 fact table with file:line and live reads; R-7.1 reasons list; "What they can catch / cannot catch" columns in R-3.2 | MET |
| K5 | V2 | R-2.3 "Why not a PR into STAGING before go as the normal route. It adds a second PR path ..."; G-table "Why, and how it ever helped" column with `test.yml` line cites; R-7.1 "Reasons, smallest first: (1) ... (2) ... (3) ..." | MET |
| K5 | V3 | Every requirement carries "Failing case:" and "Check:"; R-6.3 cites the page line that pushes before it checks (`release-procedure.md:148`); UNVERIFIED marks where it did not read the source | MET |

## Structure (S1-S5)

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| S1 logical section ordering | V1 | "## 0. Reading guide, shape of the design, facts it stands on", then sections 1 to 9 in the brief's item order, then "## 10. File layout, command, modelled skills", "## 11. Open questions", "## 12. Deliberately left out" | MET |
| S1 | V2 | "## 0. The idea in one screen", sections 1 to 9 in brief order, "## 10. File layout, command, flags, modelled skills", "## 11. Open questions", "## 12. Deliberately left out" | MET |
| S1 | V3 | "Shape of the skill" first, then sections 1 to 9 in brief order, then "Edge cases the written procedure misses", "Open questions", "Deliberately left out" | MET |
| S2 consistent hierarchy depth | V1 | Every top section is a numbered `##` (0 to 12); sub-sections are numbered `###` only where needed (0.1 to 0.3, 2.1 to 2.4, 9.1 to 9.5); requirement ids follow the section number (R-1.x ... R-10.x) | MET |
| S2 | V2 | Every top section is a numbered `##` (0 to 12); `###` used the same way in 2.1 to 2.4 and 9.1 to 9.3; requirement ids follow the section number | MET |
| S2 | V3 | Sections 1 to 8 are split with bold pseudo-headings ("**Where the record lives.**", "**Fields the skill reads**", "**Requirements**", "**Steps in order**") but section 9 uses "### 9a" to "### 9d"; "## Shape of the skill", "## Edge cases ...", "## Open questions" are unnumbered `##` between numbered ones | NOT MET |
| S3 clear separation of concerns | V1 | One section per concern (refusal, steps, never-do, stops, evidence, rollback, Coder, rehearsal, docs); a separate table of "Readers and writers are separate files: `verify.sh` only reads; `act.sh` is the only file that writes" | MET |
| S3 | V2 | One section per concern; "The page stays the only place the write commands live" and "ONE read-only script" separate text from enforcement | MET |
| S3 | V3 | One section per concern; "M1 Single-door script ... M6 Owner go" mechanisms separated from the N-1 to N-10 never-do table | MET |
| S4 navigation aids (table of contents, cross-references, index) | V1 | Reading guide "0.1 Shape in six lines"; dense cross-references such as "(see 11, Q-1)", "(R-4.3)", "(section 6)", "(R-9.5)"; fact table with file:line in 0.2 | MET |
| S4 | V2 | "## 0. The idea in one screen"; table "Page step / What / Who / Skill wave" maps page to skill; cross-references "(R-4.3)", "(section 7)" | MET |
| S4 | V3 | "Conventions ... A requirement is `R-<item>.<n>` and ends with `Check:`"; "Caught by" column in the edge table; "Cross-brief handoffs ... H1 to H5" referenced later as "handoff H4" | MET |
| S5 follows conventions of the artifact type (checkable requirement spec with open questions and left-out list) | V1 | Requirement ids with "Check:" lines; open questions each with "Recommend:" and one line per answer (section 11); ends with "Deliberately left out" as the shared rules require | MET |
| S5 | V2 | Same shape: R-ids with "Check:", "Each question has my recommendation (Rec) and one line per answer", ends with "## 12. Deliberately left out" | MET |
| S5 | V3 | Same shape: R-ids with "Check:", "Each question: my recommendation first, then one line per answer saying what it does", ends with "## Deliberately left out" | MET |

## Clarity (L1-L5)

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| L1 unambiguous language | V1 | R-1.4 lists six predicates, each with one command and one error code; R-4.3 names five acts in the go and says "Never: another agent's message, the coordinator's own summary, a generic 'go ahead', a file, silence, or a go for another scope" | MET |
| L1 | V2 | R-4.3 gives the exact go sentence to ask and says "A bare 'yes' or 'go' does not count"; R-1.4 "equal as strings" for three shas; R-1.3 fixes six keys | MET |
| L1 | V3 | R-1.1 gives each refusal code its exact condition (for example "`REC_SHA_FORM` `candidate_sha` is not 40 hex"). But the central open design point is left as a choice: R-2.1 "preferably into DAILY before the promotion ..., otherwise as the first PR into STAGING before the tests start. Brief 2 owns which", and Q4 then recommends "release-testing (before the go)" writes it, which does not read the same as "an ordinary PR" | NOT MET |
| L2 concrete rather than abstract | V1 | Full command block C1 to C9 with real `gh` and `git` lines, stop code table, named script verbs ("`act.sh` has these verbs and no others: `open-pr`, `merge`, `tag`, `release`, `mergeback`, `mergeback-merge`, `evidence`") | MET |
| L2 | V2 | Section 2.4 command block with every line; "R-9.2 Edits to `tests/docs/test_release_procedure.py`, listed in full" with line numbers (`:20,21,22,35,40,41,44`) | MET |
| L2 | V3 | Command block for steps 0 to 8; named tests (`test_tag_peel_checked_before_push`, `test_mergeback_files_subset`); 9b table of files and tests | MET |
| L3 each section has a clear purpose | V1 | Each heading names its purpose and the brief item it answers (for example "## 4. Stops, who decides, how the agent asks") | MET |
| L3 | V2 | Same: "## 6. Abort and rollback" opens with "One fact makes this section short: an untagged merge commit on RELEASE is a normal state" | MET |
| L3 | V3 | Same: each numbered section opens with its principle ("**Principle.** Nothing is ever undone with force"), "Who decides." paragraph in item 4 | MET |
| L4 terms defined on first use | V1 | Defines its own vocabulary: "Everything from the two enrichment files ... is cited as 'enrichment' ... Anything not checked is marked UNVERIFIED" (0.2); mechanisms "M-RULESET ... M-CONTRACT" defined in one paragraph (section 3); `refuse`, `owner`, `wait` defined in R-4.2. Residual: "WC-9", "WC-20" appear with a file pointer only | MET |
| L4 | V2 | "Role words: DAILY, STAGING, RELEASE. In command lines I write `<DAILY>` ... for the names the identity file (brief 1) supplies"; mechanism names M-SERVER, M-CHECK, M-PIN, M-ORIGIN, M-WORKER defined in the R-3.2 table; "UNVERIFIED" explained in section 0. Residual: "WC-9" with a file pointer only | MET |
| L4 | V3 | "**Conventions.** Roles are DAILY, STAGING, RELEASE ... `<tag>` is `vX.Y.Z`. A requirement is `R-<item>.<n>` and ends with `Check:`"; "worker contract WC-9"; M1 to M6, N-1 to N-10, H1 to H5 each defined where introduced | MET |
| L5 actionable next steps or decision points | V1 | Section 11: ten open questions each with "Recommend:" and one line per answer; Q-10 "Order of work. Recommend: brief 1's first slice first ..., then this skill and the page together, then the Coder pin text" | MET |
| L5 | V2 | Section 11: eleven questions with "Rec" and per-answer lines; "R-9.8 Lowest-risk order: three small PRs, each green alone" (PR A page and test, PR B skill, PR C server rules) | MET |
| L5 | V3 | "Open questions" 1 to 10 each with recommendation first and one line per answer; "Cross-brief handoffs ... H1 to H5" as decision and dependency points | MET |

## Risk coverage (R1-R5)

R1 is NOT MET for all three: none of the variants states a probability or an impact rating for a named risk. Searched for "probab", "likelihood", "impact", "severity" (grep over all three files); the only hits are gate history sentences ("G2 never failed on a real release", "caught a real defect at 5.0.0") and V2's "Rollback is rare (one squash across the three tagged releases)", which rate one risk, not three, and give no impact.

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| R1 at least 3 risks with probability and impact | V1 | No evidence found, searched sections 2.4 (gate verdicts), 3 (never-do table), 4 (stop table), 6 (rollback), 11 (open questions). Rows give "What they can catch / cannot catch" but no probability or impact | NOT MET |
| R1 | V2 | No evidence found, searched sections 2.3, 3 (R-3.2 table), 4, 6, 12. Only "Rollback is rare (one squash across the three tagged releases, v5.0.0 to v6.1.0)" in section 12, one risk and no impact | NOT MET |
| R1 | V3 | No evidence found, searched section 3 (N-1 to N-10), the "Edge cases" table (columns Edge case / Today / Failing case / Caught by), section 6 and open questions. No probability or impact column | NOT MET |
| R2 a mitigation for each identified risk | V1 | R-3.2 table: every never-do row has a "Mechanisms" cell (for example squash: "M-RULESET ... M-ACT (`--merge`); M-PRE; M-PROOF (`^2` prints, `^3` prints nothing); M-SCAN"); residual gaps are stated and given a decision (Q-4 hook, Q-5 ruleset) | MET |
| R2 | V2 | R-3.2 table: each of the 12 never items has a mechanism (M-SERVER, M-CHECK, M-PIN, M-ORIGIN, M-WORKER) and a "cannot catch" cell; R-3.3 proposes the server key; R-3.5 says when a hook would be added | MET |
| R2 | V3 | N-1 to N-10 table: each row has "Mechanism", "Failing case" and "Check that catches it"; R-3.2 says "What none of this stops" and names the hook as open question 2 | MET |
| R3 failure modes and recovery procedures | V1 | Section 6: "R-6.1 `verify.sh phase` is the resume rule" (fresh to done); Path A before merge, Path B "after the merge, before the tag" (forward only), Path C after the tag ("ship a new patch version"), Path D Coder bump PR; R-6.6 "What no phase can undo" | MET |
| R3 | V2 | Section 6: R-6.1 before merge, R-6.2 after merge (wrong shape: revert PR as PR 662 did; right shape: stays untagged), R-6.3 after tag "ship a new patch version", R-6.4 merge-back rollback, R-6.5 Coder; R-4.6 resume states | MET |
| R3 | V3 | Section 6 table P0 to P3 (state / what to do / never); R-6.3 tag peel before push; R-6.4 Coder bump PR; "P3 merge-back stuck ... Retry the script (it is idempotent)" | MET |
| R4 external dependencies and their failure scenarios | V1 | Start stops "E-GH-AUTH, E-NO-JQ"; "`E-CI-WAIT` (no check, or not finished in 30 minutes)"; evidence post failure: "If the post fails the run prints the whole block in chat and sets status `partial`"; Coder monitor and bump PR 601 (R-6.5, R-7.2); brief 1 and 2 handoffs | MET |
| R4 | V2 | Wave 0 intake "(arguments, `gh auth status`, `jq`, `origin`)" (R-10.3); R-9.9 "test.yml ... brief 2's STAGING PRs will run no CI until brief 1 adds STAGING"; R-8.4 "Rulesets ... answer 403 on a private free repo"; R-4.5 approval stop instead of a 10 hour wait | MET |
| R4 | V3 | "`NO_CHECKS` ... no check listed after 30 minutes"; edge row "Workflow does not run on STAGING ... `test.yml:3-8` lists two branches"; scratch repo "GitHub started none of the first runs in 826"; H1 to H5 cross-brief dependencies | MET |
| R5 a monitoring or validation mechanism for risk detection | V1 | "M-PROOF `verify.sh merge-proof` and `tag-proof` detect after the fact"; `verify.sh phase`; one script test per stop code and per phase (R-9.5) | MET |
| R5 | V2 | "R-2.7 Capture must pass before any tag" (`verify.sh merged`), "R-2.8 The tag proof" (`verify.sh tagged`), `verify.sh before` C1 to C9 | MET |
| R5 | V3 | "M3 Capture checks (detective, step 5 and step 7): merge parents, tree equality, tag peel"; `release.sh check` rejects a malformed evidence block | MET |

## Invariant and edge-case coverage (E1-E5)

| Criterion | Variant | Evidence (quote or line ref) | Verdict |
|---|---|---|---|
| E1 boundary conditions for collections (empty, single, maximum) | V1 | Empty open-PR list: "`gh pr list ... --base <STAGING> --state open --json number` prints `[]`" (R-1.4 item 5); empty `fixes`: "Fixes already flowed back earlier ... make it 0 files again" (R-2.9); "at least one check is listed" (C4); evidence "Commands run block, at most 100 lines" | MET |
| E1 | V2 | "`fixes: none` (or one repo path per line)"; "unit tests cover none, equal, extra" (R-2.6); "two blocks in the body (ambiguous)" is an `E-RECORD` (R-1.3); "`gh pr checks` ... repeat rule" for no checks | MET |
| E1 | V3 | "`fixes` ... may be empty" and "must be empty when `fixes` is empty" (R-2.5); `test_checks_*` "(none then some, failed, other sha ...)"; `v1.4.1` versus `v1.4.10` present (`test_tag_exact_ref_not_substring`) | MET |
| E2 state variable interactions across component boundaries | V1 | Record `commit`, remote STAGING tip and PR `headRefOid` kept equal at each step (R-1.4 item 1, R-1.5 "`open-pr` repeats predicate 1, and `merge` pins `--match-head-commit <record.commit>`"); "A push to STAGING also voids the approval (`dismiss_stale_reviews_on_push`)" | MET |
| E2 | V2 | "R-1.4 'Exact commit' means three equal values, checked at three moments. (a) The record's `commit`; (b) `git rev-parse origin/<STAGING>`; (c) the release PR's `headRefOid`" | MET |
| E2 | V3 | R-1.2 "re-reads the remote tip immediately before each outward step (open, merge, tag)"; R-4.2 "A change of the STAGING tip after Go A voids it"; edge row "Go A given, then the tip moves" | MET |
| E3 guard-condition gaps (missing validation, unguarded type assumptions) | V1 | R-1.3 "all required; a missing or wrongly typed one is `E-RECORD-FIELD`" with a typed field table (`commit` 40 hex, `blocking_open` integer, `type` must be `normal`); R-1.6 "What the check cannot prove" | MET |
| E3 | V2 | R-1.3 check: "fails with `E-RECORD` if a key is missing, the commit is not 40 hex, there are two blocks in the body (ambiguous), or `version` differs"; R-1.7 "The record is an input, not an authority" | MET |
| E3 | V3 | R-1.1 "`REC_BAD` a field is absent or malformed", "`REC_SHA_FORM` ... an abbreviated sha is refused, because an abbreviation can match a different commit"; `PRE_TAG` compared "as the exact ref `refs/tags/<tag>`" | MET |
| E4 count-divergence (off-by-one, inclusive versus exclusive) | V1 | R-2.9 "the old rule 'the merge-back changes 0 files' becomes: every changed file in the merge-back PR belongs to a PR listed in `record.fixes`"; R-9.4 item 7 "replace `assert len(anchors) == 8` with `assert len(anchors) == len(expected) - 1`"; parents "`^2` prints a hash, `^3` prints nothing" | MET |
| E4 | V2 | R-2.6 "The old rule was '0 files, anything else goes to the owner'; with staging fixes the diff is no longer always empty ... compared with `fixes`; an extra file ... is stop `E-BACKMERGE`"; result block "`merge_back: {pr: M, files: k, expected: k ...}`"; keeps 9 H2 and 8 anchors to match the test | MET |
| E4 | V3 | Edge row "Staging fix not yet in DAILY | ... merge-back must change 0 files | the merge-back carries the fix and is wrongly stopped, or carries other content and is wrongly passed" with R-2.5 subset rule; "`:194` wants 8 anchors, `:208` wants 9 H2 headings" kept in step | MET |
| E5 interaction effects when components combine | V1 | R-2.2 "A fix adds its own changelog line under the already cut `## [X.Y.Z]` section; `check-prep` checks structure, not line counts, so it still passes"; R-2.7 pr-submit's fix loop would push to the PR head, which is now STAGING; R-6.3 revert of a merge then merge-back would apply the revert to DAILY | MET |
| E5 | V2 | R-2.3 "a later DAILY tip carries other PRs whose changelog lines sit under `## [Unreleased]`, and G4 fails"; ask to brief 2 "a fix PR that adds a changelog line puts it under `## [X.Y.Z]`"; R-6.1 a new head "dismisses earlier approvals" | MET |
| E5 | V3 | Edge row "Merge-back conflicts on `CHANGELOG.md` ... a fix adds a line to the `[X.Y.Z]` section while DAILY adds lines to `[Unreleased]` next to it"; "Approval voided by a push"; "Workflow does not run on STAGING" | MET |

## Subtotals

| Dimension (max 5) | V1 | V2 | V3 |
|---|---|---|---|
| Completeness (C1-C5) | 5 | 5 | 5 |
| Correctness (K1-K5) | 2 (K2, K5 met) | 5 | 4 (K3 not met) |
| Structure (S1-S5) | 5 | 5 | 4 (S2 not met) |
| Clarity (L1-L5) | 5 | 5 | 4 (L1 not met) |
| Risk coverage (R1-R5) | 4 (R1 not met) | 4 (R1 not met) | 4 (R1 not met) |
| Invariant and edge-case (E1-E5) | 5 | 5 | 5 |

## Totals, qual_score and edge-case floor check

| Measure | V1 | V2 | V3 |
|---|---|---|---|
| Total out of 30 | 26 | 29 | 26 |
| qual_score (total / 30) | 0.867 | 0.967 | 0.867 |
| Edge-case floor (E1-E5 at least 1 of 5) | PASS (5 of 5) | PASS (5 of 5) | PASS (5 of 5) |

Not-met items and the reason, one line each:
- V1: K1 (post-release called "page Step 7, as today" but the page has 6 steps), K3 (step labels C1 to C9 collide with rehearsal cases C1 to C11, and "Step 7"), K4 (tag check "BEFORE the push" in R-3.2 versus tag-proof after the push in C7 and R-4.2), R1.
- V2: R1 only.
- V3: K3 (script "step" numbers collide with page "Step" numbers), S2 (bold pseudo-headings in sections 1 to 8 versus `###` in section 9, unnumbered `##` sections mixed in), L1 (release-prep location left as "preferably ... otherwise ... Brief 2 owns which"), R1.
- R1 is not met by any variant (no probability or impact stated for any risk).

Floor rule: all three variants score 5 of 5 on E1-E5, so none is ineligible as base.

<!-- END -->
