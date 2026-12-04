# Design spec: route floor for `/sc:issue --claim` (issue 1083), revision 1, owner decisions recorded

Grounding: index_state: fresh (codegraph_status at 2026-12-02T16:59:47Z, worktree `/home/coder/workspaces/worktrees/IronClaude/issue-1083`); tools used in version 1: `codegraph_files`, `codegraph_node` (symbolsOnly), `codegraph_callers`, `codegraph_impact`. Revision 1 and the owner-decisions step added no codegraph lookups; they were written from direct Reads of the files named below. Every `file:line` below was read in the file itself. Nothing here was run or tested.

Status: revision 1 approved by the owner on 2 Dec 2026 with the decisions of `.dev/issues/1083/owner-decisions-1.md`, recorded in section 10. The next step is the plan (`/sc:workflow`, `--depth deep --handoff none`), which stops at the plan for the owner's review. No `/sc:implement`.
Input: `merged-requirements.md` (same folder, revised the same way; ids FR, SK, TR refer to it).
Type: architecture. Format: spec. This document defines interfaces and rules; it contains no implementation code.

## Change list: owner revision 1 and owner decisions 1 (2 Dec 2026)

Sources: `.dev/issues/1083/owner-revision-1.md` (changes 1 to 4) and `.dev/issues/1083/owner-decisions-1.md` (decisions 1 to 7).

| What | Done | Why (the owner's reason) |
|---|---|---|
| The stop after design | Removed everywhere: the `review` launch-prompt block (v1 4.7, FR-18 to FR-20), the `review` result field, the rule that K is the last step, the truncation of the Feature medium and complex rows (FR-16), the `full-submit` level rule (part of FR-11), the resume text (FR-21), owner decision OD-1 | The "stop after the design" in the issue applied to this issue's work only, not to future claims. How far an agent runs stays governed by the `--pipeline` level (`refs/claim.md:104`); the default rows keep workflow and implement |
| The floor rule | Changed from "exactly brainstorm, design, append" to: `/sc:brainstorm` then `/sc:design` must both come before the first `/sc:workflow`, `/sc:implement`, `/task` or `/sc:task` step; other steps are allowed | `/sc:recommend` may add `/sc:research`, `/sc:analyze` or `/sc:spec-panel`; an exact list would refuse them. `/sc:task` joins the set by owner decision 5 |
| The comment waiver | Removed entirely: v1 4.2 (waiver judge), 4.3 (`reads.py` additions), the approvers set, the claim anchor, WR-01 to WR-11, OD-2, OD-5 and the risk of an agent posting a waiver. The check reads no GitHub | The owner's way to skip brainstorm and design is the existing `--stage` route (move the card's Project Status), which the floor never applies to |
| Closeout and the Fix approach (change 3) | Section 4.8: `/sc:closeout` judges done by the acceptance criteria, the Test plan and any "Done when" list only; the Fix approach is background. `fix_approach` leaves the closed source list in `settle.sh`. The 651 "Keep" reasons that cited closeout are rechecked. FR-24 to FR-26, TR-22 to TR-25. Owner decision 6 adds one sentence to `done-check.md` (a Test plan item is judged by the behaviour it checks) | Closeout would call an issue not done for not following the filing-time guess. Decision 7: this change stays in this fix |
| Design step output and criteria append (change 4) | Section 4.9: for claims without `--stage` the check refuses a `/sc:design` step with no `--output` or no matching criteria append (a pure `design_carry` function, FR-27, FR-29, FR-30, TR-26, TR-28, TR-29) | `refs/chains.md` already said every design step gets both; this claim's `next-steps.md` had neither. Decision 2: enforce, non-stage claims only |
| Card moving untouched (decision 1) | No text edit to any stage instruction (`refs/claim.md`, `refs/chains.md`, the stage chains, the launch-prompt stage blocks) and no check on a `--stage` claim. Removed from this design for that reason: the stage chains written out with `--output` and the append (old FR-28), the design example in `templates/next-steps.md`, and the new Wave 5 sub-step 2b. FR-27 reworded; FR-30 non-stage only; SK-02 and TR-30 added; TR-27 now pins the stage text | The owner's words: "leave card moving untouched". Ryan uses the stage claims by moving cards |
| A defect in version 1 found while doing change 4 | The append grammar of 4.1 also accepts the placeholder `<brainstorm dir>/design-spec.md` that the default rows write; without it the default rows would have been refused as a shell step | Finding DF-4 |
| Findings DF-1 to DF-4, DF-6, DF-7 of v1 | Dropped as moot (waiver, anchor, review decision, repo for `launch`, review override, approvers config) | They only described the removed parts |
| Template example (651) | Names `/sc:brainstorm`, `/sc:design`, `/sc:workflow`, `/sc:implement` for a medium or complex feature, with no "owner review" | Change 1 |
| Sections 7, 8, 10 | Rewritten to match (guarantee, tests, owner decisions recorded) | Owner's instruction |
| Added | A passing case (brainstorm, design, workflow, implement is held), cases for allowed extra steps, a `/sc:task` case | Owner's keep list; decision 5 |

