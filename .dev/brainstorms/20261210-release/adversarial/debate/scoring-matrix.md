# Per-point scoring matrix (after Round 2)

Built by the orchestrator from the three Round 1 per-point tables and the three Round 2 "Changed positions" and "Final stance" tables. "H" is the hybrid the advocates converged on in Round 2: one script `release.sh` with read-only subcommands plus exactly two guarded writers (`merge`, `tag`), everything else typed from the page. Positions are written A1/A2/A3 (advocate 1 = V1 architect, 2 = V2 refactorer, 3 = V3 QA). Taxonomy level is auto-tagged by signal terms (L3 state mechanics: guard, state, boundary, invariant, transition, race; L2 structural: component, interface, dependency, organization; L1 surface: formatting, wording, presentation), highest level wins.

Agreement rule used (protocol): unanimous = all three agree on the same winner; majority = at least 2 of 3 agree (winner is the majority choice); split = no majority. "Same substance" is counted as the same winner when the advocates name different variants that hold the same position (for example V2 and V3 both give one mode with one read-only flag).

| Point | Lvl | Round 1 A1/A2/A3 | Round 2 outcome | Winner | Agreement | Conf | Evidence summary |
|---|---|---|---|---|---|---|---|
| S-001 | L2 | V2/V2/V3 | unchanged | V2 (one mode, `--check`) | unanimous (same substance) | 85 | `/sc:release <X.Y.Z> --record <issue> [--check]`; V1's `prep` mode and `--scratch` flag are conceded by A1 (R2-A1 table rows 3, 7). |
| S-002 | L2 | NEW/V2/NEW | all three move to H | H (one script, 5 read-only subcommands + 2 writers, about 5 files) | unanimous | 80 | R2-A1 final stance 1, R2-A2 final stance 1, R2-A3 table row 1; write-script audit cost is about two rows (`test_worker_contract.py:2822-2825`, opened by all three). |
| S-003 | L1 | V2/V2/V3 | unchanged | V2 (9 H2, 8 anchors kept) | unanimous (same substance) | 85 | Structure test (`test_release_procedure.py:189-210`) stays untouched; V1's 12 headings and derived anchor count are dropped. |
| S-004 | L2 | V1/V3/V3 | A2 concedes to V3; A1 agrees | V3 (evidence comment on the record issue) | unanimous | 85 | A stop before any PR exists still has a place to write; one `gh issue comment` line, no facts file (R2-A1 row 5, R2-A2 row 6). |
| S-005 | L2 | V2/V2/V2 | unchanged | V2 (three small PRs) | unanimous | 90 | Page and test first, then skill, then owner settings; each green alone (R-9.8). |
| C-001 | L2 | V2/V2/V2 | unchanged | V2 (prep is an ordinary PR into DAILY; promote its merge commit) | unanimous | 90 | A later DAILY tip leaves `[Unreleased]` entries and G4 fails (V2 U-010). |
| C-002 | L2 | V2/V2/V3 | A3 cuts to four fields; A1 six, A2 six | V2 principle (small record, trust `decision: go`, show results), field list set in the merge | majority (2 of 3 on V2) | 65 | Field count not settled (6, 6, 4); shared rule: do not re-judge the owner's go (R2-A1 row 8, R2-A3 criticism 3). |
| C-003 | L2 | V1/V3/V1 | G5 and G7 become one result line each, shown not judged | V1 verdicts | majority | 75 | G1 stays; G5, G7, G8 covered by release-testing; no non-waivable demand (R2-A1 3c, R2-A2 row 8, R2-A3 table). |
| C-004 | L2 | V1/V2/V3 | unchanged | all (verdicts identical) | unanimous | 85 | G2, G3, G4, G6, G7, G9 verdicts match across the three variants (diff-analysis C-004). |
| C-005 | L2 | V3/NEW/NEW | all three move to H | H | unanimous | 80 | Two permanent acts (merge, tag) get a script that takes no sha or option; all else typed (R2-A1, R2-A2, R2-A3). Margin over "no script plus three fixes" is small (A2 conf 62). |
| C-006 | L3 | V1/V2/V2 | A3 concedes the second go | V2 (one go, asked after the approval is read) | unanimous | 85 | After the merge only the deterministic capture can change the outcome (V1 R-4.3); a second go lengthens the untagged window. |
| C-007 | L3 | V3/V3/V3 | unchanged; check uses two sources | V3 (create, compare peel, then push) | unanimous | 90 | `release-procedure.md:148` creates and pushes in one line; `v*` tags are permanent. Creation sha from git, comparison sha from GitHub (R2-A2 row 2). |
| C-008 | L3 | V3/V3/V3 | A2 and A3 now subset of `fixes` files; A1 kept `promoted_from` diff | H (subset of the files of the record's `fixes` commits; zero when empty) | majority (2 of 3; A1 unanswered) | 70 | R2-A3 criticism 12 and section 3: the PR's file list is already a diff against the merge base, so a `promoted_from` bound is vacuous (UNVERIFIED by run). |
| C-009 | L3 | NEW/V2/NEW | A2 and A3 move to repository settings; A1 to a no-bypass ruleset key | H (two writers + capture + tag peel + text scan + repository settings squash, rebase, auto off, read by `before`) | majority (2 of 3; A1 unanswered) | 65 | Admin bypass exists (`protect-master.json:8`); rulesets cannot be rehearsed on the scratch repo (HTTP 403); live production has squash and rebase ON today (A3 GET). Owner decision. |
| C-010 | L2 | V2/V2/V2 | unchanged | V2 (no hook now, trigger named) | unanimous | 85 | Trigger: admin squash succeeds on the scratch repo, or a typed banned flag is ever seen. |
| C-011 | L3 | V3/V3/V1 | unchanged | V3 (fix forward; revert only as the owner's separate decision with the warning) | majority (V1 close second) | 85 | A merge-back after a revert applies the revert to DAILY (V1 R-6.3 item 3); a one-parent squash needs a revert (PR 658 to PR 662). |
| C-012 | L2 | V3/V2/V2 | A1 offered values plus clauses; A2 and A3 values only | V2 (one fixed line, values only; owner edits the Coder monitor text) | majority (2 of 3; A1 unanswered) | 70 | The monitor's own text says green is "necessary but not sufficient" (ENR-H:94); a bot PR has no CI until a person re-runs it. |
| C-013 | L2 | V3/V2/NEW | A1 moves to V2 | V2 (name-swapped copy, `--check` only) plus V3's seeded failure per kept stop code | unanimous (same substance) | 75 | No repo switch inside the production script (R2-A1 table row C-013, R2-A2, R2-A3). Live cycles only for the two writers, merge-back and squash attempt. |
| C-014 | L3 | V3/V2/V2 | A1 moves to V2 | V2 (read-only `state`, plus idempotent writers) | unanimous | 80 | V3 had a resume hole (after the merge `PRE_ANCESTOR` refuses a rerun); `state` closes it, start refusals skipped once past `NO_PR`. |
| C-015 | L3 | V1/V2/V2 | unchanged | V2 (stop, no polling, no `--admin`; owner unblocks by hand), with V1's "read approval before the go" | unanimous (same substance) | 80 | The author cannot approve; PRs 1229 and 1248 merged with no approving review (ENR-H:75). |
| C-016 | L3 | V2/V2/NEW | all agree; A3 drops the generator run | V2 (`git show` reads; newest `v*` tag must be in `SOURCE_TAGS`) | unanimous | 80 | Equality test skipped in CI (`test_install_retired_files.py:49-53`, no `fetch-tags`); hash check is the prep PR's job. |
| X-001 | L2 | V3/NEW/NEW | same as C-005 | H | unanimous | 80 | See C-005. |
| X-002 | L3 | V1/V2/V2 | unchanged | V2 (one go) | unanimous | 85 | See C-006. |
| X-003 | L3 | V3/V3/V3 | unchanged | V3 (create, check, push) | unanimous | 90 | V1 contradicts itself on this point (quant.md V1 item 1, lines 109 and 158). |
| X-004 | L3 | V3/V3/V1 | unchanged | V3 | majority | 85 | See C-011. |
| X-005 | L2 | V2/V2/V3 | unchanged | V2 (no `WOULD` dry run; `--check` runs the real read half) | unanimous (same substance) | 85 | A `WOULD` line has placeholder shas and proves nothing about GitHub. |
| X-006 | L1 | V2/V2/V3 | unchanged | V2 (keep 9 headings) | unanimous (same substance) | 85 | See S-003. |
| X-007 | L2 | V1/V3/V3 | A1, A2, A3 converge on "result lines shown, not non-waivable" | H (G5 and G7 result lines in the record, shown at the go prompt) | unanimous | 80 | v6.0.0: the owner accepted a failed G5 (ENR-H:59); the skill shows, never re-judges. |
| X-008 | L3 | V1/V2/V1 | unchanged | V1 and V2 (`git show <merge-sha>:docs/releases/vX.Y.Z.md`) | unanimous | 90 | V3 reads the working tree while its own prep check uses a detached checkout (X-008). |
| X-009 | L2 | V2/V2/V2 | unchanged | V2 (the skill checks and never edits) | unanimous | 90 | A `prep` mode duplicates page Step 2 plus `/sc:pr-submit`. |
| X-010 | L2 | NEW/V3/V3 | A3: full shas; A2: subset of `fixes` | V3 (list of full commit shas) | majority | 75 | Shas let `git show --name-only` derive the file set; an unknown sha errors out and stops. |
| A-001 | L2 | V2/V2/NEW | QUALIFY by all | V2 (ask the owner; no `--no-tag` mode) | unanimous (same substance) | 80 | Six untagged promotions since v6.1.0 (PRs 854, 856, 876, 911, 1229, 1248); owner question in the merged output. |
| A-002 | L3 | V2/V1/NEW | QUALIFY by all | all (fail closed on a missing approval; owner confirms a second approver account) | unanimous (same substance) | 80 | Which accounts can approve is UNVERIFIED; `REVIEW` and `SETTINGS` will both fire on the first real run (R2-A3). |
| A-003 | L3 | V2/V2/NEW | QUALIFY by all | V2 (ask brief 2 to run the ancestry check at promotion; skip the start refusal once `state` is past `NO_PR`) | unanimous (same substance) | 80 | A refusal after a whole test cycle is expensive; a resumed run after the merge would otherwise refuse itself. |
| A-004 | L3 | V2/V3/NEW | QUALIFY by all, with "no check listed is no-go" | V3 (`CHECKS` stop) with V2's note that tests marked `requires_tag` are not covered by a green PR run | unanimous (same substance) | 80 | `test.yml:3-8` gives the release PR a run; STAGING gets none until brief 1 adds the trigger. |
| A-005 | L3 | V1/V3/NEW | ACCEPT or QUALIFY by all | V3 (pin from the record; fresh `git ls-remote`; never `--delete-branch`) | unanimous (same substance) | 80 | `dismiss_stale_reviews_on_push` is true (`protect-master.json`); STAGING needs a `deletion` rule from brief 1. |

## Tally

- Counted points: 36 (S 5 + C 16 + X 10 + A 5).
- Unanimous (same winner or same substance): 28.
- Majority only: 8 (C-002, C-003, C-008, C-009, C-011, C-012, X-004, X-010). In C-002, C-008, C-009, C-012 and X-010 the third advocate (mostly advocate 1, who spoke first) did not answer the final form; in C-003, C-011 and X-004 the dissent is a close second.
- Split with no majority: 0.
- Taxonomy coverage: L1 2 points (S-003, X-006), L2 17, L3 17; every level debated in Round 1 and Round 2.
- Debate performance for the tiebreaker (points won, by the Winner column): V2 18 (+ X-008 shared with V1), V3 8, V1 1 (C-003; + X-008 shared), hybrid H 6 (S-002, C-005, X-001, X-007, C-008, C-009), all variants equal 2 (C-004, A-002). Total 36.
