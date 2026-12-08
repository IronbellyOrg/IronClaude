4076582a6a28c9c89cc4be164b21c93e4af28086
Review one task for spec compliance.

Task brief: (task id T5; AC ids T5.AC1.. in the order of the Acceptance criteria bullets)
## Task 5: Run the paid suite once after the coordinator's go and report the result

Depends on: Task 4

Source requirement R5 and acceptance A6. Stop rule first: this task starts only when the coordinator (COORD-IronClaude) has sent the go for the paid run in this session; write its words and the time to `./artifacts/go.md`. Without that file, end this task as blocked with that reason, spend nothing and report to the coordinator.

Before any spend, record in `./artifacts/rerun-report.md` that these pass: `uv run pytest tests/paid -q`, `uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q` (seven cases), `make lint` and `make test` (cite the logs of Task 4). Create the folder `./artifacts/evidence`. Then run once, from the repository root, exactly: `IRONCLAUDE_PAID_RUN=1 IRONCLAUDE_PAID_EVIDENCE=<this package's ./artifacts/evidence folder as an absolute path> uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -s -rP`, under the caps in `tests/paid/budget.py` (expected spend about 10 USD); run only that test file so `tests/paid/test_gate_canary.py` does not run. If the switches or credentials are not available, end the task as blocked with that reason and do not fake evidence. If a cap is hit or a case fails, stop, write the report with what happened and do not rerun.

`./artifacts/rerun-report.md` holds the exact command, the spend from the case evidence, each case result with the body its relay message printed (from the `-s` or `-rP` output or `relay-messages.txt` in the evidence folder), the `coordinator_tools` list of each case, the value recorded for the type of C4's push message and the ledger `receipt` against the transport `msg_` id (no equality asserted), and, when C4 ran, the paths of the title and sweep captures with whether the `paid-test:` prefix survived in `terminal.title` at ask and at end. It states whether the coordinator opened a question menu in any case. Write `./artifacts/u3-gate-inputs.md` with those capture paths and the observation only; the gate decision itself belongs to the coordinator.

Acceptance criteria:
- `./artifacts/go.md` exists, or the task ended as blocked with the missing-go reason and no spend.
- `./artifacts/rerun-report.md` and `./artifacts/u3-gate-inputs.md` exist, cite the evidence folder paths, and show the pre-spend results, the exact command and the result of each of C0 to C6 (a skipped case says why).
- The command ran once: the report shows one start time and no second run; a failed case is reported as a finding, not retried.
- `git status --short` shows no change under `src/superclaude/cli/asks/`.
Global constraints: - Scope is `tests/paid/` and this package. No file under `src/superclaude/` changes: `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/` and `src/superclaude/core/WORKER-CONTRACT.md` stay as they are. No `.claude/` path is edited or staged.
- Tasks 1 to 4 are free: no model call, no spend. Task 5 is the only spend and starts only on the go of the coordinator (COORD-IronClaude), as its stop rule says. The owner's standing rule (relayed 2026-12-08) is that live runs are approved; the caps in `tests/paid/budget.py` (25 USD, 600 calls) still apply.
- Task 5 runs C0 to C6 once. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- The work goes on branch `ironbelly/issue-1142-brief` (from `origin/integration`); the executor commits nothing and opens no pull request.
- The worker, sender and C2 sessions keep `AskUserQuestion`: the case C2 needs it, and the isolated HOME `settings.json` is shared by every session, so the deny goes on the coordinator's launch command only.
- UNVERIFIED until settled: whether the new brief wording alone is enough for every model run, and whether the deny flag parses as intended when it follows the prompt; the paid run in Task 5 settles both.
- Tests to change are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
Start sha: 4076582a6a28c9c89cc4be164b21c93e4af28086
Diff against the start snapshot: (no change to tracked product files since the start snapshot: git diff against the start snapshot for tests/ and src/ is empty; this task writes evidence only)
New untracked files written by this task, all in the package .dev/tasks/to-do/TASK-WF-briefFixSource-20261208-155926/artifacts/: go.md, rerun-report.md, u3-gate-inputs.md, t5-collect.log, t5-paid-run.log, t5-git-status.log, and the evidence folder evidence/ (C0.json to C3.json, relay-messages.txt, overlay-hashes.json, screens/, transcripts/).
The paid run was started once (t5-paid-run.log line 1 START 2026-12-08T16:59:26Z, last line END 17:15:44Z; the file holds one pytest session, line 50 "2 failed, 2 passed, 3 skipped").

Codegraph context
index_state: fresh
checked_at: 2026-12-08T16:02:58Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: none (this task changes no symbol).
Extras of this task: lint skip and tests skip (no product change); the paid suite is the evidence itself.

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
