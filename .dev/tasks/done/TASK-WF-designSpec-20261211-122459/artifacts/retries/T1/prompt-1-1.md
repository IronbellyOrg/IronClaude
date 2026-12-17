73393cb52de5e7914498c611768197026d7f01e6
Review one task for spec compliance.

Task brief: Task 1: Record the baseline test results on the unmoved code. Design step S0 (section 8 of `./source.md`). Before changing any source file, on the current base commit run `uv run pytest --collect-only -q` once for each of `tests/sweep`, `tests/asks`, `tests/run_ledger`, `tests/observe` and the whole `tests` tree, and run a full `uv run pytest`. Store the results in this package: the collected test ids in `./artifacts/baseline-collected.txt`, the ids that fail at base in `./artifacts/baseline-failing.txt`, and the base commit sha (from `git rev-parse HEAD`) in `./artifacts/baseline-sha.txt`. Every failing id is rerun once and the file records whether it failed the same way again. Every later gate in this plan reads these three files. The package is /home/coder/workspaces/worktrees/IronClaude/issue-1210/.dev/tasks/to-do/TASK-WF-designSpec-20261211-122459 and `./artifacts/` is its artifacts folder.
Acceptance criteria:
T1.AC1: `./artifacts/baseline-collected.txt` lists the collected test ids of the whole `tests` tree, and per-folder counts for the five collections above appear at the top of the file.
T1.AC2: `./artifacts/baseline-failing.txt` lists each failing id with the result of its one rerun, or states that none failed.
T1.AC3: `./artifacts/baseline-sha.txt` holds the sha of the commit the records were taken on.
T1.AC4: Tests marked `paid_real` are skipped in the run (neither opt-in switch is set) and the file says so.
T1.AC5: No file outside `./artifacts/` is changed by this task.

Global constraints: (the plan's `## Constraints`) Stage 1 changes no behaviour. The gate G after every task is: whole-tree `uv run pytest` compared with the baseline records of Task 1, `make lint`, and `make verify-sync`, plus the task's own checks. No existing file under `tests/` changes: only new test files are added. Python is run through UV only. Edit installed primitives under `src/superclaude/` and then run `make sync-dev`; never stage anything under `.claude/`. Only Tasks 1 and 3 may be done before the owner has recorded the order with the paused plan of issue 1285.
Start sha: 73393cb52de5e7914498c611768197026d7f01e6
Diff against the start snapshot: `git diff 73393cb52de5e7914498c611768197026d7f01e6` over tracked files is empty for product paths. The task created these new untracked files in `./artifacts/` (Read them; the first ones are short): baseline-sha.txt (one line, the 40-hex sha cfb2db6333b4ae05d137c466311ef6362b8e99cf), baseline-failing.txt (49 lines), baseline-collected.txt (35213 lines: 9 header lines, 35203 node-id lines, then a short closing part). The ledger files progress.md, codegraph.md and artifacts/retries/ are the executor's own bookkeeping and not part of the task. The commands the task ran: five `uv run pytest --collect-only -qq -p no:cacheprovider <folder>` (the repo's pytest settings add `-v`, so `-qq` is what gives one node id per line), one full `uv run pytest -qq --tb=no -rfE -p no:cacheprovider tests` (17 failed, 35103 passed, 71 skipped, 2 xfailed, 11 errors, 1904 s), and one rerun of the 28 failing ids together.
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
