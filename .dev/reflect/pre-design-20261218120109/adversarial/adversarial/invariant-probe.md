# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: one read-only agent (sonnet class, not an advocate), given the emerging consensus M1-M11 and the Round 1 and Round 2 transcripts. Evidence cells are condensed from its report; its full text is reproduced in `debate-transcript.md`, section "Round 2.5".

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Fixing M1 to M6 alone leaves a plan whose Task 6 acceptance (`tests/skills/test_release_testing_protocol.py` passes) can be met | UNADDRESSED | HIGH | `test_release_testing_protocol.py:56-60` (`CODE_FILES = (*SCRIPTS, *LIBRARIES)`), plan line 111 adds `build-template` to `SCRIPTS`; `:936-937` `for name, own in refusal_tokens().items(): assert own, name`; `refusal_tokens()` (`:197-209`) only counts `refuse <token>` and `printf 'REFUSE <token>`; spec `source.md:80` says the new script prints no REFUSE line and adds no token; plan line 111 does not list this test change; acceptance at plan line 114 requires the file to pass. Enumeration: every use of SCRIPTS, CODE_FILES and LIBRARIES in that file; only `:936-937` breaks. Orchestrator re-read lines 56-60, 197-209, 925-937 and source.md:80: confirmed |
| INV-002 | guard_conditions | M8 (Task 9 conditional edit of `install_skill.py`) is live or dead | ADDRESSED | LOW | Verdict of the fault-finder: dead, so Medium. `src/superclaude/cli/install_skill.py:52` is `shutil.copytree(skill_source, skill_target)`; `test_release_testing_e2e_install.py:821-824` calls it; no plugin mirror; the wording is still a standing out-of-set permission and needs one clause ("stop and report"). Orchestrator re-read `install_skill.py:50-53`: confirmed |
| INV-003 | guard_conditions | M11 (role-argument text) is real and covers only SKILL.md:71 and :158 | UNADDRESSED | MEDIUM | Real, Medium. Conflicting text is at `SKILL.md:17`, `:71`, `:158`; the same bullet is at `src/superclaude/commands/release-testing.md:60` and `test_release_testing_command.py:173-182` requires equal bullet lists, so a fix has to reach the command file; `SKILL.md:40` and `common.sh` header lines 2 and 9 say "three scripts". No test pins these sentences. Orchestrator re-read SKILL.md:17, :71, :158 and release-testing.md:60: confirmed |
| INV-004 | interaction_effects | M2, M4 and M5 can each be fixed by reordering tasks or moving a test | UNADDRESSED | MEDIUM | Task 6 and Task 7 cannot be reordered (Task 7 text test needs the Task 6 `SKILL.md` rule, plan line 126). M5 fix: move the `refs/run.md:31` edit into Task 6, or scope the new text test to `SKILL.md` in Task 6 and widen it in Task 7. M4 fix must change the Task 5 acceptance wording and say which file holds test 3. M2 and M3 fixes edit the same Task 3 test list. Task 8 depends only on Task 6 but its acceptance runs the protocol tests (plan line 142) |
| INV-005 | state_variables | The repeat guard in `parse_flags` starts clean on every call | UNADDRESSED | MEDIUM | Plan line 30 and spec 3.3 name a "string of flag names already seen" beside the global `NO_REPEAT` but do not say it is reset at the start of `parse_flags`; Task 1 tests call `parse_flags` several times in one subprocess (plan line 32); `common.sh:84-87` has no such reset today. Not independently verified by the orchestrator; carried as a warning |
| INV-006 | count_divergence | The line numbers and counts the plan relies on are right | ADDRESSED | LOW | `common.sh` lines 52, 84, 89, 102, 156, 189; `a6-baseline.md:27-29` vs `common.sh:239`, `:243`, `:249`; `parse_flags` call lines in the three scripts; dispatcher arms 3+3+4 = 10 (11 with `run`); `run.md:31`, `SKILL.md:44, 48, 51-55, 64, 78-80, 100`; test lines named in plan line 111 |
| INV-007 | count_divergence | `HOW-WE-WORK.md:308` is handled by the rule "change only if it holds the same option list" | UNADDRESSED | LOW | `src/superclaude/core/HOW-WE-WORK.md:308` names the options in prose ("with optional `--commit <sha>` and `--team <path>`"), not the bracket list of line 239, so the plan's condition is ambiguous; no test pins either line; the plugin copy has the same lines |
| INV-008 | collection_boundaries | The `Depends on` lines match what each task needs and the tasks before Task 6 stay green | ADDRESSED | LOW | `test_files_table_names_every_file_and_every_named_path_exists` (`:568-573`) is red during Tasks 2-5 but no acceptance of those tasks runs it; Task 9 depends on Task 7, Task 10 on Task 8; empty-list and single-run cases are in the plan's test lists |
| INV-009 | sufficiency_challenge | The Blocking and Medium grades are consistent with the grading rule | UNADDRESSED | LOW | M1-M6 are unpassable or missing, so Blocking; M7, M10, M11 have no check pinning the text; M9 caveat: "none of the three default strings" (plan line 58) is passable only as a word-level check (`test_release_testing_promote.py:506-510` uses `\bmain\b`); wording only: plan line 40 "common.sh contains no jq check" is false as written (`common.sh:209`, `:227` use jq), it means none added |
| INV-010 | guard_conditions | Folder-wide script scans from other test files accept `build-template.sh` | ADDRESSED | LOW | `test_release_testing_promote.py:497-536` scans every file in `scripts/` for `\bmain\b`, `origin/...`, banned flags, `branch-roles`, `.github/`, `src/superclaude/skills`, dashes; a header comment naming `.github/workflows/...` would fail; Task 9's glob run catches it |
| INV-011 | state_variables | The fake `gh` can sleep, and `timeout` can be hidden from PATH, without changing the harness | UNADDRESSED | LOW | `release_testing_fakes.py:121-122` runs `resp["run"]` commands before answering, so a sleeping fake needs no change; `ScratchRepo.env()` (`:430-437`) always puts `/usr/bin:/bin` on PATH where GNU `timeout` lives, so the hidden-`timeout` case needs a custom PATH the plan does not describe |

## Summary

- **Total findings**: 11
- **ADDRESSED**: 4 (INV-002, INV-006, INV-008, INV-010)
- **UNADDRESSED**: 7
  - HIGH: 1 (INV-001)
  - MEDIUM: 3 (INV-003, INV-004, INV-005)
  - LOW: 3 (INV-007, INV-009, INV-011)

(The fault-finder's own summary line said "LOW 7"; that counted all LOW entries, ADDRESSED and UNADDRESSED. The counts above are for UNADDRESSED entries only, as the artifact template asks.)

## Gate outcome (invariant_probe_gate)

CONVERGENCE BLOCKED: 1 HIGH-severity UNADDRESSED invariant detected.
Blocking items: INV-001.
Handling at `--depth standard` (no Round 3 exists): the orchestrator verified INV-001 against the repository (see evidence cell), carried it into the merged review as finding MR-7 (Blocking (Decision)), and lists it in `unaddressed_invariants` of the return contract because no advocate debated it. INV-003 is carried as MR-12 (Medium). INV-002 settles the grade of MR-9 (Medium). INV-004 is carried as fix guidance in `refactor-plan.md`. MEDIUM item INV-005 and LOW items INV-007, INV-009, INV-011 are logged as warnings and are not promoted to findings.
