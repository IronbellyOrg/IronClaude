6662a486687ea1b6d2eadb58c8c23ec3a6721877
Review one task for spec compliance.

Task brief: ## Task 12: Rewrite Wave 8 of the claim to write the handoff

Depends on: Task 5, Task 10

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md`. Replace the Wave 8 section (starting at line 122, "Wave 8: launch") for `--pipeline worktree`, `full` and `full --submit` with a handoff step: run `superclaude issue-pipeline handoff-create <D> --issue <N> ...` with the facts of the Wave 7 JSON (`path`, branch, `match_key` when Wave 7 returned one, and (M-F4) the `worktree` status as `--worktree-status`, the first tab as `--first-tab` and each warning such as `W-FIRST-TAB-LEFT` as `--warning`) and the three input files, then end the turn; when Wave 7 failed, write the handoff with `outcome: failed` and its closed reason (the path, branch and match key are then omitted), never start an agent, and keep the claim `status` as `success` as today. State that the claim runs no `launch`, no `orca agent launch` and no `pending`. Say that `--claim-terminal` and `--claim-session` are passed only when the claim obtained its own handle from a source Orca names for that very terminal, never from a filter over a terminal list (the claim and the coordinator share one worktree, so a filter could select the coordinator's own terminal), and are otherwise omitted so the closure is recorded as `blocked` with reason `claim-handle-unknown`. Say that a re-run of a claim that died after Wave 7 reuses the worktree through the existing reuse lookup and writes the handoff when none is open. Keep the rule that `--pipeline none` ends after the comments (line 99), (F3) keep the `--pipeline none` Final output line (line 155) holding "No worktree created and no agent launched", which `test_pipeline_none_final_output_has_no_worktree_line_and_names_this_checkout` (`tests/skills/test_issue_protocol.py` line 645) guards, the re-armed Implement rule (line 139: write `continue.md` into the worktree copy when a handoff for the issue is open, create no new handoff), the `launch` subcommand documented as a retired manual path, and a new paragraph after the "Coordinator handoff for `--pipeline none`:" paragraph (line 101) that says the coordinator now acts on `worktree` and `full` too; (AUDIT) the line 101 paragraph itself stays byte-identical to its copies in SKILL.md (line 140) and `issue.md` (line 89), which `test_the_coordinator_handoff_is_the_same_paragraph_in_all_three_files` and `test_the_coordinator_handoff_paragraph_states` (`tests/skills/test_issue_protocol.py` lines 1136-1158) pin. (AUDIT) The heading `## Wave 8` stays, because lines 456, 569 and 888 split on it, and the Wave 8 needles of `test_st9_prompt_is_written_before_wave_7_and_wave_8_skips_none` (lines 571-573 and 575, beside the already listed 574) are rewritten to the handoff wording or kept. Extend the ship-gate paragraph (line 143): the `worker-start` path of a governed level is not yet observed, and the observations that stay open next to the OB-H1 items are, by their source ids: AC-12 (the argv shows `worker-start` and the `worker-list` row has a Dispatch id), AC-1 (at most one governed start, live count reported), AC-7 (a failed or blocked handoff starts nothing), AC-10 and the two-coordinator race (one start only), AC-11 (a second attempt writes a new file), a foreign agent in the worktree blocks the start (INV-001, INV-002), a stale session file does not raise the count (INV-009), three disagreeing sources reconcile in the order of authority (INV-010), a settled row in an unbound Run is seen (INV-016) and the Run id is read back from Orca (INV-018). Update the final output block and the warning tables to show the handoff result (`written`, `already`, `blocked`) instead of the launch result. Installed text must name the CLI and the installed script, not `src/superclaude/` paths. (M-F1) This task also edits `tests/skills/test_issue_protocol.py`: the Wave 8 launch-command assertion (line 574), the `launched`/`already_launched` and `W-LAUNCH-FAILED`/`W-LAUNCH-NOT-CCSESSION`/`W-ENFORCEMENT-ABSENT`/`W-L2-ABSENT` final-output assertions (lines 585-601), the `already_launched` line assertions (line 926) and the `already_launched` Wave 8 continue.md test (lines 1362-1393, its Wave 8 needles), each rewritten to assert the coordinator-owned wording. (N-1) It also rewrites three more tests of that file that pin the old claim wording: `test_st9_final_output_prints_the_hand_command_the_remedy_line_promises` (lines 612-621: the Wave 8 needle "the hand command is printed" and the Final output "Every warning" needles `hand_command`, `W-LAUNCH-FAILED` and "not governed by the enforcement hook" become the handoff warnings wording of the new Final output); `test_default_level_is_full_and_only_worktree_waits_for_a_person` (line 888, the Wave 8 needle "`<L>` is the same level as in Wave 5.", and lines 891-895, the claim.md line holding "- `launched`:" split on "For `worktree`:" and "For `full`:" around "run the printed implement command"); and `test_default_level_rule_is_bug_full_complex_feature_worktree` (lines 924-925, the "- `launched`:" line that must hold "Print the `Level:` line of Wave 5 with this result.", and lines 927-928 on the `already_launched` line already listed at 926, and (F4) lines 929-930, the needle "print no `Level:` line" on the `claim.md` line 154 "Failed worktree or failed launch" line that this task rewrites). The "- `launched`:" lines and the Wave 8 level sentence become the handoff-result lines of the new claim.md (`written`, `already`, `blocked`), and the rewritten needles read those lines. (F2) This task also rewrites the `claim.md` side of `test_st9_launch_result_file_is_documented_for_launched_and_failed` (`tests/skills/test_issue_protocol.py` lines 604-609: each of `claim.md` and SKILL.md must hold a line with `launch-result.json` that also contains `launched` and `failed`; `claim.md` line 130 is inside the Wave 8 block replaced here); the `claim.md` line keeps naming `launch-result.json` as the legacy file of the retired manual `launch` path with `launched` and `failed`.

