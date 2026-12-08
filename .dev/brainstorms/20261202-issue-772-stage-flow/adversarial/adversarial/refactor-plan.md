# Refactoring Plan: issue 772 stage flow

## Overview

- Base variant: Variant 1 (opus:architect), file `variant-1-opus-architect.md`
- Incorporated from: Variant 2 (`variant-2-sonnet-analyzer.md`, `round2-variant-2.md`), Variant 3 (`variant-3-haiku-backend.md`, `round2-variant-3.md`), Variant 1's own Round 2 design (`round2-variant-1.md`), and the invariant probe (`invariant-probe.md`).
- Planned changes: 12 (C1 to C12). Not made: 4.
- Overall risk: Medium. Changes C4 and C5 reverse or add to what the advocates agreed (see their notes).
- Every code fact in the replacement text was read by an advocate or the probe in this run. The orchestrator re-checked the four probe items it relies on. Where a fact is still unverified the text keeps the UNVERIFIED mark.

## Planned Changes

### C1. Replace section 1 (facts) with the merged fact table plus root causes

- Source: Variant 1 section 1, Variant 2 sections 1 and 2.
- Integration: replace and extend.
- Rationale: Variant 1's table is the base. Add Variant 2's root causes (why four copies of Full exist, why the relaunch sentence survived, why "only the stage command" is prose) and the extra places found by the probe.
- Content to carry: the relaunch sentence is in four places: `worker-brief.txt:27`, `WORKER-CONTRACT.md:331`, design `:66` and `:80` (all three variants verified; the issue summary and seed brief wrongly say the contract is clean). `commands/issue.md:49` is stale and pinned by `tests/commands/test_issue_command.py:251` (INV-016); the same stale claim sits in `docs/designs/sc-issue-claim-pipeline-flag.md` (lines 21, 43, 45, 66, 78, 87), `docs/designs/sc-issue-command.md` (44, 66, 68) and `docs/user-guide/commands.md:330`. Full is described in more than six places: add `src/superclaude/core/HOW-WE-WORK.md:301` and its required byte-copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (INV-017), `claim.md:183`, `docs/user-guide/commands.md:330,338`, `docs/designs/sc-issue-command.md:44`, `docs/designs/sc-issue-claim-pipeline-flag.md:45,162,232`, and the Full Submit cells at design `:22` and `:23` (INV-018).
- Risk: Low.

### C2. Question (a): keep as built; no `STAGE_CHAINS` in `orca_worktree.py`

- Source: Variant 1 section 2, Variant 3 A1/A2, Variant 2 A1/A2.
- Integration: edit R-A1 to R-A3.
- Rationale: chain data moves to the package module (C4). Keep the coupling test to `chains.md`. Add one design sentence in section 14.4 ("Status moves mirror progress; only the agent's chain starts the next stage; the watcher launches once per approval and re-arms only for Implement"). The six-destination `test_cycle.py` expansion is NOT required; existing pins cover the repeated In review to Implement cycle (`tests/issue_watch/test_cycle.py:5542-5588`), the claimed Research, Spec, Plan, Debug skip (`:5752-5760`) and level none before re-arm (`:6029-6040`). Keep these as the named pins.
- Risk: Low.

### C3. Question (b): keep; tasklist tests optional

- Source: Variant 1 section 3, Variant 3 B1.
- Integration: keep B1; mark Variant 3's zero, one and many tasklist tests optional (locator prose at `claim.md:109-111` is unchanged).
- Risk: Low.

### C4. Question (c): replace the whole of section 4 with the merged check design