Kept as the owner listed: the 651 decisions other than the example wording, the pure validator, claim Wave 5 step 2a with one rewrite from the default row and then `E-ROUTE-FLOOR`, the check at `handoff-create` and at `launch`, the goal line "The issue body's Fix approach is an agent's proposal, not an approved plan.", and the regression test.

The adversarial run artifacts (`adversarial/`, `rounds/`, `invariant-probe.md`, `return-contract.yaml`) are the record of the version 1 debate and are not edited. `adversarial/merged-output.md` is the pre-revision copy of the requirements.

## 1. What this design does

For a medium or complex feature claimed without `--stage`, the final `next-steps.md` must put `/sc:brainstorm` and then `/sc:design` before the first `/sc:workflow`, `/sc:implement`, `/task` or `/sc:task` step. Other steps may appear anywhere. A `/sc:design` step in any claim without `--stage` must also carry `--output <design file>` and be followed by the criteria append for the same file. One pure validator in package code judges both rules, offline, with no GitHub read. It runs at three places: claim Wave 5 (step 2a), the `handoff-create` command (Wave 8), and the manual `launch` step. Nothing else about the route changes: the default rows, the level rule, the plan boundary and the launch prompt stay as they are today. The 651 sections stay; only their authority goes. The owner's way to skip is a `--stage` claim.

**Claims made with `--stage` (card moving) are untouched** (owner decision 1): no check of any kind and no text edit to the stage instructions in `refs/claim.md`, `refs/chains.md`, the stage chains or the launch-prompt stage blocks.

One companion change follows from the same idea that the Fix approach is a proposal: `/sc:closeout` stops judging an issue done by its Fix approach (section 4.8).

## 2. Current flow and the gap

```
Wave 5: /sc:recommend picks chain --> next-steps.md written --> level, K --> prompt rendered
Wave 6: comments posted     Wave 7: worktree + copy of <D>
Wave 8: handoff-create (stores sha256 of next-steps.md, checks nothing)
Watcher claims: coordinator starts the agent (always --stage)
Other claims:   a person runs `orca_worktree.py launch` by hand (claim.md:183)
Later: /sc:closeout reads the issue and the merged pull request and writes a done verdict
```

Verified gaps: the pick is final (`refs/chains.md:56`); `handoff-create` hashes the three inputs and never reads them (`cli.py:150-163,225-229`); `cmd_launch` checks the launch record, the stale prompt and enforcement, never `next-steps.md` (`orca_worktree.py:1963-1990`); the agent reads the worktree copy of `next-steps.md`, which can be stale (`orca_worktree.py:495-511`); closeout lists the Fix approach as a done-criterion (`sc-closeout-protocol/refs/done-check.md:15`) and `settle.sh` validates that source word (`:476`); the carry rule for design steps is prose only (`refs/claim.md:103`, `refs/chains.md:18`). The stage-chain commands name `/sc:design` with no flags (`refs/chains.md:41`); this design leaves them exactly as they are (owner decision 1).

## 3. Architecture

```
                 +------------------------------------------+
  claim.md       |  src/superclaude/cli/issue_pipeline/     |
  Wave 5 2a ---> |  route_floor.py   (pure rules, offline)  |
  (CLI verb)     |  cli.py: route-floor check               |
                 +------------------------------------------+
                    ^                                ^
        in-process  |                                | subprocess
                    |                                |
        cli.py: handoff-create              orca_worktree.py launch
        (Wave 8, before handoff.create)     (manual start)

  A claim with --stage: all three call sites return "not applicable (stage)" first.

  /sc:closeout: refs/done-check.md + templates/done-verdict.md + scripts/settle.sh
                (one source list, three files, plugin mirror)
```

| Component | Kind | Role | Requirements |
|---|---|---|---|
| `cli/issue_pipeline/route_floor.py` (new) | pure module | step parser, applicability, floor rule, `design_carry`, result type | FR-01 to FR-07, FR-14, FR-29 |
| `cli/issue_pipeline/cli.py` (add) | CLI | `route-floor check` verb; hook in `handoff-create` | FR-01, FR-06, FR-11, FR-30 |
| `scripts/orca_worktree.py` (change) | skill script | `launch` check only | FR-13 |
| skill text (`claim.md`, `chains.md`, `SKILL.md`, `templates/next-steps.md`, `templates/claim-comment.md`, `create.md`) | text; added lines only in `claim.md`, `chains.md` and `templates/next-steps.md` | step 2a (floor and design carry), goal line, final output, claim comment line, 651 edits | FR-08 to FR-10, FR-12, FR-15 to FR-17, FR-22, FR-23, FR-27 |
| `sc-closeout-protocol` (`refs/done-check.md`, `templates/done-verdict.md`, `scripts/settle.sh`) and its `plugins/` mirror | skill text and script | criteria sources without the Fix approach | FR-24 to FR-26 |