Acceptance criteria:
- (M-F1) The rewritten tests in `tests/skills/test_issue_protocol.py` named above pass at this task's checkpoint; each keeps asserting its intended behaviour (the re-armed Implement rule writes `continue.md` into the worktree copy, never into the claim checkout folder; the warning codes stay documented) and no longer requires the obsolete claim-launches wording. (N-1) The rewritten tests at lines 612-621, 888, 891-895 and 924-928 pass at this checkpoint and keep asserting the level rules (the default level and the stored level, `none` printing no `Level:` line for a failed worktree) without the obsolete launch wording.
- (F2) The rewritten `claim.md` side of the test at lines 604-609 passes at this checkpoint and keeps asserting that `launch-result.json` is documented with `launched` and `failed`, without the obsolete launch wording.
- (F3) The test at line 645 passes at this checkpoint unchanged and keeps asserting that `--pipeline none` creates no worktree and launches no agent.
- (F4) The test at lines 927-930 passes at this checkpoint and keeps asserting that level `none`-style failure prints no `Level:` line for a failed worktree.
- (AUDIT) The tests at lines 569-575 and 1136-1158 of `tests/skills/test_issue_protocol.py` pass at this checkpoint and keep asserting the Wave order, the skip for `none` and the unchanged `none` handoff paragraph, without the obsolete launch wording.
- `claim.md` contains no instruction to run `orca_worktree.py launch` or `orca agent launch` for levels `worktree` and `full`, and contains `handoff-create`.
- The text for `--pipeline none` is unchanged in meaning (no Wave 7, no Wave 8, no worktree).
- The ship-gate paragraph names the unobserved `worker-start` path next to the OB-H1 items and lists each observation above by its source id.
- `grep -rn 'src/superclaude' src/superclaude/skills/sc-issue-protocol/refs/claim.md` finds no new hit, and `make verify-sync` passes.

