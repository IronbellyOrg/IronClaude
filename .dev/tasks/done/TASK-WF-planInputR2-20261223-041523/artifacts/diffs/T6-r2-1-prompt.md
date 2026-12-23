77377978b8f347b0065cb21168a823bf80adc59c
Review one task for spec compliance.

Task brief: ## Task 6: Add the word-ranking arm

Depends on: Task 5

In `.dev/issues/1104/research/run.py` implement `measure --arm wordrank` as described in `./source.md`, section "Arms" (arm 2). Start from the ranking in `.dev/issues/1104/worker-research/probe_wordrank.py` and hold the stop words of the removed `candidate_overlap.py` (commit d6d9d7570, parent version) as a constant in `run.py`.

Rank each pair's candidates by full text and by index line, record whether the target is in the top 40 of each list and of their union before any model call, then run the baseline screen and judge of `run.py` on the union. This also happens when the target fell outside both lists: the pair is then already a miss, and its screen and judge calls still run and their tokens count. For the `s10k` set record retention only and make no model call.

Covers: REQ-1104005

Acceptance criteria:
T6.AC1: A test on a small made-up set shows the same ranks on two runs, with ties broken by issue number.
T6.AC2: A test shows a target outside both top-40 lists is recorded as dropped before screening, the pair is a miss, and the union is still screened and judged with its tokens stored.
T6.AC3: A test shows the screen input holds only the union, at most 80 issues.
T6.AC4: A test shows `s10k` writes retention records and calls no model.
T6.AC5: Start state: none, reads no runtime id at start: ./source.md:17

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
Start sha: 77377978b8f347b0065cb21168a823bf80adc59c
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T6-r2-1.diff (diff of the start snapshot against the current tree, for: .dev/issues/1104/research/run.py, tests/skills/test_issue_research_runner.py).
Delta diff from the previous reviewed tree (empty on the first review): read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T6-r2-1-delta.diff
Earlier blocking findings of this start (empty on the first review): 
F6.1 sev=blocking trigger=B1 ac=T6.AC2 at=tests/skills/test_issue_research_runner.py:915 anchor="the union is still screened and judged with its tokens stored" chk=y,n,n,n family=wordrank-judge-untested fix=flag an issue of the union, assert a judge call, a ruling and tokens of both calls first=A1 origin=new: the test never reaches the judge.
F6.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:1214 anchor="Start from the ranking in `.dev/issues/1104/worker-research/probe_wordrank.py`" chk=n,n,n,y family=wordrank-query-heading fix=drop the fixed heading line before building the query and test that its words do not count first=A1 origin=new: the ranking query includes the file heading.
Saved-probe re-check hit locations (may be empty): _HEADING and word_lists in run.py; the heading test and the judged-union test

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
