b285ded9f96921e391828e7999fb7cd46ddc9cf5
Review one task for spec compliance.

Task brief: Task 7: Add hook-output tests that fail on full-style delivery. Create `tests/hooks/test_pragmatic_subagent.py` in the style of `tests/hooks/test_freshness_subagent_start_policy.py` (isolated `HOME` under `tmp_path`, `cwd=home`, `subprocess.run` with a 20-second timeout), running the real source script `src/superclaude/hooks/scripts/pragmatic-subagent.js` with `node`. Install the styles into the isolated home with `superclaude.cli.install_user_setup.install_output_styles(home=tmp_path)` so the install path is part of the test. Mark the module with `pytest.mark.skipif(shutil.which("node") is None, ...)` and a reason naming the missing `node`. Cases: normal run, with returncode 0, one JSON object, `hookEventName == "SubagentStart"`, `additionalContext` starting with `PRAGMATIC MODE ACTIVE\n\n`, containing the tested paragraph, shorter than 10,000 characters, and not containing the Communication-section marker text `REQUIRED RESPONSE STYLE. MANDATORY` (these assertions fail on today's delivery of the full 34,310-character style); and missing helper file, with only `pragmatic.md` installed (delete the helper from the isolated home), empty stdout, stderr containing `Failed to load Pragmatic instructions from` and the path ending `pragmatic-helper.md`, returncode 1.
AC ids:
- T7.AC1: `uv run pytest tests/hooks/test_pragmatic_subagent.py -v` passes with the Task 4 hook.
- T7.AC2: The normal-run test fails when the hook reads `pragmatic.md` instead of the helper: demonstrate it once by running the same assertions against a `tmp_path` copy of the script whose `stylePath` is changed back to `pragmatic.md`, leaving `src/superclaude/hooks/scripts/pragmatic-subagent.js` as Task 4 left it.
Notes for the reviewer: The new test file is untracked (read it with the Read tool, about 105 lines). Run it yourself with `PYTHONDONTWRITEBYTECODE=1 uv run pytest -p no:cacheprovider tests/hooks/test_pragmatic_subagent.py -v`; the implementer's saved run is /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/t7-check.log (verify rather than trust it). Do not modify any file, including the hook script. `git diff b285ded9f96921e391828e7999fb7cd46ddc9cf5 -- src/superclaude/hooks/scripts/pragmatic-subagent.js` should be empty (the hook was changed by Task 4, before this task's snapshot). T7.AC2 asks for the demonstration "inside" the run; judge whether the third test does that: it builds a copy of the script that reads `pragmatic.md`, runs it, and asserts that the shared normal-run assertion function raises `AssertionError`. You may also reason about which assertion trips (the full style is about 35,000 characters and contains the Communication heading).
Global constraints: Constraints of the plan: Out of scope: stripping Claude Code's note with CLAUDE_CODE_REMOVE_PROMPT_STRINGS, and renaming existing report files. The hook keeps its missing-file behaviour: no stdout, an explanatory stderr message, exit code 1. The tested paragraph is stored byte-exact in `./artifacts/tested-paragraph.txt` (706 characters; at /home/coder/workspaces/worktrees/IronClaude/issue-1273/.dev/tasks/to-do/TASK-WF-issueSummary-20261211-162715/artifacts/tested-paragraph.txt); every check compares the exact text from that file, never a length. Sizes are counted in characters. Edit only under `src/`, `tests/`, `docs/` and `Makefile`.
Start sha: b285ded9f96921e391828e7999fb7cd46ddc9cf5
Diff against the start snapshot: `git diff b285ded9f96921e391828e7999fb7cd46ddc9cf5 -- tests/` shows nothing for the new file because it was created after the snapshot as an untracked file, so read `tests/hooks/test_pragmatic_subagent.py` in full. No other file was touched by this task. Codegraph context: index_state: fresh, checked_at: 2026-12-11T16:39:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1273, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1273. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents: none (a new test module).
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
