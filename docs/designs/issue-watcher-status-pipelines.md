# Issue watcher: per-status commands, launch levels and completion

**Status:** design note, decided 2026-11-19 (Task 6 of the zero-setup plan `TASK-WF-requirements-20261119-143917-2`). It records the owner's decisions of 2026-11-18 and 2026-11-19 (requirements R23, R24, R25, R29, R31, R32, R33, R34 and R35) and fixes every interface that Tasks 7 to 14 implement. Where a line of code or text is named, it was read on 2026-11-19.

Terms: the **Status** is the Project 2 single-select field `Status`; the **Pipeline** is its single-select field `Pipeline` (`None`, `Worktree`, `Full`, `Full Submit`); the **stage** is the word the watcher derives from the Status (`research`, `spec`, `plan`, `implement`, `debug`); the **level** is the launch level derived from the Pipeline (`none`, `worktree`, `full`, `full submit`). The **approval** is the issue field `Approved` set to `Yes` (R35, `docs/designs/issue-watcher.md`).

## 1. What acts and what does not (R22, Task 1)

Only an issue whose one live Project item has Status `Research`, `Spec`, `Plan`, `Implement`, `Debug` or `Ready` acts (`predicates.ALLOWED_STATUSES`; Implement was added by issue 891, section 14; Ready by issue 1057, section 14.11). `Backlog`, `In progress`, `In review`, `Done`, an empty Status and any status added to the board later never act. **Ready** is the one acting Status with no stage word: its claim carries no `--stage`, `/sc:recommend` picks the first steps, and it needs a Pipeline (at Pipeline None or empty nothing starts, `ready_level_none`). `Implement` acts only when the watcher's record shows the issue came from Backlog or In review (section 14.1); Ready is not an Implement source.

The Pipeline picks the level: `None` or empty is level `none`, `Worktree` is `worktree`, `Full` is `full`, `Full Submit` is `full submit`. The ship gate of Task 8 was opened by a reviewed commit (2026-11-25), so every level launches; if `GOVERNED_LEVELS_ALLOWED` is set back to `False`, only level `none` launches and every other level ends `level_gated`.

## 2. The decision table

All six Status pipelines end at **`In review`** (owner, 2026-11-19; Implement added by issue 891; held in one named table in `complete.py`, Task 12). Only a `succeeded` outcome moves the Status. Between the start and the end the Status also moves step by step (section 14.5).

| Status | Command at the stage | Runs as the coordinator's worker? (level `none`) | Level `none` | Level `worktree` | Level `full` | Level `full submit` | End Status |
|---|---|---|---|---|---|---|---|
| Research | `/sc:research` | Yes: `src/superclaude/commands/research.md:117` has `## Unattended mode` | worker runs it unattended and reports | agent runs it, writes the report in the issue's worktree, halts, no commit | agent runs it and writes the report in the issue's worktree: no commit, no push | as `full` plus the regression gate, one commit, push of the feature branch to `origin` and `/sc:pr-submit --monitor 3` | In review |
| Spec | `/sc:design` when the issue is well defined, else `/sc:brainstorm` with a handoff to `/sc:design` for high complexity or scope | Yes: `design.md:117` and `brainstorm.md:148` | as above | as above | as above | as above | In review |
| Plan | `/sc:workflow` | Yes: `workflow.md:80` | as above; stops before `/sc:implement` and `/task` | as above; stops before `/sc:implement` and `/task` | as above, then continues with the implement step of the chain (section 14.4) | as `full` | In review |
| Implement | `/sc:implement` on the issue's existing tasklist (section 14.7) | No: `src/superclaude/commands/implement.md` has no `--unattended` mode, so level `none` ends `implement_level_none` and starts nothing (section 14.3) | none (closed reason `implement_level_none`) | agent writes `continue.md`, the coordinator sends `/sc:implement <tasklist path>` (section 14.6) | agent runs `/sc:implement` itself (alone, or after the plan step of the chain) | as `full` plus the regression gate, one commit, push and `/sc:pr-submit --monitor 3` | In review |
| Debug | `/sc:troubleshoot` | Yes: `troubleshoot.md:169` | worker runs it **without `--fix`** | agent runs it **without `--fix`** (propose next steps, halt) | agent runs it **with `--fix`** (a remediation tasklist package, never an applied code change) | as `full` plus the regression gate, one commit, push and a pull request | In review |
| Ready (issue 1057) | `/sc:recommend` picks the chain; the claim has no `--stage` | No: level `none` starts nothing | nothing (`ready_level_none`: a Pipeline is required) | as `/sc:issue --claim <N> --pipeline worktree`: the agent runs the recommended chain up to the plan boundary | as `/sc:issue --claim <N> --pipeline full`: the agent runs the whole recommended chain, no commit and no push (the meaning of `full` is in section 14.4) | as `full` plus the regression gate, one commit, push and `/sc:pr-submit --monitor 3` | In review; the Status moves Ready to In progress when the worker begins (section 14.11) |

None of the five commands is on the never-as-worker list (`src/superclaude/core/WORKER-CONTRACT.md:23`: `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:spawn`, `/sc:sweep`, `/sc:swarm-wizard`, and `/sc:pr-submit` while decision D3 holds). Research, Spec, Plan and Debug each have an `## Unattended mode` section at the line shown, so no alternative is needed for them; Implement has none, which is why level `none` ends `implement_level_none` (section 14.3). `/sc:pr-submit` is never a worker command: at level `full submit` the launched agent runs it in its own top-level session, as D3 allows.

