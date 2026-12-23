86ae3422c1bf8312ffe81aa384a976381529c8c5
Review one task for spec compliance.

Task brief: ## Task 19: Change the command and skill text and the pins that name the old field boundary

Depends on: Task 18, Task 7

Edit `src/superclaude/commands/issue.md` and `src/superclaude/skills/sc-issue-protocol/SKILL.md`, each spot located by quoted text. In `commands/issue.md`: the `description:` line and the `--create` bullet name the Priority issue field next to the Complexity issue field; the `**Will:**` bullet `On create: set the issue type and the Complexity field ...` names the Priority issue field and the Project Priority field and the agreement check; and the `**Will Not:**` line `- Write any issue field other than Complexity.` becomes `- Write any issue field other than Complexity and Priority.`. In `SKILL.md`: the `--create` mode line, the row of `refs/labels.md` in the file table, the row of `scripts/issue_prepare.py` (it now also sets the Project Priority field with `--priority` and prints the check), the create step 6 sentence that lists the field write (add step 6c), the sentence in the repository and GitHub call rules that lists the orchestrator's writes (add the Priority field writes), and the `**Will Not:**` line `- Write any issue field other than Complexity.` (same rewording); also the two lines at the start of the create steps that say what the return contract carries stay as they are. Then update the pins that name the old wording, with no assertion deleted or loosened: in `tests/skills/test_issue_protocol.py` the function `test_write_any_issue_field_other_than_complexity_stays_in_both_files` (the string `"- Write any issue field other than Complexity.\n"`), the needle `"Write any issue field other than Complexity."` in `test_skill_md_states_the_create_rules_of_the_issue_type_and_field` and the two asserts of `test_command_and_skill_agree_on_the_new_create_boundaries` become the new line `Write any issue field other than Complexity and Priority.`; in `tests/commands/test_issue_command.py` the assert `"- Write any issue field other than Complexity.\n" in will_not` becomes the new line. Add to `tests/skills/test_issue_protocol.py` one test that `refs/create.md` names step 6c with the flags `--no-assign`, `--no-label` and `--priority`, one test that `refs/labels.md` holds the heading `## Priority field` and the `priority check:` line shape, and one test that `commands/issue.md` and `SKILL.md` both name the Priority issue field. Do not change the name `--prepare` or any flag, STOP code or return-contract field. After the text edits of Tasks 7, 18 and 19, run `test_every_write_verb_hit_is_classified` and `test_classification_table_has_no_stale_entries` in `tests/skills/test_worker_contract.py`; for every changed or new write-verb line of `SKILL.md`, `refs/create.md`, `refs/labels.md` or `refs/prepare.md`, update or add the `WRITE_VERB_CLASSIFICATION` key (path, verb, stripped line text) with the same category and a reason of the same kind as the line it replaces (the entries at `tests/skills/test_worker_contract.py:4628-4724` show the shape) (F3).

Acceptance criteria:
- T19.AC1: `uv run pytest tests/skills/test_issue_protocol.py tests/commands/test_issue_command.py tests/skills/test_issue_worker_agents.py -q` passes in full, and the number of tests only grows.
- T19.AC2: `git diff origin/integration -- src/superclaude/commands/issue.md src/superclaude/skills/sc-issue-protocol/SKILL.md` shows only the wording changes above, and the `Will Not` line reads `- Write any issue field other than Complexity and Priority.` in both files.
- T19.AC3: `grep -rn "src/superclaude" src/superclaude/commands/issue.md src/superclaude/skills/sc-issue-protocol/SKILL.md src/superclaude/skills/sc-issue-protocol/refs` shows no new line (the repository rule against hard-coded source paths in installed primitives).
- T19.AC4: `uv run pytest tests/skills/test_worker_contract.py -q` passes, and `git diff origin/integration -- tests/skills/test_worker_contract.py` shows only classification entries (F3).
- T19.AC5: Start state: none, launch path unchanged: src/superclaude/commands/issue.md:1
Global constraints: ## Constraints

