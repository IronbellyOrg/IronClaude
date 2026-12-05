8ed6770330e33dbb96d65f4e05641b310b27b4a4
Review one task for spec compliance.

Task brief: ## Task 1: Add the read-only gate subcommand to remediate.py

Edit `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. Add a subcommand `gate --root <checkout> [--base <ref>]` (standard library only; F6: the base is the explicit `--base` value, else the repository's own default branch read from `refs/remotes/origin/HEAD` with `git symbolic-ref`, and never a hard-coded branch name). It writes nothing. It reuses `_key_idx` (line 224, matches `^key:(\s|$)`), `_fail`, `_tasks` and `RemediateError`, and it is registered in `main` (line 737) beside the other subcommands.

Which packages: only ids that the branch touches (paths under `.dev/tasks/to-do/<id>/` or `.dev/tasks/done/<id>/` in the diff against `--base`, plus uncommitted and untracked changes in the working tree). A base ref that does not resolve, an unset `origin/HEAD` when no `--base` was given (the message tells the caller to pass `--base`), or a git command that fails, refuses with `E-PLAN-CONTRACT` (fail closed: never read as "no touched ids"). Skip an id whose directory no longer exists (a repair that archives a failed predecessor shows its path as deleted). Never read `archive/`, and never read below the package leaf: nested reflect contracts under `artifacts/` also carry `review_verdict: FAIL`.

What is read: only `<root>/.dev/tasks/{to-do,done}/<id>/return-contract.yaml`, top-level keys only (an indented `review_verdict: FAIL` inside a nested map is ignored). Never read `finding_counts` (stale: the archived 881 package `TASK-WF-regenerateSource-20261203-121217` stores blocking 4 beside six open blockers).

Refusals, each naming the package id and the key:
- `review_verdict` present with any value other than exactly `PASS` after stripping quotes, a trailing comment and case (so `FAIL`, `fail`, `"FAIL" # note` and `PARTIAL` are refused): exit 1, `E-PLAN-REVIEW-FAIL`.
- `open_blockers` with any element, as an inline list (`[a]`, `["a"]`) or a `- ` block list under a bare `open_blockers:`, with or without a trailing comment: exit 1, `E-PLAN-REVIEW-FAIL`. FAIL with an empty list and blockers without FAIL are both refused.
- A duplicated key, a missing contract on a touched live package, a scalar `open_blockers` other than `[]`, `null` or `~`, or a symlinked contract: exit 1, `E-PLAN-CONTRACT`.
- Plan-text digest (decision 6d): the contract key is `reviewed_plan_sha256` (64 lowercase hex, the sha256 of the bytes of `<id>.md` at review time). A package with `review_verdict` present and no digest, a digest that is not 64 lowercase hex, or a digest that differs from the sha256 of the current `<id>.md`, is refused with `E-PLAN-CONTRACT`. A package with a digest and no verdict is compared the same way. A package with neither is not refused and is listed under `unreviewed`.

Output: JSON on stdout with `status` (`ok` or `refused`), `packages` (id, verdict, open blockers, state per touched package) and `unreviewed` (ids). Exit 0 when nothing is refused.

Acceptance criteria:
- [T1.AC1] `uv run --no-project src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py gate --root <fixture checkout>` prints the JSON above and exits 1 on a FAIL fixture and 0 on a clean one; the existing subcommands and the pinned cases at `tests/skills/test_workflow_remediation.py` lines 31-42 behave as before.
- [T1.AC2] The `gate` code path never writes a file and never reads `finding_counts` or anything under `artifacts/`.
- [T1.AC3] `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` is byte-identical to the edited file.
- [T1.AC4] The callers of the existing functions are unchanged: `_cmd_route` (line 96) is the only caller of `route`, and `main` (line 737) dispatches `mark` and `place` through the `add` helper (line 741).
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
Start sha: 8ed6770330e33dbb96d65f4e05641b310b27b4a4
Diff against the start snapshot: saved as a unified diff in the file /tmp/sc-1147/T1-diff-1-1.patch (read it; it is `git diff` of the start snapshot against the working tree for the task's touched files, plus the full contents of untracked files listed at its end)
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
