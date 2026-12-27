00d769dedfc12e6c365611df2a8a05c1bb4a678c
Review one task for spec compliance.

Task brief: T5, in .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080434/TASK-WF-issueSummary-20261227-080434.md: ## Task 5:Write the coverage and commit-hook record and the user notes

Depends on: Task 4

Create `docs/developer-guide/auggie-review-secret-scan.md`: the Task 2 results; what issue 1793's live runs showed and did not show for database injection, browser injection and layering violations (read PR 1872's text and the issue 1793 comment of 2026-12-26), with a recommendation and no tool chosen; the three commit-hook choices (keep detect-secrets, replace it, run both), each one's effect on `.secrets.baseline` entries, a recommendation, and the owner's choice as recorded or "not yet decided". Send the three choices and the recommendation to the owner through the coordinator and record when it was sent. State the known limits: without the scanner the input copies are saved as today; that the lead and reviewer read only the copies rests on instruction, not tool permissions; code search and `codegraph_search` results are not masked (M1); values the scanner misses are not masked; the `.github/workflows/test.yml` jobs install only the `dev` extra, so real-library tests are skipped there; the custom secret hook runs on YAML files only. Add the scan and the optional install to the `/sc:auggie-review` section of `docs/user-guide/commands.md` and one entry to `CHANGELOG.md`.

Covers: REQ-1854006, REQ-1854007

Acceptance criteria:
- Each coverage statement is marked observed or untested and names its source.
- All three hook choices and their baseline effects are present, the message to the coordinator is recorded, and no hook file changes.
- No planted value appears in any of the three documents.
AC ids T5.AC1 to T5.AC3 are the acceptance criteria in order.
Global constraints: ## Constraints
- Nothing is added or installed until the owner approves the exact package: `kingfisher-secret-scanner` 1.7.5 (PyPI, Apache-2.0, Python 3.10 or later). Without that approval the run stops before Task 1.
- Never run the Kingfisher program, validate or revoke a found credential, make a scanner network call, or import or run reviewed code. The scan command may launch `git` and nothing else.
- No detected value is printed, logged, saved, or written into a task or evidence file. Values are held in memory only. Fake values in tests are built at run time from parts, as `tests/review/test_review_handoff_safety.py` does.
- `src/superclaude/agents/auggie-reviewer.md` is not changed (its body is locked by `tests/agents/test_agent_frontmatter_policy.py`).
- `.pre-commit-config.yaml` and `.secrets.baseline` are not changed.
- No installer change and no `superclaude install`. Generated `.claude/` copies are never staged.
- Exceptions to the source's allowed files: `src/superclaude/cli/secret_scan.py` and `src/superclaude/cli/main.py` (a skill script would not receive the package's dependencies).
Start sha: 00d769dedfc12e6c365611df2a8a05c1bb4a678c
Diff against the start snapshot: .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080434/artifacts/final-diff-T5.diff (from the start sha to the current files, new files in full); files: docs/developer-guide/auggie-review-secret-scan.md, docs/user-guide/commands.md, CHANGELOG.md. Checkout: /home/coder/workspaces/worktrees/IronClaude/issue-1854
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
