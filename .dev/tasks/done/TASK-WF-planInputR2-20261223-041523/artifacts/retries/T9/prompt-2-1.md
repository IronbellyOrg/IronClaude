ebbf1164f136365d40930e6fcc672f9cbcf77612
Review one task for spec compliance.

Task brief: ## Task 9: Write the scorer

Depends on: Task 6, Task 7, Task 8

Create `.dev/issues/1104/research/score.py` and have `run.py score` load it by file path, as described in `./source.md`, sections "Scoring and winner rule" and "Revision 1" (Winner rule). It reads only the records and manifest of one freeze and writes `.dev/issues/1104/research/results.json`, which holds numbers, ids and fixed words only.

For each arm and set give the found count, each miss by issue number, retention, ruling kinds, screen, judge and total time, the input and output counts (infrastructure-failure attempts shown apart; ranking sums only the attempts that produced a finished record, M-08), retries, failures and served models. Pass, fail and ranking use `s0`, `holdout` and `s1k` only. A set gives no pass or fail when any `baseline` record on it is failed, missing or `unavailable`, or when the baseline found no target on it. A candidate passes a set only if it finds every target the baseline of the same freeze found there and none of its own records there is failed, missing or `unavailable`. It passes overall only if it passes all three sets. Order overall passers by input tokens summed over the three sets, then time. `s10k` is reported and never decides. Add the projected rows for 1,000 and 10,000 issues from the formula of the research report, Finding C (screen input 125,600 per 100 issues, judge input 82,900 per judge, judges equal to flagged divided by 5.5, flagged 47 in the low case and 12.3 percent of issues in the high case), each row marked `projected`. Add a `panel` row for 10,000 issues, marked `projected`: the current check's projection times the number of seats (M-03).

Covers: REQ-1104002, REQ-1104003, REQ-1104007

Acceptance criteria:
T9.AC1: A test with 56 made-up `s0` records shows all four arms score the same 14 pairs, and removing one arm or pair is reported as incomplete.
T9.AC2: A test shows a candidate that misses one baseline target on one of the three sets fails overall, the cheapest overall passer ranks first and equal tokens are ordered by time.
T9.AC3: A test shows a failed, missing or `unavailable` baseline record, and a baseline with no found target, each give no pass or fail for that set and no overall passer.
T9.AC4: A test shows a candidate with an `unavailable` record cannot pass and is never shown with zero tokens.
T9.AC5: A test shows `s10k` records change no pass, fail or order, every row is marked `measured` or `projected`, and Overlap and Duplicate counts are separate from the found count.
T9.AC6: Start state: none, reads no runtime id at start: ./source.md:17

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
Start sha: ebbf1164f136365d40930e6fcc672f9cbcf77612
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T9-r2-1.diff (diff of the start snapshot against the current tree, for: .dev/issues/1104/research/run.py, .dev/issues/1104/research/score.py, tests/skills/test_issue_research_runner.py).
Delta diff from the previous reviewed tree (empty on the first review): read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T9-r2-1-delta.diff
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/1104/research/score.py:73 anchor=.dev/issues/1104/research/run.py:1193; "For each arm and set give the found count, each miss by issue number" chk=n,y,n,y family=found-count-10k fix=set screen_only = set_name == "s10k" and arm in AT_10K and add a test with judged baseline records on the 10,000-issue set covers="For each arm and set give the found count" first=A1 origin=new: the found count is blanked for every arm on the 10,000-issue set, also for arms that screen and judge there.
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
