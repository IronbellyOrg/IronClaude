```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.75
citations_total: 90
citations_revalidated: 90
citations_dropped: 0
citations_inferred: 13
citation_budget_policy: full_reread
coverage_degraded: null
```

# Review of the plan for issue 1442 (pre-execution, Tier 2)

## In plain words

Background: This is the review of the plan for issue 1442 (research whether one file can be read from a `.zip` without unpacking it, add a workflow that packs old `.dev` records, and move `.dev` into its own repository as a submodule, a separate repository shown as a folder). Two independent reviewers read the plan against the issue summary, their cards were debated and merged, and every file and line the merged review cites was re-read.
What each answer does: No answer needed. The verdict is FAIL with 10 blocking findings, so the plan is rebuilt once and reviewed again before anyone is asked to approve it.
Risks: Nobody ran a git or pre-commit behaviour test, so six statements about how those tools behave rest on knowledge of the tools. If one is wrong, a repair in the rebuilt plan could be unnecessary; none would make the plan less safe. The first two tasks (the `.zip` research) have no finding against them.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Give each project's `.dev` folder its own GitHub repository, mounted into the project as a submodule (a separate repository shown as a folder), starting with this one." | source.md:28 | none by the string rule (best: Task 11 at 0.583) |
| INF-002 | "Add repeatable workflows that pack old `.dev` data into single files that can still be searched and read, and remove the originals only after checking the archive." | source.md:28 | Task 4 |
| INF-003 | "First answer whether `.zip` allows reading one file without unpacking the rest; if yes, use `.zip`." | source.md:28 | Task 2 |
| INF-004 | "These must be fixed and tested before anything is moved." | source.md:20 | none by the string rule (best: Task 1 at 0.250) |

No inferred row was dropped. Coverage: 19 of 19 labelled requirements have a task (1.0000); with the four inferred rows, 21 of 23 (0.9130). INF-001 and INF-004 are unmatched by the string rule only; Tasks 7 to 14 do address them in substance, and the findings below say where they fall short.

## Deviations and findings (merged review)


<!-- Source: Base modified per Change 6 (verdict summary rewritten; counts from the invariant probe, INV-002, INV-003, INV-009) -->
**Verdict: FAIL.** There are 14 findings: 10 blocking (M1 to M10), 3 Medium (M11 to M13) and 1 note (M14). Of the 14, 3 are labelled CRITICAL (M1, M2 and M3).

Tasks 1 and 2 (the archive format research) have no finding against them. They are the only tasks that run before the first stop-and-ask point, which is the start of Task 3 (plan:70). A stop-and-ask point is a place where the plan tells the executor to stop and wait for the owner's answer. Every blocking finding sits behind that point, in Tasks 4, 5, 7, 8, 11, 12, 13 and 14. Two statements made in the debate said otherwise and were wrong: one called Task 4 the only part of the work with no stop in front of it, and one said Task 5 has no owner stop in front of it. Task 5 depends on Task 4, which depends on Task 3 (plan:85, 101), so both are behind the first stop.

Repairing the 10 blocking findings does not by itself make the later phases correct. M11 is graded Medium, but it must also be repaired before Phase 4 (the move of `.dev`) is approved.

The serious problems are in the move of `.dev` into a submodule (a separate repository shown as a folder), in two acceptance checks, and in test coverage.