AC ids: T12.AC1, T12.AC2, T12.AC3, T12.AC4, T12.AC5, T12.AC6, T12.AC7, T12.AC8, T12.AC9 (in the order of the Acceptance criteria bullets)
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
Start sha: 6662a486687ea1b6d2eadb58c8c23ec3a6721877
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 2ea21ea30..14aa9656d 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -100,6 +100,8 @@ The tasklist of issue `<N>` is the one package in the `to-do` folder of `.dev/ta
 
 Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
 
+Coordinator handoff for `worktree` and `full`: from issue 949 the coordinator acts on these levels too, not only on `--pipeline none`. The claim starts no agent for them. It writes one durable handoff record (Wave 8) and ends. The project's primary coordinator then reads the record with `superclaude issue-pipeline handoff-show`, checks the three input files against their stored hashes, reserves the one start with `handoff-mark --to start-reserved`, runs `adopt-create`, `pending` and `brief.build`, and starts the only work agent in the issue worktree with `worker-start`, so every governed claim has exactly one Task and one Dispatch id. It reads the Run id and the Dispatch id from Orca (`worker-list`), never from a file the claim wrote. Level `full` with `--submit` (`full-submit`) is recorded the same way but stays refused until the owner approves contract amendment A5.
+
 ## Wave 7: worktree (orchestrator, no worker)
 
 Does not run for `--pipeline none` (the claim ends after the comments). For `worktree` and `full` it runs after both comments are posted:
@@ -119,28 +121,32 @@ Read the one JSON object it prints: `status` (`created`, `reused` or `failed`),
 | `W-WORKTREE-COPY-FAILED` | copy the named files by hand |
 | `W-FIRST-TAB-LEFT` | close the plain tab in Orca by hand |
 
-## Wave 8: launch (orchestrator, no worker)
+## Wave 8: handoff (orchestrator, no worker)
+
+Runs only when `--pipeline` is not `none`. It never starts an agent: the claim runs no `launch`, no Orca agent start and no `pending`. It writes the handoff record of the worktree for the coordinator and ends the turn.
+
+`superclaude issue-pipeline handoff-create <D> --issue <N> --repo <R> --stage <stage> --level <L> [--submit] --outcome ready --path <wt> --branch <branch> [--match-key <match_key>] --claim-started-at <UTC time of Wave 0> --first-tab <closed|left|unknown> --worktree-status <created|reused> [--warning <code>]... --launch-prompt <D>/launch-prompt.md --next-steps <D>/next-steps.md --issue-summary <D>/issue-summary.md`
 
-Runs only when `--pipeline` is not `none` and the Wave 7 `status` is `created` or `reused`. It is never attempted for a `failed` worktree, and never for `none`.
+`<L>` is the same level as in Wave 5 (`worktree` or `full`; `--submit` is passed with `full` and makes the stored level `full-submit`). Take the facts from the Wave 7 JSON: `path` is `--path`, `branch` is `--branch`, `match_key` is `--match-key` (omit the flag when Wave 7 returned none, as for a newly created worktree), `status` is `--worktree-status`, each warning of Wave 7 such as `W-FIRST-TAB-LEFT` is one `--warning`, and `--first-tab` is `left` when `W-FIRST-TAB-LEFT` was returned, `closed` for a newly created worktree whose tab the script closed, and `unknown` otherwise. The command reads the three input files and stores their path and sha256 itself.
 
-`uv run --no-project python "<skill base>/scripts/orca_worktree.py" launch --number <N> --source <D> --level <L> [--submit]`
+`--claim-terminal` and `--claim-session` are passed only when the claim obtained its own handle from a source Orca names for that very terminal, never from a filter over a terminal list: the claim and the coordinator share one worktree, so a filter could select the coordinator's own terminal. Otherwise omit both; the coordinator then records the claim terminal closure as `blocked` with reason `claim-handle-unknown` and escalates it.
 
-`<L>` is the same level as in Wave 5.
+When Wave 7 `status` is `failed`, write the handoff anyway with `--outcome failed --reason <the Wave 7 warning code in lower case, for example w-worktree-create-failed>` and `--worktree-status none`, and leave out `--path`, `--branch` and `--match-key`. A failed or blocked handoff never starts an agent; a person settles it. The claim `status` stays `success`.
 
-Read the one JSON object it prints: `status` (`launched`, `already_launched` or `failed`), `warning`, `detail`, `terminal`, `launched_at`, `enforcement_hook`, `hand_command`, `release` and `layers`. `release` and `layers` are set only for `launched` (null otherwise): `release` is the one-line release instruction (a person runs `rm` in their own terminal on `sessions/<session id>` and `sessions/<session id>.ok` under the store `~/.claude/state/launch-level/` of the claim's HOME; every file in the `sessions/` folder is named by a session id and holds only the level word, and a name ending in `.ok` is an approval; the launch does not print the id, but the `release` text gives the inode number of this launch's record: run `ls -i` on that folder and take the name whose number matches (once the agent has read its first prompt the guard keeps the session file as a hard link of that record); if no name matches, check which session file belongs to this launch before removing anything; a guard block about touching the launch-level state prints the exact `rm` command), and `layers` is two status lines, `L1 guard: effective` (the IR-4 preflight passed) and either `L2 pre-push: owned (the launch-level pre-push hook, version 1, refuses this session's pushes to main and master)` or `L2 pre-push: <state> (<reason>; the limits are enforced by the L1 guard only)`, where `<state>` is `absent`, `conflict` or `unsupported`. After the preflight passes the script installs the packaged L2 hook (`~/.claude/hooks/launch-level-pre-push.sh`) as the worktree's `pre-push` hook, with its data file `pre-push.launch-level` beside it; that install never replaces or edits a hook it does not own, writes nothing when `core.hooksPath` is set or the hooks directory is unsafe, and its answer is advisory. The L2 line then comes from a read-only check at `git rev-parse --git-path hooks/pre-push` in the worktree (linked worktrees are honoured): `owned` when that path is a regular executable file identical to the packaged hook and its data file matches, `absent` when there is no hook or the packaged hook, `uv` or git cannot be used, `conflict` when another, stale or unsafe entry is there, and `unsupported` when `core.hooksPath` is set or the hooks directory is unsafe. Before anything else the script runs the IR-4 preflight, which reads files and the environment only and never edits configuration: `jq`, `uv` and the commands the guard calls (`cat`, `sed`, `tr`, `mkdir`, `mv`, `ln`, `rm`) on `PATH`, a Linux host, `~/.claude/hooks/launch-level-guard.sh` installed, executable and at version 1, the guard registered on `UserPromptSubmit` and on `PreToolUse` for every governed tool in `$HOME/.claude/settings.json`, `launch-job-identity.sh` registered on Bash `PreToolUse`, no `disableAllHooks` in the user or worktree project settings, and `CLAUDE_CONFIG_DIR` unset or equal to `$HOME/.claude`. When any fails it refuses the launch: `status` `failed`, `warning` `W-ENFORCEMENT-ABSENT`, `enforcement_hook` `missing`, a `detail` naming each failed condition, no agent and no launch record. It verifies the claim process only, not the environment the agent will run in. When all pass (`enforcement_hook` `installed`), the script starts one agent behind the ccsession shim in the worktree and records the level where the enforcement hook of issue 394 can read it. A `launch` entry in `<D>/worktree.json` makes it return `already_launched` without calling Orca. The script also writes that same JSON, with `terminal`, `layers` and `release`, to `<D>/launch-result.json` for a `launched` and a `failed` result (never for `already_launched`; a later `failed` result replaces an earlier file), best-effort, so a script can read it instead of the agent's text; the file is separate from the pending record and from the `launch` entry of `<D>/worktree.json`, which a refusal still does not write. Every failure is a warning, never a STOP: the claim `status` stays `success`. Remedy lines of the launch codes:
+Read the one JSON object it prints: `status` (`written`, `already` or `blocked`; a closed refusal prints `refused:<reason>` and exits 1, and a held lock prints `lock-held, retry` and exits 75, which is run again once), `state`, `revision`, `reason` and `handoff_id`. `already` means an identical handoff exists and was left unchanged. `blocked` with reason `handoff-open` means an earlier handoff of this issue is not yet settled: write nothing else and report it. Every failure is a warning, never a STOP: the assignment and the comments cannot be undone, so the claim `status` stays `success`. A re-run of a claim that died after Wave 7 reuses the worktree through the existing reuse lookup (marker, record, basename, branch) and writes the handoff when none is open.
+
+The `launch` subcommand of `orca_worktree.py` is a retired manual path. The claim does not run it; a person may still run it by hand, and it writes `<D>/launch-result.json` (the legacy file, with the JSON of a `launched` or a `failed` result) and a `launch` entry in `<D>/worktree.json`. A `launched` result of that manual path also carries `release` (a person runs `rm` in their own terminal on `sessions/<session id>` and `sessions/<session id>.ok` under the store `~/.claude/state/launch-level/`) and `layers` (`L1 guard: effective` and `L2 pre-push: owned (...)` or `L2 pre-push: <state> (<reason>; ...)`). Its warning codes stay documented here for that manual path. Remedy lines of those codes:
 
 | Code | Remedy line |
 |---|---|
-| `W-LAUNCH-FAILED` | re-run the claim; the hand command is printed for reference (an agent started by hand is not governed by the hook). When the `detail` says the worktree's `launch-prompt.md` is not the one rendered for this claim, no agent was started and no hand command is printed: make that file match `<D>/launch-prompt.md` first, a re-run alone fails again |
+| `W-LAUNCH-FAILED` | re-run the manual launch; the hand command is printed for reference (an agent started by hand is not governed by the hook) |
 | `W-LAUNCH-NOT-CCSESSION` | this agent is NOT behind the ccsession shim, or could not be verified; close it. Orca's Claude command must be the ccsession-orca wrapper |
-| `W-ENFORCEMENT-ABSENT` | the launch was refused and no agent was started; fix each condition the `detail` names (most are fixed by running `superclaude install`; a stale installed guard or registration needs `superclaude install --force`), then claim the issue again |
-| `W-L2-ABSENT` | the L2 pre-push hook is not in effect for this worktree, so the limits are enforced by the L1 guard only; the agent was started |
-
-When the launch step reports `already_launched` and the stage is `implement` (a re-armed claim), launch nothing and write the file `continue.md` with the one line `continue: implement` into the worktree copy of the issue folder that Wave 7 made, `<wt>/.dev/issues/<N>/continue.md` (`<wt>` is the `path` Wave 7 printed), never into the claim checkout folder `<D>`. The coordinator reads `continue.md` from the worktree only.
+| `W-ENFORCEMENT-ABSENT` | the manual launch was refused and no agent was started; fix each condition the `detail` names (most are fixed by running `superclaude install`; a stale installed guard or registration needs `superclaude install --force`), then launch again |
+| `W-L2-ABSENT` | the L2 pre-push hook is not in effect for this worktree, so the limits are enforced by the L1 guard only |
 
-`W-L2-ABSENT` is added to a `launched` result whenever the L2 line is not `owned`; its `detail` names the L2 state's reason. The design (IR-7) asks for a refusal there; that refusal is switched off (owner decision), so the claim only warns and the launch goes ahead. When `W-LAUNCH-NOT-CCSESSION` is also present it comes first: `warning` holds it and `detail` carries `also W-L2-ABSENT: ...`.
+When a handoff for the issue is already open and the stage is `implement` (a re-armed claim), create no new handoff and write the file `continue.md` with the one line `continue: implement` into the worktree copy of the issue folder that Wave 7 made, `<wt>/.dev/issues/<N>/continue.md` (`<wt>` is the `path` Wave 7 printed), never into the claim checkout folder `<D>`. The coordinator reads `continue.md` from the worktree only.
 
-Ship gate: open. OB-H1 item 1 (parent `session_id` in subagent payloads), OB-H1 item 5 (self-started turns wrapped), OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the watcher's constant `GOVERNED_LEVELS_ALLOWED` is `True`: one boolean for all levels, so a governed claim (`--pipeline worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits. The guard can over-block (a finding, not a failure); run FS saw `SendMessage` refused inside `/sc:adversarial`, a quoted `.claude/` in a grep pattern refused as tamper, and a piped push of the feature branch refused as a push form. A prompt whose first line is `/sc:implement` or `/task` approves the Skill call, whoever sends it: the guard never reads who sent the turn. A commit or a push is never unlocked, so the risk is bounded. The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8.
+Ship gate: open. OB-H1 item 1 (parent `session_id` in subagent payloads), OB-H1 item 5 (self-started turns wrapped), OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the watcher's constant `GOVERNED_LEVELS_ALLOWED` is `True`: one boolean for all levels, so a governed claim (`--pipeline worktree` or `full`) may be used on a real issue. Still NOT observed: the `worker-start` path of a governed level (the coordinator start of this handoff); OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. The observations of the handoff stay open next to the OB-H1 items, by their source ids: AC-12 (the argv shows `worker-start` and the `worker-list` row has a Dispatch id); AC-1 (at most one governed start, live count reported); AC-7 (a failed or blocked handoff starts nothing); AC-10 and the two-coordinator race (one start only); AC-11 (a second attempt writes a new file); a foreign agent in the worktree blocks the start (INV-001, INV-002); a stale session file does not raise the count (INV-009); three disagreeing sources reconcile in the order of authority (INV-010); a settled row in an unbound Run is seen (INV-016); the Run id is read back from Orca (INV-018). Also open: whether the launch-level guard accepts a coordinator-started agent at stage `implement` or level `full-submit`, where a session obtains its own terminal handle, whether a claim can read the watcher's `dispatch.json`, and which worktree holds the claim session that step H4 counts. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits. The guard can over-block (a finding, not a failure); run FS saw `SendMessage` refused inside `/sc:adversarial`, a quoted `.claude/` in a grep pattern refused as tamper, and a piped push of the feature branch refused as a push form. A prompt whose first line is `/sc:implement` or `/task` approves the Skill call, whoever sends it: the guard never reads who sent the turn. A commit or a push is never unlocked, so the risk is bounded. The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8.
 
 ## Final output (replaces "print the path and STOP")
 
@@ -148,10 +154,11 @@ Print, in this order:
 
 1. The `next-steps.md` path. For `--pipeline none` print no `Worktree:` line (none was created), skip item 2 and print only the `--pipeline none` line of item 3. Otherwise print `Worktree: <path> (<status>)`, adding `, matched by <match_key>` when `match_key` is not null (a newly created worktree has none). For `match_key` `basename` or `branch` add "reused a worktree not created by /sc:issue". For `record` after `W-ORCA-LIST-FAILED` add "unverified: Orca could not be listed".
 2. "`.dev/issues/<N>/` in the worktree is untracked: do not stage it" only when `tracked_known` is true and `tracked_files` is empty. When `tracked_known` is false, print nothing about tracking. Add "run `make sync-dev` there first" when `<wt>/.claude/` is absent and a step of `next-steps.md` needs a primitive that is not synced into the worktree.
-3. The launch result:
-   - `launched`: "Agent launched in <wt> (level <L>[, submit])." Print the `Level:` line of Wave 5 with this result. For `worktree`: "It stops at the plan boundary and waits; run the printed implement command (`/sc:implement <plan path>`) in its tab to let it continue." For `full`: "It runs every step and stops after implementation." For `full` with `--submit`: "It then commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges." Then print the JSON's `release` line and the two `layers` lines (`L1 guard` first, then `L2 pre-push`) verbatim.
-   - `already_launched`: "agent already launched at <launched_at>" plus the script's `detail`, which names the two files that hold the `launch` entry (`<D>/worktree.json` and a file in the worktree's git directory); the user removes the entry from both to launch again. In place of the Wave 5 `Level:` line print `Level: <stored level> (stored)`, read from the `launch` entry of `<D>/worktree.json` or, when that file has none, from the mirror file the script's `detail` names; the stored level wins over the level picked in Wave 5.
-   - Failed worktree (Wave 7 `status` `failed`) or failed launch (`status` `failed`): print no `Level:` line; the launch result and the warnings below name the failure.
+3. The handoff result:
+   - `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `full`: "It runs every step and stops after implementation." For `full` with `--submit`: "The coordinator refuses this level until the owner approves contract amendment A5; once approved it commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."
+   - `already`: "handoff already written" plus its `state`. In place of the Wave 5 `Level:` line print `Level: <stored level> (stored)`, read from `superclaude issue-pipeline handoff-show <D> --issue <N>`; the stored level wins over the level picked in Wave 5.
+   - `blocked`: "handoff not written: an earlier handoff of this issue is still open" plus its `reason`; print the stored `Level:` line as for `already`.
+   - Failed worktree (Wave 7 `status` `failed`) or a handoff written with `outcome` `failed`: print no `Level:` line; the handoff result and the warnings below name the failure, and no agent is started.
    - `--pipeline none`: "No worktree created and no agent launched. Open .dev/issues/<N>/next-steps.md in this checkout and run its commands in your own session."
-4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the two tables above. For `W-LAUNCH-FAILED`, also print the launch JSON's `hand_command` when it is not null (the remedy line promises it), and tell the user that an agent started by hand is not governed by the enforcement hook. When the Wave 2 blocker check could not run, also print the held `Blocker check: could not run (<reason>); the claim went ahead without it.` line, for `--pipeline none` too.
+4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the worktree table above, then each warning stored in the handoff (such as `W-FIRST-TAB-LEFT`). The launch codes of the retired manual path are not printed: the claim launches no agent. Only when a person ran that manual launch, print the JSON's `release` line and the two `layers` lines (`L1 guard` first, then `L2 pre-push`) verbatim. When the Wave 2 blocker check could not run, also print the held `Blocker check: could not run (<reason>); the claim went ahead without it.` line, for `--pipeline none` too.
 5. The return contract (`SKILL.md`) and STOP.
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 8115cf9c1..5df0e5b29 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -569,9 +569,10 @@ def test_st9_prompt_is_written_before_wave_7_and_wave_8_skips_none():
         claim.index("## Wave 5") < claim.index("## Wave 7") < claim.index("## Wave 8")
     )
     assert "Runs only when `--pipeline` is not `none`" in wave8
-    assert "`created` or `reused`" in wave8
-    assert "never attempted for a `failed` worktree" in wave8
-    assert 'orca_worktree.py" launch --number <N> --source <D> --level <L>' in wave8
+    assert "`--outcome failed --reason" in wave8
+    assert "superclaude issue-pipeline handoff-create <D> --issue <N>" in wave8
+    assert "the claim runs no `launch`" in wave8 and "no `pending`" in wave8
+    assert 'orca_worktree.py" launch' not in wave8
     assert "never a STOP" in wave8 or "never a STOP" in claim.split("## Wave 8", 1)[1]
 
 
