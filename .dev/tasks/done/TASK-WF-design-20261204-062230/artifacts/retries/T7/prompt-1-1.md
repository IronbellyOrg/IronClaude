83de9e85e3dca639e1ea8e33b4a2d8382848297f
Review one task for spec compliance.

Task brief: ## Task 7: Add the `--prepare` flags, STOP rules, boundaries, outputs and examples to `commands/issue.md`

Edit `src/superclaude/commands/issue.md` (source section 3.1 and decisions 1, 5, 6, 7). Change `version` from "1.1.0" to "1.2.0". Extend `argument-hint` and the Usage block with `[--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]` for both modes (keep the existing `--pipeline worktree|full|none` and `--submit` text, which `tests/commands/test_issue_command.py::test_frontmatter_fields` requires). Add three rows to the Options table (`--prepare`, `--prepare-status`, `--prepare-level`; mode both; defaults off, off, not requested; meaning text as in source section 3.1, which says `--prepare-level` is the Project Pipeline field value and is not `--pipeline`). Add the five STOP rules to the STOP list after the existing ones and before `## Activation`: `E-PREPARE-NEEDS-FLAG`, the usage rule for a bad or missing `--prepare-status` or `--prepare-level` value, `E-PREPARE-STATUS-NOT-SETTABLE`, `E-PREPARE-READY-NEEDS-LEVEL`, `E-PREPARE-PIPELINE-CLASH`, each with the message of the table in source section 3.1. State in the claim description that `--claim --prepare` with no `--pipeline` runs at level `none`. Add the three examples of source section 3.1. In Boundaries add the Will sentence and the Will Not sentence of source section 3.1 and keep every existing Will Not line, including `Write any issue field other than Complexity.`. Add `prepare.json` to the Outputs table for both modes. Do not write the text `src/superclaude/` anywhere in the file.

Acceptance criteria:
T7.AC1: The frontmatter `version` is `"1.2.0"` and `argument-hint` names `--prepare`, `--prepare-status` and `--prepare-level` and still names `--pipeline worktree|full|none`.
T7.AC2: The Options table has rows for `--prepare`, `--prepare-status` and `--prepare-level` and the `--pipeline` row text is unchanged.
T7.AC3: The STOP list contains the five new codes after `E-SUBMIT-NEEDS-FULL` and the `--stage` rules and before `## Activation`, each with the message of source section 3.1.
T7.AC4: The Will Not list still contains `Write any issue field other than Complexity.` and now names `Approved`, a grant row, adding an issue to a Project, and setting Status or Pipeline on an approved issue.
T7.AC5: `grep -c "src/superclaude/" src/superclaude/commands/issue.md` prints 0.
Global constraints: - Scope is the design in `./source.md` (sections 1 to 10). Edit only under `src/superclaude/`, `tests/` and `docs/`. Nothing under `src/superclaude/cli/`, `src/superclaude/hooks/` or `src/superclaude/core/WORKER-CONTRACT.md` changes; the watcher stays read-only and `complete.py` keeps its role (source section 1, section 7).
- Owner decisions already settled (source section 9.3 and 9.4): a missing Project item is reported, never added, so the helper stays at four writes; `--prepare-level full-submit` stays allowed.
- The helper never writes the `Approved` field, never records a grant row or any approval, never creates a label, a Project item, a Project field or a field option, and never prints an issue title, body or comment.
- The live trial of source section 9.1 is not part of this plan: it needs the owner's separate go. Task 16 only writes its procedure into the design doc.
- The helper file must contain no literal text `gh api` or `gh pr` (use argument lists such as `["gh", "api", ...]`), because `tests/skills/test_worker_contract.py` scans every file under the skills folder for those verbs.
- `src/superclaude/commands/issue.md` must not contain the text `src/superclaude/` (pinned by `tests/skills/test_issue_protocol.py::test_st11_no_source_tree_path_in_the_command_file`). The existing Will Not line `Write any issue field other than Complexity.` stays word for word in both `issue.md` and `SKILL.md`.
- Use `uv run` for every Python and pytest command. After the text edits run `make sync-dev` and `make verify-sync`; never stage anything under the synced copies or under `.dev/issues/`.
Start sha: 83de9e85e3dca639e1ea8e33b4a2d8382848297f
Diff against the start snapshot: --- a/src/superclaude/commands/issue.md
+++ b/src/superclaude/commands/issue.md
@@ -1,19 +1,19 @@
 ---
 name: issue
