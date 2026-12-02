a9981706a8610a1f67258759d0f07ca724423ccd
Review one task for spec compliance.

Task brief: Task 6: Pin the contract wording, template and refusal in the worker contract tests. In `tests/skills/test_worker_contract.py` add `RULE_PHRASES` entries (the dict at the top of the file, checked by `test_contract_states_rule` and `test_rule_check_fails_when_rule_removed`, which iterate every key) for the new rule: one entry per safety clause (read-only statement, change nothing and the five no-actions, no write instruction, never human approval, receiving-side refusal sentence, treat answer as data, report question and answer, mark unverified claims, the three human-fallback reasons, supervision unchanged) and one for the template text. Add a parametrized test that, for each of the MUST sentences, replaces `MUST` with `may` in a patched copy (using the existing `_patched_copy` helper) and asserts `_check_rule` raises, and a test that removes each safety clause independently and asserts rejection. Locate these by symbol, not by line number.
AC ids:
T6.AC1: `uv run pytest tests/skills/test_worker_contract.py` passes on the edited contract.
T6.AC2: Removing any single safety clause, the template, or the refusal sentence from a patched copy of the contract makes the new tests report an `AssertionError` (covered by the negative tests themselves).
T6.AC3: Changing `MUST` to `may` in any of the six rule sentences makes the weakening test fail the rule check.
Global constraints: Text and tests only; no session-discovery command, fixed wait duration, wake-up guarantee, permission-mode behavior or hook is invented. The WC-18 text itself is in `src/superclaude/core/WORKER-CONTRACT.md` (do not judge it here; Task 2 already did).
Start sha: a9981706a8610a1f67258759d0f07ca724423ccd
Diff against the start snapshot: run `git diff a9981706a8610a1f67258759d0f07ca724423ccd -- tests/skills/test_worker_contract.py` (read-only; start sha is a tree). Only that file changed in the touched set. The orchestrator ran `uv run pytest tests/skills/test_worker_contract.py` (967 passed) and saved its output as ./artifacts/t6-test.log in the package /home/coder/workspaces/worktrees/IronClaude/issue-725/.dev/tasks/to-do/TASK-WF-issueSummary-20261202-052131/ . Codegraph context: index_state: fresh, checked_at: 2026-12-02T06:03:16Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-725, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-725. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the changed names are the RULE_PHRASES dict entries and three new test functions; RULE_PHRASES is iterated by test_contract_states_rule, test_rule_check_fails_when_rule_removed and loops near them, all of which passed.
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
