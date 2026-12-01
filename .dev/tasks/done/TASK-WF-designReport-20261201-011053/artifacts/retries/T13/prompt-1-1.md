1df5c31fafd1381aca950118eb5fd6704ef847df
Review one task for spec compliance.

Task brief: ## Task 13: Update the claim skill overview for Wave 8

Depends on: Task 12

Edit `src/superclaude/skills/sc-issue-protocol/SKILL.md`: the script table row at line 35 (`scripts/orca_worktree.py` described as claim Wave 0, Wave 5, Wave 7 and Wave 8 (`launch`)), the Wave 6 line at line 90 ("continue with Wave 7 and Wave 8"), and the two long lines that mention Wave 8 and the launch (lines 92 and 136). (M-F5) Also edit the other lines that still say the claim launches an agent, after re-reading the file: the frontmatter description (line 3), the opening overview (line 17), the final-output fields `launch_status` and `launch_warning` (lines 131-132, which become the handoff result), the warning-table row for launch failures (line 162), the Will bullet "launch one agent" (line 187) and the Will Not parenthesis "the launched agent may" (line 191); lines that describe a launch entry of `worktree.json` or the retired manual `launch` path stay. Say that Wave 8 writes the handoff through the `superclaude issue-pipeline` verbs, that `orca_worktree.py` runs Wave 0, Wave 5 and Wave 7 and the coordinator's `pending` and `enforce` steps, and that the launch of the work agent belongs to the coordinator. Keep the file's structure and every other line. (M-F1) This task also edits `tests/skills/test_issue_protocol.py` line 722 (the "launch one agent" assertion on the Will section) and line 1393 (the `launch_status: already_launched` assertion on the skill). (N-1) It also rewrites `test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones` (lines 667-694): the expected key list of the second yaml block, which ends in `launch_status`, `launch_warning` and `enforcement_hook`, becomes the handoff keys that SKILL.md lines 131-132 now carry; the block count of 3 and the other two key lists stay. (F2) It also rewrites the SKILL.md side of `test_st9_launch_result_file_is_documented_for_launched_and_failed` (lines 604-609): the SKILL.md line 136 that holds `launch-result.json` keeps naming it with `launched` and `failed` as the file of the retired manual `launch` path.

Acceptance criteria:
- (N-1) The rewritten `test_st10` key list (lines 667-694) passes at this checkpoint and still asserts three yaml blocks and the level-none fields, without the `launch_*` keys.
- (M-F1) The rewritten tests at lines 722 and 1393 of `tests/skills/test_issue_protocol.py` pass at this task's checkpoint; each keeps asserting its intended behaviour (the Will section states the worktree step and the `implement` continue.md file) and no longer requires the claim-launches wording.
- (F2) The SKILL.md side of the test at lines 604-609 passes at this checkpoint and keeps asserting that `launch-result.json` is documented with `launched` and `failed`, without the obsolete launch wording.
- (M-F6) A grep of SKILL.md and `refs/claim.md` finds no instruction to run `launch` for `worktree` or `full` and no sentence saying the claim launches an agent; both files name the coordinator as the starter of the work agent. The agreement text test belongs to Task 18.
- No line of SKILL.md still says the claim launches an agent for `worktree` or `full`.
- The `--pipeline none` description is unchanged, and `make verify-sync` passes.

AC ids: T13.AC1, T13.AC2, T13.AC3, T13.AC4, T13.AC5, T13.AC6 (in the order of the Acceptance criteria bullets)
Global constraints: ## Constraints

