# Issue watcher live-test record (partial, read-only observation)

This is a partial record, written from read-only observation on 2026-12-02 at about 06:05 UTC. **The live test of `docs/designs/issue-watcher-setup.md` section 14.1 has NOT been run.** So the owner checks of sections 8.5 and 14.2 of that runbook are not met, and this file passes none of them. It only starts the permission-mode table of section 14.1.2 with what could be read without running a test, and it marks every row that could not be read as `unobserved`.

## What the verdict means

Each row of the permission-mode table has exactly one verdict, as section 14.1.2 of the runbook defines them:

- `bypass (at launch)`: the argv of the live `claude` process holds the token `--dangerously-skip-permissions` (the filtered loop below counts this single token and never prints the argv) or the token pair `--permission-mode bypassPermissions` (that loop cannot tell this pair from `--permission-mode plan`, so a pair needs a quoted argv with any `--settings` value elided as `{...}`), or the in-session indicator shows bypass. It says nothing about later changes.
- `default`: only an explicit in-session observation of default mode on that session, or a raw hook payload of that session that holds `permission_mode: "default"`.
- `other: <mode>`: an explicit other mode read from the argv or the indicator, for example `acceptEdits` or `plan`.
- `conflict`: two sources you read disagree. Record both values and pick neither.
- `unobserved`: no acceptable source was read. Say what was tried.

Never take a verdict from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. Match tokens exactly: `--allow-dangerously-skip-permissions` is not bypass. Do not read the process environment, because it can carry auth tokens; both ccsession knobs (`CCSESSION_PERMISSIONS`, `CC_CLAUDE_FLAGS`) end up on the argv. A row for one session kind never covers another kind.

## What was read and how

The commands used, exactly as they were run:

- the filtered process read below;
- `orca terminal list --json` (terminal handle, worktree path and title only);
- `orca --version`;
- `claude --version`.

The process read is this filtered loop. It prints one line per process (folder name, start time, and two counts) and never the argv:

```text
for pid in $(pgrep -x claude); do printf '%s\t%s\t%s\t%s\n' "$(readlink /proc/$pid/cwd | awk -F/ '{print $NF}')" "$(ps -o lstart= -p $pid)" "$(ps -o args= -p $pid | tr ' ' '\n' | grep -cx -- '--dangerously-skip-permissions')" "$(ps -o args= -p $pid | tr ' ' '\n' | grep -cxE -- '--permission-mode|--allow-dangerously-skip-permissions|bypassPermissions|acceptEdits|plan|dontAsk')"; done
```

The `ps` output is consumed inside the command and never reaches the terminal. No process environment was read. Only the folder name, the start time and the two token counts were kept. `orca terminal list` carries no process id, so no process is tied to a terminal.

Versions read at write time: Orca CLI 1.4.245-aidev02.5fa1a6608658; Claude Code 2.1.334.

## Permission-mode table

One row per session kind and method, with the seven fields of section 14.1.2 of the runbook. Times are UTC (the host clock zone is UTC). No row is a pass for the condition of section 14.2.

| Session kind | Session id or association | Timestamp with timezone | Launch method | Evidence reference | Acceptance reference | Verdict |
|---|---|---|---|---|---|---|
| `worker` | unavailable | 2026-11-17, date only; time and timezone not recorded | `hand` | argv `claude --dangerously-skip-permissions --allowedTools=Grep --settings {...}`, quoted from the `RECORDED: a` line (line 152) of `docs/designs/issue-pipeline-fu1.md` | none recorded (see the first note below the table) | `bypass (at launch)` |
| `claim` | unavailable | 2026-12-02T06:07:57Z | `hand` | Tried: a count (counts only, nothing else printed) of live `claude` argv lines holding `[sc-launch:v1:` and of lines holding `launch-prompt.md and follow it`, and `orca terminal list --json` (no process id in it). No test launch was made, so no argv of a test hand launch was read. Would observe: the filtered read of the new `claude` process within seconds of a hand launch of the test, tied to the terminal handle in the launch reply | none | `unobserved` |
| `claim` | unavailable | not applicable, the row cannot exist yet | `poll` | Tried: nothing. The watcher's first real poll launch has not happened. Would observe: the filtered read of the new `claude` process within seconds of that first launch, tied to its terminal handle | none | `unobserved` |
| `coordinator` | unavailable | 2026-12-02T06:08:25Z | `hand` | Tried: a count of live processes whose folder is the IronClaude Coordinator worktree (8) and of terminals whose title starts with `COORD-` (2); nothing ties any process to `COORD-<RepoName>`. Would observe: the filtered read of the process whose terminal title is `COORD-IronClaude-...`, tied by a demonstrated process-to-terminal link (a terminal record that carries a pid, or a read at the moment the coordinator is started) | none | `unobserved` |

Notes on the table:

