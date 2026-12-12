f16e8d6bf71615ff5099d63b096145f9f5784e83
Review one task for spec compliance.

Task brief: ## Task 5: Update the Run rule in WORKER-CONTRACT.md

In `src/superclaude/core/WORKER-CONTRACT.md`, section `### Run rule` (the bullets that start with "One Run per project is the policy"), make two additions and keep every existing sentence that `tests/skills/test_worker_contract.py` (the `run-rule` entry) and `tests/skills/test_run_use_procedure.py` pin:

- In the restart bullet ("After every restart or resume ..."), add that before binding with `run-use` the coordinator first looks for the project's Run in `orca orchestration run-list` by the objective prefix `COORD-<RepoName>` (RepoName is the repository part of the `origin` remote), the same lookup `superclaude asks relay` uses when no Run is bound; the lookup only finds the Run, `run-use` stays the coordinator's duty and the relay never binds.
- In the bullet that lets the coordinator run `run-create` on the person's instruction, require that a newly authorized project Run's objective starts with `COORD-<RepoName>` so the lookup can find it, and say an existing Run whose objective lacks the prefix is reported to the person, not renamed or replaced.

Do not alter the one-Run policy, the permission wording for `run-create`, the second-Run sentence, the rollover rule, the Task title rule or the worker ban on `run-create` and `run-use`.

Acceptance criteria (ids T5.AC1 to T5.AC4, in this order):
- T5.AC1: `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_run_use_procedure.py tests/skills/test_coordinator_startup_contract.py -q` passes with those test files unchanged.
- T5.AC2: `git diff` of `src/superclaude/core/WORKER-CONTRACT.md` shows additions only inside the Run rule section and deletes none of the eight phrases pinned in the `run-rule` entry of `tests/skills/test_worker_contract.py`.
- T5.AC3: `make sync-dev` then `make verify-sync` report no difference, and `git status --short` shows no change under the project `.claude/` folder other than what sync-dev leaves ignored.
- T5.AC4: The whole change touches only the four allowed files; `git diff --stat` stays near 300 changed lines.

Global constraints: - Allowed files: `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and the new `tests/asks/test_run_discovery.py`. Keep the whole diff near 300 changed lines. Stop and report instead of editing outside these files.
- Read-only toward Orca: the relay never runs `run-create` or `run-use`, and never changes a binding. Orca is reached only through the existing `orca_runner` of `src/superclaude/cli/sweep/ledger.py`; tests use fakes and never call a live Orca.
- Precedence is fixed: explicit `--run`, then the Run bound to the terminal, then the one Run in `orca orchestration run-list --json` whose objective starts with `COORD-<RepoName>`. RepoName is the repository part of the `origin` remote URL, not the worktree folder name and not Orca's stored upstream.
- Every file under `src/superclaude/` is the source of truth: edit there, run `make sync-dev`, never stage anything under the project `.claude/` folder. No tracked mirror of the contract exists; do not edit installed copies under the home `.claude/` folder.
- Existing tests that pin wording stay unchanged and must keep passing: `tests/skills/test_worker_contract.py`, `tests/skills/test_run_use_procedure.py`, `tests/skills/test_coordinator_startup_contract.py`.
Start sha: f16e8d6bf71615ff5099d63b096145f9f5784e83
Diff against the start snapshot: [the diff of the tracked file src/superclaude/core/WORKER-CONTRACT.md is saved at /home/coder/workspaces/worktrees/IronClaude/issue-1263/.dev/tasks/to-do/TASK-WF-issueSummary-20261210-142614/artifacts/t5.diff (Read it; it changes two bullet lines of the Run rule by appending text, and removes no existing words). Saved evidence in the same artifacts folder: t5-contract-tests.log (the three contract test files plus the tests they pull in: 1282 passed), t5-sync.log (make sync-dev then make verify-sync: all components in sync) and t5-status.log (git status outside .dev and the diff stat of the whole change: 3 tracked files changed, 154 insertions and 4 deletions, plus the untracked test module of 367 lines). Codegraph context: index_state: fresh, checked_at: 2026-12-10T14:31:06Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1263, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1263; call codegraph only when index_state: fresh, never to widen scope. Q2b: the task changes a document, not a symbol, so there are no code dependents outside the touched set.]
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
