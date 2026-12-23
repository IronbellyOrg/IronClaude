f516b5987d7104e95032f5dfbf8a24067575147d
Review one task for spec compliance.

Task brief: ## Task 2: Add the model call layer and `probe`

Depends on: Task 1

In `.dev/issues/1104/research/run.py` add one function for Claude calls and one for Jev calls, and the `probe` command, as described in `./source.md`, sections "Headless calls", "Arms" (arm 4), "Environment variables the coordinator needs" and "Revision 1" (Probe, Jev).

The Claude function uses `ClaudeProcess` from `src/superclaude/cli/pipeline/process.py` unchanged, with `reviewer_profile=True` and the extra arguments the source lists, the model set on every call, `JEV_API_KEY` and `JEV_API_URL` passed as empty values in `env_vars`, and a fresh working folder per call that holds only the files passed in. It returns the reply text, the four usage counts, duration, served model ids and exit status read from the stream-json output. A missing usage count or served model, or a served model other than the one `probe` recorded for that requested id, makes the record `unavailable`, never zero. The Jev function uses the standard library, reads `JEV_API_URL` and `JEV_API_KEY`, sets a timeout, sends at most 128 questions, checks every probability is between 0 and 1 and that the returned model equals the requested one. Confirm the request and usage field names against the TypeSafe System One API page before writing them.

`probe` resolves the panel seats with `superclaude review panel resolve --run-id issue-1104-research --env gateway` (M-09) and saves the resolution. For each requested model (for a panel seat, the id Task 8 gives, M-07) it makes one call with an agent supplied through `--agents` whose text orders a marker word as the answer, and requires that word in the reply. It makes one synthetic Jev question. It writes `data/probe.json` with pass or fail per arm, the usage fields seen and the served model id per requested id. It records the `panel` arm as failed when a seat is served by a model other than the one requested (compared after the gateway name is mapped) or two seats share a served model; tier names used by other arms are recorded as served (M-01). It records an arm as failed when a reply lacks the served model or a usage count the arm needs (all four for a Claude call) (M-02).

Covers: REQ-1104006, REQ-1104008

Acceptance criteria:
T2.AC1: A test with a fake `claude` program shows the command line has no permission bypass, names exactly `Read,Grep,Glob` as tools, sets the model, passes the Jev variables empty, and that usage, duration and served model are read from its output.
T2.AC2: A test shows a reply without usage, without a served model or from a different served model is `unavailable`, not a success with zero tokens.
T2.AC3: A test shows a reply without the marker word makes `probe` record that arm as failed.
T2.AC4: A test shows a substituted seat model, or two seats with one served model, makes `probe` fail the `panel` arm (M-01).
T2.AC5: A test shows a `probe` reply missing a usage count or the served model makes that arm fail (M-02).
T2.AC6: Tests show the Jev function refuses more than 128 questions, a probability outside 0 to 1, a different returned model and a timeout, each as a recorded failure.
T2.AC7: A test shows that with the variables unset the output names them, and that a set key value appears in no output and no file.
T2.AC8: Start state: none, reads no runtime id at start: ./source.md:17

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
Start sha: f516b5987d7104e95032f5dfbf8a24067575147d
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T2-r2-2.diff (diff of the start snapshot against the current tree, for: .dev/issues/1104/research/run.py, tests/skills/test_issue_research_runner.py).
Delta diff from the previous reviewed tree (empty on the first review): read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T2-r2-2-delta.diff
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=.dev/issues/1104/research/run.py:409 anchor="usage, duration and served model are read from its output" chk=y,n,n,n family=duration-source fix=take the duration from duration_ms of the result line, missing is not measured; fake prints a known value and the test asserts it first=A1 origin=new: the duration is timed by the runner, not read from the output.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:290-300 anchor="It returns the reply text, the four usage counts, duration, served model ids and exit status read from the stream-json output." chk=n,n,n,y family=exit-status fix=add an exit status field set from the return code and assert it first=A1 origin=new: the call record has no exit status.
F1.3 sev=blocking trigger=B1 ac=T2.AC4 at=tests/skills/test_issue_research_runner.py:345-356 anchor="two seats with one served model, makes `probe` fail the `panel` arm" chk=y,n,n,n family=shared-seat-test fix=add a case where two seats name one model and assert the shared-model reason first=A1 origin=new: no test depends on the shared-model rule.
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:443 anchor="A failed or unavailable call is a recorded failure." chk=n,n,n,y family=jev-uncaught-error fix=catch http.client.HTTPException, treat a reply whose answers, answer entry or usage is not an object as invalid, add a test case for each covers="A failed or unavailable call is a recorded failure." first=A1 origin=late: some bad Jev replies crash the call instead of being recorded.
Saved-probe re-check hit locations (may be empty): http.client.HTTPException and the wrong-shape branch in call_jev, run.py; the new Jev cases in the test file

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
