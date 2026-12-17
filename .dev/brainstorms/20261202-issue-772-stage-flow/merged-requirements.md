---
adversarial_status: partial
convergence_score: 0.917
convergence_note: "22 of 24 diff points agreed; blocked by two HIGH-severity unaddressed invariants (INV-003, INV-019), written into the spec as R-C13 and R-D7 and marked NOT DEBATED"
unresolved_conflicts: [C-012, A-001]
---

<!-- Provenance: produced by /sc:adversarial, base Variant 1 (opus:architect), merge date 2026-12-02 -->

# Issue 772 requirements: stage flow through the issue watcher, the build step, the stage-claim check and one meaning of Full

<!-- Source: Base (original, modified): intro kept; label rules and the stated assumption added so the merged references stay unambiguous -->
Base persona: architect (one source of truth per rule, a data table plus a coupling test wherever a rule is repeated in prose). Every citation was read in this worktree (HEAD 1148b90fa) by an advocate, the invariant probe or this merge, unless marked UNVERIFIED. This spec recommends; only the owner answers questions (a) to (d) (section 11).

Labels: `R-...` are requirements of this spec; `INV-...` are rows of the invariant probe; `C-0nn`, `X-0nn` and `A-0nn` are debate diff points; `C1` to `C12` are changes of the refactoring plan and appear only in provenance tags. Owner options are labelled a1 to d3 so they cannot be read as plan changes.

Stated assumption: no real stage claim's `next-steps.md` was read by any advocate, by the probe or by this merge. Every rule of the check in section 4 is written against `templates/next-steps.md` and `refs/claim.md` Wave 5.

## 1. Facts that correct the inputs

<!-- Source: Base (original, modified): table extended per Change #C1 with the places found by Variant 2, Variant 3 and the invariant probe (INV-016, INV-017, INV-018, INV-021) -->