- Preconditions: the owner has answered decisions 1 to 3 (section 10 of `./source.md`): Priority stays at the top and nothing comes before it; decision 3 is yes, so the four extra files are in scope. The coordinator's approval of this plan is the yes to the readings R-1 to R-6 of that section: R-1, Priority is the first heading, above the TL;DR line; R-2, the four create templates move too; R-3, labels are checked and not written; R-4, the files outside the issue's own list for the field work are accepted; R-5, the size gate with a two-part split; R-6, the `## In plain words` section sits right after `## Priority`. If the approval carries a different answer, stop and revise this plan instead of continuing.
- Source of truth is `src/superclaude/`. Never stage anything under `.claude/`. This change edits skill files, so `make sync-dev` copies real files this time; run it as a gate, never edit `.claude/` by hand. `.dev/tasks` is staged by the submit step, not by a task.
- Layout contract (section 3 of `./source.md`): each of the eight bodies (the file `ISSUE-FULL.md` is cut at the line `<!-- issue-template: full -->`) has exactly one whole-line heading `## Acceptance Criteria` and exactly one whole-line heading `## Priority`; `## Priority` is the first level-2 heading of the body, so only the leading guide comment may precede it (no wrapper heading, no TL;DR line, no route section); `## Acceptance Criteria` comes after it and before the closing headings; the first non-empty line after `## Priority` contains `Exactly one of Urgent, High, Medium or Low`; no line starts with `**Priority.**`; the last non-wrapper level-2 headings equal the template's closing set, in order (create templates `Fix approach`, `Test plan`; `ISSUE-HANDOFF.md` `Who it is for`; `ISSUE-BACKLOG.md`, `ISSUE-STANDARD.md` and `ISSUE-FULL.md` `Pick-up note`; wrapper headings containing `[HUMAN]`, `[/HUMAN]`, `[AGENT]` or `[/AGENT]` are ignored); route sections are free between Priority and the closing set; the two bug create templates may also carry `Expected Behavior` as a criteria source. Counts and positions use whole lines, never substring search, because line 1 of each create template is a comment that quotes `## Priority, ## Fix approach and ## Test plan`.
- Scope is the files named in section 1 of `./source.md` and nothing else: the eight templates; `tests/skills/test_issue_template_consistency.py` (new); `tests/skills/test_issue_criteria.py` (new `SHAPES` rows only); `tests/skills/test_issue_protocol.py`; `tests/skills/test_issue_prepare.py`; `tests/commands/test_issue_command.py`; `tests/skills/test_worker_contract.py` (the classification keys of its write-verb audit only, no assertion deleted or loosened; F3); `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`; `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `refs/labels.md` and `refs/prepare.md`; `src/superclaude/skills/sc-issue-protocol/SKILL.md`; `src/superclaude/commands/issue.md`; and the four extra files `tests/cli/test_issue_body_templates.py`, `src/superclaude/core/ISSUE-TIERS.md`, `src/superclaude/cli/sweep/ask_format.py` (one comment line) and `docs/testing/release/G01-routing-help.md`; plus files under this package's `./artifacts/`. Everything from `issue_prepare.py` to `commands/issue.md` and the four extra files lies outside the issue's own allowed-file list by the owner's direction (decisions 2a and 3). `tests/skills/test_worker_contract.py` lies outside it too, and the coordinator's approval of this plan is the yes for it (F3).
- Byte-identical to `origin/integration`: `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`, `src/superclaude/core/CLAUDE.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, the three worker agent files `src/superclaude/agents/issue-worker-t1.md`, `issue-worker-t2.md` and `issue-worker-t3.md`, `tests/skills/test_issue_worker_agents.py`, and the sentence of `refs/create.md` that starts `At every depth (quick, standard and deep) the worker fills` (pinned by `PLAN_SECTIONS_SENTENCE` in `tests/skills/test_issue_protocol.py` with the comment "it must not change"). No front matter, metadata block or new template field is added (issue 971 owns that). The release-testing templates `sc-release-testing-protocol/templates/parent-body.md` and `test-body.md` are not touched.
- Every template and text edit is located by its quoted whole-line text; line numbers in this plan are hints. If the quoted text is not found exactly once, stop and re-read the file. No existing assertion is deleted or loosened; the only changes to existing tests are the insertion-only edit of expected output lists that Task 17 names (F1) and the pin changes that Tasks 7, 13 and 19 name. All Python commands use `uv run`.
- Red first: the new test is run red before any template edit (Task 3) and is green only after Tasks 5 to 12; between those tasks the template tests that read the moved text fail, and the task bodies say which. Push nothing and open no pull request before every task is done.
- Priority write path rules: the helper `issue_prepare.py` stays standard library only; it never creates a label, a Project field, an issue field or an option; it never writes `Approved`; with `--priority` it writes only the Priority issue field and the Project Priority field; labels are checked and never written or removed; a missing Project, item, field or option is a `not set` line and never stops the run; the helper's budget of 30 GitHub calls and its read-only-by-default safety scan (`check_argv` and `check_mutations` in `tests/skills/test_issue_prepare.py`) stay in force.
- Evidence rule (issue 1591): keep only the summary line and the `FAILED` or `ERROR` lines of a test run as evidence under `./artifacts/`, never a whole verbose log. Run one full test run alone, in the background, and wait on that process or bound the wait; a wait on a marker line must also stop when the test process is gone. If a gate is red, first fix the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts git records as 755). A failure that remains must be shown to fail the same way on a clean copy of `origin/integration` and be named in the notes.
- Size gate: the issue limits the whole diff to 300 changed lines and this scope is expected to exceed it. After Task 3, estimate the remaining diff; if it is likely to exceed 300 lines, stop and report to the coordinator, offering the two-part split (Part A, Tasks 1 to 15, layout and the four extra files; Part B, Tasks 16 to 21, the Priority write path) without assuming it.
Start sha: 86ae3422c1bf8312ffe81aa384a976381529c8c5
Diff against the start snapshot: diff --git a/src/superclaude/commands/issue.md b/src/superclaude/commands/issue.md
index 800b8b334..2a5dede76 100644
--- a/src/superclaude/commands/issue.md
+++ b/src/superclaude/commands/issue.md
@@ -1,7 +1,7 @@
 ---
 name: issue
 version: "1.2.0"