- Source: Variant 1 Round 2 section 3, Variant 2 M1, M2, M3, Variant 3 Round 2 sections 2, 3 and 4.
- Integration: replace.
- Requirements to write, each numbered and testable:
  1. Pure function `check_next_steps(text, stage, level) -> str | None` and the data table `STAGE_CHAINS` in the new package module `src/superclaude/cli/issue_pipeline/stage_steps.py`. Nothing is added to `orca_worktree.py`. A test holds the table equal to the `chains.md` table (reuse the row parse at `tests/skills/test_issue_protocol.py:1365-1386`).
  2. Level vocabulary: one spelling inside the module (`none`, `worktree`, `full`, `full-submit`); the `Level:` line value `full --submit` is mapped on input (INV-007).
  3. Allowed sequences: research `/sc:research`; spec `/sc:design`, or `/sc:brainstorm` then `/sc:design`, at full followed by `/sc:workflow` and `/sc:implement`; plan `/sc:workflow`, at full followed by `/sc:implement`; implement `/sc:implement`; debug `/sc:troubleshoot` with `--fix` exactly at full and full-submit. The closed-form criteria append step is skipped.
  4. Closed reasons, hyphen form: `next-steps-missing`, `next-steps-stage-mismatch`, `next-steps-level-mismatch`, `next-steps-chain-mismatch`, `next-steps-fix-mismatch`, `next-steps-boundary-mismatch`, plus `next-steps-unreadable` for non-UTF-8 or oversized input (INV-010). No reason echoes file text. Header checks (exactly one `Stage:` and one `Level:`) run before chain, fix and boundary checks.
  5. Terminal-chain rule: when the chain has no `/sc:implement` or `/task` step, `Plan boundary` is after the final numbered step, including an allowed criteria append. Otherwise keep the first-implement rule of `claim.md:105`.
  6. The `--fix`, route, append and boundary rules are also pinned: add a test that reads these rules from `claim.md:103-105` text, not only the chain table (INV-008).
  7. Read-only verb `superclaude issue-pipeline steps-check --next-steps <path> --stage <stage> --level <level>`, printing `ok` or `refused:<reason>` (exit 1), in the style of `_run_record` (`cli.py:40-50`).
  8. Claim Wave 5, new step after step 4, every `--stage` claim at every level (none included). On a refusal rewrite `<D>/next-steps.md` once from the template and check again. A second refusal is a warning, never a STOP: skip Wave 7, write the Wave 8 handoff with `--outcome blocked --reason <reason> --worktree-status none` and without path, branch, match key and input flags (the failed-branch form of `claim.md:159`), and print `W-NEXT-STEPS-INVALID <reason>` with a remedy row. Final output gains a bullet for a `blocked` record: print no `Level:` line and not the "coordinator starts the agent" text; say a person settles it with `handoff-mark --to settled`. The repair must not rewrite files already bound to an existing handoff or used by an existing worker, and never creates `continue.md`.
  9. `handoff-create` runs the check only when the new `--check-steps` flag is present and the outcome is `ready` (the `--stage` option defaults to `plan`, `cli.py:55`, so inference would check a manual chain against the plan row). Under the flag a missing next-steps input is `next-steps-missing`. It reads the bytes once and validates and hashes that same snapshot (`_input_entry` rereads today, `cli.py:150-163`), and refuses before publishing a ready record. Non-ready outcomes keep today's optional-input behavior.
  10. Level none adoption (`WORKER-CONTRACT.md:330`): before `adopt-create` the coordinator takes the expected stage from the fresh `claim-status` live Status through the existing level-none Status-to-command table, and runs `steps-check` with that stage and level `none`. Missing input or a header mismatch is reported and starts nothing. A chain, fix or boundary refusal after valid headers is reported but does not stop the fixed-command level-none start; the invalid file is never to be hand-run. Whether to split reasons this way is the owner's call (C-012; see open items).
  11. Accepted, documented gaps: a manual claim without `--stage`; a re-armed Implement claim with an open handoff (`claim.md:172`); at level none a file edited between check and `worker-start`; flags other than `--fix`; a real file worded differently from the template fails closed (UNVERIFIED sample: fixtures must come from one real claim per stage before merge); the worktree copy the agent runs is not hashed (INV-004).
  12. Tests: one passing fixture per stage and level (5 x 4, both spec routes); one failing fixture per reason; `handoff-create --check-steps --outcome ready` refused on a bad file; the same-byte rule; the blocked claim path; the coupling tests of items 1 and 6.
- Risk: Medium. This is a new verb, a new flag, a new module and edits to two skill files and the contract.

### C5. New requirement for INV-003 (HIGH): the check must not rest on a model remembering to run it

