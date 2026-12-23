64b1f59736c0ff8611716c04fad910ce0e68307d
Review one task for spec compliance.

Task brief: ## Task 10: Add `report` and `verify`

Depends on: Task 9

In `.dev/issues/1104/research/run.py` add `report` and `verify`, as described in `./source.md`, sections "What to build", "Cases" and "Acceptance criteria".

`report` writes `.dev/issues/1104/research/report.md` from `results.json` and the manifest. It opens with `## In plain words`, then per-arm and per-pair tables, how the sets were built, model and panel selection, cache treatment, measured and projected numbers in separate tables, and limitations: 14 positive pairs; hold-out labels lean towards what the current check finds; the word-ranking union was chosen after seeing the 14 answers; headless calls differ from the production subagent; distractors from another project are easier than same-project issues; no 10,000-issue run of the full check; the served-model check reads only Claude's own output (M-12); for `baseline` and `panel`, a target in a full part of 100 is read in the same part in `s1k` as in `s0` (one in the last part gains about 19 filler issues), so `s1k` mostly measures added cost, added flags and ranking competition, not a harder screen (M-06). It ends with a recommendation taken from the winner rule with its recall and cost trade-off, deploying nothing. An arm that did not run or was blocked, Jev included, is named as a blocker to a complete four-arm comparison. `verify` checks the freeze hashes, record completeness, that report numbers equal `results.json`, that measured and projected rows are never mixed, that no committed research file holds secret-like text or a run of issue body text, and it makes no network or model call.

Covers: REQ-1104001, REQ-1104003, REQ-1104004, REQ-1104007

Acceptance criteria:
T10.AC1: A test builds a report from made-up results and finds each listed section, the separate projected table and the Jev blocker sentence when Jev has no records.
T10.AC2: A test shows the report never states that the found count is a count of correct rulings.
T10.AC3: A test shows `verify` fails on an edited number, a planted secret-like string and a planted issue body sentence, and passes on the clean set with network and `claude` unavailable.
T10.AC4: Start state: none, reads no runtime id at start: ./source.md:17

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
Start sha: 64b1f59736c0ff8611716c04fad910ce0e68307d
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T10-r3-2.diff (diff of the start snapshot against the current tree, for: .dev/issues/1104/research/run.py, .dev/issues/1104/research/score.py, tests/skills/test_issue_research_runner.py).
Delta diff from the previous reviewed tree (empty on the first review): read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T10-r3-2-delta.diff
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/1104/research/run.py:1679 anchor=.dev/issues/1104/research/score.py:152 chk=n,y,n,n family=per-pair-outcome fix=store each pair's own union-retention result in its per-pair row and read that; test two pairs sharing a target first=A1 origin=new: the 10,000-issue word-ranking column looks a target number up in the list of lost targets, so both pairs of a shared target read as lost when one is.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:1788 anchor="An arm that did not run or was blocked, Jev included, is named as a blocker to a complete four-arm comparison" chk=n,n,n,y family=blocker-partial fix=name a blocker when any deciding set has a missing or unfinished record for the arm, and say which first=A1 origin=new: a blocker is written only when the arm finished no pair at all.
F1.3 sev=blocking trigger=B2 ac=scope at=.dev/issues/1104/research/run.py:1881 anchor=.dev/issues/1104/research/run.py:1789 chk=n,y,n,n family=blocker-partial fix=word the background as what was to be compared first=A1 origin=new: the opening always says three other ways were run, also when one did not run.
F1.4 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:1809 anchor="ends with a recommendation taken from the winner rule with its recall and cost trade-off" chk=n,n,n,y family=recommendation fix=when no arm passes show each candidate's found count and input tokens and name a next experiment; test it first=A1 origin=new: with no passer the report gives no recall, cost or next experiment.
F1.5 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:2065 anchor="`verify` checks the freeze hashes, record completeness" chk=n,n,n,y family=verify-completeness fix=also report records whose status is neither ok nor invalid; test it first=A1 origin=new: completeness looks at absent files only, so unfinished records print verify ok.
F1.6 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:2036 anchor="no committed research file holds secret-like text or a run of issue body text" chk=n,n,n,y family=verify-body-scan fix=include the Python files in the issue-text comparison; test it first=A1 origin=new: every committed code file is skipped by the issue-text check.
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/1104/research/run.py:1840 anchor=.dev/issues/1104/research/score.py:84 chk=n,y,n,n family=unmeasured-as-zero fix=when a candidate is blocked or has unfinished deciding records, say it was not measured or how many records finished instead of turning a missing found count into 0; pick "came closest" only from fully finished arms and say none can be named if there are none; test with no Jev records first=A2 origin=fix-induced: the no-winner recommendation prints a missing found count as 0 and can name an arm as closest when no candidate ran.
F2.2 sev=blocking trigger=B2 ac=scope at=.dev/issues/1104/research/run.py:1808 anchor=.dev/issues/1104/research/run.py:759 chk=n,y,n,n family=invalid-called-unfinished fix=treat invalid replies as finished: say the arm has invalid replies or give its input tokens from the finished records, and do not say records are unfinished; test one invalid candidate record first=A2 origin=fix-induced: an arm with one reply still invalid after the retry is reported as having unfinished records.
F3.1 sev=blocking trigger=B2 ac=scope at=.dev/issues/1104/research/run.py:1814 anchor=.dev/issues/1104/research/score.py:274 chk=n,y,n,n family=pooled-pair-count fix=call the pooled figures pair runs over s0, holdout and s1k and say s1k repeats the s0 pairs, in the per-arm lines and the winner sentence; update the expected strings in the tests first=A3 origin=new: the recommendation reports the pooled count as answered pairs, but s1k uses the same pairs as s0, so the figure overstates how many pairs were tested.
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
