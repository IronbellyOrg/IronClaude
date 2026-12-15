0563031e888d374be34da5abd46921eb3e9cde81
Review one task for spec compliance.

Task brief: Task 6: Add size, paragraph and generator tests. Create `tests/cli/test_pragmatic_helper.py`. It holds the tested paragraph as its own constant (the independent reference, equal to the contents of `./artifacts/tested-paragraph.txt`) and loads the generator from `src/superclaude/cli/pragmatic_helper.py` and the two styles from `src/superclaude/output-styles/`. Cases: the checked-in `pragmatic-helper.md` has at most 9,000 characters; it contains the paragraph exactly once; `pragmatic.md` contains the paragraph exactly once; the checked-in helper equals `build_helper(pragmatic.md text)` (drift guard); the helper still contains the headings `### Subagent and delegation discipline` and `### Artifact-based execution and handoffs` and the sentence `WRITE YOUR OUTPUT, THEN STOP.`; `build_helper` raises `ValueError` for no markers, an unclosed begin, an end before a begin, nested begins, and over-cap output (build the over-cap case from synthetic text of 9,001 or more characters between markers); `--check` returns 1 when the target differs and 0 when it matches (use `tmp_path` copies, not the real files).
AC ids:
- T6.AC1: `uv run pytest tests/cli/test_pragmatic_helper.py -v` passes on the working tree.
- T6.AC2: The test fails when the paragraph in `pragmatic-helper.md` is altered by one character, and fails when the helper file is padded beyond 9,000 characters (demonstrate each on a `tmp_path` copy inside the test itself).
Notes for the reviewer: The new test file is untracked (read it with the Read tool); `./artifacts/tested-paragraph.txt` is /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/tested-paragraph.txt. Run the tests yourself with `PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider tests/cli/test_pragmatic_helper.py -v`; the implementer's saved run is .../artifacts/t6-check.log in the same folder (verify rather than trust it). Do not modify any file. The generator exposes module constants `SOURCE` and `TARGET` that the tests monkeypatch to `tmp_path` copies so the real styles are never written. For T6.AC2 the "demonstration inside the test" is the pair of tests that alter or pad a `tmp_path` copy and assert that the shared problem-finder (`_problems`) reports it; the same `_problems` function is what the real-file test asserts is empty, so judge whether that design makes the real-file test fail on a one-character change or on padding past 9,000 characters (you may reason through it or demonstrate it read-only, for example by calling `_problems` on altered text in a Python snippet that writes nothing).
Global constraints: Constraints of the plan: Out of scope: stripping Claude Code's note with CLAUDE_CODE_REMOVE_PROMPT_STRINGS, and renaming existing report files. The tested paragraph is stored byte-exact in `./artifacts/tested-paragraph.txt`; every check compares the exact text from that file, never a length. Sizes are counted in characters (`len()` of the decoded text), not bytes. Edit only under `src/`, `tests/`, `docs/` and `Makefile`. Do not change wording of `pragmatic.md` other than adding the paragraph and the marker lines.
Start sha: 0563031e888d374be34da5abd46921eb3e9cde81
Diff against the start snapshot: `git diff 0563031e888d374be34da5abd46921eb3e9cde81 -- tests/` shows nothing for the new file because it was created after the snapshot as an untracked file, so read `tests/cli/test_pragmatic_helper.py` in full (about 150 lines). No other file was touched by this task. Codegraph context: index_state: fresh, checked_at: 2026-12-11T16:39:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1273, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1273. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: none (a new test module).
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