**Debug at level `none`.** The coordinator's worker runs `/sc:troubleshoot` without `--fix`, because a level `none` worker stops before any code change; code-affecting remediation starts only at `full` and `full submit`. The worker brief is used only at level `none`; at the other levels the launched agent runs the command from its launch prompt, so the brief has no level slot.

**What `--fix` does.** `src/superclaude/commands/troubleshoot.md:54`: `--fix` offers the Tier 3 remediation chain (`/sc:workflow` produces a tasklist package; the user runs `/sc:implement`); code changes never auto-apply. At `full` the agent therefore leaves a remediation package, not a code change.

## 3. The launch prompt (decision 1)

The watcher sends one of these prompts to `orca agent launch --prompt`. The stage is derived from the Status read by `_revalidate`; the level from the Pipeline.

| Level | Prompt for stage `research` (the others replace the last word) |
|---|---|
| none | `/sc:issue --claim <N> --pipeline none --stage research` |
| worktree | `/sc:issue --claim <N> --pipeline worktree --stage research` |
| full | `/sc:issue --claim <N> --pipeline full --stage research` |
| full submit | `/sc:issue --claim <N> --pipeline full --submit --stage research` |

Stages: `research`, `spec`, `plan`, `implement`, `debug` (`implement` added by issue 891). `--stage` is a new claim-only option of `/sc:issue` (Task 10); `--submit` stays valid only after `--pipeline full`. The launch-level guard has no prompt allow-list, so the pin is the pattern in `launch.py`, which replaces `PROMPT_PATTERN` (line 33):

```
^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:none|worktree|full(?: --submit)?) --stage (?:research|spec|plan|implement|debug)$
```

`build_claim_prompt` (line 84) takes the issue number, the stage and the level and raises `ValueError` for any input that does not match, so no other text reaches `--prompt`. `launch_argv` (line 95) and `retry_argv` (line 119) keep refusing a prompt that does not fullmatch the pattern. The prompt is built from the item that `_revalidate` rereads (Task 7), so a Status or Pipeline moved between examine and launch cannot launch the old command.

**The prompt of a Ready claim (issue 1057).** A Ready item has no stage word, so its prompt has no `--stage`. It has its own exact pattern in `launch.py`, `NO_STAGE_PROMPT_PATTERN`, and `PROMPT_PATTERN` above is unchanged:

```
^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:worktree|full(?: --submit)?)$
```

| Level | Prompt for a Ready item |
|---|---|
| none | none: a Ready item at Pipeline None or empty ends `ready_level_none` and no prompt can be built (`build_claim_prompt` raises `ValueError`) |
| worktree | `/sc:issue --claim <N> --pipeline worktree` |
| full | `/sc:issue --claim <N> --pipeline full` |
| full submit | `/sc:issue --claim <N> --pipeline full --submit` |

`launch.prompt_allowed` accepts a prompt that fullmatches either pattern, and `launch_argv` and the retry listing use it, so no other text reaches `--prompt`.

## 4. Which session runs the Status command (decision 3)

- **Level `none`.** The watcher's claim session assigns the issue, posts its two marked comments and writes `.dev/issues/<N>/issue-summary.md` and `next-steps.md`; it creates no worktree and starts no agent. The coordinator then reads the claim's stage, creates the worktree and starts one worker from the worker brief, whose `Command:` line carries the stage's command (section 7).
- **Levels `worktree`, `full`, `full submit`.** `/sc:issue --claim` creates the worktree and launches an agent in it. The stage command enters the agent's `launch-prompt.md` (written by the claim from `templates/next-steps.md`, Task 10): its first step is the stage command in the form of the table above, its last step is writing `.dev/issues/<N>/result.md`, and it states that only the coordinator writes to an issue, a label or a Project (section 8). The agent runs the command from that prompt.

## 5. How the Status and Pipeline reach the coordinator (decision 4)

A `--pipeline none` claim writes no worktree record. The watcher stores the stage and the level in the claim's `.dev/issues/<N>/next-steps.md` header lines (`stage: <word>` and `level: <word>`) next to the existing summary, and the coordinator reads them there, in the checkout that ran the claim, with the `claimed` entry of `dispatch.json` read-only. The coordinator never trusts a Status it remembers: it rereads the Project item through `stage-status` at each gate, which also reads the approval and the plan reply.

## 6. "Well defined" for Spec (decision 5)

The claim worker that writes `issue-summary.md` judges it, from the Complexity issue field and the summary text: `Simple` or `Medium` with a stated acceptance criterion is well defined (`/sc:design`); anything else, or `Complex`, is not (`/sc:brainstorm`, with a handoff to `/sc:design` for high complexity or scope). It records the verdict and the reason in one line of `issue-summary.md` (`spec-route: design|brainstorm — <reason>`). The only code that changes it is the claim's lookup script, which raises it to `brainstorm` when the estimate makes the issue complex and never writes `design`; no issue text reaches the brief.

## 7. The worker brief (levels `none` only)

