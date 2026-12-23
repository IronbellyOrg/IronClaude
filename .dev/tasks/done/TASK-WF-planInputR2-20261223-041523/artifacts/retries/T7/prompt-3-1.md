6d66246279f1cbbbdfb63e7a3a56279c7accdf1e
Review one task for spec compliance.

Task brief: ## Task 7: Add the Jev arm

Depends on: Task 5

In `.dev/issues/1104/research/run.py` implement `measure --arm jev` as described in `./source.md`, sections "Arms" (arm 4) and "Revision 1" (Jev).

Ask one Noul question per candidate over its index line, packing at most 128 questions and an estimated 24,000 state tokens (characters divided by four) per request. Flag an issue at probability 0.3 or higher and write the flagged numbers as screen replies over the same index parts of 100, so `build_shortlist.py` and the baseline judge run unchanged. For the `s10k` set run the screen only. Store as Jev token counts only the usage figures of the replies; a reply without them makes the record `unavailable`. Before each request add its estimated price at 0.042 USD per million input tokens to one running total kept in `data/jev-spend.json` across all freezes, and send nothing that would take the total past 5 USD.

Covers: REQ-1104006

Acceptance criteria:
T7.AC1: A test with a fake Jev shows the packing limits, the 0.3 flag rule and that the judge receives exactly the flagged issues.
T7.AC2: A test shows a failed call or a reply without usage gives no stored token count and no estimate in its place.
T7.AC3: A test shows the spend total survives `freeze --replace` and stops further calls with the reason recorded.
T7.AC4: A test shows Jev input tokens are stored on their own and also counted in the arm's input total.
T7.AC5: Start state: none, reads no runtime id at start: ./source.md:17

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
Start sha: 6d66246279f1cbbbdfb63e7a3a56279c7accdf1e
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T7-r3-1.diff (diff of the start snapshot against the current tree, for: .dev/issues/1104/research/run.py, tests/skills/test_issue_research_runner.py).
Delta diff from the previous reviewed tree (empty on the first review): read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T7-r3-1-delta.diff
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:1351 anchor="a reply without them makes the record `unavailable`" chk=n,n,n,y family=jev-usage-missing fix=read the usage figures before any shape or probability check, make a reply without both unavailable, and test an invalid reply without usage first=A1 origin=new: an invalid reply without usage is retried and its request goes uncounted.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:540 anchor="Before each request add its estimated price at 0.042 USD per million input tokens to one running total" chk=n,n,n,y family=jev-spend-uncounted fix=reserve the spend before the probe question and test it first=A1 origin=new: the probe question is not added to the running total.
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:463 anchor="a reply without them makes the record `unavailable`" chk=n,n,n,y family=jev-usage-missing fix=drop the `shape and` guard from the usage check so every reply without both counts is unavailable, change the [1] test row to expect unavailable and add a {} row first=A1 origin=late: an empty or non-object reply has no usage but is marked invalid and asked again.
F2.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:1328 anchor="Store as Jev token counts only the usage figures of the replies" chk=n,n,n,y family=jev-usage-partial fix=start jev_tokens empty, add only the names the reply reported, and test a reply carrying only input_tokens first=A1 origin=late: a missing output count is stored as a measured 0.
Saved-probe re-check hit locations (may be empty): call_jev usage order and the probe spend reservation in run.py; the new Jev cases and the probe spend test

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
