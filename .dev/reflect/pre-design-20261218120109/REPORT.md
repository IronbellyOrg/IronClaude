# Reflection report (UC-1, pre-execution, Tier 2)

- Mode: pre. Spec: `.dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md`. Tasklist: `.dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md`.
- Tier reached: 2 (parse-density guard: 42 inferred requirement rows, 0 parsed; `coverage_degraded: parsed-sparse`). Engine: panel (sonnet t5a-1 analyzer, haiku t5b-1 qa), calibrator opus, merge by `sc-adversarial-protocol` (convergence 0.958, status partial because INV-001 was found after the last debate round).
- Verdict: FAIL. Blocking 8 (Missing 1, Decision 7), Medium 5, Note 0. `finding_counts: {blocking: 8, label_high: 0, medium: 5, note: 0}`.
- Coverage: `coverage_pct` null (no parsed ids); `coverage_pct_union` 0.9048 (38 of 42 inferred rows matched by containment; INF-007, INF-008, INF-009 and INF-031 unmapped by arithmetic, covered in different words by Tasks 3, 1, 1 and 8); `S_dev_density` 0.0952.
- Degraded notes: executor class unresolved (`executor_class_resolved: false`); single vendor ensemble (`t2_vendor_diversity: single`); the haiku reviewer's self-report named a different vendor (`identity_mismatch_suspected: true`); codegraph does not index the shell and markdown files under review (graph:empty).
- Evidence validator: ran (agent). One citation dropped (`SKILL.md:17` under MR-12: it only defines the shorthand ROLES). One drop reason was found false and its item reinstated as MR-13 below. INV-005 and INV-009 each carry one overreaching sub-citation (noted in their lines).

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (sonnet:analyzer) -->
<!-- Merge date: 2026-12-18 -->

# Merged review of the release-testing build-template plan

- Plan: `.dev/tasks/to-do/TASK-WF-design-20261218-115633/TASK-WF-design-20261218-115633.md` (cited below as "plan:<line>")
- Spec: `.dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md` (cited below as "source.md:<line>")
- Source cards: Variant 1 (`variant-1-original.md`, reviewer-1, sonnet:analyzer, the base) and Variant 2 (`variant-2-original.md`, reviewer-2, haiku:qa)
- Grading rule: a finding is Blocking (Decision) when correcting the text would change a named decision, behavior, required output or acceptance check, or its stated reason is false or unsupported; Blocking (Missing) when a required deliverable or behavior named by the spec is absent in substance; Blocking (Safety) when following the plan would lose or expose data or a secret, break a safety boundary or act outside the declared scope; Medium when it is a real weakness that blocks nothing above; Note when it is form only.

## Merged findings

<!-- Source: Base (original, modified) - Variant 1 F4 merged with Variant 2 F1 per Change 1 (C-001) -->
### MR-1
- **Merges**: V1.F4 + V2.F1 (same defect)
- **Grade**: Blocking (Missing)
- **Claim**: The spec's regression gate (full `uv run pytest`, `make lint`, `make verify-sync`, and comparison of full-suite failures with a clean `origin/integration` checkout) is in no task; the last acceptance checks run only per-file tests and `make verify-sync`.
- **Evidence**: `.dev/tasks/to-do/TASK-WF-design-20261218-115633/source.md:198`; plan:165-169, plan:155-157
- **Debate evidence**: C-001, raised by both cards with the same grade, agreed by both advocates in both rounds; a grep of the plan finds no lint, full-suite or clean-checkout step.

<!-- Source: Base (original) - Variant 1 F1 kept per Change 5 (C-002, X-004) -->
### MR-2
- **Merges**: V1.F1
- **Grade**: Blocking (Decision)
- **Claim**: Task 2's interim `cmd_run` makes no `gh` call (it prints `TEMPLATE_BUILD uncertain ...` and exits 1), but Task 2 also requires tests that need a `gh` call (timeout hidden still reaches its first `gh` call; a sleeping fake `gh` counted as a failed read) and an empty `gh` call log, so its acceptance cannot pass.
- **Evidence**: plan:51, 53, 55-60
- **Debate evidence**: C-002 and X-004: both advocates re-checked the plan lines; Variant 2's card did not raise it (an omission, not an approval).
- **Fix**: move those two tests to Task 3 or Task 4, or let the interim body make a `gh` read.

