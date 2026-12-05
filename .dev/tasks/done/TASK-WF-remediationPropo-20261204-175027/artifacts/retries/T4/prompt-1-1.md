40c046466657fe29d985e5ddc146acad980b1db4
Review one task for spec compliance.

Task brief: ## Task 4: Add the gate step to the launch-prompt submit block

Depends on: Task 1

Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, block `submit` (lines 45-53). Insert a new step after the commit step and before the push step (so the gate reads the head that the push and Wave 0 of `/sc:pr-submit` will see): run `uv run --no-project <installed sc-workflow-protocol skill>/scripts/remediate.py gate --root .` (F6: when the rendered prompt carries the claim's recorded base branch, add `--base origin/<that branch>`; otherwise leave `--base` out and the gate uses the repository's own default branch; the installed copy under the home Claude folder first, the project copy of the skill second, as Wave 4R of the workflow protocol names them). On exit 1: do not push (the local commit stays and publishes nothing); save the gate JSON under `.dev/issues/<N>/` and list it on the `artifacts:` line; apply the stop definition of `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (Task 5): write outcome `partial`, end the final message with a `DECISION NEEDED:` line naming the blocker ids and the head sha, and stop. Same wording shape as steps 1 and 2. Renumber the later steps. The step points at the stop definition that Task 5 writes, so Task 4 and Task 5 are committed together.

Update the tests that pin the block: `tests/skills/test_launch_prompt_handoff.py` (the copied step text at line 45 and the order checks at lines 148-149) and `tests/skills/test_issue_orca_worktree.py` (`test_pr2_prompt_submit_adds_the_submit_block`, line 1184, and the PR-token checks near lines 1142-1260). F1: also update `tests/skills/test_worker_contract.py`, which pins the push step line ("Push the current feature branch...", currently step five) as a registry key near line 4074; change that key together with the renumbering. Re-check the commit step line near line 4058: it stays valid because the new step comes after it.

Acceptance criteria:
- [T4.AC1] The rendered full `--submit` prompt contains the gate step after the commit step ("Commit with") and before the push step; the worktree-level prompt is unchanged.
- [T4.AC2] `uv run pytest tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py -v` passes (F1).
- [T4.AC3] No other prompt block (`planfull`, `implementfull`, the worktree-level block) changes.
Global constraints: ## Constraints

- The four owner decisions in the source are decided and are not reopened: cap of 3 (6a); head-bound approval record written by a coordinator-only verb, with the owner-approved amendment of `src/superclaude/core/WORKER-CONTRACT.md` line 301, and an explicit owner "fix on a copy" order may override the more-than-six rule (6b); the pre-push hook feasibility spike and a later hook commit if it can work (6c); the contract carries a digest of the reviewed plan text and the gate compares it (6d).
- Edit only under `src/superclaude/`, `plugins/superclaude/` (mirrors) and `tests/`. After editing a skill, command or hook run `make sync-dev` and `make verify-sync`; the dev-mirror copies they create are never committed. Installed primitives name the installed copy of another primitive under the home Claude folder, never a `src/superclaude/...` path.
- Six files have a byte-identical copy under `plugins/superclaude/` today: `skills/sc-workflow-protocol/scripts/remediate.py`, `skills/sc-workflow-protocol/refs/remediation.md`, `skills/sc-workflow-protocol/refs/return-contract.md`, `skills/sc-workflow-protocol/SKILL.md`, `hooks/scripts/launch-level-guard.sh` and `hooks/scripts/launch-level-pre-push.sh`. Every task that edits one of them copies the edited file over its mirror so the two stay identical.
- One head for the whole publish path: the launch-prompt gate step runs after the worker's own commit and before its push, so the gate, the owner's record and Wave 0 of `/sc:pr-submit` all see the same head. A refused worker keeps its local commit (nothing is published), reports that head in its stop line, and the owner's record binds to that head. A commit made after the owner's order moves the head and ends the approval, as `WORKER-CONTRACT.md` line 301 already says ("a commit the run did not make").
- Deviation from the source, stated once: `place` does not carry the plan digest forward (source 6d says it does), because the placed text is new and unreviewed until `mark --review-digest` runs after the last re-review.
- Keep as written: `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` line 10 (`E-MANAGED-REVIEW-FAIL`) and `src/superclaude/skills/sc-workflow-protocol/SKILL.md` line 95 (findings never change workflow `status`). The gate and the counter never write `status`.
- `result.md` of a launched agent stays exactly three lines (`launch-prompt.md` lines 80-86); blocker ids go in the `DECISION NEEDED:` line and in the saved gate JSON, never on a fourth line.
- Release shape: one pull request with commits in phase order. Phase 4 (the route rule) must stay revertable as a unit: nothing in phases 1 to 3 may depend on it.
- Honest limits carried from the source: every layer except the pre-push hook is run by the agent, the gate reads a contract the worker writes, and `/sc:pr-submit` Wave 0 is prose the agent runs. The gate stops inadvertent publication, not a determined agent. The route override for an explicit owner order cannot be verified by the stdlib script; it rests on the order text.
- Not done by this plan: a new off switch an agent can type, refusing on the mere absence of a verdict, and the independent off-path review of the built gate (an executor-owned step before the change is called proven).
Start sha: 40c046466657fe29d985e5ddc146acad980b1db4
Diff against the start snapshot: saved as a unified diff in the file /tmp/sc-1147/T4-diff-1-1.patch (read it; it is `git diff` of the start snapshot against the working tree for the task's touched files, plus the full contents of untracked files listed at its end)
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