@@ -586,8 +587,9 @@ def test_st9_final_output_lists_the_launch_results_and_every_launch_code():
     claim = _text(REFS / "claim.md")
     final = claim.split("## Final output", 1)[1]
     for text in (
-        "`launched`",
-        "`already_launched`",
+        "`written`",
+        "`already`",
+        "`blocked`",
         "`--pipeline none`",
         "never merges",
     ):
@@ -609,16 +611,17 @@ def test_st9_launch_result_file_is_documented_for_launched_and_failed():
         assert any("`launched`" in ln and "`failed`" in ln for ln in lines), path
 
 
-def test_st9_final_output_prints_the_hand_command_the_remedy_line_promises():
+def test_st9_final_output_prints_the_handoff_warnings():
     claim = _text(REFS / "claim.md")
-    assert "the hand command is printed" in claim.split("## Wave 8", 1)[1]
+    assert "the claim launches no agent" in claim.split("## Final output", 1)[1]
     warnings_item = next(
         ln
         for ln in claim.split("## Final output", 1)[1].splitlines()
         if "Every warning" in ln
     )
-    assert "`hand_command`" in warnings_item and "`W-LAUNCH-FAILED`" in warnings_item
-    assert "not governed by the enforcement hook" in warnings_item
+    assert "each warning stored in the handoff" in warnings_item
+    assert "`W-FIRST-TAB-LEFT`" in warnings_item
+    assert "retired manual path" in warnings_item
 
 
 def test_pipeline_none_creates_no_worktree_and_wave_7_skips_it():
