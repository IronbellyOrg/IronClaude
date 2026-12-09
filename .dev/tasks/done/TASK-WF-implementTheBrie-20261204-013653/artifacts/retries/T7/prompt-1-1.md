7842b7dedb7f3dea72160c895c69952aa0c54850
Review one task for spec compliance.

Task brief: ## Task 7: Add the CHANGELOG entry and run the full set of checks

Depends on: Task 5, Task 6

Edit `CHANGELOG.md`: add one subsection at the top of "## [Unreleased]" (above the first existing "###" entry), titled "### Pragmatic output style: every reply ends with the open questions block". Write two or three short bullets in plain English: what the rule does (every top-level reply ends with every question still open, each complete on its own, "None." when empty); where it is kept (`.dev/open-asks.md` at the repository root, never committed, kept out of git through `git rev-parse --git-path info/exclude`); the sweep exception change (the block is still required in the coordinator's `/sc:sweep` reply) and that subagents and workers return their questions to their parent. Mention the new test file `tests/commands/test_pragmatic_open_asks.py`. Add that the installed copy under `~/.claude/output-styles/` is refreshed by `superclaude update` or `superclaude install --force`, not by a plain `superclaude install` (which keeps an existing file) and not by `make sync-dev`.

Acceptance criteria:
- T7.AC1: The `[Unreleased]` section starts with the new subsection, it names `src/superclaude/output-styles/pragmatic.md`, and it names `superclaude update` or `superclaude install --force` as the way to refresh the installed style.
- T7.AC2: `uv run pytest tests/commands/test_pragmatic_plain_english.py tests/commands/test_pragmatic_open_asks.py tests/commands/test_sweep_command.py tests/skills tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py -q` passes; if any test fails, the failure and its output are reported and a failure unrelated to the six edited files is reported, not fixed.
- T7.AC3: `make sync-dev` then `make verify-sync` both exit 0, and `make lint` reports no issue in the files this plan touched.
- T7.AC4: `git diff --name-only HEAD` lists only these paths: `src/superclaude/output-styles/pragmatic.md`, `src/superclaude/skills/sc-sweep-protocol/SKILL.md`, `docs/user-guide/commands.md`, `CHANGELOG.md`, `tests/commands/test_sweep_command.py` and paths under `.dev/tasks/` (the plan packages, which are always staged), and `git status --short` shows untracked paths only under `.dev/` plus `tests/commands/test_pragmatic_open_asks.py`; `git diff --name-only HEAD -- .claude` prints nothing and no new `.claude/` path is staged.
Global constraints: - Edit only the files named in the tasks. Never edit the installed `~/.claude/output-styles/pragmatic.md`, and never stage anything under `.claude/` (gitignored sync output of `src/`).
- `src/superclaude/hooks/scripts/pragmatic-subagent.js` is not edited: it strips the frontmatter and injects the whole style body into every subagent, so the scope sentence written in the style (the rule binds the top-level session only) is what keeps subagents from printing the block.
- The style rule that starts "- EVERY response includes a DONE / NEXT table." stays exactly one primary bullet plus four sub-bullets, and the pinned sentences of that rule stay word for word, including "in any other response it closes the response" (pragmatic.md line 22) and "Non-exempt replies keep the ordinary table and its placement" (pragmatic.md line 25). The block is made to follow them by a precedence sentence in the new section, not by editing them.
- Counted text in the style stays true (tests/commands/test_sweep_command.py lines 552-556, 622-624 and 627-632): "Except for the sweep chat-summary exception above," occurs exactly 6 times and never inside the primary rule (new text must not reuse that phrase), "non-exempt example" occurs exactly 4 times (never write "non-exempt examples"), "| Status | Result |" occurs 4 times and "| NEXT | None. |" twice.
- No em dash and no en dash anywhere in the style text. The sweep skill must not contain the words stop, retry, release, merge or removal (a test bans them) and must not contain the path `src/superclaude/`.
- Chosen form for an empty list: the block is always printed and reads "None.". Chosen heading: "**Open questions for you:**" (the phrase "waiting on you" is banned inside the section, so the heading must not contain it).
- Chosen rule for the file: `.dev/open-asks.md` is never committed. It is kept out of git by adding one line to the file that `git rev-parse --git-path info/exclude` prints, not by editing `.gitignore`. `.dev/tasks/` stays staged as the owner rule says; this file is a different path.
- Steps that belong to the session after this plan is implemented and are not tasks here: commit, push, `/sc:pr-submit --monitor 3`, then writing `.dev/issues/pragmatic-open-asks/result.md` (outcome, pull request link, what changed, anything not done) and telling the coordinator that the pull request is open. They need the pull request link, which this plan is barred from creating.
Start sha: 7842b7dedb7f3dea72160c895c69952aa0c54850
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653/artifacts/t7-checks.log b/.dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653/artifacts/t7-checks.log
deleted file mode 100644
index 92ee0fabb..000000000
--- a/.dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-013653/artifacts/t7-checks.log
+++ /dev/null
@@ -1,58 +0,0 @@
-## full pytest set
-tests/skills/test_issue_orca_worktree.py:204: in git
-    proc = subprocess.run(
-/home/coder/.local/share/uv/python/cpython-3.10-linux-x86_64-gnu/lib/python3.10/subprocess.py:526: in run
-    raise CalledProcessError(retcode, process.args,
-E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-184/test_ws_tracked_settings_file_0/wts/issue-302', 'add', '.claude/settings.local.json']' returned non-zero exit status 1.
-=========================== short test summary info ============================
-FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
-======= 1 failed, 4988 passed, 3 skipped, 2 xfailed in 313.67s (0:05:13) =======
-## make sync-dev
-rc=0
-   Commands:  38 files
-   Hooks:     20 files
-   Templates: 52 files
-## make verify-sync
-rc=0
-  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
-
-✅ All components in sync.
-## make lint
-rc=0
-Running linter...
-uv run ruff check .
-All checks passed!
-## changelog top
-## [Unreleased]
-
-### Pragmatic output style: every reply ends with the open questions block
-2
-1
-## diff names vs HEAD
-CHANGELOG.md
-docs/user-guide/commands.md
-src/superclaude/output-styles/pragmatic.md
-src/superclaude/skills/sc-sweep-protocol/SKILL.md
-tests/commands/test_sweep_command.py
-## status (untracked and others, outside .dev/tasks)
- M CHANGELOG.md
- M docs/user-guide/commands.md
- M src/superclaude/output-styles/pragmatic.md
- M src/superclaude/skills/sc-sweep-protocol/SKILL.md
- M tests/commands/test_sweep_command.py
-?? .dev/reflect/pre-pragmatic-open-asks-20261204003145/
-?? .dev/reflect/pre-pragmatic-open-asks-r2-20261204011339/
-?? tests/commands/test_pragmatic_open_asks.py
-## .claude diff
-claude-diff done
-claude-staged done
-## dash check on changelog entry
-dash rc=1
-## the failing test alone
-============================== 1 failed in 1.61s ===============================
-## git ignore config
-## do the six edited files appear in that test file?
-0
-
-## unrelated failure (reported, not fixed)
-tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified fails in this workspace: its temporary repo runs `git add .claude/settings.local.json`, and the user's global git ignore file (~/.config/git/ignore) lists `**/.claude/settings.local.json`, so git refuses the add (exit 1). The test file mentions neither pragmatic nor sweep and none of the six edited files; it is a workspace setting, not a result of these edits.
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
