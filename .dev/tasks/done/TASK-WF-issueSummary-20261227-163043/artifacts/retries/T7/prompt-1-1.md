b866f7a3b7a6dbeb59104caf16f3393861c27369
Review one task for spec compliance.

Task brief: ## Task 7: Write the finding outcome list for the pull request

Depends on: Task 6

Write `./artifacts/t7-findings.md`: one line for each of the 24 findings named in the Constraints, saying for part 1 findings other than C-0861 "fixed" with what changed and the test name, for C-0861 "limit documented, stronger tie not built, open" (R1:F7; a security finding to report before merge), and for the others "part 2" or "part 3" of issue 1778. The pull request body takes these lines, adds the commit id to each fixed line, and lists the empty previous-story titles from the current story list as a known note.

Covers: REQ-1778001, REQ-1778003, REQ-1778004, REQ-1778005

Acceptance criteria:
- T7.AC1: The file holds exactly one line per C-number for all 24 findings, and no line says a finding moved to a follow-up issue.
- T7.AC2: It records that no file was removed, moved or merged; if one was, it holds the `git grep -n -F` reference search made before the change and every hit was updated.
- T7.AC3: It records the result of `uv run pytest tests/skills -q -k iteration`, `uv run pytest tests/commands -q -k iteration`, `make sync-dev && make verify-sync` and `make lint`, and that only files of this plan changed.
- T7.AC4: It states that the pull request is opened with `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude` and refers to issue 1778 with "Refs".
Global constraints: - This plan is part 1 of 3 and delivers one pull request. Part 1 is the eight findings of the ClickUp skill: C-0724, C-0819, C-0820, C-0821, C-0822, C-0851, C-0852, C-0861.
- Part 2 (planning skill, bad input refused instead of crashing): C-0725, C-0727, C-0728, C-0729, C-0730, C-0731, C-0825. Part 3 (planning skill, refresh and run files): C-0726, C-0823, C-0824, C-0826, C-0827, C-0828, C-0829, C-0862, C-0863. Parts 2 and 3 stay inside issue 1778; no sub-issue and no follow-up issue is filed.
- The pull request refers to the issue with "Refs", never with a closing word.
- Edit under `src/superclaude/` only, then `make sync-dev`. Nothing under `.claude/` is staged. No new dependency; the skill scripts stay standard library only.
- Every result word, stop code and exit code that the skill texts promise stays true: the code and `SKILL.md` and `refs/` change together.
- The full `make test` is not run locally; the hosted checks are the full gate.
Start sha: b866f7a3b7a6dbeb59104caf16f3393861c27369
Diff against the start snapshot: the task wrote one new file, .dev/tasks/to-do/TASK-WF-issueSummary-20261227-163043/artifacts/t7-findings.md; read it whole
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
