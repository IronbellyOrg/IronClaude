86141b5e5a518ba5185403b7d537464fec1d0406
Review one task for spec compliance.

Task brief: (AC ids T2.AC1, T2.AC2, T2.AC3, T2.AC4, one per acceptance bullet in order; repository root /home/coder/workspaces/worktrees/IronClaude/issue-1774)
## Task 2: Apply the same rule in `diagnose()`

Depends on: Task 1

In `src/superclaude/pr_submit/contract_setup/diagnosis.py`, `diagnose()` (lines 63-207): an existing override for which `untracked_by_git` is false returns state `MISSING` with `override_present=True`, `override_locked=None` and a blocker saying git tracks the file or could not say; it is not read. A probe folder (`probe_dir`, line 159) for which it is false returns `EVIDENCE_MISSING` with `evidence_path=None`, `evidence_sha256=None` and a blocker saying git tracks the folder or could not say, before any evidence or `validation-report.yaml` is read. Its callers are `contract_status` in `src/superclaude/cli/reflect/commands.py` (lines 114 and 138): with `evidence_path=None`, `--validate` already skips validation, so that file needs no change. `declined_by_user` only reports presence and stays.

Write the tests first in `tests/pr_submit/test_contract_setup_diagnosis.py`. The tests there, in `tests/cli/reflect/test_contract_status_cli.py` and in `tests/pr_submit/test_gate_helper_differentials.py` (near lines 439-447 and 549-570) that expect a state past `MISSING` run `git init` in their temporary folder, as does the test near line 378 of the first file, which would otherwise pass without testing its subject (M1); no existing assertion changes.

Acceptance criteria:
- A tracked override gives `MISSING` with the new blocker; a tracked probe folder, and a tracked `validation-report.yaml` alone, give `EVIDENCE_MISSING` with `evidence_path` None, each with its blocker saying git tracks it or could not say. The tests are seen failing before the change (`./artifacts/t2-red.md`).
- `superclaude reflect contract-status --validate` with a tracked probe folder writes no report (CLI test).
- `uv run pytest tests/pr_submit tests/cli/reflect` passes (`./artifacts/t2-test.md`).
- Start state: none, launch path unchanged: src/superclaude/cli/reflect/commands.py:82
Global constraints: ## Constraints

- Every doubt resolves to the shipped contract: tracked, git missing, git error, timeout or no repository.
- No new option or setting, and no weakening of any guard or check.
- The repository is public: tests and published text use inert values and describe the fault in neutral terms.
- Never stage anything under `.claude/` or `.dev/issues/`.
- Known note for the pull request text (M3): the lock writer does not check the probe folder, and no command calls it.
Start sha: 86141b5e5a518ba5185403b7d537464fec1d0406
Diff against the start snapshot: read the file /home/coder/workspaces/worktrees/IronClaude/issue-1774/.dev/evidence/TASK-WF-part8Source-20261228-201005/t2-r1-1.diff . Codegraph context: index_state: fresh, checked_at 2026-12-28T20:29Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1774; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
