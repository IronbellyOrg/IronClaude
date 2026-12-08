1b19a79dc7019e0281dac8a911f71f9d86654983
Review one task for spec compliance.

Task brief: ## Task 3: Write the gate tests

Depends on: Task 1, Task 2

Create `tests/skills/test_plan_gate.py`. It builds temporary git repositories with contracts written as text and drives the `gate` subcommand through its CLI. Cases (A is the source's case matrix):

| Case | Fixture | Expected |
|---|---|---|
| A1 | FAIL with `open_blockers: ["F1"]` | refused |
| A2 | FAIL with `open_blockers: []` | refused |
| A3 | no verdict with `open_blockers: ["F1"]` | refused |
| A4 | `open_blockers:` then a `- F1` block list | refused |
| A5 | inline `[F1]` and `["F1", "F2"]` | refused |
| A6 | `open_blockers: []`, `null`, `~` or absent, no verdict | pass |
| A7 | `finding_counts` blocking 4 with six blockers and FAIL | refused |
| A8 | `finding_counts` blocking 0 and FAIL | refused |
| A9 | `finding_counts` blocking 9, no FAIL, no blockers | pass |
| A10 | `review_verdict: "FAIL" # note` and lowercase `fail` | refused |
| A11 | unknown value `PARTIAL` | refused |
| A12 | nested `artifacts/reflect-pre/return-contract.yaml` with FAIL and `[F1]`, clean leaf | pass |
| A13 | indented `review_verdict: FAIL` inside a nested map in the leaf | pass |
| A14 | duplicated `review_verdict`; missing contract on a touched live package | refused, `E-PLAN-CONTRACT` |
| A15 | passing replacement in `to-do/` with FAIL predecessors in `archive/` | pass |
| A16 | FAIL package already on the base that the branch does not touch | pass |
| A17 | branch edits a live FAIL package already on the base | refused |
| A18 | branch moves the FAIL package from `to-do/` to `archive/` (path deleted) | pass |
| A19 | `done/` package with FAIL | refused |
| A20 | no `.dev/tasks` change | pass |
| A21 | symlinked contract | refused |
| A22 | freshly placed contract with no verdict and no digest | pass, listed under `unreviewed` |
| A23 | `open_blockers: []  # none` and `review_verdict: PASS # ok` with a matching digest | pass |
| D1 | verdict present, digest absent | refused, `E-PLAN-CONTRACT` |
| D2 | digest present and equal to the sha256 of the current `<id>.md`, no FAIL | pass |
| D3 | plan text edited after the digest was written | refused, `E-PLAN-CONTRACT` |
| D4 | digest not 64 lowercase hex | refused, `E-PLAN-CONTRACT` |
| B1 | F6: a repository whose default branch is `main` or `trunk` (no `integration` branch anywhere), `origin/HEAD` set, no `--base`, a FAIL package touched by the branch | refused for the FAIL, not for the base; a clean package passes |
| B2 | F6: the same repository with `origin/HEAD` unset and no `--base` | refused, `E-PLAN-CONTRACT`, message names `--base` |
| B3 | F6: explicit `--base` given, with `origin/HEAD` pointing elsewhere | the explicit base is used |
| B4 | F6: explicit `--base` that does not resolve | refused, `E-PLAN-CONTRACT` |

Acceptance criteria:
- [T3.AC1] `uv run pytest tests/skills/test_plan_gate.py -v` passes and each case above is one named test.
- [T3.AC2] Every refusal case asserts the package id and key appear in the message and the exit code is 1; every pass case asserts exit 0.
- [T3.AC3] The file does not touch the real repository's `.dev/tasks`.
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
Start sha: 1b19a79dc7019e0281dac8a911f71f9d86654983
Diff against the start snapshot: saved as a unified diff in the file /tmp/sc-1147/T3-diff-1-1.patch (read it; it is `git diff` of the start snapshot against the working tree for the task's touched files, plus the full contents of untracked files listed at its end)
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
