51fd6cf24c6a22143a5ddb7e5ed9c6eda4bbffb6
Review one task for spec compliance.

Task brief: ## Task 4: Add `freeze` and the guarded `measure` command

Depends on: Task 3

In `.dev/issues/1104/research/run.py` add `freeze [--replace]` and the `measure --arm <name> --set <name>` command shell, as described in `./source.md`, sections "What to build", "Scoring and winner rule" (last two points) and "Revision 1" (Records, retries and freezes; Probe).

`freeze` gives the freeze a unique id (UTC time plus a short hash) and writes `.dev/issues/1104/research/freeze.json` with that id, the git commit id and the sha256 of `run.py`, `score.py`, `manifest.json`, every case file, `data/probe.json`, the panel resolution, the `issue-judge-t2` agent file, `refs/create.md`, `templates/related-issues.md`, the four scripts of the check and `comment_scan.py`, which the reply validator loads (M-11). It also saves the sha256, never the content, of the installed copies of `create.md` and the template under `~/.claude/skills/sc-issue-protocol/` and of `~/.claude/settings.json`; `measure` compares them, `verify` does not (M-10). It refuses when a listed file is missing, the `baseline` probe failed or the manifest lists a pair without a verdict (M-14), and lists a candidate arm with a failed probe as blocked. A second `freeze` is refused; `freeze --replace` first renames the old file to `freeze-<old id>.json`. `measure` refuses to start when there is no freeze, any hash differs or the arm is blocked. It writes one record per pair under `data/records/<freeze id>/<arm>/<set>/`. A record is finished when it succeeded, or when a reply was still invalid after the one allowed retry; every other outcome, `unavailable` included, is not finished. A rerun makes no call for a finished record, retries an unfinished one and keeps the tokens of every attempt, marking the attempts that were network, gateway or timeout failures. `measure` runs one arm at a time with 8 parallel calls and records that number.

Covers: REQ-1104001

Acceptance criteria:
T4.AC1: A test shows that changing one byte of `score.py` (a stand-in file until Task 9), a case file or the agent text makes `measure` refuse and name the file.
T4.AC2: A test shows a second `freeze` refuses, and `freeze --replace` keeps the old file, gives a new id and writes records into a new folder.
T4.AC3: A test shows a timed-out record is retried on the next run with both attempts' tokens kept, and a succeeded or twice-invalid record is not called again.
T4.AC4: A test shows a failed `baseline` probe stops `freeze`, and a failed candidate probe makes `measure` refuse that arm only.
T4.AC5: A test shows a pair listed without a verdict stops `freeze` (M-14).
T4.AC6: Start state: none, reads no runtime id at start: ./source.md:17

Explicit instruction of the coordinator for this task (authorized 2026-12-23):
"The user settings fingerprint of `freeze` covers only the settings that can change a call (hooks, permissions, env, outputStyle, enabledPlugins, effortLevel, alwaysThinkingEnabled), so an unrelated edit of that file does not force a new freeze. A retried pair repeats every call; no reply saved by an earlier attempt is reused. Add the acceptance test that `measure` refuses after an installed copy or one of those settings changes." (These settle problems 1, 2 and 3 of the last plan review.)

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
Start sha: 51fd6cf24c6a22143a5ddb7e5ed9c6eda4bbffb6
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T4-r2-1.diff (diff of the start snapshot against the current tree, for: .dev/issues/1104/research/run.py, tests/skills/test_issue_research_runner.py).
Delta diff from the previous reviewed tree (empty on the first review): read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T4-r2-1-delta.diff
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:756 anchor="It refuses when a listed file is missing" chk=n,n,n,y family=case-file-list fix=build the expected case-file names from the manifest pairs and holdout pairs, and test that a removed pair folder stops freeze first=A1 origin=new: a missing pair folder is silently not hashed.
Saved-probe re-check hit locations (may be empty): set_pairs and case_pairs in run.py; the missing pair folder test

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
