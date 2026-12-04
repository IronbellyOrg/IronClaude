3c6e3a2c5724fb85b8d4d975c925038adbfaff26
Review one task for spec compliance.

Task brief: Task 6: Link the procedure and result file in docs/developer-guide/README.md and documentation-index.md. In `docs/developer-guide/README.md` add one bullet next to the `Review Severity Rule` and `Release Procedure` bullets: `- [Orca run-use Test](orca-run-use-test.md): isolated manual test of switching a bound terminal between Runs, with the [result record](orca-run-use-test-result.md)`. In `docs/developer-guide/documentation-index.md` add the same two links as one bullet beside the `Release Procedure` entry in the list that holds `review-severity-rule.md` and `release-procedure.md`. `tests/org_rulesets/test_page.py` reads `docs/developer-guide/documentation-index.md` (its `INDEX` constant, line 154) and must keep passing; check whether it or `tests/docs/test_release_procedure.py` pins the exact content or link count of either index file before editing.
Acceptance criteria:
T6.AC1: Both index files link `orca-run-use-test.md` and `orca-run-use-test-result.md`, and both link targets exist.
T6.AC2: `uv run pytest tests/docs tests/org_rulesets tests/skills/test_run_use_procedure.py tests/skills/test_worker_contract.py -q` passes.
T6.AC3: No other line of the two index files changes.
Global constraints: ## Constraints: The suite never starts Orca, never calls `orca`, and needs no network. Every new check reads text files only. No change to the Run rule text in `src/superclaude/core/WORKER-CONTRACT.md` and no change to `tests/skills/test_worker_contract.py`. The procedure and the result file are maintainer documents under `docs/developer-guide/`. They are not installed primitives, so the rule against `src/superclaude/` paths in installed primitives does not apply to them. The live Run ids that must appear only as "must not appear" entries are `run_194a4f5c4a71` (the live coordinator Run), `run_c6c0e8864967`, `run_3c5063203944` and `run_71871571be85`. The live runtime id read on 2026-12-01 is `d5218d1b-e81d-43a0-ac24-d8d966aedc74`. Out of scope: running the live test, the other two second-Run conditions (closeout and observer with several Runs, one coordinator waiting on each Run), the stray-Run detector, the unread-question age check, the owner's decision on the three old Runs, any hook or sweep change, any `.claude/` change.
Start sha: 3c6e3a2c5724fb85b8d4d975c925038adbfaff26
Diff against the start snapshot: two tracked files changed, one added line each. The full diff since this task's start is at /tmp/runuse-review/T6-diff.patch . The two link targets are the files docs/developer-guide/orca-run-use-test.md and docs/developer-guide/orca-run-use-test-result.md in /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse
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