-version: "1.1.0"
+version: "1.2.0"
 description: "Claim a GitHub issue on the origin repo (assign it, check its accuracy, write a summary and a next-step prompt, then create an Orca worktree and hand it to the coordinator, which starts an agent in it) or create a templated issue with a GitHub issue type, the Complexity issue field and a mode label"
 category: workflow
 complexity: advanced
 mcp-servers: [litellm, auggie, codegraph]
 personas: [analyzer]
-argument-hint: "--claim <number|url> [--pipeline worktree|full|none] [--submit] [--stage research|spec|plan|implement|debug] | --create \"<description>\" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>]"
+argument-hint: "--claim <number|url> [--pipeline worktree|full|none] [--submit] [--stage research|spec|plan|implement|debug] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]] | --create \"<description>\" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]"
 ---
 
 # /sc:issue: GitHub Issue Claim and Create
 
 Two modes on the repository that `origin` points at:
 
-- `--claim` takes an existing issue: assigns it to you on GitHub and, when one exists, on its ClickUp task; checks whether the issue text is still accurate against today's code and the pull requests merged since it was opened; writes a summary and a next-step prompt under `.dev/issues/<N>/`; posts two marked comments; then, unless `--pipeline none`, creates (or reuses) the Orca worktree `issue-<N>` and writes one handoff record for the project's primary coordinator, which starts the one Claude Code agent in that worktree at the `--pipeline` level (the claim itself starts no agent). Orca must be running (STOP `E-ORCA-REQUIRED` otherwise, before anything is assigned or posted). The claim first reads the issue's GitHub "blocked by" links and stops with `E-BLOCKED`, naming each open blocker, while any is open (before anything is assigned or posted); a list that cannot be read does not stop the claim, and its final output says the check could not run. The levels: `worktree` stops at a plan until a prompt whose first line is `/sc:implement` or `/task` approves the Skill call (whoever sends it; a commit or a push is never unlocked). `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value. `none` stops after the comments: it creates no worktree and launches no agent. Level `full` with `--submit` is started by the coordinator like the other governed levels (contract amendment A5, approved on 2026-12-03, issue 771). With no `--pipeline` the claim picks `worktree` or `full` from the issue (the rule is in the skill, `refs/claim.md`). Nothing ever merges. When the launch-level guard is missing or not effective the coordinator's `enforce` step refuses the start with `W-ENFORCEMENT-ABSENT` (no agent starts); the coordinator installs the L2 pre-push hook in the clone's shared hooks directory, and when that hook is not in effect it warns with `W-L2-ABSENT` and the start continues (the IR-7 refusal arrives switched off in the separate last #441 commit, `IR7_REFUSE = False`). The ship gate is open: OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and a governed claim (`worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure). The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8.
+- `--claim` takes an existing issue: assigns it to you on GitHub and, when one exists, on its ClickUp task; checks whether the issue text is still accurate against today's code and the pull requests merged since it was opened; writes a summary and a next-step prompt under `.dev/issues/<N>/`; posts two marked comments; then, unless `--pipeline none`, creates (or reuses) the Orca worktree `issue-<N>` and writes one handoff record for the project's primary coordinator, which starts the one Claude Code agent in that worktree at the `--pipeline` level (the claim itself starts no agent). Orca must be running (STOP `E-ORCA-REQUIRED` otherwise, before anything is assigned or posted). The claim first reads the issue's GitHub "blocked by" links and stops with `E-BLOCKED`, naming each open blocker, while any is open (before anything is assigned or posted); a list that cannot be read does not stop the claim, and its final output says the check could not run. The levels: `worktree` stops at a plan until a prompt whose first line is `/sc:implement` or `/task` approves the Skill call (whoever sends it; a commit or a push is never unlocked). `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value. `none` stops after the comments: it creates no worktree and launches no agent. Level `full` with `--submit` is started by the coordinator like the other governed levels (contract amendment A5, approved on 2026-12-03, issue 771). With no `--pipeline` the claim picks `worktree` or `full` from the issue (the rule is in the skill, `refs/claim.md`). Nothing ever merges. When the launch-level guard is missing or not effective the coordinator's `enforce` step refuses the start with `W-ENFORCEMENT-ABSENT` (no agent starts); the coordinator installs the L2 pre-push hook in the clone's shared hooks directory, and when that hook is not in effect it warns with `W-L2-ABSENT` and the start continues (the IR-7 refusal arrives switched off in the separate last #441 commit, `IR7_REFUSE = False`). The ship gate is open: OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and a governed claim (`worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure). The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8. With `--prepare` and no `--pipeline` the claim runs at level `none`: a manual start at `worktree` or `full` would write a handoff the coordinator never adopts, and that open handoff would block the watcher's later claim of the issue.
 - `--create` turns a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label. Before it posts, it checks the repository's existing issues (several searches, the bodies of the candidates read) and sorts each into Duplicate, Overlap, Related, Blocked by or Blocks; it never posts a Duplicate. GitHub only: no ClickUp task.
 
 Both modes post directly to GitHub; nothing is shown for approval first. The one exception is `--create`: it stops for exactly one question only when the draft contradicts your own description, instruction or flag, when an existing issue is a Duplicate of the new one, or when one overlaps it (an Overlap), and never for added material.
