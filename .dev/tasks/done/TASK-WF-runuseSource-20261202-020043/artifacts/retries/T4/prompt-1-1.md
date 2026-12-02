f1ba82d4e854ca8933859d19cbbdb068d9c44d98
Review one task for spec compliance.

Task brief: Task 4: Add the result-file and contract-link checks to tests/skills/test_run_use_procedure.py. In the same file add `_check_result(text)` and `_check_contract_link(text)`. `_check_result` requires: exactly one `Verdict:` line whose value is one of `PASS`, `FAIL`, `INCONCLUSIVE`, `NOT RUN`; the six header keys (`Verdict`, `Date`, `Orca version`, `Disposable runtime id`, `Live runtime id`, `Procedure`); the rows `O1` to `O5`; none of the four live Run ids anywhere; and, when the verdict is `PASS` or `FAIL`, a non-empty `Disposable runtime id:` and `Live runtime id:` that differ from each other, all five observation rows with a non-empty `Output excerpt` cell, and a `Date:` in `YYYY-MM-DD` form. `_check_contract_link` reads `CONTRACT_PATH = _REPO / "src" / "superclaude" / "core" / "WORKER-CONTRACT.md"` and requires the sentence `A second Run is made only on the owner's decision given in chat` to be followed on the same line by `a disposable test showed \`run-use\` loses no queued messages`, so the contract keeps pointing at the test this plan documents. Two tests call the checkers on the real files.
Acceptance criteria:
T4.AC1: `uv run pytest tests/skills/test_run_use_procedure.py -v` passes with the result file of Task 2 (verdict `NOT RUN`) and the unchanged contract.
T4.AC2: `_check_result` rejects a copy whose verdict is `PASS` while `Disposable runtime id:` is empty or equals `Live runtime id:`, and a copy that contains `run_194a4f5c4a71`.
T4.AC3: `src/superclaude/core/WORKER-CONTRACT.md` and `tests/skills/test_worker_contract.py` are unchanged by this task.
Global constraints: ## Constraints: The suite never starts Orca, never calls `orca`, and needs no network. Every new check reads text files only. No change to the Run rule text in `src/superclaude/core/WORKER-CONTRACT.md` and no change to `tests/skills/test_worker_contract.py`. The procedure and the result file are maintainer documents under `docs/developer-guide/`. They are not installed primitives, so the rule against `src/superclaude/` paths in installed primitives does not apply to them. The live Run ids that must appear only as "must not appear" entries are `run_194a4f5c4a71` (the live coordinator Run), `run_c6c0e8864967`, `run_3c5063203944` and `run_71871571be85`. The live runtime id read on 2026-12-01 is `d5218d1b-e81d-43a0-ac24-d8d966aedc74`. Out of scope: running the live test, the other two second-Run conditions (closeout and observer with several Runs, one coordinator waiting on each Run), the stray-Run detector, the unread-question age check, the owner's decision on the three old Runs, any hook or sweep change, any `.claude/` change.
Start sha: f1ba82d4e854ca8933859d19cbbdb068d9c44d98
Diff against the start snapshot: the task edits one tracked-by-this-run file, tests/skills/test_run_use_procedure.py (itself new in this run, so it is untracked in git). The full diff since this task's start, computed from a private index so untracked files are included, is at /tmp/runuse-review/T4-diff.patch ; current file contents: Read /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse/tests/skills/test_run_use_procedure.py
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
