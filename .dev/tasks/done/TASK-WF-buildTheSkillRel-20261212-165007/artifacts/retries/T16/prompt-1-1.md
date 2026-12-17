0ce42a6c56248020d46e17d1ec19eea6858ac4dc
Review one task for spec compliance.

Task brief: Task 16 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 16: Update the page's pinning test to match", plan lines 248-261; read them in full). Work asked: edit `tests/docs/test_release_procedure.py` to match the Task 15 page: change the `_REQUIRED_COMMANDS` rows that name the old branches to role placeholders, replace the two plain `gh pr create` rows with the two `/sc:pr-submit --monitor 3 --frozen-head` rows, delete the rows for `git switch --detach`, the `gh run list ... --commit <merge-sha>` check and the `.files | length` line, add rows for the lines Task 15 wrote (prep review-state and merge lines, the notes line, the evidence comment, the `sub_issues` call, the two `gh issue close` lines, the by-hand record line, the Step 3 ancestry line, one row per fenced prep line); every other current row stays required. Pin the place of the notes line (Step 4 only, before `gh release create`, which names `--notes-file <notes-file>` and not `docs/releases/`). Add `test_release_and_merge_back_are_opened_with_pr_submit`, `test_page_has_the_go_wrong_table`, a test that Steps 4 and 5 say the owner merges by hand and runs the skill again, and the pins for "Prep stops here", the `/sc:release-prep` name and the parity of the page's stage and commit lines with the prep skill's `SKILL.md`. Move the checks-not-registered test to Step 4, parametrize the review-state test for the prep PR, Step 4 and Step 5, keep `test_step2_has_its_own_commands` as the Step 2 precondition test and add a separate Step 3 ancestry test; update the comment above `_REQUIRED_COMMANDS`; add the old-flow strings to `test_removed_text_is_gone`. This test file does not read `release.sh`. The builder also added tests for the tag order (create, compare, push, prove), the Step 6 text and the agent path name.
AC ids in bullet order:
T16.AC1: `uv run pytest tests/docs/test_release_procedure.py` passes against the Task 15 page, including the prep-skill parity row (no skip); `make lint` exits 0 after this edit to a Python test file.
T16.AC2: `uv run pytest tests/skills/test_release_protocol.py` also passes against the Task 15 page.
T16.AC3: The untouched tests (`test_verify_tag_on_the_release_line`, `test_every_gh_line_names_the_fork`, `test_banned_merge_options`, `test_contents_links_resolve`) still pass unedited.
T16.AC4: Reverting one required line on the page makes its row fail.
T16.AC5: `grep -n 'release.sh' tests/docs/test_release_procedure.py` prints nothing, so the page pull request is green with no skill present.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 0ce42a6c56248020d46e17d1ec19eea6858ac4dc
Diff against the start snapshot: `tests/docs/test_release_procedure.py` is tracked and changed: `git diff 0ce42a6c56248020d46e17d1ec19eea6858ac4dc -- tests/docs/test_release_procedure.py` (start snapshot tree 0ce42a6c56248020d46e17d1ec19eea6858ac4dc, the Task 15 state). The page is `docs/developer-guide/release-procedure.md` (tracked, unchanged in this task). You may run read-only commands and tests (no edits, no git writes): `uv run pytest tests/docs/test_release_procedure.py -q`, `uv run pytest tests/skills/test_release_protocol.py -q` (about 45 s), `make lint`, `grep -n 'release.sh' tests/docs/test_release_procedure.py`; to probe AC4 copy the page and the test file into a temp folder first (never edit the originals). Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