-description: "Claim a GitHub issue on the origin repo (assign it, check its accuracy, write a summary and a next-step prompt, then create an Orca worktree and hand it to the coordinator, which starts an agent in it) or create a templated issue with a GitHub issue type, the Complexity issue field and a mode label"
+description: "Claim a GitHub issue on the origin repo (assign it, check its accuracy, write a summary and a next-step prompt, then create an Orca worktree and hand it to the coordinator, which starts an agent in it) or create a templated issue with a GitHub issue type, the Complexity and Priority issue fields and a mode label"
 category: workflow
 complexity: advanced
 mcp-servers: [litellm, auggie, codegraph]
@@ -14,7 +14,7 @@ argument-hint: "--claim <number|url> [--pipeline worktree|full|none] [--submit]
 Two modes on the repository that `origin` points at:
 
 - `--claim` takes an existing issue: assigns it to you on GitHub and, when one exists, on its ClickUp task; checks whether the issue text is still accurate against today's code and the pull requests merged since it was opened; writes a summary and a next-step prompt under `.dev/issues/<N>/`; posts two marked comments; then, unless `--pipeline none`, creates (or reuses) the Orca worktree `issue-<N>` and writes one handoff record for the project's primary coordinator, which starts the one Claude Code agent in that worktree at the `--pipeline` level (the claim itself starts no agent). Orca must be running (STOP `E-ORCA-REQUIRED` otherwise, before anything is assigned or posted). The claim first reads the issue's GitHub "blocked by" links and stops with `E-BLOCKED`, naming each open blocker, while any is open (before anything is assigned or posted); a list that cannot be read does not stop the claim, and its final output says the check could not run. The levels: `worktree` stops at a plan until a prompt whose first line is `/sc:implement` or `/task` approves the Skill call (whoever sends it; a commit or a push is never unlocked). `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value. `none` stops after the comments: it creates no worktree and launches no agent. Level `full` with `--submit` is started by the coordinator like the other governed levels (contract amendment A5, approved on 2026-12-03, issue 771). With no `--pipeline` the claim picks `worktree` or `full` from the issue (the rule is in the skill, `refs/claim.md`). Nothing ever merges. When the launch-level guard is missing or not effective the coordinator's `enforce` step refuses the start with `W-ENFORCEMENT-ABSENT` (no agent starts); the coordinator installs the L2 pre-push hook in the clone's shared hooks directory, and when that hook is not in effect it warns with `W-L2-ABSENT` and the start continues (the IR-7 refusal arrives switched off in the separate last #441 commit, `IR7_REFUSE = False`). The ship gate is open: OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and a governed claim (`worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure). The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8. With `--prepare` and no `--pipeline` the claim runs at level `none`: a manual start at `worktree` or `full` would write a handoff the coordinator never adopts, and that open handoff would block the watcher's later claim of the issue.
-- `--create` turns a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field, a mode label and, by default, the watcher's `issue-watch:trigger` label (each label only when the repository has it; assignment, Status and Pipeline still need `--prepare`). Before it posts, it checks every existing issue of the repository (every issue is screened and the whole body of every flagged one is read, with no limit on either) and sorts each flagged one into Duplicate, Overlap, Related, Blocked by or Blocks; it never posts a Duplicate. GitHub only: no ClickUp task.
+- `--create` turns a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity and Priority issue fields, a mode label and, by default, the watcher's `issue-watch:trigger` label (each label only when the repository has it; assignment, Status and Pipeline still need `--prepare`). Before it posts, it checks every existing issue of the repository (every issue is screened and the whole body of every flagged one is read, with no limit on either) and sorts each flagged one into Duplicate, Overlap, Related, Blocked by or Blocks; it never posts a Duplicate. GitHub only: no ClickUp task.
 
 Both modes post directly to GitHub; nothing is shown for approval first. The one exception is `--create`: it stops for exactly one question only when the draft contradicts your own description, instruction or flag, when an existing issue is a Duplicate of the new one, or when one overlaps it (an Overlap), and never for added material.
 