- Owner decisions already applied (source Section 1): no initial agent exists; the claim terminal is closed only by a recorded identity after it is proven stopped, otherwise `cleanup-blocked` is recorded and escalated; `full --submit` moves to the coordinator but stays refused until amendment A5 is approved; the coordinator starts the work agent with `adopt-create`, `pending`, `brief.build` and `worker-start`.
- Out of scope: level `none` behaviour (its brief output stays byte-identical), the watcher under `src/superclaude/cli/issue_watch/` (its prompt and argv are already pinned by `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py`), the adoption-row contract of `src/superclaude/cli/issue_pipeline/approval_record.py`, and removal of the `launch` subcommand of `orca_worktree.py`.
- Edit only under `src/superclaude/`, `tests/` and `docs/designs/`, plus the two living documents that Task 14 names (`docs/user-guide/commands.md` and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`) and (M-F2) the plugin guard mirror `plugins/superclaude/hooks/scripts/launch-level-guard.sh`. Run `make sync-dev` before running tests that read the installed copies. Never add `.claude/` paths to a commit.
- Installed primitives (`refs/`, `SKILL.md`, `commands/`, `WORKER-CONTRACT.md`) never tell an agent to read a `src/superclaude/...` path; they use `~/.claude/...` installed paths or the `superclaude` CLI.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` is a standalone script run with `uv run --no-project python`; package code under `src/superclaude/cli/` cannot import it. The handoff module therefore carries its own copy of the hard-link exclusive create pattern of `publish_no_replace` (`orca_worktree.py:1166-1201`). This corrects Section 3.2.5 of the source, which names `publish_no_replace` for reuse.
- Handoff folder locking reuses `approval_record.init_dir` (creates the folder 0700 and its `lock` file 0600) and `approval_record._Guard` (flock, `lock-held` refusal); new CLI verbs follow the existing style: a positional directory, one JSON result on stdout, `refused:<reason>` with exit 1 for a closed refusal, `lock-held, retry` with exit 75.
- A Run id, a Dispatch id or an approval event is never taken from a file the claim writes: the coordinator reads them from Orca (`worker-list`) and from the watcher store (read-only).
- Still unverified and not assumed by any task: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, whether a claim can read the watcher's `dispatch.json`, and which worktree holds the claim session that step H4 counts (source Section 3.1 puts the claim in the Coordinator worktree, while step H4 counts agents in the issue worktree). Task 14 records all four as open in the claim documentation.
- Deliberate deviations from the source, each repeated in the task that carries it: Task 2 checks an identical `handoff_id` (`already`) before rule L (`blocked`); Task 3 allows the closed keys to be written without a state change, applies `sets` together with the transition, allows `handed-off` to `settled` for an `outcome` of `failed` or `blocked` (a person's decision; the source table has no such row), and refuses `start-reserved` for an `outcome` other than `ready`; Task 4 has `mark(start-reserved)` create the start intent itself, so the coordinator never creates it (source step H7 says it does, and no verb creates an intent alone); Task 1 lets the three worktree fields be null for a `failed` or `blocked` record.
- Coordinator-side checks: steps H2 to H10 are contract text. The plan verifies them by the text test of Task 18 and by the record-side tests of Tasks 2 to 6. The live scenarios of source Section 4 (AC-12, AC-1, AC-7, INV-001, INV-009, INV-010, INV-016, INV-018) need a running Orca and cannot be unit tested without a new decision API that the source does not specify, so Task 12 lists them as observations of the ship gate (OB-H1), where the source also puts them. No task invents such an API.
- Per-task checks: a task that edits an installed primitive, a script or a document ends with `make sync-dev` and `make verify-sync` passing, and a task that edits Python code also keeps `make lint` clean. The plan has no verification-only task; the whole-plan run of the source gates (`uv run pytest`, `make lint`, `make verify-sync`) is named in the acceptance criteria of the last task and is otherwise the executor's.
Start sha: 1df5c31fafd1381aca950118eb5fd6704ef847df
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 48f775779..9352785f0 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: sc:issue-protocol
-description: "Behavioral protocol for /sc:issue: --claim assigns an existing GitHub issue on the origin repo (and its ClickUp task), checks its accuracy, writes a summary and a next-step prompt, then creates an Orca worktree and launches an agent in it at the --pipeline level; --create files a templated GitHub issue with a GitHub issue type, the Complexity issue field and a mode label. Spawns tier-pinned worker agents for every lookup and draft; the orchestrator makes every GitHub and ClickUp write."
+description: "Behavioral protocol for /sc:issue: --claim assigns an existing GitHub issue on the origin repo (and its ClickUp task), checks its accuracy, writes a summary and a next-step prompt, then creates an Orca worktree and writes a handoff for the coordinator, which starts the agent in it at the --pipeline level; --create files a templated GitHub issue with a GitHub issue type, the Complexity issue field and a mode label. Spawns tier-pinned worker agents for every lookup and draft; the orchestrator makes every GitHub and ClickUp write."
 allowed-tools: Read, Glob, Grep, Write, Edit, Bash, Task, Skill, AskUserQuestion
 ---
 
@@ -14,7 +14,7 @@ mcp-servers: [litellm, auggie, codegraph]
 
 Two modes, chosen by the command (`~/.claude/commands/sc/issue.md`), which has already validated the flags:
 
-- **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write a summary cheatsheet and the next-step prompt; post two marked comments; then, unless `--pipeline none` (which creates no worktree, launches no agent and ends after the comments), create or reuse the Orca worktree `issue-<N>`, copy `.dev/issues/<N>/` into it and launch one agent there at the level `--pipeline` names: `worktree` plans and waits for approval, `full` also implements without a commit or a push, `full` with `--submit` also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`. With no `--pipeline` the claim picks `full` or `worktree` from the issue (the rule is in `refs/claim.md`, Wave 5). Nothing ever merges. With `--stage research|spec|plan|implement|debug` (the watcher's prompt carries it, one stage per Project Status; `implement` runs `/sc:implement` on the issue's existing tasklist) the first step of `next-steps.md` is that stage's command and the launch prompt names it; the launched agent's last step is writing `.dev/issues/<N>/result.md` (three lines: `outcome`, `artifacts`, `pull_request`), because only the coordinator writes to an issue, a label or a Project. This skill never runs a step of `next-steps.md` itself (B2).
+- **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write a summary cheatsheet and the next-step prompt; post two marked comments; then, unless `--pipeline none` (which creates no worktree, launches no agent and ends after the comments), create or reuse the Orca worktree `issue-<N>`, copy `.dev/issues/<N>/` into it and write one handoff record (`superclaude issue-pipeline handoff-create`) for the project's primary coordinator, which starts the one work agent there with `worker-start` at the level `--pipeline` names: `worktree` plans and waits for approval, `full` also implements without a commit or a push, `full` with `--submit` also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`. With no `--pipeline` the claim picks `full` or `worktree` from the issue (the rule is in `refs/claim.md`, Wave 5). Nothing ever merges. With `--stage research|spec|plan|implement|debug` (the watcher's prompt carries it, one stage per Project Status; `implement` runs `/sc:implement` on the issue's existing tasklist) the first step of `next-steps.md` is that stage's command and the launch prompt names it; the work agent's last step is writing `.dev/issues/<N>/result.md` (three lines: `outcome`, `artifacts`, `pull_request`), because only the coordinator writes to an issue, a label or a Project. This skill never runs a step of `next-steps.md` itself (B2).
 - **`--create "<description>"`**: turn a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label, and post it. GitHub only: no ClickUp task and no self-assignment (B6).
 
 For issues filed through `/sc:issue --create`, its four templates replace the `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md` instruction of rule 10 in the distributed `CLAUDE.md`; rule 10 itself is unchanged and still governs issues filed without `/sc:issue`.
@@ -32,7 +32,7 @@ For issues filed through `/sc:issue --create`, its four templates replace the `I
 | `refs/tiers.md` | before the first worker spawn of either mode: tier map, pinning rule, `E-TIER-UNAVAILABLE` |
 | `scripts/origin_repo.py` | Wave 0 of both modes: prints `owner/repo` from `origin`; with `--claim` also checks the claim argument against it |
 | `scripts/clickup_claim.py` | claim Wave 3: assigns the matching ClickUp task |
-| `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`), Wave 7 (`worktree`) and Wave 8 (`launch`): the only file that calls `orca` |
+| `scripts/orca_worktree.py` | claim Wave 0 (`preflight`), Wave 5 (`prompt`) and Wave 7 (`worktree`), and the coordinator's `pending` and `enforce` steps; its `launch` subcommand is a retired manual path, not a claim step: the only file that calls `orca` |
 | `templates/scout-report.md` | `scout.md` (both modes) |
 | `templates/accuracy-check-comment.md` | `accuracy-check.md` (claim, posted) |
 | `templates/issue-summary.md` | `issue-summary.md` (claim) |
@@ -87,9 +87,9 @@ Load `refs/claim.md` now. `<N>` is the issue number, `<D>` = `.dev/issues/<N>/`.
 4. **Wave 3, assign.** `gh issue edit <N> --repo <R> --add-assignee @me` (failure STOP `E-ASSIGN-FAILED`, before ClickUp and any comment), then `scripts/clickup_claim.py` with stdout to `<D>/clickup.json`; every ClickUp outcome except an argument error is non-fatal.
 5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings.
 6. **Wave 5, next steps.** Load `refs/chains.md`. Without `--stage`, invoke `Skill sc-recommend` with the goal format of `refs/chains.md` and save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`; with `--stage`, do not invoke it and write `<D>/recommend.md` as the one `Skipped: --stage <stage> ...` line (`refs/claim.md` Wave 5). Write `<D>/next-steps.md` from `templates/next-steps.md`, starting with the `/model` tier line and carrying the `Plan boundary: after step <K>` line (and, with `--stage`, the `Stage:` and `Level:` lines and the stage command as step 1, `refs/claim.md` Wave 5). This wave also sets the level `<L>`: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` picks from the issue. Unless `--pipeline none`, render `<D>/launch-prompt.md` with `orca_worktree.py prompt` (passing `--stage <stage>` when given; the script keeps the existing prompt only while a launch entry's worktree still exists).
-7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment.md`). Then continue with Wave 7 and Wave 8, except for `--pipeline none`, which ends the claim here (print the final output and the return contract). A STOP in Waves 0 to 6 means no Orca call after the Wave 0 check. This skill never runs a step of `next-steps.md` (B2).
+7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment.md`). Then continue with Wave 7 (worktree) and Wave 8 (handoff), except for `--pipeline none`, which ends the claim here (print the final output and the return contract). A STOP in Waves 0 to 6 means no Orca call after the Wave 0 check. This skill never runs a step of `next-steps.md` (B2).
 8. **Wave 7, worktree.** Not for `--pipeline none`. `orca_worktree.py worktree --repo <R> --number <N> --base origin/<B> --source <D>` creates or reuses the worktree and copies `<D>` into it. Every failure is a warning: the claim `status` stays `success`.
-9. **Wave 8, launch.** Only when `--pipeline` is not `none` and Wave 7 `status` is `created` or `reused`: `orca_worktree.py launch --number <N> --source <D> --level <L> [--submit]` first checks that the launch-level guard would be effective (the IR-4 preflight; read only) and refuses the launch with `W-ENFORCEMENT-ABSENT` when the guard is missing or not effective (no agent starts and no launch record is written); otherwise it starts one agent in the worktree at the chosen level, behind the ccsession shim, and records the level for the enforcement hook, installs the L2 pre-push hook in the clone's shared hooks directory (`install_l2`) and adds the warning `W-L2-ABSENT` when that hook is not in effect (the launch still goes ahead: the IR-7 refusal arrives switched off in the separate last #441 commit, `IR7_REFUSE = False`, so this stays a warning). The agent, not this skill, runs the steps. Ship gate: open. OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the watcher's constant `GOVERNED_LEVELS_ALLOWED` is `True` (one boolean for all levels), so a governed claim (`--pipeline worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure; a prompt whose first line is `/sc:implement` or `/task` approves the Skill call, whoever sends it, because the guard never reads who sent the turn, and a commit or a push is never unlocked; the three seen in run FS are in `sc-issue-launch-level-hook.md`, section 19.8, with the evidence). Every failure, a refusal included, is a warning. Then print the final output of `refs/claim.md` (worktree line, tracking note, launch result with its release instruction and L1/L2 layer status lines, every warning with its remedy line), the return contract, and STOP. `<L>` is the same level as in Wave 5.
+9. **Wave 8, handoff.** Only when `--pipeline` is not `none`: `superclaude issue-pipeline handoff-create <D> --issue <N> ...` writes one durable handoff record of the worktree (the Wave 7 facts and the three input files; `refs/claim.md` Wave 8 has the flags) and the claim ends its turn. When Wave 7 `status` is `failed` the handoff is written with `outcome: failed` and no agent is ever started for it. The claim runs no `launch`, no Orca agent start and no `pending`: `orca_worktree.py` runs Wave 0, Wave 5 and Wave 7, and the launch of the work agent belongs to the coordinator, which reads the record with `handoff-show`, runs `adopt-create`, `pending` and `enforce`, and starts the only agent with `worker-start`. The handoff result is `written`, `already` or `blocked`. The agent, not this skill, runs the steps. Ship gate: open. OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the watcher's constant `GOVERNED_LEVELS_ALLOWED` is `True` (one boolean for all levels), so a governed claim (`--pipeline worktree` or `full`) may be used on a real issue. Still NOT observed: the `worker-start` path of a governed level (the coordinator start of the handoff) and the handoff observations listed in `refs/claim.md` Wave 8; OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits, and the guard can over-block (a finding, not a failure; a prompt whose first line is `/sc:implement` or `/task` approves the Skill call, whoever sends it, because the guard never reads who sent the turn, and a commit or a push is never unlocked; the three seen in run FS are in `sc-issue-launch-level-hook.md`, section 19.8, with the evidence). Every failure, a refusal included, is a warning. Then print the final output of `refs/claim.md` (worktree line, tracking note, handoff result, every warning with its remedy line), the return contract, and STOP. `<L>` is the same level as in Wave 5.
 
 ## Create mode
 