`src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `brief.py` carry one row per allowed Status instead of one row per complexity. The brief's `Command:` line is the command of the Status (the table), built from a closed template; the issue number is a validated integer and the Status a closed set, so no issue text reaches the brief. The brief carries one `Relaunch:` line: for this already claimed issue, In review and every Status other than Implement start no new watcher claim; at Implement, level none is skipped before re-arm, and otherwise an approver's move can re-arm the claim only when the watcher's last observed Status was Backlog, Ready or In review and no newer coordinator advance marker blocks it; after a person's recorded move out of In review to Research, Spec, Plan or Debug, the coordinator sends that stage's command into the existing session only after a fresh `claim-status` read confirms eligibility and the agent is live with an idle, empty prompt, and a dead agent is not relaunched (section 9). `brief.py` keeps the closed-set checks and refuses a bad Status, issue number or nonce with a closed reason. The Debug row at `none` has no `--fix`.

## 8. The approval record (decision 6, R19, R29, R35)

"Automatic approval record" of R19 means the **claim-time approval already kept in `dispatch.json`** (`approver_id`, `approval_event_id`, `approved_at`, now taken from the `Approved` field event) plus the **adoption row** (`adopt-create`). It is not the plan-hash approval row. The plan-hash row (`approval_record.py`, `record_create`) is created only from a worker's `ask` that carries the plan hash (WC-17, R29). A claim-time event is refused as plan approval in `src/superclaude/cli/issue_pipeline/stage_predicates.py` (rule `label-before-plan`, lines 161 to 170, through `stage-status`), because `approval_record.record_create` cannot tell the two events apart and is not changed. The coordinator calls `record-create` only with evidence that `stage-status` reports as accepted. Task 11 tests this where it is enforced, in `tests/issue_pipeline/test_stage_predicates.py` and `test_stage_status.py`. At levels `full` and `full-submit` the claim approval covers the plan stage (owner, chat, 2026-12-31: "2113 remove"): the brief carries no `Plan approval:` line, so the worker sends no plan ask, and the claim-time event is still never recorded as a plan-hash approval. Levels `worktree` and `none` keep the plan-hash approval; at level `none` only the Plan row's brief carries the line, so a Research, Spec or Debug worker is not told to ask.

## 9. The completion update (R24, decision 7)

Only the coordinator writes to an issue, a label or a Project item, and only under that issue's grant row (`WORKER-CONTRACT.md` lines 241 to 243 and 300). An agent launched at any level and every worker reports through its result file and never runs `issue-pipeline complete`.

- **How the coordinator learns a run finished.** At level `none`: the worker's `worker_done` contract. At the other levels: the result file `.dev/issues/<N>/result.md` in the issue's worktree, listed in the `files` rows of `pending-list`, which the coordinator runs at each wake (see the wake order below).
- **Closed format of `result.md`.** Three lines, no free text: `outcome: succeeded|failed|blocked|partial`, `artifacts: <repo-relative paths, comma separated, may be empty>`, `pull_request: <number or none>`. The coordinator reads only these three keys; nothing else of the file is posted. The run id (the approval event id) is not in the file: the agent cannot know it and must not choose it, so the coordinator takes it from the issue's entry in `dispatch.json` (Task 10 amended this from four lines).
- **The result comment.** One comment per run, carrying the per-run marker `<!-- sc:issue:result issue=<N> run=<approval_event_id> -->` and the outcome word, the artifact paths and the pull request number. The marker never contains the claim marker. The approval event id keys it, so a run started on a later approval has a different id; a marker already written by the coordinator's own login for the same run suppresses a second comment (idempotency).
- **Only `succeeded` moves the Status**, with a compare-and-set that has two sets by run type: a stage run (the default, no `--began-at`) moves the Status only from `Research`, `Spec`, `Plan`, `Implement` or `Debug`, and a Ready run (`--began-at ready`, section 14.11) moves it only from `Ready` or `In progress`; outside the set of its run type, any other current Status (for example a person moved it to `Done`) posts the comment and returns `status_moved_by_person` without a move. A `failed`, `blocked` or `partial` outcome posts the comment only. The end Status comes from one table keyed by the allowed Status (all six, and `In progress`, end at `In review`), so an exception is a one-line change. For a Ready claim the coordinator passes `--began-at ready`; without that flag a person's move to Ready or In progress during one of the five stage runs is left alone. The read then write is not atomic; the module says so.
- **Effect on the approval.** The coordinator's own comment never voids an approval (comments by the watcher's own login are skipped, `predicates.py` `unchanged_since`). Its move to `In review` no longer voids the approval (R36 withdrew R31, 2026-11-20); `In review` still fails `project_check`. For this already claimed issue, In review and every Status other than Implement start no new watcher claim; only an approver's move to Implement can re-arm it, and after a person's recorded move out of In review to Research, Spec, Plan or Debug the coordinator sends that stage's command into the existing session only after a fresh `claim-status` read confirms eligibility and the agent is live with an idle, empty prompt (a dead agent is not relaunched). The same holds for the coordinator's mirror of the Status at line 298 of the duties.

## 10. The Full Submit push rule (decision 8)

`WORKER-CONTRACT.md` line 245 gets this sentence in place of the current one: "At Full Submit the launched agent pushes only its own feature branch to origin and opens the pull request through /sc:pr-submit; the owner's Pipeline value plus an approval in the `Approved` field is the go for that issue only. The coordinator never pushes worker commits on that basis; for every other push the rule above stands." Task 11 applies it and tests that no coordinator push grant is tied to the Pipeline.

## 11. Which sessions the guard governs (decision 10)

Governed means a session with a record in the launch-level store: the agents launched at `worktree`, `full` and `full submit`, and bound workers. Not governed: the watcher-launched `--pipeline none` claim session and the coordinator. The claim session's two marked comments are allowed by design; it reads untrusted issue text under the launch login. The counted marker login is the **workspace's single `gh` login**, shared by the watcher, the coordinator and launched agents; the guard (Task 13) is a text check on `gh` commands and cannot tell them apart by login, so the complete control is a token without issues or projects write for launched agents (a Coder row, Task 27).

## 12. Files that change in Tasks 7 to 14 (by path)

| Task | Files |
|---|---|
| 7 | `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/predicates.py`, and the seven test files `tests/issue_watch/test_cli.py`, `test_cli_e2e.py`, `test_crash_injection.py`, `test_cycle.py`, `test_launch.py`, `test_no_text.py`, `test_security_invariants.py` |
| 8 | `src/superclaude/cli/issue_watch/launch.py`, `cycle.py`, `audit.py`, `tests/hooks/test_launch_level_observations.py`, `tests/issue_watch/test_cycle.py`, `test_audit.py` |
| 9 | `src/superclaude/cli/issue_watch/predicates.py`, `cycle.py`, `cli.py`, tests under `tests/issue_watch/` |
| 10 | `src/superclaude/commands/issue.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `refs/claim.md`, `templates/next-steps.md`, `tests/commands/test_issue_command.py`, `tests/skills/test_issue_protocol.py`, and the docs that quote the old prompt |
| 11 | `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `brief.py`, `tests/skills/test_worker_contract.py`, `tests/issue_pipeline/test_brief.py`, `test_stage_predicates.py`, `test_stage_status.py` |
| 12 | `src/superclaude/cli/issue_pipeline/complete.py` (new), `tests/issue_pipeline/test_complete.py` (new), `tests/issue_watch/test_security_invariants.py` |
| 13 | `src/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, the guard and issue-worktree tests |
| 14 | `src/superclaude/cli/issue_pipeline/cli.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/issue_pipeline/test_complete_cli.py` (new), `tests/skills/test_worker_contract.py` |

