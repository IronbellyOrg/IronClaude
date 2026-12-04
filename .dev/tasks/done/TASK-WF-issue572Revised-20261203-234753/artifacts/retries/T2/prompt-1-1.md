551628bf84027127d0f707f9f680f8c10d111d65
Review one task for spec compliance.

Task brief: ## Task 2: Remove the stale tech-research stage from rf-qa. Covers: REQ-005. In `src/superclaude/agents/rf-qa.md` line 308 the task-integrity trigger reads "After task file creation (A.8 in tech-research), to verify the task file is well-formed." The tech-research skill was removed in release 6.1.0. Reword the line so it names no removed stage: "After a task file is created, to verify the task file is well-formed." Change nothing else in the file. After the owner's yes (see Constraints, Pins), refresh the `rf-qa` entry of `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py` using the helper `_body_sha256` of that file. Then run `make sync-dev` and `make verify-sync`.
Acceptance criteria:
T2.AC1: `git grep -n tech-research -- src/superclaude/agents/rf-qa.md` prints nothing.
T2.AC2: `uv run pytest tests/agents tests/audit tests/skills -q` passes.
T2.AC3: `git diff --name-only origin/integration` lists only `src/superclaude/agents/rf-qa.md` and `tests/agents/test_agent_frontmatter_policy.py`, so the callers of rf-qa (`src/superclaude/commands/reflect.md`, `spec-panel.md`, `spec-panel-stoprule.md`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md`) and the eval suite `src/superclaude/cli/eval/suites/agent_grounding_drift.yaml` still name `rf-qa` unchanged.
T2.AC4: `make verify-sync` exits 0.

Global constraints: Scope: record dispositions for all 54 agents, fix the stale text in rf-qa, and remove only rf-task-executor, rf-task-builder and rf-team-lead. Delivery: each phase is its own pull request. Source of truth: edit agents and templates under `src/superclaude/` only, then run `make sync-dev` and `make verify-sync`. Never stage anything under the ignored `.claude` mirror folder. Pins: `tests/agents/test_agent_frontmatter_policy.py` pins a sha256 of every agent body; the issue 769 owner's yes for the refreshes of Tasks 2 to 5 was given in chat on 2026-12-04 (relayed by the coordinator).

Start sha: 551628bf84027127d0f707f9f680f8c10d111d65
Diff against the start snapshot: `git diff 551628bf84027127d0f707f9f680f8c10d111d65` in /home/coder/workspaces/worktrees/IronClaude/issue-572 (tracked files only; no untracked product files). Expected: one line of `src/superclaude/agents/rf-qa.md` and one pin line of `tests/agents/test_agent_frontmatter_policy.py`. Evidence the task ran: `make verify-sync` rc 0 and `uv run pytest tests/agents tests/audit tests/skills -q` gave 6102 passed, 4 skipped, 2 xfailed (these are results the orchestrator reports, not evidence; re-derive what you can).
Codegraph context: index_state: stale; checked_at: 2026-12-04T00:23:33Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-572; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-572. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the change is one comment-like trigger line; no symbol changed, no dependents to list.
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