- Row 1, acceptance reference. Line 18 of `docs/designs/issue-pipeline-fu1.md` is the sentence the owner is told to send, and it still holds `#<N>`. Lines 150, 152 and 163 say only that the acceptance "is given in chat" and that the steps were run on the owner's instruction. None of them records the acceptance sentence, so the reference is "none recorded". Row 1 gives no mode pass until the owner's acceptance for the worker is recorded in that file, which section 14.2 names as the one home for acceptances.
- An observation that is not a row. At 06:07:57Z six live `claude` argv lines held the claim launcher's marker `[sc-launch:v1:` (folders issue-997, issue-819, issue-725, issue-772, issue-998 and issue-1057). Each carries `--dangerously-skip-permissions` twice and no other mode token. They were started by the launcher of the claim skill itself. Whether any of them counts as the `hand` or the `poll` launch of section 14.1.2, and which terminal each belongs to, is not demonstrated here, so no row above was changed. It is for the owner and the coordinator to decide whether such a read can stand as a `claim` row.

Section 14.2 of the runbook says each kind needs a `hand` row of `default`, or of `bypass (at launch)` or `other: <mode>` together with the owner's acceptance for that kind. Rows 1, 2 and 4 give no mode pass: row 1 has no recorded acceptance, and rows 2 and 4 are `unobserved`. Row 3 is the poll row; it cannot exist before the watcher's first real poll launch.

## Context observations (not live-test rows)

This table was built from a second run of the filtered loop of "What was read and how", at 2026-12-02T06:10:18Z. Folder names are the working folder of the process only and prove no session kind. This table gives no verdict to any kind and is never cited as evidence in the permission-mode table above. Start times are UTC, written month-day and time, all in 2026.

| Folder | Processes | Start times (UTC) | Flag count 0 / 1 / 2 or more | Processes with a non-zero other-token count |
|---|---|---|---|---|
| Coordinator | 15 | 12-01 18:20:50; 12-01 18:20:50; 12-01 18:20:50; 12-01 18:20:52; 12-01 18:20:55; 12-01 18:25:03; 12-01 18:25:43; 12-01 18:26:23; 12-01 18:27:00; 12-02 00:37:51; 12-02 04:21:42; 12-02 05:11:14; 12-02 05:16:13; 12-02 05:17:15; 12-02 06:08:58 | 0 / 8 / 7 | 1 |
| Ironeye | 1 | 12-01 19:23:16 | 0 / 1 / 0 | 0 |
| issue-1057 | 1 | 12-02 05:47:54 | 0 / 0 / 1 | 0 |
| issue-718 | 1 | 12-01 21:22:49 | 0 / 1 / 0 | 0 |
| issue-725 | 1 | 12-02 05:20:42 | 0 / 0 / 1 | 0 |
| issue-755-runuse | 2 | 12-01 21:53:29; 12-02 04:04:51 | 0 / 0 / 2 | 0 |
| issue-772 | 1 | 12-02 05:20:55 | 0 / 0 / 1 | 0 |
| issue-818 | 2 | 12-01 21:14:04; 12-01 21:14:59 | 0 / 1 / 1 | 0 |
| issue-819 | 1 | 12-02 05:19:28 | 0 / 0 / 1 | 0 |
| issue-950 | 1 | 12-01 21:24:14 | 0 / 1 / 0 | 0 |
| issue-998 | 1 | 12-02 05:30:12 | 0 / 0 / 1 | 0 |

What the read showed, as it was:

- 27 processes. None had a flag count of 0, 12 had it once, and 15 had it two or more times (the count of processes the loop printed equals the count `pgrep -x claude` gave at that time, 27). The earlier read of this session (30 processes at 2026-12-02T06:05:55Z) and the planning-time reads (25 and 32 on 2026-12-01) differ, so process counts change within minutes.
- One process (folder Coordinator) had a non-zero other-token count. A count-only check of each other token on that process showed the bare word `plan` once and zero of `--permission-mode`, `--allow-dangerously-skip-permissions`, `bypassPermissions`, `acceptEdits` and `dontAsk`. So no other mode flag was seen. What that word is (for example an ordinary word inside a prompt) is UNVERIFIED, because the argv was not printed.
- Some processes carry the bypass token twice. The cause is UNVERIFIED: reading it would need the ccsession or Orca source, which is not an acceptable verdict source.

## Launch code that sets the argv

This section is mechanism, not a verdict source. It says what the code builds, and a mode is never taken from the code.

- `launch_argv` in `src/superclaude/cli/issue_watch/launch.py` (lines 145 to 166) builds a 12-element argv: `orca`, `agent`, `launch`, `--agent`, the agent name, `--worktree`, `path:<worktree>`, `--surface`, `terminal`, `--prompt`, the prompt, `--json`. It has no permission flag. `retry_argv` (lines 169 to 182) puts `--retry-launch <id>` before `--json`, which makes it 14 elements.
- The claim launcher in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (lines 2012 to 2016; the `argv = ["orca", "agent", "launch", "--agent", "claude", "--worktree"]` block starts at line 2013) builds `orca agent launch --agent claude --worktree path:<wt> --surface terminal --prompt "[sc-launch:v1:<nonce>] Read .dev/issues/<N>/launch-prompt.md and follow it." --json`. It has no permission flag.

Because neither launch adds a permission flag, the mode of a poll launch comes from Orca's Claude command, its environment, `CC_CLAUDE_FLAGS` and Claude Code settings, as section 14.2 of the runbook says.

