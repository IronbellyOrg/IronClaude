bf02d33b52e7eb2dacaef9dc93bcd9a5427a28ee
Review one task for spec compliance.

Task brief: Task 5: Add the negative-case tests that prove each checker fails when its content is removed. In `tests/skills/test_run_use_procedure.py` add parametrized tests that write mutated copies into `tmp_path`, point `PROCEDURE_PATH`, `RESULT_PATH` and `CONTRACT_PATH` at them with `monkeypatch.setattr`, and assert the matching checker raises `AssertionError`: remove each required heading of the procedure one at a time; remove `env -i` from a mutating command line; add a line `orca orchestration reset --all` without `never`; remove one of the four live Run ids from the procedure; set the result verdict to `PASS` with an empty disposable runtime id; set it to `PASS` with equal runtime ids; set an unknown verdict `MAYBE`; add a live Run id to the result file; delete the `a disposable test showed` clause from a copy of the contract. Also (M-B1): remove one guard command from the `## Guard` section; put a live Run id on a line without `must not appear`; swap the `## Guard` and `## Steps` sections so that `## Steps` comes first (F2). This follows the pattern of `test_rule_check_fails_when_rule_removed` in `tests/skills/test_worker_contract.py`.
Acceptance criteria:
T5.AC1: Each mutation above has its own parametrized case id, and `uv run pytest tests/skills/test_run_use_procedure.py -v` passes with every case raising `AssertionError` from the checker.
T5.AC2: No test writes under `docs/`, `src/` or `.dev/`; mutated copies live only under `tmp_path`.
T5.AC3: Running the file does not start any process other than pytest itself (no `orca`, no `git`).
Global constraints: ## Constraints: The suite never starts Orca, never calls `orca`, and needs no network. Every new check reads text files only. No change to the Run rule text in `src/superclaude/core/WORKER-CONTRACT.md` and no change to `tests/skills/test_worker_contract.py`. The procedure and the result file are maintainer documents under `docs/developer-guide/`. They are not installed primitives, so the rule against `src/superclaude/` paths in installed primitives does not apply to them. The live Run ids that must appear only as "must not appear" entries are `run_194a4f5c4a71` (the live coordinator Run), `run_c6c0e8864967`, `run_3c5063203944` and `run_71871571be85`. The live runtime id read on 2026-12-01 is `d5218d1b-e81d-43a0-ac24-d8d966aedc74`. Out of scope: running the live test, the other two second-Run conditions (closeout and observer with several Runs, one coordinator waiting on each Run), the stray-Run detector, the unread-question age check, the owner's decision on the three old Runs, any hook or sweep change, any `.claude/` change.
Start sha: bf02d33b52e7eb2dacaef9dc93bcd9a5427a28ee
Diff against the start snapshot: one file, tests/skills/test_run_use_procedure.py (new in this run, so untracked in git), got the negative-case tests. The full diff since this task's start, computed from a private index so untracked files are included, is at /tmp/runuse-review/T5-diff.patch ; current file contents: Read /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse/tests/skills/test_run_use_procedure.py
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