@@ -885,14 +888,15 @@ def test_default_level_is_full_and_only_worktree_waits_for_a_person():
     claim = _text(REFS / "claim.md")
     wave5 = _wave(claim, 5)
     assert "(explicit)" in wave5 and "(default: " in wave5 and "16 hours" in wave5
-    assert "`<L>` is the same level as in Wave 5." in _wave(claim, 8)
+    assert "`<L>` is the same level as in Wave 5" in _wave(claim, 8)
     next_steps = _text(TEMPLATES / "next-steps.md")
     assert "at level `full`" in next_steps and "default level `full`" not in next_steps
-    launched = next(ln for ln in claim.splitlines() if "- `launched`:" in ln)
-    before, rest = launched.split("For `worktree`:", 1)
+    written = next(ln for ln in claim.splitlines() if "- `written`:" in ln)
+    before, rest = written.split("For `worktree`:", 1)
     worktree, full = rest.split("For `full`:", 1)
-    assert "run the printed implement command" in worktree
-    assert "run the printed implement command" not in before + full
+    assert "waits for a person" in worktree
+    assert "waits for a person" not in before + full
+    assert "stops after implementation" in full
 
 
 def test_default_level_rule_is_bug_full_complex_feature_worktree():
@@ -921,9 +925,9 @@ def test_default_level_rule_is_bug_full_complex_feature_worktree():
     assert "Hold one line and print nothing yet" in rule
     assert "Print one line" not in rule
     lines = claim.splitlines()
