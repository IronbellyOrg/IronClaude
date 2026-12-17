4ef8a4fe119992e3796bff953f1875c6df603dfa
Review one task for spec compliance.

Task brief: Task 5 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 5: Add the open subcommand that prepares the pr-submit checkout", plan lines 90-100; read them). Work asked: in `src/superclaude/skills/sc-release-protocol/scripts/release.sh` add `open <version> --kind release|back` (release: head staging, base release, needs state NO_PR or PR_OPEN; back: head release, base development, needs TAGGED; any other state prints `CHECK open fail why=wrong_state`; `git fetch origin` and `git worktree prune`; an open pull request for the pair prints `CHECK open pass pr=<n>`, removes its own temporary checkout with `git worktree remove` (never `--force`; a failed removal prints `CHECK open fail why=checkout_failed`) and exits 0; with no pull request it prints `CHECK open fail why=frozen_head_missing` unless `--frozen-head` appears in the installed `pr-submit.md` command or the project copy; otherwise it creates the checkout at `${TMPDIR:-/tmp}/ironclaude-release-<kind>-<version>` (reused only when it holds the head branch AND its HEAD equals `origin/<head>` AND `git status --porcelain` there is empty; otherwise removed with `git worktree remove` and created fresh with `git worktree add -B <head> <folder> origin/<head>`; `why=branch_checked_out_elsewhere` and `why=checkout_failed` are the two failures) and prints `NEXT open_pr` with the two commands `cd <folder>` and `/sc:pr-submit --monitor 3 --frozen-head --head <head> --base <base> --title "<title>" --body "<two-line body>" --timeout 1800 --output-dir <folder>-log`, then exits 1) and extend `tests/skills/test_release_protocol.py`; the harness gives the `pr-submit.md` copy the `frozen_head_missing` leg reads. The title and body texts are the builder's choice (the plan says "fixed in the script from the version and the roles read"); the body is two sentences on one printed line. Design reference: `.dev/designs/20261210-release/design.md` section 3, row `open` (untracked, read-only). `cmd_merge` and `cmd_tag` stay placeholders (later tasks).
AC ids in bullet order:
T5.AC1: A test with no pull request asserts the `NEXT open_pr` line holds `--monitor 3 --frozen-head` and the right `--head` and `--base` for both kinds; a test with an open pull request asserts `open pass pr=<n>` and that the temporary checkout was removed.
T5.AC2: One test per failure token (`wrong_state`, `frozen_head_missing`, `branch_checked_out_elsewhere`, `checkout_failed`) prints it in its case.
T5.AC3: A test with a leftover checkout on the head branch whose `HEAD` is behind `origin/<head>` (staging moved) shows the checkout replaced and the printed folder at `origin/<head>`, not reused as it was.
T5.AC4: The writes `open` makes are its own `git worktree add` and `git worktree remove` under `${TMPDIR:-/tmp}`, plus `git fetch origin` and `git worktree prune`, which write only git's own metadata; a test asserts no `gh pr create` call.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 4ef8a4fe119992e3796bff953f1875c6df603dfa
Diff against the start snapshot: Both files are untracked; the review package is their full current contents. Start snapshot tree 4ef8a4fe119992e3796bff953f1875c6df603dfa holds the Task 4 versions: compare with `git show 4ef8a4fe119992e3796bff953f1875c6df603dfa:<path> | diff - <path>` for `src/superclaude/skills/sc-release-protocol/scripts/release.sh` and `tests/skills/test_release_protocol.py`. You may run read-only commands and the test suite (no edits, no git writes; the tests create their own temporary repositories and checkouts under pytest's temp folder): `uv run pytest tests/skills/test_release_protocol.py -q`, `-k open`, `bash -n` on the script, `uv run ruff check tests/skills/test_release_protocol.py`. Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