Not touched: `reads.py`, `templates/launch-prompt.md`, `render_prompt`, `cmd_prompt`, the launch-level guard, `HOW-WE-WORK.md` and its copy sites, `/sc:recommend`. By owner decision 1 also not touched: every stage instruction, that is the stage text of `refs/claim.md` and `refs/chains.md` (the "Stage chains by level" section, the `--stage` branches of Wave 5 steps 1 and 2, and the criteria carry rule sentence that says stage chains are included), the launch-prompt stage blocks, and the stage line of `templates/next-steps.md`.

Dependencies: skill scripts reach package code only through the `superclaude` command (they run standalone with `uv run --no-project`).

## 4. Component specs

### 4.1 `route_floor.py` (pure)

Types (frozen dataclasses): `Step(number, command, span)`; `ParsedSteps(steps, problems)`; `SummaryFacts(type, complexity)`; `FloorResult(floor, reason, steps, next_steps_sha256)`.

Functions (signatures only):

- `parse_steps(next_steps_text) -> ParsedSteps`
- `read_summary(summary_text) -> SummaryFacts`
- `applies(facts) -> bool`
- `stage_of_prompt(launch_prompt_text | None) -> str | None`
- `design_carry(parsed) -> tuple[str, ...]` (section 4.9)
- `decide(summary_text, next_steps_text, *, launch_prompt_text) -> FloorResult`

Order of judgment in `decide`: (1) the stage exemption, so a claim with `--stage` returns `not-applicable (stage)` before any rule or carry check is looked at; (2) the parse problems; (3) the floor, when it applies; (4) the design carry, for any chain with a `/sc:design` step.

Step grammar (FR-04, FR-05, FR-29). A line is step-shaped when it matches `^[0-9]+[a-z]?\. `. A parsed step has the form `N. ` plus a backtick code span at the start of the line; only the span is judged, so descriptive text after it (including `;` in a parenthetical) is ignored. Non-step lines (`- Input:`, `Route floor:`, `Plan boundary:`, `Stage:`, `Level:`) are never judged. Problems, a closed list: `no-steps`, `unparsed-step` (step-shaped but no span, or a `3a.` label), `duplicate-step-number`, `shell-step`. A span is one of: a slash command (`/sc:<name> ...` or `/task ...`), judged by its first token only (quoted arguments may hold any character); or the criteria append. The append must fully match `uv run --no-project python <script> append --criteria .dev/issues/<N>/criteria.md --to <to>`, where `<script>` is `~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py` or the project copy `.claude/skills/sc-issue-protocol/scripts/issue_criteria.py`, and `<to>` (optionally single-quoted) is one of three shapes: `.dev/issues/<N>/design-spec.md`; `.dev/brainstorms/<dir>/design-spec.md` with `<dir>` made of letters, digits, `.`, `_` and `-` and neither `.` nor `..` (the two shapes `templates/launch-prompt.md:16` allows an agent to run); or the placeholder `<brainstorm dir>/design-spec.md` that the default rows write (`refs/chains.md:12-13`) because the real directory is only known after the brainstorm step runs. Any other `uv` or shell span is `shell-step`. Every other slash command (`/sc:research`, `/sc:analyze`, `/sc:spec-panel` and the rest) is a valid step.

Applicability (FR-02): the floor applies when Type is `feature` and Complexity is `medium`, `complex` or unreadable, or Type is unreadable. Not applicable: Type `bug` (any Complexity), Type `feature` with Complexity `simple`, and a stage claim (`stage_of_prompt` finds a `Stage: <stage>.` block that the code rendered, `launch-prompt.md:4-7`; the default `--stage plan` of the CLI never counts as one, `cli.py:55,170`).

Floor rule (FR-03). The floor holds when there are no parse problems, `/sc:brainstorm` and `/sc:design` both appear, the first `/sc:brainstorm` comes before the first `/sc:design`, and both come before the first step whose command is `/sc:workflow`, `/sc:implement`, `/task` or `/sc:task` (`/sc:task` is in the set by owner decision 5; the guard classes it with `/task`, `launch-level-guard.sh:413`). A chain with no workflow, implement or task step at all holds when brainstorm and design appear in order. Reasons for a violation, a closed list: the four parse problems, `missing-brainstorm`, `missing-design`, `order` (design before brainstorm, or either after the first workflow, implement or task step), plus the three `design_carry` words of section 4.9.

