3c48f310cc8d33e779f475a007a0641f2a71504f
Review one task for spec compliance.

Task brief: ## Task 3: Add `mine` and `label` for the hold-out pairs

Depends on: Task 2

In `.dev/issues/1104/research/run.py` add `mine` and `label` as described in `./source.md`, section "Cases" (`holdout`).

`mine` reads the issues fetched by `prepare`, finds pairs whose newer body says it duplicates, overlaps, is covered by or supersedes another issue, leaves out the 14 pairs and the three pairs 963 dropped ((774, 717), (932, 517), (955, 801)), and prints numbers only. `label` asks two independent readers on `claude-gw-tier1b`, each with the two issues as files, to answer yes or no on whether the two ask for overlapping work; a pair enters the hold-out only when both say yes. It takes candidates in a fixed order until 30 pairs are confirmed or none are left, records every verdict in the manifest, and writes the `holdout` case files over today's issue set. A network, gateway or timeout failure records no verdict; a rerun of `label` asks that reader again (M-04). `label` prints how many pairs it asked about still lack a verdict and lists them in the manifest (M-14).

Covers: REQ-1104004

Acceptance criteria:
T3.AC1: A test shows `mine` finds each marker kind, skips the 17 known pairs and prints no title or body.
T3.AC2: A test with fake readers shows a pair with one yes and one no is left out, an unreadable reply counts as not confirmed, and the manifest records both verdicts.
T3.AC3: A test shows a reader that timed out leaves no verdict and is asked again on a rerun (M-04).
T3.AC4: A test shows fewer than 20 confirmed pairs is reported with the real count and nothing is padded.
T3.AC5: Start state: none, reads no runtime id at start: ./source.md:17

Explicit instruction of the coordinator for this task (authorized 2026-12-23):
"A rerun of `label` asks pairs that still lack a verdict again, also when 30 pairs are already confirmed, and keeps every pair that then confirms." (This settles the note of the last plan review.)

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
Start sha: 3c48f310cc8d33e779f475a007a0641f2a71504f
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T3-r2-1.diff (diff of the start snapshot against the current tree, for: .dev/issues/1104/research/run.py, tests/skills/test_issue_research_runner.py).
Delta diff from the previous reviewed tree (empty on the first review): read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T3-r2-1-delta.diff
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=T3.AC1 at=.dev/issues/1104/research/run.py:592 anchor="finds pairs whose newer body says it duplicates, overlaps, is covered by or supersedes another issue" chk=n,n,n,y family=marker-forms fix=allow a link bracket before the number, take every number in a list after a marker, and test each form first=A1 origin=new: link and list forms are missed.
F1.2 sev=blocking trigger=B1 ac=T3.AC1 at=tests/skills/test_issue_research_runner.py:435 anchor="skips the 17 known pairs" chk=y,n,n,n family=known-pairs-test fix=build the test issues from all pairs and dropped pairs, one with the new issue numbered lower, and assert none is mined first=A1 origin=new: the test shows 2 of 17 known pairs skipped.
Saved-probe re-check hit locations (may be empty): _MARKER and mine_pairs in run.py; today_issues and the linked and listed test in the test file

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