### Files that change in Tasks 2 to 15 of the issue 891 plan (section 14)

Task numbers here are those of the issue 891 plan `TASK-WF-issueSummary-20261126-212655`, not the numbers of the table above. Paths are under `src/superclaude/` unless they start with `tests/`, `docs/` or `plugins/`. The `.claude/` copies come from `make sync-dev` and are never staged.

| Task | Files |
|---|---|
| 2 | `cli/issue_watch/predicates.py`, `cli/issue_watch/launch.py`, `cli/issue_pipeline/complete.py`; tests `tests/issue_watch/test_predicates.py`, `test_launch.py`, `test_cycle.py`, `test_cli.py`, `tests/issue_pipeline/test_complete.py` |
| 3 | `cli/issue_watch/record.py`; tests `tests/issue_watch/test_record.py` and the store-version assertions in `test_cycle.py`, `test_cli.py`, `test_cli_e2e.py`, `test_dispatch.py`, `test_first_run.py` |
| 4 | `cli/issue_watch/predicates.py`, `cli/issue_watch/audit.py`; tests `tests/issue_watch/test_audit.py`, `test_predicates.py` |
| 5 | `cli/issue_watch/github.py`; tests `tests/issue_watch/test_github.py` (`test_marker_contract.py` must keep passing) |
| 6 | `cli/issue_watch/cycle.py`; tests `tests/issue_watch/test_cycle.py` (and the suites named in the task keep passing) |
| 7 | `commands/issue.md`, `skills/sc-issue-protocol/SKILL.md`; tests `tests/commands/test_issue_command.py`, `tests/skills/test_issue_protocol.py` |
| 8 | `skills/sc-issue-protocol/refs/claim.md`, `refs/chains.md`, `templates/next-steps.md`, `SKILL.md`; tests `tests/skills/test_issue_protocol.py` |
| 9 | `skills/sc-issue-protocol/templates/launch-prompt.md`, `skills/sc-issue-protocol/scripts/orca_worktree.py`; tests `tests/skills/test_issue_orca_worktree.py` |
| 10 | `cli/issue_pipeline/complete.py`, `cli/issue_pipeline/cli.py`; tests `tests/issue_pipeline/test_complete.py`, `test_complete_cli.py` |
| 11 | `cli/issue_pipeline/complete.py`, `cli/issue_pipeline/cli.py`; tests `tests/issue_pipeline/test_complete.py`, `test_complete_cli.py` |
| 12 | `cli/issue_pipeline/claim_status.py` (new), `cli/issue_pipeline/cli.py`; tests `tests/issue_pipeline/test_claim_status.py` (new) |
| 13 | `hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh`; tests `tests/hooks/test_launch_level_guard.py` |
| 14 | `core/WORKER-CONTRACT.md`; tests `tests/skills/test_worker_contract.py`, `tests/hooks/test_launch_level_guard.py` and the Worktree Plan, wake and `continue.md` tests the task names |
| 15 | `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`; the regression log `./artifacts/t15-regression.log` |

## 13. Ship-gate note (Task 8)

`docs/designs/sc-issue-launch-level-hook.md` line 201 limits observation item 1 to `full` and `--submit`, while `refs/claim.md` line 133 asks for an observation of item 1 before any governed claim. One boolean, `GOVERNED_LEVELS_ALLOWED`, follows the stricter text (no governed level launches until the observations pass). Owner decision 2026-11-24 and 25: one boolean for all levels, and the gate also waits for OB-CTX. The gate was opened on 2026-11-25 after OB-H1 items 1 and 5, OB-H2, OB-H3 and OB-CTX passed; what was not observed is listed in `docs/designs/sc-issue-launch-level-hook.md` section 19.8. A per-level split is not built.