@@ -128,14 +128,14 @@ worktree_path: <absolute path or null>
 worktree_branch: <branch or null>
 worktree_match_key: marker | record | basename | branch | null
 worktree_warning: <W- code or null>
-launch_status: launched | already_launched | failed | not_requested
-launch_warning: <W- code or null>
-enforcement_hook: installed | missing | null
+handoff_status: written | already | blocked | not_requested
+handoff_state: <state of the handoff record or null>
+handoff_warning: <W- code or null>
 ```
 
-For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch`, `worktree_match_key` and `worktree_warning` are `null`. `launch_status` is `not_requested` for `--pipeline none` and when `worktree_status` is `failed`. `worktree_match_key` is `null` for a newly created worktree. `enforcement_hook` reports the IR-4 preflight of the launch: `installed` means it passed (also when the launch then failed), `missing` means it failed and the launch was refused (`launch_status` `failed`, `launch_warning` `W-ENFORCEMENT-ABSENT`, no agent started), and `null` means no preflight ran (no agent requested, `already_launched`, or a launch that failed before the preflight). `launch_warning` is the first launch code: a `launched` claim without an L2 pre-push layer carries `W-LAUNCH-NOT-CCSESSION` there when that also applies, else `W-L2-ABSENT`. The claim `status` stays `success` through any worktree or launch warning. `<D>/launch-result.json` holds the full launch JSON of a `launched` or `failed` launch (never of `already_launched`); the agent's printed text is not the machine record. For `launch_status: already_launched` with `--stage implement` the claim launches nothing and writes `continue: implement` to `<worktree>/.dev/issues/<N>/continue.md` (the worktree copy, never the claim checkout; `refs/claim.md` Wave 8).
+For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch`, `worktree_match_key` and `worktree_warning` are `null`. `handoff_status` is `not_requested` for `--pipeline none` (and `handoff_state` and `handoff_warning` are `null`). `worktree_match_key` is `null` for a newly created worktree. When `worktree_status` is `failed` the handoff is still written with `outcome: failed`: `handoff_status` is then `written` and the coordinator starts no agent for it. `handoff_status` is the `status` of `handoff-create` (`written`, `already` for an identical handoff left unchanged, `blocked` when an earlier handoff of the issue is still open) and `handoff_state` is its `state`. `handoff_warning` is the first warning stored in the handoff, such as `W-FIRST-TAB-LEFT`, else `null`. The claim `status` stays `success` through any worktree or handoff warning. `<D>/launch-result.json` is the legacy file of the retired manual `launch` path of `orca_worktree.py`: it holds the full JSON of a `launched` or `failed` manual launch, and the claim neither runs that path nor writes the file. For `handoff_status: already` or `blocked` with `--stage implement` the claim writes no new handoff and writes `continue: implement` to `<worktree>/.dev/issues/<N>/continue.md` (the worktree copy, never the claim checkout; `refs/claim.md` Wave 8).
 
-`pipeline_level` holds the level used in this run: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` (Wave 5) picked. An `already_launched` result keeps the level its running agent was launched with: read it from the `launch` entry of `.dev/issues/<N>/worktree.json` or, when that file has none (a re-claim from inside the worktree), from the mirror file the helper's detail names, because the helper's `already_launched` output carries no level (both hold `{level, submit, at}`).
+`pipeline_level` holds the level used in this run: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` (Wave 5) picked. A `handoff_status` of `already` or `blocked` keeps the level of the stored handoff: read it with `superclaude issue-pipeline handoff-show <D> --issue <N>`, because the stored level wins over the level picked in Wave 5.
 
 Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
 
@@ -159,7 +159,7 @@ On a STOP, also print the STOP code and its message.
 | `gh auth status` fails | STOP `E-GH-AUTH` |
 | `orca_worktree.py preflight` prints `ok: false` (Orca not installed, not running or not reachable) | STOP `E-ORCA-REQUIRED` with the script's `detail`, before any GitHub or ClickUp write |
 | Worktree step fails or needs attention (`W-ORCA-LIST-FAILED`, `W-ORIGIN-BASE-MISSING`, `W-ORIGIN-BASE-STALE`, `W-WORKTREE-CREATE-FAILED`, `W-WORKTREE-AMBIGUOUS`, `W-WORKTREE-STALE`, `W-WORKTREE-COPY-FAILED`, `W-FIRST-TAB-LEFT`) | Warning only: the claim `status` stays `success`; print the code with its remedy line from `refs/claim.md` (`W-FIRST-TAB-LEFT`: close the plain tab in Orca by hand) |
-| Launch step fails or needs attention (`W-LAUNCH-FAILED`, `W-LAUNCH-NOT-CCSESSION`, `W-ENFORCEMENT-ABSENT`, `W-L2-ABSENT`) | Warning only: the claim `status` stays `success`; print the code with its remedy line from `refs/claim.md`; no launch is attempted for a failed worktree or for `--pipeline none`. `W-ENFORCEMENT-ABSENT` means the launch was refused and no agent was started; `W-L2-ABSENT` means the agent was started with no L2 pre-push layer, so only the L1 guard enforces the limits |
+| Handoff step is `blocked`, fails, or carries a warning (`W-FIRST-TAB-LEFT`; the codes `W-LAUNCH-FAILED`, `W-LAUNCH-NOT-CCSESSION`, `W-ENFORCEMENT-ABSENT` and `W-L2-ABSENT` belong to the retired manual `launch` path) | Warning only: the claim `status` stays `success`; print the handoff result (`written`, `already` or `blocked`) and each warning with its remedy line from `refs/claim.md`; the claim starts no agent, and a failed worktree or `--pipeline none` never gets one. `blocked` means an earlier handoff of the issue is still open and nothing was written |
 | Issue closed | STOP, message "Issue #N is closed; not claimed.", no writes |
 | Assigned to someone else | STOP, message names the assignee, no writes |
 | Number or URL is a pull request | STOP `E-NOT-AN-ISSUE` |
@@ -184,11 +184,11 @@ On a STOP, also print the STOP code and its message.
 - Spawn the T3 worker before any lookup of its own, and pin every worker by `subagent_type`.
 - Write every artifact under `.dev/issues/` from its template.
 - Post directly, and edit an earlier marked comment instead of posting a duplicate.
-- After the comments, and unless `--pipeline none`, create or reuse the Orca worktree `issue-<N>` and launch one agent in it at the chosen level through `scripts/orca_worktree.py`; `--pipeline none` stops after the comments with no worktree.
+- After the comments, and unless `--pipeline none`, create or reuse the Orca worktree `issue-<N>` through `scripts/orca_worktree.py` and write one handoff for the coordinator through the `superclaude issue-pipeline` verbs; the coordinator, not the claim, starts the work agent at the chosen level; `--pipeline none` stops after the comments with no worktree.
 
 ## Will Not
 
-- Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself, or any step of `next-steps.md` (the launched agent may, at the level the user chose).
+- Run `/sc:implement`, `/task`, a commit, a push or `/sc:pr-submit` itself, or any step of `next-steps.md` (the work agent the coordinator starts may, at the level the user chose).
 - Merge anything.
 - Pass an Orca link flag, or call `orca` anywhere but `scripts/orca_worktree.py`.
 - Create a label, an issue type, an issue field, a ClickUp task or a GitHub repository setting.
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 5df0e5b29..71122967e 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -691,9 +691,9 @@ def test_st10_claim_return_contract_has_the_ten_fields_and_keeps_the_old_ones():
         "worktree_branch",
         "worktree_match_key",
         "worktree_warning",
-        "launch_status",
-        "launch_warning",
-        "enforcement_hook",
+        "handoff_status",
+        "handoff_state",
+        "handoff_warning",
     ]
     assert _yaml_keys(blocks[2]) == [
         "issue_type",
@@ -722,7 +722,10 @@ def test_skill_will_and_will_not_match_the_command_file():
     assert "Merge anything." in will_not and "Pass an Orca link flag" in will_not
     assert "Run any next-step command" not in skill
     assert "Stop a claim after writing `next-steps.md`" not in skill
-    assert "launch one agent" in skill.split("## Will Not", 1)[0].split("## Will", 1)[1]
+    will = skill.split("## Will Not", 1)[0].split("## Will", 1)[1]
+    assert "write one handoff for the coordinator" in will
+    assert "the coordinator, not the claim, starts the work agent" in will
+    assert "launch one agent" not in skill
 
 
 # --- templates ------------------------------------------------------------------
@@ -1394,7 +1397,7 @@ def test_an_open_handoff_writes_continue_md_into_the_worktree_not_the_claim_chec
 
 def test_the_skill_documents_the_implement_already_launched_file():
     skill = _text(SKILL)
-    assert "`launch_status: already_launched` with `--stage implement`" in skill
+    assert "`handoff_status: already` or `blocked` with `--stage implement`" in skill
     assert "`<worktree>/.dev/issues/<N>/continue.md`" in skill
 
 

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