@@ -106,14 +106,14 @@ Coordinator handoff for `--pipeline none`: the claim leaves its files in the che
 - Spawn tier-pinned worker agents for every lookup, accuracy check and draft, and Bash-free judging agents for the related-issue check of `--create`.
 - Write every artifact under `.dev/issues/` from a template.
 - On claim: assign the issue, assign the ClickUp task when `CLICKUP_API_TOKEN` and `CLICKUP_WORKSPACE_ID` are set, post or update the accuracy-check and claim comments and, unless `--pipeline none`, create or reuse the Orca worktree `issue-<N>` and write one handoff for the coordinator, which starts the one agent in it at the chosen level (`--pipeline none` stops after the comments, with no worktree). Nothing is ever merged.
-- On create: set the issue type and the Complexity field, apply the mode label and the `issue-watch:trigger` label, each only when it already exists in the repo, and list everything it could not set.
+- On create: set the issue type, the Complexity field and the Priority issue field (taken from the `## Priority` line of the body, which is a copy of the field), apply the mode label and the `issue-watch:trigger` label, each only when it already exists in the repo, and list everything it could not set. It also sets the Project's Priority field and prints a check that the field, the Project field, any priority label and the body agree; labels are compared, never written.
 - On create: check the existing issues first, record Blocked by and Blocks relationships through GitHub's issue dependency endpoint (a refused write is listed and never stops the run), and comment on an existing issue only when you choose that.
 - With `--prepare`: assign the issue, apply the watcher's trigger label when the repository already has it, set Status and Pipeline on the issue's existing live Project item, read each back, and list everything it could not set.
 
 **Will Not:**
 - Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself (the coordinator-started agent may, at the level the user chose).
 - Create labels, issue types, issue fields, ClickUp tasks, or interact with any repository other than `origin`.
-- Write any issue field other than Complexity.
+- Write any issue field other than Complexity and Priority.
 - With `--prepare`: write the `Approved` field, record a grant row or any approval; add an issue to a Project; create a Project field or option; move a Status that is neither empty nor Backlog; set Status or Pipeline on an approved issue.
 - Stage or commit `.dev/issues/`.
 - Pass an Orca link flag.
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 48781224a..5c5825136 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: sc:issue-protocol
-description: "Behavioral protocol for /sc:issue: --claim assigns an existing GitHub issue on the origin repo (and its ClickUp task), checks its accuracy, writes a summary and a next-step prompt, then creates an Orca worktree and writes a handoff for the coordinator, which starts the agent in it at the --pipeline level; --create files a templated GitHub issue with a GitHub issue type, the Complexity issue field and a mode label. Spawns tier-pinned worker agents for every lookup and draft; the orchestrator makes every GitHub and ClickUp write."
+description: "Behavioral protocol for /sc:issue: --claim assigns an existing GitHub issue on the origin repo (and its ClickUp task), checks its accuracy, writes a summary and a next-step prompt, then creates an Orca worktree and writes a handoff for the coordinator, which starts the agent in it at the --pipeline level; --create files a templated GitHub issue with a GitHub issue type, the Complexity and Priority issue fields and a mode label. Spawns tier-pinned worker agents for every lookup and draft; the orchestrator makes every GitHub and ClickUp write."
 allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Task, Skill, AskUserQuestion
 ---
 
@@ -15,7 +15,7 @@ mcp-servers: [litellm, auggie, codegraph]
 Two modes, chosen by the command (`~/.claude/commands/sc/issue.md`), which has already validated the flags:
 
 - **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write a summary cheatsheet and the next-step prompt; post two marked comments; then, unless `--pipeline none` (which creates no worktree, launches no agent and ends after the comments), create or reuse the Orca worktree `issue-<N>`, copy `.dev/issues/<N>/` into it and write one handoff record (`superclaude issue-pipeline handoff-create`) for the project's primary coordinator, which starts the one work agent there with `worker-start` at the level `--pipeline` names: `worktree` plans and waits for approval. `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value. With no `--pipeline` the claim picks `full` or `worktree` from the issue (the rule is in `refs/claim.md`, Wave 5). Nothing ever merges. With `--stage research|spec|plan|implement|debug` (the watcher's prompt carries it, one stage per Project Status; `implement` runs `/sc:implement` on the issue's existing tasklist) the first step of `next-steps.md` is that stage's command and the launch prompt names it; the work agent's last step is writing `.dev/issues/<N>/result.md` (three lines: `outcome`, `artifacts`, `pull_request`), because only the coordinator writes to an issue, a label or a Project. This skill never runs a step of `next-steps.md` itself (B2).