@@ -27,8 +27,8 @@
 ## Usage
 
 ```text
-/sc:issue --claim <number|url> [--pipeline worktree|full|none] [--submit]
-/sc:issue --create "<description>" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>]
+/sc:issue --claim <number|url> [--pipeline worktree|full|none] [--submit] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]
+/sc:issue --create "<description>" [--depth quick|standard|deep] [--mode feature|bug] [--type <type>] [--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]
 ```
 
 ## Options
@@ -43,6 +43,9 @@
 | `--pipeline` | claim | `full` or `worktree`, picked from the issue | `worktree`, `full`, `none` | How far the coordinator-started agent goes. Omitted means the level is picked from the issue: a bug or a simple or medium feature of 16 hours or less gets `full`; a complex feature, a feature over 16 hours or an issue that cannot be classified gets `worktree` (the rule is in the skill, `refs/claim.md`). `worktree` and `full` create the worktree and write a handoff, and the coordinator starts the agent in it; `none` creates no worktree and launches no agent |
 | `--submit` | claim | off | no value | Only with `--pipeline full` (an explicit `--pipeline full` is still required): the agent also commits, pushes a feature branch to `origin` and runs `/sc:pr-submit --monitor 3`. Never merges |
 | `--stage` | claim | none (the recommended chain) | `research`, `spec`, `plan`, `implement`, `debug` | The Project Status the issue is in; the issue watcher sends it. Step 1 of the next steps becomes that stage's command, and the claim skips `/sc:recommend` (`recommend.md` says so; without `--stage` the claim still runs it) (`/sc:research`, `/sc:design` or `/sc:brainstorm`, `/sc:workflow`, `/sc:implement` on the issue's existing tasklist, `/sc:troubleshoot`; `--fix` only with `--pipeline full`). Valid with every `--pipeline` value; the work agent's last step is writing `.dev/issues/<N>/result.md` |
