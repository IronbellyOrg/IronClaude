# Variant 1 (architect): requirements for issue 772, stage flow, build step, stage-claim check, meaning of Full

Persona: architect. Bias: one source of truth per rule, a data table plus a coupling test wherever a rule is repeated in prose, so the next stage or level is one row, not five edits. Every citation was read in this worktree (HEAD 1148b90fa) unless marked UNVERIFIED. This spec recommends; only the owner answers (a) to (d).

## 1. Facts that correct the inputs

| Claim in the inputs | Current code | Verdict |
|---|---|---|
| The relaunch sentence is gone from `WORKER-CONTRACT.md` | Still there: `src/superclaude/core/WORKER-CONTRACT.md:331` ("a relaunch needs the owner to move the Status back to an allowed value"), pinned by `tests/skills/test_worker_contract.py:3992` | **Wrong in the summary and the seed brief.** Three places hold it: brief, contract, design |
| Brief sentence at line 17 | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:27`; pinned by `tests/issue_pipeline/test_brief.py:313-320` | Moved |
| Design holds it at 66 and 80 | `docs/designs/issue-watcher-status-pipelines.md:66`, `:80` | Still true |
| Four descriptions of Full | Six: `commands/issue.md:43-44`, `skills/sc-issue-protocol/SKILL.md:17`, `templates/launch-prompt.md:36`, design `:19` (table) and `:170` (14.4), `refs/claim.md` Wave 5 steps 2 and 4, `refs/chains.md:31` | More places than reported |
| "The issue watcher always passes `--pipeline none`" | `commands/issue.md:49` says so; `cli/issue_watch/launch.py:64-70,139-141` passes the Pipeline value (`worktree`, `full`, `full --submit`) | **Stale text** in `issue.md:49` |
| Chains exist at full levels | `refs/chains.md:31-39`; `scripts/orca_worktree.py:848-852` picks `planfull`, `implementfull`, `debugfull` | Still true |
| Only Implement re-arms a claimed entry | `cli/issue_watch/cycle.py:1099-1115` (pending skips; claimed skips unless live Status is Implement), `_rearm` at `:1027-1062` | Still true |
| `_RESETTABLE` is abandoned, unknown | `cli/issue_watch/record.py:483`, used at `:749` | Still true |
| Every stage ends In review | `cli/issue_pipeline/complete.py:59-65` | Still true |
| No code reads `next-steps.md` | `orca_worktree.py` `render_prompt` (`:860-928`) reads only the template; `cmd_prompt` (`:931-960`) reads `worktree.json` via `--source` | Still true |

UNVERIFIED: what a real stage claim writes into `next-steps.md` (no sample was read); the Pipeline option text on the Project; whether the coordinator continuation of `WORKER-CONTRACT.md:364` reaches a level `none` worker that already sent `worker_done`.

## 2. Question (a): stage chaining

| Option | What it means | Consequence |
|---|---|---|
| A1 (recommended) Keep code chaining at full and full submit, as built | Chains stay as `refs/chains.md:33-39`: research alone; spec, plan, implement; plan, implement; implement alone; debug alone. At none and worktree each stage runs alone and a person moves the Status. The Status is progress display at full levels (coordinator walks `STAGE_MOVES`, `WORKER-CONTRACT.md:363`) | No code change; one launch per approval; Research and Debug end In review, so a person decides what follows a report or a remediation package |
| A2 Status drives every step | Every stage runs alone at every level; a person's move to the next Status starts it | Needs the re-arm of `cycle.py:1101-1114` extended to all Statuses and the `claimed` handling reworked; more launches, more approvals, reverses issue 891 |
| A3 Extend chains to Research and Debug | Research then Spec; Debug then Plan or Implement at full | Debug at full already leaves a tasklist (`launch-prompt.md:73`); chaining it into `/sc:implement` applies code no person read. Speculative |

Requirements (A1):
- **R-A1.** No change to `cycle.py`, `record.py`, `launch.py` or `STAGE_MOVES`.
- **R-A2.** The chain table has one machine-readable source: a `STAGE_CHAINS` dict in `orca_worktree.py`, next to `STAGES` and `LEVEL_BLOCKS` (`:846-852`), mapping each stage to its command sequence at `worktree` and `full` (see R-C1). Prose in `chains.md`, `claim.md` and `next-steps.md` stays and is held equal by a test.
- **R-A3.** New test in `tests/skills/test_issue_orca_worktree.py`: `STAGE_CHAINS` rows equal the `refs/chains.md` table, reusing the row parse of `tests/skills/test_issue_protocol.py:1375-1386`.

## 3. Question (b): build step

| Option | Consequence |
|---|---|
| B1 (recommended) The Implement stage is the build step; record that and close (b) | Already built: `STAGE_OF_STATUS` (`launch.py:40-46`), `END_STATUS` (`complete.py:63`), `implementfull` and `implementworktree` blocks (`launch-prompt.md:63-67`), the tasklist locator (`claim.md` Wave 5). No code |
| B2 Add a build at level none | Needs an unattended mode for `/sc:implement`; today level none ends `implement_level_none` (`cycle.py:1016-1021`, design 14.3). New feature, its own issue |
| B3 Add a separate Build Status after Implement (gate, commit, PR) | Duplicates the submit block (`launch-prompt.md:41-49`) that Full Submit already runs |

- **R-B1.** No code. The answer is recorded on the issue by the coordinator.

## 4. Question (c): code check of a stage claim's `next-steps.md`

| Option | Where | Consequence |
|---|---|---|
| C1 (recommended) Inside `orca_worktree.py prompt`, before rendering | `cmd_prompt` already runs at claim Wave 5 step 5 with `--stage` and `--source <D>` (`claim.md` Wave 5 step 5; `orca_worktree.py:2107-2118`) | A wrong chain stops the launch prompt from being written, so no agent runs it; no new Wave step; the chain data sits beside `LEVEL_BLOCKS`, which already encodes stage by level |
| C2 New script `scripts/stage_check.py` plus a new Wave 5 step | Separate file | One more step the model can skip; a second copy of stage knowledge in a second script |
| C3 Test only, over a fixture `next-steps.md` | `tests/skills/` | Catches template drift, never a bad real file; no runtime protection |

Shape (C1):
- **R-C1.** Add to `orca_worktree.py` a data table `STAGE_CHAINS` and a pure function `check_next_steps(text: str, stage: str, level: str, submit: bool) -> str | None` returning `None` or one closed reason.
- **R-C2.** Allowed command sequences (first backticked slash command of each numbered step):
  - research: `/sc:research` (both levels).
  - spec: `/sc:design`, or `/sc:brainstorm` then `/sc:design`; at full followed by `/sc:workflow`, `/sc:implement`. Both spec routes stay allowed (brainstorm then design, `claim.md` Wave 5 step 2; `worker-brief.txt:39-41`).
  - plan: `/sc:workflow`; at full followed by `/sc:implement`.
  - implement: `/sc:implement`.
  - debug: `/sc:troubleshoot`, with `--fix` exactly when level is full (`claim.md` Wave 5 step 2; `launch-prompt.md:70,73`).
  - A step that is the criteria append in the closed form of `launch-prompt.md:16` is skipped by the matcher; any other non-slash step fails.
- **R-C3.** Also checked: a `Stage: <stage>` line equal to `--stage`; a `Level:` line equal to `worktree`, `full` or `full --submit`; a `Plan boundary:` line whose number follows `claim.md` Wave 5 step 4 (last step before the first `/sc:implement`, or `before step 1`).
- **R-C4.** Closed reasons: `next_steps_missing`, `stage_line_mismatch`, `level_line_mismatch`, `chain_mismatch`, `fix_flag_mismatch`, `plan_boundary_mismatch`. `cmd_prompt` emits `{"status": "failed", "detail": "next-steps: <reason>"}` and writes nothing. The detail never echoes file text.
- **R-C5.** The check runs only when `--stage` and `--source` are both given and the prompt is not kept (`:937-944`); a manual claim without `--stage` is not checked, because `/sc:recommend` picks its chain (`claim.md` Wave 5 step 1).
- **R-C6.** `claim.md` Wave 5 step 5 gains one sentence: a `failed` prompt with a `next-steps:` detail ends Wave 5 and no handoff is written. UNVERIFIED how the claim treats a failed prompt today; the design must read Wave 7 and 8 first.
- **R-C7.** Tests in `tests/skills/test_issue_orca_worktree.py`: one passing fixture per stage and level (5 x 2, both spec routes), one failing fixture per closed reason, a test that the criteria append is allowed only in its closed form, and a test that a kept prompt is not re-checked.
- Shortcut stated in code: the matcher compares command names and `--fix` only, not every flag; upgrade if a wrong flag ever reaches an agent.

## 5. Question (d): one meaning of Full

| Option | Consequence |
|---|---|
| D1 (recommended) Full = run every step of `next-steps.md` past the plan boundary, `/sc:implement` included when the chain reaches it, no commit, push or PR | Matches what agents actually read (`launch-prompt.md:36`, assembled by code, `orca_worktree.py:906-928`) and `SKILL.md:17`. Text-only change in the design and the command file |
| D2 Full = D1 plus one local commit | Matches design `:19` only; needs the full block rewritten and the launch guard to allow a commit, which `SKILL.md:108` says is never unlocked. Guard change, larger risk |
| D3 Full = past the plan boundary but every stage alone (no chains) | Contradicts A1 and the built chains; only coherent with A2 |

- **R-D1.** The single sentence, stated word for word in `commands/issue.md` (`--pipeline` row), `SKILL.md:17`, `launch-prompt.md:36` (meaning kept, sentence added), design `:19`/`:170`, `claim.md` Wave 5 step 3, `chains.md` "Stage chains by level":
  "Full: the agent runs every step of `next-steps.md` past the plan boundary, including `/sc:implement` when the chain reaches it, and leaves every change unstaged in the worktree, with no commit, push or pull request; Full Submit adds the regression gate, one commit, a push of the feature branch and `/sc:pr-submit --monitor 3`."
- **R-D2.** Name the manual and watcher difference once, in the same places: a manual claim's steps come from the recommended chain (`chains.md:9-16`) and its level may be picked from the issue (`claim.md` Wave 5 step 3); a watcher claim's steps come from the stage table and its level is the Pipeline value (`launch.py:139-141`).
- **R-D3.** Design table row Research (`:19`) loses "one local commit of the report on the issue branch"; its full submit cell becomes "as `full` plus the regression gate, commit, push and `/sc:pr-submit --monitor 3`".
- **R-D4.** `commands/issue.md:49` is corrected: the watcher passes the Pipeline value, `none` only for an empty or `None` Pipeline.
- **R-D5.** New test in `tests/skills/test_issue_protocol.py`: the R-D1 sentence is present in all six files and "one local commit" is absent from them.

## 6. Relaunch sentence, per Status

What happens after the coordinator's move to In review when a person moves the Status:

| Status a person moves to | What happens | Evidence |
|---|---|---|
| Research, Spec, Plan, Debug | The watcher relaunches nothing (`already_dispatched`). At levels worktree and full the coordinator sends that stage's closed command into the existing session | `cycle.py:1101-1112`; `WORKER-CONTRACT.md:364` |
| Implement | An approver's move re-arms the claim after the advance-marker and mover checks; at level none it ends `implement_level_none`; at worktree the coordinator sends `/sc:implement` through `continue.md`; at full the agent runs it | `cycle.py:1016-1021,1027-1062`; `WORKER-CONTRACT.md:365` |
| Ready, Backlog, In progress, Done | Nothing | `WORKER-CONTRACT.md:331` |
| In review | Fails the project check; nothing | `cycle.py:1163-1165` |

- **R-T1.** Replace `worker-brief.txt:27` with: "Relaunch: after the coordinator's move to In review, only an approver's move to Implement re-arms this claim, and at level none it starts nothing; a move back to Research, Spec, Plan or Debug relaunches nothing, and at levels worktree and full the coordinator continues it in the existing session."
- **R-T2.** Replace the last sentence of `WORKER-CONTRACT.md:331` and the matching clauses of design `:66` and `:80` with the same meaning (design `:80` keeps its approval clause).
- **R-T3.** Update together: `test_brief.py:313-320` (pins `Implement`, `relaunches nothing`, stays before the first `Command:`), `test_worker_contract.py:3992` (new contract phrase). Fresh Read of both before editing.

## 7. Worktree with Plan wording

Clash: `launch-prompt.md:29-31` says print `Waiting for approval` and wait; the plan block (`:58`) says stop at the tasklist; the exception (`:33`) says write `result.md` "before you print any wait line" yet "no wait", so whether a wait line is printed is unclear, and the result block (`:76`) says `result.md` is the last step.

- **R-W1.** Replace the plan sentence of `:33` with: "For the stage `plan`, the tasklist package is the last step: write `.dev/issues/<N>/result.md`, print no wait line and end your turn; a move to Implement continues this session through the coordinator."
- **R-W2.** Align design `:197` (M-05 sentence).
- **R-W3.** Update `tests/skills/test_worker_contract.py:4271-4277` and `tests/skills/test_issue_orca_worktree.py:1302-1304` to the new text, and assert "Waiting for approval" is not instructed for the plan stage at level worktree.

## 8. Common requirements

- **R-X1.** Edit only `src/superclaude/` and `docs/`; run `make sync-dev` and `make verify-sync`; never stage `.claude/`. No new `src/superclaude/...` path inside an installed primitive.
- **R-X2.** Spec route stays two-way (design alone, or brainstorm then design) in the check, the brief and the prompt.

## 9. Risks

- The stage check is written against the template, not a real file (UNVERIFIED sample). A real claim that words a step differently fails closed and no agent starts. Mitigation: build the passing fixtures from one real `--stage` claim per stage before merging.
- Six prose copies of Full plus one table can drift again; R-A3 and R-D5 make drift a test failure.
- The R-T1 claim about level none continuation rests on `WORKER-CONTRACT.md:364`, which names "the agent"; whether a level none worker is still there is UNVERIFIED, so the sentence limits the continuation to worktree and full.

## 10. Out of scope

- The ship gate: `GOVERNED_LEVELS_ALLOWED` (`launch.py:49`), `IR7_REFUSE` (`orca_worktree.py:998`) and prerequisites 442, 678, 722 stay as they are.
- Re-arm for Statuses other than Implement; any change to `_RESETTABLE`, `_CLAIMABLE`, `END_STATUS` or `STAGE_MOVES`.
- An unattended `/sc:implement` for level none, a Build Status, chains for Research or Debug.
- The Pipeline option text on the Project, and every GitHub, label or Project write (coordinator only).
- The stale docstring at `launch.py:126` (omits Implement): noted, not fixed here.
- `/sc:implement` and `/task` in this stage.
