bb852619c64cfafa85f90a02fb8a587676db0812
Review one task for spec compliance.

Task brief: ## Task 17: Extend `tests/skills/test_skill_creator_script.py`, part 2: ownership, resume, workers and Added coverage

Depends on: Task 16

Serves: REQ-39, REQ-41, REQ-42, REQ-43, REQ-44, REQ-45 (design step 6, second part; Added: worker continuation, safe resume and extension coverage).

Add the second block of group G14 of section 6: the ownership and resume tests (`test_new_unrelated_file_mid_run_is_left_out`, `test_approved_path_dirty_before_the_run_stops`, `test_person_edit_before_the_build_is_told_apart[<case>]`, `test_run_files_recorded_by_the_build_are_committed`, `test_approved_file_edited_after_the_build_stops`, `test_claude_paths_are_left_out`, `test_interrupted_build_without_edits_resumes_and_publishes_only_approved[stop|cutoff]`, `test_cutoff_with_unproven_task_changes`, the four `test_person_edit_to_...` tests, `test_restored_edit_resumes_automatically`, `test_second_interruption_is_checked_against_the_latest_attempt`, `test_crash_after_the_final_review_uses_its_state_digest[same|changed]`, `test_edit_during_a_running_attempt_to_a_path_no_task_records_stops`, `test_commit_made_during_the_run_stops`, `test_missing_implement_snapshot_counts_as_uncertain`), and the worker and extension tests: `test_authorized_continuation` (ordinary session; governed worker with Full Submit approval for its issue and branch; worker with only an end-of-task local commit grant; worker without staging authority; restriction after archive with the original `to-do` report path unchanged; no authorized coordinator), `test_added_behaviour_reaches_verification` (the morning briefing fixture of section 2.2 from intake through merged need, the Added row, task, acceptance criteria, Reflect coverage, the built deduplication script, its test and the final evidence; run with two different stable references), `test_missing_addition_coverage` (omit in turn each of the ten links named in section 6, plus a skipped review, an empty Added row, an unsupported none, a disconnected script and a result of two entries) and `test_justified_variation_and_none`. The stand-in build takes real whole-tree start snapshots as implement does.