-- **`--create "<description>"`**: turn a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label, and post it. The watcher's `issue-watch:trigger` label is requested by default; assignment, Status and Pipeline need `--prepare`, and approval is never recorded. GitHub only: no ClickUp task and no self-assignment except with `--prepare` (B6).
+- **`--create "<description>"`**: turn a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity and Priority issue fields and a mode label, and post it. The watcher's `issue-watch:trigger` label is requested by default; assignment, Status and Pipeline need `--prepare`, and approval is never recorded. GitHub only: no ClickUp task and no self-assignment except with `--prepare` (B6).
 
 For issues filed through `/sc:issue --create`, its four templates replace the template choice of rule 10 in the distributed `CLAUDE.md` (Lite `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md`, Standard `ISSUE-STANDARD.md`, Full `ISSUE-FULL.md`); rule 10 still picks the tier by complexity and scope (`ISSUE-TIERS.md`) and governs issues filed without `/sc:issue`.
 
@@ -28,7 +28,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `refs/claim.md` | at the start of claim mode: Waves 0-8 in detail, the effort and complexity rubric, marker handling |
 | `refs/create.md` | at the start of create mode: Waves 0-5 with the related-issue lookup, the screen of Wave 1a and the judgement of Wave 1b, flag-settling table, depth-to-worker table, contradiction prompt rule, the Priority rule set and the three required plan sections |
 | `refs/chains.md` | claim Wave 5: the six default next-step chains and the `/sc:recommend` goal format |
-| `refs/labels.md` | create Wave 5: the mode labels, the issue type and Complexity field rules, the output lines and the maintainer's one-time label creation lines |
+| `refs/labels.md` | create Wave 5: the mode labels, the issue type, Complexity field and Priority field rules, the output lines and the maintainer's one-time label creation lines |
 | `refs/tiers.md` | before the first worker spawn of either mode: tier map, pinning rule, `E-TIER-UNAVAILABLE` |
 | `refs/prepare.md` | claim Wave 3b and create step 6b, only with `--prepare`: the helper call, the output lines, the consent line, the return-contract values, the repeat and partial-failure rules and what is never written |
 | `refs/estimate.md` | claim Wave 4, the estimate job (phase 3, adoption): the definitions of subsystem, complexity and time basis, the summary-line channel rules, the Phases and Shadow records sections and the machine-read constants block |
@@ -36,7 +36,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the te
 | `scripts/estimate_lookup.py` | claim Wave 4, the estimate job: `validate-breakdown --in <run output>` checks the estimate agent's pieces and totals them exactly (JSON `{valid, pieces, total, cause}`); later subcommands are added here |
 | `scripts/estimate_filter.py` | claim Wave 4, the estimate job, before the estimate agent is spawned: writes `<D>/estimate/<run-id>/input.md` (title, body and non-marked comments with the complexity, effort, size and hours lines masked, plus the merged pull requests and commits of `scout.md` without the first guesses) and the active-run pointer `.dev/estimate-active-run.json`; JSON `{status, input, output, kept_lines, masked_lines, dropped_comments, pointer, replaced_pointer}` |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
-| `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`, and claim Wave 4 with its read-only `--read-status` (a claim without `--stage`; it prints one `project-status:` line and writes nothing): assigns the running login (or, with `--assignee <login>`, makes that push-permission login the only assignee; `--no-assign` and `--no-label` skip the assignee and the label), applies the watcher's trigger label, sets the Project Status and Pipeline and, with `--complexity` or `--priority`, the organization's Complexity or Priority issue field and, with `--iteration current`, the Project's Iteration to the iteration whose dates include today (UTC), reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
+| `scripts/issue_prepare.py` | claim Wave 3b and create step 6b, only with `--prepare`, and claim Wave 4 with its read-only `--read-status` (a claim without `--stage`; it prints one `project-status:` line and writes nothing): assigns the running login (or, with `--assignee <login>`, makes that push-permission login the only assignee; `--no-assign` and `--no-label` skip the assignee and the label), applies the watcher's trigger label, sets the Project Status and Pipeline and, with `--complexity` or `--priority`, the organization's Complexity or Priority issue field (`--priority` also sets the Project's Priority field and prints the `priority check:` line; create step 6d calls it with `--no-assign --no-label`) and, with `--iteration current`, the Project's Iteration to the iteration whose dates include today (UTC), reads each back and prints one line per item; never writes `Approved`, a grant row, a label or a Project item |
 | `scripts/issue_criteria.py` | claim Wave 4 (`extract`, then `append`): writes the issue's acceptance criteria into `issue-summary.md` as `REQ-<issue><ddd>` bullets; claim Wave 5 feature chains and the plan gate carry and cite them (bug plans do not yet) |
 | `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`) and Wave 7 (`worktree`), and the coordinator's `pending` and `enforce` steps; its `launch` subcommand is a retired manual path, not a claim step: the only file that calls `orca` |
 | `scripts/fetch_candidates.py` | create Wave 1: reads every issue of the repo with one paginated read-only GET (no search, no limit), writes `<D>/candidates.json` and the `<D>/index-<k>.txt` parts for the screen, and prints counts only, never a title or a body |
