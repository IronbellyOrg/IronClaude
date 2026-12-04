# Issue 772 requirements: stage flow, one meaning of Full, and the stage-claim check (variant 2, analyzer)

All paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-772/` (HEAD 1148b90fa). Every cite was read in this session unless marked UNVERIFIED. The owner answers (a) to (d); this spec recommends and decides nothing.

## 1. Fact table: the issue's claims against current code

| # | Claim in the issue | State | Evidence |
|---|---|---|---|
| 1 | No chaining: each stage stands alone | gone | Chains exist at levels full and full submit: research alone; spec, plan, implement; plan, implement; implement alone; debug alone (`skills/sc-issue-protocol/refs/chains.md:31-39`). The agent chains inside one session (`templates/launch-prompt.md:61` planfull). The coordinator only mirrors the Status from `stage.md` (`launch-prompt.md:26`; design `docs/designs/issue-watcher-status-pipelines.md:176-180`). The watcher itself never chains: one launch per approval. |
| 2 | No build step | gone | `Implement` is a fifth stage (`launch.py:40-46`, `complete.py:55,59-65`). At level none it ends `implement_level_none`, because `/sc:implement` has no unattended mode (design `:166`). |
| 3 | Moving the Status back relaunches a claimed issue | changed | A `claimed` entry is skipped as `already_dispatched` unless the live Status is Implement (`cycle.py:1101-1112`); then `_rearm` runs (`cycle.py:1027-1062`, `record.py:758-776`). `_RESETTABLE` is only abandoned and unknown (`record.py:483`), so `reset` cannot free a `claimed` entry. True only for Implement. |
| 4 | The sentence is gone from WORKER-CONTRACT | **changed, the accuracy check is wrong** | It is still in `src/superclaude/core/WORKER-CONTRACT.md:331` (last sentence of "Status to command"; Grep omitted that long line). Pinned by `tests/skills/test_worker_contract.py:3992`. Total: four places, not three. The other three are `cli/issue_pipeline/templates/worker-brief.txt:27`, design `:66` and `:80`. |
| 5 | Ship gate closed | gone | `GOVERNED_LEVELS_ALLOWED = True` (`launch.py:49`); `level_gated` skip remains for the False case (`cycle.py:1171-1176`). |
| 6 | End Status table lacks Implement | gone | Five rows, all In review (`complete.py:59-65`). |
| 7 | Full is described four ways | still true (really five) | See section 2. The fifth is `SKILL.md` ("`full` also implements without a commit or a push", pinned at `tests/skills/test_issue_protocol.py:1026`). |
| 8 | No code check of a stage claim's `next-steps.md` | still true | No script in `skills/sc-issue-protocol/scripts/` mentions next-steps (grep count 0). `cli/issue_pipeline` only passes it through and hashes it (`cli.py:189,227`, `handoff.py:65`). `render_prompt` renders from the template alone (`orca_worktree.py:860-928`). |
| 9 | Worktree vs Plan wording clash in the launch prompt | changed, remainder UNVERIFIED | `launch-prompt.md:33` now has a "Two exceptions" sentence for plan and implement. Whether a clash remains (worktree block `:29-31` waits for approval; plan block `:58` stops at the tasklist) was not re-derived from the original issue text. |
| 10 | (new) `issue.md` says the watcher always passes `--pipeline none` | wrong | `commands/issue.md:49` says so; `launch.py:64-70,139-142` passes none, worktree, full or full --submit from the Project's Pipeline. |

## 2. Root causes

**Why four (five) descriptions of Full.** There is no single source. Each place was written when its author last touched the pipeline, and no test compares them:
- Design table (`design:19`): Full = worktree "plus one local commit". This is the oldest text (decision table of the first design) and is the only one that says it.
- Launch prompt (`launch-prompt.md:36`): Full = every step, nothing staged, no commit, no push, no PR. This is the text the agent obeys; `worker-brief.txt:22` agrees (`Local commit: not authorized`).
- `commands/issue.md:43-45`: Full = agent in worktree; only `--submit` commits and pushes.
- `refs/claim.md:103` and `chains.md:31`: Full = the chain, which reaches `/sc:implement`.
The chain tests pin the chain sentence in three files (`test_issue_protocol.py:1365-1386`) and the `SKILL.md` phrase (`:1026`), but nothing pins the commit rule. So the design's "one local commit" survived unchallenged. The one wrong text is the design; the other four describe different facets of the same behavior.

**Why the relaunch sentence is wrong.** It was written when In review was the only exit and every Status relaunched through `reset`/project check (design `:80`). Issue 891 added a per-Status re-arm for Implement only (`cycle.py:1101-1112`) but updated the Implement paths, not the generic sentence. Two tests then froze the old wording (`test_brief.py:30,313-318`, `test_worker_contract.py:3992`), so a correct edit fails CI until both move together. The sentence is also a half-truth: In review does fail `project_check` (design `:80`), but the real blocker for Research, Spec, Plan and Debug is the `claimed` entry, which nothing but Implement clears.

**Why stage-claim is "only the stage command" prose.** The chain is written into `next-steps.md` by the claim's orchestrator model (`claim.md:103`), while the code that exists around it never opens the file: `orca_worktree.py` renders only the template, and `handoff-create` only stores a hash. The rule "a stage claim runs only its chain" therefore lives in four places of English (`claim.md:103`, `chains.md:31`, `next-steps.md` template line 6, the stage blocks in `launch-prompt.md`) and is tested only as sentence presence, never as the content of a generated file.

## 3. Owner questions

### (a) Does Status movement only display progress, or does it drive chaining?

Fact: neither alone. The agent chains inside its session; the coordinator mirrors Status from `stage.md` (`design:176-180`, `advance` along `STAGE_MOVES`, `complete.py:78-89`). Chaining happens only at full and full submit.

Options:
1. Keep as is: chaining at full levels, Status is a mirror. Cost: none.
2. Make Status movement trigger the next stage through the watcher (a person moves to Plan, watcher launches). Already true for first claims; not for a `claimed` entry except Implement.
3. Extend re-arm to Research, Spec, Plan and Debug. Needs new actor checks (design `:159` says these Statuses are not checked for who moved them) and a day-cap review.

**Recommended: option 1**, plus state it in one sentence in design section 14. Consequence: a person who wants a second run of Research, Spec, Plan or Debug on a claimed issue must start a new claim manually; the docs must say so (see (b) wording).

Requirements:
- A1. Design `:170` (section 14.4) gains one sentence: "Status moves mirror progress; only the agent's chain starts the next stage; the watcher launches once per approval, and re-arms only for Implement." Test: `tests/skills/test_issue_protocol.py` new test asserting that sentence in the design.
- A2. No code change in `cycle.py` or `record.py`. Test: existing re-arm tests unchanged; a new test (or an existing one confirmed) asserts a `claimed` entry with live Status Plan ends `already_dispatched` (`cycle.py:1111-1112`). Find the file with a Grep before writing it; UNVERIFIED which test file holds the re-arm cases.

### (b) Does the Implement stage already answer "should a build step exist"?

Fact: yes, as a stage; level none has none by design (design `:166`, `implement.md` has no `--unattended`).

Options: 1. Treat the question as answered (Implement stage plus chains). 2. Add an unattended mode to `/sc:implement` so level none can build. 3. Add a separate build command. Options 2 and 3 are new features outside this issue.

**Recommended: option 1.** Consequence: level none stays "no build"; the issue asks for nothing more once its text is corrected.

Per-Status relaunch wording (the fix the issue asks for). Replace the generic sentence with this one text, identical in the four places:
- Implement: "After the coordinator moves an issue to In review, a person's move back to Implement starts a new run (the claimed entry is re-armed)."
- Research, Spec, Plan, Debug: "After In review, moving the Status back to Research, Spec, Plan or Debug does not start a new run, because the claimed entry stays; start a new claim by hand."
Requirements:
- B1. Edit `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:27` (brief rows are level none, where Implement has no row, so the brief text may carry only the second sentence plus "In review fails the project check"); keep exactly one `Relaunch:` line containing `In review` and the phrase the test requires. Update `tests/issue_pipeline/test_brief.py:30` fixture copy and `:313-318` assertion together.
- B2. Edit `src/superclaude/core/WORKER-CONTRACT.md:331`; update `tests/skills/test_worker_contract.py:3992`. Re-read both before editing (the contract line is long).
- B3. Edit design `:66` and `:80`. Test: `test_issue_protocol.py` new test asserting the old phrase "a relaunch needs the owner to move the Status back to an allowed value" appears in none of the four files.
- B4. After edits run `make sync-dev` then `make verify-sync`; stage `src/` only.

### (c) Where should the stage-claim check sit?

Options:
1. Test only: render a `next-steps.md` fixture and assert the chain. Cheap but never sees a real claim's file.
2. A subcommand in `orca_worktree.py`: that script already renders the prompt for a stage but never reads `next-steps.md`, and its docstring says it commits nothing (`orca_worktree.py:35`). A third job there widens it.
3. A pure function in a new module `src/superclaude/cli/issue_pipeline/stage_steps.py`, called by `handoff-create` (`cli.py:189-227`, which already receives `--stage`, `--level` and `--next-steps`). It reads the file text, extracts the `Stage:`, `Level:` and the command lines, and compares them with the `chains.md` table.

**Recommended: option 3, with option 1's fixtures as its tests.** Reason: `handoff-create` is the one choke point every worktree, full and full-submit claim passes, and the file is already being hashed there. The Spec route stays allowed: for stage spec both `/sc:design` alone and `/sc:brainstorm` then `/sc:design` pass (`claim.md:103`, `worker-brief.txt:37-41`). Level none writes no handoff (`WORKER-CONTRACT.md:330`), so it is covered by the fixture tests only; say so.

Requirements:
- C1. New `src/superclaude/cli/issue_pipeline/stage_steps.py` exposing `check(text, stage, level) -> str | None` (None = ok, else one closed reason word). It checks: `Stage:` and `Level:` lines equal the arguments; at none and worktree the command lines are the stage's own command only; at full and full submit the commands equal the chain for the stage (table in `chains.md:33-39`); `/sc:implement` or `/task` appear only for stage implement or a chain reaching it; the criteria `append` step after a `/sc:design` step is allowed (`chains.md:18`).
- C2. `handoff-create` calls it when `--stage` is given; a non-None reason refuses with outcome not `ready`. Exact failure code is the implementer's choice (UNVERIFIED how `cli.py` reports refusals; read it first).
- C3. New `tests/issue_pipeline/test_stage_steps.py`: 5 stages by 4 levels accepted from rendered fixtures; spec brainstorm route accepted; one negative per rule (extra `/sc:implement` at plan/worktree; missing plan step in spec/full; wrong Level line).
- C4. The fixtures are built from `templates/next-steps.md` with the chain table, not copied from the code under test. UNVERIFIED: what a real stage claim writes; the first fixture must be checked against one real claim's file when one exists.
- C5. The existing sentence-presence tests (`test_issue_protocol.py:1365-1394`) stay.

### (d) Which meaning of Full?

Options: 1. No commit (launch prompt, brief, `issue.md:44`, `SKILL.md`). 2. One local commit (design `:19` only). 3. "Implements" (claim, chains).

**Recommended: one sentence combining 1 and 3**, because 1 and 3 are not rivals: "Full runs every step of the stage's chain, including `/sc:implement` where the chain reaches it, leaves the changes in the working tree, and makes no commit, push or pull request; Full Submit adds the commit, push and `/sc:pr-submit --monitor 3`." Option 2 would contradict `launch-prompt.md:36` and `worker-brief.txt:22`, which the agent actually obeys, and would need a new authorization (WC-9 local commit). Manual vs watcher difference to name: a manual claim without `--stage` follows the `/sc:recommend` chain and may pick the level from the issue (`issue.md:43`, `claim.md:104`); a watcher claim always has `--stage` and takes the level from the Pipeline field (`launch.py:139-142`).

Requirements:
- D1. Put the sentence above verbatim in: `src/superclaude/commands/issue.md` (the `--pipeline` row, `:43`), design table `:19` (replace "plus one local commit"), `refs/claim.md` Wave 5 (`:103`), `refs/chains.md:31`, `templates/launch-prompt.md:36` (already equivalent; keep) and `SKILL.md`.
- D2. Fix `commands/issue.md:49`: the watcher passes the level of the Pipeline field, not always `none`.
- D3. New test in `tests/skills/test_issue_protocol.py`: the Full sentence appears identically in the files listed, and the string "one local commit" appears in none of them.
- D4. UNVERIFIED: the option text of the Pipeline field on the Project (not readable offline). D1 does not depend on it.

## 4. Risks

- Two tests freeze wording (`test_brief.py:313`, `test_worker_contract.py:3992`); a one-sided edit fails CI. B1 and B2 change code and test together.
- `WORKER-CONTRACT.md:338` still refuses level full-submit at H3 until amendment A5 is approved. The Full Submit half of D1 describes intended behavior; it must not claim the coordinator starts it today. UNVERIFIED whether A5 has since been approved.
- A check at `handoff-create` (C2) could refuse real claims whose model-written file differs cosmetically. Mitigation: C1 compares command names and order only, not flags.
- Edits are under `src/superclaude/`; never stage `.claude/`; no `src/superclaude/` path inside installed primitives.

## 5. Out of scope

- The ship gate constant `GOVERNED_LEVELS_ALLOWED` (`launch.py:49`) and its prerequisites (issues 442, 678, 722) stay unchanged.
- Re-arm for Research, Spec, Plan and Debug; an unattended `/sc:implement`; any new build command.
- GitHub writes, labels, Project changes: the coordinator only.
- `/sc:implement` and `/task` are not run in this stage.