+| `--prepare` | both | off | no value | The person's yes to the four setup writes for this issue: assign it, apply the watcher's trigger label, set the Project Status, set the Project Pipeline. It never sets `Approved` and records no grant row or approval. With `--claim` and no `--pipeline` the claim runs at level `none` |
+| `--prepare-status` | both | not requested | `backlog`, `research`, `spec`, `plan`, `debug`, `ready` | The Project Status to set; only with `--prepare`. It is set only when the current Status is empty or Backlog. `implement`, `in-progress`, `in-review` and `done` are not settable |
+| `--prepare-level` | both | not requested | `none`, `worktree`, `full`, `full-submit` | The value of the Project's `Pipeline` field that the watcher reads later (`full-submit` is the option Full Submit); only with `--prepare`. It is not `--pipeline` |
 
 There is no repository option (the repo is always `origin`), no dry-run option and no preview option.
 
@@ -60,6 +63,11 @@
 - `--submit` with a value, without `--pipeline full`, or with no `--pipeline`: STOP `E-SUBMIT-NEEDS-FULL` ("--submit needs --pipeline full").
 - `--stage` together with `--create`: STOP `E-CLAIM-ONLY-FLAG` ("--stage applies to --claim only").
 - A `--stage` value that is not `research`, `spec`, `plan`, `implement` or `debug`, or `--stage` with no value: STOP and list those five values.
+- `--prepare-status` or `--prepare-level` without `--prepare`, or `--prepare` with a value: STOP `E-PREPARE-NEEDS-FLAG` ("--prepare-status and --prepare-level need --prepare").
+- A `--prepare-status` or `--prepare-level` value outside its list, or either flag with no value: STOP and list the allowed values from the Options table.
+- `--prepare-status implement`, `in-progress`, `in-review` or `done`: STOP `E-PREPARE-STATUS-NOT-SETTABLE` ("setup sets only Backlog, Research, Spec, Plan, Debug or Ready; the watcher and the coordinator move the others").
+- `--prepare-status ready` with `--prepare-level none`: STOP `E-PREPARE-READY-NEEDS-LEVEL` ("a Ready issue with no Pipeline never starts").
+- `--claim --prepare` with an explicit `--pipeline worktree` or `--pipeline full` (so also with `--submit`): STOP `E-PREPARE-PIPELINE-CLASH` ("--prepare leaves the start to the watcher; a manual launch would block its claim (handoff-open)"). `--pipeline none` is accepted.
 
 ## Examples
 
@@ -73,6 +81,9 @@
 /sc:issue --claim 302 --pipeline worktree --stage plan
 /sc:issue --create "The sync check misses deleted skill files" --mode bug --type cli --depth standard
 /sc:issue --create @notes/new-command.md --depth deep
