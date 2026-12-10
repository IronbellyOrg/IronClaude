# Merge log: post-release update spec

## Metadata

| Field | Value |
|---|---|
| Base | `variant-2-sonnet-refactorer.md` (150 lines) |
| Plan | `refactor-plan.md` (P1 to P16, plus the "Changes NOT Being Made" table) |
| Output | `.dev/brainstorms/20261210-post-release-update/adversarial/merged-output.md` (318 lines, about 255 non-blank; target was about 230 to 300, so it is over by about 6 percent) |
| Executor | merge-executor (Step 5 of the adversarial pipeline) |
| Changes planned | 16 (P1 to P16) |
| Changes applied | 16 |
| Status | Applied with 2 plan conflicts flagged (see "Plan conflicts and additions"); no item failed or was skipped |
| Timestamp | 2026-12-10T17:35:12Z |

## Applied changes

| Item | Result | Target in the merged output | Note |
|---|---|---|---|
| P1 | Applied | D2 (Reason), D5 (Reversal) | The sentence "Nobody asked for them in two of three runs" is replaced by the plan's wording; D5 gets a reversal line |
| P2 | Applied | D4b; section 3 row 1; section 6 test 1 | Final wording quoted as a text block. The clause "if only longer names start with it, say so and STOP; never pick one" comes from Round 2 advocate 1, which the plan names as the source |
| P3 | Applied | D4a | Text block quoted exactly; no "nothing was written" claim |
| P4 | Applied | D4b; section 3 row 1 | One new line after the Anchor paragraph; the paragraph itself is not edited |
| P5 | Applied | D4c; section 3 row 1 (L76, L95, L99) | The label `Detect previous release tag` and the field name `previous_tag` are kept, so the test can still find the line by prefix |
| P6 | Applied | D4c (Companion edits); section 3 row 3 (L14) | |
| P7 | Applied | D2 (Old data); section 3 rows 3 and 14 | |
| P8 | Applied | D4a; section 3 row 1 (L71, L73, L303) | |
| P9 | Applied | Section 6 (five tests, test_cli_install edit, keep-one-line rule); section 3 rows 8 and 9 | Test names taken from Round 2 advocate 1 |
| P10 | Applied | Section 6 (sweep, two tiers, scope, exceptions); section 11 INV-021 | Regexes identical to the plan; the en dash and arrow are written as `\N{EN DASH}` and `\N{RIGHTWARDS ARROW}` |
| P11 | Applied | Section 3 rows 1 (L159, L305), 6 (L73 to 74 inside L64 to 75), 7 (L77), 10 (row 353 tokens), 12 (S13 text), 13 (commands.md L471, L484) | |
| P12 | Applied | Section 3 row 10; section 6 (routing row); section 7 (`cmp`) | |
| P13 | Applied | Section 8 | Five checks, for the PR body |
| P14 | Applied | Section 10 | Five questions, each with a recommendation and one line per answer |
| P15 | Applied | Section 5 | See the file-list note under "Plan conflicts and additions" |
| P16 | Applied | Section 9 | Every item of P16 and of the NOT-being-made table has a row with a trigger; a few small items share a row |

## Plan conflicts and additions (for the orchestrator to confirm)

| # | What | How the merge handled it |
|---|---|---|
| 1 | P7 requires the AD Step 5 sentence to name `D_user_e2e_guides`, `E_sysop_e2e_guides` and `sysop_guide`; the P10 sweep (tier one for the key names, tier two for "sysop") would flag that same sentence in `additive-diff.md` | Kept both items and added one named exception in section 6: the sweep skips lines of `additive-diff.md` that contain `D_user_e2e_guides`. Not decided by the plan; needs the plan author's confirmation |
| 2 | P10 tier two (`[Ss]ysop`, `and/or E`, `A/D`) and tier one (`five workstreams`) hit lines the plan's file list did not name: `additive-diff.md` L14, L16, L27; `post-release-report.md` L18; `commands/post-release.md` L40 (found by running the patterns over the files in this merge) | Added to section 3 as edits marked "(P10)": the word "sysop" becomes "operator" in the three AD lines and drops from the report example; CMD L40 "five" becomes "three". Listed in section 12 for confirmation |
| 3 | P15 says piece 2's file list is "short by eight files" and then names nine items, three of which piece 2 already lists (report template, routing fixture, HOW-WE-WORK) | Section 5 uses piece 2's list as re-read (`release-testing design.md:230`, 8 files) and names the 8 files it lacks (command, additive-diff, golden-rule-evidence, manifest template, commands.md, test_cli_install, the new tests, CHANGELOG), plus HOW-WE-WORK row 353 |
| 4 | The base's L41 text "merges the tag back" is imprecise (the merge-back merges the release branch) | Section 3 row 1 says "then merges the release back into the default branch"; no branch name typed. A wording fix, not a plan item |
| 5 | The base claimed SKILL.md goes from 354 to about 344 lines; base-selection.md found that unsupported | Section 3 gives about 350 (five deleted lines plus the L189 blank line, two added lines for the new Wave 1 paragraph); marked as an estimate |
| 6 | The base cited `guide_phrases` at L238; base-selection.md says L237 | Section 3 row 12 cites L237, which was re-read (`routing_refresh_cases.json:237`) |
| 7 | The merged output is 318 lines against a target of about 230 to 300 | Not cut further: the plan requires 26 INV rows, 16 edit rows and a triggers table; blank lines before provenance comments were already removed |