## Second-approver gate: dropped by owner decision

On 2026-12-01 the owner decided to drop the second-approver gate: no block, no flag and no refusal code for a second approver. So nothing in this record, and nothing built with it, refuses or flags a second approver, and no such code is described here as built.

The evidence, each item re-checked on 2026-12-02 at about 06:11 UTC:

- Pull request 1027 on `IronbellyOrg/IronClaude`, merged 2026-12-01T21:11:31Z as merge commit `51fc6270156bf7cb090c991ecc562a51bb6bcb80`, which is on `origin/integration`. Its body says: "The second-approver rule is dropped as a gate (owner decision 2026-12-01): no block, no flag."
- Row R19 of section 15.1 of `docs/designs/issue-watcher-setup.md`: "An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753)". R19 is proposed and awaits the owner's acceptance. This record does not mark it accepted.
- Row FU-6 of section 15.3 of the same file: "Per-actor permission checks in the launched session", due "After #722 gives agents their own login".

The owner's own words are in chat, so this record cites the pull request and not a file the owner wrote.

Owner decision d7, answered in chat on 2026-12-02 (about 12:53 UTC) and relayed by the coordinator: the coordinator amends the text of issue 818 itself (the six places where it still conflicts with the dropped gate). This pull request does not amend the issue.

## Retry live test, Part A (issue 819, 2026-12-02)

Run by the coordinator on the host with the real Orca, from the runbook `.dev/issues/819/live-test-run.md` (not in the repository). Part A is the hand steps against the host; no watcher cycle and no GitHub issue were involved. Each session was told a harmless prompt. Sanitized replies (placeholders for ids, handles and the runtime id; the operation id value is replaced by the test id) are in `tests/issue_watch/fixtures/captured/`. One result per line; the line starts with the step id, as `tests/issue_watch/test_auto_retry_gate.py` reads it.

U2 (first run, hand launch, superseded by the PASS line below): FAIL (path differs): the first launch reply keeps the operation id at `result.operationId`, not at `receipt.operation_id`. Exit 0, `ok` true, id format 13 digits, a dash, 32 hex digits. Fixed by the change that adds this section (`OPERATION_ID_PATHS[0]` is now `result.operationId`); the fixed path is checked against the captured real reply by a unit test; Part B (shim) did not read an id from a real success reply through the watcher; the normal launch of 2026-12-02 19:28 to 19:30 UTC did, and is recorded as the U2 PASS line at the end of Part B.
U1: PASS sessions 2 -> 2, prompts 1 -> 1. A replay with the full original arguments plus `--retry-launch` returned the same operation id and the same terminal; the reply shape (`result.operationId`, `ok`) matches `RETRY_REPLY_PATHS`.
U4: ADMITTED-AS-NEW sessions 2 -> 3. A well-formed id Orca had never seen started a new session; a malformed id is refused locally with `invalid_argument` "Malformed --retry-launch operation ID". So the replay is safe only for an id the host issued: the watcher stores the id from the first launch's own reply and replays it once.
U7: PASS (full form accepted, short form refused): the short form is refused locally, `invalid_argument` "Missing required --agent". Q2 is settled as "full original arguments plus `--retry-launch`".
U12: PASS sessions 2 -> 2. A replay with a different prompt is refused: `error.code` `agent_session_operation_conflict`, no session started.
U10: NOT OBSERVED. The launch client finished before a 3 second and a 0.4 second kill (exit 0, full reply with the id printed, a session started each time), so a cut launch could not be produced.
U8: PASS. Same host; the state folder is on an overlay file system (not nfs, cifs, sshfs or 9p); the code is on ext4.
U5: NOT RUN (needs the Orca restart, approved by the owner on 2026-12-02; not done while other runs are in progress).
U9: NOT RUN (needs the Orca restart).
U11: NOT RUN (needs the Orca restart).
U3: NOT OBSERVED. A lost reply could not be produced; the real error reply seen (U4, U12, U7) is `{ok: false, error: {code, message}}` with no operation id, so `error.operation_id` in `OPERATION_ID_PATHS[1]` stays assumed.
U6: NOT RUN (needs an id older than 24 hours).

## Retry live test, Part B (issue 819, 2026-12-02, 19:15 to 19:18 UTC)

Run by the coordinator on disposable issue 1096 with the lost-reply shim: the real first launch ran and started a real claim session, then the shim dropped its reply and printed an error object carrying the real operation id. The retry gate was opened inside the test process only (the committed value stays False). The prompt was `/sc:issue --claim 1096 --pipeline none --stage research`. The sanitized audit is in the coordinator's results folder (not in the repository).

B1: PASS. The dry run printed `would_launch 1096`, but only after GitHub's issue search listed the new labelled issue about 9 minutes after it was created; until then the watcher saw `discovery_count` 0 (see the finding below).
B3: PASS. Cycle 1 ended exit 7 with reason `launch_unknown`; the entry was `unknown` with the operation id of the real launch, `launch_prompt` `/sc:issue --claim 1096 --pipeline none --stage research` and `retry_at` null; sessions 5 -> 6.
U1 (watcher): PASS. Cycle 2 wrote one decision `retry_launched`, the entry became `launched` with `retry_at` set, sessions 6 -> 6: one claim session for issue 1096, no second one.
B5: PASS. Cycle 3 wrote `already_dispatched`, no retry line, no new session, exit 0; `status` was healthy with launched 1.