- Source: `invariant-probe.md` INV-003. NOT debated.
- Problem: every call site above (Wave 5 step, the `--check-steps` flag, level-none adoption) is run by a model following prose, and the record shows no evidence that the check ran. The debate dropped a check at governed adoption as redundant because of the H2 hash, but that holds only for a record that was checked. A model that omits the flag writes an unchecked ready record and H2 accepts it. This is the issue's "only prose" failure one level lower.
- Requirement: at H2 the coordinator runs `steps-check` on the claim's `next-steps.md` for every ready record that names a stage, using the stage and level stored in the record, and starts nothing on a refusal. This restores the third call point and removes the dependence on the flag. The design step must decide between this and storing a `steps_checked` marker in the handoff record (a schema change). Mark the choice as OPEN in the merged spec. State that it reverses the earlier agreement that no governed adoption check is needed.
- Risk: Medium. It changes coordinator duties in `WORKER-CONTRACT.md`.

### C6. Question (d): replace R-D1 with one Full definition, kept out of the launch prompt

- Source: Variant 2 M5, Variant 3 M5, Variant 1 R-D1 to R-D5.
- Canonical sentence (five files: `SKILL.md:17`, `commands/issue.md` `--pipeline` row, `refs/chains.md` "Stage chains by level", `claim.md` Wave 5 step 3, the design table and section 14.4): "`full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges." The pinned literal at `tests/skills/test_issue_protocol.py:1026` stays in it.
- Not in `launch-prompt.md:36` (tests at `test_issue_protocol.py:405-422` limit publication tokens to the submit block). The A5 refusal (`WORKER-CONTRACT.md:338`) stays outside the sentence.
- Also: the design table cell "plus one local commit" goes (`:19`), and so do the Full Submit cells at `:22` and `:23` that omit the gate and the commit (INV-018). Name the manual-versus-watcher difference once (a manual claim's steps come from the recommended chain and its level may be picked from the issue; a watcher claim's steps come from the stage table and its level is the Pipeline value, `launch.py:139-142`).
- Test: the sentence is present identically in the five files and "one local commit" is in none.
- Risk: Medium (see C7, C8).

### C7. New requirement for INV-019 (HIGH): scope "unstaged"

- Source: `invariant-probe.md` INV-019, verified by the orchestrator. NOT debated.
- Problem: `launch-prompt.md:36` already says Full stages nothing, but `.dev/tasks/` is always staged by commands inside a Full chain (`sc-implement-protocol/refs/commit-step.md:135`, `refs/managed-workspace.md:36`, `sc-git-protocol/refs/commit.md:46`). The canonical sentence of C6 therefore carries the exception "the commands it runs may stage `.dev/tasks/`".
- Requirement: apply the same scoping to `launch-prompt.md:36` (keeping the pinned tokens), and to the launch-prompt header lines that say "stage nothing" (the level block in the launch prompt, `launch-prompt.md:36`; the launch-prompt.md `submit` block already stages named paths). The design step must check the effect on `worker-brief.txt` lines about staging.
- Risk: Medium.

### C8. Full Submit and the brief head (INV-020), other places (INV-017, INV-023, INV-016)

- Source: probe items INV-016, INV-017, INV-020, INV-023.
- Requirement: review and align every other place listed in C1 (HOW-WE-WORK.md and its plugin copy, the user guide, two designs). Fix `claim.md:183` and the two docs that still say the worktree agent "waits for a person to approve the plan" for a plan stage (INV-023). Update `tests/commands/test_issue_command.py:251` together with `commands/issue.md:49`. At `full-submit` the brief head still says `Local commit: not authorized` (`worker-brief.txt:22`, kept equal to contract section 5 by a test) while the submit block says commit: list this as an OPEN item for the design step (INV-020); coordinator refusal of full-submit (A5, `WORKER-CONTRACT.md:338`) limits exposure.
- Risk: Medium.

### C9. Relaunch sentence: replace R-T1 with the Variant 3 one-liner, per Status

