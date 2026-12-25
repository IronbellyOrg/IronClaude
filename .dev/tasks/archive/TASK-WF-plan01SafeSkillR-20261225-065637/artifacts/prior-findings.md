# Reflect report (mode pre): plan TASK-WF-plan01SafeSkillR-20261225-061906

```yaml
contract_version: 1.9.0
status: partial   # the debate ended with one HIGH invariant item unaddressed (carried into the repair text of B3); no citation dropped
mode: pre
tier_reached: 2
confidence_calibrated: 0.79   # blind calibration of the Tier 1 card (the two reviewer cards were calibrated at 0.76 each)
citations_total: 71
citations_revalidated: 71
citations_dropped: 0   # zero dropped: flagged as unusual, see Grounding notes
citations_inferred: 0
citation_budget_policy: full_reread   # every citation was re-read although the total is above 20
coverage_degraded: parsed-sparse
```

Plan: `.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md`
Source: `.dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md`

## In plain words

Background: This is the review of the work plan for sub-issue 1799 (make the skill installer unable to delete anything outside a skill's own folder) before any code is written. Two independent reviewers read the plan against its source text and the code, and a structured debate merged their findings.
What each answer does: No answer needed. The verdict is FAIL with three blocking findings, and the workflow repairs those on a copy of the plan and reviews the repaired plan again without asking anyone.
Risks: The repair makes the plan stricter than its source in one place (what happens on Ctrl-C during the swap), and it adds one test. If the repair were skipped, the plan could be carried out as written and still let the installer delete the only copy of a user's skill in a rare case, and one of its safety tests would prove nothing.

## Verdict

FAIL (merged verdict, adversarial merge, 8 of 8 debated points agreed, judge: the orchestrating session). Tier 2 ran because the source has no labelled requirement ids (0 parsed, 44 inferred), which forbids a Tier 1 stop. Three blocking findings, three medium findings, two notes.

## Coverage

- Parsed requirements: none (the source labels none), so `coverage_pct` is undefined for the parsed set.
- Inferred requirements: 44; the text matcher mapped 32 (`coverage_pct_union` 0.7273). Reviewer 2 checked all 44 rows by hand and found the 12 unmatched rows covered by the plan's constraints, except the delivery rules named in B2 and M3.
- All twelve tests of the source (source.md:104-115) and its three acceptance checks (source.md:94-96) are in the plan (plan:38-49, plan:67-69, plan:96-98, plan:117).
- Machine-readable merged findings: `adversarial/merged-verdict.yaml`. Panel artifacts: `panel/`. Reviewers: sonnet (analyzer), haiku alias (qa, see Grounding notes).

## Findings (after the debate)

### Blocking

- **B1. Blocking (Decision): the "link" assertion of the link tests cannot fail.** The plan asks `test_dangling_skill_link_is_refused` and `test_linked_skill_is_refused_and_its_target_untouched` only for a failure whose message contains "link". pytest names each test's temporary folder after the first 30 characters of the test name, and both names hold "link" there. On today's code a dangling link already gives a failure whose text holds the folder path (`src/superclaude/cli/install_skill.py:40-60`: the existence tests are false for a dangling link, the copy raises "File exists: <path>", and the error is returned). So all four dangling-link cases pass before the fix, and Task 1's check that the failing-first cases fail cannot be met. The linked-skill test does fail on today's code (the delete at line 48 raises), but after the fix its assertion accepts any message that holds the path. Source: reviewer-1 F1 (blocking upheld).
  - Evidence: plan:43-44, plan:53, plan:96, source.md:109-110, src/superclaude/cli/install_skill.py:40-60.
- **B2. Blocking (Missing): no rule to merge the development branch before each commit.** The source orders "Merge `origin/integration` (the development branch) before each commit" and the changelog "as the last commit, after taking in the newest development branch". The plan sets other commit-time rules (the full test run before the commit, staging `.dev/tasks/`) but has no merge line. Task 5 being the last task covers only the order of writing. Source: reviewer-2 F1 (blocking upheld) and reviewer-1 F5 (its non-blocking flag was ruled wrong; its advocate conceded).
  - Evidence: plan:25-26, source.md:123-124, plan:124-132.
- **B3. Blocking (Safety): the swap steps can delete the only old copy on an interrupt.** The plan moves the installed skill to `<temp>/old`, moves the new copy into place, orders a put-back only when "that second rename" fails, and deletes the temporary folder at the end except "when the put-back itself failed". An interrupt (Ctrl-C) during or just after the first rename orders no put-back and no put-back failed, so the delete may remove the folder that holds the only old copy. This contradicts the plan's own goal that a failed reinstall leaves the old skill in place. The swap tests only make a rename raise an ordinary error, so a build with this fault passes every check. The gap is also in the source (source.md:54-56), so the repair is a tightening, not a departure. Found in the debate's rebuttal round; both advocates tried to refute it and could not. Source: reviewer-1 F3 (upgraded from non-blocking).
  - Evidence: plan:88-90, source.md:54-56, plan:41-42, plan:15.

### Medium (warning; repaired only in the one Medium pass)

- **M1. Medium: some failing-first tests can pass early or never reach the code they test.** Task 1 puts the target "under `tmp_path`" but not inside the compared temporary home, and does not say to put files in that home before the snapshot, so the `..` command-line case can pass before the fix. The copy, swap and put-back tests never say `force=True`; without it today's code and the fixed code both stop at "already installed". Source: reviewer-1 F2 and the fault-finder (INV-005).
  - Evidence: plan:34, plan:40-42, source.md:104-107.
- **M2. Medium: two failure results of the replace steps are not stated.** What happens when deleting the temporary folder fails after a good swap, and what happens when the first rename fails with an ordinary error. Either would leave the function as an exception; `update` calls the skills step with no guard. The pattern the plan cites removes its folder with `ignore_errors=True`, but the plan cites other lines of it. Source: reviewer-1 F4 and the fault-finder (INV-003).
  - Evidence: plan:91, plan:88-90, src/superclaude/cli/main.py:413, src/superclaude/cli/install_codegraph.py:357.
- **M3. Medium: nobody is told to publish the evidence.** The failing log, the passing log and the by-hand logs are produced, but no line says to paste the failing lines into the pull request or to give the three closing items. Source: reviewer-2 F2 (downgraded from blocking; its advocate withdrew the flag).
  - Evidence: plan:53, source.md:120-125, plan:117.

### Notes

- N1. Note: the by-hand commands of Tasks 2 and 3 set only `HOME` and pass no target, against the wording of the plan's own constraint; no effect on what the command does (reviewer-1 F6). Evidence: plan:20, plan:69, plan:98.
- N2. Note: the coverage table has no row for the pre-start check of issue 1787; the plan already carries its outcome (reviewer-2 F3). Evidence: source.md:127-129, plan:23.

## Reviser brief

Blocking finding ids: B1, B2, B3. What each one calls for:

- **B1**: in both link tests of Task 1, assert that the message contains `is a link or a file, not a folder` instead of "link".
- **B2**: add one constraint addressed to whoever commits this work: fetch and merge `origin/integration` before each commit, between tasks and never while a task is open; if git refuses the merge because of uncommitted changes, commit first and merge at once, and never use `git stash`; the full test run of the regression gate is made on the merged tree; the changelog entry of Task 5 is committed as the last commit, and after the merge it is checked to be still one entry under `## [Unreleased]` with no conflict marker.
- **B3**: in Task 3, replace the put-back and delete rules: any exception after the temporary folder exists (an ordinary error or `KeyboardInterrupt`, at either rename or between them) is handled by what is on disk: if `<temp>/old` exists and the target does not, rename `<temp>/old` back. Delete the temporary folder only when `<temp>/old` does not exist; otherwise keep it and give `The previous copy is at <temp>/old` (in the failure result for an ordinary error; printed to standard error before an interrupt is raised again). In Task 1, add one test, parametrized over the first rename (its stand-in does the real rename and then raises `KeyboardInterrupt`) and the second rename (raises `KeyboardInterrupt`), called with `force=True` inside `pytest.raises(KeyboardInterrupt)`, asserting the old skill is at its place with its old bytes; make the test count and the Task 3 list of tests agree with it.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | `_get_skill_source` returns "nothing found" unless `skill_name` is in `list_available_skills()` (`install_skill.py:120`). | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:32 | Task 2 (best Task 2 0.7; constraints 0.2) |
| INF-002 | The check belongs in `_get_skill_source`, not in `install_skill_command`, because an existing test replaces that function to install a made-up skill (`tests/unit/test_cli_install.py:1096-1111`). | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:36 | Task 2 (best Task 2 0.74; constraints 0.42) |
| INF-003 | Both places therefore call `is_symlink()` before `exists()`, with or without `--force`. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:38 | Task 4 (best Task 4 0.62; constraints 0.25) |
| INF-004 | \| `..`, `.`, empty, `../hooks`, a full path, `sc-recommend/`, `sc-recommend/../..`, `../x` \| Refused with today's text `Skill '<name>' not found`, exit code 1, nothing created, changed or deleted \| The same \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:42 | Task 1 (best Task 1 0.77; constraints 0.27) |
| INF-005 | \| A shipped name whose installed copy is a live link \| Refused with the message below \| Skipped as already installed, as today \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:44 | Task 4 (best Task 4 0.85; constraints 0.23) |
| INF-006 | \| A shipped name whose installed copy is a dangling link \| Refused with the message below; the link is left untouched \| The same refusal \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:45 | Task 3 (best Task 3 0.79; constraints 0.14) |
| INF-007 | \| A shipped name whose installed copy is a file instead of a folder \| Refused with the message below \| Already installed, as today \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:46 | Task 4 (best Task 4 0.85; constraints 0.31) |
| INF-008 | The refusal message is: `Skill '<name>' at <path> is a link or a file, not a folder; left untouched. Remove it yourself to install the shipped copy.` | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:48 | Task 3 (best Task 3 0.93; constraints 0.33) |
| INF-009 | 1. Create one temporary folder inside `target_path` with `tempfile.mkdtemp(prefix=".install-", dir=target_path)`. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:52 | Task 3 (best Task 3 0.75; constraints 0.33) |
| INF-010 | 2. Copy the shipped skill to `<temp>/new`, with today's ignore patterns (`install_skill.py:56`). | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:53 | Task 3 (best Task 3 0.92; constraints 0.62) |
| INF-011 | 3. If an installed copy exists, rename it to `<temp>/old`. Then rename `<temp>/new` to the target. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:54 | Task 3 (best Task 3 1.0; constraints 0.22) |
| INF-012 | 4. If the second rename fails for any reason, including Ctrl-C, rename `<temp>/old` back. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:55 | Task 3 (best Task 3 0.75; constraints 0.0) |
| INF-013 | 5. Delete the temporary folder. **Exception:** if step 4 could not put the old copy back, do not delete it; report `The previous copy is at <temp>/old`. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:56 | Task 3 (best Task 3 0.71; constraints 0.14) |
| INF-014 | What changes is that a failed reinstall no longer leaves the user with no skill. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:58 | Task 5 (best Task 5 1.0; constraints 0.25) |
| INF-015 | Remove the deletion. Report instead: `An older copy of <name> is still installed at <path>. Remove it yourself with: rm -r <quoted path>`. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:60 | Task 4 (best Task 4 0.93; constraints 0.14) |
| INF-016 | \| Skills, every one failed (`install_skills.py:144-145`) \| "No skills to install" and success when every skill failed \| Add `and not failed`, as the other installers already have (`install_agents.py:102`) \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:68 | Task 4 (best Task 4 0.83; constraints 0.39) |
| INF-017 | \| Skills, empty shipped list (`install_skills.py:80-81`) \| Success with nothing installed \| Failure: "no skills found in the package" \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:69 | Task 4 (best Task 4 1.0; constraints 0.36) |
| INF-018 | - new `tests/cli/test_install_skill_safety.py` | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:83 | Task 1 (best Task 1 1.0; constraints 1.0) |
| INF-019 | 1. `HOME="$T" uv run superclaude install-skill .. --force; echo "exit $?"` prints `Skill '..' not found` and `exit 1`. `find "$T/.claude"` still lists `settings.json` and `hooks/mine.sh`. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:94 | Task 2 (best Task 2 0.82; constraints 0.36) |
| INF-020 | 2. `HOME="$T" uv run superclaude install-skill confidence-check` succeeds, and the same command with `--force` succeeds again. No folder named `.install-*` is left in `$T/.claude/skills`. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:95 | Task 3 (best Task 3 1.0; constraints 0.55) |
| INF-021 | 3. `uv run pytest tests/cli/test_install_skill_safety.py tests/unit/test_cli_install.py tests/unit/test_ccsession_tag.py -q` passes. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:96 | Task 2 (best Task 2 0.92; constraints 0.62) |
| INF-022 | \| `test_force_with_an_unsafe_name_changes_nothing` (one case each for `..`, `.`, empty, `../hooks`, a full path to a folder with a `SKILL.md`, `sc-recommend/`; `../x` as a guard) \| The result is `(False, "Skill '<name>' not found")` and every file under the temporary home has the same bytes as before \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:104 | Task 1 (best Task 1 0.96; constraints 0.35) |
| INF-023 | \| `test_install_skill_command_line_refuses_dot_dot` \| `install-skill .. --force` through click's test runner exits 1 and the home is unchanged \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:105 | Task 1 (best Task 1 0.85; constraints 0.46) |
| INF-024 | \| `test_failed_copy_keeps_the_installed_skill` \| The copy function writes one file and then raises: the old skill has its old bytes, no `.install-*` folder is left, and the result is a failure \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:106 | Task 1 (best Task 1 1.0; constraints 0.2) |
| INF-025 | \| `test_failed_swap_puts_the_old_skill_back` \| The second rename raises: the old skill is back in place \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:107 | Task 1 (best Task 1 0.88; constraints 0.12) |
| INF-026 | \| `test_failed_put_back_keeps_and_names_the_old_copy` \| The put-back rename raises too: the old copy still exists and the message holds its path \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:108 | Task 1 (best Task 1 1.0; constraints 0.08) |
| INF-027 | \| `test_linked_skill_is_refused_and_its_target_untouched` \| The installed skill is a link to a folder: with `--force` the result is a failure that says "link", and both link and folder are unchanged \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:109 | Task 1 (best Task 1 0.82; constraints 0.27) |
| INF-028 | \| `test_dangling_skill_link_is_refused` (with and without `--force`, one skill and the step that installs all) \| The result is a failure that says "link", the link is unchanged, and nothing is created at its target \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:110 | Task 1 (best Task 1 0.73; constraints 0.27) |
| INF-029 | \| `test_plain_file_at_the_skill_place_is_refused` \| With `--force` the result is a failure and the file has its old bytes \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:111 | Task 1 (best Task 1 1.0; constraints 0.14) |
| INF-030 | \| `test_forced_run_continues_past_a_linked_skill` \| `install_all_skills(force=True)` reports the linked skill as failed and still installs the others (today one link stops the whole step) \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:112 | none (best Task 1 0.59; constraints 0.24) |
| INF-031 | \| `test_every_skill_failing_is_a_failure` (several skills, and a list of exactly one) \| With every install failing, `install_all_skills` returns `False` and the message names each skill \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:113 | Task 1 (best Task 1 0.94; constraints 0.25) |
| INF-032 | \| `test_empty_shipped_list_is_a_failure` \| With no shipped skill found, `install_all_skills` returns `False` and the message says "no skills found in the package" \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:114 | Task 1 (best Task 1 0.82; constraints 0.36) |
| INF-033 | \| `test_skill_served_by_a_command_is_kept_and_named` \| A skill made to look command-served stays on disk, and the message gives the `rm -r` command \| | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:115 | none (best Task 4 0.58; constraints 0.17) |
| INF-034 | Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:118 | none (best Task 1 0.46; constraints 1.0) |
| INF-035 | Every run and every test uses a temporary HOME under the test's temporary folder, and sets every other path override the code reads (`CLAUDE_CONFIG_DIR` and the like) before the code under test is imported. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:118 | Task 1 (best Task 1 0.83; constraints 0.72) |
| INF-036 | No test uses the network, Docker or the real `claude` program. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:119 | none (best Task 1 0.43; constraints 1.0) |
| INF-037 | Failing first: run the new tests before the fix, and paste the failing lines into the pull request. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:120 | none (best Task 1 0.55; constraints 0.64) |
| INF-038 | Nobody edits `tests/unit/test_cli_install.py`, which several other open issues name | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:121 | none (best Task 4 0.58; constraints 0.67) |
| INF-039 | - When a later deliverable of issue 1766 edits a shared file writer or the shared function that starts programs, the safety tests of the earlier deliverables are run again and named in the pull request. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:122 | none (best Task 1 0.29; constraints 0.14) |
| INF-040 | Merge `origin/integration` (the development branch) before each commit | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:123 | none (best Task 1 0.25; constraints 0.25) |
| INF-041 | - Write your own entry in `CHANGELOG.md` as the last commit, after taking in the newest development branch. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:124 | none (best Task 1 0.31; constraints 0.31) |
| INF-042 | - Close this issue with three things: the failing lines from before the fix, the passing run after it, and the result of the by-hand check. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:125 | none (best Task 3 0.5; constraints 0.57) |
| INF-043 | - A lasting backup of skill folders and a command to restore one are left out on purpose. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:150 | none (best Task 1 0.4; constraints 0.4) |
| INF-044 | This work edits the same function but leaves those lines alone. | .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md:152 | none (best Task 2 0.43; constraints 0.14) |

## Grounding notes

- Reviewer 2 was launched on the haiku alias (pin `claude-haiku-5-5`), but its session record shows the model `gpt-6.1-sol` and its card self-reports `claude-fable-5-2`: identity mismatch (`identity_mismatch_suspected: true`). Reviewer 1 ran on `claude-sonnet-5-6`, as pinned.
- The calibrators and the debate judge ran on the same model as the plan author (`claude-fable-5-2`); both reviewers, both advocates and the fault-finder ran on other models. Executor class not resolved.
- Round 2 of the debate used a fresh advocate per side, because the launch-level guard blocks follow-up messages to a helper session.
- Evidence validator: 71 citations re-read, none dropped, one requirement link corrected (B1 now points at INF-027 and INF-028). A zero-drop result is unusual and is recorded as such.
- Nothing was run: no test, no installer. The behaviour of today's code in B1 and the interrupt timing in B3 are read from the code, not observed.
- Invariant probe: 1 HIGH and 5 MEDIUM unaddressed items (`adversarial/adversarial/invariant-probe.md`). The HIGH item (a test stand-in that only raises moves nothing) is carried into B3's repair text; the MEDIUM items are carried into B2, B3, M1 and M2.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 71` = 0.00

## Recommendations

### Recommendation R-001: Repair B1, B2 and B3 on a copy of the plan and review the copy again

- **File:** .dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md
- **Change:** Apply the three changes of the Reviser brief by the surgical route of the workflow skill.
- **Verifier:** The re-review marks B1, B2 and B3 resolved and the plan gate of the workflow skill passes on the copy.
- **Linked deviation(s):** none (pre-execution review; findings B1, B2, B3)
- **Priority:** P0

### Recommendation R-002: Repair M1, M2 and M3 in the one Medium pass

- **File:** the placed plan that replaces the one above
- **Change:** State the test layout and `force=True` (M1), the two unstated failure results (M2) and who publishes the evidence (M3).
- **Verifier:** The final review reports no blocking finding.
- **Linked deviation(s):** none (findings M1, M2, M3)
- **Priority:** P1

## Findings block

```findings-v2
{"id": "B1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Blocking (Decision): the two link tests assert only that the message contains 'link'; pytest's temporary folder name holds 'link' and today's failure text holds the path, so the dangling-link test passes before the fix and the failing-first check of Task 1 cannot be met.", "refs": ["INF-027", "INF-028"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 43, "line_end": 44, "quote": "asserts a failure that contains \"link\""}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 53, "line_end": 53}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 96, "line_end": 96}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md", "line_start": 109, "line_end": 110}]}
{"id": "B2", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "lens": "reflect-pre", "claim": "Blocking (Missing): the source orders a merge of origin/integration before each commit and the changelog as the last commit after taking in the newest development branch; the plan has no merge line although it sets other commit-time rules.", "refs": ["INF-040", "INF-041"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 25, "line_end": 26, "quote": "The full test run happens once, before the commit"}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md", "line_start": 123, "line_end": 124}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 124, "line_end": 132}]}
{"id": "B3", "severity": "MAJOR", "blocking": true, "category": "data-loss", "lens": "reflect-pre", "claim": "Blocking (Safety): the replace steps keep the temporary folder only 'when the put-back itself failed'; an interrupt during or just after the first rename orders no put-back, so 'Delete the temporary folder at the end' can delete the only old copy, and no test raises an interrupt.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 88, "line_end": 90, "quote": "Delete the temporary folder at the end."}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md", "line_start": 54, "line_end": 56}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 41, "line_end": 42}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 15, "line_end": 15}]}
{"id": "M1", "severity": "MAJOR", "blocking": false, "category": "unpassable-check", "lens": "reflect-pre", "claim": "Medium: Task 1 does not say the target folder is inside the compared temporary home or that the home is seeded with files, and the copy, swap and put-back tests never state force=True, so some failing-first tests can pass before the fix or end at 'already installed' without reaching the copy or the swap.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 34, "line_end": 34, "quote": "always passes `target_path` (or `--target`) under `tmp_path`"}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 40, "line_end": 42}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md", "line_start": 104, "line_end": 107}]}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "other", "lens": "reflect-pre", "claim": "Medium: Task 3 does not say what happens when deleting the temporary folder fails after a good swap, or when the first rename fails with an ordinary error; either would leave install_skill_command as an exception, and 'update' calls the skills step with no guard.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 91, "line_end": 91, "quote": "is a failure result, not an exception"}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 88, "line_end": 90}, {"role": "code", "path": "src/superclaude/cli/main.py", "line_start": 413, "line_end": 413}, {"role": "code", "path": "src/superclaude/cli/install_codegraph.py", "line_start": 357, "line_end": 357}]}
{"id": "M3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "lens": "reflect-pre", "claim": "Medium: the logs the source asks for are produced, but no line says who pastes the failing lines into the pull request or gives the three closing evidence items.", "refs": ["INF-037", "INF-042"], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 53, "line_end": 53, "quote": "shows failures for the failing-first cases"}, {"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md", "line_start": 120, "line_end": 125}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 117, "line_end": 117}]}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "contradiction", "lens": "reflect-pre", "claim": "Note: the constraint says every by-hand run passes a target and sets CLAUDE_CONFIG_DIR, but the Task 2 and Task 3 commands set only HOME; no effect, because install-skill resolves its default target from HOME.", "refs": [], "citations": [{"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 20, "line_end": 20}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 69, "line_end": 69}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 98, "line_end": 98}]}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "lens": "reflect-pre", "claim": "Note: the coverage table has no row for the source's pre-start check of issue 1787; the plan already carries its outcome (lines 91-95 stay).", "refs": [], "citations": [{"role": "spec", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/source.md", "line_start": 127, "line_end": 129}, {"role": "plan", "path": ".dev/tasks/to-do/TASK-WF-plan01SafeSkillR-20261225-061906/TASK-WF-plan01SafeSkillR-20261225-061906.md", "line_start": 23, "line_end": 23}]}
```