Notes on Part B:
- The audit has no separate `retry_started` line; the replay shows as the one `retry_launched` decision.
- The shim fakes the lost reply, so U3 stays NOT OBSERVED. It also supplied the id at `error.operation_id`: Part B did not read an id from a real success reply through the watcher. The success path `result.operationId` was verified through the watcher by the separate normal launch recorded in the U2 line below.
- Finding: GitHub's issue search (`gh issue list --label ... --assignee ...`, the watcher's discovery call) listed a new labelled issue only about 9 minutes after it was created. Until then every cycle ended `cycle_complete` with `discovery_count` 0 and no decision line. A newly prepared issue is therefore not seen for several minutes; this is a delay of GitHub's index, not a watcher fault, and it is shorter than the 24 hour replay window.

U2: PASS (normal launch, 2026-12-02 19:28 to 19:30 UTC, disposable issue 1098, no shim): the watcher launched issue 1098 in one normal cycle (audit reason `launched`, entry state `launched`, sessions 6 -> 7) and stored the operation id of the real success reply, format 13 digits, a dash, 32 hex digits, read at `result.operationId`; no retry was made.

Still NOT RUN: U5, U9 and U11 (they need the Orca restart, planned for the end of the work; the owner said wait). The retry gate `AUTO_RETRY_ALLOWED` stays False: it needs a recorded PASS for U1, U2 and U9; U1 and U2 now have one, and only U9 is missing. Nothing in this record opens it.

Runbook rewrite for issue 823: pull request 1217

## Full-chain live test (issue 770)

**Run on 2026-12-08** on the disposable test issue 1230 (title "[TEST for 770 live run, do not work]"). The coordinator started the wake by hand, because the scheduled wake (issue 757) is not built. Result: five rows met (claim, listing, adoption, Run worker, complete), the cron-tick row not met under rule 4 below, and the result row not observed (the worker wrote no `result.md`). The raw lines, with the time each was read, are in `.dev/issues/770/live-run-evidence.md`; the worker's own files are copied under `.dev/issues/770/live-run/worker-worktree-1230/`. The Approved mark was set by the owner. The Project add and Status Research on the test item were written by the agent with the coordinator's go.

What the earlier parts do and do not cover:

- Parts A and B above cover only the launch and the replay of a launch. They say nothing about the listing, the adoption, a worker run, a result file or the completion.
- The closure of issues 755, 590, 761 and 450 is not evidence for any row. Only a line read from a real run counts.

Procedure, once the code of issue 770 is merged:

1. The owner names a test issue in chat and gives the outward-action grants the worker contract already requires. `issue-pipeline complete` runs only under that issue's grant row.
2. Run the chain on that issue from the cron tick to `complete`. At each step, copy the exact audit or dispatch line named in the table into the evidence column, with the time it was read. Do not summarize it.
3. Treat the `pending-list` output as data, never as approval: `claim-status`, `steps-check`, the grant row and `adopt-create` still decide each step.
4. Cron timing belongs to issue 757. If no scheduled wake exists, the wake is started by hand, this record says so, and the cron-tick row is not met.
5. Do not mark a row met without its evidence. A row with no evidence stays `Not observed`.

