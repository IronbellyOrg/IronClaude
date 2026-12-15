86bc0f63ba0441d67138d26a016b6d5cf60e6eb1
Review one task for spec compliance.

Task brief: Task 8 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (plan lines 130-140; read them): three tests in `tests/skills/test_release_protocol.py` (stop-code coverage, raw-line scan, page-equals-script). This is the re-review after one fix pass for F1.1 below.
AC ids in bullet order:
T8.AC1: The stop-code test fails when a code is removed from the stub tests and passes with all eight present.
T8.AC2: The raw-line scan passes on `release.sh` and fails on a copy with `--squash` added (tripwire only, noted in the test comment).
T8.AC3: The page-equals-script test passes on the current page and fails on a copy of the page whose merge line lacks `--match-head-commit`.
T8.AC4: `uv run pytest tests/skills/test_release_protocol.py` passes in full, and `tests/docs/test_release_procedure.py` is not edited by this task.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 86bc0f63ba0441d67138d26a016b6d5cf60e6eb1
Diff against the start snapshot: Only `tests/skills/test_release_protocol.py` (untracked) is the review package. Start snapshot tree 86bc0f63ba0441d67138d26a016b6d5cf60e6eb1 holds the Task 7 version: `git show 86bc0f63ba0441d67138d26a016b6d5cf60e6eb1:tests/skills/test_release_protocol.py | diff - tests/skills/test_release_protocol.py`. You may run read-only commands and the tests (no edits, no git writes): `uv run pytest tests/skills/test_release_protocol.py -q`, `-k "stop_code or raw_line or page_lines or only_writers"`; to probe F1.1 copy the file to a temp folder first (never edit the original). Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill.
Delta diff from the previous reviewed tree (empty on the first review): The fix pass changed only: in `test_every_stop_code_has_a_seeded_case` the file text that is scanned for `stop code=<CODE>` is cut at the comment `# -- the script pinned by text scans`, so literals inside the checker itself no longer count (the in-memory removal assertion is kept); in `raw_line_violations` a line that starts with `}` resets the current function name, so top-level lines belong to no writer.
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T8.AC1 at=tests/skills/test_release_protocol.py:2274 anchor="The stop-code test fails when a code is removed from the stub tests" chk=y,n,n,n family=self-referential-scan fix=Scan only the text outside this test and its helper, for example cut the text from the "# -- the script pinned by text scans" marker onward before calling `codes_missing_from_stub_tests`. Alternatively build the mutated string in the test so it never holds a literal `stop code=PR_SELECT`. Keep the in-memory removal assertion. covers="fails when a code is removed from the stub tests and passes with all eight present": The scan counts the test file's own literal as a stub-test assertion. Removing the real PR_SELECT assertions from the stub tests still passes.
Saved-probe re-check hit locations (may be empty): F1.1 (also look at the delta for any new defect it introduced).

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