+/sc:issue --create "<description>" --mode feature --type cli --prepare --prepare-status research --prepare-level worktree
+/sc:issue --claim 773 --prepare --prepare-status research --prepare-level full
+/sc:issue --claim 773 --prepare
 ```
 
 ## Outputs
@@ -81,8 +92,8 @@
 
 | Mode | Directory | Files |
 |---|---|---|
-| claim | `.dev/issues/<N>/` | `scout.md`, `clickup.json`, `accuracy-check.md` (posted), `issue-summary.md` (effort in hours), `analysis/analyze-<scope>.md` (only when the issue is out of date), `recommend.md`, `next-steps.md`, `launch-prompt.md` (the work agent's instructions; not written for `--pipeline none`), `claim-comment.md` (posted), `handoff/<id>.json` (the handoff record the coordinator reads; never copied into the worktree; not written for `--pipeline none`), `worktree.json` (the worktree path and the launch record of the retired manual `launch` path; never copied into the worktree; not written for `--pipeline none`), `launch-result.json` (the legacy file of the retired manual `launch` path, holding its launched or failed JSON; the claim no longer writes it; never copied into the worktree; not written for `--pipeline none`) |
-| create | `.dev/issues/draft-<YYYYMMDD-HHMMSS>-<slug>/`, renamed to `.dev/issues/<N>/` once the issue exists | `description.md`, `scout.md`, `related-issues.md` (one ruling per judged candidate), `related-comment.md` (posted or edited on an existing issue only when you chose to comment there), `flags.md`, `issue-body.md` (posted), `draft-notes.md` (added material and assumptions are kept there, in the body, and printed in the final output), and `create-review.md` (posted only when a standard or deep check disagrees with your flags) |
+| claim | `.dev/issues/<N>/` | `scout.md`, `clickup.json`, `accuracy-check.md` (posted), `issue-summary.md` (effort in hours), `analysis/analyze-<scope>.md` (only when the issue is out of date), `recommend.md`, `next-steps.md`, `launch-prompt.md` (the work agent's instructions; not written for `--pipeline none`), `claim-comment.md` (posted), `handoff/<id>.json` (the handoff record the coordinator reads; never copied into the worktree; not written for `--pipeline none`), `worktree.json` (the worktree path and the launch record of the retired manual `launch` path; never copied into the worktree; not written for `--pipeline none`), `launch-result.json` (the legacy file of the retired manual `launch` path, holding its launched or failed JSON; the claim no longer writes it; never copied into the worktree; not written for `--pipeline none`), `prepare.json` (the setup helper's result; written only with `--prepare`) |
+| create | `.dev/issues/draft-<YYYYMMDD-HHMMSS>-<slug>/`, renamed to `.dev/issues/<N>/` once the issue exists | `description.md`, `scout.md`, `related-issues.md` (one ruling per judged candidate), `related-comment.md` (posted or edited on an existing issue only when you chose to comment there), `flags.md`, `issue-body.md` (posted), `draft-notes.md` (added material and assumptions are kept there, in the body, and printed in the final output), `create-review.md` (posted only when a standard or deep check disagrees with your flags), and `prepare.json` (the setup helper's result; written only with `--prepare`) |
 
 After a claim, the agent the coordinator starts works from `.dev/issues/<N>/launch-prompt.md` and `next-steps.md` in the worktree, in order, after the `/model` line `next-steps.md` starts with. With `--pipeline none` no worktree is created and no agent is launched: open `.dev/issues/<N>/next-steps.md` in this checkout and run its commands in your own session.
 
@@ -97,11 +108,13 @@
 - On claim: assign the issue, assign the ClickUp task when `CLICKUP_API_TOKEN` and `CLICKUP_WORKSPACE_ID` are set, post or update the accuracy-check and claim comments and, unless `--pipeline none`, create or reuse the Orca worktree `issue-<N>` and write one handoff for the coordinator, which starts the one agent in it at the chosen level (`--pipeline none` stops after the comments, with no worktree). Nothing is ever merged.
 - On create: set the issue type and the Complexity field, apply only the mode label that already exists in the repo, and list everything it could not set.
 - On create: check the existing issues first, record Blocked by and Blocks relationships through GitHub's issue dependency endpoint (a refused write is listed and never stops the run), and comment on an existing issue only when you choose that.
+- With `--prepare`: assign the issue, apply the watcher's trigger label when the repository already has it, set Status and Pipeline on the issue's existing live Project item, read each back, and list everything it could not set.
 
 **Will Not:**
 - Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself (the coordinator-started agent may, at the level the user chose).
 - Create labels, issue types, issue fields, ClickUp tasks, or interact with any repository other than `origin`.
 - Write any issue field other than Complexity.
+- With `--prepare`: write the `Approved` field, record a grant row or any approval; add an issue to a Project; create a Project field or option; move a Status that is neither empty nor Backlog; set Status or Pipeline on an approved issue.
 - Stage or commit `.dev/issues/`.
 - Pass an Orca link flag.
 - Merge anything.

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