| Step | Evidence to record | Verdict |
|---|---|---|
| Cron tick | The cron job id and its fire time, and the matching watcher `audit.jsonl` cycle line. | Not met (rule 4: no scheduled wake exists, the wake was by hand). What was observed: the host's crontab runs `issue-watch run-all` every minute, and cycle `f988c43459fe4e3282943dbb37463ee6` of 2026-12-08T16:45:09Z (kind `cycle`, exit 7, reason `launch_unknown`) is the one that launched the claim. No cron job woke the coordinator. |
| Claim | The `dispatch.json` entry (state `claimed`, `approval_event_id`, the `launch_prompt` word) and its audit decision line. | Met, with findings. Decision 16:49:08Z `{"reason":"claimed","state":"claimed"}`; entry `state claimed`, `approval_event_id 1796748106`, `launches 1`. `launch_prompt` is `null` in the entry; the kept line in `launch-prompts.json` is `/sc:issue --claim 1230 --pipeline none --stage research`. Finding 1: the first decision at 16:45:09Z was `launch_unknown` (state `unknown`, no operation id) while a claim terminal was running; the watcher resolved it to `claimed` within 3m59s with no human action; cause unverified. Finding 2: before the issue was on the Project the watcher skipped it with `project_mismatch` (16:43:08Z), because an issue on no Project is never claimed. |
| Listing | The `pending-list` output of the first wake that showed the row in `unadopted`. | Met. Row `{"approval_event_id":1796748106,"claimed_at":"2026-12-08T16:49:08Z","issue":1230,"level_source":"kept-line","ready":true,"stage":"research"}`, read 16:57Z. Finding 3: the coordinator's own run of the verb printed `refused:store_missing` (wrong approvals folder, as the coordinator reported); with `~/.local/state/superclaude/issue-pipeline/IronClaude-approvals` it works. |
| Adoption | The `adopt-create` result and the adoption row, then the `adopt-mark` result with state `started` and the Dispatch id. | Met. `adopt-create` 16:56:36Z `created`; `adopt-mark` 16:58:08Z `marked`. Row `{"created_at":"2026-12-08T16:56:36Z","dispatch_id":"ctx_4270b0399aa6","issue":1230,"kind":"adoption","stage":"research","state":"started","updated_at":"2026-12-08T16:58:08Z"}`. Finding 4: `steps-check` printed `refused:next-steps-chain-mismatch` on the claim's `next-steps.md`; per the contract it was reported and did not stop the start; cause unverified. |
| Run worker | The `worker-start` receipt, with the Dispatch id and the Run id read from Orca. | Met. `worker-list` read 16:58:25Z: `dispatchId ctx_4270b0399aa6`, `taskId task_19e40ea0a3b0`, `runId run_194a4f5c4a71`, `workerState ready`, `stage.activity working`, terminal `term_f59ca466-0ce6-4d85-b6e3-4753569a8f30`, worktree `.../IronClaude/issue-1230`. |
| Result | The `files` row for `result.md` from `pending-list`, then the rename to `result.done`. | Not observed. The level-none worker wrote no `result.md`; it wrote `return-contract.yaml` (`worker_status: succeeded`) and sent `worker_done`. `pending-list` listed no file for 1230 (read 17:01Z). The coordinator completed from the worker's `worker_done` contract, which the Completion duty allows. Finding 5: a level-none worker produces no `result.md`, so the `files` rows cannot be its signal. |
| Complete | The closed word that `issue-pipeline complete` printed, and the result comment marker on the issue. | Met. The coordinator ran `issue-pipeline complete --repo IronbellyOrg/IronClaude --issue 1230 --project-id PVT_kwDODPJUp84Bo16j --run 1796748106 --outcome succeeded --stage research` at about 17:01Z; it printed `completed`. Comment on the issue, 2026-12-08T17:00:58Z (https://github.com/IronbellyOrg/IronClaude/issues/1230#issuecomment-7524417358): `<!-- sc:issue:result issue=1230 run=1796748106 stage=research -->`, `Result of the run: succeeded`. Project Status read 17:01Z: `In review`. |

## Not observed

Each item below says what was tried and what would observe it.

- The `claim` row, `hand` method. Tried: a count of live `claude` argv lines holding the claim launcher's marker and a count of terminal titles with `sc-launch-v1` in them, both counts only (see the notes under the permission-mode table). No test hand launch was made. Would observe: the filtered read of the new `claude` process within seconds of a hand launch of the test, tied to the terminal handle in the launch reply.
- The `claim` row, `poll` method. Tried: nothing, because the watcher's first real poll launch has not happened. Would observe: the filtered read of the new `claude` process within seconds of that first launch, tied to its terminal handle.
- The `coordinator` row. Tried: a count of live processes in the IronClaude Coordinator worktree and of terminals titled `COORD-...`; nothing ties a process to a terminal. Would observe: the filtered read of the process whose terminal title is `COORD-IronClaude-...`, tied by a demonstrated process-to-terminal link (a terminal record that carries a pid, or a read at the moment the coordinator is started).
- Any new `worker` row. Tried: nothing; the only worker reading is the one of 2026-11-17 cited in row 1. Would observe: the filtered read of a session started by `orca orchestration worker-start`, read at its start.
- The in-session indicator of any session kind. Tried: nothing; no in-session indicator was read. Would observe: the indicator text read in the session itself, for the kind in question.
- Whether Orca applies its own default arguments to a launched agent (runbook sections 14.2 and 15.3 name this as part of FU-1). Tried: nothing; the Orca source is not an acceptable verdict source and was not read. Would observe: the live test of section 14.1, comparing the argv of the launched process with the launch command.
- The cause of a process carrying `--dangerously-skip-permissions` twice. Tried: counts of the token per process only. Would observe: the filtered read of a process at the moment it starts, together with the launch command that started it.
- A recorded owner acceptance for the worker. Tried: a read of lines 16 to 18, 150, 152 and 163 of `docs/designs/issue-pipeline-fu1.md`; none records the acceptance sentence. Would observe: the owner's acceptance given in chat and recorded by the agent in that file, the one home for acceptances.
- All other live-test items of section 14.1 of the runbook (the check that a prompt beginning with `/sc:issue` runs as a slash command, and the captured fixtures). Tried: nothing; this file does not cover them. Would observe: the live test itself, run on a test issue after the owner's go in chat.

Until the live test is run and each kind has a `hand` row that passes the section 14.2 rule, the owner checks of sections 8.5 and 14.2 stay unmet.

## Watcher-made id live test (issue 1062)

This section records the Stage 1 live test of issue 1062 (a watcher-made operation id on the first launch). Its rows are named `L1062-P1`, `L1062-P2` and `L1062-P3`. None starts with `U1`, `U2` or `U9`, so none can satisfy or break the gate matcher of `tests/issue_watch/test_auto_retry_gate.py`, and none is evidence for flipping `AUTO_RETRY_ALLOWED`. The method and the harness are in `.dev/issues/1062/live-test/` (`counting-method.md`, `harness.py`, `stall-orca`, `evidence/`).

Setup and approvals (recorded from the owner's messages in chat, 2026-12-11):

- Disposable issue #1296, titled `[TEST for 1062 live run, do not work]`, Pipeline None, outside the approved set; approved by the owner at about 13:26 UTC.
- Test worktree `1062-throwawaytest` (`/home/coder/workspaces/worktrees/IronClaude/1062-throwawaytest`, branch `ironbelly/1062-throwawaytest`), created by the coordinator. Read-only baseline before any send: 0 sessions, 0 agents, 0 prompts with the marker, sources agree.
- Run approval, separate from the issue approval: "budget of 5 is approved", sent at about 16:42 UTC right after "cron has been stoppped" (the production cron paused by the owner or coordinator; not checked by the session agent). The session agent read the two messages as the run approval of FR-1. Budget: up to 5 real sessions; stop at the first FAIL or duplicate and ask for a fresh grant.
- Prompt: the harmless one-line prompt with the attempt marker (counting-method.md section 7, item 1).
- Orca: `orca-ide --version` printed `1.4.245-aidev02.5fa1a6608658`. Caller: the local Orca CLI on the host, run by the owner from this session's shell; the later replay must use the same host and CLI.
- Counting: transcript files of the worktree (primary) with `terminal list` and `worktree ps` as cross-checks; the search index is information only (counting-method.md).

L1062-P1: PASS sessions 0 -> 1, prompts 0 -> 1 (marker `S1062-P1-a1`, id `1797007707535-d761e5e7b1f290fe2570428b04499fa5`). A first send with a client-made id in `--retry-launch` exited 0 in 0.3 s, started one terminal agent, and the reply's `result.operationId` equals the id sent. All three sources agree: transcript files 0 -> 1, `claude` terminals 0 -> 1, `ps` agents 0 -> 1; global Claude transcript files 3339 -> 3340, so no unrelated session was created in the interval. The reply's id equals the id sent proves nothing alone (the CLI echoes the id it was given, `cli/agent-launch-request.js` line 103); the counts decide. Evidence: `.dev/issues/1062/live-test/evidence/L1062-P1-a1.json`, ledger: 1 of 5 sessions used.

Limits of this row, stated plainly:

- The harness took one reading before the send and one reading 60 s after it; it did not take a separate reading right after the send. The 60 s reading shows exactly one session and one prompt, so a duplicate inside the first minute is excluded, and a later duplicate is not.
- It shows that an Orca-launched agent writes its transcript under the per-folder path that the count reads (a point that was UNVERIFIED before this row).
- It is one send on one host and one Orca version. Whether a client-made id is a promised contract is not settled by it (requirements Q1).
L1062-P2: PASS sessions 1 -> 2, prompts 0 -> 1 (marker `S1062-P2-a1`, id `1797008880937-433f8cca1b372ddd3aa2ecfa7e776363`), then the replay of the same id: sessions 2 -> 2, prompts 1 -> 1. Attempt 1 of the 3 allowed; no rerun was needed.

- Forced kill: the first send went through the stall wrapper (`stall-orca`) under the watcher's real `SubprocessRunner` with a 120.0 s timeout. It timed out (`timed_out` true, elapsed 120.1 s, no reply). The wrapper log shows the real request was forwarded at 2026-12-11T17:08:02Z (argument count only).
- s1: after the kill the session count held at 2 (baseline 1) for the 30 s check, so s1 is +1 before the replay; the row is not INCONCLUSIVE. The 60 s recount after the kill gave sessions +1 and prompts +1 (all three sources agree: transcript files 1 -> 2, `claude` terminals 1 -> 2, `ps` agents 1 -> 2).
- Replay: the same id, the same prompt and worktree, run directly from the same host and local Orca CLI, at 17:22:31Z (about 11 minutes after the kill). It exited 0 in 0.2 s and its reply carries `result.operationId` equal to the id sent. Counts before and after the 60 s recount: sessions 2 -> 2, prompts 1 -> 1, all three sources agree, so no second session and no second prompt.
- Whole point: sessions +1 and prompts +1 in total, whatever the lost reply. Global Claude transcript files rose by 10 during the first 3.5 minutes and by 1 during the replay minute; those are other sessions on the host and none of them is in this worktree.
- Evidence: `.dev/issues/1062/live-test/evidence/L1062-P2-a1.json`, `L1062-P2-a1.stall.log` and `L1062-P2-a1-replay.json`. Ledger: 2 of 5 sessions used.

Limits of the point 2 row, stated plainly:

- Only the wrapper was killed. The real Orca client kept running and delivered the request, so this row shows the loss of the reply, not what happens if the host itself dies mid-launch (UNVERIFIED; U10 shows timing cannot cut a launch).
- The replay came about 11 minutes after the kill, so the first launch had long settled. The case where a replay arrives while the host is still running the first launch ("claimed but unsettled") was not exercised.
- The replay's reply has the same shape and the same wording ("Started a terminal agent, as requested.") as the reply of a first send; the replay is shown only by the counts. Whether its terminal handle is the first launch's handle was not checked.
- The row replayed from the same caller identity as the first send. A replay from a different caller identity is UNVERIFIED (requirements F12).

L1062-P3: PASS refusal `agent_session_operation_conflict`, sessions 2 -> 2, prompts 1 -> 1 (same id as `L1062-P2`, `1797008880937-433f8cca1b372ddd3aa2ecfa7e776363`). One input changed: the prompt text had ` CHANGED-INPUT` appended, with the marker still in it, so a submitted changed prompt would have been counted. The command exited 1 in 1.9 s with `{ok: false, error: {code: "agent_session_operation_conflict"}}` on stdout. Read before and after the 60 s recount (17:28:13Z and about 17:29:17Z): transcript files 2 -> 2, `claude` terminals 2 -> 2, `ps` agents 2 -> 2, prompts with the marker 1 -> 1, all three sources agree. Evidence: `.dev/issues/1062/live-test/evidence/L1062-P3-a1.json`. Ledger: 2 of 5 sessions used, not stopped.

- The changed input is the prompt text, not a `--stage` value, because the test used the harmless prompt (counting-method.md section 7). This repeats U12 (a changed prompt refused, sessions 2 -> 2, once only) with prompt counts added, now observed on the first launch of a client-made id.
- Same caller as in rows `L1062-P1` and `L1062-P2`. A refusal from another caller identity is UNVERIFIED.

### Stage 1 result (2026-12-11)

All three rows are PASS on Orca `1.4.245-aidev02.5fa1a6608658`, each from one attempt, with 2 of the 5 approved sessions used.

| Row | Question | Result |
|---|---|---|
| `L1062-P1` | A first send with a watcher-made id starts exactly one session | PASS, sessions +1, prompts +1 |
| `L1062-P2` | The watcher's own 120 s kill, then a replay of that id, gives exactly one session | PASS, sessions +1 and prompts +1 in total; the replay added 0 and 0 |
| `L1062-P3` | A replay with a changed parameter is refused | PASS, `agent_session_operation_conflict`, sessions +0, prompts +0 |

By the rule of requirement FR-12 the worker's recommendation to the owner is `build`: every row passed on the recorded Orca version. The recommendation is void if Orca is upgraded before the owner rules and `L1062-P1` is not repeated. It is not a ruling. The owner answers in chat with `build`, `drop` or `build after U9`, and the one `Ruling:` line below is written only from that answer.

What the owner should weigh, from the limits above and from the requirements:

- The result rests on three real sessions on one host, one Orca version and one caller identity, with the reply lost by killing a wrapper and not the host (UNVERIFIED: a host crash, a replay while the first launch is still running, a replay from another caller).
- A client-made id is observed behaviour with source support, not a promised contract (requirements Q1); a `build` ruling accepts that version-bound risk.
- The benefit rests on one observed timeout (issue 770, Finding 1) and a manual replay while `AUTO_RETRY_ALLOWED` stays False; how often timeouts happen is unmeasured.
- The build is about 100 non-test lines in `launch.py`, `record.py`, `cycle.py` and `cli.py`, plus test updates (design section 7).

Ruling: build. 2026-12-11T17:36Z, the owner in the coordinator chat: "1062 - build", after reading the Stage 1 results above. Relayed to the session agent by the coordinator's message of 2026-12-11 about 17:37Z; the session agent did not see the owner's original words. The ruling accepts the version-bound contract risk stated above (requirements Q1).

Built (2026-12-11): after the ruling `build`, the watcher makes its own operation id for the first launch of a cycle. The id is 13 digits of UTC milliseconds, a dash and 32 lowercase hex digits (`launch.new_operation_id`). The cycle saves it with the `pending` entry before it calls Orca, sends it as `--retry-launch <id>` before `--json` (a 14-element argv, where the 12-element argv had none), and keeps it when the launch ends `unknown`. `AUTO_RETRY_ALLOWED` stays False. The design text is in `docs/designs/issue-watcher.md` (launch argv, rows T10 and AC-8).

Upgrade rule: row `L1062-P1` is repeated after each Orca upgrade. The repeat is the same test with a new attempt marker, and its result is added here as a new line.

Version rule: evidence for a different Orca version is version-bound. The three rows above passed on Orca `1.4.245-aidev02.5fa1a6608658` only, and they say nothing about any other version.

### Post-build smoke (run 2026-12-13)

This is the procedure, followed by the record of its one run (see "Run record" below the steps). It needed a run approval given in chat, as the Stage 1 test did.

1. Approvals: the owner approves in chat one disposable issue (outside the approved set, with a title that says it is a test) and, as a separate message, the run of one cycle. Nothing starts before both are in chat.
2. Pause the production cron, and check that it is paused before the run. Do not touch any other repository's watcher.
3. Isolated state: use a copy of the watcher config whose `state_dir` (a config key) points to a new empty directory, so the production store is never read or written. Create the state with `superclaude issue-watch init-state --config <that copy>`.
4. PATH-first wrapper: put a small executable named `orca-ide` (the name the watcher looks for first on this host; a wrapper named only `orca` would be bypassed) first on `PATH`. It passes the `skills list --json` probe through to the real Orca and prints its reply unchanged. For `agent launch` it first copies the isolated `state_dir`'s `dispatch.json` to an evidence file, at the moment Orca is called, and then runs the real Orca with the same arguments and returns its exit code and output. The copy is the evidence.
5. Run one cycle against the disposable issue with the isolated config. Stop at the first failure or any second session.
6. Read the evidence file: the `pending` entry in the copy holds the id, the prompt and the approval at call time, and the id matches `^\d{13}-[0-9a-f]{32}$`. Then read the final record: the entry shows the same id after the launch (`launched`, or `unknown` with the id kept). Check that the worktree has exactly one session (the counting method of `.dev/issues/1062/live-test/counting-method.md`).
7. Restore: remove the wrapper from `PATH`, resume the production cron, and close the disposable issue and its worktree through the coordinator.
8. Record the run here: change this heading to `Post-build smoke (run <date>)`, add the evidence file path, the id, the session count and the Orca version.

Run record (2026-12-13), written by the build session of issue 1062 from the evidence the coordinator handed over; the build session started no Orca session and ran no cycle itself.

- Approvals: the owner, in the coordinator's chat: "1062 yes" at 2026-12-12T01:16Z (the disposable issue, which the coordinator then created as #1316, "[TEST for 1062 post-build smoke run, do not work]") and "1) run 1062 smoke test" at 2026-12-12T01:23:11Z (the run). Both reached the build session through the coordinator's relay, which quoted the words. The cycle ran on 2026-12-13 at 04:50:49Z.
- Evidence files (in `.dev/issues/1062/live-test/post-build-smoke/evidence/`): `dispatch-at-call.json` (the isolated store, copied by the wrapper at the moment Orca was called), `wrapper.log` (one line) and `launch-count` (holds 1).
- The id: `1797137449414-f0a2502ec26f50c04ae28b8d76de5294`. It matches `^\d{13}-[0-9a-f]{32}$`, and its time reads as 2026-12-13T04:50:49.414Z, the same second as `pending_at`.
- At call time (`dispatch-at-call.json`): entry 1316 is `pending` with `operation_id` equal to that id, `launches` 1, `pending_at` 2026-12-13T04:50:49Z, the prompt `/sc:issue --claim 1316 --pipeline full --stage research` and the approval fields (`approver_id` 7361222, `approval_event_id` 1797137398). `wrapper.log` shows `launch argc=13 retry_launch=<the same id> dispatch_copied=yes`. So the id was saved before Orca was called and was the one sent. The wrapper's count of 13 leaves out the program name, so it fits the 14-element argv (12 elements plus `--retry-launch <id>`) that the unit tests pin; the live argv was not compared with it element by element.
- After the launch (the isolated store, read by the build session): the same entry is `launched`, `last_reason` `launched`, `launches` 1, with the same `operation_id`; the reply id equalled the sent id (no `operation_id_mismatch`).
- Cycle output (reported by the coordinator): `cycle: cycle_complete`, `exit: 0`, `launched: 1316`. The dry run before it printed `would_launch: 1316` only.
- Sessions (counted by the coordinator by the method of `.dev/issues/1062/live-test/counting-method.md`, not re-measured by the build session): in the smoke worktree, baseline 1 transcript, 1 claude terminal; at 50 s after the launch 2 transcripts, 2 claude terminals and 2 agents in `worktree ps`. That is exactly one new session, and the three sources agree. The baseline session was a harmless agent that Orca started when the worktree was created.
- Orca version: `orca-ide 1.4.245-aidev02.5fa1a6608658`, the same version as the three rows above.
- Result: PASS for the watcher-made id on the real cycle: saved in the `pending` entry before the call, sent as `--retry-launch`, and kept after a `launched` outcome. The `unknown` path with a saved id is covered by the tests and by rows `L1062-P2` and `L1062-P3` above, not by this run.
- Setup changes the coordinator made for this run: the smoke config got `"approval_launch_account_allowed": true` (production already has it; without it the owner's approval was refused as `launch_account`); #1316 was set to Status Research (Backlog is not an acting Status); the Approved field was set again after the trigger label (`approval_before_trigger` otherwise); the owner had set Pipeline to Full, so the claim prompt was `--pipeline full --stage research`. The production cron was paused during the run and resumed after it; the trigger label is off #1316 again.
- Correction made to step 4 after the run: the first draft of step 4 named the wrapper `orca`. The wrapper must be named `orca-ide`, because the watcher looks for `orca-ide` first (`_ORCA_CLIS` in `install_user_setup.py`) and would bypass a wrapper named only `orca`. Step 4 above now says so, and the run used a wrapper named `orca-ide`.
- Open: the claim session the run started was still running when this was written. Its handoff is not adopted, so no work agent starts. Restore of #1316 and the smoke worktree follows once it ends (the coordinator's step 7).
