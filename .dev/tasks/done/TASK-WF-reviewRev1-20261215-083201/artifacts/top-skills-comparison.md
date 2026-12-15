# The repaired pr-submit skill against the eight top skills (Task 17)

Written 2026-12-15 from the files as they are in this checkout after Tasks 1 to 13. Paths are under `src/superclaude/skills/` unless they start with `docs/`, `tests/` or `src/superclaude/commands/`. The eight top skills are the ones the review names: issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot and reflect (each `sc-<name>-protocol/SKILL.md`). The checklist is `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, section 5.10, from line 781.

No size, line-count or file-count figure is used as a standard here. The checklist has a size item (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:787`) and a size hint for the command layer (`:785`); this comparison does not apply either, because removing invented size limits belongs to issue 1379 and pull request 1381.

## Practice by practice

### 1. Explicit load points (when each ref is read)

- Top skills: implement names the refs and the condition for each (`sc-implement-protocol/SKILL.md:17`, `:18`); issue says "Load `refs/claim.md` now" and "Load `refs/create.md` now" at the start of each mode (`sc-issue-protocol/SKILL.md:100`, `:115`); workflow names the ref under each wave heading (`sc-workflow-protocol/SKILL.md:45`, `:61`, `:83`, `:99`, `:107`). The checklist asks for this (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:792`).
- pr-submit: the wave map says which ref each wave loads, under the heading "refs are LAZY-loaded per wave, never pre-loaded" (`sc-pr-submit-protocol/SKILL.md:302`), for example `refs/merge-guard.md` only on `--resume` or when the run log holds guard events (`:307`).
- Gap: none against the top skills. The frozen-head change added no new ref, so no load point was needed.

### 2. Stop and resume behaviour

- Top skills: implement has a STOP table with a code per stop (`sc-implement-protocol/SKILL.md:33`) and loads `refs/ledger.md` for the ledger and resume (`:17`).
- pr-submit: `--resume` is a documented option that rebuilds state from the run log (`sc-pr-submit-protocol/SKILL.md:239`); the error table has a crash row that names a three-way recovery (`:405`). After this work a frozen run records the freeze, and a resume reads it, so `--resume` keeps the freeze with no retyped flag: the `--frozen-head` option row (`:242`) and the frozen head bullet, Recording and Resume sentences (`:329`); in code, `rebuild_state()["frozen_head"]` at `src/superclaude/pr_submit/run_log.py:302-304` and `RunConfig.recorded_frozen_head` at `src/superclaude/pr_submit/fsm.py:1024`.
- Gap 1: `--worktree` is still not recorded, so it must be typed again with `--resume` (`sc-pr-submit-protocol/SKILL.md:243`, `:270`). Owner: the pr-submit skill owner; not part of the review's findings.
- Gap 2: in the reference model, a recorded freeze clamps the ordinal and picks the frozen report (`src/superclaude/pr_submit/fsm.py:1031-1040`), but the conflict-tier clamp is applied only in the argument parser from the typed flag (`src/superclaude/pr_submit/fsm.py:161-163`). The skill text covers it for a resumed run ("treats the run as frozen when that value or the typed flag says so", `sc-pr-submit-protocol/SKILL.md:329`), so the gap is in the model, not in the instruction the agent follows. Owner: the pr-submit skill owner, as a follow-up to issue 1276.

### 3. The result record and its fields

- Top skills: issue prints a return contract last, even after a STOP (`sc-issue-protocol/SKILL.md:126`); brainstorm, troubleshoot and reflect each have one (`sc-brainstorm-protocol/SKILL.md:335`, `sc-troubleshoot-protocol/SKILL.md:63`, `sc-reflect-protocol/SKILL.md:719`). The checklist asks for return fields for composability (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:794`).
- pr-submit: an Output Contract (`sc-pr-submit-protocol/SKILL.md:272`) with a new `frozen_head` row (`:296`) and a paragraph on what a frozen run reports (`:300`). A text test pins the row (`tests/pr_submit/test_static_grep.py:1056`).
- Gap: the block is printed by the agent following the skill text; no code builds it (the reference model's own return object, `SkillResult` at `src/superclaude/pr_submit/models.py:211`, is what tests assert on and has no `frozen_head` field), so the `frozen_head` field is pinned by a text test and by the run log key, not by an output builder. Owner: the pr-submit skill owner; the same is true of the other fields of the block.

### 4. Error rows per scenario

- Top skills: brainstorm has an error handling matrix (`sc-brainstorm-protocol/SKILL.md:396`), troubleshoot an Error Handling section (`sc-troubleshoot-protocol/SKILL.md:651`), reflect a matrix (`sc-reflect-protocol/SKILL.md:1451`), issue an Error handling section (`sc-issue-protocol/SKILL.md:186`), implement a STOP table (`sc-implement-protocol/SKILL.md:33`).
- pr-submit: an Error Handling table with one row per scenario (`sc-pr-submit-protocol/SKILL.md:383`, rows `:387` to `:405`), including the foreign operation, worktree and conflict stops. The "Behind base branch" row (`:388`) was kept as it was, and the Will Not Do line now says the pull request head is never changed by merging the base into it (`:377`).
- Gap: the frozen scenarios (a frozen run whose pull request still conflicts and so skips the CI wait with `pr_conflicting`; a frozen run when Augment declines) are described in the Wave 0 bullet and Wave 8a (`sc-pr-submit-protocol/SKILL.md:329`, `:342`) but have no row in the Error Handling table. Owner: the pr-submit skill owner; a follow-up, not a review finding.

### 5. A place that owns a cross-cutting option

- Top skills: implement owns `--commit-tasks` in a ref loaded only when the flag is present (`sc-implement-protocol/SKILL.md:18`); issue owns `--prepare` in `refs/prepare.md` (`sc-issue-protocol/SKILL.md:33`, `:106`, `:124`); reflect lists its flags and their effects in one section (`sc-reflect-protocol/SKILL.md:71`).
- pr-submit: `--merge-guard` has `refs/merge-guard.md` (`sc-pr-submit-protocol/SKILL.md:241`, `:307`, `:308`). `--frozen-head` has its option row (`:242`) and one Wave 0 bullet that owns the rule (`:329`); the state machine and loop guard refs each carry one sentence about the recorded freeze (`sc-pr-submit-protocol/refs/state-machine.md:101`, `sc-pr-submit-protocol/refs/loop-guard.md:108`); the text tests pin the skill bullet's recording and resume sentences (`tests/pr_submit/test_static_grep.py:1035-1050`), and the one at `:930` pins only the state machine's 1276 paragraph; no text test reads the freeze sentence in either ref.
- Gap: `--frozen-head` has no ref of its own, while `--merge-guard` and the top skills' owned flags do. This work did not move it, because a move is a restructure and not a fix for any review finding. Owner: the pr-submit skill owner, as an option if the bullet grows again.

### 6. Proof on a real install

- Top skills: post-release runs the real install path in a fresh throwaway environment and says a failed or un-attempted install is never marked done (`sc-post-release-protocol/SKILL.md:131`, `:191`). The issue command states what ran and passed on a named date and what was still not observed (`src/superclaude/commands/issue.md:16`).
- pr-submit: the release script uses the frozen command (`sc-release-protocol/scripts/release.sh:537`) and the tests drive the reference model (`tests/pr_submit/test_autonomy_gates.py:226`, `:271`, `:296` to `:340`; model at `src/superclaude/pr_submit/fsm.py:1031-1040`).
- **Gap, stated plainly (P1): no live model run of a frozen pull request exists.** The tests above run the reference model, which is code written beside the skill; they are not a model following `sc-pr-submit-protocol/SKILL.md`, so they are not proof of one, and nothing in this work claims they are. Issue 1276 itself says the clamp is a protocol rule the model follows, not a mechanical push block (its Drawback sentence), and leaves the check of actual no-push behaviour to the later scratch repository rehearsal in issue 1267 (an acceptance item of its body). Owner: issue 1267, whose rehearsal runs the frozen command and reads the result block and the run log. Until then the frozen run is documented and unit-tested, not observed.

## What this comparison does not claim

- It does not claim the skill is complete against the top skills: gaps 1 and 2 of practice 2, the one in 3, 4, 5 and the missing live run in 6 are open, each with an owner.
- It does not use the reference-model tests as evidence of a live run (see practice 6).
