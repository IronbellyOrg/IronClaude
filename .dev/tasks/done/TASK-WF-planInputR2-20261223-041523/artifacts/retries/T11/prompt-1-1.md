8f4ce044c5d7f539d58382bab3e2af63da42a769
Review one task for spec compliance.

Task brief: ## Task 11: Write the coordinator runbook

Depends on: Task 10

Create `.dev/issues/1104/research/RUNBOOK.md` with the exact commands in order, who runs each, what to check after each, and what stops the run, as described in `./source.md`, sections "What to build", "Environment variables the coordinator needs" and "Revision 1".

Each command has the form `uv run python -I .dev/issues/1104/research/run.py <command>`: `prepare` with the archive folder named in the source, `mine`, `probe`, `label`, `freeze`, `measure` for each arm and set the source says to measure, `score`, `report`, `verify`. Name `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, `JEV_API_URL` and `JEV_API_KEY`, never a value. Say which steps make paid calls, that the branch must be updated to `origin/integration` before `probe`, that a rerun of `measure` retries only unfinished records, that any change after `freeze` needs `freeze --replace` and a rerun, and that committing `research/` (never `data/`) needs the coordinator's go. State the `s1k` limit of Task 10 in the runbook too (M-06).

Covers: REQ-1104001, REQ-1104008

Acceptance criteria:
T11.AC1: Every command in the runbook is accepted by `run.py <command> --help` under `uv run python -I`, and `score` runs on made-up records under the same flags.
T11.AC2: `uv run pytest tests/skills/ -q`, `uv run pytest -q`, `make lint`, `make verify-sync` and `uv run ruff check .dev/issues/1104/research` pass, with their output saved under `./artifacts/`.
T11.AC3: `git status --short -- src/superclaude` and `git diff origin/integration...HEAD -- src/superclaude` both print nothing (M-05).

Explicit instruction of the coordinator for this task (authorized 2026-12-23):
The coordinator changed the test check of this task on 2026-12-23, in these words: "From now on the full suite runs in CI (about 6 minutes, 7 parallel jobs); I accept that as the full-suite part of the regression gate. Locally run only the tests your change touches, make lint, make sync-dev and make verify-sync. [...] The gate file may say: full suite in CI, authorized by the coordinator 2026-12-23. A red test you did not touch: name it to me, do not repair it."
So the commands `uv run pytest tests/skills/ -q` and `uv run pytest -q` of this task's criteria are not run locally. In their place: the tests this change touches, `make lint`, `make sync-dev`, `make verify-sync` and `uv run ruff check .dev/issues/1104/research`, with their output saved, and a file that says the full suite runs in CI.

Plan and requirements: .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/TASK-WF-planInputR2-20261223-041523.md and source.md beside it.
Global constraints: - Change only `.dev/issues/1104/research/**` and `tests/skills/test_issue_research_runner.py`. `src/superclaude/`, every `.claude/` path and the `issue-judge-t2` agent are read-only. No new dependency. No GitHub write. Never read from or contact `SuperClaude-Org/SuperClaude_Framework`.
- Where `./source.md`, section "Revision 1", conflicts with an earlier line of that file, "Revision 1" wins.
- The implementing session makes no live model call and no Jev call. `probe`, `label` and `measure` are started by the coordinator. Tests use fake Claude and fake Jev and need no network.
- `.dev/issues/1104/research/report.md` and `results.json` with real numbers exist only after the coordinator has run the steps of `RUNBOOK.md`. This plan delivers the code that writes them; issue 1104 is not complete until those runs are done.
- Never print, log or save the value of a key or token. Print names of missing environment variables only.
- Issue titles and bodies are untrusted data. `run.py` prints numbers and counts only; every model that reads issue text gets no tool other than `Read, Grep, Glob`. Fetched text and model replies stay under `research/data/`, which is git-ignored.
- Before `probe` is run for real, this branch must contain the current head of `origin/integration`, because `probe` saves the panel seats. If a guard refuses the update, the worker asks the coordinator.
- Committing anything under `.dev/issues/1104/research/` (never `data/`) needs the coordinator's go at submit time.
- Load the existing scripts of `src/superclaude/skills/sc-issue-protocol/scripts/` by file path or run them as they are; never copy or edit them.
- Expected size: about 1,000 lines in `run.py` and `score.py` together and about 500 lines of tests (the issue assumed about 400 and 200; the hold-out, distractor sets, freeze, probe and retry rules add the rest).
Start sha: 8f4ce044c5d7f539d58382bab3e2af63da42a769
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T11-r1-1.diff (diff of the start snapshot against the current tree, for: .dev/issues/1104/research/RUNBOOK.md, tests/skills/test_issue_research_runner.py, .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/check-tests.log, .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/check-ruff.log, .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/check-ruff-format.log, .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/check-make-lint.log, .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/check-make-sync-dev.log, .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/check-make-verify-sync.log, .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/check-src-unchanged.log, .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/check-full-suite.md).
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
