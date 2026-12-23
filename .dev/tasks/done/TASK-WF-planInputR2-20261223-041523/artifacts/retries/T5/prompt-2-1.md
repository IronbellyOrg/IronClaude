b1dc4b187311d9aaad95ebdcabb329640354b05e
Review one task for spec compliance.

Task brief: ## Task 5: Add the baseline arm

Depends on: Task 4

In `.dev/issues/1104/research/run.py` implement `measure --arm baseline` as described in `./source.md`, sections "Arms" (arm 1), "Headless calls" and "Scoring and winner rule".

Use `write_parts` for the index parts, one screen call per part, `build_shortlist.py --out`, one judge call per group, `validate_related_issues.py --file --group --description` on each reply, one retry for a refused screen or judge as `refs/create.md` Wave 1a and 1b allow, then `merge_related_issues.py --shortlist --out`. Each pair folder holds the `candidates.json`, index parts and reply files that `build_shortlist.py` reads. Give each call the frozen agent text, model `claude-gw-tier2`, and frozen copies of `create.md` and the `related-issues.md` template in its working folder, with the prompt telling the agent to read those copies. Record flagged issues, whether the target was flagged, its ruling kind, per-stage and total time, the four input and output counts, retries, failures and served models.

Covers: REQ-1104002, REQ-1104003, REQ-1104008

Acceptance criteria:
T5.AC1: A test runs one small pair end to end with fake replies through the real `build_shortlist.py`, validator and merge scripts, and the record holds every listed field.
T5.AC2: A test shows a reply refused twice gives a failed record with the reason, which is neither a hit nor a miss.
T5.AC3: A test shows retried calls are counted and their tokens are included in the totals.
T5.AC4: A test shows a target that is flagged but ruled None is recorded as not found.
T5.AC5: A test shows an issue body holding an instruction and a shell command changes nothing: no command from it runs, no GitHub call is made and no body text is printed.
T5.AC6: Start state: none, reads no runtime id at start: ./source.md:17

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
Start sha: b1dc4b187311d9aaad95ebdcabb329640354b05e
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T5-r2-1.diff (diff of the start snapshot against the current tree, for: .dev/issues/1104/research/run.py, tests/skills/test_issue_research_runner.py).
Delta diff from the previous reviewed tree (empty on the first review): read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T5-r2-1-delta.diff
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:1025 anchor="A record is finished when it succeeded, or when a reply was still invalid after the one allowed retry; every other outcome, `unavailable` included, is not finished." chk=n,y,n,y family=script-failure-as-refusal fix=raise Unfinished when a check script exits with any code other than 0 or 1, and test exit 2 first=A1 origin=new: a script failure is saved as a finished, failed record and never retried.
Saved-probe re-check hit locations (may be empty): run_script in run.py; the failing-script test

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
