# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | guard_conditions | Every live session that needs the fake `gh`/`git` gets them first on its PATH; in the plan only G01 Step 13 and A5 Part 3 pass `--path-first ../bin`, so A5 Part 2 (Task 10) and G06 Step 5 (Task 9) would run the real, logged-in `gh` with permission prompts off, and Part 2's audit log would never exist (its grep exits 2, failing Task 10's `other writes exit=1`) | UNADDRESSED | HIGH | plan:143, :132, :121, :65; design.md:46; XC-cross-cutting.md:276, :285, :289; design.md:30; proof/typing-2.txt:28, :46 |
| INV-002 | collection_boundaries | Every Tier C setup ends with a `cd` into `/tmp`; G07 `cmd: issue`, G10 `cmd: cli-eval` and `cmd: validate-tests` make `S` with no `cd`, G14 has no setup block, and no rule covers them | UNADDRESSED | MEDIUM | G07-issue-pipeline.md:147, :150; G10-eval.md:56, :59, :90, :93; G14-specialist-agents.md:19-27; design.md:46; plan:65, :98, :143 |
| INV-003 | interaction_effects | The settings file `setup` writes affects no check; three checks expect `ls -A` of the session folder to print nothing and would see `.claude` | UNADDRESSED | MEDIUM | design.md:46, :30; plan:65; G07-issue-pipeline.md:158; G10-eval.md:67, :101 |
| INV-004 | sufficiency_challenge | Every live entry can be started with `open`; G01 Step 8 starts `claude` with `env -u CLAUDE_CONFIG_DIR HOME=/tmp/d05/home`, G09 Step 13 needs a real terminal, G15 Step 23 needs two sessions with different start values in one entry; plan line 21 allows a plain shell only for G17 Step 14 | UNADDRESSED | MEDIUM | G01-routing-help.md:152-156; D05:168, :171; G09-swarm.md:161; D14:13, :407; D09:441, :466; plan:15, :21, :67 |
| INV-005 | interaction_effects | Removing the stand-in and waiver route leaves no text pointing at them; `SKILL.md:104`'s failure clause ("run on the stand-in ... or stay MISSING for the owner's waiver") is not in Task 5's edit and no acceptance grep checks it | UNADDRESSED | MEDIUM | SKILL.md:104; plan:86, :89-91, :101, :111, :143 |
| INV-006 | collection_boundaries | Merging Tier C into the group row changes only Tier C; 16 rows become `Runner: live`, so `refs/run.md:12` makes their Tier A/B wait for the build, and on `LIVE not_ready` the whole row posts SKIP, discarding local Tier A/B results | UNADDRESSED | MEDIUM | common.sh:427-442; refs/run.md:12, :17; plan:24, :30, :86, :111 |
| INV-007 | count_divergence | Task 1's list of tests to update is complete; six more tests hard-code 5 rows or issue numbers 101-105 (`test_rows_rerun_finds_every_row_by_its_marker_and_creates_nothing`, `test_rows_ignores_a_lookalike_of_another_author_or_another_parent`, `test_rows_reads_a_paginated_sub_issue_list`, `test_rows_a_created_row_that_is_not_listed_is_an_orphan`, `test_rows_unset_counts_every_unset_line_and_exit_code_follows`, `test_rows_a_failed_view_is_an_unset_for_type_label_and_body`) | UNADDRESSED | MEDIUM | test_release_testing_file_tests.py:887, :1288, :1335, :1348, :1363, :1365, :1484-1486, :1529-1533; plan:30, :34 |
| INV-008 | state_variables | Each run starts with a clean `~/.claude`; live sessions now use the workspace's real home, which survives template moves and is shared by parallel groups; G15 Step 23 expects zero rows that Step 24 writes and cleanup does not remove | UNADDRESSED | MEDIUM | refs/helpers.md:36; design.md:30, :95; plan:22; G15-freshness-hooks.md:261, :287; D09:454, :476, :493-497 |
| INV-009 | guard_conditions | The two session-safety rules are enforced; `send`/`close` accept any handle and `ready` restarts with no open-terminal check; both rules are prose only and untested | UNADDRESSED | MEDIUM | design.md:49, :62, :95; plan:21, :22, :64, :68-69, :71 |
| INV-010 | state_variables | Each `setup` uses a new folder; A5 Part 2 and Part 3 both end in `$S/scratch` (re-registration, overwritten env and settings files untested) | UNADDRESSED | LOW | XC-cross-cutting.md:293; plan:143, :71; design.md:46 |
| INV-011 | state_variables | "Every variable that changed, never PATH" saves only step values; `PWD`, `OLDPWD`, `SECONDS`, `RANDOM`, `LINENO`, `_` leak into the saved files | UNADDRESSED | LOW | design.md:46; plan:65, :71 |
| INV-012 | interaction_effects | Only a failure exits non-zero; `exited` is the normal end of G17 Step 14 but exits 1 | UNADDRESSED | LOW | design.md:48, :52; plan:74, :98 |
| INV-013 | count_divergence | Task 4's tests support "every verb ends with one LIVE line"; they cover 4 of 6 verbs and 2 of 7 failure endings | UNADDRESSED | LOW | plan:63-71, :74 |
| INV-014 | count_divergence | `-k changelog` runs every changelog check; it misses `test_m7_every_heading_of_the_unreleased_section_follows_a_blank_line` (caught by a full-suite run) | ADDRESSED | LOW | plan:160; test_release_prep_runs_post_release.py:298-306 |
| INV-015 | sufficiency_challenge | Edits break only the named tests; `test_worker_contract.py` pins every `gh`/`git` write line under `src/superclaude/skills` by exact text (caught by a full-suite run) | ADDRESSED | LOW | test_worker_contract.py:3242-3306, :5229, :4846-4851; file-tests.sh:63-68 |
| INV-016 | guard_conditions | Only the promote test scans every script for branch words; two protocol tests scan every skill file for `integration`/`master`/`main` | UNADDRESSED | LOW | test_release_testing_protocol.py:135-140, :596, :608; test_release_testing_promote.py:448, :469-477; plan:74 |
| INV-017 | collection_boundaries | Task 10's A5 sentence still passes the A5 text check; it misses "with no session, the row stays MISSING" and "never SKIP and never PASS" | UNADDRESSED | LOW | plan:143; test_release_testing_step_files.py:53, :55, :146-152, :184-187 |
| INV-018 | state_variables | No candidate is in progress across the change; a parent filed before it carries 16 GnnC issues that `build_rows` treats as owner-added rows needing results | UNADDRESSED | LOW | record.sh:657-675; plan:24 |
| INV-019 | collection_boundaries | A merged row's Complexity reflects its work; G06 stays Simple while carrying live pr-submit sessions | UNADDRESSED | LOW | common.sh:425, :439; templates/catalogue.md:1; plan:30 |
| INV-020 | interaction_effects | Step files agree with "one fresh session per entry"; G12 says "Keep that session for ...", G01 and G06 say "start one live interactive session" | UNADDRESSED | LOW | G12-graph-context.md:98; G01-routing-help.md:125; G06-pr-git-closeout.md:175; plan:21, :98 |

## Summary

- **Total findings**: 20
- **ADDRESSED**: 2
- **UNADDRESSED**: 18
  - HIGH: 1 (INV-001)
  - MEDIUM: 8 (INV-002 to INV-009)
  - LOW: 9 (INV-010 to INV-013, INV-016 to INV-020)

CONVERGENCE BLOCKED: 1 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001
WARNING: 8 MEDIUM-severity UNADDRESSED invariant(s) detected: INV-002, INV-003, INV-004, INV-005, INV-006, INV-007, INV-008, INV-009
