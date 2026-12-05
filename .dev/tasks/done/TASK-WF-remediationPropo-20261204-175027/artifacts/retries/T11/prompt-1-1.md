c6d8f2bba2bb5342d866e1b1ac55e56ee1fb0c70
Review one task for spec compliance.

Task brief: ## Task 11: Add the clamp, the cap and the owner-order override to route()

Depends on: Task 2

Edit `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` function `route` (lines 62-83) and `_cmd_route` (line 96) with its parser (the `route` subparser, lines 748-753). Add a module constant `REGEN_CAP = 3` (owner decision 6a) and two keyword parameters, `regenerations=0` and `owner_order=False`, validated like the existing counts (non-negative integer, bool for the flag). New first check: when `blocking > 6` and not (`forced` is set and `owner_order` is true), the result is `regenerate` while `regenerations < REGEN_CAP` and `escalate` at the cap; this sits ahead of the forced override (lines 73-74) and the `regenerated_already` downgrade (lines 81-82), and the printed `forced` is false because the clamp decided. When `blocking > 6`, `forced` is set and `owner_order` is true, the forced route wins and the printed `forced` stays true (owner decision 6b). Six or fewer blockers: today's logic unchanged. CLI: `--regenerations <n>` (default 0) and `--owner-order`. `--owner-order` with no `--forced` changes nothing, and a forced route under an owner order is not bounded by the cap (stated in the Task 13 text).

Add to `tests/skills/test_workflow_remediation.py` (additions; the pinned cases at lines 31-42 are five blockers or fewer and do not change): `(7,0,0)` and `(10,0,0)` give `regenerate`; `(7,0,0)` with `forced=surgical` or `forced=none` gives `regenerate`; `(7,0,0)` with `regenerated_already=True` and `regenerations=0` gives `regenerate`; the same with `regenerations=3` gives `escalate`; `(7,0,0)` with `forced=surgical` and `owner_order=True` gives `surgical` with forced true, and `(7,0,0)` with `forced=surgical`, `owner_order=True` and `regenerations=3` also gives `surgical`; `(6,0,0)` unchanged; the CLI call `route --blocking 8 --forced surgical` prints `regenerate` with `forced: false`; the CLI takes `--regenerations` and `--owner-order`; bad values are refused.

Acceptance criteria:
- [T11.AC1] `uv run pytest tests/skills/test_workflow_remediation.py -v` passes, including the old pinned cases.
- [T11.AC2] `route`'s only caller stays `_cmd_route`; the returned tuple shape `(route, forced)` is unchanged.
- [T11.AC3] `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` is byte-identical to the edited file.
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
Start sha: c6d8f2bba2bb5342d866e1b1ac55e56ee1fb0c70
Diff against the start snapshot: saved as a unified diff in the file /tmp/sc-1147/T11-diff-1-1.patch (read it; it is `git diff` of the start snapshot against the working tree for the task's touched files, plus the full contents of untracked files listed at its end)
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