<!-- Source: Base (original, modified) - Variant 1 F2 with the claim narrowed per Change 5 (C-003); the clause "the script never dispatches" dropped (D-3) -->
### MR-3
- **Merges**: V1.F2 (claim narrowed)
- **Grade**: Blocking (Decision)
- **Claim**: Task 3's scan applies the version proof to every finished successful run and lists `version_missing` and `version_mismatch` cases next to "runs whose logs prove another commit give no resume", so a log for another commit is both a mismatch and a normal-dispatch case (spec test 8), and what the scan does after a non-proving log is undefined.
- **Evidence**: plan:66, 68; source.md:85, 183, 185
- **Debate evidence**: C-003: both advocates agree it is real. The card's clause "the script never dispatches" was dropped by both because the plan never says the call ends there; the grade stays because correcting the test list and the fall-through changes the named scan behavior and the acceptance tests.
- **Fix**: in the scan a log that is not proof means skip to the next run; move the judge-path cases to Task 4.

<!-- Source: Variant 2 F2 (Task 5 half), incorporated per Change 2 (C-005, X-002) -->
### MR-4
- **Merges**: V2.F2 (Task 5 half)
- **Grade**: Blocking (Decision)
- **Claim**: Task 5's acceptance requires every design test case (1 to 10, 8b, 8c) to be present and passing, but the default-value test (design test 3) is written in Task 6 when the `SKILL.md` parameter table exists.
- **Evidence**: plan:82, 99, 111; source.md:180
- **Debate evidence**: C-005 and X-002: both advocates verified it. Variant 1's card missed it, and its claim that test 3 is in no task (F6) is wrong on that point: the test is present but late.
- **Fix**: change Task 5's wording and say which file holds test 3.

<!-- Source: Variant 2 F2 (Task 6 half), incorporated per Change 2 (C-005) -->
### MR-5
- **Merges**: V2.F2 (Task 6 half)
- **Grade**: Blocking (Decision)
- **Claim**: Task 6's acceptance requires the protocol tests to pass with a new test that no text file holds `gh workflow run` or `coder update`, but `refs/run.md:31` holds both until Task 7 edits it, and Task 6 also removes the old exemption for that line.
- **Evidence**: plan:111, 114, 122-124; `src/superclaude/skills/sc-release-testing-protocol/refs/run.md:31`; `tests/skills/test_release_testing_protocol.py:143-145, 1218-1229`
- **Debate evidence**: C-005: both advocates re-read the test helper (`text_files()` includes `RUN_MD`; the exemption sits at `:1225`) and agreed to keep this as its own finding because the task and the fix differ from MR-4.
- **Fix**: move the `run.md:31` edit into Task 6, or scope the Task 6 test to `SKILL.md` and widen it in Task 7 (swapping Tasks 6 and 7 is impossible, plan:126).

<!-- Source: Base (original, modified) - Variant 1 F5 with the grade raised from Medium per Change 3 (C-007, X-003) -->
### MR-6
- **Merges**: V1.F5 (grade raised from Medium)
- **Grade**: Blocking (Decision)
- **Claim**: Task 6 backticks `CODER_REPO`, `CODER_WORKFLOW` and `CODER_REF` in `SKILL.md`, but the existing line-word test treats any backticked all-capital word that is not in `NOT_OUTPUT` as a word a script prints, and the script prints none of them; the plan's changed-test list omits the `NOT_OUTPUT` change while Task 6's acceptance requires that test to pass.
- **Evidence**: plan:109, 111, 115; `tests/skills/test_release_testing_protocol.py:81-93, 991-1019`
- **Debate evidence**: C-007 and X-003: the card graded it Medium although its own category was unpassable-check, the same class as MR-2; both advocates raised it to Blocking (Decision) in Round 1 and re-verified it in Round 2.

<!-- Source: Incorporated from the debate, Round 2.5 invariant probe INV-001, per Change 4 (no card finding) -->
### MR-7
- **Merges**: none (found in the Round 2.5 invariant probe, INV-001)
- **Grade**: Blocking (Decision)
- **Claim**: Task 6 adds `build-template` to `SCRIPTS` in the protocol test, but that file asserts every code file has at least one refusal token (it counts only `refuse <token>` and `printf 'REFUSE <token>`), while the spec says the new script prints no REFUSE line; the plan's changed-test list omits this and Task 6's acceptance needs the file to pass.
- **Evidence**: plan:111, 114; `tests/skills/test_release_testing_protocol.py:56-60, 197-209, 936-937`; source.md:80
- **Debate evidence**: no advocate debated this finding. The fault-finder found it by the sufficiency challenge and the orchestrator re-read the cited lines and confirmed them. Same class as MR-6.

