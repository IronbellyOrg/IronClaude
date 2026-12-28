6aa74226d56bc85cf00c94759b094bcdf218dab8
Review one task for spec compliance.

Task brief: ## Task 1: Read names into variables in the conflict references, with the first half of the scan

Add to `tests/pr_submit/test_static_grep.py` one scan and apply it to `refs/conflict-mechanical.md` and `refs/conflict-intent.md`. Command text is each line of a fenced block (comment lines apart) and each backtick span holding `git`, `gh`, `uv`, `superclaude`, `make`, a `.sh` script, or `--base`, `--head`, `--diff`, `--range`, `--exclude`. The scan refuses a placeholder whose text has `branch`, `base`, `head` or `ref`, or is `<name>` (commit id placeholders such as `<base_sha>`, database ids and lines starting `/sc:` apart); a `$` variable holding such a name without braces or outside double quotes; and a fenced block or command-text span that uses `${BASE}`, `${HEAD_BRANCH}` or `${NAME}`, with or without `:?` (R2:M3), without assigning it there (B3: a span without the assignment passes only when a parenthesis directly after its closing backtick names the block or section holding its reading lines; a mention elsewhere on the line excuses nothing, R1:F1). One exception (B1): on a flag-table row, a span that is exactly one flag and its placeholder, such as `--base <branch>`, passes; nothing wider. A self-check gives the scan made-up text of each refused kind, an unassigned `${BASE:?}` included (R2:M3), and expects a failure. A second static check (C1), over each block and command span this part adds, changes or moves (the test names them), fails when a variable used there is not assigned there or is used without `:?`, with the same parenthesis exception.

In `refs/conflict-mechanical.md`: the probe command takes `--base "${BASE:?}"`; step 10(d) reads `HEAD_BRANCH` and lists `"refs/heads/${HEAD_BRANCH:?}"`; step 12 publishes `"<target_sha>:${HEAD_BRANCH:?}"` with the variable read in that block. A failed read keeps the step's reason (`pr_not_open` at 10(d); at step 12 nothing is published and the step's existing failure handling applies). In `refs/conflict-intent.md` section 10, the diff takes `"origin/${BASE:?}...HEAD"` (C1) with `BASE` read in that block.

Acceptance criteria:
T1.AC1: The scan fails on both files as they are at 4e8221db74 and passes after the edit; its self-check passes.
T1.AC2: Every name in the changed blocks is assigned in the same block and used as `"${...:?}"` (C1).
T1.AC3: `tests/pr_submit/test_conflict_sync_protocol.py` (`PUSH_LINE`, the allowed programs test), `tests/pr_submit/test_pr_open_check.py` (`READ_BRANCH`), `tests/pr_submit/test_static_grep.py` and `tests/skills/test_worker_contract.py` (its pinned `gh pr` and publish lines) are moved to the new text and pass.
T1.AC4: `tests/pr_submit/` passes.
T1.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md:29
Global constraints: ## Constraints

