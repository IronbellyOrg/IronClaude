7f6e1c5eb4d97ce0d3c7730fa054f78e6ed1e8b9
Review one task for spec compliance.

Task brief: ## Task 17: Compare the repaired pr-submit skill with the eight top skills

Depends on: Task 13, Task 16

Covers the review's guideline-fit conclusion (see ./source.md section 2, the pr-submit part table, and section 3) and the criterion that no size or file-count limit is added.

Read `SKILL.md` of each of `sc-issue-protocol`, `sc-brainstorm-protocol`, `sc-workflow-protocol`, `sc-implement-protocol`, `sc-pr-submit-protocol`, `sc-post-release-protocol`, `sc-troubleshoot-protocol` and `sc-reflect-protocol` under `src/superclaude/skills/`, and the checklist of `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`. Write `./artifacts/top-skills-comparison.md`: for the pr-submit skill after this plan, one row per practice (explicit load points, stop and resume behaviour, the result record and its fields, error rows per scenario, a place that owns a cross-cutting option, proof on a real install) saying where the top skills do it, where pr-submit does it with the file and line, and any gap that remains (for example that no live model run of a frozen pull request exists yet, which issue 1276 leaves to the rehearsal in issue 1267).

Acceptance criteria (ids in source order):
T17.AC1: The comparison names a real file and line for every claim, and contains no line-count, word-count or file-count figure used as a standard.
T17.AC2: A remaining gap is stated plainly as a gap with its owner, not described as fixed.
T17.AC3: The comparison states that no live model run of a frozen pull request exists (P1).
Global constraints: ## Constraints
- Add no size, line-count or file-count limit anywhere: no new test, constant or sentence that caps a skill, command, reference, plan or diff. Existing assertions and guidance of that kind are for issue 1379 and pull request 1381 to remove or keep; this plan edits none of them and does not remove the developer guide's real size guidance (group C of the review's section 6). Judge the pr-submit skill against the practice of the eight top skills (issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot, reflect) and the developer guide checklist, not against figures.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and confirm with `make verify-sync`. Stage no path of the project's `.claude` mirror except `.claude/settings.json`. Do not edit `CLAUDE.md` (guard tests tied to issue 769 refuse it); any patch it needs goes under `./artifacts/` and is listed in the pull request body as waiting for the issue 769 owner.
- Use `uv run` for every Python and test command. Use no `rm` command: scratch folders come from `mktemp -d` and stay; a test may remove its own temporary files with Python code inside `tmp_path`.
- Shared files (`tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`) are edited by other workers at the same time: keep every addition on a conflict and merge `origin/integration` before each push.
- Phases 1, 2 and 5 touch the runbook, the parity script, their tests and the disposition records. Phases 3 and 4 touch the pr-submit skill, command, references, user guides and `tests/pr_submit`. The two groups share no file, so they may go out as separate pull requests, each cut from `origin/integration` and never stacked on another pull request's branch, each opened through `/sc:pr-submit --monitor 3`. Nothing is merged. The only writes to GitHub that the tasks make themselves are the one issue filed in Task 14 and the one comment posted in Task 15; every other GitHub write goes through the pull requests.
- Create nothing on GitHub for OI-1: the staging branch, its ruleset, the hook install, the vendor bot settings and the parity run are owner-run admin work and stay OWNER-GATED. Issue 1268 stays open and no text says staging is ready.
- Owner choices taken without asking, on the authority of the launch prompt of issue 1388 and rule 4 of the brief (take the review's recommendation, or the safer option, and record it with what flipping it would change): they are recorded under "Answered by the builder" in `.dev/issues/1388/progress.md`. CR-02 records the freeze by reusing the existing `run_started` event (a lost flag fails open to level 3, so recording is the safer option); CR-03 gives the fallback review the level `L1+` and a frozen run passes `--no-remediation-offer`; CR-04 appends one clause to the Wave 4 bullet and leaves the plan gate line and its registry key alone; CR-05 rejects an empty reference instead of picking another merged pull request; CR-09 adds the pattern test and leaves the three loaders as they are.
- Tests are split by what they guard. A defect case guards a behaviour that is wrong today: it fails before the change and passes after it. A preservation case guards a behaviour that already works and must keep working: it passes before and after the change. Each task that adds tests names its preservation cases in its acceptance criteria and saves the run taken before the fix as `./artifacts/t<N>-before.log` (N is the task number; the log shows the defect cases failing and the preservation cases passing); the fix saves the passing run as `./artifacts/t<N>-after.log`. A task whose tests are all preservation cases says so and gives its own proof that the tests can fail.
- The final whole-plan checks belong to the executor: the full repository suite, lint (`make lint`), the format check and `make verify-sync`, with the actual command output saved under `./artifacts/`. They also include a search of `./artifacts/` and of the pull request body text written at the pull request step, which must find no sentence that calls the reference-model tests a live run (P1).
Start sha: 7f6e1c5eb4d97ce0d3c7730fa054f78e6ed1e8b9
Diff against the start snapshot: 
--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/top-skills-comparison.md
# The repaired pr-submit skill against the eight top skills (Task 17)

Written 2026-12-15 from the files as they are in this checkout after Tasks 1 to 13. Paths are under `src/superclaude/skills/` unless they start with `docs/`, `tests/` or `src/superclaude/commands/`. The eight top skills are the ones the review names: issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot and reflect (each `sc-<name>-protocol/SKILL.md`). The checklist is `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, section 5.10, from line 781.

No size, line-count or file-count figure is used as a standard here. The checklist has a size item (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:787`) and a size hint for the command layer (`:785`); this comparison does not apply either, because removing invented size limits belongs to issue 1379 and pull request 1381.

