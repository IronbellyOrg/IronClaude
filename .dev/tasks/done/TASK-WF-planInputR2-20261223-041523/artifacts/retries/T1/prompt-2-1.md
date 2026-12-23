702c5a885c6c5aedec2d830a15edad2d3d738ed4
Review one task for spec compliance.

Task brief: ## Task 1: Build `prepare` and the case manifest

Create `.dev/issues/1104/research/run.py` with the `prepare --archive <dir>` command and `.dev/issues/1104/research/manifest.json`, as described in `./source.md`, sections "What to build", "Cases" and "Revision 1" (Data and handover).

On every run, before writing any other data, `prepare` writes `research/data/.gitignore` with the content `*`. It joins the two archive parts, checks the tar sha256 before extracting, and extracts only `candidates.json`, `prepare.py` and `results.json` of the 963 measurement by exact member name. It reads today's issues of `IronbellyOrg/IronClaude` with `read_issues` of `fetch_candidates.py`. It reads distractors from the open and closed issues of `anthropics/claude-code` with GET calls, newest first, following the next-page link, keeping issues created before 2026-12-01, skipping pull requests, until the 10,000-issue set is full, and adds 1,000,000 to each distractor number. When too few issues are left it stops and prints the count. It writes the case files for the sets `s0`, `s1k` and `s10k`: per pair a `description.md` built by the 963 description rule and a candidate list without the new issue. The manifest records the 14 pairs, every input hash, the description rule, set sizes, the distractor source and hash, and the fixed settings (8 parallel calls, one retry of an invalid reply, Jev model, threshold and question wording, panel combination rule, winner rule, Jev spend limit).

Covers: REQ-1104002, REQ-1104004

Acceptance criteria:
T1.AC1: A test with a small fake archive shows that a wrong tar hash stops `prepare` before anything is extracted, and that a member outside the three names is never written.
T1.AC2: A test shows `s0` holds 14 pairs, each candidate list lacks its new issue and holds its target exactly once, and `s1k` and `s10k` add distractors with offset numbers and no second copy of a target.
T1.AC3: A test shows the repository name `SuperClaude-Org/SuperClaude_Framework` in any letter case is refused and that no GitHub call other than a GET is made.
T1.AC4: A test shows `data/.gitignore` with `*` is written again when it was removed, before any issue text is written, and that `prepare` prints no issue title or body.
T1.AC5: A test shows too few distractors stops with the count.
T1.AC6: Start state: none, reads no runtime id at start: ./source.md:17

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
Start sha: 702c5a885c6c5aedec2d830a15edad2d3d738ed4
Diff against the start snapshot: read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T1-r1-2.diff (git diff of the start snapshot against the current tree, for: .dev/issues/1104/research/run.py, .dev/issues/1104/research/manifest.json, tests/skills/test_issue_research_runner.py).
Delta diff from the previous reviewed tree (empty on the first review): read the file .dev/tasks/to-do/TASK-WF-planInputR2-20261223-041523/artifacts/diffs/T1-r1-2-delta.diff
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T1.AC2 at=tests/skills/test_issue_research_runner.py:164 anchor="`s1k` and `s10k` add distractors with offset numbers" chk=y,n,n,n family=s1k-distractors-untested fix=assert that each of s0, s1k and s10k has 14 case files and that the s1k pool and case lists hold the offset distractors first=A1 origin=new: only the s10k pool is checked for distractors.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/run.py:219 anchor="per pair a `description.md` built by the 963 description rule and a candidate list without the new issue" chk=n,n,n,y family=case-file-form fix=write a description.md file for each pair beside its candidate list first=A1 origin=new: no description.md is written.
F1.3 sev=blocking trigger=B4 ac=scope at=.dev/issues/1104/research/manifest.json:118 anchor="A set gives no pass or fail when any `baseline` record on it is failed, missing or unavailable, or when the baseline found no target on it." chk=n,n,n,y family=winner-rule-incomplete fix=add that sentence to settings.winner_rule first=A1 origin=new: the recorded winner rule leaves out when a set gives no verdict.
Saved-probe re-check hit locations (may be empty): tests/skills/test_issue_research_runner.py (s1k lines), .dev/issues/1104/research/run.py (description.md lines), .dev/issues/1104/research/manifest.json winner_rule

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