## 14. Implement and stepwise Status movement (issue 891)

**Status:** design addendum of 2026-11-26 (plan `TASK-WF-issueSummary-20261126-212655`, revision 2). It adds the Status `Implement` and makes the Research, Spec, Plan, Implement, Full, Full Submit and Worktree pipelines move the Project Status step by step, ending in `In review`. It fixes the interfaces that Tasks 2 to 15 of that plan implement (file list in section 12). Line numbers were read on 2026-11-29.

**Ship gate.** `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` (line 48) is **unchanged**: it holds `True` (opened 2026-11-25, section 13); a summary that says `False` is out of date. Implement obeys the same gate as the other Statuses: with the gate set to `False`, level `worktree` still ends `level_gated`.

**Safeguards kept.** Every Project write stays with the coordinator under the issue's grant row; the launched agent writes only closed files under `.dev/issues/<N>/`. The approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`), so a re-run needs a new approval. A missing or ambiguous tasklist ends the run `blocked`; nothing picks a tasklist by name pattern, date or guess.

### 14.1 Previous-Status evidence (`seen_status`)

GitHub keeps no history of a Project Status value, so "moved to Implement from Backlog or In review" cannot be read from GitHub. Decision: the watcher records, per issue, the last Status it observed and the time (`seen_status`, in the dispatch store). Implement is eligible only when the recorded value is Backlog or In review (`IMPLEMENT_SOURCE_STATUSES`; Ready was a source until issue 1057 and is not one now, section 14.11); a missing record means no trigger (`implement_source_unknown`), any other recorded value ends `implement_source_invalid`.

The watcher records every Status it reads except Implement. Implement is recorded only when the launch reaches `record.mark_pending` (`record.py:538`, called at `cycle.py:1184`), so a skipped or failed attempt leaves the earlier value and the retry is judged on it. Reason: if Implement were recorded at the first read, a failure before the launch would turn the retry into "previous Status Implement" and the move would never trigger again. A launch that reaches `mark_pending` but then ends `spawn_error` or `unknown` puts the prior value back (`record.restore_seen_status`, called from `_launch` with the value stored before the cycle), because `reset` keeps `seen_status` and Implement is not a source Status: without the restore the reset retry would end `implement_source_invalid` and need a Status detour. A `launched` outcome keeps Implement.

Stated limits:

- **late approval.** An issue skipped before its Project is read (for example not yet approved) has no record. An approval granted after the move to Implement therefore does not trigger and fails closed with `implement_source_unknown`; the person moves the issue away and back.
- **uncovered candidate.** Candidates are capped at `MAX_CANDIDATES = 10` (`cycle.py:34`). An issue not examined between two moves can miss a record, and then also fails closed.

### 14.2 Re-arm of a `claimed` entry (B1, B2, B3, F-04)

A person's move to Implement re-arms an issue whose store entry is `claimed` (`record.mark_claimed`, line 654), when that person is an approver (the actor rule below). `record.rearm` removes the entry exactly as `record.reset_entry` (line 706) does: a non-null `consumed_at` moves to `consumed_log`, so `day_cap_count` (line 699) is the same before and after and repeated runs of one issue cannot exceed `DAY_CAP = 50` (`cycle.py:36`). It also records `rearmed[n] = now`. It accepts only state `claimed`; any other state raises `TransitionError`.

Reason for `rearmed`: the marker check of `_examine` (`_hit`, `cycle.py:972` and `:1009`; the call at `:992` takes `pending_at`, not the approval time, and is unchanged) asks whether a claim marker is newer than the approval. The first run's claim marker is newer than the approval, so without a floor the re-armed issue would look already claimed (B1). The two approval-time calls use `max(approved_at, rearmed[n])` as their floor: the first run's marker no longer counts and a marker posted after the re-arm does.

When the issue leaves `_examine` (a skip or a stop) before `mark_pending`, only this issue's re-arm effects (the entry, the `rearmed` floor and the `consumed_log` entry) are undone. `next_permitted_at` and every other global field are kept (M-06), so a rate limit after the re-arm is not erased and nothing is stranded. After `rearm` the local variables `e` and `state` (`cycle.py:979` and `:980`) are re-read. All approval, assignment, label and edit checks then run unchanged.

**Actor rule (issue 891 follow-up).** A Project editor who is not an approver (the approvers file, or a maintain or admin role holder when `approver_roles` is `"on"`; see `docs/designs/issue-watcher-setup.md` section 3.1) must not be able to re-arm an already approved issue by moving it to Implement. Before `record.rearm` the watcher therefore reads the issue's `ProjectV2ItemStatusChangedEvent` timeline items (`github.status_events`, one more GraphQL read for each re-armed candidate), keeps only the events of the configured Project (`project_id`), takes the newest by time (a later position in the reply wins a tie) and re-arms only when that event is a move to Implement that was not automated and was made by a `User` whose database id passes `predicates.verdict` on the cycle's approver snapshot (`predicates.implement_mover_check(events, project_id, snapshot)`; it takes the snapshot, not an approver set, and it now honours `approval_excluded_ids` like the approval check). Any other case ends the issue with the closed reason `implement_mover_unauthorized` (a skip, exit 0): no event for the Project, a newest event that is not a move to Implement, a bot or a deleted actor (no database id), an automated move, an excluded id, a non-approver, and a role-only mover while the roster could not be read (fail closed; nothing is written before `record.rearm`). Nothing is re-armed and the store is not changed. An unreadable or malformed read ends `events_unreadable`. The check runs after the advance-marker check of section 14.6, and a coordinator move is never read this way: the watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, not by the actor.