@@ -120,7 +120,7 @@ Load `refs/create.md` now. `<D>` = `.dev/issues/draft-<YYYYMMDD-HHMMSS>-<slug>/`
 3. **Wave 2, settle the flags** by the depth table of `refs/create.md`; complexity follows depth and the `Issue type` row follows from the mode and the area; the result goes to `<D>/flags.md` from `templates/flags-decision.md`. Deep with all flags given runs `Skill sc:adversarial-protocol` with `--compare <D>/flags-user.md,<D>/flags-t1.md --depth quick`.
 4. **Wave 3, pick the template**: mode selects feature or bug; `quick`/`standard` select the simple template, `deep` the complex one.
 5. **Wave 4, draft the body** with the depth's worker into `<D>/issue-body.md` and `<D>/draft-notes.md`. At every depth the worker fills `## Priority`, `## Fix approach` and `## Test plan` from the `/sc:analyze` pass and never writes "Not known yet" there (rules in `refs/create.md`). Ask no question when `draft-notes.md` holds only additions or nothing and `related-issues.md` holds only Related and None rulings; ask one combined question only for a supported contradiction of the user's own description, instruction or flag, a Duplicate ruling, an Overlap ruling or a Blocked by or Blocks ruling (no dependency is recorded without the person's answer).
-6. **Wave 5, post.** Load `refs/labels.md`. Step 0 first: a Duplicate stop posts nothing and ends with STOP `E-DUPLICATE`; the chosen "comment on #<M> instead" posts or edits `related-comment.md` on #<M>, creates no issue and ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply the mode label and the trigger label `issue-watch:trigger`, each only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` or `"[BUG] <title>"` with `--body-file <D>/issue-body.md` and `--type "<name>"` when the wanted issue type is listed in `scout.md` (failure STOP `E-CREATE-FAILED`); rename `<D>` to `.dev/issues/<N>/`; read the issue type back; set the Complexity field with the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`); record each Blocked by and Blocks pair the person chose to record with the dependency POSTs of step 6a (`refs/create.md`); post the pushback comment from `templates/create-review-comment.md` when Wave 2 found a disagreement at standard or deep. Print the issue URL, the directory, the labels not applied, every `not set` line, one `kept without approval: <item>` line for every retained addition and the question outcome, the `related:`, `dependency recorded:` and `related check:` lines. A failed type, field or dependency never stops the run once the issue exists. No ClickUp call (B6).
+6. **Wave 5, post.** Load `refs/labels.md`. Step 0 first: a Duplicate stop posts nothing and ends with STOP `E-DUPLICATE`; the chosen "comment on #<M> instead" posts or edits `related-comment.md` on #<M>, creates no issue and ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply the mode label and the trigger label `issue-watch:trigger`, each only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` or `"[BUG] <title>"` with `--body-file <D>/issue-body.md` and `--type "<name>"` when the wanted issue type is listed in `scout.md` (failure STOP `E-CREATE-FAILED`); rename `<D>` to `.dev/issues/<N>/`; read the issue type back; set the Complexity field with the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`); set the Priority issue field and the Project Priority field with create step 6d of `refs/create.md` (the helper call with `--priority`; a failure is a `not set` line, never a STOP); record each Blocked by and Blocks pair the person chose to record with the dependency POSTs of step 6a (`refs/create.md`); post the pushback comment from `templates/create-review-comment.md` when Wave 2 found a disagreement at standard or deep. Print the issue URL, the directory, the labels not applied, every `not set` line, one `kept without approval: <item>` line for every retained addition and the question outcome, the `related:`, `dependency recorded:` and `related check:` lines. A failed type, field or dependency never stops the run once the issue exists. No ClickUp call (B6).
 6b. **Wave 5, step 6b, prepare.** Only with `--prepare`, and only when the issue exists (never for the Duplicate stop or the comment-instead branch): after the dependency writes of step 6a and before the pushback comment, load `refs/prepare.md` and run `scripts/issue_prepare.py` with `--membership-reads 3`; its JSON goes to `.dev/issues/<N>/prepare.json` and its lines to the final output, after the `not set` lines of the classification. Exit 1 or 2 is one warning line `prepare unchecked: <reason>`, never a STOP.
 
 ## Return contract
@@ -213,6 +213,7 @@ On a STOP, also print the STOP code and its message.
 | The mode label or the trigger label is missing in the repo | Skip it; list it as `not applied: label missing in repo: <name>` in the final output; the issue is still created |
 | The wanted issue type is missing in the repo, the lookup failed, or the type is not applied after create | Create the issue without `--type` or keep it as created; continue and list `not set: issue type <name>: <reason>` in the final output |
 | The Complexity field or its option is missing, the lookup failed, the POST fails or the value is not applied after create | Keep the issue; continue and list `not set: field Complexity <value>: <reason>` in the final output |
+| The Priority field or its option is missing, the lookup failed, the POST fails, the Project Priority write fails or the places disagree after create | Keep the issue; continue and list `not set: field Priority <value>: <reason>`, `not set: Project Priority <value>: <reason>` or the `priority check:` line in the final output |
 | A Duplicate ruling and a stop (chosen, or nobody to answer) | STOP `E-DUPLICATE`; nothing is posted and no issue is created |
 | The chosen "comment on #<M> instead" | The related comment is posted or edited on #<M>, no issue is created, STOP `E-COMMENT-INSTEAD`; a comment that fails to post is STOP `E-POST-FAILED`; a comment that still holds secret-like text after one rewrite is not posted: STOP `E-COMMENT-SECRET` |
 | `scripts/fetch_candidates.py` exits 1 (the issues of the repo could not be read; the worker's `scout.md` carries `check did not run: <reason>`) | STOP `E-RELATED-CHECK-FAILED` before Wave 1a: nothing is posted, no issue is created, the draft directory is kept; a failed read is never treated as a repo with no issues |
@@ -237,7 +238,7 @@ On a STOP, also print the STOP code and its message.
 - Merge anything.
 - Pass an Orca link flag, or call `orca` anywhere but `scripts/orca_worktree.py`.
 - Create a label, an issue type, an issue field, a ClickUp task or a GitHub repository setting.
-- Write any issue field other than Complexity.
+- Write any issue field other than Complexity and Priority.
 - With `--prepare`: write the `Approved` field, record a grant row or any approval; add an issue to a Project; create a Project field or option; move a Status that is neither empty nor Backlog; set Status or Pipeline on an approved issue.
 - Pass the `model` parameter on an Agent call, or fall back to an alias.
 - Touch any repository other than `origin`, or fetch any other remote.
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 0a9647714..5a305baf6 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -810,7 +810,9 @@ def test_every_claim_gate_after_wave_5_treats_prepare_without_pipeline_as_level_
 
 def test_write_any_issue_field_other_than_complexity_stays_in_both_files():
     for path in (SKILL, COMMANDS / "issue.md"):
-        assert "- Write any issue field other than Complexity.\n" in _text(path)
+        assert "- Write any issue field other than Complexity and Priority.\n" in _text(
+            path
+        )
 
 
 def test_skill_will_not_names_the_prepare_prohibitions():
@@ -1454,7 +1456,7 @@ def test_skill_md_states_the_create_rules_of_the_issue_type_and_field():
     for needle in (
         "create mode adds `--type <name>`",
         "gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>",
-        "Write any issue field other than Complexity.",
+        "Write any issue field other than Complexity and Priority.",
         "The wanted issue type is missing in the repo",
         "The Complexity field or its option is missing",
     ):
@@ -1465,13 +1467,34 @@ def test_skill_md_states_the_create_rules_of_the_issue_type_and_field():
 def test_command_and_skill_agree_on_the_new_create_boundaries():
     command = _text(COMMANDS / "issue.md")
     skill = _text(SKILL)
-    assert "Write any issue field other than Complexity." in command
-    assert "Write any issue field other than Complexity." in skill
+    assert "Write any issue field other than Complexity and Priority." in command
+    assert "Write any issue field other than Complexity and Priority." in skill
     assert "issue types, issue fields" in command
     assert "an issue type, an issue field" in skill
     assert "fixed set" not in command
 
 
+def test_create_ref_names_the_priority_step_and_its_helper_flags():
+    text = _text(REFS / "create.md")
+    step = text[text.index("6d.") :]
+    for flag in ("--no-assign", "--no-label", "--priority"):
+        assert flag in step.split("\n\n")[0]
+    assert text.index("6c.") < text.index("6d.") < text.index("\n7.")
+
+
+def test_labels_ref_holds_the_priority_field_section_and_the_check_line():
+    text = _text(REFS / "labels.md")
+    assert "## Priority field" in text
+    assert "priority check:" in text
+    assert "not set: field Priority" in text
+
+
+def test_command_and_skill_both_name_the_priority_issue_field():
+    for path in (COMMANDS / "issue.md", SKILL):
+        assert "Priority issue field" in _text(path)
+    assert "create step 6d" in _text(SKILL)
+
+
 HANDOFF_START = "Coordinator handoff for `--pipeline none`:"
 
 
diff --git a/tests/commands/test_issue_command.py b/tests/commands/test_issue_command.py
index ce7abba2a..1258b3838 100644
--- a/tests/commands/test_issue_command.py
+++ b/tests/commands/test_issue_command.py
@@ -512,7 +512,7 @@ def test_prepare_boundaries_keep_every_old_will_not_line():
         in will
     )
     assert "set Status and Pipeline on the issue's existing live Project item" in will
-    assert "- Write any issue field other than Complexity.\n" in will_not
+    assert "- Write any issue field other than Complexity and Priority.\n" in will_not
     assert "- Create labels, issue types, issue fields, ClickUp tasks" in will_not
     for phrase in (
         "write the `Approved` field, record a grant row or any approval",
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 047cbb366..cfb58a960 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4675,7 +4675,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-issue-protocol/SKILL.md",
         "gh api",
-        '6. **Wave 5, post.** Load `refs/labels.md`. Step 0 first: a Duplicate stop posts nothing and ends with STOP `E-DUPLICATE`; the chosen "comment on #<M> instead" posts or edits `related-comment.md` on #<M>, creates no issue and ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply the mode label and the trigger label `issue-watch:trigger`, each only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` or `"[BUG] <title>"` with `--body-file <D>/issue-body.md` and `--type "<name>"` when the wanted issue type is listed in `scout.md` (failure STOP `E-CREATE-FAILED`); rename `<D>` to `.dev/issues/<N>/`; read the issue type back; set the Complexity field with the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`); record each Blocked by and Blocks pair the person chose to record with the dependency POSTs of step 6a (`refs/create.md`); post the pushback comment from `templates/create-review-comment.md` when Wave 2 found a disagreement at standard or deep. Print the issue URL, the directory, the labels not applied, every `not set` line, one `kept without approval: <item>` line for every retained addition and the question outcome, the `related:`, `dependency recorded:` and `related check:` lines. A failed type, field or dependency never stops the run once the issue exists. No ClickUp call (B6).',
+        '6. **Wave 5, post.** Load `refs/labels.md`. Step 0 first: a Duplicate stop posts nothing and ends with STOP `E-DUPLICATE`; the chosen "comment on #<M> instead" posts or edits `related-comment.md` on #<M>, creates no issue and ends with STOP `E-COMMENT-INSTEAD`. Otherwise apply the mode label and the trigger label `issue-watch:trigger`, each only when it exists in `<R>`; `gh issue create --repo <R> --title "[FEATURE] <title>"` or `"[BUG] <title>"` with `--body-file <D>/issue-body.md` and `--type "<name>"` when the wanted issue type is listed in `scout.md` (failure STOP `E-CREATE-FAILED`); rename `<D>` to `.dev/issues/<N>/`; read the issue type back; set the Complexity field with the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`); set the Priority issue field and the Project Priority field with create step 6d of `refs/create.md` (the helper call with `--priority`; a failure is a `not set` line, never a STOP); record each Blocked by and Blocks pair the person chose to record with the dependency POSTs of step 6a (`refs/create.md`); post the pushback comment from `templates/create-review-comment.md` when Wave 2 found a disagreement at standard or deep. Print the issue URL, the directory, the labels not applied, every `not set` line, one `kept without approval: <item>` line for every retained addition and the question outcome, the `related:`, `dependency recorded:` and `related check:` lines. A failed type, field or dependency never stops the run once the issue exists. No ClickUp call (B6).',
     ): (
         "never-worker",
         "/sc:issue is on the never-as-worker list; its type, field, comment and dependency writes run only in the coordinator or person session",


Codegraph context
index_state: fresh
checked_at: 2026-12-22T17:03:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1301
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1301
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): dependents of the two text files: tests/skills/test_issue_protocol.py (pins the Will Not line, the Complexity failure-table row, the mode lines; the Will Not pins were changed to the new line and three new tests were added), tests/commands/test_issue_command.py (Will Not pin changed), tests/skills/test_worker_contract.py (write-verb audit: the SKILL.md step 6 line changed, its classification key was updated in the same edit, same category and reason), tests/skills/test_issue_worker_agents.py (unchanged, passes). The step in refs/create.md is numbered 6d (not 6c): the plan text names 6c but a pinned step 6c (split files) already exists; the SKILL.md text and the new test use 6d. Orchestrator run of tests/skills/test_issue_protocol.py, test_worker_contract.py, tests/commands/test_issue_command.py, test_issue_worker_agents.py and test_issue_prepare.py: 2369 passed; ruff check and format clean. The grep of "src/superclaude" over commands/issue.md, SKILL.md and refs/ printed no line. The diff of test_worker_contract.py against origin/integration holds only classification-key edits (two keys, from Tasks 18 and 19).
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