<!-- Source: Base (original, modified) - Variant 1 F3 with the grade lowered from Blocking (Decision) per Change 6 (C-004) -->
### MR-8
- **Merges**: V1.F3 (grade lowered from Blocking (Decision))
- **Grade**: Medium
- **Claim**: The reaction row `PROMOTED | Go to Wave 2` (`SKILL.md:100`) is not edited although Wave 1 step (e) now follows `PROMOTED`, so the table can be read as saying Wave 2 comes next.
- **Evidence**: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:100, 59`; source.md:18; plan:109
- **Debate evidence**: C-004: the Variant 1 advocate argued Blocking (fallback Medium) in Round 1 and moved to Medium in Round 2; the Variant 2 advocate said Medium throughout. `SKILL.md:59` says a wave is over only when its Ends when cell is true and the planned cell requires the launch, so the build does not vanish; no test pins the row text; the fix is a one-row reword.

<!-- Source: Variant 2 F3 with the grade lowered from Blocking (Safety) per Change 7 (C-006, INV-002) -->
### MR-9
- **Merges**: V2.F3 (grade lowered from Blocking (Safety))
- **Grade**: Medium
- **Claim**: Task 9 says that if the installer does not copy the whole skill folder the executor should read `src/superclaude/cli/install_skill.py` and fix it, a standing permission to edit a file outside the spec's allowed file set; the condition cannot fire today.
- **Evidence**: plan:152; source.md:200-202; `src/superclaude/cli/install_skill.py:52`
- **Debate evidence**: C-006, the only point the advocates did not agree. Variant 1 advocate (Round 2) and the fault-finder (INV-002): Medium, because `install_skill.py:52` is `shutil.copytree` of the whole folder and the install test calls it (`tests/skills/test_release_testing_e2e_install.py:821-824`), so following the plan never acts outside the scope. Variant 2 advocate: Blocking (Decision), because replacing "fix" with "stop and report" changes a named conditional behavior. The orchestrator graded it Medium: the Safety limb needs an act outside the scope and the Decision limb needs a change in what is done or accepted, and neither happens while the condition is dead.
- **Fix**: one clause, "stop and report".

<!-- Source: Base (original, modified) - Variant 1 F6 narrowed per Change 8 (C-008); the test-3 limb dropped (D-4) -->
### MR-10
- **Merges**: V1.F6 (narrowed)
- **Grade**: Medium
- **Claim**: Two spec tests are not in any task's own test list: the check that the script text holds none of the three default strings is only an acceptance bullet of Task 2, and spec test 10 (skill text states none of the bound numbers) is reached only by Task 5's catch-all.
- **Evidence**: plan:58, 99, 111; source.md:180, 189
- **Debate evidence**: C-008: both advocates agree on Medium. The card's other claim, that the default-table test is in no task, is false (plan:82, 111) and was dropped. Caveat from the probe (INV-009): the default-string check is passable only as a word-level check.

<!-- Source: Base (original) - Variant 1 F7 kept per Change 8 (C-009, X-001) -->
### MR-11
- **Merges**: V1.F7
- **Grade**: Medium
- **Claim**: `docs/developer-guide/release-pipeline.md:107` says "Three scripts ... All three take the three role values"; it becomes false with a fourth script that takes none, and the file is outside the spec's allowed set, so plan and spec both leave it stale.
- **Evidence**: `docs/developer-guide/release-pipeline.md:107`; source.md:44, 202
- **Debate evidence**: C-009 and X-001: both advocates grade Medium and treat it as a spec-level follow-up, not a plan edit (an edit would breach the allowed set); there is no contradiction with MR-9.

<!-- Source: Incorporated from the debate, Round 2 addition by the Variant 2 advocate, confirmed by the fault-finder (INV-003), per Change 8 (no card finding) -->
### MR-12
- **Merges**: none (raised by the Variant 2 advocate in Round 2, confirmed by the fault-finder, INV-003)
- **Grade**: Medium
- **Claim**: `SKILL.md` still says every script command takes the three role values, and the command file repeats the bullet, but `build-template.sh` takes no role flags, so the skill text contradicts its own step (e) command.
- **Evidence**: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:17, 71, 158`; `src/superclaude/commands/release-testing.md:60`; source.md:44; plan:51, 111
- **Debate evidence**: the fault-finder confirmed it is real; no test pins these sentences, so Medium; a fix to the skill bullet must also reach the command file because the parity test (`tests/commands/test_release_testing_command.py:173-182`) needs equal bullets.

