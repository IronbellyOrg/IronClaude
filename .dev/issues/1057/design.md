# Design: the watcher claims a Ready issue with no `--stage` (issue 1057), revision 2

**Type:** component design, spec format. **Date:** 2026-12-02 (revision 2 applies the owner's four answers of 05:59 UTC). **Source:** `.dev/issues/1057/issue-summary.md`, `.dev/issues/1057/accuracy-check.md`.
**Grounding:** graph:unlisted (the session lists no `codegraph_status`, so every lookup ran on Grep and Read). Every `file:line` below was read on 2026-12-02 in this worktree (HEAD 1148b90fa).

## 0. Owner decisions of 2026-12-02 (settled, quoted in the pull request body in these words)

1. "How a Ready claim leaves Ready: as soon as the worker agent begins work, the status changes to In progress. The agent or the coordinator makes that change." (If no `In progress` option exists on the Project, do not create one, say so in the pull request body and keep the move as a clearly marked step.)
2. "Ready with Pipeline None: nothing happens. A Pipeline is required, so no claim starts."
3. "Ready with Pipeline Worktree: the same as /sc:issue --claim with pipeline worktree."
4. "Ready's role: Ready is NOT a source status for Implement. Ready is the source status for /sc:recommend, which picks the first steps, command and prompt after preflight, exactly as /sc:issue --claim does without --stage. Those steps can include implement but are not limited to it." Ready therefore leaves `IMPLEMENT_SOURCE_STATUSES`.
5. Left to this design: the exact no-stage prompt pattern (D2).

Live check of point 1 (read-only, `gh project field-list 2 --owner IronbellyOrg`, 2026-12-02): the Status options of Project 2 (Ironclaude - Development) and of the template Project 5 are `Backlog | Research | Ready | Spec | Plan | Implement | In review | Debug | In progress | Done`. The option `In progress` exists, so nothing has to be created.

## 1. Goal and non-goals

Goal: an issue that is approved, assigned to the watcher's login, carries the trigger label, has a Pipeline of Worktree, Full or Full Submit, and whose one live Project item has Status `Ready` is claimed by the watcher with `/sc:issue --claim <N> --pipeline <level>` and no `--stage`. The claim then lets `/sc:recommend` pick the chain (`refs/claim.md` Wave 5 step 1, lines 102 and 103) and the Pipeline value picks how far the chain runs. When the worker agent begins, the Status moves Ready to In progress; when the run succeeds it moves to In review.

Non-goals: no change to the approval, assignment, label, edit or revalidation checks; no change to the Research, Spec, Plan, Implement and Debug mappings (only the source Statuses of Implement change, D6); no change to `generate.py`; no new Status option on the board.

## 2. What exists today (verified)

| Fact | Where |
|---|---|
| `ALLOWED_STATUSES` is the five stage Statuses; any other Status gives `project_mismatch` | `src/superclaude/cli/issue_watch/predicates.py:321-334` |
| `PROMPT_PATTERN` requires ` --stage (research\|spec\|plan\|implement\|debug)`; `launch_argv` refuses any prompt that does not fullmatch it | `launch.py:33-37`, `:151` |
| `build_claim_prompt` always appends `--stage` and rejects a Status that is not in `STAGE_OF_STATUS` | `launch.py:40-46`, `:121-142` |
| The prompt is built from the item that `_revalidate` re-reads, after Status and Pipeline are compared with the examined ones (a change gives `revalidation_failed`) | `cycle.py:1195-1251`, `:1295-1299` |
| The retry listing re-checks a kept prompt with `PROMPT_PATTERN` | `cycle.py:1637` |
| `_observe` records every Status except Implement, Ready included, as `seen_status` | `cycle.py:1003-1014` |
| `IMPLEMENT_SOURCE_STATUSES = ("Backlog", "Ready", "In review")`; a `claimed` entry re-arms only on an approver's move to Implement | `predicates.py:337-355`, `:371-399`; `cycle.py:1027-1062`, `:1101-1116` |
| Level none or empty Pipeline at Implement ends `implement_level_none` before any launch | `cycle.py:1016-1025` |
| `complete` moves the Status only from an `ALLOWED_STATUSES` value, end Status from `END_STATUS` (all `In review`); another current Status returns `status_moved_by_person` | `issue_pipeline/complete.py:57-65`, `:440-446` |
| `advance` moves only along `STAGE_MOVES`; no pair has Ready or In progress; the target option must exist (`refused:status_option_missing`) | `complete.py:78-89`, `:510-519` |
| `claim-status` prints the Statuses of `ALLOWED_STATUSES` and `IMPLEMENT_SOURCE_STATUSES` and `Done`; any other prints `other` | `issue_pipeline/claim_status.py:29-35` |
| The decision table and section 1 say "Ready triggers nothing" and name Ready as an Implement source | `docs/designs/issue-watcher-status-pipelines.md:9`, `:24`, `:138` |
| With no `--stage` the claim calls `Skill sc-recommend` and writes `next-steps.md` from the recommended chain | `skills/sc-issue-protocol/refs/claim.md:102-103` |

The issue body is out of date on one point: Implement is already on integration (PRs 944 and 946), so this design builds on it.

## 3. Decisions

### D1. Ready is an acting Status (reverses "Ready triggers nothing")

Ready becomes a sixth acting Status. The claim-time gates (trigger label, `Approved` field, assignment to the watcher's login, no edit after approval) authorize a run, not the Status. Cost accepted and stated: before this change an assigned, labelled, approved issue sitting in Ready was inert; after it, it runs at Pipeline Worktree, Full and Full Submit (D5 keeps None inert).

Change: add `"Ready"` to `ALLOWED_STATUSES` (`predicates.py:321`), last in the tuple. `project_check`, `claim_status` and `complete` read this list.

### D2. The no-stage prompt has its own exact pattern (fifth point, left to this design)

Add in `launch.py`:

```
NO_STAGE_PROMPT_PATTERN = ^/sc:issue --claim [1-9][0-9]{0,8} --pipeline (?:worktree|full(?: --submit)?)$
```

No `none` alternative: a Ready claim at Pipeline None never starts (D5), so the prompt for it must not exist and cannot be built. `PROMPT_PATTERN` stays byte for byte as it is, so a stage prompt can never lose its `--stage` and a no-stage prompt can never carry a stray stage word. A function `prompt_allowed(prompt)` returns True when the prompt fullmatches either pattern; `launch_argv` (`launch.py:151`) and the retry listing (`cycle.py:1637`) call it in place of `PROMPT_PATTERN.fullmatch`; `retry_argv` reaches it through `launch_argv`.

`STAGE_OF_STATUS` gets no Ready entry. `build_claim_prompt` keeps its signature: for `status == "Ready"` it returns `/sc:issue --claim <N> --pipeline <level>` with no stage for Worktree, Full and Full Submit, and raises `ValueError` for a Pipeline of None or empty (a Pipeline is required); for the five stage Statuses it is unchanged; any other Status still raises `ValueError`. Its message and docstring name the six Statuses. `PIPELINE_ARGS` is reused (`Full Submit` gives `--pipeline full --submit`).

### D3. How a Ready claim leaves Ready (owner point 1)

- **Start move.** When the launched agent begins work it writes `stage.md` (existing rule: at the start of every stage, `templates/launch-prompt.md` line 26 and design 14.5). The coordinator reads it at its next wake and moves the Status Ready to In progress with `advance --from Ready --to "In progress"`. `STAGE_MOVES` gains exactly one pair, `("Ready", "In progress")`; it is the only new pair, and the advance marker (posted only for moves to Implement) is not involved. Only the coordinator writes to a Project (design 9), so the agent only signals, as it does for every other Status move. This step is **clearly marked** in code and docs as the Ready start move.
- **Option missing.** `advance` already refuses with `refused:status_option_missing` when the target option is absent (`complete.py` `_select`). If a Project has no `In progress` option the move refuses, nothing is created, the run continues at Ready, and `complete` still moves Ready to In review at the end. The live check above shows the option exists on Projects 2 and 5, so the pull request body states: "the option exists; nothing was created".
- **No other stepwise move.** A Ready claim makes no Research, Spec, Plan or Implement move (the chain is chosen by `/sc:recommend`, so its stages are unknown at the start). While the live Status is In progress the stage walk of the wake order does nothing.
- **End Status.** `END_STATUS` gains `"Ready": "In review"` (kept in the same order as `ALLOWED_STATUSES`) and `"In progress": "In review"`. `complete` gets an optional `began_at` argument (CLI flag `--began-at ready`). Without it the compare-and-set accepts exactly the five stage Statuses it accepts today (`STAGE_STATUSES`, a new constant equal to the old `ALLOWED_STATUSES`; `complete.py:443`), so a person's move to Ready or In progress during a Research, Spec, Plan, Implement or Debug run still returns `status_moved_by_person` and is never overwritten. With `--began-at ready` it accepts exactly `Ready` and `In progress`: a Ready claim completes from In progress (the normal case) and from Ready (the start move was refused or has not happened yet). The coordinator passes `--began-at ready` when its run note shows the claim was first observed at Ready. `In progress` is deliberately NOT in `ALLOWED_STATUSES`: an item at In progress never triggers a claim. Failed, blocked and partial outcomes post the comment only and leave the Status where it is.
- **`claim-status`.** `STATUS_WORDS` gains `"In progress"` so the coordinator reads the live Status instead of `other`.
- No change to how the five existing Status runs finish (reviewer finding, closed by `began_at`): `complete.py:17-20` and `:440-445` keep returning `status_moved_by_person` for a person's move to Ready or In progress during those runs, and a test pins it. Stated limit that remains: the coordinator's `--began-at ready` rests on its own run note, so a person's move out of a Ready run to Ready or In progress is completed like the claim's own Status.
- `--stage` of `complete` stays "the last stage of the chain the agent ran".

### D4. Seen-Status recording is unchanged

`_observe` stores Ready (`cycle.py:1007`; `tests/issue_watch/test_record.py:2458` pins it). No change. The stored Ready is what makes a person's move Ready to Implement end `implement_source_invalid` (D6).

### D5. What each Pipeline value does for Ready (owner points 2 and 3)

| Pipeline | Level | Ready claim |
|---|---|---|
| empty, None | none | **Nothing happens: skip with the closed reason `ready_level_none`** before any launch (a skip, exit 0). "A Pipeline is required, so no claim starts." |
| Worktree | worktree | The same as `/sc:issue --claim <N> --pipeline worktree` (no `--stage`): `/sc:recommend` runs, `next-steps.md` has a plan boundary, the agent runs the chain up to the boundary and stops. |
| Full | full | `/sc:issue --claim <N> --pipeline full`: the agent runs every step of the recommended chain, commits nothing, pushes nothing, opens no pull request. |
| Full Submit | full submit | As full, then commits, pushes the feature branch and runs `/sc:pr-submit --monitor 3`. |

Implementation: `_implement_gate` (`cycle.py:1016`) becomes `_status_gate`; it keeps the Implement checks and raises `_Skip("ready_level_none")` for `Ready` at Pipeline `None`, empty or `"None"`, in the same two call sites (`:1113`, `:1168`) and and nowhere else. `_revalidate` needs no Ready check: a Status or Pipeline that changed since examine already ends `revalidation_failed` at `cycle.py:1240-1244`, so a Ready item whose Pipeline became None between examine and launch cannot launch, and its test expects exactly `revalidation_failed`. `ready_level_none` is added to `audit.REASON_TABLE` as `("skip", 0)` beside `implement_level_none` (`audit.py:92`).

### D6. Ready is not an Implement source (owner point 4)

- `IMPLEMENT_SOURCE_STATUSES` becomes `("Backlog", "In review")` (`predicates.py:337`). Ready is the source of `/sc:recommend`, not of Implement; the recommended chain can still contain implement steps.
- **Effect on issue 891 behaviour.** An item moved Ready to Implement is no longer eligible: its recorded Status is Ready, so it ends `implement_source_invalid` (the closed reason already exists). A person who wants Implement moves the item from Backlog or In review. Re-arm of a `claimed` Ready entry works only after the entry's Status was last observed as In review (after `complete`); a move In progress to Implement also ends `implement_source_invalid`.
- Docs and tests that named Ready as an Implement source change with it (section 4 of this design lists them): `docs/designs/issue-watcher-status-pipelines.md` lines 9 and 138 and the section 14 text that says "Backlog, Ready or In review", `tests/issue_watch/test_predicates.py:605-633`, `tests/issue_watch/test_cycle.py:5526`.
- **Mid-run move (reviewer finding F3).** While a Ready run is going, the recorded Status is Ready or In progress, neither of which is an Implement source after this change, so an approver's move to Implement during the run ends `implement_source_invalid` and re-arms nothing, and no second launch or `continue.md` reaches the running agent's worktree. A test pins this.
- The mover check (`implement_mover_check`, PR 946) and the advance-marker check are not touched.
- Stated limit: if the recommended chain at full or full submit already ran `/sc:implement` to completion (the package is in `done/`), a later person's move to Implement ends `blocked` at the tasklist locator (design 14.7). Not changed.
- Stated limit: a failed, blocked or partial Ready run leaves the entry `claimed`; the watcher does not re-launch it. Recovery is the existing reset, as for every other Status.

### D6b. The stage a no-stage claim records (reviewer finding, closed by this design)

`handoff-create --stage <stage>` is required at Worktree, Full and Full Submit (`refs/claim.md:153`); `handoff.py:157-160` and `brief.py:99-100` accept only `GOVERNED_STAGES` (`research`, `spec`, `plan`, `debug`, `implement`); the adoption row, the report directory and the coordinator duties (`WORKER-CONTRACT.md:328` and `:330`, the `Stage:` and `Level:` lines of `next-steps.md`) all key on it, and `issue_pipeline/cli.py:55` silently defaults a missing `--stage` to `plan`. A no-stage claim must therefore write a real stage word instead of an empty one. Rule, in `refs/claim.md` Wave 5 step 2 and Wave 8: for a claim without `--stage`, the `Stage:` line of `next-steps.md` and the `--stage` of `handoff-create` are the stage of the FIRST step of the final chain, by this closed map: `/sc:research` gives `research`; `/sc:brainstorm` and `/sc:design` give `spec`; `/sc:workflow` gives `plan`; `/sc:implement` and `/task` give `implement`; `/sc:troubleshoot` gives `debug`; any other first command gives `plan`. The `Level:` line is written as for a stage claim. The coordinator duties accept a watcher claim that carries no `--stage` in its prompt (the opening sentence of line 328 is amended) and read the stage from `next-steps.md`.

### D7. Skill and docs

- `refs/claim.md` Wave 5 step 1 gets one sentence: a watcher claim of a Ready issue arrives without `--stage` and takes the no-stage path (`Skill sc-recommend`); Wave 5 step 2 and Wave 8 get the D6b first-step-to-stage rule. `templates/launch-prompt.md` already treats `--stage` as optional.
- `src/superclaude/core/WORKER-CONTRACT.md` duties (line 328 on) gain the Ready start move and the rule that the stage walk does nothing while the live Status is Ready or In progress. The opening sentence keeps the substrings `--pipeline <level> --stage <stage>` and `(any level)` that `tests/skills/test_worker_contract.py:3968` pins and adds the Ready alternative beside them; line 4109 of that file pins `[--stage <research|spec|plan|implement|debug>]` and stays valid.
- `docs/designs/issue-watcher-status-pipelines.md` (sections 1, 2, 3, 9, 14.1, 14.2 where they name Ready, and a new 14.11 recording D1 to D6), `docs/designs/issue-watcher.md` (lines 15, 49, 700 and 716: the closed prompt set and its property-test regex now include the no-stage form), `docs/designs/issue-watcher-setup.md` (lines 154 to 156 and 181), `docs/user-guide/orchestrator-mode.md` (line 112), `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (lines 320, 670, 1144, 1429 and 1813): each sentence that says Ready never acts, triggers nothing, or is an Implement source is changed; a sentence that is about something else is left alone.

## 4. Interfaces (exact)

| Symbol | Change |
|---|---|
| `predicates.ALLOWED_STATUSES` | `("Research", "Spec", "Plan", "Implement", "Debug", "Ready")` |
| `predicates.IMPLEMENT_SOURCE_STATUSES` | `("Backlog", "In review")` |
| `launch.NO_STAGE_PROMPT_PATTERN` | new, regex of D2 (no `none` alternative) |
| `launch.prompt_allowed(prompt: object) -> bool` | new; fullmatch of either pattern |
| `launch.build_claim_prompt(n, status, pipeline)` | `status == "Ready"` returns the no-stage form for Worktree, Full, Full Submit; `ValueError` for None or empty; others unchanged |
| `launch.launch_argv` | refuses unless `prompt_allowed(prompt)` |
| `cycle._status_gate` (renamed `_implement_gate`) | adds `ready_level_none`; Implement behaviour unchanged |
| `cycle` retry listing (`:1637`) | uses `launch.prompt_allowed` |
| `audit.REASON_TABLE` | adds `"ready_level_none": ("skip", 0)` |
| `complete.END_STATUS` | adds `"Ready": "In review"` and `"In progress": "In review"` |
| `complete.STAGE_STATUSES` | new constant, the five stage Statuses (the old `ALLOWED_STATUSES`) |
| `complete.complete(..., began_at=None)` and CLI `--began-at ready` | compare-and-set (`:443`) accepts `STAGE_STATUSES` when `began_at` is None and `Ready` or `In progress` when it is `ready` |
| `complete.STAGE_MOVES` | adds `("Ready", "In progress")` only |
| `claim_status.STATUS_WORDS` | adds `"In progress"` |
| `WORKER-CONTRACT.md` duties | Ready start move; stage walk idle while Ready or In progress; a watcher claim without `--stage` is covered (D6b) |
| `refs/claim.md` Wave 5 step 2 and Wave 8 | no-stage claim writes `Stage:` and `--stage` from the first step by the D6b map |

## 5. Tests that must exist or change

- `tests/issue_watch/test_predicates.py:493-496`: remove Ready from the refused list; add Ready accepted; keep Backlog, In progress, In review, Done, None, Triage refused. Lines 605-633 (Implement source tests): the source list becomes Backlog and In review; Ready now gives `implement_source_invalid` when seen; `IMPLEMENT_SOURCE_STATUSES == ("Backlog", "In review")`.
- `tests/issue_watch/test_launch.py`: the row at line 89 (`("Ready", None)` refused) becomes Ready with Worktree, Full and Full Submit accepted (`--pipeline worktree`, `full`, `full --submit`) and Ready with None, empty and `"None"` raising `ValueError`. `test_r23_the_pattern_refuses_extra_text_and_a_submit_without_full` (near line 113) keeps its `PROMPT_PATTERN` rejection of `/sc:issue --claim 9 --pipeline full` but its `launch_argv` raises-`ValueError` assertion (lines 120-123) must change for the no-stage form: pattern rejection stays, launch acceptance of the no-stage prompt moves to a new test. Add: `NO_STAGE_PROMPT_PATTERN` rejects `--stage research`, a trailing space, a newline, `--pipeline none`, `--submit` after `--pipeline worktree` and an extra flag; `launch_argv` accepts both forms and refuses everything else. `tests/commands/test_issue_command.py:139,160` stay valid.
- `tests/issue_watch/test_launch.py:188` lists `/sc:issue --claim 9 --pipeline worktree` as a refused prompt; it moves to the accepted list (the prompt `... --pipeline none` stays refused).
- `tests/issue_watch/test_security_invariants.py:74-78`: `_PROMPT_RE` and the header (lines 5-8) pin the closed set of launch prompts as the stage form only; extend both with the no-stage form. `PROMPT_ATTACKS` (lines 112-113) holds `/sc:issue --claim 9 --pipeline full` and `... --pipeline worktree` and `:539-545` asserts that `launch_argv`, the real launcher and the fake launcher raise for them: those two strings move to an accepted list, every other attack string stays refused, and a new attack list covers `--pipeline none` without `--stage`.
- `tests/issue_watch/test_audit.py`: lines 227-228 assert `len(EXPECTED_NAMES) == 65`, line 231 `len(REASON_TABLE) == 65` and line 232 `list(REASON_TABLE) == EXPECTED_NAMES`; `EXPECTED_TABLE` (line 237) and the "65" in the text at lines 3 and 38 change with them: the new name is added at the position it has in `REASON_TABLE` and every count becomes 66. `docs/designs/issue-watcher-setup.md:380` and `docs/designs/issue-watcher.md:716` quote a name count that was already stale; they are corrected to the real count.
- `tests/issue_pipeline/test_complete.py`, pin of the unchanged five runs: without `--began-at`, a person's move to Ready or In progress returns `status_moved_by_person` and nothing moves (the parametrized case at line 218 that lists `In progress` keeps passing for that reason, and a `Ready` case is added). With `--began-at ready`, Ready and In progress complete to In review and every other Status returns `status_moved_by_person`. `STAGE_MOVES` is pinned at lines 528-541 (`ALLOWED_PAIRS`): the new pair `("Ready", "In progress")` is added there so the parametrized test at line 544 covers it.
- `tests/skills/test_issue_protocol.py`: pin the D6b rule (the first-step to stage map) in `refs/claim.md`.
- `tests/issue_watch/test_cycle.py`: a Ready candidate at Worktree, Full and Full Submit launches with the no-stage prompt; at None and empty Pipeline it ends `ready_level_none` with no launch; a Pipeline changed between examine and launch ends exactly `revalidation_failed` (model: the existing test near line 2893); the parametrized Implement source test near line 5526 drops Ready from the allowed sources and a Ready to Implement case ends `implement_source_invalid`; a `claimed` Ready entry whose Status was last seen In review re-arms on an approver's move to Implement and a non-approver's move ends `implement_mover_unauthorized`; the retry listing builds a retry argv for an `unknown` entry whose kept prompt is the no-stage form.
- `tests/issue_watch/test_audit.py`: the closed reason set includes `ready_level_none`.
- `tests/issue_pipeline/test_complete.py`: line 165 asserts `tuple(complete.END_STATUS) == predicates.ALLOWED_STATUSES`; it becomes `== (*predicates.ALLOWED_STATUSES, "In progress")`. Add: `succeeded` at Ready and at In progress moves to In review and returns `completed`; failed leaves the Status; `advance` Ready to In progress returns `advanced`; `advance` Ready to Research or Implement returns `refused:bad_transition`; a Project without an `In progress` option returns `refused:status_option_missing` and moves nothing.
- `tests/issue_pipeline/test_claim_status.py`: a live Status of In progress prints `In progress`.
- `tests/skills/test_issue_protocol.py` and `tests/skills/test_worker_contract.py`: the added sentences are pinned; the lines 3968 and 4109 pins stay true.
- Regression: the full `tests/issue_watch/`, `tests/issue_pipeline/`, `tests/skills/`, `tests/commands/`, `tests/hooks/test_launch_level_guard.py` and `make verify-sync` stay green.

## 6. Pull request body must state (owner's words)

The four owner decisions of section 0, quoted; the result of the Project check (`In progress` exists, nothing created); the effect of D6 on the Implement tests and on issue 891 (Ready to Implement now ends `implement_source_invalid`); the exact no-stage pattern of D2; and the stated limits of D3 and D6.

## 7. Risks

1. **Wider trigger surface.** Ready is a populated idle column. Mitigation: unchanged claim-time gates; Pipeline None stays inert.
2. **Prompt surface.** The new prompt is built only from an int, a closed Status and a closed Pipeline and must fullmatch an exact pattern before it reaches `--prompt`; no issue text is involved.
3. **Guard coupling.** The launch-level guard has no prompt allow-list, so it needs no change; the level still comes from `--pipeline`.
4. **`complete` guard** stays as strict for the five existing runs as before; the `began_at` argument is the only widening (D3).
5. **Dependency on the coordinator** for the start move: if the coordinator is down the Status stays Ready until `complete` runs; a Ready entry is `claimed`, so the watcher does not claim it twice.

## 8. Files that change

`src/superclaude/cli/issue_watch/predicates.py`, `launch.py`, `cycle.py`, `audit.py`; `src/superclaude/cli/issue_pipeline/complete.py`, `cli.py`, `claim_status.py`; `src/superclaude/core/WORKER-CONTRACT.md`; `src/superclaude/skills/sc-issue-protocol/refs/claim.md`; the docs of D7; the tests of section 5. Any copy of an edited skill or hook file under `plugins/superclaude/` is updated by the repo's existing sync, and `.claude/` copies come only from `make sync-dev` and are never staged.