| Claim in the inputs | Current code | Verdict |
|---|---|---|
| The relaunch sentence is gone from `WORKER-CONTRACT.md` | Still at `src/superclaude/core/WORKER-CONTRACT.md:331` ("a relaunch needs the owner to move the Status back to an allowed value"), pinned by `tests/skills/test_worker_contract.py:3992`. It is in exactly four places: `worker-brief.txt:27`, `WORKER-CONTRACT.md:331`, design `:66` and `:80`; no other site holds it (INV-021) | **Wrong in the issue summary and the seed brief** |
| Brief sentence at line 17 | `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:27`; pinned by `tests/issue_pipeline/test_brief.py:30` (fixture copy) and `:313-320` | Moved |
| Design holds it at 66 and 80 | `docs/designs/issue-watcher-status-pipelines.md:66`, `:80` | Still true |
| Four descriptions of Full | Many more: `commands/issue.md:43-44`; `skills/sc-issue-protocol/SKILL.md:17` (pinned literal at `tests/skills/test_issue_protocol.py:1026`); `templates/launch-prompt.md:36`; design `:19` (table) and `:170` (14.4); `refs/claim.md` Wave 5 steps 2 and 4 and `:183`; `refs/chains.md:31`; `src/superclaude/core/HOW-WE-WORK.md:301` and its required byte-copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`; `docs/user-guide/commands.md:330,338`; `docs/designs/sc-issue-command.md:44`; `docs/designs/sc-issue-claim-pipeline-flag.md:45,162,232` (INV-017) | More places than reported |
| Full Submit is described consistently | Design `:22` and `:23` say Full Submit is "as `full` plus push and `/sc:pr-submit`", with no regression gate and no commit (INV-018) | Incomplete |
| "The issue watcher always passes `--pipeline none`" | `commands/issue.md:49` says so, pinned by `tests/commands/test_issue_command.py:251`; `cli/issue_watch/launch.py:64-70,139-142` passes the Pipeline value. The same stale claim sits in `docs/designs/sc-issue-claim-pipeline-flag.md:21,43,45,66,78,87`, `docs/designs/sc-issue-command.md:44,66,68` and `docs/user-guide/commands.md:330` (INV-016) | **Stale text in four files** |
| Chains exist at full levels | `refs/chains.md:31-39`; `scripts/orca_worktree.py:848-852` picks `planfull`, `implementfull`, `debugfull` | Still true |
| Only Implement re-arms a claimed entry | `cli/issue_watch/cycle.py:1099-1115` (claimed skips unless live Status is Implement), `_rearm` at `:1027-1062` | Still true |
| `_RESETTABLE` is abandoned, unknown | `cli/issue_watch/record.py:483`, used at `:749` | Still true |
| Every stage ends In review | `cli/issue_pipeline/complete.py:59-65` | Still true |
| No code reads `next-steps.md` | `orca_worktree.py` `render_prompt` (`:860-928`) reads only the template; `cmd_prompt` (`:931-960`) reads `worktree.json`; `handoff-create` only hashes the file (`cli.py:150-163`) | Still true |

UNVERIFIED: what a real stage claim writes into `next-steps.md` (no sample was read); the Pipeline option text on the Project; whether a level `none` worker is still live after `worker_done`, which the continuation rule of `WORKER-CONTRACT.md:364` would need; what a re-armed Implement claim starts at a governed level when the earlier handoff is already `settled` (`claim.md:172` covers only an open handoff; adoption is keyed by issue and stage, `WORKER-CONTRACT.md:341`).

### 1.1 Root causes

<!-- Source: Variant 2 (sonnet:analyzer), Section 2, merged per Change #C1 -->

- **Why Full has many descriptions.** There is no single source. Each place was written when its author last touched the pipeline, and no test compares them. The chain tests pin the chain sentence (`test_issue_protocol.py:1365-1386`) and the `SKILL.md` phrase (`:1026`), but nothing pins the commit rule, so the design's "one local commit" (`:19`) survived unchallenged. The text the agent obeys is `launch-prompt.md:36`, and `worker-brief.txt:22` agrees with it (`Local commit: not authorized`).
- **Why the relaunch sentence is wrong.** It was written when every Status relaunched through `reset` or the project check (design `:80`). Issue 891 added an Implement-only re-arm (`cycle.py:1101-1112`) but did not update the generic sentence, and two tests froze the old wording (`test_brief.py:30,313-320`, `test_worker_contract.py:3992`), so a correct one-sided edit fails CI.
- **Why a stage claim is "only the stage command" in prose.** The claim's model writes the chain into `next-steps.md` (`claim.md:103`), and the code around it never opens the file. The rule lives in four English places (`claim.md:103`, `chains.md:31`, `templates/next-steps.md:6`, the stage blocks of `launch-prompt.md`) and is tested only as sentence presence, never against a generated file.

## 2. Question (a): stage chaining

<!-- Source: Base (original, modified): chain table moved out of orca_worktree.py, design sentence and named pins added per Change #C2 (sources Variant 2 A1/A2, Variant 3 A1/A2) -->

Recommendation: option a1, keep as built (options and their effects in section 11). Chains stay as `refs/chains.md:33-39`: research alone; spec, plan, implement; plan, implement; implement alone; debug alone. At levels none and worktree each stage runs alone and a person moves the Status.

- **R-A1.** No change to `cycle.py`, `record.py`, `launch.py` or `STAGE_MOVES`.
- **R-A2.** The chain table has one machine-readable source, `STAGE_CHAINS` in the package module of R-C1. Nothing is added to `orca_worktree.py`. The prose in `chains.md`, `claim.md` and `templates/next-steps.md` stays and is held equal by the coupling test of R-C1.
- **R-A3.** Design section 14.4 (`:170`) gains one sentence: "Status moves mirror progress; only the agent's chain starts the next stage; the watcher launches once per approval and re-arms only for Implement."
- **R-A4.** No new watcher tests. The existing pins are named and kept: the repeated In review to Implement cycle (`tests/issue_watch/test_cycle.py:5542-5588`), the claimed Research, Spec, Plan and Debug skip (`:5752-5760`) and level none before re-arm (`:6029-6040`). The six-destination `test_cycle.py` expansion is not required (C-001).

## 3. Question (b): build step

<!-- Source: Base (original, modified): optional tasklist tests added per Change #C3 (source Variant 3 B1) -->

Recommendation: option b1, the Implement stage is the build step. It is already built: `STAGE_OF_STATUS` (`launch.py:40-46`), `END_STATUS` (`complete.py:63`), the `implementfull` and `implementworktree` blocks (`launch-prompt.md:63-67`) and the tasklist locator (`claim.md` Wave 5).

- **R-B1.** No code. The coordinator records the answer on the issue.
- **R-B2 (optional).** Tests for zero, one and many tasklists may be added; the locator prose at `claim.md:109-111` is unchanged.

## 4. Question (c): the stage-claim check

<!-- Source: Variant 1 (opus:architect), round2-variant-1.md Section 3, with Variant 2 round2-variant-2.md M1, M2, M3 and Variant 3 round2-variant-3.md Sections 2, 3, 4, merged per Change #C4 (replaces base section 4) -->

Recommendation: option c1, a pure check in a package module, reached through a read-only CLI verb and called at three points. Installed primitives reach package code only through the `superclaude` CLI (repo `CLAUDE.md:95`), and the claim already calls `superclaude issue-pipeline` (`claim.md:153`).

- **R-C1. Module and table.** A pure function `check_next_steps(text, stage, level) -> str | None` and the data table `STAGE_CHAINS` live in the new package module `src/superclaude/cli/issue_pipeline/stage_steps.py`. Nothing is added to `orca_worktree.py`. A test holds `STAGE_CHAINS` equal to the `chains.md` table, reusing the row parse at `tests/skills/test_issue_protocol.py:1365-1386`.
- **R-C2. Level vocabulary (the one spelling rule of this spec).** Inside the module, the verb and `STAGE_CHAINS`, the levels are spelled `none`, `worktree`, `full`, `full-submit` (the CLI and handoff spelling, `cli.py:224`, `handoff.py:40`). The `Level:` line value `full --submit` (`templates/next-steps.md:6`) is mapped to `full-submit` on input, and the coupling test maps the `full submit` of `chains.md:33-39` the same way (INV-007). Prose keeps its own forms: "`full` with `--submit`" in the Full sentence, "Full Submit" for the Pipeline value. Every other section of this spec follows this rule.
- **R-C3. Allowed sequences** (first backticked slash command of each numbered step). `none` and `worktree` share the single-command rows; `full` and `full-submit` share the chain rows.
  - research: `/sc:research`.
  - spec: `/sc:design`, or `/sc:brainstorm` then `/sc:design`; at full followed by `/sc:workflow` and `/sc:implement`. Both spec routes stay allowed (`claim.md` Wave 5 step 2; `worker-brief.txt:39-41`).
  - plan: `/sc:workflow`; at full followed by `/sc:implement`.
  - implement: `/sc:implement`.
  - debug: `/sc:troubleshoot`, with `--fix` exactly at `full` and `full-submit`.
  - The criteria append step in its closed form (`launch-prompt.md:16`) is skipped by the matcher; any other non-slash step fails.
- **R-C4. Closed reasons, hyphen form** (valid under `_CODE`, `handoff.py:97`): `next-steps-missing`, `next-steps-stage-mismatch`, `next-steps-level-mismatch`, `next-steps-chain-mismatch`, `next-steps-fix-mismatch`, `next-steps-boundary-mismatch`, plus `next-steps-unreadable` for non-UTF-8 or oversized input (INV-010). No reason or output echoes file text. Header checks (exactly one `Stage:` line and exactly one `Level:` line) run before the chain, fix and boundary checks; a duplicate or malformed header uses the matching header-mismatch reason.
- **R-C5. Terminal-chain rule.** When the chain has no `/sc:implement` or `/task` step, `Plan boundary` is after the final numbered step, including an allowed criteria append. Otherwise the first-implement rule of `claim.md:105` holds.
- **R-C6. Rule coupling beyond the table.** The `--fix`, spec-route, append and boundary rules are also pinned: a test reads them from the text of `claim.md:103-105`, not only from the chain table (INV-008).
- **R-C7. Verb.** `superclaude issue-pipeline steps-check --next-steps <path> --stage <stage> --level <level>` is read-only and prints `ok`, or `refused:<reason>` with exit 1, in the style of `_run_record` (`cli.py:40-50`).
- **R-C8. Claim Wave 5 call.** A new step after step 4 (the check needs the `Plan boundary` line) runs the verb for every `--stage` claim at every level, none included. On a refusal the claim rewrites `<D>/next-steps.md` once from the template and checks again. A second refusal is a warning, never a STOP: skip Wave 7, write the Wave 8 handoff with `--outcome blocked --reason <reason> --worktree-status none` and without path, branch, match key and input flags (the failed-branch form of `claim.md:159`), and print `W-NEXT-STEPS-INVALID <reason>` with a remedy row. At level none Wave 8 does not run (`claim.md:151`), so only the warning is printed, and the Final output reports the invalid file instead of telling the person to run its commands (`claim.md:187`). The Final output gains a bullet for a `blocked` record: print no `Level:` line and not the "coordinator starts the agent" text; say a person settles it with `handoff-mark --to settled`. The pinned `written` bullet (`test_issue_protocol.py:1034-1039`) is not replaced. The repair must not rewrite files already bound to an existing handoff or used by an existing worker, and never creates `continue.md`.
- **R-C9. `handoff-create` backstop.** It runs the check only when the new `--check-steps` flag is present and the outcome is `ready`; inference is not used because `--stage` defaults to `plan` (`cli.py:55`), which would check a manual chain against the plan row. Wave 8 passes the flag for every stage claim. Under the flag a missing next-steps input is `next-steps-missing`. The command reads the bytes once and validates and hashes that same snapshot (`_input_entry` rereads the path today, `cli.py:150-163`), and refuses before publishing a ready record. Non-ready outcomes keep today's optional-input behavior, so the blocked record of R-C8 can be written.
- **R-C10. Level none adoption** (`WORKER-CONTRACT.md:330`). Before `adopt-create` the coordinator takes the expected stage from the fresh `claim-status` live Status through the existing level-none Status-to-command table, and runs `steps-check` with that stage and level `none`. Missing input or a header mismatch is reported and starts nothing. A chain, fix or boundary refusal after valid headers is reported but does not stop the fixed-command level-none start, because the level-none brief does not run that file's chain (`worker-brief.txt:35-45`); the invalid file is never to be hand-run. Whether to split reasons this way is the owner's call (C-012; open item O-7).
- **R-C11. Accepted, documented gaps.** (i) a manual claim without `--stage` (its chain comes from `/sc:recommend`); (ii) a re-armed Implement claim with an open handoff, which writes `continue.md` and no handoff (`claim.md:172`); (iii) at level none, a file edited between the check and `worker-start` (no hash exists at none); (iv) flags other than `--fix`, stated in code as a shortcut; (v) a real file worded differently from the template fails closed (UNVERIFIED sample: the passing fixtures must come from one real claim per stage before merge); (vi) the worktree copy the agent runs is not hashed (INV-004; open item O-3).
- **R-C12. Tests.** One passing fixture per stage and level (5 stages x 4 levels, both spec routes); one failing fixture per reason; `handoff-create --check-steps --outcome ready` refused on a bad file; the same-byte rule of R-C9; the blocked claim path of R-C8; the coupling tests of R-C1 and R-C6.

### 4.1 R-C13: the check must not rest on a model remembering to run it (NOT DEBATED, from the invariant probe)

<!-- Source: invariant-probe.md INV-003 (HIGH), merged per Change #C5; NOT DEBATED -->

Problem (INV-003). Every call point above (the Wave 5 step, the `--check-steps` flag, level-none adoption) is run by a model following prose, and the record shows no evidence that the check ran. The debate dropped a check at governed adoption as redundant because of the H2 hash (`WORKER-CONTRACT.md:337`), but that holds only for a record that was checked. A model that omits the flag writes an unchecked ready record and H2 accepts it: the issue's "only prose" failure one level lower.

- **R-C13.** At H2 the coordinator runs `steps-check` on the claim's `next-steps.md` for every ready record that names a stage, using the stage and level stored in the record, and starts nothing on a refusal. This restores the third call point and removes the dependence on the flag. It reverses the earlier agreement (Variant 1 and Variant 3 in Round 2, Variant 2 accept item A6) that no governed adoption check is needed. The design step must decide between this coordinator check and a `steps_checked` marker stored in the handoff record (a schema change): OPEN, see O-6. It changes coordinator duties in `WORKER-CONTRACT.md`.

## 5. Question (d): one meaning of Full

<!-- Source: Variant 2 (sonnet:analyzer), round2-variant-2.md M5, and Variant 3 (haiku:backend), round2-variant-3.md Section 3(e), merged per Change #C6 (replaces base R-D1; base R-D2 to R-D5 kept in modified form) -->

Recommendation: option d1.

- **R-D1. The canonical sentence**, word for word: "`full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges." It keeps the pinned literal of `tests/skills/test_issue_protocol.py:1026`.
- **R-D2. Where it goes** (five files): `SKILL.md:17`, the `--pipeline` row of `commands/issue.md`, "Stage chains by level" in `refs/chains.md`, `claim.md` Wave 5 step 3, and the design (table and section 14.4).
- **R-D3. Not in `launch-prompt.md:36`.** The tests at `test_issue_protocol.py:405-422` limit publication tokens to the submit block. The A5 refusal (`WORKER-CONTRACT.md:338`) stays outside the sentence, because a state that changes must not sit in five identical copies.
- **R-D4. Design table cells.** The cell "plus one local commit" goes from `:19`, and the Full Submit cells at `:22` and `:23` that omit the gate and the commit are replaced to match R-D1 (INV-018).
- **R-D5. Manual versus watcher, named once** in the same places: a manual claim's steps come from the recommended chain and its level may be picked from the issue; a watcher claim's steps come from the stage table and its level is the Pipeline value (`launch.py:139-142`).
- **R-D6. Test.** The R-D1 sentence is present identically in the five files of R-D2, and "one local commit" is in none of them.