- One pull request against `integration` in `IronbellyOrg/IronClaude`, the last part of issue 1774, named on one line only. A person merges; no follow-up issues or sub-issues.
- No script, Python, hook or settings change. Edit `src/superclaude/skills/sc-pr-submit-protocol/`, `src/superclaude/commands/pr-submit.md` (only where the widened scan finds something, C1) and `tests/` only, never `.claude/`. Fewer than 1,500 changed lines.
- No guard, check or halt is weakened; every existing failure reason stays. A test that pins old command text moves to the new text and asserts no less than before.
- The repository is public: no commit, test, comment or pull request text holds a working attack string.
- The rule: (C1) each new or changed command block, and each command this part moves, sets every value it uses in the same shell call (`REPO`, the base and head names, the protected names, and `WT` under `--worktree`), uses it only as `"${NAME:?}"`, which refuses an empty one, and chains its lines with `&&`. A failed or empty read stops the step.
- Repository name (D1): the new section of `SKILL.md` (Task 2) holds one "Repository lines" block: the `REPO="$(git remote get-url origin | sed -E '...')"` assignment that `SKILL.md` line 378 holds today, then `[[ "$REPO" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ && ! "/$REPO/" =~ /[.][.]?/ ]] || REPO=` (the scripts' pattern, `[.]` written for `\.`), so a bad value becomes empty. Every `REPO=` assignment in these documents, existing or new, inline or fenced, is both Repository lines (F1), kept on one physical line joined by `&&` (the allowed programs test reads a line's first word). Every command of the skill's documents and `commands/pr-submit.md` that passes the repository (`--repo`, an `<owner/repo>` placeholder, a `gh repo view` argument, a `repos/` path) uses `"${REPO:?}"` (`repos/${REPO:?}/`); the GraphQL `owner` and `repo` values are `"${REPO%%/*}"` and `"${REPO##*/}"` after `: "${REPO:?}"`. Each document holding such a command says that the same shell call starts with these lines, and that sentence counts as `REPO`'s assignment in both scan checks. A command printed for a person to run carries the checked name written out as `<checked-owner/name>`, never a variable. These documents are `SKILL.md`, `commands/pr-submit.md` and, under `refs/`, `augment-poll.md`, `ci-poll.md`, `conflict-intent.md` (after Task 1), `conflict-mechanical.md`, `merge-guard.md`, `review-retrigger.md` and `thread-reply.md`. Scripts stay unchanged.
- Base and head of a pull request: `gh pr view <N> --repo "${REPO:?}" --json baseRefName -q .baseRefName` (or `headRefName`), with `REPO` set by the Repository lines in that call (D1). Default branch: `gh repo view "${REPO:?}" --json defaultBranchRef -q .defaultBranchRef.name`.
- Pull request body: the places changed, the places not changed with the reason (source section "Not changed, and why"), and the limits of the scan, including that it cannot check the Python calls (R2:M2). It also lists as known notes, left unchanged (C3; line numbers at 4e8221db74), the unquoted file paths, code symbols and reply text at `refs/conflict-intent.md` lines 21, 29 and 65-66, `refs/conflict-mechanical.md` lines 103 and 140, `SKILL.md` lines 363 and 390, and `refs/thread-reply.md` line 12.
- Not run locally: `make test`. Hosted checks are the full gate, except that the zsh cases of Task 2 skip where zsh is absent: they are run locally where zsh exists, and the pull request body says the hosted checks may not run them (D2).
Start sha: 6aa74226d56bc85cf00c94759b094bcdf218dab8
Diff against the start snapshot: read the file /home/coder/workspaces/worktrees/IronClaude/issue-1774/.dev/tasks/to-do/TASK-WF-part6Source-20261228-022144/artifacts/t1-2-2.diff (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1774; public repository)
Delta diff from the previous reviewed tree (empty on the first review): read the file /home/coder/workspaces/worktrees/IronClaude/issue-1774/.dev/tasks/to-do/TASK-WF-part6Source-20261228-022144/artifacts/t1-2-2.delta.diff
Earlier blocking findings of this start (empty on the first review): 
F2.1 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1322 anchor="on a flag-table row, a span that is exactly one flag and its placeholder, such as `--base <branch>`, passes; nothing wider" chk=n,n,n,y family=scan-exception-width fix=require the row to start with a flag cell first=A1 origin=late: the exception applies to any table row.
F2.2 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1294 anchor="The scan refuses a placeholder whose text has `branch`, `base`, `head` or `ref`" chk=n,n,n,y family=scan-loose-exemption fix=match sha, merge_base and database as whole parts first=A1 origin=late: any placeholder holding the letters sha is excused.
F2.3 sev=blocking trigger=B4 ac=scope at=tests/pr_submit/test_static_grep.py:1349 anchor="without assigning it there" chk=n,n,n,y family=scan-loose-exemption fix=accept read only where it starts a command first=A1 origin=late: the word read anywhere counts as setting the name.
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