Stated limits of the actor rule:

- **re-arm only.** The rule covers the re-arm path only. A first claim at Implement and the Statuses Research, Spec, Plan and Debug are not checked for who moved them.
- **newest event only.** The rule judges the newest Status change of the Project at the time of the check, so a later move by someone else replaces an approver's earlier move; the refused person's move has to be undone by an approver moving the issue away and back.

**Second precision of the re-arm floor.** The re-arm time is stored in whole seconds and GitHub stamps comments in whole seconds, so `_hit` counts a claim marker stamped in the same second as the re-arm (`marker_time >= rearmed[n]`, not `>`). An earlier run's marker cannot share that second, because a `claimed` entry needs an earlier cycle to have seen that marker before the re-arm could happen. The `approved_at` comparison of `predicates.marker_in_window` stays strict.

### 14.3 Level none: `implement_level_none`

`src/superclaude/commands/implement.md` has no `--unattended` mode, so a level `none` claim has no worker that can run `/sc:implement` (and `/sc:implement` is not on the worker brief, section 7). The watcher ends an Implement at Pipeline `None` or empty with the closed reason `implement_level_none` before any launch. No worker-brief row is added.

### 14.4 Level matrix

Levels: none, worktree, full, full submit. Stages: research, spec, plan, implement, debug. At levels none and worktree every stage runs only its own command and the run ends `In review`. At levels full and full submit the chains are: research alone; spec, plan, implement; plan, implement; implement alone; debug alone. The Status moves Research, Spec, Plan, Implement as each step starts and ends `In review` at completion. The sentence "the stage command never runs `/sc:implement` or `/task`" now holds only for the `plan` block at levels none and worktree; the implement stage, and the chains that reach it at level full or full submit, run `/sc:implement`.

What the levels mean: `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value.

Status moves mirror progress. A stage chain runs only inside one agent session. After In review, a person's move to Research, Spec, Plan or Debug does not start a new run; the coordinator sends that stage's command into the live session. The watcher launches once per approval and re-arms only for Implement.

### 14.5 Progress files and the coordinator's moves

All progress files are inside the issue's worktree, under `.dev/issues/<N>/`.

- **`stage.md`.** At the start of every stage, including a stage a person told the agent in the session to begin (F-05), the agent deletes `result.md` if it exists and writes `stage.md` with the one line `stage: <research|spec|plan|implement|debug>`.
- **Run note.** The coordinator keeps, per issue, a run note: the last Status it wrote (`complete` writes In review, `advance` writes its target) and the time of that write. After a successful send it sets the run note to the observed live Status and the time, so a blocked or failed stage is not resent at the next idle wake (M-04). After a successful send the second wake finds no `continue.md` and sends nothing, and after a successful send of a blocked result the second wake also sends nothing, because the run note already names the observed live Status. The run note also holds the live Status for which step 2 of the wake order cleared the leftover files.
- **Wake order.** At each wake, first once for the whole project and before any per-issue step: run `superclaude issue-pipeline pending-list --repo <repo> --approvals-dir <dir> --worktrees-root <the project's worktree folder>`; the verb is read-only, its output names issues to look at, authorizes nothing, and needs no send, no probe and no grant, and each issue it names still starts at its step (1) `claim-status` read below, except that the `approval-cancelled` rows of the listing are handled by the bullet "Cancelled approval rows" before any per-issue step. Then, for each issue, in this order: (1) read `claim-status`; if the read fails, do nothing else for that issue at this wake, so no walk and no send. When that read shows that an issue with a live worker is closed, assigned to someone other than the own login, or edited since approval, tell the person once, noting it in the run note, and run no step 3 or 4 for that issue until a later read shows none of the three. (2) Leftover files: when the live Status differs from the run note while the note says In review (a person's move), rename an existing `stage.md` to `stage.done` and an existing `result.md` to `result.done`, once per move; the run note records the live Status it cleaned for. When the live Status is not Implement, rename an existing `continue.md` to `continue.done` and send nothing (M-01). Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4. (3) Stage progress, only when approval, assignment and labels still hold. (4) Continuations: the idle-prompt probe, then the send. A busy probe, a failed probe, a failed send or a wake with nothing to send ends at step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance.
- **Cancelled approval rows.** The bullet of that name, which the Wake order points to, is in the "Issue pipeline duties" section of the installed worker contract (`WORKER-CONTRACT.md`); it says what the coordinator does with an `approval-cancelled` row of the listing (issue 775).
- **Renames.** Right after `complete` it renames `result.md` to `result.done`, and right after `advance` it renames `stage.md` to `stage.done`, as soon as the live Status equals or is later than the stage in it, and when it has acted on it (R1). It acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02). It never moves a Status backward. A wake after a person's move to Implement therefore finds no `result.md`, because `complete` already renamed it to `result.done`, and writes nothing. The rename of leftovers after a person's move is step 2 of the wake order. When `stage.md` is more than one step ahead of the live Status it walks the allowed pairs in order within one wake.
- **`advance`.** A new verb, `superclaude issue-pipeline advance`, moves the Status only along `STAGE_MOVES`: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Research, Spec, Plan, Implement and Debug. It writes only when the live Status equals `--from`; any other live Status returns `status_moved_by_person` and writes nothing.
- **`complete --stage`.** The `--stage` word of `complete` is the last stage of the chain the agent ran. The result marker gains an optional `stage=<word>` so one approval can carry one result comment per stage; a repeat of the same stage under one approval stays suppressed (stated limit).