- Source: `round2-variant-3.md` section 3(d), probe INV-022, Variant 2 M4.
- Text for `worker-brief.txt:27` (one line, begins `Relaunch:`, contains `In review`, before the first `Command:`): "Relaunch: for this already claimed issue, In review and every Status other than Implement start no new watcher claim. At Implement, level none is skipped before re-arm; otherwise an approver's move can re-arm the claim only when the watcher's last observed Status was Backlog, Ready or In review and no newer coordinator advance marker blocks it; re-arm does not guarantee a worker start. After a person's recorded move out of In review to Research, Spec, Plan or Debug, the coordinator sends that stage's command into this existing session only after a fresh claim-status read confirms eligibility and the agent is live with an idle, empty prompt; a dead agent is not relaunched and a person decides. A move to Ready, Backlog, In progress or Done starts nothing for this claim." Same meaning in `WORKER-CONTRACT.md:331` (last sentence), design `:66` and `:80` (`:80` keeps its approval clause).
- Tests that move together: `tests/issue_pipeline/test_brief.py:30` (fixture copy) and `:313-320`, `tests/skills/test_worker_contract.py:3992`. Add a test that the phrase "move the Status back to an allowed value" is in none of the four files. Re-read the contract line and the test before editing.
- Risk: Low.

### C10. Worktree with Plan: replace R-W1

- Source: `round2-variant-3.md` section 4, probe INV-015.
- Text: the generic wait paragraph opens "For stages other than `plan` and `implement`, and for a claim with no stage block below, when the plan exists, print its path and the words `Waiting for approval`, then wait." The plan exception becomes "For the stage `plan`, the tasklist package is the last step: write `.dev/issues/<N>/result.md`, print no wait line and end your turn. Any later Implement instruction is handled only under the coordinator's Continuation of Implement rule." Keep the Implement exception.
- Tests that move: `tests/skills/test_issue_orca_worktree.py:1294-1303` and `tests/skills/test_worker_contract.py:4273-4278`. Add an assertion that "Waiting for approval" is not instructed for the plan stage at level worktree. Align design `:197`.
- Risk: Low.

### C11. Risks and open items

- Add Variant 3's store and operations facts as risks without requirements (adoption keyed by issue and stage, `WORKER-CONTRACT.md:341`; caps of 10 candidates and 50 launches a day; completion is not atomic with a person's Status move; A5 refusal of full-submit).
- Add probe items INV-001 (a claim that ends blocked leaves the watcher entry `claimed` with no agent and no stated next step), INV-002 (after a blocked Plan claim a person's move to Implement re-arms and writes `continue.md` into a worktree with no agent), INV-004, INV-012 as OPEN items for the design step.
- Risk: Low.

### C12. Common requirements and out of scope: keep Variant 1 sections 8 and 10

- Add: no change to `cycle.py`, `record.py`, `launch.py`, `END_STATUS`, `STAGE_MOVES`, `_RESETTABLE`; the six-destination watcher test expansion is not required; the stale docstring at `launch.py:126` is noted only.
- Risk: Low.

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach won |
|---|---|---|
| X-002 / C-003 | Variant 2's single check in `handoff-create` alone, Variant 3's three call sites without a mechanism | Neither covers level none and manual claims; Variant 1's Round 2 design with Variant 2 and 3's amendments covers all but documented gaps |
| C-005 | Variant 2's "start a new claim by hand" | False at worktree and full (`WORKER-CONTRACT.md:341,364`); withdrawn by its own advocate |
| C-001 | Variant 3's six-destination `test_cycle.py` expansion | Withdrawn; existing pins cover it and no watcher code changes |
| C-011 | A runtime parse of `chains.md` in package code (Variant 2) | Couples package code to a prose file of an installed skill; replaced by a data table plus a coupling test |

## Risk Summary

| Change | Risk | Impact if wrong | Rollback |
|---|---|---|---|
| C4 | Medium | A real claim is refused (fails closed); a person settles a blocked record | Drop the flag in Wave 8; the verb stays read-only |
| C5 | Medium | Coordinator refuses a good record | Remove the H2 sentence |
| C6, C7, C8 | Medium | Docs and pinned tests disagree | Revert the five files together |
| Others | Low | Wording only | Revert the file |

## Review Status

Auto-approved (non-interactive run). C5 and C7 add requirements that were not debated; they are marked in the merged output.