-    launched = next(ln for ln in lines if "- `launched`:" in ln)
-    assert "Print the `Level:` line of Wave 5 with this result." in launched
-    already = next(ln for ln in lines if "- `already_launched`:" in ln)
+    written = next(ln for ln in lines if "- `written`:" in ln)
+    assert "Print the `Level:` line of Wave 5 with this result." in written
+    already = next(ln for ln in lines if "- `already`:" in ln)
     assert "`Level: <stored level> (stored)`" in already
     assert "the stored level wins" in already
     failed = next(ln for ln in lines if ln.lstrip().startswith("- Failed worktree"))
@@ -1359,13 +1363,13 @@ def test_locator_blocks_when_the_summary_is_past_the_first_five_lines(tmp_path):
     assert locate_tasklist(tmp_path, 9) == ("blocked", None)
 
 
-def test_already_launched_writes_continue_md_into_the_worktree_not_the_claim_checkout(
+def test_an_open_handoff_writes_continue_md_into_the_worktree_not_the_claim_checkout(
     tmp_path,
 ):
     wave8 = _wave(_text(REFS / "claim.md"), 8)
     for needle in (
-        "reports `already_launched` and the stage is `implement`",
-        "launch nothing",
+        "a handoff for the issue is already open and the stage is `implement`",
+        "create no new handoff",
         "`continue.md`",
         "`continue: implement`",
         "`<wt>/.dev/issues/<N>/continue.md`",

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