| Steps | Result |
|---|---|
| `/sc:workflow`, `/sc:implement` (the #963 shape) | violated: `missing-brainstorm` |
| brainstorm, design (`--output`), append, workflow, implement (the default rows, `chains.md:12-13`) | held |
| the same with the append left out | violated: `design-append-missing` |
| brainstorm, design (`--output`), append, `/sc:research`, `/sc:analyze`, `/sc:spec-panel`, workflow, implement | held |
| design, brainstorm, workflow | violated: `order` |
| workflow, brainstorm, design | violated: `order` |
| `/sc:task`, brainstorm, design | violated: `order` |
| brainstorm, workflow | violated: `missing-design` |
| brainstorm, design (`--output`), append | held |

Result words (closed): `held`, `violated`, `not-applicable`; `not-applicable` carries the reason `bug`, `simple` or `stage`. There is no `waived`.

### 4.2 Waiver judge

Removed in revision 1 (owner change 2). There is no waiver by issue comment. The owner skips the floor with a `--stage` claim.

### 4.3 `reads.py` additions

Removed in revision 1 (owner change 2). The check reads no GitHub, so `reads.py` is unchanged.

### 4.4 CLI verb `route-floor check` (`cli.py`)

A nested group `route-floor` under `issue_pipeline_group` with one command `check`, in the style of `stage-status` (`cli.py:641-721`) and `claim-status` (`:751-804`), but with no repo, config or GitHub call.

Options: `--summary PATH`, `--next-steps PATH` (required); `--launch-prompt PATH` (optional; present at `handoff-create` and `launch`, absent at step 2a); `--json`.

Output: first line `route floor: held`, `route floor: not applicable (<reason>)` or `route floor: violated: <reason>` (FR-06). With `--json`, one object with `floor`, `reason`, `steps` (commands only) and `next_steps_sha256`. Exit codes: 0 held or not applicable; 1 violated (`_EXIT_REFUSED`); 2 bad input such as an unreadable file (`_EXIT_CONFIG`). The verb writes nothing and makes no network call. It runs `design_carry` and reports its problems in the same way (owner decision 2), but never for a stage claim: the stage exemption comes first (section 4.1).

Step 2a is only run without `--stage` (a stage claim skips it), so the check there needs no stage test; at `handoff-create` and `launch` the launch prompt supplies the stage test.

### 4.5 `handoff-create` hook (FR-11, FR-12)

In `handoff_create_command.action` (`cli.py:215-258`), when `outcome == "ready"` and before `handoff.create`, call the pure `decide` in process with the three input paths. A violation raises `handoff.HandoffError("route-floor")`, so the command prints `refused:route-floor` and exits 1 like its other refusals (`cli.py:147,154,219`). Failed or blocked handoffs start nothing and are not checked. The code `route-floor` needs no change to `ERROR_CODES` (`handoff.py:51-62`); that tuple types a stored record field, not a refusal. The stage exemption reads the code-rendered launch prompt, never the `--stage` option (Wave 8 always passes `--stage`, default `plan`). The level, the `--submit` flag and the repo are not inputs to the check.

### 4.6 `orca_worktree.py` changes (FR-13)

`launch` (`cmd_launch`, `:1952-2016`): after the stale-prompt check (`:1984-1986`) and before `check_enforcement` (`:1990`), so a refusal leaves no launch record, run `superclaude issue-pipeline route-floor check --json` on the worktree copies of `next-steps.md`, `issue-summary.md` and `launch-prompt.md`. Exit 1 gives `W-LAUNCH-FAILED` with detail `route floor: <reason>`; exit 2, a missing `superclaude` command or a timeout gives `W-LAUNCH-FAILED` with `route floor: not checked`. Because the check is offline, `launch` needs no new argument (no `--repo`, no `--level` mapping). `prompt`, `render_prompt` and the level logic are unchanged.

### 4.7 Launch-prompt `review` block

Removed in revision 1 (owner change 1). `templates/launch-prompt.md` is unchanged, `<K>` keeps today's rule (the last step before the first `/sc:implement` or `/task`, `refs/claim.md:105`), and the level blocks keep deciding how far an agent runs: `worktree` stops at the plan, `full` builds (`launch-prompt.md:29-31,36`).

### 4.8 Closeout judges done without the Fix approach (owner change 3, decisions 6 and 7)

**The problem.** `/sc:closeout` reads "its Fix approach, Test plan, acceptance criteria and any 'Done when' list" as the issue's done-criteria (`sc-closeout-protocol/refs/done-check.md:15`). Each criterion in the verdict carries a source word from a closed set that includes `fix_approach` (`done-check.md:42`, `templates/done-verdict.md:1,11`, validated in `scripts/settle.sh:476`). When brainstorm and design pick a different approach than the filing-time guess, the Fix approach criterion would be `not_delivered` and the verdict `not_done` (`done-check.md:27`), although the change meets the acceptance criteria and the Test plan.

**The change (FR-24 to FR-26).** Closeout judges done by the acceptance criteria, the Test plan and any "Done when" list only. The Fix approach is background.

- `done-check.md:15` is rewritten: criteria are the issue's acceptance criteria, Test plan and any "Done when" list; the Fix approach is read to see what was planned and is never a criterion; a change that meets the criteria by a different approach is `done`; an issue with none of the three gets one criterion, its title and first paragraph, source `other` (as today). One added sentence (owner decision 6): a Test plan item is judged by the behaviour it checks, not by the file or command it names. `done-check.md:9` ("the issue's own plan and done criteria") becomes "the issue's own done criteria".
- The source set becomes `test_plan acceptance done_when other` in all three places that hold it: `done-check.md:42`, `templates/done-verdict.md:1,11` and `settle.sh:476`. A `[fix_approach]` line is then refused as "a word outside the closed sets" (`done-check.md:46`), so a verdict cannot count the Fix approach even if the session tries. This is mechanical, not prose only.
- The same three files exist under `plugins/superclaude/skills/sc-closeout-protocol/` and are byte-identical to the source today (checked with `diff`); they stay identical. How that mirror is refreshed is UNVERIFIED. `docs/designs/sc-closeout.md:346` repeats the template line and is updated.
- An older issue with only a Fix approach and none of the three sources falls back to the title-and-first-paragraph criterion. That is a weaker check than before, and it is accepted.

**The 651 "Keep" reasons, rechecked.** The decision to keep every 651 part stays (the owner's keep list). Only the reasons change:

| 651 part | Version 1 reason | After this change |
|---|---|---|
| Test plan | A closeout done-criterion | Still true: the Test plan stays a closeout done-criterion |
| Fix approach | A closeout done-criterion | No longer true. Keep for: tests that pin it (`tests/skills/test_issue_protocol.py:806-841,871-886`), the worker agents and four templates, issues already filed, and its use as the proposal brainstorm and design start from. Closeout treats it as background |
| Priority | Grouped with the others | Never a closeout criterion; keep for the same test and template reasons |
| "Not known yet" ban | Churn if rolled back, and closeout reads the sections | The closeout reason holds for the Test plan only (an unknown there is an uncheckable done-criterion); keep the ban uniformly for churn and consistency |
| "Roll back all of 651" (rejected) | It breaks closeout, tests and posted issues | It breaks tests, templates and posted issues; the Test plan still feeds closeout |

**What the tests can prove (TR-22 to TR-25).** The done judgment itself is made by a model session, so a test cannot prove the judgment. It proves what the script lets through and what the protocol text says. Test case: a `done` verdict with `[acceptance]` and `[test_plan]` criteria delivered by a pull request whose files differ from the files the issue's Fix approach names is accepted by `settle.sh`; a verdict with a `[fix_approach]` criterion is refused; the three source lists agree and hold no `fix_approach`; the mirror is identical. The existing harness is `tests/skills/test_closeout_protocol.py` (the closed-set mutation at `:1735` replaces `[done_when]` with `[hunch]`; the same style fits a `[fix_approach]` mutation).

**Risks.** The three source files must change together and reach `~/.claude` together (`superclaude install --force`); old prose with the new script lets the session write `[fix_approach]` and be refused (`escalated why=no_verdict`). Test plan items often name files or commands of the filing-time approach; the one added sentence (decision 6) tells closeout to judge the behaviour, but a model session still decides.

### 4.9 The design step carries its output path and criteria append (owner change 4, decisions 1 and 2)

**The problem.** `refs/chains.md` says every design step gets `--output` and a criteria append (`:18`), and `refs/claim.md:103` repeats it inside one long sentence of Wave 5 step 2. This claim's `next-steps.md` had neither (DF-2 of version 1). That case was a `--stage spec` claim. Owner decision 1 leaves card-moved (`--stage`) claims completely untouched, so this design does not change that case: the carry check and every text edit apply only to claims without `--stage`.

**The change (FR-27, FR-29, FR-30).**

- For a claim without `--stage`, a `/sc:design` step of the final `next-steps.md` must carry `--output <design file>` and be followed directly by the criteria append whose `--to` names the same file. The existing carry rule (`refs/claim.md:103`, `refs/chains.md:18`) is not edited and no new prose sub-step is added near it: the enforcement is the check at step 2a, which rewrites once from the default row (rows `chains.md:12-13` already carry both) and then stops with `E-ROUTE-FLOOR`.
- `route_floor.py` holds a pure `design_carry(parsed)`. Its closed problem words: `design-output-missing` (a `/sc:design` step with no `--output <file>` of an allowed shape), `design-append-missing` (no append step right after it), `design-file-mismatch` (the append names a different file). The allowed `--output` shapes are the three `--to` shapes of section 4.1. The planning step after the design step is not checked (a model-written step cannot be parsed reliably enough).
- `route-floor check` refuses (exit 1) a `next-steps.md` that `design_carry` flags, at step 2a (one rewrite from the default row), `handoff-create` and `launch`. It never runs for a stage claim (section 4.1, order of judgment).
- The carry check applies to any claim without `--stage` whose chain has a `/sc:design` step, not only to medium and complex features (reading I applied, section 10).

**The limit.** The check proves a file; it does not prove that a model follows `next-steps.md`. The miss that prompted this change was on a stage claim, which this design does not cover (finding DF-5).

## 5. Flows

1. **Default claim** (complex feature). Wave 5 writes the unchanged default row (design with `--output`, then the append); step 2a: `held`; level and K resolve as today; the prompt is rendered as today; Wave 8 and `launch` re-check offline and pass; the agent runs per its level.
2. **Recommend skips the steps** (the #963 shape). Step 2a: `violated: missing-brainstorm`. The claim rewrites `next-steps.md` once from the default row, adds the `Route floor:` line, checks again; a second failure is STOP `E-ROUTE-FLOOR` before Wave 6.
3. **Step 2a skipped by the model.** Wave 8 `handoff-create` refuses with `refused:route-floor`; the final output says no agent may start. If a person launches anyway, `launch` refuses with `W-LAUNCH-FAILED`.
4. **Stale worktree copy.** The claim checkout file passes; the worktree copy is old: `launch` checks the copy and refuses.
5. **`--pipeline none`.** No Wave 7 or 8; only step 2a runs. The claim comment prints `Route floor: <result> (next-steps.md sha256 <16 hex>)` and says the check ran by the model only (FR-15).
6. **The owner moves a card** (Research, Spec, Plan, Implement or Debug). The watcher starts a `--stage` claim. It runs exactly as it does today: step 2a is skipped, no stage text changed, and the launch prompt carries a rendered stage block, so `handoff-create` and `launch` return `not applicable (stage)` before any rule or carry check.
7. **Closeout after a merge.** `/sc:closeout` builds its evidence file, reads the issue's acceptance criteria, Test plan and "Done when" list as criteria and the Fix approach as background. The merged change took a different approach but delivers every criterion: verdict `done`. A verdict line `[fix_approach] ...` is refused by `settle.sh`.
8. **Design carry, no stage.** A non-stage chain with a `/sc:design` step but no `--output`, or no append after it, is refused at step 2a (one rewrite from the default row), `handoff-create` and `launch`.

## 6. Skill text changes (summary)

All edits to `refs/claim.md`, `refs/chains.md` and `templates/next-steps.md` are added lines; no existing line of those three files changes, so no stage instruction changes (decision 1; section 8, TR-30).

`refs/claim.md`: new Wave 5 step 2a (skipped with `--stage`; floor and design carry); the `refused` branch of the final output (`:182-187`). `refs/chains.md`: the goal line "The issue body's Fix approach is an agent's proposal, not an approved plan." (`:47-54`); the rows and the stage chains are unchanged. `templates/next-steps.md`: `Route floor: <held | applied, /sc:recommend started at <command> | not applicable>` only without `--stage`. `templates/claim-comment.md`: the `--pipeline none` result line (FR-15). `SKILL.md`: `E-ROUTE-FLOOR` row; `handoff_status` gains `refused` (`:148`). Issue 651 (FR-23): `create.md:80` sentence; one identical `Status: proposed at filing; not an approved plan.` line in the four issue templates; the generic example names `/sc:brainstorm`, `/sc:design`, `/sc:workflow`, `/sc:implement` for a medium or complex feature and keeps its current wording for a simple one; no worker-agent or `PLAN_SECTIONS_RULE` edits. Closeout (FR-24 to FR-26): section 4.8.

## 7. The honest guarantee

> For a feature whose `issue-summary.md` says medium or complex, or cannot be read, claimed without `--stage`: `handoff-create` and `launch` refuse unless the steps of `next-steps.md` put `/sc:brainstorm` and then `/sc:design` before the first `/sc:workflow`, `/sc:implement`, `/task` or `/sc:task` step. How far an agent runs after that stays as today: the `--pipeline` level sets it. Not mechanically covered: `--pipeline none` (only the model-run check), a typed `--stage` (the owner's way to skip), an agent started outside `launch`, a misjudged type or complexity, and an agent that does not follow `next-steps.md` in order.

Further statements, each with its own limit:

- **Card moving.** Claims made with `--stage` are untouched: no check and no text change. The floor and the design carry do not apply to them, and the miss that prompted change 4 (a stage claim's `/sc:design` step without `--output` or append) is not fixed by this design.
- **Closeout.** `settle.sh` refuses a verdict that counts the Fix approach as a criterion, so closeout cannot call an issue not done for choosing a different approach. It does not prove the model's judgment of the acceptance criteria or the Test plan.
- **Design carry.** For a claim without `--stage`, `route-floor check` refuses a `/sc:design` step with no `--output` or no matching criteria append at the same three places. It proves the file, not that a model follows it.

The check proves the order of steps in a file, not that brainstorm and design were done well. Tests prove wording and refusals, not an agent's obedience.

## 8. Test design (maps TR-01 to TR-31)

| Area | File | Covers |
|---|---|---|
| Parser, rule, result words, append shapes, `design_carry`, stage exemption | `tests/issue_pipeline/test_route_floor.py` (new) | TR-01 to TR-04, TR-07, TR-20, TR-21, TR-26, TR-28 to TR-31 |
| `handoff-create` refusal, no record written, no network call | `tests/issue_pipeline/test_handoff_cli.py` (add) | TR-05, TR-06, TR-12 |
| `launch` refusal and stale copy | `tests/skills/test_launch_prompt_handoff.py` (add) | TR-08, TR-09 |
| Skill text wiring: step 2a between Wave 5 steps 2 and 3, `E-ROUTE-FLOOR`, `refused`, the goal line, guarantee wording, example wording; the stage passages of `claim.md`, `chains.md`, `launch-prompt.md` and `templates/next-steps.md` are pinned unchanged | `tests/skills/test_issue_protocol.py` (add) | TR-15, TR-17, TR-19, TR-27, TR-30 |
| Closeout: done verdict without a Fix approach criterion accepted, `[fix_approach]` refused, source lists agree, plugin mirror identical | `tests/skills/test_closeout_protocol.py` (add) | TR-22 to TR-25 |

The regression (TR-01 to TR-03): a #963-shaped step list (`/sc:workflow`, `/sc:implement`) for a feature complex summary is refused; deleting brainstorm, deleting design, swapping them, and putting `/sc:workflow` (or `/sc:task`, TR-31) before them each fail. Passing cases (TR-20, TR-21): brainstorm, design, workflow, implement is held; the rendered Feature medium and complex rows are held; extra `/sc:research`, `/sc:analyze` or `/sc:spec-panel` steps do not break a held chain. Change 3 (TR-22): a merged change that meets the acceptance criteria and the Test plan by a different approach than the Fix approach gets a `done` verdict that `settle.sh` accepts. Change 4 (TR-26, TR-29): a claimed medium or complex feature's `next-steps.md` (the rendered default rows and a claim-shaped file) carries `--output <design file>` on the design step and the append step with the same file; removing either fails at all three call sites. Decision 1 (TR-30): a stage claim, whose launch prompt carries a rendered stage block, returns `not applicable (stage)` for a chain with no brainstorm, no design, a design step with no `--output` and no append; and the stage passages are byte-identical to values pinned in the test (a sha256 of each passage, taken from the files before this fix). Fixtures are hand-written strings or temporary files, never the untracked #963 files; where they live follows the conventions of `tests/issue_pipeline/` (UNVERIFIED). No waiver, review-block, K or `full-submit` test exists any more.

## 9. Findings

Renumbered in revision 1: DF-1 below was DF-5 in version 1; DF-2 (the version 1 process note, DF-8) is kept as history; DF-3 to DF-6 were new in the revision; DF-7 is new with the owner decisions. The change list at the top refers to the version 1 numbers.

- **DF-1 (tests location).** Package tests go in `tests/issue_pipeline/`, not `tests/skills/test_issue_route_floor.py` as the version 1 requirements listed.
- **DF-2 (process, covered only for claims without `--stage`).** This claim's `next-steps.md` gave `/sc:design` no `--output` and no criteria append step. The design was written to `<brainstorm dir>/design-spec.md`, the path the carry rule names; the append was not run because `next-steps.md` did not list it, and no `criteria.md` exists for this issue (the issue states no acceptance criteria), so the append would only print "criteria handoff unchecked". This claim ran with `--stage spec`, so section 4.9 does not reach it.
- **DF-3 (simplification).** With no GitHub read, `launch` needs no repo, `handoff-create` needs no network and the check is a pure function of three files.
- **DF-4 (grammar defect in version 1, fixed in 4.1).** The version 1 append grammar needed a resolved `--to` path, but the default rows write the placeholder `<brainstorm dir>/design-spec.md`; the default rows would have been refused as a shell step. The grammar now accepts the placeholder and the two resolved shapes.
- **DF-5 (scope of the carry fix, decided by the owner).** The case that prompted change 4 was a `--stage spec` claim. By decision 1 stage claims are untouched, so this design fixes the carry for claims without `--stage` only.
- **DF-6 (closeout has three copies of one list).** The source set sits in `done-check.md:42`, `templates/done-verdict.md:1,11` and `settle.sh:476`, with a `plugins/` mirror and a line in `docs/designs/sc-closeout.md:346`; they must change together.
- **DF-7 (prose and enforcement now differ for stage claims).** `refs/chains.md:18` and `refs/claim.md:103` say the carry rule covers stage chains. Decision 1 leaves those sentences as written, so for stage claims the rule stays prose and nothing enforces it. I did not edit it. If the owner later wants it enforced for card-moved claims, that is a separate change to the stage text.

## 10. Owner decisions

Recorded from `.dev/issues/1083/owner-decisions-1.md` (Clay, 2 Dec 2026). The owner approved revision 1 with these answers; no owner decision is open.

| # | Decision | Effect on this design |
|---|---|---|
| 1 | Card moving stays untouched (the owner's words: "leave card moving untouched"). Claims with `--stage` get no change of any kind: no text edit to the stage instructions in `refs/claim.md`, `refs/chains.md`, the stage chains or the launch-prompt stage blocks, and no check. The floor and the design carry apply only to claims without `--stage` | Removed the stage-chain write-out (old FR-28), the template design example and the new Wave 5 sub-step 2b; reworded FR-27 and FR-30; added SK-02, TR-30; TR-27 now pins the stage text; stage exemption comes first in `decide` (4.1); acceptance criteria 12 to 14 |
| 2 | OD-7 yes: enforce the design carry, for claims without `--stage` only | Section 4.9 and FR-30: the check refuses a missing `--output` or append for non-stage claims; card-moved claims are not checked |
| 3 | OD-3 yes: `--pipeline none` and a typed `--stage` stay outside the floor, and the guarantee says so | Section 7 states both as not mechanically covered |
| 4 | OD-4 yes: a follow-up issue for `sc-recommend/SKILL.md:60`; the coordinator files it, not this session | No change to the design. I have not filed it |
| 5 | OD-6: keep reading (a), add `/sc:task` to the set of build steps | FR-03 and 4.1: the set is `/sc:workflow`, `/sc:implement`, `/task` and `/sc:task`; TR-31 added |
| 6 | OD-8 yes: add one sentence to `done-check.md`: judge a Test plan item by the behaviour it checks, not by the file or command it names | Section 4.8 and FR-24 |
| 7 | The closeout change (change 3) stays in this fix | Section 4.8 stays; FR-24 to FR-26, TR-22 to TR-25 |

Readings I applied that the owner's text did not state (change them in review if wrong):

- **The carry check covers any claim without `--stage` that has a `/sc:design` step**, not only medium and complex features. The default rows are the only ones with design steps today, so in practice it is the same set.
- **No new prose sub-step 2b.** The existing carry sentence in `claim.md` Wave 5 step 2 sits in the same long line as the `--stage` instructions, which decision 1 says not to edit. Enforcement is the check at step 2a instead.

Residual, for the owner's information: DF-7 (the prose says stage chains are covered, the enforcement does not reach them) and DF-2 (the miss that started change 4 was on a stage claim).

## 11. Risks and UNVERIFIED items

- A chain can hold the floor and still skip the work: an agent may run brainstorm and design badly or not follow the file in order. The check proves order in a file only.
- Other steps are allowed anywhere (owner's choice), so a held chain may still run `/sc:research` or `/sc:analyze` first.
- Closeout files must change and be installed together (4.8); a mix of old prose and new script refuses a `[fix_approach]` line.
- Older issues with only a Fix approach get the weaker title-and-first-paragraph criterion.
- The stage exemption relies on the code-rendered stage block of the launch prompt (`launch-prompt.md:4-7`); a missing or hand-edited prompt gives no exemption and the floor applies, which fails toward a refusal.
- UNVERIFIED: that a `superclaude` command is on the PATH wherever `orca_worktree.py` runs (the design refuses with `route floor: not checked` when it is not); fixture location convention; how `plugins/superclaude/` is refreshed from `src/`; whether the stage text pins of TR-30 can be taken from `origin/integration` or must be generated at implementation time.
- Not run: no test, no code and no GitHub call was made for this design or this revision.

## 12. Revision 1 of the plan: faults of the first plan that this plan must correct

This section is added by the plan's review (`.dev/reflect/pre-designSpec-20261202184122/REPORT.md`, 4 blocking and 11 medium findings). It records faults of the first plan (package `TASK-WF-designSpec-20261202-183008`, archived); it changes no design decision of sections 1 to 11. Finding ids F-01 to F-19 are those of that report.

Blocking, to be fixed in this plan:

- F-01. The closeout text change makes `tests/skills/test_closeout_protocol.py:3858` fail: that line pins the phrase "the issue's own plan and done criteria" of `done-check.md:9`. The task that changes `done-check.md:9` also changes that pinned phrase, and its acceptance check names the right test file for the mirror test (`tests/commands/test_closeout_command.py`, not `test_closeout_protocol.py`).
- F-02. The acceptance check of the floor-rule task must name only the table rows that task can meet. The row "the same with the append left out" (4.1) needs `design_carry` and is checked in the design-carry task.
- F-03. TR-29 requires the refusal of a design step without `--output` and of one without the append at all three call sites: the library, `handoff-create` and `launch`, and through the verb as step 2a calls it (no `--launch-prompt`). The tests of the plan must cover the launch site and the verb.
- F-04. The sha256 of `next-steps.md` posted for `--pipeline none` (FR-15) must be the hash of the final file. Wave 5 step 4 writes the `Plan boundary` line after step 2a, and the `Route floor:` line needs a writer on a passing check; the hash is therefore taken from a re-run of the verb on the final file.

Medium, the new plan must not repeat them:

- F-05. A held chain is fed to the verb, `handoff-create` and `launch` in one parity case (TR-07).
- F-06. An unreadable Type with the Feature complex row is held and with the #963 shape is violated (TR-04); a bug with unreadable Complexity and a simple feature are not applicable.
- F-07. Acceptance criterion 9 asks for `make sync-dev` and `make verify-sync` after the last skill edit.
- F-08. With `--json` the verb prints only the JSON object.
- F-09. The held chain of the tests carries `--output` and the append; extra steps come after the append.
- F-10. The closeout design document edit covers lines 346 and 351 and leaves the dated ruling at line 23 as it is.
- F-11. The guarantee paragraph says that a malformed or shell step is refused for any claim without `--stage`.
- F-12. The `superclaude` stub of the launch tests arrives in the same task as the launch change, so no existing launch test is red between two tasks.
- F-13. The floor check in `handoff-create` runs after the input and level checks, so `bad-level` and the input refusals keep their reasons.
- F-15. Every default row of `refs/chains.md` parses with no problem.

Not part of this plan (follow-up, owner decides): F-14, three user docs (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`) repeat the wording this fix changes; no requirement names them.

## Revision 1

- Replaces package: TASK-WF-designSpec-20261202-195237 (archived under .dev/tasks/archive/TASK-WF-designSpec-20261202-195237/)
- Review report: .dev/reflect/pre-designSpec-20261202200207/adversarial/adversarial/merged-findings.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
