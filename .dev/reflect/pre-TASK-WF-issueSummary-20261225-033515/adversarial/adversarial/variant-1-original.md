persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6
model_observed: "claude-gw-tier1b[1m] (the reviewer's own report)"
reviewer_id: t5a-1
verdict: FAIL
card: |
  **Verdict: FAIL.** There are 9 blocking findings, 2 non-blocking and 1 minor. Phase 1 (the archive format research) looks sound. The serious problems are in the move of `.dev` into a submodule (a separate repository shown as a folder), in two acceptance checks, and in test coverage.

  All paths are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1442`. "Plan" means `.dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md`. "Spec" means `source.md` in the same folder.

  ## Blocking findings

  **F1. Unsaved work inside `.dev` can be lost when a worktree is removed (data loss).**
  - Task 7 covers only two things: unpushed files under `decide/shadow/` (the saved answers of Decide, the tool that answers worker questions), and uncommitted or untracked files (plan:135, 138-139).
  - Nothing checks commits made inside `.dev` but not pushed, anywhere else in it. Task records are an example.
  - Nothing saves ignored files inside `.dev`, although today's backup includes them (`scripts/worktree_cleanup.py:4376`, `4406-4414`).
  - Task 13 says the push-before-removal rule is one "which the check of Task 7 enforces" (plan:220). That is false.

  **F2. After the move, a worktree with `.dev` fetched can never be removed, and no task fixes it.**
  - A checked-out submodule has a `.git` file in its folder.
  - The cleanup script records any such file as a second checkout (`scripts/worktree_cleanup.py:1644-1645`) and keeps the worktree with "holds another checkout" (`:2511-2512`).
  - The only exemption is the `uv` cache (`:122`).
  - Git itself also refuses `git worktree remove` on a worktree with submodules unless forced. This is from my knowledge of git, not from a run. The script never forces (`:5203-5204`).
  - Task 7 changes neither.

  **F3. The main safety test for the move cannot fail.**
  - Task 11 passes if removal "keeps the worktree or saves the work" (plan:196).
  - It runs on a scratch clone with no push and no GitHub repository (plan:186).
  - A clone of a local folder has a local origin, so the script keeps it as "not our repo" (`scripts/worktree_cleanup.py:1373-1380`, `2377-2378`).
  - It would also keep it for F2.
  - So the check passes even if Task 7 does nothing. `archive` and `retire` also need a merged pull request or a stated reason (`:2413-2422`, `4394`), so the run cannot show whether they work.

  **F4. The plan gate loses its committed-copy check.** The plan gate is the check that refuses a push when a task plan failed review.
  - Task 8 changes only the function that lists touched packages (plan:147).
  - The gate also reads each package as committed (`remediate.py:1895-1929`, called at `:2222`). It does this so that an uncommitted delete or replacement cannot hide a failed review.
  - That read asks the main repository, which holds only a pointer for a submodule. It returns nothing.
  - A committed failed package that is then deleted without committing is skipped (`:2233-2234`).
  - The only new test uses an untracked package (plan:152), so it passes while this hole is open.
  - The file is `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`.

  **F5. Task 5's large-file test will always say "no change needed".**
  - The plan adds an exclusion only if `pre-commit run check-added-large-files --files <test archive>` refuses the file (plan:103).
  - That hook checks only files staged as newly added, unless told to check all. An unstaged test archive therefore passes.
  - The exclusion is then left out, and the first real commit of a weekly archive is refused at the 1000 KB limit (spec:65).
  - No acceptance bullet tests the hook (plan:107-111).
  - This rests on my knowledge of the hook, not on a file I read. I found a cached copy at `/home/coder/.cache/pre-commit/repomob5b7a8/pre_commit_hooks/check_added_large_files.py`. It is outside my grounding root, so I did not open it. Opening it would confirm or refute this.

  **F6. Task 13 breaks tests it does not list.**
  - It updates only `tests/core/test_project_claude_md_absolute_rules.py` (plan:222, 228).
  - The exact sentences it rewords are also pinned in `tests/skills/test_implement_unattended.py:542-575` and `tests/skills/test_worker_contract.py:3814-3837` (more entries further down).
  - `tests/unit/test_shadow_results_rules.py:23-24` requires the words "always staged" in the installed rule file.
  - Task 13 can pass its acceptance checks while the test suite fails. The spec asks that the tests pinning the rule pass (spec:70).

  **F7. One test will fail once `.dev` is a submodule, and Task 12 will not find it.**
  - `tests/unit/test_shadow_results_rules.py:11-16` runs `git check-ignore` on a path under `.dev/` and expects exit code 1.
  - For a path inside a submodule, git stops with an error (exit 128). This is from my knowledge of git, not from a run.
  - Task 12 searches only for tests that require files to exist (plan:207). This test requires none.
  - Task 14's "tests that do not need `.dev` pass" (plan:244) then fails.

  **F8. Task 14 does not handle local files already in `.dev` (data-loss risk).**
  - It prepares content, stops tracking `.dev/` and adds the submodule (plan:238).
  - Existing checkouts hold untracked and ignored files there: pull request monitor settings, sweep reports, kept contracts, the raw output store (`.gitignore:93-94`, `259-267`).
  - Those files stay behind. Git then refuses to add or fetch a submodule into a non-empty folder.
  - No step lists, moves or protects them, so the obvious way forward is to delete them.

  **F9. Converting the old archives breaks the index.**
  - Task 14 replaces the seven `.tgz` files with `.zip` files (plan:238).
  - `INDEX.tsv` maps every packed task to a `.tgz` name, and the new command reads it (plan:87, 95).
  - No step updates the index or the restore instructions in that folder's `README.md`.
  - After conversion, lookup and restore point at files that are gone (spec:62).

  ## Non-blocking findings

  **F10. Task 10's acceptance check asks for more than its design gives.**
  - The design uses the existing filter inspections with `core.fsmonitor=false` (plan:173).
  - A filter is a program git runs on file contents. The file-system monitor is a program git can run to watch for changes.
  - The existing inspections never look for a monitor setting. They block on a filter only when a tracked file selects it (`src/superclaude/cli/sweep/probes.py:1664-1685`).
  - The check requires either kind of setting to give "unknown" (plan:177), so the executor must add detection the body does not mention.

  **F11. The template workflow for the new repository would not run as described.**
  - The evidence check is the check that blocks bulky generated files. It loads its rules from an installed copy, a project `.claude/` copy or a source checkout (`src/superclaude/cli/evidence/cli.py:74-90`).
  - A fresh CI run in the `.dev` repository has none of these, and Task 9 does not say the template must install one (plan:161, 166).
  - It would stop with "policy missing".

  **F12 (minor). Task 6's file count will not move without staging.**
  - `git ls-files` counts the staging index. Deleting files from disk does not change it.
  - Task 6 records the count right after packing, with no staging step (plan:119), yet expects fewer tracked files (plan:125).

  ## What I checked and what I did not
  - **Checked:** the plan and spec in full; the cleanup script's rules, save step and removal step; the plan gate; the sweep's git calls; the evidence check and its rules; `.gitignore`; the pre-commit settings; the tests that pin the staging rule; the owner's answers of 2026-12-17.
  - **Not checked:** I ran nothing. The git and pre-commit behavior in F2, F5, F7 and F8 comes from my knowledge of those tools. I did not check all of the roughly 250 test files that mention `.dev`.

  ## Findings block

  ```findings-v2
  {"id":"F1","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"No task checks unpushed commits (outside decide/shadow) or saves ignored files inside a .dev submodule before worktree removal; Task 13 wrongly says Task 7 enforces the push rule.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":135,"line_end":141},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":220,"line_end":220,"quote":"which the check of Task 7 enforces"}]}
  {"id":"F2","severity":"CRITICAL","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"A checked-out .dev submodule makes the cleanup script keep the worktree (holds another checkout) and git refuses unforced removal; no task changes either, so worktrees cannot be retired.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":131,"line_end":141},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":71,"line_end":71}]}
  {"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 11's 'removal keeps the worktree or saves the work' cannot fail: a local scratch clone is kept as 'not our repo' and for its nested .git, whatever Task 7 does.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":186,"line_end":186},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":196,"line_end":196}]}
  {"id":"F4","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 8 changes only _gate_touched; the gate's committed-copy read (_head_package) sees nothing inside a submodule, so an uncommitted delete can hide a failed review, and the only test misses it.","refs":["REQ-1442016"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":147,"line_end":154},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":69,"line_end":69}]}
  {"id":"F5","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5 adds the large-file exclusion only if the hook refuses via --files, but the hook checks only staged added files, so the test passes and real archives are later refused.","refs":["REQ-1442012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":103,"line_end":111},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":65,"line_end":65}]}
  {"id":"F6","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 13 updates one pinning test; test_implement_unattended, test_worker_contract and test_shadow_results_rules also pin the reworded text and would fail while its checks pass.","refs":["REQ-1442017"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":222,"line_end":230},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":70,"line_end":70}]}
  {"id":"F7","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"test_shadow_results_rules runs git check-ignore under .dev/, which errors inside a submodule; Task 12 searches only for tests needing files to exist, so it is missed and Task 14 fails.","refs":["REQ-1442014","REQ-1442015"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":207,"line_end":214},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":244,"line_end":244}]}
  {"id":"F8","severity":"MAJOR","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Task 14 has no step for untracked or ignored files left in .dev in existing checkouts; they block the submodule and are exposed to deletion.","refs":["REQ-1442013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":236,"line_end":247}]}
  {"id":"F9","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 14 converts the seven .tgz files to .zip but no step updates INDEX.tsv or the restore README, so lookup and restore point at removed files.","refs":["REQ-1442009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":238,"line_end":238},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":87,"line_end":95},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/source.md","line_start":62,"line_end":62}]}
  {"id":"F10","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 10 requires 'unknown' for a filter or fsmonitor setting, but its design (existing filter inspections, fsmonitor forced off) does not detect fsmonitor or an unselected filter.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":173,"line_end":177}]}
  {"id":"F11","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 9's workflow template need not install the evidence rules file; in a CI run of the .dev repository the check would stop with 'policy missing'.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":161,"line_end":166}]}
  {"id":"F12","severity":"MINOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 6 compares git ls-files counts before and after packing with no staging step, so the count does not drop as written.","refs":["REQ-1442006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-033515/TASK-WF-issueSummary-20261225-033515.md","line_start":119,"line_end":125}]}
  ```

  reviewer_model_self_report: I am running as claude-gw-tier1b[1m].
calibration:
  calibrator_model_class: opus
  calibrator_diversity: full
  C: 0.75