### 5.1 R-D7: scope "unstaged" (NOT DEBATED, from the invariant probe)

<!-- Source: invariant-probe.md INV-019 (HIGH), verified by the orchestrator, merged per Change #C7; NOT DEBATED -->

Problem (INV-019). `launch-prompt.md:36` says Full stages nothing, but `.dev/tasks/` is always staged by commands inside a Full chain (`sc-implement-protocol/refs/commit-step.md:135`, `sc-implement-protocol/refs/managed-workspace.md:36`, `sc-git-protocol/refs/commit.md:46`). R-D1 therefore carries the exception "the commands it runs may stage `.dev/tasks/`".

- **R-D7.** Apply the same scoping to the "stage nothing" wording of the `full` level block, `launch-prompt.md:36`, keeping its pinned tokens ("Level: full." first, `test_launch_prompt_handoff.py:233-251`) and adding no publication token (R-D3). The `submit` block already stages named paths (`launch-prompt.md:47`). The design step must check the effect on the lines of `worker-brief.txt` about staging.

### 5.2 Other places that describe Full or the watcher level

<!-- Source: Base R-D4 (original, modified) plus invariant-probe.md INV-016, INV-017, INV-020, INV-023, merged per Change #C8 -->

- **R-D8.** `commands/issue.md:49` is corrected: the watcher passes the Pipeline value, `none` only for an empty or `None` Pipeline. `tests/commands/test_issue_command.py:251` is updated in the same change (INV-016). The same stale claim is corrected in `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md` and `docs/user-guide/commands.md:330`.
- **R-D9.** Review and align every other Full description listed in section 1 (INV-017): `HOW-WE-WORK.md:301` together with its byte-copy in `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, the user guide and the two designs.
- **R-D10.** Fix `claim.md:183` and the two docs (`docs/user-guide/commands.md:338`, `docs/designs/sc-issue-claim-pipeline-flag.md:232`) that still say the worktree agent "waits for a person to approve the plan" for a plan stage, so they agree with R-W2 (INV-023).
- The Full Submit brief-head conflict (INV-020) is not resolved here: open item O-5.

## 6. Relaunch sentence, per Status

<!-- Source: Base (original, modified): table rows corrected to agree with the Variant 3 sentence; R-T1 replaced per Change #C9 (source round2-variant-3.md Section 3(d), INV-022, Variant 2 M4) -->

What happens for an already claimed issue after the coordinator's move to In review, when a person moves the Status:

| Status a person moves to | What happens | Evidence |
|---|---|---|
| Research, Spec, Plan, Debug | The watcher starts nothing (`already_dispatched`). After a person's recorded move out of In review, the coordinator sends that stage's command into the existing session only after a fresh `claim-status` read confirms eligibility and the agent is live with an idle, empty prompt; a dead agent is not relaunched | `cycle.py:1101-1112`; `WORKER-CONTRACT.md:361-366` |
| Implement | Level none is skipped before re-arm (`implement_level_none`). Otherwise an approver's move can re-arm the claim only when the watcher's last observed Status was Backlog, Ready or In review and no newer coordinator advance marker blocks it; re-arm does not guarantee a worker start. With an open handoff the re-armed claim writes `continue.md`, and the coordinator sends `/sc:implement` only through it | `cycle.py:1020-1021,1113-1114,1035-1062`; `predicates.py:337-355`; `claim.md:172`; `WORKER-CONTRACT.md:365` |
| Ready, Backlog, In progress, Done | Nothing for this claim | `cycle.py:1101-1112`; `WORKER-CONTRACT.md:331` |
| In review | Nothing: a claimed entry takes `already_dispatched`; a new claim also fails the project check | `cycle.py:1101-1112`, `:1163-1165` |

- **R-T1.** Replace `worker-brief.txt:27` with this one line (it begins `Relaunch:`, contains `In review` and stays before the first `Command:`): "Relaunch: for this already claimed issue, In review and every Status other than Implement start no new watcher claim. At Implement, level none is skipped before re-arm; otherwise an approver's move can re-arm the claim only when the watcher's last observed Status was Backlog, Ready or In review and no newer coordinator advance marker blocks it; re-arm does not guarantee a worker start. After a person's recorded move out of In review to Research, Spec, Plan or Debug, the coordinator sends that stage's command into this existing session only after a fresh claim-status read confirms eligibility and the agent is live with an idle, empty prompt; a dead agent is not relaunched and a person decides. A move to Ready, Backlog, In progress or Done starts nothing for this claim."
- **R-T2.** Put the same meaning in the last sentence of `WORKER-CONTRACT.md:331` and in design `:66` and `:80` (`:80` keeps its approval clause).
- **R-T3.** Move together: `tests/issue_pipeline/test_brief.py:30` (fixture copy) and `:313-320`, and `tests/skills/test_worker_contract.py:3992`. Add a test that the phrase "move the Status back to an allowed value" is in none of the four files. Re-read the contract line and the tests before editing.

## 7. Worktree with Plan wording

<!-- Source: Base (original, modified): clash description kept; R-W1 replaced per Change #C10 (source round2-variant-3.md Section 4, INV-015) -->

Clash: `launch-prompt.md:31` says print `Waiting for approval` and wait; the plan block says stop at the tasklist; the exception at `:33` says write `result.md` "before you print any wait line" yet "no wait", so whether a wait line is printed is unclear. The worktree block is rendered for every worktree claim, with or without `--stage`, so a manual claim needs the wait rule too (INV-015).

- **R-W1.** The generic wait paragraph opens: "For stages other than `plan` and `implement`, and for a claim with no stage block below, when the plan exists, print its path and the words `Waiting for approval`, then wait."
- **R-W2.** The plan exception becomes: "For the stage `plan`, the tasklist package is the last step: write `.dev/issues/<N>/result.md`, print no wait line and end your turn. Any later Implement instruction is handled only under the coordinator's Continuation of Implement rule." The Implement exception is kept.
- **R-W3.** Align design `:197` (the M-05 sentence).
- **R-W4.** Update `tests/skills/test_issue_orca_worktree.py:1294-1303` and `tests/skills/test_worker_contract.py:4273-4278`, and assert that "Waiting for approval" is not instructed for the plan stage at level worktree.

## 8. Common requirements

<!-- Source: Base (original), with additions per Change #C12 -->

- **R-X1.** Edit only `src/superclaude/` and `docs/` (plus the required byte-copy of R-D9); run `make sync-dev` and `make verify-sync`; never stage `.claude/`. No new `src/superclaude/...` path inside an installed primitive.
- **R-X2.** The spec route stays two-way (design alone, or brainstorm then design) in the check, the brief and the prompt.
- **R-X3.** No change to `cycle.py`, `record.py`, `launch.py`, `END_STATUS`, `STAGE_MOVES` or `_RESETTABLE`. The six-destination watcher test expansion is not required (R-A4). The stale docstring at `launch.py:126` (it omits Implement) is noted only.

## 9. Risks

<!-- Source: Base (original, modified): risk 2 and 3 updated to the merged requirements; store and operations risks added per Change #C11 (source Variant 3 sections "Watcher store contract" and "Operations and acceptance limits") -->

- The stage check is written against the template, not a real file (UNVERIFIED sample). A real claim that words a step differently fails closed and no agent starts. Mitigation: build the passing fixtures from one real `--stage` claim per stage before merging (R-C11 (v)).
- The Full meaning has more prose copies than the five held equal by R-D6. R-D9 aligns the rest by review only, so they can drift again unnoticed (INV-017).
- The continuation clause of R-T1 makes no level claim; whether a level none worker is still live after `worker_done` is UNVERIFIED.
- Adoption is keyed by issue and stage (`WORKER-CONTRACT.md:341`), so a hand claim of the same stage gets `already-started`; no "claim again" recovery can be promised.
- The watcher caps candidates at 10 and consumed launches at 50 per rolling day (`cycle.py:33-46,943-952`); these are launch controls, not cost limits for a chain. Actual chain cost and duration are UNVERIFIED.
- Completion is not atomic with a person's Status move (`complete.py:22-28`); no transactional protection may be promised.
- The coordinator refuses `full-submit` at H3 until the owner approves amendment A5 (`WORKER-CONTRACT.md:338`). R-D1 describes intended Full Submit behavior and must not be read as saying the coordinator starts it today.
- A `blocked` record holds the issue until a person settles it (`handoff.py:434-435`); R-C8 allows one repair first.

## 10. Open items for the design step

<!-- Source: invariant-probe.md INV-001, INV-002, INV-004, INV-012, INV-020, merged per Changes #C11 and #C8; O-6 per Change #C5; O-7 per Change #C4 item 10 (debate point C-012) -->

- **O-1 (INV-001).** A claim that ends blocked leaves the watcher entry `claimed` with no agent and no stated next step. After `handoff-mark --to settled` nothing restarts the stage, and any Status move other than Implement ends `already_dispatched`.
- **O-2 (INV-002).** After a blocked Plan claim, a person's move to Implement is re-armed (`cycle.py:1113-1114`), uses a launch slot and writes `continue.md` (`claim.md:172`) into a worktree with no agent, because the blocked record never starts one (`WORKER-CONTRACT.md:337,347`).
- **O-3 (INV-004).** The bytes that pass the check (the claim's copy) may differ from the worktree copy the agent runs (`launch-prompt.md:14`); H2 hashes only the claim's copy, and the Wave 7 copy may skip a tracked file or keep an older copy in a reused worktree (`orca_worktree.py:495-512`).
- **O-4 (INV-012).** Taking the level-none stage from the live Status (R-C10) means a person who moves Research to Spec between claim and adoption gets a stage mismatch and no start, where the Status table alone would start Spec. Whether that refusal is wanted, and which adoption key it reserves (`WORKER-CONTRACT.md:341`), is open.
- **O-5 (INV-020).** At `full-submit` the brief head still says `Local commit: not authorized` (`worker-brief.txt:22`, kept equal to contract section 5 by a test) while the submit block says commit (`launch-prompt.md:47`). The A5 refusal limits exposure but does not remove the conflict.
- **O-6 (C5 choice).** R-C13 as a coordinator `steps-check` at H2, or a `steps_checked` marker stored in the handoff record (a schema change). Either way the design must say how H2 knows that a ready record is a stage claim, since `--stage` defaults to `plan` (`cli.py:55`).
- **O-7 (C-012).** The level-none refusal split of R-C10: chain, fix and boundary refusals after valid headers do not stop the fixed-command start. The owner may instead choose fail-closed for every reason.

## 11. Owner decisions

<!-- Source: Base option tables (original, modified: relabelled a1 to d3, effects completed from the debate), merged per Changes #C2, #C3, #C4, #C6 -->

### Question (a): does Status movement only display progress, or drive chaining?

| Option | What it would do |
|---|---|
| a1 (recommended) Keep code chaining at `full` and `full-submit`, as built | No code change (R-A1 to R-A4). One launch per approval; Research and Debug end In review and a person decides what follows a report or a remediation package |
| a2 Status drives every step | Every stage runs alone at every level and a person's move starts the next. Needs the re-arm of `cycle.py:1101-1114` extended to all Statuses and the adoption key reworked; more launches and approvals; reverses issue 891 |
| a3 Extend chains to Research and Debug | Debug at full already leaves a tasklist (`launch-prompt.md:73`); chaining it into `/sc:implement` applies code no person read. Speculative |

### Question (b): does the Implement stage answer "should a build step exist"?

| Option | What it would do |
|---|---|
| b1 (recommended) The Implement stage is the build step | No code (R-B1); level none stays without a build |
| b2 Add a build at level none | Needs an unattended `/sc:implement`; today level none ends `implement_level_none` (`cycle.py:1016-1021`). A new feature for its own issue |
| b3 Add a separate Build Status after Implement | Duplicates the submit block (`launch-prompt.md:41-49`) that Full Submit already runs |

### Question (c): where should the code check of a stage claim's `next-steps.md` sit?

| Option | What it would do |
|---|---|
| c1 (recommended) Package module, `steps-check` verb, calls at claim Wave 5, `handoff-create --check-steps` and level-none adoption, plus R-C13 | Covers every stage claim at every level except the gaps of R-C11; adds a module, a verb, a flag and edits to `claim.md` and `WORKER-CONTRACT.md`. Also needs the owner's answer on C-012 (O-7) |
| c2 Inside `orca_worktree.py prompt`, before rendering | Skipped for kept prompts (`orca_worktree.py:937-944`) and level none; checks before the hash, so the file can change afterwards |
| c3 Only inside `handoff-create` | Misses level none (`claim.md:151`); a refusal writes no record, so the coordinator sees nothing (`cli.py:40-50`) |
| c4 Test only, over fixtures | Catches template drift, never a bad real file; no runtime protection |

### Question (d): which meaning of Full?

| Option | What it would do |
|---|---|
| d1 (recommended) The R-D1 sentence: every step, `/sc:implement` when the chain reaches it, no commit, push or PR, only `.dev/tasks/` staged by the commands it runs | Text-only change in five files plus the design cells (R-D1 to R-D10); matches what agents read today (`launch-prompt.md:36`, scoped by R-D7) |
| d2 Full = d1 plus one local commit | Matches design `:19` only; needs the full block rewritten and the launch guard to allow a commit, which `SKILL.md:108` says is never unlocked; conflicts with `worker-brief.txt:22` |
| d3 Full = past the boundary, but every stage alone | Contradicts a1 and the built chains; coherent only with a2 |

## 12. Out of scope

<!-- Source: Base (original), plus additions per Change #C12 and the plan's "Changes NOT Being Made" table -->

- The ship gate: `GOVERNED_LEVELS_ALLOWED` (`launch.py:49`), `IR7_REFUSE` (`orca_worktree.py:998`) and prerequisites 442, 678, 722 stay as they are.
- Re-arm for Statuses other than Implement; any change to `_RESETTABLE`, `_CLAIMABLE`, `END_STATUS` or `STAGE_MOVES` (R-X3).
- An unattended `/sc:implement` for level none, a Build Status, chains for Research or Debug.
- The Pipeline option text on the Project, and every GitHub, label or Project write (coordinator only).
- The stale docstring at `launch.py:126`: noted, not fixed.
- `/sc:implement` and `/task` in this stage.
- Approaches considered and not adopted: a single check in `handoff-create` alone, or three call sites without a mechanism (X-002, C-003); "start a new claim by hand" after In review (C-005, false at worktree and full, `WORKER-CONTRACT.md:341,364`); the six-destination `test_cycle.py` expansion (C-001); a runtime parse of `chains.md` in package code (C-011).