## Dropped as not real

<!-- Source: Incorporated from the debate per Change 9 (C-010, C-011) and Change 5 (D-3, D-4) -->
- **D-1**: V1.F8 (Task 6 acceptance omits the command test whose parity check stays red until Task 8). Reason: no acceptance check before Task 8 runs the command test (plan:114, 129, 142), so nothing is unpassable; both advocates agreed to drop it (C-010).
- **D-2**: V2.F4 (the coverage matrix omits requirement-bearing spans). Reason: the matrix is a reflect-run artifact, not the plan or the spec, and neither requires it; a weakness in it is not a finding about the plan; both advocates agreed to drop it (C-011, A-006).
- **D-3**: The clause "the script never dispatches" inside V1.F2. Reason: the plan never says the call ends after a mismatch; both advocates dropped the overstatement (the narrowed finding is MR-3).
- **D-4**: The claim inside V1.F6 that spec test 3's default-table test is in no task. Reason: plan:82 and 111 carry that test in Task 6 (the real defect is its lateness, MR-4).

## Warnings not promoted to findings

<!-- Source: Incorporated from the debate, Round 2.5 invariant probe, per Change 10 -->
- **INV-005** (Medium, not verified by the orchestrator): the repeat guard in `parse_flags` may not start clean on every call; plan:30 and spec 3.3 name a "string of flag names already seen" beside the global `NO_REPEAT` but do not say it is reset at the start of `parse_flags`, and Task 1 tests call `parse_flags` several times in one subprocess (plan:32); `common.sh:84-87` has no such reset today.
- **INV-007** (Low): `src/superclaude/core/HOW-WE-WORK.md:308` names the options in prose, not the bracket list of line 239, so the plan's rule "change only if it holds the same option list" is ambiguous; no test pins either line.
- **INV-009** (Low): "none of the three default strings" (plan:58) is passable only as a word-level check (`test_release_testing_promote.py:506-510` uses `\bmain\b`); also plan:40 "common.sh contains no jq check" is false as written (`common.sh:209`, `:227` use jq), and means none added.
- **INV-011** (Low): the fake `gh` can sleep without a harness change (`release_testing_fakes.py:121-122`), but `ScratchRepo.env()` (`:430-437`) always puts `/usr/bin:/bin` on PATH where GNU `timeout` lives, so the hidden-`timeout` case needs a custom PATH the plan does not describe.

## Counts

<!-- Source: Incorporated from the debate per Change 10 -->
- Blocking 7 (Missing 1, Decision 6, Safety 0)
- Medium 5
- Note 0
- Total 12

## Evidence-validator corrections (applied after the merge)

### MR-13 (D-1 reinstated)
- **Merges**: V1.F8 (reinstated; the drop reason D-1 was false)
- **Grade**: Blocking (Decision)
- **Claim**: Task 6 rewords the Will Do and Will Not Do bullets of `SKILL.md` and Task 6 and Task 7 acceptance run the protocol test file, whose test `test_will_not_do_of_skill_and_command_are_the_same_and_bar_product_edits` (`tests/skills/test_release_testing_protocol.py:1709-1716`) reads the command file and asserts equal bullets; the command file is edited only in Task 8, so that acceptance check cannot pass at Tasks 6 and 7. Same class as MR-2.
- **Evidence**: `tests/skills/test_release_testing_protocol.py:1709-1716`; plan:109, plan:114, plan:129, plan:133-137.
- **Debate evidence**: both advocates dropped it on the reason that nothing before Task 8 runs the command test; the evidence validator found the protocol-file test that reads `COMMAND_MD`, so the reason was false.

### Dropped citation
- MR-12: `src/superclaude/skills/sc-release-testing-protocol/SKILL.md:17` removed (it defines `ROLES` only); the finding stands on `SKILL.md:71`, `SKILL.md:158` and `src/superclaude/commands/release-testing.md:60`.

## Final counts after the validator

- Blocking 8 (Missing 1: MR-1; Decision 7: MR-2 to MR-7 and MR-13), Medium 5 (MR-8 to MR-12), Note 0.
- Route (`remediate.py route --blocking 8 --label-high 0 --medium 5`): regenerate (first review, more than six blocking findings).
