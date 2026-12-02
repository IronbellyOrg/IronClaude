e7c2c91222f53a5bbf0797e5b41b775efbaa0b44
Review one task for spec compliance.

Task brief: Task 3: Add tests/skills/test_run_use_procedure.py with the procedure checks. Create `tests/skills/test_run_use_procedure.py` in the style of `tests/skills/test_worker_contract.py`: a module docstring, `_REPO = Path(__file__).resolve().parents[2]`, module-level `PROCEDURE_PATH = _REPO / "docs" / "developer-guide" / "orca-run-use-test.md"` and `RESULT_PATH` for the result file so a test can point them at a `tmp_path` copy with `monkeypatch`, constants `LIVE_RUN_IDS` (the four ids) and `LIVE_RUNTIME_ID`, and a `_check_procedure(text)` function that raises `AssertionError` with a message naming the missing item. `_check_procedure` requires the seven headings of Task 1 (`## Purpose`, `## Hard rules`, `## Isolation design`, `## Guard`, `## Steps`, `## Observations`, `## Cleanup`), the literal strings listed in the acceptance criteria of Task 1 (`env -i`, `ORCA_USER_DATA_PATH`, `orca serve --no-pairing`, the live runtime id, `INCONCLUSIVE`, `--ack`, `consumer_fenced`), `O1` to `O5`, that every line containing `orca ` and a mutating verb (`run-create`, `run-use`, `worker-start`, `send`, `reply`, `serve`) also contains `env -i`, and that the text `orchestration reset` appears only inside a sentence containing `never`. It also requires (M-B1) both `orca status --json` and `orca orchestration run-list --json` inside the `## Guard` section; each of the four live Run ids on a line that also contains `must not appear`, one line per id; and both guard commands in document order before the first line of the `## Steps` section that contains `run-create` or `run-use` (F1: prose mentions in `## Purpose`, `## Hard rules` and `## Isolation design` are not checked by this condition). One test, `test_procedure_has_isolation_guard_steps_and_observations`, calls it on the real file.
Acceptance criteria:
T3.AC1: `tests/skills/test_run_use_procedure.py` exists, imports only the standard library and `pytest`, and never imports `subprocess`, `socket` or `requests`.
T3.AC2: `uv run pytest tests/skills/test_run_use_procedure.py -v` passes with the real procedure from Task 1.
T3.AC3: The module names the procedure path in `PROCEDURE_PATH` and the checker in `_check_procedure`, and the test fails with a message naming the missing item when a required string is absent.
Global constraints: ## Constraints: The suite never starts Orca, never calls `orca`, and needs no network. Every new check reads text files only. No change to the Run rule text in `src/superclaude/core/WORKER-CONTRACT.md` and no change to `tests/skills/test_worker_contract.py`. The procedure and the result file are maintainer documents under `docs/developer-guide/`. They are not installed primitives, so the rule against `src/superclaude/` paths in installed primitives does not apply to them. The live Run ids that must appear only as "must not appear" entries are `run_194a4f5c4a71` (the live coordinator Run), `run_c6c0e8864967`, `run_3c5063203944` and `run_71871571be85`. The live runtime id read on 2026-12-01 is `d5218d1b-e81d-43a0-ac24-d8d966aedc74`. Out of scope: running the live test, the other two second-Run conditions (closeout and observer with several Runs, one coordinator waiting on each Run), the stray-Run detector, the unread-question age check, the owner's decision on the three old Runs, any hook or sweep change, any `.claude/` change.
Start sha: e7c2c91222f53a5bbf0797e5b41b775efbaa0b44
Diff against the start snapshot: one new untracked file, tests/skills/test_run_use_procedure.py, plus a one-line edit of the already completed T1 file docs/developer-guide/orca-run-use-test.md (the sentence in section Purpose that quoted a help command line was reworded to 'the help text of run-create says' because the new check, as the task specifies it, rejects a line with 'orca ' and a mutating verb but no 'env -i'). Full contents: Read /home/coder/workspaces/worktrees/IronClaude/issue-755-runuse/tests/skills/test_run_use_procedure.py ; the full diff (new file plus the doc edit), computed from a private index so untracked files are included, is at /tmp/runuse-review/T3-diff.patch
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