## Practice by practice

### 1. Explicit load points (when each ref is read)

- Top skills: implement names the refs and the condition for each (`sc-implement-protocol/SKILL.md:17`, `:18`); issue says "Load `refs/claim.md` now" and "Load `refs/create.md` now" at the start of each mode (`sc-issue-protocol/SKILL.md:100`, `:115`); workflow names the ref under each wave heading (`sc-workflow-protocol/SKILL.md:45`, `:61`, `:83`, `:99`, `:107`). The checklist asks for this (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:792`).
- pr-submit: the wave map says which ref each wave loads, under the heading "refs are LAZY-loaded per wave, never pre-loaded" (`sc-pr-submit-protocol/SKILL.md:302`), for example `refs/merge-guard.md` only on `--resume` or when the run log holds guard events (`:307`, `:308`).
- Gap: none against the top skills. The frozen-head change added no new ref, so no load point was needed.

### 2. Stop and resume behaviour

- Top skills: implement has a STOP table with a code per stop (`sc-implement-protocol/SKILL.md:33`) and loads `refs/ledger.md` for the ledger and resume (`:17`).
- pr-submit: `--resume` is a documented option that rebuilds state from the run log (`sc-pr-submit-protocol/SKILL.md:239`); the error table has a crash row that names a three-way recovery (`:405`). After this work a frozen run records the freeze, and a resume reads it, so `--resume` keeps the freeze with no retyped flag: the `--frozen-head` option row (`:242`) and the frozen head bullet, Recording and Resume sentences (`:329`); in code, `rebuild_state()["frozen_head"]` at `src/superclaude/pr_submit/run_log.py:302-304` and `RunConfig.recorded_frozen_head` at `src/superclaude/pr_submit/fsm.py:1024`.
- Gap 1: `--worktree` is still not recorded, so it must be typed again with `--resume` (`sc-pr-submit-protocol/SKILL.md:243`, `:270`). Owner: the pr-submit skill owner; not part of the review's findings.
- Gap 2: in the reference model, a recorded freeze clamps the ordinal and picks the frozen report (`src/superclaude/pr_submit/fsm.py:1031-1040`), but the conflict-tier clamp is applied only in the argument parser from the typed flag (`src/superclaude/pr_submit/fsm.py:161-163`). The skill text covers it for a resumed run ("treats the run as frozen when that value or the typed flag says so", `sc-pr-submit-protocol/SKILL.md:329`), so the gap is in the model, not in the instruction the agent follows. Owner: the pr-submit skill owner, as a follow-up to issue 1276.

### 3. The result record and its fields

- Top skills: issue prints a return contract last, even after a STOP (`sc-issue-protocol/SKILL.md:126`); brainstorm, troubleshoot and reflect each have one (`sc-brainstorm-protocol/SKILL.md:335`, `sc-troubleshoot-protocol/SKILL.md:63`, `sc-reflect-protocol/SKILL.md:719`). The checklist asks for return fields for composability (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:794`).
- pr-submit: an Output Contract (`sc-pr-submit-protocol/SKILL.md:272`) with a new `frozen_head` row (`:296`) and a paragraph on what a frozen run reports (`:300`). A text test pins the row (`tests/pr_submit/test_static_grep.py:1056`).
- Gap: the block is printed by the agent following the skill text; no code builds it, so the `frozen_head` field is pinned by a text test and by the run log key, not by an output builder. Owner: the pr-submit skill owner; the same is true of the other fields of the block.

### 4. Error rows per scenario