## Validation results

| Check | Result | Evidence |
|---|---|---|
| Heading levels have no gaps | PASS | One H1; H2 for sections 1 to 12; H3 for D1 to D5; H4 for D4a to D4c under D4 (heading list printed by the check script) |
| Every internal reference resolves | PASS | D1 to D5 and D4a to D4c each have one heading; Q1 to Q5 resolve to the numbered questions of section 10 (stated in its first line); "section N" mentions go from 2 to 12, all exist; "Section 10" in section 5 means piece 2's own section 10 on purpose; P1 to P16 are the plan's items |
| All 26 INV ids accounted for in section 11 | PASS | Each of INV-001 to INV-026 appears in section 11 (INV-012 with 013 and INV-025 with 026 share a row). Split: 14 adopted (001, 002, 004, 005, 007, 008, 010, 014, 016, 017, 018, 019, 020, 021), 1 adopted in part (003), 1 addressed and adopted into section 7 (022), 3 left out (006, 011, 015), 1 owner question (024), 6 addressed with no action (009, 012, 013, 023, 025, 026) |
| No new contradiction against the plan | PASS with the conflicts above | Conflicts 1 and 2 are inside the plan itself (P7 against P10; P10 against its file list); the merge kept every plan item and flagged both. No other plan item is contradicted |
| No em dash, en dash or arrow in either output | PASS | `grep -P` for U+2014, U+2013, U+2192 and U+2190 found nothing in the merged output (one first draft had literal characters in the sweep regex; replaced by `\N{...}` escapes) |
| Frontmatter and sections | PASS | title, type, status, created, source, base are present; sections 1 to 12 present; 18 provenance comments; no leftover placeholder or sentinel |
| Every file path and line number in the edit list was re-read in this merge | PASS, with exceptions below | Full reads: SKILL.md, the command, `additive-diff.md`, `golden-rule-evidence.md`, both templates, `test_post_release_base_branch.py`, CHANGELOG head. Targeted reads or greps: playbook L3, L12 to 13, L40, L114, L126 (134 lines by `wc -l`); `test_cli_install.py:210 to 229`; `commands.md:471,484`; `HOW-WE-WORK.md` L237 and L353 (token hits only; the L353 line is too long to print); `routing_refresh_cases.json:227,234,237`; `test_routing_refresh.py:172`; `test_worker_contract.py:2814 to 2837` and `3390 to 3411`; `test_how_we_work_routing_table.py:600 to 621`; `release-procedure.md:183 to 202`; `Makefile:109 to 128,166,178`; `post_release_command_contract.yaml` PRC2; `docs/testing/v6.0.0/README.md:5`; sibling designs at the cited lines (release 74, 116 to 130, 202, 211 to 217, 272, 286 to 306; release-testing 145 and 224 to 233; identity 117 to 126) |
| Cited but not re-read | OPEN | PR 1258 and v5.0.0 and v6.0.0 manifest values (the lead's reads, per the plan); the plan's `cmp` result and the six S13 phrases in row 353 (the lead and the probe); `tests/commands/test_routing_plugin_parity.py` (its existence was checked, its content was not read); the meaning of the one "release gate" hit in `WORKER-CONTRACT.md`; `-k S13` and every test command were not run |

## Summary

| Measure | Count |
|---|---|
| Planned | 16 |
| Applied | 16 |
| Failed | 0 |
| Skipped | 0 |
| Plan conflicts flagged | 2 (items 1 and 2 above), plus 5 notes |

Nothing was committed, nothing was run beyond read-only `grep`, `wc` and `date`, and no file other than `merged-output.md` and this log was written.

## Lead review after the merge (2026-12-10T17:50:00Z)

| # | Finding | Action |
|---|---|---|
| 1 | Plan conflict 2 above: the merge renamed the audience word "sysop" to "operator" in `additive-diff.md` L14, L16, L27 and dropped "no sysop surface" from the report example, only because the plan's broad sweep token `[Ss]ysop` hit those lines. Those are audience words, not workstream E, so the edits were scope creep | Removed from `merged-output.md` section 3 (rows 1, 3, 6); the tier-two sweep token narrowed to `[Ss]ysop[- ](?:guides?\|surface\|facing\|only)` in section 6; `refactor-plan.md` P10 corrected the same way |
| 2 | Sibling design line numbers drifted by about three lines since the first read (release-testing: row H1 at line 145, section 10 at line 226) | Checked: the cites in the merged output match the current files; section 12 now says to cite by section and row text |
| 3 | Plan conflict 1 (Step 5 sentence versus the sweep) | Accepted: one named exception in section 6 |
