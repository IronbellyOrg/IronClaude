# Design: the watcher claims a Ready issue with no `--stage` (issue 1057)

**Type:** component design, spec format. **Date:** 2026-12-02. **Source:** `.dev/issues/1057/issue-summary.md`, `.dev/issues/1057/accuracy-check.md`.
**Grounding:** graph:unlisted (the session lists only `codegraph_search` and `codegraph_node`, no `codegraph_status`, so every lookup ran on Grep and Read). Every `file:line` below was read on 2026-12-02 in this worktree (HEAD 1148b90fa).

## 1. Goal and non-goals

Goal: an issue that is approved, assigned to the watcher's login, carries the trigger label, and whose one live Project item has Status `Ready` is claimed by the watcher with `/sc:issue --claim <N> --pipeline <level>` and no `--stage`. The claim then lets `/sc:recommend` pick the chain (`refs/claim.md` Wave 5 step 1, lines 102 and 103) and the Pipeline value picks how far the chain runs.

Non-goals: no change to the approval, assignment, label, edit or revalidation checks; no change to the Research, Spec, Plan, Implement and Debug mappings; no change to `generate.py`; no new Status on the board.

## 2. What exists today (verified)

| Fact | Where |
|---|---|
| `ALLOWED_STATUSES` is the five stage Statuses; any other Status gives `project_mismatch` | `src/superclaude/cli/issue_watch/predicates.py:321-334` |
| `PROMPT_PATTERN` requires ` --stage (research\|spec\|plan\|implement\|debug)`; `launch_argv` refuses any prompt that does not fullmatch it | `launch.py:33-37`, `:151` |
| `build_claim_prompt` always appends `--stage` and rejects a Status that is not in `STAGE_OF_STATUS` | `launch.py:40-46`, `:121-142` |
| The prompt is built from the item that `_revalidate` re-reads, after the Status and Pipeline are compared with the examined ones | `cycle.py:1195-1251`, `:1295-1299` |
| The retry listing re-checks a kept prompt with `PROMPT_PATTERN` | `cycle.py:1637` |
| `_observe` already records every Status except Implement, Ready included, as `seen_status` | `cycle.py:1003-1014` |
| Implement is eligible only from Backlog, Ready or In review; a `claimed` entry re-arms only on an approver's move to Implement | `predicates.py:337-355`, `:371-399`; `cycle.py:1027-1062`, `:1101-1116` |
| Level none or empty Pipeline at Implement ends `implement_level_none` before any launch | `cycle.py:1016-1025` |
| `complete` moves the Status only from an `ALLOWED_STATUSES` value, end Status from `END_STATUS` (all `In review`); another current Status returns `status_moved_by_person` | `issue_pipeline/complete.py:57-65`, `:440-446` |
| `advance` moves only along `STAGE_MOVES`; no pair has Ready | `complete.py:78-89`, `:510-519` |
| `claim-status` already prints Ready (it unions `ALLOWED_STATUSES` with the Implement source Statuses) | `issue_pipeline/claim_status.py:29-35` |
| The decision table and section 1 say "Ready triggers nothing" | `docs/designs/issue-watcher-status-pipelines.md:9`, `:24` |
| With no `--stage` the claim calls `Skill sc-recommend` and writes `next-steps.md` from the recommended chain | `skills/sc-issue-protocol/refs/claim.md:102-103` |

The issue body is out of date on one point: Implement is already on integration (PRs 944 and 946), so this design builds on it.

## 3. Decisions

### D1. Ready reverses the rule "Ready triggers nothing"