- Top skills: brainstorm has an error handling matrix (`sc-brainstorm-protocol/SKILL.md:396`), troubleshoot an Error Handling section (`sc-troubleshoot-protocol/SKILL.md:651`), reflect a matrix (`sc-reflect-protocol/SKILL.md:1451`), issue an Error handling section (`sc-issue-protocol/SKILL.md:186`), implement a STOP table (`sc-implement-protocol/SKILL.md:33`).
- pr-submit: an Error Handling table with one row per scenario (`sc-pr-submit-protocol/SKILL.md:383`, rows `:387` to `:405`), including the foreign operation, worktree and conflict stops. The "Behind base branch" row (`:388`) was kept as it was, and the Will Not Do line now says the pull request head is never changed by merging the base into it (`:377`).
- Gap: the frozen scenarios (a frozen run whose pull request still conflicts and so skips the CI wait with `pr_conflicting`; a frozen run when Augment declines) are described in the Wave 0 bullet and Wave 8a (`sc-pr-submit-protocol/SKILL.md:329`, `:342`) but have no row in the Error Handling table. Owner: the pr-submit skill owner; a follow-up, not a review finding.

### 5. A place that owns a cross-cutting option

- Top skills: implement owns `--commit-tasks` in a ref loaded only when the flag is present (`sc-implement-protocol/SKILL.md:18`); issue owns `--prepare` in `refs/prepare.md` (`sc-issue-protocol/SKILL.md:33`, `:106`, `:124`); reflect lists its flags and their effects in one section (`sc-reflect-protocol/SKILL.md:71`).
- pr-submit: `--merge-guard` has `refs/merge-guard.md` (`sc-pr-submit-protocol/SKILL.md:241`, `:307`, `:308`). `--frozen-head` has its option row (`:242`) and one Wave 0 bullet that owns the rule (`:329`); the state machine and loop guard refs each carry one sentence about the recorded freeze (`sc-pr-submit-protocol/refs/state-machine.md:101`, `sc-pr-submit-protocol/refs/loop-guard.md:108`); a text test checks the state machine one (`tests/pr_submit/test_static_grep.py:930`).
- Gap: `--frozen-head` has no ref of its own, while `--merge-guard` and the top skills' owned flags do. This work did not move it, because a move is a restructure and not a fix for any review finding. Owner: the pr-submit skill owner, as an option if the bullet grows again.

### 6. Proof on a real install

- Top skills: post-release runs the real install path in a fresh throwaway environment and says a failed or un-attempted install is never marked done (`sc-post-release-protocol/SKILL.md:131`, `:191`). The issue command states what ran and passed on a named date and what was still not observed (`src/superclaude/commands/issue.md:16`).
- pr-submit: the release script uses the frozen command (`sc-release-protocol/scripts/release.sh:537`) and the tests drive the reference model (`tests/pr_submit/test_autonomy_gates.py:226`, `:271`, `:296` to `:340`; model at `src/superclaude/pr_submit/fsm.py:1031-1040`).
- **Gap, stated plainly (P1): no live model run of a frozen pull request exists.** The tests above run the reference model, which is code written beside the skill; they are not a model following `sc-pr-submit-protocol/SKILL.md`, so they are not proof of one, and nothing in this work claims they are. Issue 1276 itself says the clamp is a protocol rule the model follows, not a mechanical push block (its Drawback sentence), and leaves the check of actual no-push behaviour to the later scratch repository rehearsal in issue 1267 (an acceptance item of its body). Owner: issue 1267, whose rehearsal runs the frozen command and reads the result block and the run log. Until then the frozen run is documented and unit-tested, not observed.

## What this comparison does not claim

- It does not claim the skill is complete against the top skills: gaps 1 and 2 of practice 2, the one in 3, 4, 5 and the missing live run in 6 are open, each with an owner.
- It does not use the reference-model tests as evidence of a live run (see practice 6).

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: none (a comparison artifact; no source or test file changed, test extras skipped). Every file:line in the artifact can be checked in this checkout (skills under src/superclaude/skills/, guide under docs/developer-guide/, code under src/superclaude/pr_submit/, tests under tests/pr_submit/). Issue 1276's body (for the Drawback sentence and the rehearsal item that names issue 1267) is copied read-only at /tmp/impl-1388/chk.rGciQh/1276.md. The parent scanned the artifact: no digit followed by lines, words or files, no 'under N', no 'about N', no dash characters. The checklist's size item (guide :787) and the command-layer size hint (:785) are named only to say they are not applied. Check that no claim is described as fixed when it is a gap, that each gap has an owner, and that the artifact states that no live model run of a frozen pull request exists (P1).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