<!-- Source: Base original -->
All paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1442`. "Plan" means `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md`. "Spec" means `source.md` in the same folder.

<!-- Source: Base modified per Change 1 (reading notes for the merged card) -->
This card merges two review cards. Reviewer 1 wrote the base card and reviewer 2 wrote the second card. Where a finding says "I" or "my knowledge", reviewer 1 is speaking, unless the finding is marked as coming from reviewer 2. "The probe" means the invariant probe, a fault-finding pass that ran after the two reviewers' advocates debated the cards. Its points are numbered INV-001 to INV-012 and are named in brackets for the record.

<!-- Source: Base modified per Change 4 (one grading rule, from the refactor plan, answering the probe's INV-006) -->
### Grading rule used for every finding

A finding is blocking when correcting the plan text would change a named task step or acceptance check that a later step rests on, when a required step is absent in substance, or when following the text could lose data. "A later check would expose it" does not make a finding non-blocking when that later check runs after a step that cannot be undone. A real weakness that nothing named rests on is Medium. A defect of form only is a note.

### Blocking findings

<!-- Source: Base original (id changed per Change 1) -->
**M1. Unsaved work inside `.dev` can be lost when a worktree is removed (data loss).**
- Task 7 covers only two things: unpushed files under `decide/shadow/` (the saved answers of Decide, the tool that answers worker questions), and uncommitted or untracked files (plan:135, 138-139).
- Nothing checks commits made inside `.dev` but not pushed, anywhere else in it. Task records are an example.
- Nothing saves ignored files inside `.dev`, although today's backup includes them (`scripts/worktree_cleanup.py:4376`, `4406-4414`).
- Task 13 says the push-before-removal rule is one "which the check of Task 7 enforces" (plan:220). That is false.

<!-- Source: invariant probe per Change 3 (INV-001) -->
**M2. Files written into a `.dev` folder whose submodule was never fetched can be lost, and no task covers them (data loss).**
- A new worktree does not fetch submodules. `.gitmodules` lines 1-3 declare `.vendor/anthropic-skills`, and that folder is empty in this worktree (checked by the orchestrator, the agent that runs this review, on 2026-12-25).
- So after the move, the normal state is an empty `.dev` folder that workers write plain files into.
- In that state there is no `.git` file in `.dev`, so the cleanup script's "holds another checkout" rule (`scripts/worktree_cleanup.py:1640-1645`, `:2511-2512`) does not fire.
- Task 7 (plan:131-141) is written "from inside the `.dev` repository", which does not exist in that state.
- No task checks or saves those files before the worktree is removed. Repairing M1 and M3 as written can pass and leave this loss path open.
- Not tested: whether git's status call lists files inside an unfetched submodule path was not tested by a run. The probe states from its knowledge of git that the call would list nothing there.

<!-- Source: Base original (id changed per Change 1) -->
**M3. After the move, a worktree with `.dev` fetched can never be removed, and no task fixes it.**
- A checked-out submodule has a `.git` file in its folder.
- The cleanup script records any such file as a second checkout (`scripts/worktree_cleanup.py:1644-1645`) and keeps the worktree with "holds another checkout" (`:2511-2512`).
- The only exemption is the `uv` cache (`:122`).
- Git itself also refuses `git worktree remove` on a worktree with submodules unless forced. This is from my knowledge of git, not from a run. The script never forces (`:5203-5204`).
- Task 7 changes neither.

<!-- Source: Base modified per Change 5 (citation replaced; additions from the invariant probe, INV-004 and INV-007) -->
**M4. The main safety test for the move cannot fail.**
- Task 11 passes if removal "keeps the worktree or saves the work" (plan:196).
- It runs on a scratch clone with no push and no GitHub repository (plan:186).
- A clone of a local folder has a local origin, so the script keeps it as "not our repo" (`scripts/worktree_cleanup.py:2377-2378`).
- It would also keep it for M3.
- So the check passes even if Task 7 does nothing. `archive` and `retire` also need a merged pull request or a stated reason (`:2413-2422`, `4394`), so the run cannot show whether they work.
- Added from the probe (INV-004): a layout answer is already recorded, and it is conditional: "Submodule if the test passes" (`artifacts/owner-answers.md` lines 15-18, in the plan's folder). A passing Task 11 can therefore open Phase 4 with no new owner input. This makes a test that cannot fail more serious. The repair must say who records the layout answer after the test.
- Added from the probe (INV-007): the repair has to be designed together with M3. Getting past the "not our repo" rule needs a GitHub address whose owner is on the script's owner list (`scripts/worktree_cleanup.py:1356-1357`, `:2377-2378`), and the save step pushes the saved copy to a separate evidence repository (`:4246`), while Task 11 says nothing is pushed (plan:186).

<!-- Source: Base original (id changed per Change 1) -->
**M5. The plan gate loses its committed-copy check.** The plan gate is the check that refuses a push when a task plan failed review.
- Task 8 changes only the function that lists touched packages (plan:147).
- The gate also reads each package as committed (`remediate.py:1895-1929`, called at `:2222`). It does this so that an uncommitted delete or replacement cannot hide a failed review.
- That read asks the main repository, which holds only a pointer for a submodule. It returns nothing.
- A committed failed package that is then deleted without committing is skipped (`:2233-2234`).
- The only new test uses an untracked package (plan:152), so it passes while this hole is open.
- The file is `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`.

<!-- Source: Base modified per the refactor plan's "Changes NOT Being Made" row INV-006 (one sentence added from the invariant probe) -->
**M6. Task 5's large-file test will always say "no change needed".**
- The plan adds an exclusion only if `pre-commit run check-added-large-files --files <test archive>` refuses the file (plan:103).
- That hook checks only files staged as newly added, unless told to check all. An unstaged test archive therefore passes.
- The exclusion is then left out, and the first real commit of a weekly archive is refused at the 1000 KB limit (spec:65).
- No acceptance bullet tests the hook (plan:107-111).
- This rests on my knowledge of the hook, not on a file I read. I found a cached copy at `/home/coder/.cache/pre-commit/repomob5b7a8/pre_commit_hooks/check_added_large_files.py`. It is outside my grounding root, so I did not open it. Opening it would confirm or refute this.
- Added from the probe (INV-006): seven archives of 1.4 MB to 28.7 MB are already tracked and no workflow under `.github/workflows` runs pre-commit, so the harm is less certain than first stated; the finding stays blocking because an acceptance check that cannot fail is blocking.

<!-- Source: Base modified per Change 4 (grade line, INV-011) and Change 5 (files listed by name, INV-010) -->
**M7. Task 13 breaks tests it does not list.**
- It updates only `tests/core/test_project_claude_md_absolute_rules.py` (plan:222, 228).
- The exact sentences it rewords are also pinned in `tests/skills/test_implement_unattended.py:542-575` and `tests/skills/test_worker_contract.py:3814-3837` (more entries further down).
- `tests/unit/test_shadow_results_rules.py:23-24` requires the words "always staged" in the installed rule file.
- Task 13 can pass its acceptance checks while the test suite fails. The spec asks that the tests pinning the rule pass (spec:70).
- Added from the probe (INV-010): the files are listed here by name, not by count, because the count depends on the search. A search of `tests` for "always staged" that ignores letter case finds 8 files: `tests/core/test_project_claude_md_absolute_rules.py` (the one Task 13 updates), `tests/skills/test_implement_unattended.py`, `tests/skills/test_worker_contract.py`, `tests/unit/test_shadow_results_rules.py`, `tests/evidence/test_gitignore_evidence.py`, `tests/release_prep/test_propose.py`, `tests/vcs/test_stage_plan_bulky_evidence.py`, and `tests/cli/reflect/fixtures/panel_lint_legacy/adversarial/merged-verdict.yaml`, which is a fixture file and not a test. A search that respects letter case finds 7, the same list without the file Task 13 updates. The merge executor ran both searches on 2026-12-25. Only the first four files were read for what they pin; the other four are listed because they contain the phrase.
- Grade: blocking. The dispute between the advocates is settled by the probe (INV-011). Task 13's own acceptance check says "no installed primitive still states the old rule" (plan:227); an installed primitive is a command, skill, agent or rule file that is copied to each user's machine. The pinned test `tests/unit/test_shadow_results_rules.py:19-24` requires the old words. The two cannot both pass unless the plan gives the wording, so correcting this changes a named acceptance check.

<!-- Source: Base modified per Change 4 (grade line, INV-005) -->
**M8. One test will fail once `.dev` is a submodule, and Task 12 will not find it.**
- `tests/unit/test_shadow_results_rules.py:11-16` runs `git check-ignore` on a path under `.dev/` and expects exit code 1.
- For a path inside a submodule, git stops with an error (exit 128). This is from my knowledge of git, not from a run.
- Task 12 searches only for tests that require files to exist (plan:207). This test requires none.
- Task 14's "tests that do not need `.dev` pass" (plan:244) then fails.
- Grade: blocking. This overrides the agreement of both advocates, who called it not blocking because "Task 14's own check would expose it". The probe (INV-005) shows that this check runs after Task 14 has already stopped tracking `.dev` and added the submodule, and that Task 12's run uses a copy with `.dev` moved aside, where the test still passes. The later check protects nothing, because it runs after the step that cannot be undone.

<!-- Source: Base modified per Change 4 (grade line) and Change 5 (addition from the invariant probe, INV-008) -->
**M9. Task 14 does not handle local files already in `.dev` (data-loss risk).**
- It prepares content, stops tracking `.dev/` and adds the submodule (plan:238).
- Existing checkouts hold untracked and ignored files there: pull request monitor settings, sweep reports, kept contracts, the raw output store (`.gitignore:93-94`, `259-267`).
- Those files stay behind. Git then refuses to add or fetch a submodule into a non-empty folder.
- No step lists, moves or protects them, so the obvious way forward is to delete them.
- Added from the probe (INV-008): committed work on other branches is exposed too. The plan keeps the rule "`.dev/tasks/` is always staged" in force until Task 13 (plan:26), so every open worker branch carries committed files under `.dev/tasks/`. Task 14 replaces the folder with a submodule entry in one step (plan:238), and every branch still in progress would then conflict with the move at the `.dev` path. This conflict is untested git behaviour: it comes from the probe's knowledge of git, not from a run.
- Grade: blocking. The advocates disputed this one. It is a data-loss risk, and the probe (INV-008) widens it from local files to committed work on every open worker branch.

<!-- Source: Variant 2 per Change 2 (reviewer 2's only finding; id changed per Change 1) -->
**M10. Restoring an archived item writes files without the write flag the spec requires.** This finding comes from reviewer 2, and its text is reviewer 2's.
- Restoring an item writes files without an explicit write flag. The plan requires that flag for packing but specifies immediate restoration without it. Its acceptance check therefore permits behavior the spec forbids.
- Evidence: plan:87; spec (`source.md`):60; plan acceptance check at line 94.
- The affected action is restoring an archived item. The spec says, "A flag is needed to write or remove anything." Task 4 instead requires `restore <item>` to recreate files, and its no-write acceptance check covers only planning and packing. Correcting this changes both the required restore behavior and its acceptance check: restoration without a write flag must leave the filesystem unchanged; restoration with the flag must recreate the item.

### Non-blocking findings

<!-- Source: Base modified per Change 4 (regraded from blocking to Medium; grade line added) -->
**M11. Converting the old archives breaks the index.**
- Task 14 replaces the seven `.tgz` files with `.zip` files (plan:238).
- `INDEX.tsv` maps every packed task to a `.tgz` name, and the new command reads it (plan:87, 95).
- No step updates the index or the restore instructions in that folder's `README.md`.
- After conversion, lookup and restore point at files that are gone (spec:62).
- Grade: Medium, not blocking. Both advocates agree it is not blocking today. It must still be repaired before the move (Task 14) is approved.

<!-- Source: Base original (id changed per Change 1) -->
**M12. Task 10's acceptance check asks for more than its design gives.**
- The design uses the existing filter inspections with `core.fsmonitor=false` (plan:173).
- A filter is a program git runs on file contents. The file-system monitor is a program git can run to watch for changes.
- The existing inspections never look for a monitor setting. They block on a filter only when a tracked file selects it (`src/superclaude/cli/sweep/probes.py:1664-1685`).
- The check requires either kind of setting to give "unknown" (plan:177), so the executor must add detection the body does not mention.

<!-- Source: Base original (id changed per Change 1) -->
**M13. The template workflow for the new repository would not run as described.**
- The evidence check is the check that blocks bulky generated files. It loads its rules from an installed copy, a project `.claude/` copy or a source checkout (`src/superclaude/cli/evidence/cli.py:74-90`).
- A fresh CI run in the `.dev` repository has none of these, and Task 9 does not say the template must install one (plan:161, 166).
- It would stop with "policy missing".

<!-- Source: Base original (id changed per Change 1) -->
**M14 (minor). Task 6's file count will not move without staging.**
- `git ls-files` counts the staging index. Deleting files from disk does not change it.
- Task 6 records the count right after packing, with no staging step (plan:119), yet expects fewer tracked files (plan:125).

<!-- Source: Base modified per Change 7 (ids changed per Change 1; three sentences appended from Variant 2's notes and the probe's closing note) -->
### What I checked and what I did not
- **Checked:** the plan and spec in full; the cleanup script's rules, save step and removal step; the plan gate; the sweep's git calls; the evidence check and its rules; `.gitignore`; the pre-commit settings; the tests that pin the staging rule; the owner's answers of 2026-12-17.
- **Not checked:** I ran nothing. The git and pre-commit behavior in M3, M6, M8 and M9 comes from my knowledge of those tools. I did not check all of the roughly 250 test files that mention `.dev`.
- **Limits of the whole review, added at the merge:** nobody in the review ran a git or pre-commit behaviour test. The git halves of M2, M3, M8 and M9 rest on knowledge of the tool. The orchestrator confirmed only that the existing submodule folder is empty in this worktree.

<!-- Source: Base modified per Change 1 (Origin table added, from the invariant probe, INV-009) -->
### Origin

"V1" is the base card (reviewer 1) and "V2" is the second card (reviewer 2). The old ids are the ones the two cards used; both cards used the id F1 for different findings, which is why every finding is renumbered here.

| Merged id | Origin | Subject | Grade |
|-----------|--------|---------|-------|
| M1 | V1 F1 | Unsaved work inside `.dev` lost at worktree removal | CRITICAL, blocking |
| M2 | New (invariant probe, INV-001) | Files written into an unfetched `.dev` folder | CRITICAL, blocking |
| M3 | V1 F2 | A worktree with `.dev` fetched can never be removed | CRITICAL, blocking |
| M4 | V1 F3 | The safety test for the move cannot fail | Blocking |
| M5 | V1 F4 | The plan gate loses its committed-copy check | Blocking |
| M6 | V1 F5 | The large-file test always says "no change needed" | Blocking |
| M7 | V1 F6 | Task 13 breaks tests it does not list | Blocking |
| M8 | V1 F7 | A test fails once `.dev` is a submodule | Blocking |
| M9 | V1 F8 | Local files and other branches' work at the move | Blocking |
| M10 | V2 F1 | Restore writes without the write flag | Blocking |
| M11 | V1 F9 | Converting archives breaks the index | Medium |
| M12 | V1 F10 | Task 10's check asks more than its design gives | Medium |
| M13 | V1 F11 | Template workflow lacks the evidence rules file | Medium |
| M14 | V1 F12 | Task 6's file count will not move without staging | Note |

<!-- Source: Base modified per Change 1 (ids), Change 2 (row M10 from Variant 2), Change 3 (row M2 from the invariant probe) and Change 4 (row M11 regraded) -->
### Findings block

```findings-v2
{"id":"M1","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"No task checks unpushed commits (outside decide/shadow) or saves ignored files inside a .dev submodule before worktree removal; Task 13 wrongly says Task 7 enforces the push rule.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":135,"line_end":141},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":220,"line_end":220,"quote":"which the check of Task 7 enforces"}]}
{"id":"M2","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"A new worktree does not fetch submodules, so .dev is an empty folder that workers write plain files into; no task checks or saves those files before removal, and Task 7 assumes a .dev repository exists.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":131,"line_end":141},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":71,"line_end":71}]}
{"id":"M3","severity":"CRITICAL","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"A checked-out .dev submodule makes the cleanup script keep the worktree (holds another checkout) and git refuses unforced removal; no task changes either, so worktrees cannot be retired.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":131,"line_end":141},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":71,"line_end":71}]}
{"id":"M4","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 11's 'removal keeps the worktree or saves the work' cannot fail: a local scratch clone is kept as 'not our repo' and for its nested .git, whatever Task 7 does.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":186,"line_end":186},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":196,"line_end":196}]}
{"id":"M5","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 8 changes only _gate_touched; the gate's committed-copy read (_head_package) sees nothing inside a submodule, so an uncommitted delete can hide a failed review, and the only test misses it.","refs":["REQ-1442016"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":147,"line_end":154},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":69,"line_end":69}]}
{"id":"M6","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5 adds the large-file exclusion only if the hook refuses via --files, but the hook checks only staged added files, so the test passes and real archives are later refused.","refs":["REQ-1442012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":103,"line_end":111},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":65,"line_end":65}]}
{"id":"M7","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 13 updates one pinning test; test_implement_unattended, test_worker_contract and test_shadow_results_rules also pin the reworded text and would fail while its checks pass.","refs":["REQ-1442017"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":222,"line_end":230},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":70,"line_end":70}]}
{"id":"M8","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"test_shadow_results_rules runs git check-ignore under .dev/, which errors inside a submodule; Task 12 searches only for tests needing files to exist, so it is missed and Task 14 fails.","refs":["REQ-1442014","REQ-1442015"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":207,"line_end":214},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":244,"line_end":244}]}
{"id":"M9","severity":"MAJOR","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Task 14 has no step for untracked or ignored files left in .dev in existing checkouts; they block the submodule and are exposed to deletion.","refs":["REQ-1442013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":236,"line_end":247}]}
{"id":"M10","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Task 4 makes restore write files without a write flag, although the spec requires a flag before any write or removal. Its acceptance checks allow this forbidden behavior.","refs":["REQ-1442007","REQ-1442009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":87,"line_end":94},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":60,"line_end":62}]}
{"id":"M11","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 14 converts the seven .tgz files to .zip but no step updates INDEX.tsv or the restore README, so lookup and restore point at removed files.","refs":["REQ-1442009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":238,"line_end":238},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":87,"line_end":95},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":62,"line_end":62}]}
{"id":"M12","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 10 requires 'unknown' for a filter or fsmonitor setting, but its design (existing filter inspections, fsmonitor forced off) does not detect fsmonitor or an unselected filter.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":173,"line_end":177}]}
{"id":"M13","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 9's workflow template need not install the evidence rules file; in a CI run of the .dev repository the check would stop with 'policy missing'.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":161,"line_end":166}]}
{"id":"M14","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 6 compares git ls-files counts before and after packing with no staging step, so the count does not drop as written.","refs":["REQ-1442006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":119,"line_end":125}]}
```

## Evidence check

An independent validator re-read all 90 file and line citations of the merged review. None was unfounded, all 14 findings are kept, and one range was slightly short (finding M4: `scripts/worktree_cleanup.py:2413-2422` should read `2413-2426`, because the merged-pull-request requirement is at lines 2425-2426).

The validator also found sentences that go further than their cited lines. They do not remove a finding, and the rebuilt plan must not rest on them:

- M1: "Task 13 says" refers to the recommended rule sentence quoted inside Task 13's stop-and-ask paragraph (plan:220), not to a statement of fact by the plan.
- M4: "can open Phase 4 with no new owner input" is too broad. The recorded layout answer may satisfy Task 12, but Task 13 still needs the staging rule answer (plan:220), Task 14 needs three separate approvals (plan:236), and plan:188 says to stop and ask after the test results.
- M7: the pinned tests break only if the owner's chosen wording changes the pinned sentences; the recommended answer says "the rule text otherwise stays" (plan:220). The contradiction with Task 13's own acceptance check (plan:227) remains.
- M8: the plan does not show this test passing with `.dev` moved aside; Task 12's run covers only the tests it changes (plan:213).
- M9: "every open worker branch carries committed files under `.dev/tasks/`" is an inference from the staging rule (plan:26).
- M11: the conversion happens only if the `.zip` research says yes and the owner approves (plan:238).

Not checked by the validator: it ran nothing; it did not check the archive sizes or open the cached large-file hook file.

## Inferred-claim audit

- `citations_inferred: 13`
- Inferred-fraction: `13 / 90` = 0.14

Six statements are labelled in the text as knowledge of git or pre-commit that no run tested (in M2, M3, M6, M8 and two in M9). Seven more are inferred without a label at the sentence (in M2, M3, M4, M5, M8, M13, M14); the validator listed them.

## Recommendations

### Recommendation R-001: Rebuild the plan once with the 10 blocking findings repaired

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md (replaced by a new package; this one is archived, never edited)
- **Change:** Generate a new plan from the same source plus a section that lists M1 to M10 as findings to fix and M11 to M13 as text not to repeat.
- **Verifier:** A second review of the new plan reports no blocking finding; `remediate.py route` prints `none` or `medium`.
- **Linked deviation(s):** M1, M2, M3, M4, M5, M6, M7, M8, M9, M10
- **Priority:** P0

### Recommendation R-002: Design the worktree-removal repairs together and test git behaviour in the scratch copy

- **File:** scripts/worktree_cleanup.py (named by the plan's Task 7; changed only when the plan is executed)
- **Change:** One task must cover three states of `.dev` in a worktree (not fetched and holding plain files, fetched with unpushed or ignored work, fetched and clean) and say how a worktree with a fetched submodule is removed; the scratch test must be able to fail and must record the six untested git and pre-commit behaviours from observed runs.
- **Verifier:** The new plan's scratch-copy task lists each behaviour with the command that observes it, and its pass condition fails when the saving step is removed.
- **Linked deviation(s):** M1, M2, M3, M4, M8, M9
- **Priority:** P0

### Recommendation R-003: Repair the three Medium findings in the rebuild

- **File:** the new plan
- **Change:** Add the index and restore-instructions update to the archive conversion step (M11), say what detection Task 10 adds (M12), and make the template workflow install the evidence rules file (M13).
- **Verifier:** The second review lists none of the three again.
- **Linked deviation(s):** M11, M12, M13
- **Priority:** P1