Ready becomes a sixth acting Status. Reason: the owner asked for it in the issue, and the claim-time gates (trigger label, `Approved` field, assignment to the watcher's login, no edit after approval) are what authorize a run, not the Status. Ready is also the board's "approved to start, no stage chosen" column, which is exactly what the recommend chain is for.

Cost accepted and stated: before this change an assigned, labelled, approved issue sitting in Ready was inert; after it, it runs. The mitigation is unchanged gating (all gates of `_revalidate` still run) and level none staying inert (D5).

Change: add `"Ready"` to `ALLOWED_STATUSES` (`predicates.py:321`). One list drives `project_check`, `claim_status`, and `complete`, so every consumer picks it up. No other list gains Ready: `IMPLEMENT_SOURCE_STATUSES` already holds it.

### D2. The no-stage prompt has its own exact pattern; the stage pattern is not loosened

Add in `launch.py`:

```
NO_STAGE_PROMPT_PATTERN = ^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:none|worktree|full(?: --submit)?)$
```

`PROMPT_PATTERN` stays byte for byte as it is, so a stage prompt can never lose its `--stage` and a no-stage prompt can never carry a stray stage word. A small function `prompt_allowed(prompt)` returns True when the prompt fullmatches either pattern; `launch_argv` (`launch.py:151`) and the retry listing (`cycle.py:1637`) call it in place of `PROMPT_PATTERN.fullmatch`. `retry_argv` reaches the same check through `launch_argv`.

`STAGE_OF_STATUS` gets no Ready entry (Ready has no stage word). `build_claim_prompt` keeps its signature: for `status == "Ready"` it returns `/sc:issue --claim <N> --pipeline <level>` with no stage; for the five stage Statuses it is unchanged; any other Status still raises `ValueError`. Its message and docstring name the six Statuses. `PIPELINE_ARGS` is reused, so `Full Submit` gives `--pipeline full --submit`.

### D3. Completion and Status movement for a Ready claim

- **End Status:** `END_STATUS["Ready"] = "In review"` (`complete.py:59`), the owner's rule that every pipeline ends at In review (decision of 2026-11-19, table in `docs/designs/issue-watcher-status-pipelines.md` section 2). Because Ready is now in `ALLOWED_STATUSES`, `complete` moves a Ready item to In review on `succeeded` instead of returning `status_moved_by_person` (`complete.py:443`). Failed, blocked and partial still post the comment only and leave Ready.
- **No stepwise movement while a Ready claim runs.** `STAGE_MOVES` gets no pair that starts at Ready. The recommended chain is chosen by `/sc:recommend`, so the stages the agent passes through (`stage.md` words) are not known when the claim starts, and a Ready to Implement move would put an automated move into the re-arm path of D6. The Status therefore stays Ready until `complete` moves it to In review. `advance` called with `from=Ready` already returns `refused:bad_transition` (`complete.py:510`); the coordinator duties (`WORKER-CONTRACT.md`, section "Issue pipeline duties", line 328 on) gain one sentence: when the live Status is Ready the stage walk of the wake order does nothing, and `complete` is the only move.
- `--stage` of `complete` stays "the last stage of the chain the agent ran" (design 14.5), so a Ready run's result comment is keyed by a real stage word.

### D4. Seen-Status recording is unchanged

`_observe` already stores Ready (`cycle.py:1007`; `tests/issue_watch/test_record.py:2458` pins it). No change. The record is what lets a later person's move from Ready to Implement qualify as a source Status.

### D5. What each Pipeline value does for Ready

| Pipeline | Level | Ready claim |
|---|---|---|
| empty, None | none | **Skipped with the closed reason `ready_level_none`** before any launch (a skip, exit 0). Level none has no agent, only the coordinator's worker from a per-Status brief row; there is no row for a chain nobody has chosen yet, and the recommended chain may reach `/sc:implement`, which has no unattended mode (design 14.3). This mirrors `implement_level_none`. |
| Worktree | worktree | Claim runs `/sc:recommend`, writes `next-steps.md` with a plan boundary; the agent runs the chain up to the boundary and stops. |
| Full | full | Agent runs every step of the recommended chain, commits nothing, pushes nothing, opens no pull request. |
| Full Submit | full submit | As full, then commits, pushes the feature branch and runs `/sc:pr-submit --monitor 3`. |

Implementation: `_implement_gate` (`cycle.py:1016`) becomes a general gate named `_status_gate` that raises `_Skip("ready_level_none")` for `Ready` at Pipeline `None` or empty, in the same two call sites (`:1113`, `:1168`) and, because a Pipeline moved between examine and launch must not slip through, `_revalidate` re-applies it to the re-read item next to `implement_source_check` (`cycle.py:1245-1250`). `ready_level_none` is added to `audit.REASON_TABLE` as `("skip", 0)` beside `implement_level_none` (`audit.py:92`).

### D6. Interaction with Ready being a source Status of Implement

- A Ready claim ends as a `claimed` entry like any other claim, and a `claimed` entry is re-armed only by an approver's move to Implement (`cycle.py:1101-1116`, `_rearm`). The mover check (`implement_mover_check`, PR 946) is not touched, so the follow-up protection holds: a non-approver's move out of Ready cannot re-arm, and neither can the coordinator's.
- While the claim runs the Status stays Ready (D3), so no Ready to Implement move happens during a run and the `implement_coordinator_move` path is not entered by this feature.
- After a successful run the Status is In review, itself a source Status, so a person's later move to Implement is still eligible.
- Stated limit: if the recommended chain at full or full submit already ran `/sc:implement` to completion (the package is in `done/`), a later person's move to Implement ends `blocked` at the tasklist locator (design 14.7, "finished plan"). Not changed.
- Stated limit: a failed, blocked or partial Ready run leaves the Status at Ready and the entry `claimed`; the watcher does not re-launch it (state `claimed` stays `already_dispatched`). Recovery is the existing reset, as for every other Status.

### D7. Skill and docs

- `refs/claim.md` Wave 5 step 1 already covers the no-stage path; no wording change is needed there beyond one sentence that a watcher Ready claim takes this path.
- `templates/launch-prompt.md` already treats `--stage` as optional; its `stage.md` line is unchanged.
- `docs/designs/issue-watcher-status-pipelines.md`: section 1 sentence, the Ready row of the table in section 2, section 3 (the second pattern and the no-stage prompt row), section 9 (end Status table has six keys), and a new subsection 14.11 recording D1 to D6. `docs/designs/issue-watcher.md` is changed only where it repeats "Ready triggers nothing".

## 4. Interfaces (exact)

| Symbol | Change |
|---|---|
| `predicates.ALLOWED_STATUSES` | `("Research", "Spec", "Plan", "Implement", "Debug", "Ready")` |
| `launch.NO_STAGE_PROMPT_PATTERN` | new, regex above |
| `launch.prompt_allowed(prompt: object) -> bool` | new; fullmatch of either pattern |
| `launch.build_claim_prompt(n, status, pipeline)` | `status == "Ready"` returns the no-stage form; others unchanged |
| `launch.launch_argv` | refuses with `not prompt_allowed(prompt)` |
| `cycle._status_gate` (renamed `_implement_gate`) | adds `ready_level_none`; Implement behaviour unchanged |
| `cycle._revalidate` | re-applies the Ready level check |
| `cycle` retry listing (`:1637`) | uses `launch.prompt_allowed` |
| `audit.REASON_TABLE` | adds `"ready_level_none": ("skip", 0)` |
| `complete.END_STATUS` | adds `"Ready": "In review"` |
| `complete.STAGE_MOVES` | unchanged (no pair from Ready) |
| `claim_status.STATUS_WORDS` | unchanged (Ready already printed) |
| `WORKER-CONTRACT.md` duties | one sentence for D3 |

## 5. Tests that must exist or change

- `tests/issue_watch/test_predicates.py:493-496`: the parametrized "Ready refuses" list loses Ready; add Ready accepted and a still-refused list (Backlog, In progress, In review, Done, None, Triage).
- `tests/issue_watch/test_launch.py:89`: the `("Ready", None)` refusal row becomes a no-stage prompt row for each of the four Pipeline values; add: `PROMPT_PATTERN` still rejects a prompt without `--stage`; `NO_STAGE_PROMPT_PATTERN` rejects `--stage research`, a trailing space, a newline, `--submit` after `--pipeline none` and an extra flag; `launch_argv` accepts both forms and refuses everything else.
- `tests/issue_watch/test_cycle.py`: a Ready candidate launches with the no-stage prompt at Worktree, Full and Full Submit; ends `ready_level_none` at None and empty; Pipeline changed between examine and launch is `revalidation_failed`; a claimed Ready entry stays `already_dispatched` until an approver's move to Implement re-arms it (reuse the case at `:5526`); a non-approver's move is `implement_mover_unauthorized`.
- `tests/issue_watch/test_audit.py`: the closed reason set includes `ready_level_none`.
- `tests/issue_pipeline/test_complete.py`: `succeeded` at Ready moves to In review; failed leaves Ready; `advance` from Ready is `refused:bad_transition`.
- `tests/skills/test_issue_protocol.py` and `tests/skills/test_worker_contract.py`: the added sentences are pinned; every existing test that quotes "Ready triggers nothing" is updated with the doc.
- Regression: the full `tests/issue_watch/`, `tests/issue_pipeline/`, `tests/hooks/test_launch_level_guard.py` and `make verify-sync` stay green.

## 6. Risks

1. **Wider trigger surface.** Ready is the most populated idle column. Mitigation: unchanged claim-time gates and level none staying inert; the owner opts an issue in with label, `Approved` and assignment.
2. **Prompt injection surface.** The new prompt is built only from an int, a closed Status and a closed Pipeline, and must fullmatch an exact pattern before it reaches `--prompt`; no issue text is involved.
3. **Guard coupling.** The launch-level guard has no prompt allow-list (`grep stage` in `launch-level-guard.sh` finds only a comment at line 456), so it needs no change; the claim's level still comes from `--pipeline`.
4. **Unrecoverable Ready failure.** See the second stated limit in D6.

## 7. Files that change

`src/superclaude/cli/issue_watch/predicates.py`, `launch.py`, `cycle.py`, `audit.py`; `src/superclaude/cli/issue_pipeline/complete.py`; `src/superclaude/core/WORKER-CONTRACT.md`; `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (one sentence); `docs/designs/issue-watcher-status-pipelines.md`, `docs/designs/issue-watcher.md`; the tests listed in section 5. The plugin mirror under `plugins/superclaude/` is updated by the repo's existing sync, and `.claude/` copies come only from `make sync-dev` and are never staged.
