e473674bf9d2031bcbd1024729c1b44b2b7e8162
Review one task for spec compliance.

Task brief: ## Task 1: Add the retained halt and failover evidence as test fixtures

Copy these files byte for byte from `.dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/` into the new folder `tests/skills/fixtures/api_error_halt/`: `halt-before.pty`, `halt-after.pty`, `failover-inflight.pty`, `halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl` and `failover-5cd44e74-cbae-4b2b-8eec-6f45ab1c640c.jsonl`. Add `tests/skills/fixtures/api_error_halt/PROVENANCE.md` stating where they came from (the 28 Nov 2026 fake-gateway comparison, CLI 2.1.332, scripted gateway, dummy credentials), that the halt transcript's error record is line 11 (`isApiErrorMessage: true`, `apiErrorStatus: 500`, stop reason `stop_sequence`), and that CLI wording may vary.

Acceptance criteria:
- T1.AC1: The five files exist under `tests/skills/fixtures/api_error_halt/` and `sha256sum` of each equals the sha256 of its source under `.dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/`.
- T1.AC2: `tests/skills/fixtures/api_error_halt/PROVENANCE.md` exists and names the source folder, the CLI version and the error-record line.
- T1.AC3: The fixtures total under 100 KiB.
Global constraints: - Tests and fixtures only. No runtime detector in `src/`, no change to `src/superclaude/cli/observe/`, the ccsession proxy (`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`) or `tests/unit/test_ccsession_tiers.py`.
- `src/superclaude/core/WORKER-CONTRACT.md` is read by the new tests and is not expected to change. If a run exposes a real gap in row S12 or the `**API-error continuation.**` subsection, fix the contract once there, add the matching pin in `tests/skills/test_worker_contract.py` and keep the unrelated WC-9 text from PR 912 intact.
- The simulated coordinator never types into a real worker session: the only process that receives input is a throwaway local process started by the test.
- Names, docstrings and test output say plainly that this is a simulated coordinator on a simulated clock with a scripted gateway. A scripted OK shows request resumption, not model reasoning.
- Run Python through `uv run` only.
Start sha: e473674bf9d2031bcbd1024729c1b44b2b7e8162
Diff against the start snapshot: The task wrote only new untracked files, so `git diff` against the start snapshot is empty. The review package is the set of new files under `tests/skills/fixtures/api_error_halt/` (read them from the repository; they are real files on disk):
- PROVENANCE.md (1721 bytes, new, full text is the file)
- halt-before.pty (3040 bytes), halt-after.pty (3524), failover-inflight.pty (2705), halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl (9624), failover-5cd44e74-cbae-4b2b-8eec-6f45ab1c640c.jsonl (6028)
Orchestrator measurements (parent-run, you may re-run them): `sha256sum` of each copied file equals `sha256sum` of its source in `.dev/tasks/done/TASK-WF-issueSummary-20261128-231401/artifacts/prerequisite-evidence/` (5 of 5 equal); `du -sb tests/skills/fixtures/api_error_halt` prints 26642 bytes (including PROVENANCE.md).
Codegraph context: index_state=fresh checked_at=2026-11-30T21:29:46Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-901 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-901. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the task changed no symbol (fixture files only).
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