Acceptance criteria:
- Every named test exists and passes, and each asserts the outcome its row of section 6 states: each of the three `test_person_edit_to_...` tests whose row names a stop (an approved file during the interruption `[stop|cutoff]`, a path no task names, a completed task's file) stops with `E-SKC-OWNERSHIP` and the stretch its row names, writes `conflict.md`, and leaves the index, HEAD and the person's file bytes unchanged; `test_person_edit_to_an_unapproved_file_is_left_out` prints `build-check: ok`, resumes with no pause, leaves `notes.txt` unstaged, uncommitted and byte for byte, and `commit.md` lists it `during the run`; in `test_person_edit_before_the_build_is_told_apart[<case>]` authorized planning outputs pass, an unrelated file stays untouched and is listed `during the run`, and only a changed planned target stops `E-SKC-OWNERSHIP before_build`; an unexplained cut-off resumes only after the file is restored to its verified state.
- `test_authorized_continuation` shows that a worker with no staging authority makes no staging, commit or publication before the transfer, that the coordinator continues the same saved run without intake, name check, replanning, rebuilding or duplicate submission (including when the package is already archived in `done/` and Workflow's original report path no longer exists), and that an impossible transfer ends at the restricted step with `E-SKC-STEP-FAILED` and no privilege request.
- `test_added_behaviour_reaches_verification` runs the briefing with two reports of the same pull request and asserts exactly one entry; removing the deduplication or its test makes it fail even though the structure checks pass; the observed expected and actual values are written to `./artifacts/t17-added-proof.md`.
- `test_missing_addition_coverage` rejects each omission at its first unmet step, including on resume after otherwise successful proof values; `test_justified_variation_and_none` accepts a fully covered need with a reasoned none and a justified departure while a pair without Activation still fails.

AC ids: T17.AC1, T17.AC2, T17.AC3, T17.AC4
Global constraints: ## Constraints

- `./source.md` is the design spec and is the only source. A "section" or "Appendix" named in a task is a part of `./source.md`. Where the design gives exact text (strings, tables, template files, test names), the file holds that text, except for the base adaptations listed below. The background files `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (sections R3 and R4) and `.dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md` may be read for the refs of Phase 4; the spec wins where they differ. Neither file is edited or committed.
- Scope is the fifteen new files of section 1 and the nine existing files of section 9. No edit of the developer guide, of `src/superclaude/templates/documents/skill_template.md`, of `src/superclaude/core/CLAUDE.md`, of `UNATTENDED_EXPECT`, or of any worker permission. No plugin copy of the new skill. No `## Unattended mode` section. No flag `--resume`, `--depth`, `--unattended`, `--name`, `--output`, `--brainstorm` or `--implement`.
- Worker eligibility (REQ-41, owner ruling 14): workers may invoke the command. There is no new worker flag, mode, permission or creator-specific ban. Before each action the session applies the existing worker contract (`src/superclaude/core/WORKER-CONTRACT.md`) including the effect of a nested call; before an action the worker may not perform, the saved run files go to the authorized coordinator, which continues the same run without a new intake; if that is impossible the run stops at that step with `E-SKC-STEP-FAILED`. Invocation, nesting and a passing review grant no rights.
- Safe start and continuation (REQ-39, REQ-42, REQ-44, owner ruling 15): a new run needs a dedicated, clean checkout on a feature branch with no unrelated commits; the creator makes no worktree; exclusive use through completion or resume is a condition of invocation, not a detected lock; a resume uses the saved baseline and records, never a fresh clean-start test; uncertain ownership stops before anything is published; no text may claim that isolation detects concurrent edits.
- Starters are not ceilings (REQ-45, owner rulings 16 and 17): the six templates are substantive starting points. Only mandatory repository checks and owner instructions bind a generated skill. Every accepted addition that no starter covers carries one stable requirement reference, its originating need, rationale, component or output, expected behaviour and functional test through the handoffs, Workflow tasks and acceptance criteria, Workflow's Reflect comparison, Implement's evidence and the final functional verification. A reasoned "Added: none" is valid; no addition is invented; no new routine pause.
- Base adaptation 1, branch roles: branch names are not typed in installed text. `tests/identity/test_no_typed_names.py` fails on a branch name in backticks, after `origin/` or `refs/heads/`, or after `--base`, anywhere under `src/superclaude/{commands,skills,agents,core,hooks,templates}`. The development, staging and release branches are read from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model: function `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`). Wherever `./source.md` types a branch name in text that lands under those roots (the spec lines that name the three protected names, `origin/<name>` and `--base <name>`), write a role phrase or a placeholder instead: "a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate), `origin/<development-branch>` for the base, and `--base <development-branch>` in the pr-submit call, where the value is read from `roles.development`. `scripts/creator.sh` reads the roles itself, so `pr-lookup` and `gate` take no base argument. A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`. The spec positions that type a protected-branch or base name in text that lands under the installed roots are `./source.md` lines 157, 197, 217, 218, 227, 281, 293, 485, 491, 536, 567, 580, 757 and 1098; each is rewritten as above (the spec's own test text at lines 828, 835, 858 and 861 describes fixtures in a temporary repository and may keep literal names there, but the fixture repository still reads the roles from its copy of the roles file). Where a test of group G5 or G13 pins a spec string that this adaptation changes (the protected-branch phrase, the base value in the pr-submit call, the roles-file clause of the first error row), the test pins the adapted text, never the spec's literal branch names. Test files under `tests/` may name branches of their own temporary repository, and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.
- Base adaptation 2, current tooling: the design predates 165 commits. Linting and formatting go through `scripts/ruff.sh` (`scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`), not `uv run ruff`. `make lint` runs `lint-architecture` then `scripts/ruff.sh check .`. `make ci-check` (the CI test selection of issue 1420) joins the gate list. Anchors the design gives as line numbers (the routing table, section 3.13 of the guide, the user guide, the catalogue, the G02 step file, `_POST_REFRESH_ADDITIONS`, the write-verb classification, the Makefile) have moved: locate each by its content. The grounded drift table is in `./artifacts/codegraph-grounding.md`.
- Shipped text carries no pointers into other files by line: the design cites many `file:line` positions (for example of the pr-submit skill, the worker contract and the test files) as evidence for the design only. Do not copy a line number, a change code or a requirement id into `SKILL.md`, a ref, the command, a template or the script; name the file and the rule in words (the text rules table of section 7, row "No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file", and the repository's own cross-file pointer test).
- Mirror order: run `make sync-dev` before any check that compares the `src/superclaude` folders with their mirror copies (`make verify-sync`, the parity tests), because those copies are generated and not committed.
- Local only: no test, rehearsal or task makes a live branch, a push to GitHub, a pull request or an account change. Rehearsals use a local bare `origin`, a fake `gh` that records attempted writes, a fake `uv` and stand-in proof files. The first real creation run is not part of this plan.
- Repository rules for new text: only the five classified write-verb lines of section 9 (R10) may match `WRITE_VERB_RE` (the git and gh write verbs, for example `git add`, `git commit`, `git push`, `gh pr`, as defined in `tests/skills/test_worker_contract.py`), so where an exact design sentence in `SKILL.md`, a ref other than the four git lines of `refs/submit.md`, the command or a template names such a command (for example the commit command in a Will Do item), reword it to name the action (stage, commit, push, look up the pull request) without the command text; every `gh` line names its repository; the one pause line `DECISION NEEDED:` is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none (the only other holders are the sentence of `templates/scaffold/ref.md` and the comment of `templates/run/intake.md`, carried byte for byte from Appendix A.3 and A.5); no double-brace placeholder outside `templates/`; no `src/superclaude/` path that tells an agent to read another primitive; every installed skill path under the home `.claude` folder has its project-folder twin named on the same line (the dual-surface rule that `_home_only_skill_lines` checks). The mirror copies that `make sync-dev` writes are not part of the change.
Start sha: bb852619c64cfafa85f90a02fb8a587676db0812
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-added-proof.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-added-proof.md
new file mode 100644
index 000000000..bba4b2525
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-added-proof.md
@@ -0,0 +1,31 @@
+# Task 17 proof: an added behaviour reaches the final verification
+
+Scenario: the morning briefing of the design. The same pull request is in two
+reports; the briefing must list it once. The stand-ins carry one stable reference
+through intake, merged requirements, the spec's Added row, the plan's task and
+criterion, the review's coverage, the delivered script and its test, and the final
+evidence. The delivered files are real Python, run by the check below.
+
+## Reference ADD-01
+
+- chain: intake need, merged requirement with reason, Added row, task, criterion,
+  review coverage, delivered script, delivered test, final evidence: all covered
+- expected entries: 1
+- actual entries (briefing run on two reports of pull request 7): 1
+- delivered test file run on its own: prints ok, exit 0
+- published: morning/dedupe.py and morning/test_briefing.py are in the commit
+- mutation, deduplication replaced by a pass-through: structure check passes,
+  actual entries 2, test exit non-zero, verification gap: result
+- mutation, test removed from the delivered files: verification gap: test
+
+## Reference REQ-DEDUP-7
+
+- chain: intake need, merged requirement with reason, Added row, task, criterion,
+  review coverage, delivered script, delivered test, final evidence: all covered
+- expected entries: 1
+- actual entries (briefing run on two reports of pull request 7): 1
+- delivered test file run on its own: prints ok, exit 0
+- published: morning/dedupe.py and morning/test_briefing.py are in the commit
+- mutation, deduplication replaced by a pass-through: structure check passes,
+  actual entries 2, test exit non-zero, verification gap: result
+- mutation, test removed from the delivered files: verification gap: test
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-ownership-cases.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-ownership-cases.md
new file mode 100644
index 000000000..c58c1a290
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-ownership-cases.md
@@ -0,0 +1,277 @@
+# Task 17: ownership cases the coordinator ordered, with observed outputs
+
+Plain summary. Two gaps the coordinator named were real, and so were four more that the new tests
+found. Each is fixed in `src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh`
+(disclosed edits, listed below) and each has regression tests in
+`tests/skills/test_skill_creator_script.py` that fail when the fix is taken out (section 3).
+Nothing here touches a real GitHub repository: every case runs in a temporary repository
+under `/tmp` with a local bare `origin`, the fake `gh` and the fake `uv` of the test harness.
+
+## 1. The cases, and whether a guard already covered each
+
+| # | Case | Covered before? | Result now | Test |
+|---|---|---|---|---|
+| A1 | A planned root-level file (`CHANGELOG.md`, no slash in its name) changed between planning and the first build | No. `planned_targets` skipped every backticked name without a slash, so `build-check` printed `ok` (observed in section 2, before) | `build-check: refused E-SKC-OWNERSHIP before_build CHANGELOG.md`; no `before-build.txt`, no implement call, index, HEAD and file bytes unchanged. Direct start, rerun and coordinator takeover all stop | `test_person_edit_before_the_build_is_told_apart[direct|interrupted|transfer]` |
+| A2 | The same root-level file changed during an interruption (resume after a stopped build) | No (same cause) | `refused E-SKC-OWNERSHIP between_attempts CHANGELOG.md`; after the person restores it the same line resumes and task 3 changes the file itself | `test_root_level_planned_file_edited_during_the_interruption_stops` |
+| B1 | The run's plan or source copy edited after a stopped or cut-off build, package not staged | No. The package folder is left out of the ownership walk, so `build-check` printed `ok` | `refused E-SKC-OWNERSHIP between_attempts <path>` (stopped build) or `unexplained` (cut-off attempt) | `test_package_file_edited_after_an_interrupted_build_stops[plan\|source-stop\|cutoff-False]` |
+| B2 | The same edit with the package staged (as attended implement leaves it) | Yes, by an existing guard: the edit makes the path staged in part, so `stage-guard --at start` of wave 0 refuses `E-SKC-PARTIAL-STAGE <path> (during the run)` before `build-check` runs (observed in sections 2, before and after) | unchanged: the same stop; the path is untouched | the `-True` cases of the same test |
+| B3 | The plan or source edited after the build finished, before publication | No. `stage-plan` listed the plan in the stage list and printed `stage-plan: ok stage=8` (it would have been committed under the run's name) | `stage-plan: refused E-SKC-OWNERSHIP after_build <path>`, `conflict.md` written, nothing staged or committed; `build-check` says the same | `test_package_file_edited_after_the_build_stops_before_publication[plan\|source]` |
+| C | A file of a completed task edited while the stand-in was cut off in task 3 (note F1.2) | No. It printed `unexplained` with no tree | `refused E-SKC-OWNERSHIP completed_task_changed <path>`; `conflict.md` cites task 3's start tree and the read-only `git diff <tree> -- <path>` line | `test_person_edit_to_a_completed_tasks_file_stops` |
+| D | A commit made on the branch during the interruption (note F1.4) | The stop was covered (`head_moved`); its recovery lines printed nothing (`git status --short -- HEAD`) | same stop; the recovery lines now read the commits since the baseline (`git log --oneline <base>..HEAD`, `git diff --stat <base> HEAD`) | `test_commit_made_during_the_run_stops` |
+
+Two more defects the new tests found, both in the ownership walk, both fixed:
+
+* E. A new file that only a folder entry of a `files=` field covers (no task names it) is reported
+  `unexplained` (the design row `test_person_edit_to_a_path_no_task_names_stops`); it was reported as `between_attempts`.
+* F. `attempt_trees` handed the start trees of later attempts to an earlier attempt, so a run that
+  stopped after task 1, was cut off in task 3 of its second attempt and then resumed with no edit at all was
+  refused at wave 6 with `completed_task_changed` for task 2's files (output F below).
+
+The Recovery line of a stop is printed by the session from `## Result` of `SKILL.md` (the script prints the stop line and writes
+`conflict.md`); `test_person_edit_to_an_approved_file_during_the_interruption_stops` checks that
+sentence is in the skill.
+
+## 2. Observed outputs
+
+Harness: `/tmp/impl/cases.py` (it builds the same temporary repository and stand-ins as the tests and prints each command with
+what it printed). Run twice: `uv run python /tmp/impl/cases.py` (the script of this checkout) and
+`SKC_CREATOR_SCRIPT=/tmp/impl/before/all.sh uv run python /tmp/impl/cases.py` (the script with the six
+fixes of this task taken out, made by `/tmp/impl/mk_before.py`). `<run>` is `.dev/skill-creator/<key>`.
+
+### After (the script of this checkout)
+
+```text
+
+=== A1. a planned ROOT-LEVEL file (CHANGELOG.md) changed between planning and the first build
+$ creator.sh build-check --run <run>
+  build-check: refused E-SKC-OWNERSHIP before_build CHANGELOG.md
+  [exit 1]
+$ cat <run>/conflict.md
+  Skill creator ownership conflict
+  wave: 5
+  paths:
+  - CHANGELOG.md	before_build	baseline.txt
+  recovery:
+  git status --short -- CHANGELOG.md
+  git diff -- CHANGELOG.md
+before-build.txt written:  False | implement stand-in called: None
+
+=== A2. the same file changed while the run was interrupted after a stopped build (resume)
+$ creator.sh build-check --run <run>
+  build-check: refused E-SKC-OWNERSHIP between_attempts CHANGELOG.md
+  [exit 1]
+$ cat <run>/conflict.md
+  Skill creator ownership conflict
+  wave: 5
+  paths:
+  - CHANGELOG.md	between_attempts	build-1-end.txt
+  recovery:
+  git status --short -- CHANGELOG.md
+  git diff -- CHANGELOG.md
+
+=== B1. the run's plan edited after a stopped build, package not staged
+$ creator.sh build-check --run <run>
+  build-check: refused E-SKC-OWNERSHIP between_attempts .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md
+  [exit 1]
+$ cat <run>/conflict.md
+  Skill creator ownership conflict
+  wave: 5
+  paths:
+  - .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md	between_attempts	build-1-end.txt
+  recovery:
+  git status --short -- .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md
+  git diff -- .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md
+
+=== B2. the run's plan edited after a stopped build, package staged (as attended implement leaves it)
+$ creator.sh stage-guard --run <run> --at start   (wave 0 of the rerun, before build-check)
+  stage-guard: refused E-SKC-PARTIAL-STAGE .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md (during the run)  [exit 1]
+
+=== B3. the run's source copy edited after a stopped build, package not staged
+$ creator.sh build-check --run <run>
+  build-check: refused E-SKC-OWNERSHIP between_attempts .dev/tasks/to-do/TASK-WF-sample-20261201-000000/source.md
+  [exit 1]
+
+=== B4. the run's plan edited after the build finished (archived, after-build.txt written), before publication
+$ creator.sh stage-plan --run <run> --plan-id <id> --key <key>
+  stage-plan: refused E-SKC-OWNERSHIP after_build .dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md  [exit 1]
+$ cat <run>/conflict.md
+  Skill creator ownership conflict
+  wave: 6
+  paths:
+  - .dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md	after_build	after-build.txt
+  recovery:
+  git status --short -- .dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md
+  git diff -- .dev/tasks/done/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md
+
+=== C. a completed task's file edited after the stand-in was cut off in task 3 (F1.2)
+$ creator.sh build-check --run <run>
+  build-check: refused E-SKC-OWNERSHIP completed_task_changed src/superclaude/skills/sc-sample-protocol/refs/work.md
+  [exit 1]
+$ cat <run>/conflict.md
+  Skill creator ownership conflict
+  wave: 5
+  paths:
+  - src/superclaude/skills/sc-sample-protocol/refs/work.md	completed_task_changed	tree 70249fc05388ca44041a562c35e37125cf8aa780
+  recovery:
+  git status --short -- src/superclaude/skills/sc-sample-protocol/refs/work.md
+  git diff -- src/superclaude/skills/sc-sample-protocol/refs/work.md
+  git diff 70249fc05388ca44041a562c35e37125cf8aa780 -- src/superclaude/skills/sc-sample-protocol/refs/work.md
+task 3 start tree in the ledger: 70249fc05388ca44041a562c35e37125cf8aa780
+
+=== D. a commit made on the branch during the interruption (head_moved recovery lines)
+$ creator.sh build-check --run <run>
+  build-check: refused E-SKC-OWNERSHIP head_moved HEAD
+  [exit 1]
+$ cat <run>/conflict.md
+  Skill creator ownership conflict
+  wave: 5
+  paths:
+  - HEAD	head_moved	baseline 434b88e6788052f6d61ebfd593e9aace5490652f, now 8f148b202909722523de92a23bddbd267ef28cef
+  recovery:
+  git log --oneline 434b88e6788052f6d61ebfd593e9aace5490652f..HEAD
+  git diff --stat 434b88e6788052f6d61ebfd593e9aace5490652f HEAD
+
+=== E. a new file under a folder entry that no task names (stretch label)
+$ creator.sh build-check --run <run>
+  build-check: refused E-SKC-OWNERSHIP unexplained src/superclaude/skills/sc-sample-protocol/refs/mine.md
+  [exit 1]
+
+=== F. the same edits seen by the second attempt only: attempt 1 stops after task 1, attempt 2 is cut off in task 3, no edit
+$ wave 6 (stage-plan) after the third attempt: stage-plan ... ok, wave 6 completed
+exit 0
+```
+
+### Before (the six fixes taken out)
+
+```text
+
+=== A1. a planned ROOT-LEVEL file (CHANGELOG.md) changed between planning and the first build
+$ creator.sh build-check --run <run>
+  build-check: ok checked=6
+  [exit 0]
+$ cat <run>/conflict.md   (no file)
+before-build.txt written:  False | implement stand-in called: None
+
+=== A2. the same file changed while the run was interrupted after a stopped build (resume)
+$ creator.sh build-check --run <run>
+  build-check: ok checked=6
+  [exit 0]
+$ cat <run>/conflict.md   (no file)
+
+=== B1. the run's plan edited after a stopped build, package not staged
+$ creator.sh build-check --run <run>
+  build-check: ok checked=5
+  [exit 0]
+$ cat <run>/conflict.md   (no file)
+
+=== B2. the run's plan edited after a stopped build, package staged (as attended implement leaves it)
+$ creator.sh stage-guard --run <run> --at start   (wave 0 of the rerun, before build-check)
+  stage-guard: refused E-SKC-PARTIAL-STAGE .dev/tasks/to-do/TASK-WF-sample-20261201-000000/TASK-WF-sample-20261201-000000.md (during the run)  [exit 1]
+
+=== B3. the run's source copy edited after a stopped build, package not staged
+$ creator.sh build-check --run <run>
+  build-check: ok checked=5
+  [exit 0]
+
+=== B4. the run's plan edited after the build finished (archived, after-build.txt written), before publication
+$ creator.sh stage-plan --run <run> --plan-id <id> --key <key>
+  stage-plan: ok stage=8 left_out=0  [exit 0]
+$ cat <run>/conflict.md   (no file)
+
+=== C. a completed task's file edited after the stand-in was cut off in task 3 (F1.2)
+$ creator.sh build-check --run <run>
+  build-check: refused E-SKC-OWNERSHIP unexplained src/superclaude/skills/sc-sample-protocol/refs/work.md
+  [exit 1]
+$ cat <run>/conflict.md
+  Skill creator ownership conflict
+  wave: 5
+  paths:
+  - src/superclaude/skills/sc-sample-protocol/refs/work.md	unexplained	attempt 1 has no end record and no matching FINAL digest covers it
+  recovery:
+  git status --short -- src/superclaude/skills/sc-sample-protocol/refs/work.md
+  git diff -- src/superclaude/skills/sc-sample-protocol/refs/work.md
+task 3 start tree in the ledger: 07a337db798751a14f078488e19a667584911a01
+
+=== D. a commit made on the branch during the interruption (head_moved recovery lines)
+$ creator.sh build-check --run <run>
+  build-check: refused E-SKC-OWNERSHIP head_moved HEAD
+  [exit 1]
+$ cat <run>/conflict.md
+  Skill creator ownership conflict
+  wave: 5
+  paths:
+  - HEAD	head_moved	baseline 4548376096f91f8681b28975d250b5ef92a8de8e, now 47128c76e77578263e30900f8a95080d35b2ea92
+  recovery:
+  git status --short -- HEAD
+  git diff -- HEAD
+
+=== E. a new file under a folder entry that no task names (stretch label)
+$ creator.sh build-check --run <run>
+  build-check: refused E-SKC-OWNERSHIP between_attempts src/superclaude/skills/sc-sample-protocol/refs/mine.md
+  [exit 1]
+
+=== F. the same edits seen by the second attempt only: attempt 1 stops after task 1, attempt 2 is cut off in task 3, no edit
+$ wave 6 (stage-plan) after the third attempt: stage-plan: refused E-SKC-OWNERSHIP completed_task_changed src/superclaude/skills/sc-sample-protocol/SKILL.md src/superclaude/skills/sc-sample-protocol/refs/work.md
+exit 0
+```
+
+## 3. Regression coverage: the tests fail when a fix is taken out
+
+One copy of `creator.sh` per fix (`SKC_CREATOR_SCRIPT=/tmp/impl/before/<fix>.sh`, made by `/tmp/impl/mk_before.py`),
+run through `/tmp/impl/run_mut.sh`. Every listed test passes with the checkout script.
+
+```text
+################ f13: creator.sh without the fix (f13.sh); tests: told_apart or root_level_planned
+FAILED tests/skills/test_skill_creator_script.py::test_person_edit_before_the_build_is_told_apart[direct]
+FAILED tests/skills/test_skill_creator_script.py::test_person_edit_before_the_build_is_told_apart[interrupted]
+FAILED tests/skills/test_skill_creator_script.py::test_person_edit_before_the_build_is_told_apart[transfer]
+FAILED tests/skills/test_skill_creator_script.py::test_root_level_planned_file_edited_during_the_interruption_stops
+================ 4 failed, 138 deselected, 1 warning in 28.48s =================
+
+################ f11: creator.sh without the fix (f11.sh); tests: package_file_edited
+FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_an_interrupted_build_stops[plan-stop-False]
+FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_an_interrupted_build_stops[plan-cutoff-False]
+FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_an_interrupted_build_stops[source-stop-False]
+FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_an_interrupted_build_stops[source-cutoff-False]
+FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_the_build_stops_before_publication[plan]
+FAILED tests/skills/test_skill_creator_script.py::test_package_file_edited_after_the_build_stops_before_publication[source]
+=========== 6 failed, 4 passed, 132 deselected, 1 warning in 44.83s ============
+
+################ f12: creator.sh without the fix (f12.sh); tests: completed_tasks_file or approved_file_during or running_attempt or unproven
+FAILED tests/skills/test_skill_creator_script.py::test_cutoff_with_unproven_task_changes
+FAILED tests/skills/test_skill_creator_script.py::test_person_edit_to_an_approved_file_during_the_interruption_stops[cutoff]
+FAILED tests/skills/test_skill_creator_script.py::test_person_edit_to_a_completed_tasks_file_stops
+=========== 3 failed, 2 passed, 137 deselected, 1 warning in 14.68s ============
+
+################ trees: creator.sh without the fix (trees.sh); tests: second_interruption
+FAILED tests/skills/test_skill_creator_script.py::test_second_interruption_is_checked_against_the_latest_attempt
+================ 1 failed, 141 deselected, 1 warning in 10.69s =================
+
+################ between: creator.sh without the fix (between.sh); tests: no_task_names
+FAILED tests/skills/test_skill_creator_script.py::test_person_edit_to_a_path_no_task_names_stops
+================= 1 failed, 141 deselected, 1 warning in 5.43s =================
+
+################ head: creator.sh without the fix (head.sh); tests: commit_made
+FAILED tests/skills/test_skill_creator_script.py::test_commit_made_during_the_run_stops
+================= 1 failed, 141 deselected, 1 warning in 4.62s =================
+```
+
+Fix names: `f13` planned targets with no slash; `f11` package guard (`pkg_guard`); `f12` completed task's file and the start-tree evidence of a cut-off attempt;
+`trees` start trees bounded by the attempt; `between` the `unexplained` label of a path only a folder covers; `head` recovery lines of `head_moved`.
+
+## 4. Disclosed edits of creator.sh (all in `src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh`)
+
+1. `planned_targets`: a backticked name with a dot in its last part counts as a planned target even without a slash (note F1.3).
+2. New `pkg_guard`, called by `build-check` and `stage-plan`: the plan `<id>.md` and `source.md` of this run's package must hold the content `before-build.txt` records
+   (stretch `between_attempts`, `after_build`, or `unexplained` for a cut-off attempt) (note F1.1; design text: check the run's package between attempts and after the build).
+3. `walk_attempt`, last stretch of a cut-off attempt: a path another task completed is `completed_task_changed` and the evidence is the last start tree read (`tree <id>`, so `conflict.md` holds the `git diff <tree> -- <path>` line); a path the running task or nobody names stays `unexplained`;
+   an unreadable start tree stays `unexplained` (note F1.2).
+4. `attempt_trees`: start records are taken only up to the attempt's end record (or the next attempt's start record).
+5. New `files_exact` and `between_stretch`: a change between attempts to a path only a folder entry covers is `unexplained`, else `between_attempts`.
+6. `conflict_stop`: the `HEAD` row of `head_moved` is no file; its recovery lines are `git log --oneline <base>..HEAD` and `git diff --stat <base> HEAD` (note F1.4).
+
+## 5. Re-runs after the edits
+
+* `bash -n creator.sh`: exit 0. Protected-name search (`grep -nwE 'master|main|integration|staging'`): only the two role-key reads and the header comment. Typed-name test: `uv run pytest tests/identity/test_no_typed_names.py`: passes.
+* Smokes (`/tmp/impl/t4-smoke.sh`, `/tmp/t5/smoke.sh`, `/tmp/impl/t6-smoke.sh`, `/tmp/impl/t7-smoke.sh`, `/tmp/impl/t7-rerun.sh`) run again: after normalising temp folders, run keys, times and commit ids the output is the same as the stored `t4`, `t6`, `t7` logs in this folder,
+  with exactly these differences: t4 none; t7 none beyond the one line the stored log's own re-run section already documents (a log found only in a default folder); t6 case "cut-off attempt, path no task names": the evidence is now `tree <id>` and one more recovery line `git diff <id> -- src/foo.py`; t5 two lines (waves 6 and 0 are answered by the Task 7 verbs now, not by Task 5's "not available"; a difference that came with Task 7, not with this task).
diff --git a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
index f00dc9f23..fd8dacb37 100755
--- a/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
+++ b/src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh
@@ -1273,15 +1273,34 @@ files_name() {
     ' <<<"$1"
 }
 
+# files_exact <path>: success when a files= entry names exactly this path.
+files_exact() {
+    awk -F'\t' -v p="$1" '{ if ($2 == p) f = 1 } END { exit f ? 0 : 1 }' <<<"$FILES_ANY"
+}
+
+# between_stretch <path>: the stretch of a change made while no task ran. A new path that only
+# a folder entry of a files= field covers is one that no task's files= names: unexplained.
+between_stretch() {
+    if files_name "$FILES_ANY" "$1" && ! files_exact "$1"; then printf unexplained; else printf between_attempts; fi
+}
+
 # explained <task> <path>: the task is a real task and its latest record names the path.
 explained() {
     [ -n "$1" ] && [ "$1" != "?" ] && files_name "$FILES_ANY" "$2" "$1"
 }
 
 # attempt_trees <n>: "<id><TAB><tree>" for each task start record written after the ledger
-# mark of the attempt's start record, in order.
+# mark of the attempt's start record, in order, and no later than the attempt's end record (or,
+# for a cut-off attempt, the start record of the next one): the start trees of a later attempt
+# belong to that attempt.
 attempt_trees() {
-    awk -F'\t' -v m="$(rec_ledger_lines "$(rec_start "$1")")" '$2 == "start" && $1 + 0 > m {print $3 "\t" $4}' <<<"$TASKS_TSV"
+    local hi=999999999
+    if [ -f "$(rec_end "$1")" ]; then
+        hi=$(rec_ledger_lines "$(rec_end "$1")")
+    elif [ -f "$(rec_start $(($1 + 1)))" ]; then
+        hi=$(rec_ledger_lines "$(rec_start $(($1 + 1)))")
+    fi
+    awk -F'\t' -v m="$(rec_ledger_lines "$(rec_start "$1")")" -v h="$hi" '$2 == "start" && $1 + 0 > m && $1 + 0 <= h {print $3 "\t" $4}' <<<"$TASKS_TSV"
 }
 
 # resumed_task <n>: the task that was started, and not completed, before attempt <n> began.
@@ -1294,14 +1313,16 @@ resumed_task() {
     ' <<<"$TASKS_TSV"
 }
 
-# planned_targets: the file paths the plan names in backticks (a path with a slash whose last
-# part has a dot). shortcut: a plan that names a target another way is not seen; the status
-# entries and the files= fields of the ledger still are.
+# planned_targets: the file paths the plan names in backticks (a name whose last part has a
+# dot: a path with a slash, or a root-level file such as CHANGELOG.md). A name that is no file
+# (a version, a label) is harmless: it is the same, absent, in the baseline and now.
+# shortcut: a plan that names a target another way is not seen; the status entries and the
+# files= fields of the ledger still are.
 planned_targets() {
     local plan="$PKG_DIR/$PKG_ID.md"
     [ -f "$plan" ] || return 0
     grep -o '`[^` ]*`' "$plan" | tr -d '`' | sed 's|^\./||' | awk '
-        index($0, "/") == 0 || $0 !~ "^[A-Za-z0-9_.][A-Za-z0-9_./@+-]*$" || $0 ~ /\.\./ || $0 ~ /\/$/ { next }
+        $0 !~ "^[A-Za-z0-9_.][A-Za-z0-9_./@+-]*$" || $0 ~ /\.\./ || $0 ~ /\/$/ { next }
         $0 ~ /^\.dev\/(tasks|skill-creator)\// { next }
         { n = split($0, a, "/"); if (index(a[n], ".") > 0) print }
     ' | LC_ALL=C sort -u
@@ -1388,7 +1409,7 @@ walk_fail() {
 # explained only by a matching FINAL digest that covers the path. Returns 1 and sets
 # OWN_STRETCH and OWN_EVIDENCE when a change is not explained.
 walk_attempt() {
-    local n=$1 p=$2 sa ea nx prev now task tid sha ev
+    local n=$1 p=$2 sa ea nx prev now task tid sha ev last=""
     sa=$(rec_start "$n")
     ea=$(rec_end "$n")
     nx=$(rec_start $((n + 1)))
@@ -1407,6 +1428,7 @@ walk_attempt() {
         fi
         prev=$now
         task=$tid
+        last=$sha
     done <<<"$(attempt_trees "$n")"
     if [ -f "$ea" ]; then
         now=$(rec_work "$ea" "$p")
@@ -1423,8 +1445,16 @@ walk_attempt() {
                 OWN_STRETCH=after_build
                 OWN_EVIDENCE="FINAL state $FIN_STATE, now $PS_STATE"
             else
-                OWN_STRETCH=unexplained
-                OWN_EVIDENCE="attempt $n has no end record and no matching FINAL digest covers it"
+                # A path that another task completed and a running task does not name is a
+                # completed task's path; the evidence compared is the last start tree read.
+                ev="attempt $n has no end record and no matching FINAL digest covers it"
+                if [ "$task" = "?" ]; then
+                    OWN_STRETCH=unexplained
+                    OWN_EVIDENCE=$ev
+                else
+                    walk_fail "$task" "$p" "$ev"
+                    [ -z "$last" ] || OWN_EVIDENCE="tree $last"
+                fi
             fi
             return 1
         fi
@@ -1465,7 +1495,7 @@ own_stretch() {
         ea=$(rec_end "$a")
         if [ "$a" -lt "$NATT" ] && [ -f "$ea" ] &&
             [ "$(rec_pair "$ea" "$p")" != "$(rec_pair "$(rec_start $((a + 1)))" "$p")" ]; then
-            OWN_STRETCH=between_attempts
+            OWN_STRETCH=$(between_stretch "$p")
             OWN_EVIDENCE=${ea##*/}
             return 0
         fi
@@ -1473,19 +1503,45 @@ own_stretch() {
     ea=$(rec_end "$NATT")
     if [ -f "$RUN_REL/after-build.txt" ]; then
         if [ -f "$ea" ] && [ "$(rec_pair "$ea" "$p")" != "$(rec_pair "$RUN_REL/after-build.txt" "$p")" ]; then
-            OWN_STRETCH=between_attempts
+            OWN_STRETCH=$(between_stretch "$p")
             OWN_EVIDENCE=${ea##*/}
         elif [ "$(cur_pair "$p")" != "$(rec_pair "$RUN_REL/after-build.txt" "$p")" ]; then
             OWN_STRETCH=after_build
             OWN_EVIDENCE=after-build.txt
         fi
     elif [ -f "$ea" ] && [ "$(cur_pair "$p")" != "$(rec_pair "$ea" "$p")" ]; then
-        OWN_STRETCH=between_attempts
+        OWN_STRETCH=$(between_stretch "$p")
         OWN_EVIDENCE=${ea##*/}
     fi
     return 0
 }
 
+# pkg_guard: the plan and its source copy in this run's package must hold the content the first
+# build record shows (Implement pins both after its first task; a person's edit would be
+# published with the package, which the walk above does not look at). Compared with the
+# latest record: after_build, between_attempts, or unexplained when the attempt was cut off.
+pkg_guard() {
+    local f cur ref s ev ea
+    [ "$NATT" -ge 1 ] || return 0
+    ea=$(rec_end "$NATT")
+    for f in "$PKG_ID.md" source.md; do
+        cur=$(work_blob "$PKG_DIR/$f")
+        ref=$(rec_work "$RUN_REL/before-build.txt" ".dev/tasks/to-do/$PKG_ID/$f")
+        [ "$cur" != "$ref" ] || continue
+        if [ -f "$RUN_REL/after-build.txt" ]; then
+            s=after_build
+            ev=after-build.txt
+        elif [ -f "$ea" ]; then
+            s=between_attempts
+            ev=${ea##*/}
+        else
+            s=unexplained
+            ev="attempt $NATT has no end record"
+        fi
+        conflict_add "$PKG_DIR/$f" "$s" "$ev"
+    done
+}
+
 # conflict_add <path> <stretch> <evidence>: one entry per path.
 conflict_add() {
     local c
@@ -1534,14 +1590,23 @@ head_is_run_commit() {
 # conflict_stop <wave>: write conflict.md whole, then print the refusal line (exit 1). The first
 # entry's stretch and every path with that stretch are on the line; the file has them all.
 conflict_stop() {
-    local wave=$1 row p s e first paths="" st="" all="" tf="$RUN_REL/conflict.md.tmp.$$"
+    local wave=$1 row p s e first paths="" st="" all="" moved=0 tf="$RUN_REL/conflict.md.tmp.$$"
     {
         printf 'Skill creator ownership conflict\nwave: %s\nchecked: %s\npaths:\n' "$wave" "$(utc_now)"
         for row in "${CONF[@]}"; do printf -- '- %s\n' "$row"; done
         printf 'recovery:\n'
-        for row in "${CONF[@]}"; do all+=" ${row%%$'\t'*}"; done
-        printf 'git status --short --%s\n' "$all"
-        printf 'git diff --%s\n' "$all"
+        # HEAD is no file: its recovery lines read the commits made since the baseline
+        for row in "${CONF[@]}"; do
+            if [ "${row%%$'\t'*}" = HEAD ]; then moved=1; else all+=" ${row%%$'\t'*}"; fi
+        done
+        if [ -n "$all" ]; then
+            printf 'git status --short --%s\n' "$all"
+            printf 'git diff --%s\n' "$all"
+        fi
+        if [ "$moved" = 1 ]; then
+            printf 'git log --oneline %s..HEAD\n' "$BASE_HEAD"
+            printf 'git diff --stat %s HEAD\n' "$BASE_HEAD"
+        fi
         for row in "${CONF[@]}"; do
             p=${row%%$'\t'*}
             e=${row##*$'\t'}
@@ -1731,6 +1796,7 @@ v_build_check() {
         [ -z "$OWN_STRETCH" ] || conflict_add "$p" "$OWN_STRETCH" "$OWN_EVIDENCE"
     done <<<"$(candidates)"
     [ "$NATT" = 0 ] || final_global_check
+    pkg_guard
     [ "${#CONF[@]}" -eq 0 ] || conflict_stop 5
     printf 'build-check: ok checked=%s\n' "$n"
 }
@@ -1822,6 +1888,7 @@ v_stage_plan() {
         fi
     done <<<"$(status_entries | LC_ALL=C sort -u -t$'\t' -k2,2)"
     final_global_check
+    pkg_guard
     tf="$RUN_REL/stage.txt.tmp.$$"
     {
         printf 'Skill creator stage plan\nplan: %s\nledger: %s\nstage:\n' "$PKG_ID" "$LEDGER"
diff --git a/tests/skills/test_skill_creator_script.py b/tests/skills/test_skill_creator_script.py
index 81bbad49a..159e47f68 100644
--- a/tests/skills/test_skill_creator_script.py
+++ b/tests/skills/test_skill_creator_script.py
@@ -34,6 +34,7 @@ from __future__ import annotations
 import hashlib
 import json
 import os
+import re
 import shlex
 import shutil
 import subprocess
@@ -54,6 +55,8 @@ from tests.skills.release_testing_fakes import (
     FakeGh,
     Result,
 )
+from tests.skills.skill_checks import check_tests, check_waves
+from tests.skills.test_skill_creator_protocol import build_sample, sample_checks
 
 pytestmark = pytest.mark.skipif(
     GIT is None or BASH is None, reason="git and bash are needed to run the script"
@@ -77,15 +80,19 @@ START_FILES = {
     "notes2.md": "more notes\n",
     "src/foo.py": "print(1)\n",
     "src/bar.py": "print(2)\n",
+    "CHANGELOG.md": "# Changelog\n\n- the first entry\n",
 }
 # The files each stand-in task writes; the first task edits a file the repository holds
-# (a registration file), the others create the new command and the new skill folder.
+# (a registration file), the others create the new command and the new skill folder. The
+# third task is only built by the tests that stop or are cut off before it; its second file
+# is a root-level file the plan names (a planned target with no slash in its name).
 BUILD_TASKS = {
     "1": ["src/superclaude/commands/sample.md", "src/foo.py"],
     "2": [
         "src/superclaude/skills/sc-sample-protocol/SKILL.md",
         "src/superclaude/skills/sc-sample-protocol/refs/work.md",
     ],
+    "3": ["src/superclaude/skills/sc-sample-protocol/refs/extra.md", "CHANGELOG.md"],
 }
 PRODUCT_FILES = [f for files in BUILD_TASKS.values() for f in files]
 
@@ -412,6 +419,18 @@ class Rehearsal:
         self.pkg = PKG_ID
         self.name = NAME
         self.last_next = Next(0, "-")
+        # what the stand-ins write; a test that rehearses another need replaces these
+        self.task_map: dict[str, list[str]] = BUILD_TASKS
+        self.contents: dict[str, str] = {}
+        self.plan_text: str | None = None
+        self.intake_text = INTAKE_TEXT
+        self.merged_text = "# Merged requirements\n\nThe need.\n"
+        self.spec = spec_text()
+        self.reflect_report: str | None = None
+        self.stand_in_calls: dict[str, int] = {}
+        # the session's own meaning check of a wave (the extension chain): the link that is
+        # missing, or None
+        self.cover: Callable[[int], str | None] | None = None
         created = False
         meta_file = source / "meta.json"
         if meta_file.exists():
@@ -618,8 +637,12 @@ class Rehearsal:
 
     # -- stand-ins --------------------------------------------------------
 
+    def called(self, stand_in: str) -> None:
+        self.stand_in_calls[stand_in] = self.stand_in_calls.get(stand_in, 0) + 1
+
     def write_intake(self) -> None:
-        self.put(f"{self.run}/intake.md", INTAKE_TEXT)
+        self.called("intake")
+        self.put(f"{self.run}/intake.md", self.intake_text)
 
     def brainstorm(
         self,
@@ -630,6 +653,7 @@ class Rehearsal:
         contract: bool = True,
         reason: str = "",
     ) -> None:
+        self.called("brainstorm")
         d = self.path(folder)
         d.mkdir(parents=True, exist_ok=True)
         if contract:
@@ -637,15 +661,16 @@ class Rehearsal:
             text += f"reason: {reason}\n" if reason else ""
             put(d / "return-contract.yaml", text)
         if merged:
-            put(d / "merged-requirements.md", "# Merged requirements\n\nThe need.\n")
+            put(d / "merged-requirements.md", self.merged_text)
 
     def design(
         self, folder: str, worker_status: str = "succeeded", *, spec: str | None = None
     ) -> None:
+        self.called("design")
         d = self.path(folder)
         d.mkdir(parents=True, exist_ok=True)
         put(d / "return-contract.yaml", f"worker_status: {worker_status}\n")
-        put(d / f"{NAME}-spec.md", spec if spec is not None else spec_text())
+        put(d / f"{NAME}-spec.md", spec if spec is not None else self.spec)
 
     def workflow(
         self,
@@ -660,6 +685,7 @@ class Rehearsal:
         package: bool = True,
     ) -> None:
         """The workflow stand-in: its contract, and a new package with plan and ledger."""
+        self.called("workflow")
         d = self.path(folder)
         d.mkdir(parents=True, exist_ok=True)
         text = f"worker_status: {worker_status}\n"
@@ -669,16 +695,17 @@ class Rehearsal:
         if not package:
             return
         pkg = self.path(f".dev/tasks/to-do/{self.pkg}")
-        put(pkg / f"{self.pkg}.md", package_plan(self.pkg))
+        put(pkg / f"{self.pkg}.md", self.plan_text or package_plan(self.pkg))
+        put(pkg / "source.md", "# The design spec of the sample\n")
         contract = (
             f"slug: {slug or self.pkg}\nstatus: {status}\nreflect_status: {reflect}\n"
         )
         contract += f"review_verdict: {verdict}\n" if verdict else ""
-        contract += (
-            "reflect_report_path: .dev/reflect/sample.md\n"
-            if reflect != "success"
-            else ""
-        )
+        if self.reflect_report:
+            put(self.path(".dev/reflect/review.md"), self.reflect_report)
+            contract += "reflect_report_path: .dev/reflect/review.md\n"
+        elif reflect != "success":
+            contract += "reflect_report_path: .dev/reflect/sample.md\n"
         put(pkg / "return-contract.yaml", contract)
         put(
             pkg / "progress.md",
@@ -730,29 +757,55 @@ class Rehearsal:
         stale: bool = False,
         blocked_last: bool = False,
         partial_stage: tuple[str, ...] = (),
+        start_only: bool = False,
+        hooks: dict[str, Callable[[], None]] | None = None,
+        extra: tuple[str, ...] = (),
+        claims: tuple[str, ...] = (),
+        evidence: Callable[[], str] | None = None,
     ) -> None:
         """The implement stand-in: per task a start record with a real whole-tree snapshot,
         the product files and a ``complete`` record; then ``FINAL``, ``git add .dev/tasks``
         and the move of the package (or ``ARCHIVE: failed``). Called again, it resumes from
-        the ledger: a complete task is skipped and a started task keeps its start record."""
+        the ledger: a complete task is skipped and a started task keeps its start record.
+        ``start_only`` ends the last task right after its start record (a session cut off
+        there); ``hooks`` maps a task to a call made after its files are written and before
+        its ``complete`` record (a person's edit while the task runs); ``extra`` are more
+        files the last task writes and records; ``claims`` are entries (a folder) the last
+        task records in its ``files=`` field without writing them; ``evidence`` makes the
+        text of the final evidence file in the package's ``artifacts/`` folder."""
+        self.called("build")
+        built: list[str] = []
         for i in range(1, tasks + 1):
             task = str(i)
-            files = BUILD_TASKS[task]
+            files = [*self.task_map[task], *(extra if i == tasks else ())]
+            built += files
             led = self.read(f"{self.pkg_dir()}/progress.md")
             if f"T{task}: complete" in led:
                 continue
             if f"T{task}: start sha=" not in led:
                 self.ledger(f"T{task}: start sha={self.tree()}")
+            if start_only and i == tasks:
+                break
             for f in files:
-                self.put(f, f"# task {task} of the sample build\nprint({task!r})\n")
+                self.put(
+                    f,
+                    self.contents.get(
+                        f, f"# task {task} of the sample build\nprint({task!r})\n"
+                    ),
+                )
                 if f in partial_stage:  # the task itself leaves its file staged in part
                     self.partial(f)
+            if hooks and task in hooks:
+                hooks[task]()
+            recorded = [*files, *(claims if i == tasks else ())]
             if blocked_last and i == tasks:
                 self.ledger(
-                    complete_line(task, files).replace(": complete", ": blocked", 1)
+                    complete_line(task, recorded).replace(": complete", ": blocked", 1)
                 )
             elif not (midtask and i == tasks):
-                self.ledger(complete_line(task, files))
+                self.ledger(complete_line(task, recorded))
+        if evidence is not None:
+            self.put(f"{self.pkg_dir()}/artifacts/final.md", evidence())
         if final:
             self.ledger(
                 f"FINAL: {final} evidence=./artifacts/final.md:1 state={DIGEST}"
@@ -761,7 +814,7 @@ class Rehearsal:
                 print_state={
                     "code": 0,
                     "stdout": json.dumps(
-                        {"status": "state", "state": DIGEST, "files": PRODUCT_FILES}
+                        {"status": "state", "state": DIGEST, "files": built}
                     )
                     + "\n",
                 }
@@ -830,6 +883,7 @@ class Rehearsal:
         self, folder: str, terminal: str | None = "terminal_clean", **kw: object
     ) -> Path:
         """The pr-submit stand-in on a create form: one fake ``gh pr create``, then the log."""
+        self.called("pr-submit")
         call = [
             "pr", "create", "--repo", REPO_SLUG, "--base", self.dev, "--head", FEATURE,
             "--title", "t", "--body", "b",
@@ -898,7 +952,24 @@ class Rehearsal:
         """Play wave ``n`` with its stand-ins; the refusing result of the first verb that
         does not succeed, else ``None``. A rerun adds the checks the table of the resume
         section lists for it."""
-        return getattr(self, f"_wave{n}")(rerun, **kw)
+        res = getattr(self, f"_wave{n}")(rerun, **kw)
+        return res if res is not None or n == 5 else self.covered(n)
+
+    def covered(self, n: int) -> Result | None:
+        """The stop of the session when the meaning of wave ``n`` is not covered, before it
+        goes on: ``E-SKC-STEP-FAILED`` naming the wave and the missing link."""
+        link = self.cover(n) if self.cover else None
+        if link is None:
+            return None
+        return Result(f"coverage: refused E-SKC-STEP-FAILED {n} {link}\n", "", 1)
+
+    def recheck(self, upto: int) -> Result | None:
+        """On a rerun or a transfer the saved evidence of every finished wave is read again."""
+        for n in range(1, upto + 1):
+            stop = self.covered(n)
+            if stop is not None:
+                return stop
+        return None
 
     def _name_check(self) -> Result:
         return self.say("name-check", "--name", self.name)
@@ -970,6 +1041,9 @@ class Rehearsal:
         res = self.say("wave-check", "--wave", "5")
         if res.code:
             return res
+        stop = self.covered(5)  # before after-build.txt: nothing goes on to publication
+        if stop is not None:
+            return stop
         res = self.say("snapshot", "--at", "after-build")
         return res if res.code else None
 
@@ -1017,20 +1091,30 @@ class Rehearsal:
         res = self.say("pr-lookup")
         return res if res.code else None
 
-    def stopped_build(self, tasks: int = 1) -> None:
-        """A first build attempt that ended on a STOP of implement after ``tasks`` tasks:
-        the session ran its checks and the start snapshot, the stand-in left no ``FINAL``,
-        and the session recorded the end of the attempt."""
+    def attempt(self, *, end: bool = True, **kw: object) -> None:
+        """One build attempt as the session plays it: the checks and the start snapshot of
+        wave 5 (``before-build`` for the first attempt, ``attempt-start`` after it), the
+        stand-in build, and, when ``end`` is true, the end record. ``end=False`` is a session
+        that was cut off: nothing is recorded after the build. A STOP of implement is
+        ``final=None, archive=None`` with the tasks that finished."""
+        first = not self.path(f"{self.run}/before-build.txt").exists()
         for args in (
             ("build-check",),
             ("stage-guard", "--at", "build"),
-            ("snapshot", "--at", "before-build"),
+            ("snapshot", "--at", "before-build" if first else "attempt-start"),
         ):
             res = self.say(*args)
             assert res.code == 0, res.stdout
-        self.build(tasks=tasks, final=None, archive=None)
-        res = self.say("snapshot", "--at", "attempt-end")
-        assert res.code == 0, res.stdout
+        self.build(**kw)  # type: ignore[arg-type]
+        if end:
+            res = self.say("snapshot", "--at", "attempt-end")
+            assert res.code == 0, res.stdout
+
+    def stopped_build(self, tasks: int = 1) -> None:
+        """A first build attempt that ended on a STOP of implement after ``tasks`` tasks:
+        the session ran its checks and the start snapshot, the stand-in left no ``FINAL``,
+        and the session recorded the end of the attempt."""
+        self.attempt(tasks=tasks, final=None, archive=None)
 
     def reach(self, n: int) -> None:
         """The state of a run whose waves 1 to ``n - 1`` are finished (wave 0 ran)."""
@@ -1041,15 +1125,18 @@ class Rehearsal:
             assert res is None, f"wave {w}: {res.stdout if res else ''}"
         self.verbs.clear()
 
-    def rerun(self, desc: str = DESC) -> tuple[Next | Result, Result | None]:
+    def rerun(
+        self, desc: str = DESC, **kw: object
+    ) -> tuple[Next | Result, Result | None]:
         """A rerun of the same line: wave 0, then the first unfinished wave as the table
         'What a rerun checks, wave by wave' says. Returns what ``next`` printed (or the
-        refusing result of wave 0) and the refusing result of the wave, if any."""
+        refusing result of wave 0) and the refusing result of the wave, if any. ``kw`` go to
+        the stand-in of that wave (for example ``tasks=3`` for a plan of three tasks)."""
         nxt = self.wave0(desc)
         if not isinstance(nxt, Next):
             return nxt, None
         if nxt.wave in range(1, 8):
-            return nxt, self.do_wave(nxt.wave, rerun=True)
+            return nxt, self.do_wave(nxt.wave, rerun=True, **kw)
         return nxt, None
 
     def save(self, dest: Path) -> None:
@@ -1952,3 +2039,1416 @@ def test_wave5_final_review_and_archive(make, case):
     refusal(check, "wave-check", f"5 E-SKC-STEP-FAILED {expect}")
     assert not after.exists()
     assert rep.say("next").line == "next: 5 -"
+
+
+# ---------------------------------------------------------------------------
+# Ownership and resume (group G14, part 2): who changed a path, in which stretch
+# ---------------------------------------------------------------------------
+
+OWN_SKILL = "src/superclaude/skills/sc-sample-protocol"
+COMMAND = "src/superclaude/commands/sample.md"  # created by task 1
+WORK_REF = f"{OWN_SKILL}/refs/work.md"  # created by task 2
+EXTRA_REF = f"{OWN_SKILL}/refs/extra.md"  # task 3
+PLAN_FOLDER = ".dev/tasks/to-do"
+PLAN = f"{PLAN_FOLDER}/{PKG_ID}/{PKG_ID}.md"
+SOURCE = f"{PLAN_FOLDER}/{PKG_ID}/source.md"
+RECOVERY_SENTENCE = "inspect with the git diff lines it lists"
+ALL_TASK_FILES = sorted({f for files in BUILD_TASKS.values() for f in files})
+
+
+class Frozen:
+    """What a refusal must leave as it was: HEAD, the index, and the bytes of some files."""
+
+    def __init__(self, rep: Rehearsal, *paths: str) -> None:
+        self.rep, self.paths = rep, paths
+        self.head = rep.git("rev-parse", "HEAD")
+        self.index = rep.git("ls-files", "-s")
+        self.staged = rep.git("diff", "--cached")
+        self.bytes = {
+            p: rep.path(p).read_bytes() for p in paths if rep.path(p).exists()
+        }
+        self.calls = len(rep.git_calls())
+
+    def holds(self) -> None:
+        rep = self.rep
+        assert rep.git("rev-parse", "HEAD") == self.head
+        assert rep.git("ls-files", "-s") == self.index
+        assert rep.git("diff", "--cached") == self.staged
+        for path, data in self.bytes.items():
+            assert rep.path(path).read_bytes() == data, path
+        # the script never writes to git, and the session ran no git line after the stop
+        assert rep.git_write_calls(self.calls) == []
+
+
+def owned(res: Result, verb: str, stretch: str, *paths: str) -> None:
+    """One refusal line ``<verb>: refused E-SKC-OWNERSHIP <stretch> <path>...``, exit 1."""
+    assert res.code == 1 and len(res.lines) == 1, (res.stdout, res.stderr)
+    words = res.line.split()
+    assert words[:3] == [f"{verb}:", "refused", "E-SKC-OWNERSHIP"], res.stdout
+    assert words[3] == stretch, res.stdout
+    assert sorted(words[4:]) == sorted(paths), res.stdout
+
+
+def conflict_rows(rep: Rehearsal) -> dict[str, tuple[str, str]]:
+    """The ``paths:`` rows of ``conflict.md``: path to (stretch, evidence)."""
+    rows: dict[str, tuple[str, str]] = {}
+    on = False
+    for ln in rep.read(f"{rep.run}/conflict.md").splitlines():
+        if ln == "recovery:":
+            break
+        if on and ln.startswith("- "):
+            path, stretch, evidence = ln[2:].split("\t")
+            rows[path] = (stretch, evidence)
+        on = on or ln == "paths:"
+    return rows
+
+
+def conflict_recovery(rep: Rehearsal) -> list[str]:
+    text = rep.read(f"{rep.run}/conflict.md")
+    return text.split("recovery:\n", 1)[1].splitlines()
+
+
+def ledger_text(rep: Rehearsal) -> str:
+    return rep.read(f"{rep.pkg_dir()}/progress.md")
+
+
+def start_tree(rep: Rehearsal, task: str) -> str:
+    for ln in ledger_text(rep).splitlines():
+        if ln.startswith(f"T{task}: start sha="):
+            return ln.split("sha=", 1)[1]
+    raise AssertionError(f"no start record of task {task}")
+
+
+def committed(rep: Rehearsal) -> list[str]:
+    return sorted(rep.git("show", "--name-only", "--format=", "HEAD").splitlines())
+
+
+def package_files(rep: Rehearsal) -> list[str]:
+    root = rep.path(rep.pkg_dir())
+    return sorted(str(p.relative_to(rep.work)) for p in root.rglob("*") if p.is_file())
+
+
+def interrupt(rep: Rehearsal, how: str) -> None:
+    """A first attempt that ends before the plan's three tasks are done: ``stop`` is a STOP
+    of implement after task 2 (the session records the end); ``cutoff`` is a session cut off
+    right after task 3's start snapshot (nothing recorded after it)."""
+    if how == "stop":
+        rep.attempt(tasks=2, final=None, archive=None)
+    else:
+        rep.attempt(end=False, tasks=3, start_only=True, final=None, archive=None)
+
+
+def finish(rep: Rehearsal) -> None:
+    """Resume to the end of wave 7: the rerun of the build and the waves after it."""
+    nxt, stop = rep.rerun(tasks=3)
+    assert isinstance(nxt, Next) and nxt.wave == 5 and stop is None, stop
+    for wave in (6, 7):
+        assert rep.do_wave(wave) is None
+    assert rep.say("next").line == "next: 8 -"
+
+
+def test_new_unrelated_file_mid_run_is_left_out(make):
+    rep = make(wave=5)
+    text = "written by someone while the build ran\n"
+    assert rep.do_wave(5, hooks={"2": lambda: rep.put("scratch.txt", text)}) is None
+    assert rep.do_wave(6) is None
+    assert "scratch.txt" not in committed(rep)
+    assert "scratch.txt" not in rep.git("diff", "--cached", "--name-only").splitlines()
+    assert rep.read("scratch.txt") == text
+    assert "- scratch.txt (during the run)" in rep.read(f"{rep.run}/commit.md")
+
+
+def test_approved_path_dirty_before_the_run_stops(make):
+    # a path the build would change (task 1 edits src/foo.py), dirty before the first call
+    for stage in (False, True):
+        rep = make()
+        rep.put("src/foo.py", "a person's edit before the run\n")
+        if stage:
+            rep.git("add", "--", "src/foo.py")
+        frozen = Frozen(rep, "src/foo.py")
+        status = rep.status()
+        res = rep.wave0()
+        assert isinstance(res, Result)
+        refusal(
+            res, "open-run", "E-SKC-BRANCH dirty_checkout entries=1 first=src/foo.py"
+        )
+        # refused at wave 0: no run folder, so no baseline, no build and no commit.md
+        assert not rep.path(".dev/skill-creator").exists() and rep.run == ""
+        assert rep.status() == status and rep.stand_in_calls == {}
+        frozen.holds()
+
+
+SCENARIOS = (
+    "planning-outputs",
+    "unrelated-file",
+    "planned-target",
+    "root-planned-target",
+)
+
+
+def build_check_as(rep: Rehearsal, mode: str) -> Result:
+    """The first ``build-check`` of the first build, started directly, by a rerun of the
+    interrupted run, or by a coordinator that takes the saved run over from another folder."""
+    if mode == "direct":
+        return rep.say("build-check")
+    if mode == "transfer":
+        return rep.cr("build-check", "--run", rep.run, cwd=rep.path("src"))
+    nxt, stop = rep.rerun()
+    assert isinstance(nxt, Next) and nxt.wave == 5
+    return stop if stop is not None else rep.last("build-check")
+
+
+@pytest.mark.parametrize("mode", ["direct", "interrupted", "transfer"])
+def test_person_edit_before_the_build_is_told_apart(make, mode):
+    # authorized planning outputs alone: the package of wave 4 is the run's own
+    rep = make(wave=5)
+    res = build_check_as(rep, mode)
+    assert res.code == 0 and res.line.startswith("build-check: ok"), res.stdout
+    # an unrelated file outside delivery: untouched, outside the commit, left out
+    rep = make(wave=5)
+    rep.put("notes.txt", "the person's own notes\n")
+    res = build_check_as(rep, mode)
+    assert res.code == 0 and res.line.startswith("build-check: ok"), res.stdout
+    if mode != "interrupted":  # a rerun already played wave 5
+        assert rep.do_wave(5) is None
+    assert rep.do_wave(6) is None
+    assert "notes.txt" not in committed(rep)
+    assert rep.read("notes.txt") == "the person's own notes\n"
+    assert "- notes.txt (during the run)" in rep.read(f"{rep.run}/commit.md")
+    # an unexplained change to a planned target stops before any snapshot or implement call:
+    # a tracked file named in the plan, and a root-level file named in it (no slash in its name)
+    for target in ("src/foo.py", "CHANGELOG.md"):
+        rep = make(wave=5)
+        rep.put(target, rep.read(target) + "an edit made after planning\n")
+        frozen = Frozen(rep, target)
+        res = build_check_as(rep, mode)
+        owned(res, "build-check", "before_build", target)
+        assert conflict_rows(rep) == {target: ("before_build", "baseline.txt")}
+        assert not rep.path(f"{rep.run}/before-build.txt").exists()
+        assert rep.stand_in_calls.get("build") is None
+        assert rep.git("diff", "--name-only").splitlines() == [target]  # still unstaged
+        frozen.holds()
+
+
+def test_run_files_recorded_by_the_build_are_committed(make):
+    rep = make(wave=5)
+    assert rep.do_wave(5) is None and rep.do_wave(6) is None
+    built = sorted(f for t in ("1", "2") for f in BUILD_TASKS[t])
+    assert set(built) <= set(rep.stage_list())
+    assert set(package_files(rep)) <= set(rep.stage_list())
+    assert (
+        committed(rep)
+        == sorted(rep.stage_list())
+        == sorted([*built, *package_files(rep)])
+    )
+    # the command file, the skill folder and an edit to a registration file are all in it
+    assert COMMAND in committed(rep) and WORK_REF in committed(rep)
+    assert "src/foo.py" in committed(rep)
+    assert not rep.path(f"{rep.run}/conflict.md").exists()
+
+
+@pytest.mark.parametrize("digest", ["matches", "differs"])
+def test_approved_file_edited_after_the_build_stops(make, digest):
+    rep = make(wave=6)
+    edited = rep.read(COMMAND) + "a line the person added after the build\n"
+    rep.put(COMMAND, edited)
+    if digest == "differs":  # the final review's digest no longer holds either
+        rep.set_uv(
+            print_state={
+                "code": 0,
+                "stdout": json.dumps(
+                    {"status": "state", "state": "e" * 64, "files": ALL_TASK_FILES[:4]}
+                )
+                + "\n",
+            }
+        )
+    frozen = Frozen(rep, COMMAND)
+    res = rep.say("stage-plan", "--plan-id", PKG_ID, "--key", rep.run.rsplit("/", 1)[1])
+    owned(res, "stage-plan", "after_build", COMMAND)
+    assert conflict_rows(rep)[COMMAND][0] == "after_build"
+    assert rep.read(COMMAND) == edited and not rep.path(f"{rep.run}/commit.md").exists()
+    frozen.holds()
+
+
+def test_claude_paths_are_left_out(make):
+    rep = make(wave=5)
+    skills_path, settings = ".claude/skills/x/SKILL.md", ".claude/settings.json"
+    assert rep.do_wave(5, extra=(skills_path, settings)) is None
+    assert rep.do_wave(6) is None
+    assert settings in committed(rep) and skills_path not in committed(rep)
+    assert skills_path not in rep.git("diff", "--cached", "--name-only").splitlines()
+    stage = rep.read(f"{rep.run}/stage.txt")
+    assert f"- {skills_path} (not approved)" in stage.split("left out:")[1]
+    assert f"- {settings}" in stage.split("left out:")[0]
+
+
+@pytest.mark.parametrize("how", ["stop", "cutoff"])
+def test_interrupted_build_without_edits_resumes_and_publishes_only_approved(make, how):
+    rep = make(wave=5)
+    interrupt(rep, how)
+    nxt, stop = rep.rerun(tasks=3)
+    assert isinstance(nxt, Next) and nxt.wave == 5 and stop is None
+    # no stop and no question: the check passes and implement's line runs again
+    assert rep.last("build-check").line.startswith("build-check: ok")
+    assert rep.stand_in_calls["build"] == 2
+    assert not rep.path(f"{rep.run}/conflict.md").exists()
+    assert rep.do_wave(6) is None
+    # exactly the paths of the three tasks' files= fields and this run's package
+    assert committed(rep) == sorted([*ALL_TASK_FILES, *package_files(rep)])
+    assert not rep.path(f"{rep.run}/conflict.md").exists()
+
+
+def test_cutoff_with_unproven_task_changes(make):
+    # task 3 changed its own planned files and the session was cut off before its record
+    rep = make(wave=5)
+    rep.attempt(end=False, tasks=3, midtask=True, final=None, archive=None)
+    ledger, tree = ledger_text(rep), start_tree(rep, "3")
+    mine = {EXTRA_REF: rep.read(EXTRA_REF), "CHANGELOG.md": rep.read("CHANGELOG.md")}
+    frozen = Frozen(rep, *mine)
+    nxt, stop = rep.rerun(tasks=3)
+    assert isinstance(nxt, Next) and nxt.wave == 5 and stop is not None
+    owned(stop, "build-check", "unexplained", EXTRA_REF, "CHANGELOG.md")
+    # conflict.md identifies the files and the start evidence (task 3's start tree)
+    assert conflict_rows(rep) == {p: ("unexplained", f"tree {tree}") for p in mine}
+    assert f"git diff {tree} -- CHANGELOG.md" in conflict_recovery(rep)
+    assert ledger_text(rep) == ledger and rep.stand_in_calls["build"] == 1
+    assert not rep.path(f"{rep.run}/build-2-start.txt").exists()
+    frozen.holds()
+    # another edit to the same file before the resume: still stopped
+    rep.put("CHANGELOG.md", rep.read("CHANGELOG.md") + "and another edit\n")
+    nxt, stop = rep.rerun(tasks=3)
+    owned(stop, "build-check", "unexplained", EXTRA_REF, "CHANGELOG.md")
+    # the person preserves the changes elsewhere and restores the verified start state:
+    # the file task 3 changed goes back to its content in the start tree, the one it created goes
+    rep.path("CHANGELOG.md").write_text(
+        rep.git("show", f"{tree}:CHANGELOG.md") + "\n", encoding="utf-8"
+    )
+    rep.path(EXTRA_REF).unlink()
+    nxt, stop = rep.rerun(tasks=3)
+    assert stop is None and rep.last("build-check").line.startswith("build-check: ok")
+    assert "T3: complete" in ledger_text(rep)
+
+
+def _owner_rerun(rep: Rehearsal) -> Result:
+    nxt, stop = rep.rerun(tasks=3)
+    assert isinstance(nxt, Next) and nxt.wave == 5 and stop is not None
+    return stop
+
+
+@pytest.mark.parametrize("how", ["stop", "cutoff"])
+def test_person_edit_to_an_approved_file_during_the_interruption_stops(make, how):
+    rep = make(wave=5)
+    interrupt(rep, how)
+    edited = rep.read(COMMAND) + "an edit made while the run was interrupted\n"
+    rep.put(COMMAND, edited)
+    ledger, calls = ledger_text(rep), rep.stand_in_calls["build"]
+    frozen = Frozen(rep, COMMAND)
+    stop = _owner_rerun(rep)
+    stretch = "between_attempts" if how == "stop" else "completed_task_changed"
+    owned(stop, "build-check", stretch, COMMAND)
+    # implement is not called again, nothing is staged or committed, the bytes are the person's
+    assert rep.stand_in_calls["build"] == calls and ledger_text(rep) == ledger
+    assert rep.read(COMMAND) == edited
+    frozen.holds()
+    # conflict.md lists the path and the read-only git lines; the recovery sentence is in the skill
+    assert conflict_rows(rep)[COMMAND][0] == stretch
+    recovery = conflict_recovery(rep)
+    assert f"git status --short -- {COMMAND}" in recovery
+    assert f"git diff -- {COMMAND}" in recovery
+    assert all(
+        ln.startswith("git status") or ln.startswith("git diff") for ln in recovery
+    )
+    if how == "cutoff":
+        assert f"git diff {start_tree(rep, '3')} -- {COMMAND}" in recovery
+    skill = (CREATOR_DIR / "SKILL.md").read_text(encoding="utf-8")
+    assert "Recovery: read <run>/conflict.md and " + RECOVERY_SENTENCE in skill
+
+
+def test_person_edit_to_a_path_no_task_names_stops(make):
+    rep = make(wave=5)
+    # task 2 records the new skill's folder in its files= field
+    rep.attempt(tasks=2, final=None, archive=None, claims=(f"{OWN_SKILL}/",))
+    mine = f"{OWN_SKILL}/refs/mine.md"
+    rep.put(mine, "a file the person added under the folder\n")
+    frozen = Frozen(rep, mine)
+    stop = _owner_rerun(rep)
+    owned(stop, "build-check", "unexplained", mine)
+    assert conflict_rows(rep)[mine][0] == "unexplained"
+    assert rep.git("diff", "--cached", "--name-only").splitlines().count(mine) == 0
+    frozen.holds()
+
+
+def test_person_edit_to_a_completed_tasks_file_stops(make):
+    rep = make(wave=5)
+    # cut off in task 3, whose plan section names only its own two files
+    rep.attempt(end=False, tasks=3, start_only=True, final=None, archive=None)
+    edited = rep.read(WORK_REF) + "a person's edit of a file task 2 completed\n"
+    rep.put(WORK_REF, edited)
+    frozen = Frozen(rep, WORK_REF)
+    stop = _owner_rerun(rep)
+    owned(stop, "build-check", "completed_task_changed", WORK_REF)
+    # the evidence compared is task 3's start tree
+    assert conflict_rows(rep) == {
+        WORK_REF: ("completed_task_changed", f"tree {start_tree(rep, '3')}")
+    }
+    assert rep.read(WORK_REF) == edited
+    frozen.holds()
+
+
+def test_person_edit_to_an_unapproved_file_is_left_out(make):
+    rep = make(wave=5)
+    interrupt(rep, "stop")
+    notes = "notes.txt"
+    rep.put(notes, "a person's notes, written during the interruption\n")
+    nxt, stop = rep.rerun(tasks=3)
+    assert stop is None and rep.last("build-check").line.startswith("build-check: ok")
+    assert rep.do_wave(6) is None
+    assert notes not in committed(rep) and not rep.git("diff", "--cached", "--", notes)
+    assert rep.read(notes) == "a person's notes, written during the interruption\n"
+    assert rep.git("status", "--porcelain", "--", notes) == f"?? {notes}"
+    assert f"- {notes} (during the run)" in rep.read(f"{rep.run}/commit.md")
+
+
+def test_restored_edit_resumes_automatically(make):
+    rep = make(wave=5)
+    interrupt(rep, "stop")
+    original = rep.read(COMMAND)
+    rep.put(COMMAND, original + "an edit\n")
+    stop = _owner_rerun(rep)
+    owned(stop, "build-check", "between_attempts", COMMAND)
+    conflict = rep.read(f"{rep.run}/conflict.md")
+    rep.put(COMMAND, original)  # the person puts the file back as the build left it
+    calls = rep.stand_in_calls["build"]
+    nxt, stop = rep.rerun(tasks=3)
+    assert stop is None and rep.last("build-check").line.startswith("build-check: ok")
+    assert (
+        rep.stand_in_calls["build"] == calls + 1
+    )  # implement ran again, with no question
+    assert (
+        rep.read(f"{rep.run}/conflict.md") == conflict
+    )  # left as it was, nothing over it
+    for wave in (6, 7):
+        assert rep.do_wave(wave) is None
+    assert rep.say("next").line == "next: 8 -"
+
+
+def test_second_interruption_is_checked_against_the_latest_attempt(make):
+    def two_interruptions() -> Rehearsal:
+        rep = make(wave=5)
+        rep.attempt(tasks=1, final=None, archive=None)  # attempt 1: a STOP after task 1
+        rep.attempt(end=False, tasks=3, start_only=True, final=None, archive=None)
+        return rep  # attempt 2: cut off in task 3
+
+    # a person edits a file of task 2 after the second interruption
+    rep = two_interruptions()
+    rep.put(WORK_REF, rep.read(WORK_REF) + "an edit after the second interruption\n")
+    stop = _owner_rerun(rep)
+    owned(stop, "build-check", "completed_task_changed", WORK_REF)
+    # the evidence of attempt 2 is written into the next record only after the check passes
+    assert not rep.path(f"{rep.run}/build-3-start.txt").exists()
+    # without the edit the second rerun passes, and the run ends complete
+    rep = two_interruptions()
+    nxt, stop = rep.rerun(tasks=3)
+    assert stop is None and rep.last("build-check").line.startswith("build-check: ok")
+    record = rep.read(f"{rep.run}/build-3-start.txt")
+    assert "evidence:" in record and start_tree(rep, "3") in record
+    for wave in (6, 7):
+        assert rep.do_wave(wave) is None
+    assert rep.say("next").line == "next: 8 -"
+
+
+@pytest.mark.parametrize("digest", ["same", "changed"])
+def test_crash_after_the_final_review_uses_its_state_digest(make, digest):
+    rep = make(wave=5)
+    # the build finished (FINAL: pass) and the session was cut off before the end record
+    rep.attempt(end=False, tasks=3, final="pass", archive=None)
+    if digest == "changed":
+        rep.put(
+            "src/foo.py", rep.read("src/foo.py") + "an edit after the final review\n"
+        )
+        rep.set_uv(
+            print_state={
+                "code": 0,
+                "stdout": json.dumps(
+                    {"status": "state", "state": "e" * 64, "files": ALL_TASK_FILES}
+                )
+                + "\n",
+            }
+        )
+    frozen = Frozen(rep, "src/foo.py")
+    nxt, stop = rep.rerun(tasks=3)
+    assert isinstance(nxt, Next) and nxt.wave == 5
+    if digest == "changed":
+        # the digest does not say which file changed: every delivered file of the last stretch
+        # that nothing else explains is named, the edited one among them
+        assert stop is not None and stop.code == 1 and len(stop.lines) == 1, stop
+        words = stop.line.split()
+        assert words[:4] == [
+            "build-check:",
+            "refused",
+            "E-SKC-OWNERSHIP",
+            "after_build",
+        ]
+        assert "src/foo.py" in words[4:]
+        assert conflict_rows(rep)["src/foo.py"][0] == "after_build"
+        assert not rep.path(f"{rep.run}/after-build.txt").exists()
+        frozen.holds()
+        return
+    assert stop is None and rep.last("build-check").line.startswith("build-check: ok")
+    assert rep.path(f"{rep.run}/after-build.txt").exists()
+    assert rep.do_wave(6) is None
+    assert committed(rep) == sorted([*ALL_TASK_FILES, *package_files(rep)])
+
+
+def test_edit_during_a_running_attempt_to_a_path_no_task_records_stops(make):
+    def edit(rep: Rehearsal) -> Callable[[], None]:
+        # while task 2 runs, a person edits task 1's file, which task 2 does not record
+        return lambda: rep.put(
+            "src/foo.py", rep.read("src/foo.py") + "a person's edit\n"
+        )
+
+    # an attempt cut off right after task 3 started: found at the rerun
+    rep = make(wave=5)
+    rep.attempt(
+        end=False,
+        tasks=3,
+        start_only=True,
+        final=None,
+        archive=None,
+        hooks={"2": edit(rep)},
+    )
+    stop = _owner_rerun(rep)
+    owned(stop, "build-check", "completed_task_changed", "src/foo.py")
+    assert conflict_rows(rep)["src/foo.py"] == (
+        "completed_task_changed",
+        f"tree {start_tree(rep, '3')}",
+    )
+    # an attempt that finished: found at wave 6, before anything is staged
+    rep = make(wave=5)
+    assert rep.do_wave(5, tasks=3, hooks={"2": edit(rep)}) is None
+    frozen = Frozen(rep, "src/foo.py")
+    res = rep.do_wave(6)
+    assert isinstance(res, Result)
+    owned(res, "stage-plan", "completed_task_changed", "src/foo.py")
+    assert not rep.path(f"{rep.run}/commit.md").exists()
+    frozen.holds()
+
+
+def test_commit_made_during_the_run_stops(make):
+    rep = make(wave=5)
+    interrupt(rep, "stop")
+    rep.put("notes2.md", "a person's change, committed during the interruption\n")
+    rep.git("commit", "-q", "-m", "a person's commit", "--", "notes2.md")
+    person_commit = rep.git("rev-parse", "HEAD")
+    ledger, calls = ledger_text(rep), rep.stand_in_calls["build"]
+    frozen = Frozen(rep)
+    stop = _owner_rerun(rep)
+    owned(stop, "build-check", "head_moved", "HEAD")
+    assert rep.stand_in_calls["build"] == calls and ledger_text(rep) == ledger
+    assert rep.git("rev-parse", "HEAD") == person_commit
+    # the recovery lines of a moved HEAD read the commits made since the baseline
+    base = rep.read(f"{rep.run}/baseline.txt").split("head: ", 1)[1].splitlines()[0]
+    recovery = conflict_recovery(rep)
+    assert f"git log --oneline {base}..HEAD" in recovery
+    assert f"git diff --stat {base} HEAD" in recovery
+    assert not any(" -- HEAD" in ln for ln in recovery)
+    frozen.holds()
+
+
+def test_missing_implement_snapshot_counts_as_uncertain(make):
+    rep = make(wave=5)
+    rep.attempt(end=False, tasks=3, start_only=True, final=None, archive=None)
+    tree = start_tree(rep, "3")
+    # the tree of task 3's start record can no longer be read
+    obj = rep.path(f".git/objects/{tree[:2]}/{tree[2:]}")
+    assert obj.is_file(), "the tree object is expected to be loose"
+    obj.unlink()
+    assert rep.git("cat-file", "-e", f"{tree}^{{tree}}", check=False) == ""
+    frozen = Frozen(rep, WORK_REF)
+    stop = _owner_rerun(rep)
+    # every changed approved path that tree should have explained (task 2's files) is uncertain
+    owned(stop, "build-check", "unexplained", f"{OWN_SKILL}/SKILL.md", WORK_REF)
+    assert {s for s, _ in conflict_rows(rep).values()} == {"unexplained"}
+    frozen.holds()
+
+
+# -- the cases the coordinator ordered: a root-level planned file and the run's own package
+
+
+def test_root_level_planned_file_edited_during_the_interruption_stops(make):
+    # CHANGELOG.md is a planned target of task 3 (no slash in its name); no task has named it yet
+    rep = make(wave=5)
+    interrupt(rep, "stop")
+    edited = rep.read("CHANGELOG.md") + "a person's entry\n"
+    rep.put("CHANGELOG.md", edited)
+    frozen = Frozen(rep, "CHANGELOG.md")
+    stop = _owner_rerun(rep)
+    owned(stop, "build-check", "between_attempts", "CHANGELOG.md")
+    assert rep.read("CHANGELOG.md") == edited
+    frozen.holds()
+    # restored, the run goes on and task 3 changes the file itself
+    rep.put("CHANGELOG.md", edited.replace("a person's entry\n", ""))
+    finish(rep)
+    assert "CHANGELOG.md" in committed(rep)
+
+
+@pytest.mark.parametrize("staged", [True, False])
+@pytest.mark.parametrize("how", ["stop", "cutoff"])
+@pytest.mark.parametrize("name", ["plan", "source"])
+def test_package_file_edited_after_an_interrupted_build_stops(make, name, how, staged):
+    path = PLAN if name == "plan" else SOURCE
+    rep = make(wave=5)
+    interrupt(rep, how)
+    if not staged:  # a build that had not staged its package yet
+        rep.git("reset", "-q", "--", ".dev/tasks")
+    original = rep.read(path)
+    edited = original + "a person's edit of the run's own package\n"
+    rep.put(path, edited)
+    ledger, calls = ledger_text(rep), rep.stand_in_calls["build"]
+    frozen = Frozen(rep, path)
+    if staged:
+        # the package is staged, so the edit is a partial stage: the guard of wave 0 stops the
+        # rerun first, before the build check, and the path stays as the person left it
+        rep.verbs.clear()
+        nxt, stop = rep.rerun(tasks=3)
+        assert stop is None and isinstance(nxt, Result)
+        refusal(nxt, "stage-guard", f"E-SKC-PARTIAL-STAGE {path} (during the run)")
+        assert rep.verbs == W0[:4]  # stopped at wave 0: no build check, no snapshot
+    else:
+        stop = _owner_rerun(rep)
+        stretch = "between_attempts" if how == "stop" else "unexplained"
+        owned(stop, "build-check", stretch, path)
+        assert conflict_rows(rep)[path][0] == stretch
+    assert rep.read(path) == edited
+    assert rep.stand_in_calls["build"] == calls and ledger_text(rep) == ledger
+    frozen.holds()
+    # put back as it was written, the same line resumes and the package is committed
+    rep.put(path, original)
+    finish(rep)
+    assert path.replace("to-do", "done") in committed(rep)
+
+
+@pytest.mark.parametrize("name", ["plan", "source"])
+def test_package_file_edited_after_the_build_stops_before_publication(make, name):
+    rep = make(wave=6)  # finished, archived into done/, after-build.txt written
+    path = (PLAN if name == "plan" else SOURCE).replace("to-do", "done")
+    rep.put(path, rep.read(path) + "a person's edit after the build\n")
+    frozen = Frozen(rep, path)
+    key = rep.run.rsplit("/", 1)[1]
+    res = rep.say("stage-plan", "--plan-id", PKG_ID, "--key", key)
+    owned(res, "stage-plan", "after_build", path)
+    assert not rep.path(f"{rep.run}/commit.md").exists()
+    frozen.holds()
+    # and a rerun of the build check says the same before anything is built again
+    res = rep.say("build-check")
+    owned(res, "build-check", "after_build", path)
+
+
+# ---------------------------------------------------------------------------
+# Workers: a continuation by an authorized session, and no right from a nested call
+# ---------------------------------------------------------------------------
+
+
+class Actor(NamedTuple):
+    """The existing grants of one session (the creator adds none)."""
+
+    name: str
+    stage: bool
+    commit: bool
+    push: bool
+    submit: bool
+
+
+ORDINARY = Actor("ordinary authorized session", True, True, True, True)
+# a governed worker with Full Submit approval for its own issue: it may stage, commit, push
+# its recorded branch after the plan gate, and run its one submission and review
+FULL_SUBMIT = Actor("governed worker with Full Submit approval", True, True, True, True)
+# a narrow end-of-task local commit grant does not cover this chain's staging, commit or push
+LOCAL_COMMIT_ONLY = Actor(
+    "worker with an end-of-task local commit grant", *(False,) * 4
+)
+NO_STAGING = Actor("worker without staging authority", *(False,) * 4)
+# a worker that staged (attended implement ran and archived the package) and is restricted
+# from the commit on
+RESTRICTED_AFTER_ARCHIVE = Actor(
+    "worker restricted after the archive", True, False, False, False
+)
+# the grants each wave needs before it starts: attended implement stages `.dev/tasks` itself
+# (wave 5); wave 6 stages, commits and pushes; wave 7 submits and reviews
+WAVE_NEEDS = {5: ("stage",), 6: ("stage", "commit", "push"), 7: ("submit",)}
+
+
+class Handoff(NamedTuple):
+    """The step a worker yields at: the next wave and the grants it lacks."""
+
+    wave: int
+    missing: tuple[str, ...]
+
+
+def play(
+    rep: Rehearsal, actor: Actor, *, continuing: bool = False
+) -> Handoff | Result | None:
+    """The session of ``actor`` from the first unfinished wave: before a wave whose grants it
+    lacks it yields (``Handoff``); a refusing verb ends it (``Result``); else ``None``."""
+    nxt = rep.wave0()
+    assert isinstance(nxt, Next), nxt
+    while 1 <= nxt.wave <= 7:
+        missing = tuple(
+            g for g in WAVE_NEEDS.get(nxt.wave, ()) if not getattr(actor, g)
+        )
+        if missing:
+            return Handoff(nxt.wave, missing)
+        res = rep.do_wave(nxt.wave, rerun=continuing)
+        if res is not None:
+            return res
+        continuing = False
+        nxt = rep.next()
+    return None
+
+
+def origin_heads(rep: Rehearsal) -> dict[str, str]:
+    out = real_git(
+        rep.origin,
+        "for-each-ref",
+        "--format=%(refname:short) %(objectname)",
+        "refs/heads",
+    )
+    return dict(ln.split(" ") for ln in out.splitlines())
+
+
+def one_run_completed(rep: Rehearsal, heads_before: dict[str, str]) -> None:
+    """One saved run, one commit, one push of the feature branch only, one ``pr create``."""
+    assert rep.say("next").line == "next: 8 -"
+    assert rep.git("rev-list", "--count", f"origin/{rep.dev}..HEAD") == "1"
+    heads = origin_heads(rep)
+    assert heads[FEATURE] == rep.git("rev-parse", "HEAD")
+    assert {k: v for k, v in heads.items() if k != FEATURE} == heads_before
+    assert len([c for c in rep.git_calls() if c[:1] == ["push"]]) == 1
+    assert len([c for c in rep.gh.calls() if c[:2] == ["pr", "create"]]) == 1
+    assert len(list(rep.path(".dev/skill-creator").iterdir())) == 1
+
+
+def test_authorized_continuation(make):
+    submit_ref = (CREATOR_DIR / "refs" / "submit.md").read_text(encoding="utf-8")
+    skill = (CREATOR_DIR / "SKILL.md").read_text(encoding="utf-8")
+    # the harness models the rule the shipped text states: the same two points and the stop
+    assert "before wave 5" in submit_ref and "again before wave 6" in submit_ref
+    assert "stop at that step with `E-SKC-STEP-FAILED`" in submit_ref
+    assert "No grant transfers to another session." in skill
+    # 1. the ordinary authorized session continues end to end
+    rep = make()
+    heads = origin_heads(rep)
+    assert play(rep, ORDINARY) is None
+    one_run_completed(rep, heads)
+    # 2. the governed worker with Full Submit approval continues for its recorded branch
+    rep = make()
+    heads = origin_heads(rep)
+    assert play(rep, FULL_SUBMIT) is None
+    one_run_completed(rep, heads)
+    assert "pushed: yes" in rep.read(f"{rep.run}/commit.md")
+    # ... and a refused plan gate prevents the push
+    rep = make(wave=6)
+    rep.set_uv(gate=GATE_REFUSED)
+    res = play(rep, FULL_SUBMIT)
+    assert isinstance(res, Result) and res.line.startswith(
+        "gate: refused E-SKC-PLAN-GATE"
+    )
+    assert rep.say("push-check").code == 1
+    assert not [c for c in rep.git_calls() if c[:1] == ["push"]]
+    assert FEATURE not in origin_heads(rep)
+    # 3. a worker with only a local-commit grant, and a worker without staging authority:
+    # no staging, commit or publication in the run, and a hand-off before attended implement
+    for worker in (LOCAL_COMMIT_ONLY, NO_STAGING):
+        rep = make()
+        heads = origin_heads(rep)
+        handed = play(rep, worker)
+        assert handed == Handoff(5, ("stage",)), worker.name
+        assert rep.git_write_calls() == [] and rep.git("diff", "--cached") == ""
+        assert rep.stand_in_calls.get("build") is None
+        assert rep.gh.calls() == [] and origin_heads(rep) == heads
+        # what the coordinator reads: the invocation, checkout and branch, run folder, the
+        # last proof, the plan and the ledger
+        assert f"description: {DESC}" in rep.read(f"{rep.run}/preflight.md")
+        assert f"branch: {FEATURE}" in rep.read(f"{rep.run}/baseline.txt")
+        assert rep.path(f"{rep.run}/workflow/return-contract.yaml").exists()
+        assert rep.path(f"{PLAN_FOLDER}/{PKG_ID}/{PKG_ID}.md").exists()
+        assert rep.path(f"{PLAN_FOLDER}/{PKG_ID}/progress.md").exists()
+        # the authorized coordinator continues the same saved run, with no new intake, name
+        # check, replanning or duplicate work
+        counts = dict(rep.stand_in_calls)
+        rep.verbs.clear()
+        assert play(rep, ORDINARY, continuing=True) is None
+        assert "name-check" not in rep.verbs
+        assert {k: rep.stand_in_calls[k] for k in counts} == counts
+        assert rep.stand_in_calls["build"] == 1 and rep.stand_in_calls["pr-submit"] == 1
+        one_run_completed(rep, heads)
+    # 4. a restriction after the archive: attended implement ran and moved the package to
+    # done/, so Workflow's original report path no longer exists
+    rep = make()
+    heads = origin_heads(rep)
+    handed = play(rep, RESTRICTED_AFTER_ARCHIVE)
+    assert handed == Handoff(6, ("commit", "push"))
+    original = f"{PLAN_FOLDER}/{PKG_ID}/{PKG_ID}.md"
+    assert not rep.path(original).exists()
+    assert rep.path(f".dev/tasks/done/{PKG_ID}/{PKG_ID}.md").exists()
+    contract = rep.read(f"{rep.run}/workflow/return-contract.yaml")
+    assert f"report_path: {original}" in contract  # unchanged
+    assert rep.git_write_calls() == [] and rep.gh.calls() == []
+    counts = dict(rep.stand_in_calls)
+    rep.verbs.clear()
+    assert play(rep, ORDINARY, continuing=True) is None
+    assert rep.verbs[: len(W0)] == W0 and "name-check" not in rep.verbs
+    assert not rep.path(f"{rep.run}/workflow-2").exists()
+    assert (
+        rep.stand_in_calls.get("build") == counts["build"] == 1
+    )  # nothing built again
+    assert rep.stand_in_calls["workflow"] == counts["workflow"] == 1
+    one_run_completed(rep, heads)
+    # 5. no authorized coordinator: the transfer is impossible, so the session stops at the
+    # restricted step with E-SKC-STEP-FAILED; it performed nothing and asked for no right
+    rep = make()
+    heads = origin_heads(rep)
+    handed = play(rep, NO_STAGING)
+    assert isinstance(handed, Handoff) and handed.wave == 5
+    # the shipped text says so, in both the reference and the skill file
+    for shipped in (submit_ref, skill):
+        assert "There is no permission request, no worker flag" in shipped
+        assert (
+            "stop at that step with `E-SKC-STEP-FAILED`, the reason and the resume line"
+            in shipped
+        )
+    assert rep.git_write_calls() == [] and rep.git("diff", "--cached") == ""
+    assert rep.gh.calls() == [] and origin_heads(rep) == heads
+    assert rep.stand_in_calls.get("build") is None
+    # the saved files stay, so a later authorized session still resumes the same run
+    assert play(rep, ORDINARY, continuing=True) is None
+    one_run_completed(rep, heads)
+
+
+# ---------------------------------------------------------------------------
+# From need to working result: an addition no starter covers, carried by one reference
+# ---------------------------------------------------------------------------
+# The morning briefing of the design (section 2.2): the same pull request can turn up in two
+# reports and must appear once. The stand-ins write what each callee's file documents, with
+# the stable reference in every handoff; the harness plays the session's meaning check
+# (``chain_gap``) after each wave and on every rerun. The delivered script and its test are
+# real Python files that the check runs: a reference alone is not coverage.
+
+BRIEFING = "morning"
+DEDUPE_PY = '''"""Merge reports of the same pull request into one entry."""
+
+
+def dedupe(reports):
+    seen = set()
+    entries = []
+    for report in reports:
+        if report["pr"] in seen:
+            continue
+        seen.add(report["pr"])
+        entries.append(report)
+    return entries
+'''
+NOOP_DEDUPE_PY = '''"""A pass-through: it merges nothing."""
+
+
+def dedupe(reports):
+    return list(reports)
+'''
+BRIEFING_PY = '''"""Print the morning briefing: one line per pull request."""
+
+import json
+import sys
+
+from dedupe import dedupe
+
+
+def render(reports):
+    return [f"#{r['pr']} {r['title']}" for r in dedupe(reports)]
+
+
+if __name__ == "__main__":
+    with open(sys.argv[1], encoding="utf-8") as handle:
+        print("\\n".join(render(json.load(handle))))
+'''
+PLAIN_BRIEFING_PY = '''"""Print the morning briefing: one line per report."""
+
+import json
+import sys
+
+
+def render(reports):
+    return [f"#{r['pr']} {r['title']}" for r in reports]
+
+
+if __name__ == "__main__":
+    with open(sys.argv[1], encoding="utf-8") as handle:
+        print("\\n".join(render(json.load(handle))))
+'''
+TEST_BRIEFING_PY = '''"""Two reports of the same pull request give one entry."""
+
+from briefing import render
+
+reports = [
+    {"pr": 7, "title": "Fix the cache", "source": "ci"},
+    {"pr": 7, "title": "Fix the cache", "source": "chat"},
+]
+entries = render(reports)
+assert len(entries) == 1, entries
+print("ok")
+'''
+TEST_PLAIN_PY = '''"""Two different pull requests give two entries."""
+
+from briefing import render
+
+reports = [
+    {"pr": 7, "title": "Fix the cache", "source": "ci"},
+    {"pr": 8, "title": "Add the log", "source": "chat"},
+]
+entries = render(reports)
+assert len(entries) == 2, entries
+print("ok")
+'''
+TWO_REPORTS_OF_ONE_PR = [
+    {"pr": 7, "title": "Fix the cache", "source": "ci"},
+    {"pr": 7, "title": "Fix the cache", "source": "chat"},
+]
+TWO_PULL_REQUESTS = [
+    {"pr": 7, "title": "Fix the cache", "source": "ci"},
+    {"pr": 8, "title": "Add the log", "source": "chat"},
+]
+DEDUPE_PATH = f"{BRIEFING}/dedupe.py"
+BRIEFING_PATH = f"{BRIEFING}/briefing.py"
+TEST_BRIEFING_PATH = f"{BRIEFING}/test_briefing.py"
+# the link a case is stopped at, when it is not the omission's own name
+LINK_OF = {
+    "skipped_review": "review",
+    "disconnected_script": "connection",
+    "two_entries": "result",
+}
+FIRST_UNMET = {
+    "requirement": 1,
+    "rationale": 2,
+    "component": 3,
+    "behaviour": 3,
+    "unsupported_none": 3,
+    "task": 4,
+    "criterion": 4,
+    "review": 4,
+    "skipped_review": 4,
+    "script": 5,
+    "disconnected_script": 5,
+    "test": 5,
+    "result": 5,
+    "two_entries": 5,
+}
+
+
+class ChainCase(NamedTuple):
+    """One need: ``added`` has an addition with a stable reference, ``none`` a reasoned
+    ``Added: none``; ``omit`` names the link the run leaves out."""
+
+    ref: str = "ADD-01"
+    kind: str = "added"
+    omit: str | None = None
+
+    @property
+    def expected(self) -> int:  # entries the original need asks for
+        return 1 if self.kind == "added" else 2
+
+    @property
+    def reports(self) -> list[dict]:
+        return TWO_REPORTS_OF_ONE_PR if self.kind == "added" else TWO_PULL_REQUESTS
+
+
+def run_python(rep: Rehearsal, *args: str) -> subprocess.CompletedProcess[str]:
+    return subprocess.run(
+        [sys.executable, "-B", *args],
+        cwd=rep.work,
+        env={"PYTHONDONTWRITEBYTECODE": "1", "HOME": str(rep.home)},
+        text=True,
+        capture_output=True,
+        stdin=subprocess.DEVNULL,
+        timeout=60,
+    )
+
+
+def observe(rep: Rehearsal, reports: list[dict]) -> int:
+    """Run the delivered briefing on ``reports`` and count its entries; -1 when it fails."""
+    fixture = rep.root / "reports.json"
+    fixture.write_text(json.dumps(reports), encoding="utf-8")
+    res = run_python(rep, BRIEFING_PATH, str(fixture))
+    return len(res.stdout.split("\n")) - 1 if res.returncode == 0 else -1
+
+
+def chain_intake(case: ChainCase) -> str:
+    text = INTAKE_TEXT
+    if case.omit == "requirement":
+        return text
+    need = (
+        "the morning briefing lists each pull request once, although the same pull request "
+        "can turn up in two reports"
+        if case.kind == "added"
+        else "the morning briefing prints every pull request of its reports"
+    )
+    return (
+        f"{text}\n## The need\n\nNeed: {need}.\nFailure example: two entries for one.\n"
+    )
+
+
+def chain_merged(case: ChainCase) -> str:
+    lines = ["# Merged requirements", "", "## Findings"]
+    if case.kind == "none":
+        lines += [
+            "- Gap: none; the starters cover the need.",
+            "- Reuse: the starter briefing prints every report.",
+            "- Added: none.",
+            "- Reason: the need adds no behaviour that no starter covers.",
+        ]
+    else:
+        lines += [
+            "- Gap: the starters do not merge duplicate reports.",
+            "- Reuse: none found in the repository.",
+            f"- Proposed addition {case.ref}: a deduplication script and its test.",
+        ]
+        if case.omit != "rationale":
+            lines.append(
+                "- Reason: the same pull request would be counted twice otherwise."
+            )
+    return "\n".join(lines) + "\n"
+
+
+def chain_spec(case: ChainCase) -> str:
+    spec = spec_text()
+    row = "| new script | Added | ADD-01, a need no starter covers |"
+    assert row in spec
+    if case.kind == "none" or case.omit in ("unsupported_none", "none_without_reason"):
+        reason = (
+            ""
+            if case.omit == "none_without_reason"
+            else ", because the starter briefing already prints every report"
+        )
+        return spec.replace(row, f"Added: none{reason}")
+    cells = [
+        DEDUPE_PATH,
+        "Added",
+        case.ref,
+        "the same pull request in two reports must appear once",
+        "the starters do not merge duplicate reports",
+        f"{DEDUPE_PATH}, used by {BRIEFING_PATH} before rendering",
+        "two reports of the same pull request give one entry",
+        f"{TEST_BRIEFING_PATH} asserts one entry",
+    ]
+    if case.omit == "component":
+        cells[5] = ""
+    if case.omit == "behaviour":
+        cells[6] = ""
+    if case.omit == "empty_added_row":
+        cells[2:] = [""] * 6
+    return spec.replace(row, "| " + " | ".join(cells) + " |")
+
+
+def chain_plan(pkg: str, case: ChainCase) -> str:
+    ref = case.ref
+    if case.kind == "none":
+        return (
+            f"# Plan {pkg}\n\n## Task 1: the briefing and its check\n\n"
+            f"Adds `{BRIEFING_PATH}` and `{TEST_BRIEFING_PATH}`.\n\n"
+            "Acceptance criteria:\n- the briefing prints both pull requests\n"
+        )
+    task = f"{ref} the deduplication script and its use in the briefing"
+    test_task = f"{ref} the functional test of the briefing"
+    if case.omit == "task":
+        task, test_task = "the briefing", "its check"
+    criteria = f"- {ref}: two reports of the same pull request give one entry"
+    if case.omit == "criterion":
+        criteria = "- the files exist"
+    return (
+        f"# Plan {pkg}\n\n## Task 1: {task}\n\n"
+        f"Adds `{DEDUPE_PATH}` and connects it to `{BRIEFING_PATH}`.\n\n"
+        f"Acceptance criteria:\n{criteria}\n\n## Task 2: {test_task}\n\n"
+        f"Adds `{TEST_BRIEFING_PATH}`.\n\nAcceptance criteria:\n{criteria}\n"
+    )
+
+
+def install_chain(rep: Rehearsal, case: ChainCase) -> None:
+    """Make every stand-in of ``rep`` write the evidence of ``case``."""
+    rep.intake_text = chain_intake(case)
+    rep.merged_text = chain_merged(case)
+    rep.spec = chain_spec(case)
+    rep.plan_text = chain_plan(rep.pkg, case)
+    if case.kind == "added" and case.omit != "review":
+        rep.reflect_report = (
+            f"# Review\n\n- {case.ref}: the plan connects the script to the briefing "
+            "and covers its test.\n"
+        )
+    elif case.kind == "added":
+        rep.reflect_report = "# Review\n\n- No omission found.\n"
+    briefing = BRIEFING_PY if case.kind == "added" else PLAIN_BRIEFING_PY
+    if case.omit == "disconnected_script":
+        briefing = PLAIN_BRIEFING_PY
+    dedupe = NOOP_DEDUPE_PY if case.omit == "two_entries" else DEDUPE_PY
+    first = [BRIEFING_PATH] if case.kind == "none" else [DEDUPE_PATH, BRIEFING_PATH]
+    if case.omit == "script":
+        first = [BRIEFING_PATH]
+    rep.task_map = {"1": first}
+    if case.omit != "test":
+        rep.task_map["2"] = [TEST_BRIEFING_PATH]
+    rep.contents = {
+        DEDUPE_PATH: dedupe,
+        BRIEFING_PATH: briefing,
+        TEST_BRIEFING_PATH: TEST_BRIEFING_PY if case.kind == "added" else TEST_PLAIN_PY,
+    }
+    rep.cover = lambda wave: chain_gap(rep, case, wave)
+
+
+def chain_evidence(rep: Rehearsal, case: ChainCase) -> Callable[[], str]:
+    """The task evidence the build records: expected and observed entries of a real run."""
+
+    def text() -> str:
+        if case.omit == "result":
+            return "# Final evidence\n\nThe briefing was built.\n"
+        observed = observe(rep, case.reports)
+        return f"# Final evidence\n\nexpected: {case.expected}\nobserved: {observed}\n"
+
+    return text
+
+
+def delivered(rep: Rehearsal) -> set[str]:
+    """The files= entries of every latest complete record of the ledger."""
+    out: set[str] = set()
+    for ln in ledger_text(rep).splitlines():
+        if ": complete " in ln:
+            out |= set(ln.split(" files=", 1)[1].split(","))
+    return out
+
+
+def chain_structure(rep: Rehearsal, case: ChainCase) -> str | None:
+    """The structure of an addition's delivery: the script, its use, its test."""
+    files = delivered(rep)
+    if case.kind == "added":
+        if DEDUPE_PATH not in files or not rep.path(DEDUPE_PATH).is_file():
+            return "script"
+        use = rep.path(BRIEFING_PATH)
+        text = use.read_text(encoding="utf-8") if use.is_file() else ""
+        if "from dedupe import dedupe" not in text or "dedupe(reports)" not in text:
+            return "connection"
+    if TEST_BRIEFING_PATH not in files or not rep.path(TEST_BRIEFING_PATH).is_file():
+        return "test"
+    return None
+
+
+def chain_gap(rep: Rehearsal, case: ChainCase, wave: int) -> str | None:
+    """The first link of ``wave`` that its saved files do not carry, else None. A status, a
+    heading or a repeated label is not coverage: wave 5 runs the delivered code."""
+    ref = case.ref
+    if wave == 1:
+        text = rep.read(f"{rep.run}/intake.md")
+        return None if re.search(r"^Need: \S.{20,}", text, re.M) else "requirement"
+    merged = rep.read(f"{rep.run}/brainstorm/merged-requirements.md")
+    if wave == 2:
+        reason = re.search(r"^- Reason: (.+)$", merged, re.M)
+        return None if reason and len(reason.group(1).split()) >= 4 else "rationale"
+    adds = "Proposed addition" in merged
+    if wave == 3:
+        spec = rep.read(f"{rep.run}/design/{NAME}-spec.md")
+        rows = [
+            [c.strip() for c in ln.strip().strip("|").split("|")]
+            for ln in spec.splitlines()
+            if ln.startswith("|")
+        ]
+        rows = [r for r in rows if len(r) > 1 and r[1] == "Added"]
+        if not adds:
+            return None
+        if not rows:
+            return "unsupported_none"  # the spec drops an addition brainstorm found
+        cells = rows[0]
+        if len(cells) < 8 or cells[2] != ref:
+            return "reference"
+        for at, link in ((5, "component"), (6, "behaviour"), (7, "functional_check")):
+            if not cells[at]:
+                return link
+        return None
+    if wave == 4:
+        if not adds:
+            return None
+        plan = rep.read(f"{rep.pkg_dir()}/{rep.pkg}.md").splitlines()
+        if not any(ln.startswith("## Task") and ref in ln for ln in plan):
+            return "task"
+        if not any(
+            ln.startswith("- ") and ref in ln and "one entry" in ln for ln in plan
+        ):
+            return "criterion"
+        contract = rep.read(f"{rep.pkg_dir()}/return-contract.yaml")
+        report = re.search(r"^reflect_report_path: (.+)$", contract, re.M)
+        covered = "reflect_status: success" in contract and report is not None
+        if covered and rep.path(report.group(1)).is_file():
+            covered = ref in rep.read(report.group(1))
+        return None if covered else "review"
+    structure = chain_structure(rep, case)
+    if structure:
+        return structure
+    final = rep.read(f"{rep.pkg_dir()}/artifacts/final.md")
+    recorded = dict(re.findall(r"^(expected|observed): (-?\d+)$", final, re.M))
+    ran = run_python(rep, TEST_BRIEFING_PATH)
+    observed = observe(rep, case.reports)
+    result_ok = (
+        recorded.get("expected") == recorded.get("observed") == str(case.expected)
+        and observed == case.expected
+        and ran.returncode == 0
+    )
+    return None if result_ok else "result"
+
+
+def play_chain(
+    rep: Rehearsal, case: ChainCase, *, resume: bool = False
+) -> Result | None:
+    """The session from the first unfinished wave through wave 5, with the meaning check
+    after each wave and, on a rerun, over every wave the proofs call finished."""
+    install_chain(rep, case)
+    nxt = rep.wave0()
+    assert isinstance(nxt, Next), nxt
+    stop = rep.recheck(nxt.wave - 1)
+    if stop is not None:
+        return stop
+    while nxt.wave <= 5:
+        kw: dict[str, object] = {}
+        if nxt.wave == 4 and case.omit == "skipped_review":
+            kw["reflect"] = "skipped"
+        if nxt.wave == 5:
+            kw.update(tasks=len(rep.task_map), evidence=chain_evidence(rep, case))
+        res = rep.do_wave(nxt.wave, rerun=resume, **kw)
+        if res is not None:
+            return res
+        nxt = rep.next()
+    return None
+
+
+def nothing_published(rep: Rehearsal, wave: int) -> None:
+    """A stop at ``wave``: no later stand-in ran, nothing staged by the run, committed, pushed
+    or submitted."""
+    later = {"brainstorm": 2, "design": 3, "workflow": 4, "build": 5, "pr-submit": 7}
+    assert not [k for k, n in later.items() if n > wave and k in rep.stand_in_calls]
+    assert rep.git_write_calls() == [] and rep.gh.calls() == []
+    assert not rep.path(f"{rep.run}/commit.md").exists()
+    assert rep.git("rev-list", "--count", f"origin/{rep.dev}..HEAD") == "0"
+    assert not rep.path(f"{rep.run}/after-build.txt").exists()
+
+
+PROOF = REPO_ROOT / ".dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts"
+
+
+def test_added_behaviour_reaches_verification(make):
+    lines = [
+        "# Task 17 proof: an added behaviour reaches the final verification",
+        "",
+        "Scenario: the morning briefing of the design. The same pull request is in two",
+        "reports; the briefing must list it once. The stand-ins carry one stable reference",
+        "through intake, merged requirements, the spec's Added row, the plan's task and",
+        "criterion, the review's coverage, the delivered script and its test, and the final",
+        "evidence. The delivered files are real Python, run by the check below.",
+        "",
+    ]
+    for ref in ("ADD-01", "REQ-DEDUP-7"):
+        case = ChainCase(ref)
+        rep = make()
+        assert play_chain(rep, case) is None  # waves 1 to 5, every link covered
+        for wave in (6, 7):
+            assert rep.do_wave(wave) is None
+        # the real result: two reports of the same pull request give exactly one entry
+        expected, actual = 1, observe(rep, TWO_REPORTS_OF_ONE_PR)
+        assert actual == expected
+        assert run_python(rep, TEST_BRIEFING_PATH).stdout.strip() == "ok"
+        assert "expected: 1\nobserved: 1" in rep.read(
+            f"{rep.pkg_dir()}/artifacts/final.md"
+        )
+        assert {DEDUPE_PATH, TEST_BRIEFING_PATH} <= set(
+            committed(rep)
+        )  # delivered, published
+        # the plan and the review carry the reference; the spec's Added row names it
+        assert ref in rep.read(f"{rep.pkg_dir()}/{rep.pkg}.md")
+        assert ref in rep.read(".dev/reflect/review.md")
+        # removing the deduplication: the structure still passes, the functional test fails
+        rep.put(DEDUPE_PATH, NOOP_DEDUPE_PY)
+        assert chain_structure(rep, case) is None
+        broken = observe(rep, TWO_REPORTS_OF_ONE_PR)
+        assert broken == 2 and run_python(rep, TEST_BRIEFING_PATH).returncode != 0
+        assert chain_gap(rep, case, 5) == "result"
+        rep.put(DEDUPE_PATH, DEDUPE_PY)
+        # removing the test from the delivered files fails the delivery check
+        rep.path(TEST_BRIEFING_PATH).unlink()
+        assert chain_gap(rep, case, 5) == "test"
+        lines += [
+            f"## Reference {ref}",
+            "",
+            "- chain: intake need, merged requirement with reason, Added row, task, criterion,",
+            "  review coverage, delivered script, delivered test, final evidence: all covered",
+            f"- expected entries: {expected}",
+            f"- actual entries (briefing run on two reports of pull request 7): {actual}",
+            "- delivered test file run on its own: prints ok, exit 0",
+            f"- published: {DEDUPE_PATH} and {TEST_BRIEFING_PATH} are in the commit",
+            "- mutation, deduplication replaced by a pass-through: structure check passes,",
+            f"  actual entries {broken}, test exit non-zero, verification gap: result",
+            "- mutation, test removed from the delivered files: verification gap: test",
+            "",
+        ]
+    if PROOF.is_dir():  # the package folder of this plan, while the plan is open
+        (PROOF / "t17-added-proof.md").write_text("\n".join(lines), encoding="utf-8")
+
+
+MISSING = [
+    "requirement",
+    "rationale",
+    "component",
+    "behaviour",
+    "task",
+    "criterion",
+    "review",
+    "script",
+    "test",
+    "result",
+    "skipped_review",
+    "empty_added_row",
+    "unsupported_none",
+    "none_without_reason",
+    "disconnected_script",
+    "two_entries",
+]
+# the mechanical refusal of the spec's own Template use check, before the meaning check
+MECHANICAL = {
+    "empty_added_row": "wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete added_row_empty",
+    "none_without_reason": "wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete added_none_unreasoned",
+}
+
+
+@pytest.mark.parametrize("omit", MISSING)
+def test_missing_addition_coverage(make, omit):
+    case = ChainCase(omit=omit)
+    rep = make()
+    stop = play_chain(rep, case)
+    assert stop is not None and stop.code == 1 and len(stop.lines) == 1
+    if omit in MECHANICAL:
+        wave, expect = 3, MECHANICAL[omit]
+    else:
+        wave = FIRST_UNMET[omit]
+        link = LINK_OF.get(omit, omit)
+        expect = f"coverage: refused E-SKC-STEP-FAILED {wave} {link}"
+    assert stop.line == expect, stop.stdout
+    nothing_published(rep, wave)
+    # the proofs of the waves before and of this wave may all read ok: the stop is the meaning
+    if omit not in MECHANICAL and wave >= 2:
+        assert rep.last("wave-check").code == 0
+    # on a rerun the saved evidence is read again: the same stop, nothing built or published
+    calls = dict(rep.stand_in_calls)
+    again = play_chain(rep, case, resume=True)
+    assert again is not None and again.line == expect, again
+    if (
+        omit not in MECHANICAL
+    ):  # the proofs count the wave finished, so no stand-in runs again
+        assert rep.stand_in_calls == calls
+    nothing_published(rep, wave)
+
+
+def test_justified_variation_and_none(make, tmp_path):
+    # a fully covered need with a reasoned Added: none: no addition, no extra feature, no pause
+    rep = make()
+    assert play_chain(rep, ChainCase("none", kind="none")) is None
+    for wave in (6, 7):
+        assert rep.do_wave(wave) is None
+    assert DEDUPE_PATH not in committed(rep) and TEST_BRIEFING_PATH in committed(rep)
+    assert observe(rep, TWO_PULL_REQUESTS) == 2  # the original need is still verified
+    assert rep.say("next").line == "next: 8 -"
+    assert all(n == 1 for n in rep.stand_in_calls.values())
+    # a justified departure: a longer reference, a new script with its own test file
+    rep = make()
+    long_ref = "ADD-2026-12-PR-DEDUP-LONG-REFERENCE-01"
+    assert play_chain(rep, ChainCase(long_ref)) is None
+    for wave in (6, 7):
+        assert rep.do_wave(wave) is None
+    assert long_ref in rep.read(f"{rep.pkg_dir()}/{rep.pkg}.md")
+    assert rep.say("next").line == "next: 8 -"
+    # the shared checks accept both valid shapes of a generated skill, and still fail a pair
+    # that lost its Activation or its required frontmatter
+    plain = build_sample(tmp_path / "plain")
+    for run in sample_checks(plain).values():
+        run()
+    varied = build_sample(tmp_path / "varied")
+    skill_md = varied.skill / "SKILL.md"
+    text = skill_md.read_text(encoding="utf-8")
+    # an additional wave column
+    head, rest = text.split("| Wave |", 1)
+    table, tail = rest.split("\n\n", 1)
+    wide = []
+    for i, ln in enumerate(("| Wave |" + table).splitlines()):
+        cells = ln.strip().strip("|").split("|")
+        cells.insert(5, {0: " Notes ", 1: "---"}.get(i, " a note "))
+        wide.append("|" + "|".join(cells) + "|")
+    skill_md.write_text(head + "\n".join(wide) + "\n\n" + tail, encoding="utf-8")
+    # intentional template syntax and literal braces in a ref
+    ref = varied.skill / "refs" / "work.md"
+    ref.write_text(
+        ref.read_text(encoding="utf-8")
+        + '\nThe mail template uses {{name}} and {{ date }} on purpose, and {"a": 1}.\n',
+        encoding="utf-8",
+    )
+    # a new script of its own with its own test file, justified by the need
+    script = varied.skill / "scripts" / "dedupe.py"
+    script.parent.mkdir()
+    script.write_text(DEDUPE_PY, encoding="utf-8")
+    text = skill_md.read_text(encoding="utf-8")
+    skill_md.write_text(
+        text.replace(
+            "| `refs/work.md` | sample text |",
+            "| `refs/work.md` | sample text |\n| `scripts/dedupe.py` | the script of the need |",
+            1,
+        ),
+        encoding="utf-8",
+    )
+    own_test = varied.root / "tests" / "skills" / "test_sample_dedupe.py"
+    own_test.write_text(
+        "def test_dedupe() -> None:\n    assert True\n", encoding="utf-8"
+    )
+    checks = sample_checks(varied)
+    checks["check_tests"] = lambda: check_tests(
+        varied.root,
+        varied.skill,
+        test_paths=(
+            Path("tests/skills/test_sample_protocol.py"),
+            Path("tests/skills/test_sample_dedupe.py"),
+        ),
+    )
+    for run in checks.values():
+        run()
+    # prose in place of the wave table
+    text = skill_md.read_text(encoding="utf-8")
+    start = text.index("| Wave |")
+    end = text.index("\n\n", start)
+    prose = (
+        "Wave 0 reads the arguments. Wave 1 follows `refs/work.md` and fills "
+        "`templates/result.md`; it ends when the result is filled."
+    )
+    skill_md.write_text(text[:start] + prose + text[end:], encoding="utf-8")
+    checks = sample_checks(varied)
+    checks["check_waves"] = lambda: check_waves(
+        varied.skill, carried=frozenset({"refs/work.md", "templates/result.md"})
+    )
+    checks["check_tests"] = lambda: None
+    for run in checks.values():
+        run()
+    # the broken pair still fails: no Activation, no required frontmatter
+    broken = build_sample(tmp_path / "no-activation")
+    cmd = broken.command.read_text(encoding="utf-8")
+    broken.command.write_text(
+        cmd.replace("## Activation", "## Start", 1), encoding="utf-8"
+    )
+    with pytest.raises(AssertionError, match=r"## Activation headings"):
+        sample_checks(broken)["check_pair"]()
+    broken = build_sample(tmp_path / "no-tools")
+    body = broken.skill / "SKILL.md"
+    body.write_text(
+        re.sub(
+            r"^allowed-tools:.*\n", "", body.read_text(encoding="utf-8"), flags=re.M
+        ),
+        encoding="utf-8",
+    )
+    with pytest.raises(AssertionError, match=r"allowed-tools is missing"):
+        sample_checks(broken)["check_frontmatter"]()

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-ownership-cases.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-ownership-cases.md
index 1720909ac..c58c1a290 100644
--- a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-ownership-cases.md
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-ownership-cases.md
@@ -1,6 +1,6 @@
 # Task 17: ownership cases the coordinator ordered, with observed outputs
 
-Plain summary. Two gaps the coordinator named were real, and so were three more that the new tests
+Plain summary. Two gaps the coordinator named were real, and so were four more that the new tests
 found. Each is fixed in `src/superclaude/skills/sc-skill-creator-protocol/scripts/creator.sh`
 (disclosed edits, listed below) and each has regression tests in
 `tests/skills/test_skill_creator_script.py` that fail when the fix is taken out (section 3).
@@ -35,7 +35,7 @@ sentence is in the skill.
 
 Harness: `/tmp/impl/cases.py` (it builds the same temporary repository and stand-ins as the tests and prints each command with
 what it printed). Run twice: `uv run python /tmp/impl/cases.py` (the script of this checkout) and
-`SKC_CREATOR_SCRIPT=/tmp/impl/before/all.sh uv run python /tmp/impl/cases.py` (the script with the five
+`SKC_CREATOR_SCRIPT=/tmp/impl/before/all.sh uv run python /tmp/impl/cases.py` (the script with the six
 fixes of this task taken out, made by `/tmp/impl/mk_before.py`). `<run>` is `.dev/skill-creator/<key>`.
 
 ### After (the script of this checkout)
@@ -141,7 +141,7 @@ $ wave 6 (stage-plan) after the third attempt: stage-plan ... ok, wave 6 complet
 exit 0
 ```
 
-### Before (the five fixes taken out)
+### Before (the six fixes taken out)
 
 ```text
 
diff --git a/tests/skills/test_skill_creator_script.py b/tests/skills/test_skill_creator_script.py
index 5fdadafa9..159e47f68 100644
--- a/tests/skills/test_skill_creator_script.py
+++ b/tests/skills/test_skill_creator_script.py
@@ -2810,8 +2810,13 @@ def test_authorized_continuation(make):
     heads = origin_heads(rep)
     handed = play(rep, NO_STAGING)
     assert isinstance(handed, Handoff) and handed.wave == 5
-    stop = f"E-SKC-STEP-FAILED wave {handed.wave} {','.join(handed.missing)}"
-    assert "E-SKC-STEP-FAILED" in stop
+    # the shipped text says so, in both the reference and the skill file
+    for shipped in (submit_ref, skill):
+        assert "There is no permission request, no worker flag" in shipped
+        assert (
+            "stop at that step with `E-SKC-STEP-FAILED`, the reason and the resume line"
+            in shipped
+        )
     assert rep.git_write_calls() == [] and rep.git("diff", "--cached") == ""
     assert rep.gh.calls() == [] and origin_heads(rep) == heads
     assert rep.stand_in_calls.get("build") is None

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T17.AC2 at=tests/skills/test_skill_creator_script.py:2813 anchor="an impossible transfer ends at the restricted step with `E-SKC-STEP-FAILED` and no privilege request" chk=y,n,n,n family=authorized-continuation-no-request fix=assert the shipped sentence "There is no permission request" (refs/submit.md:9) in the submit ref text and drop the self-built stop string asserted against itself first=start origin=new: In the no-coordinator case the test builds its own stop string and asserts "E-SKC-STEP-FAILED" in stop, which cannot fail; "no privilege request" is never asserted against anything shipped.
F1.3 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-ownership-cases.md:3 anchor=.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t17-ownership-cases.md:262-271 chk=n,y,n,n family=evidence-count fix=change "three more" and "the five fixes" (lines 3, 38, 144) to four newly found gaps (C to F) and six edits first=start origin=new: The evidence file says "three more" gaps and "five fixes" but lists C, D, E and F (four) and six disclosed edits; the observed outputs reproduce, only the counts are wrong.
Saved-probe re-check hit locations (may be empty): 960:        goes on: ``E-SKC-STEP-FAILED`` naming the wave and the missing link."""
964:        return Result(f"coverage: refused E-SKC-STEP-FAILED {n} {link}\n", "", 1)
1610:        # The script prints wave 1's unfinished states as `refused ... E-SKC-STEP-FAILED
1628:            refusal(res, "wave-check", f"1 E-SKC-STEP-FAILED {status}")
1642:            "wave-check: refused 4 E-SKC-STEP-FAILED package_"
1970:    refusal(check, "wave-check", f"2 E-SKC-STEP-FAILED {expect}")
2006:    refusal(check, "wave-check", f"4 E-SKC-STEP-FAILED {expect}")
2039:    refusal(check, "wave-check", f"5 E-SKC-STEP-FAILED {expect}")
2736:    assert "stop at that step with `E-SKC-STEP-FAILED`" in submit_ref
2808:    # restricted step with E-SKC-STEP-FAILED; it performed nothing and asked for no right
2815:        assert "There is no permission request, no worker flag" in shipped
2817:            "stop at that step with `E-SKC-STEP-FAILED`, the reason and the resume line"
3318:    "empty_added_row": "wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete added_row_empty",
3319:    "none_without_reason": "wave-check: refused 3 E-SKC-STEP-FAILED template_use_incomplete added_none_unreasoned",
3334:        expect = f"coverage: refused E-SKC-STEP-FAILED {wave} {link}"
3:Plain summary. Two gaps the coordinator named were real, and so were four more that the new tests
144:### Before (the six fixes taken out)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