### 14.6 Coordinator moves and the watcher (B4)

Only a move to Implement can re-arm. Before the coordinator moves a Status to Implement with `advance`, it posts one own-login comment that is the HTML comment `sc:issue:advance issue=<N> to=Implement at=<UTC time>` (the same form as the claim marker); `advance` refuses to move when that post fails (`failed:advance_marker`). The watcher refuses to re-arm when such a comment is newer than the time it last observed a Status other than Implement for that issue (`implement_coordinator_move`). The coordinator and the watcher share one `gh` login, and own-login comments do not void an approval (`predicates.unchanged_since`), which is why the marker, not the login, tells a coordinator move from a person's move. An unreadable advance-comment read fails closed (`marker_unreadable`), so a failed read cannot pass a coordinator move as a person's.

Stated limit, **failed move after a posted marker**: the marker has to come before the mutation (the reverse order would let the watcher launch on the coordinator's own move), and a comment cannot be voided inside the closed write forms (one comment post and one Project mutation). If the move then fails (`failed:status_move`), the marker stays. A person who moves the issue to Implement before the watcher next observes the source Status is refused as `implement_coordinator_move`. It fails closed and the person recovers by moving the issue away and back, so the next observation is newer than the marker.

The watcher refusal reasons added to the audit table are `implement_source_unknown`, `implement_source_invalid`, `implement_coordinator_move`, `implement_level_none` and, as the fifth, `implement_mover_unauthorized` (section 14.2: the newest Status change was not an approver's move); each is a skip with exit 0. Issue 1057 adds `ready_level_none` (a Ready item at Pipeline None or empty, section 14.11), also a skip with exit 0.

### 14.7 Continuation, the worktree guard and the tasklist locator

**`continue.md`** (F-01, F-02). One location: `<worktree>/.dev/issues/<N>/continue.md`, one line `continue: implement`. Writers: the worktree-level implement agent after the locator found one tasklist (a fresh launch), or the claim session for a re-armed claim whose launch step reports `already_launched` (it writes into the worktree copy that Wave 7 made, never into the claim checkout). The coordinator is the only reader. It sends `/sc:implement` only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold. When the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01); "not Implement" includes Plan, Backlog and Done, so a person's move to Done sends nothing. A request alone sends nothing, and an idle wake with no `continue.md` sends nothing. Status Implement plus the `Approved` field is the owner's go for the implement step of that issue only. After a successful send it renames the file to `continue.done`. It sends only when the idle-prompt probe of `WORKER-CONTRACT.md` (lines 136 to 138) shows an idle empty prompt; otherwise it tries again at the next wake: a busy probe sends nothing and leaves `continue.md` for the next wake. A person's move to Implement is continued only through this file.

**A person's move out of In review.** Evidence: the coordinator compares the live Status (from `claim-status`) with its run note; a live Status that is neither the one it last wrote nor In review while the run note says In review is a person's move. For Research, Spec, Plan and Debug it sends the closed command of that stage; Implement goes only through `continue.md`. Leftover `stage.md` and `result.md` files are already renamed by step 2 of the wake order (section 14.5), which needs no send, so a leftover file never causes an advance. Issue text never enters an instruction the coordinator sends.

**Guard at level worktree (B6).** The launch guard denies `/sc:implement` to a fresh worktree-level session (`launch-level-guard.sh:807`, `IMPL:W`) and releases an already bound session on a first-line `/sc:implement` prompt (`:351` to `:354`, `LL_RE_APR`). It lets full and full submit sessions run it (`:805`). So at level worktree the agent stops after its claim steps and writes `continue.md`, and the coordinator, after the `claim-status` read, sends one instruction whose first line is `/sc:implement <tasklist path>`. The path must match the closed pattern `^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$` before it is sent. A worktree-level Plan run writes `result.md` before it prints any wait line and has no wait for implementation approval beyond the written result (M-05).

**Tasklist locator (B8, B9).** The tasklist of issue N is the one package in the `to-do` folder of `.dev/tasks` whose `source.md` has a line starting `# Summary: #<N> ` within its first five lines (the tier fallback summary may start with a "Handled by" line), ignoring packages whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`. Zero or several end the run `blocked`. It needs no `result.md`, so it works from Backlog, from a Ready claim whose recommended chain reaches the implement step, a second Implement of an unfinished plan and right after the plan step of a Full chain.

Stated limit, **finished plan**: a package that `/sc:implement` moved to `done/` is not considered, so a repeat Implement of a finished plan ends `blocked` and the owner plans again.

### 14.8 `claim-status` (B10, F-03)

`stage-status` answers `no-plan-reply` when no coordinator plan reply exists (`stage_predicates.py:263` to `:264`), so it cannot confirm claim-time approval outside a plan boundary. A new read-only coordinator verb, `superclaude issue-pipeline claim-status`, reports approval (also approval given through the Project field), assignment, labels, edits since approval, the issue state (`open` or `closed`, as `cycle._revalidate` requires an open issue) and the live Status as data. It gates on those five only and refuses no Status, so an approved issue at In review is accepted with `status: In review`. It writes nothing and prints no GitHub text. `stage-status` stays for the plan-hash approval of the existing plan boundary; every new step reads `claim-status` first, and the "Never act on a Status move alone" rule of the duties stands because each continuation reads `claim-status` before it acts.

### 14.9 Guard text layer (F-06)

The TAMPER pattern of `launch-level-guard.sh` names the `advance` verb beside `complete`, in both guard script copies (`src/superclaude/hooks/scripts/` and `plugins/superclaude/hooks/scripts/`). `claim-status` and `stage-status` are read-only and stay allowed. As with `complete`, the text pattern is best effort and the grant-row rule is the control.

### 14.10 Store versions and the call budget

The dispatch store `SCHEMA_VERSION` (`record.py:31`) becomes 2 with a migration that adds two empty maps (`seen_status`, `rearmed`). The dry-run file checks the same constant at `record.py:820` and `:856`; it keeps its own version 1 through a separate constant `DRY_RUN_SCHEMA_VERSION`, so an older dry-run file stays valid. The config version at `cycle.py:54` stays 1. The watcher adds one Project read for each `claimed` entry per cycle, at most `MAX_CANDIDATES` (10) reads of the `CALL_CAP` of 35 (`github.py:49`); the existing budget refusal ends an issue with `budget_exhausted`.

Stated limit, **dry run**: a dry run on a store no real cycle has seen shows `implement_source_unknown`, because the store holds no `seen_status` yet. Dry run and real run agree only for the same store state.

### 14.11 Ready claim without a stage (issue 1057)

**Status:** design addendum of 2026-12-02. The owner's four answers of 2026-12-02, in the owner's words:

1. "How a Ready claim leaves Ready: as soon as the worker agent begins work, the status changes to In progress. The agent or the coordinator makes that change."
2. "Ready with Pipeline None: nothing happens. A Pipeline is required, so no claim starts."
3. "Ready with Pipeline Worktree: the same as /sc:issue --claim with pipeline worktree."
4. "Ready's role: Ready is NOT a source status for Implement. Ready is the source status for /sc:recommend, which picks the first steps, command and prompt after preflight, exactly as /sc:issue --claim does without --stage. Those steps can include implement but are not limited to it."

Decisions and reasons:

- **D1, Ready acts.** `ALLOWED_STATUSES` gains Ready (last). The claim-time gates (trigger label, `Approved`, assignment, no edit after approval) authorize a run, not the Status. Cost: an assigned, labelled, approved issue sitting in Ready used to be inert and now runs at Worktree, Full and Full Submit.
- **D2, the prompt.** Its own exact pattern (section 3); `PROMPT_PATTERN` is not loosened; no `none` alternative, so a Ready claim at Pipeline None cannot be built.
- **D3, leaving Ready.** The coordinator makes the move: when the agent has begun (it writes `stage.md`) the coordinator runs `advance --from Ready --to "In progress"`, the only added pair of `STAGE_MOVES`; only the coordinator writes to a Project. The step is marked in code and docs as the Ready start move. The `In progress` option exists on Project 2 and the template Project 5 (read 2026-12-02 with `gh project field-list`); if a Project lacks it, `advance` returns `refused:status_option_missing`, the run goes on at Ready and no option is created. No other stepwise move happens (the chain is chosen by `/sc:recommend`). `complete` ends the run at In review: `END_STATUS` gains `Ready` and `In progress`, and `complete` takes `began_at`; without it the five stage runs finish exactly as before, with it (`--began-at ready`) only Ready and In progress are moved. `claim-status` prints `In progress`.
- **D5, Pipelines.** None or empty: `ready_level_none`, a skip with exit 0 and no launch (`audit.REASON_TABLE`, now 77 names). Worktree, Full and Full Submit: the same as `/sc:issue --claim <N> --pipeline <level>` without `--stage`.
- **D6, Ready is not an Implement source.** `IMPLEMENT_SOURCE_STATUSES` is `("Backlog", "In review")`. Effect on issue 891: an item moved Ready to Implement ends `implement_source_invalid` (the recorded Status is Ready) instead of launching, so a person moves it from Backlog or In review; while a Ready run is going the recorded Status is Ready or In progress, so a mid-run move to Implement re-arms nothing and no `continue.md` reaches the running agent. The tests that listed Ready as a source changed with it (`test_predicates.py`, `test_cycle.py`).
- **D6b, the stage word.** `handoff-create` needs a stage, so a claim without `--stage` writes the stage of the first step of the final chain: `/sc:research` gives research; `/sc:brainstorm` and `/sc:design` give spec; `/sc:workflow` gives plan; `/sc:implement` and `/task` give implement; `/sc:troubleshoot` gives debug; any other first command gives plan (`refs/claim.md` Wave 5 step 2).

Stated limits: (a) if the recommended chain at full or full submit already ran `/sc:implement` to completion, a later person's move to Implement ends `blocked` at the tasklist locator (14.7); (b) a failed, blocked or partial Ready run leaves the entry `claimed` and the Status where it is (Ready or In progress), and the watcher does not re-launch it (recovery is the existing reset); (c) after such a run a person's move In progress to Implement ends `implement_source_invalid`, so the person goes through In review or Backlog first; (d) `--began-at ready` rests on the coordinator's run note, so a person's move out of a Ready run to Ready or In progress is completed like the claim's own Status.

> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
