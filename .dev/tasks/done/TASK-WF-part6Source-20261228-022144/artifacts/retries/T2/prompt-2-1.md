4155f4fb1f174cf746faa41289eb631d114e0ded
Review one task for spec compliance.

Task brief: ## Task 2: Create command, plan gate and evidence range check

Depends on: Task 1

In `SKILL.md`, Wave 0. Every new multi-line command block of Tasks 2 and 3 goes in one new section of `SKILL.md` outside the Wave bullets, which the bullets name; each bullet stays one line, in its present order (R2:M5). That section also holds the Repository lines block, and the Wave 0 all-ordinals bullet names it in place of its own `REPO=` span, keeping its halt sentence (D1). The create command reads `REPO` and its two names in its own shell call (C1). A value the operator typed with `--base` or `--head` is first written by the Write tool to a new file outside the checkout, so no shell parses it, and the call reads it with `"$(cat <file-1>)"` and `"$(cat <file-2>)"`; without `--base` the default branch is read from GitHub as in Constraints; without `--head` the checkout's branch is read with `git branch --show-current`. The command then passes `--repo "${REPO:?}" --base "${BASE:?}" --head "${HEAD_BRANCH:?}"`; `--draft` at level 3 is unchanged. The plan gate passes `--base "origin/${BASE:?}"` (C1). The evidence range check reads the protected names from the base branch's copy of the roles file with `git config --blob "origin/${BASE:?}:.github/branch-roles.conf" --get-regexp '^roles\.'`, reads each value with `while read -r _ NAME`, fed without a pipe (R2:M1), keeps one `--exclude "refs/remotes/origin/${NAME:?}"` for each name that `git rev-parse -q --verify` finds, and passes `--range "origin/${BASE:?}...HEAD"`; an unreadable file still means no `--exclude` (`:?` on each, C1). The level 0 rebase sentence keeps its pinned words and names its command: the lines that read `BASE` as for the create command, then `git rebase "origin/${BASE:?}"` (R2:M4). Add the Write-file rule once, where `BASE` is first defined. Under `--worktree` (C1), the `## Worktree binding` rule, every `$WT` command of the skill and the two reference preambles use `"${WT:?}"`, and each such call sets `WT` itself: the operator's typed path is read as a typed `--base` is, refused when empty (`git -C ""` means the current folder), then resolved with `rev-parse --show-toplevel`.

Acceptance criteria:
T2.AC1: The scan, now also run on these bullets, fails on their old text and passes after the edit.
T2.AC2: The create command lines, run under bash and zsh with a stub `gh` in a repository with no origin, make no `gh` call (C1).
T2.AC3: The Repository lines, followed by a `gh` call, run under bash and zsh, make no `gh` call with an empty or a malformed origin, and make it with a good one (D1).
T2.AC4: The evidence range command lines, run under bash and zsh (R2:M1) in a temporary repository with a stub `superclaude` and a roles file on the base branch, pass one `--exclude` for each protected branch that exists and none when the file is missing.
T2.AC5: `tests/pr_submit/test_pre_pr_checks.py`, `test_merge_guard_protocol.py`, `test_conflict_sync_protocol.py`, `test_static_grep.py`, `test_worktree_protocol.py` (the `"${WT:?}"` forms, C1) and `tests/skills/test_worker_contract.py` are moved to the new text, assert no less, and pass.
T2.AC6: Each halt reason of these bullets (`plan_gate_base_unreadable`, `plan_gate_refused`, `evidence_guard`, a misrouted address) is unchanged.
T2.AC7: Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:346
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
Start sha: 4155f4fb1f174cf746faa41289eb631d114e0ded
Diff against the start snapshot: read the file /home/coder/workspaces/worktrees/IronClaude/issue-1774/.dev/tasks/to-do/TASK-WF-part6Source-20261228-022144/artifacts/t2-2-1.diff (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1774; public repository)
Delta diff from the previous reviewed tree (empty on the first review): read the file /home/coder/workspaces/worktrees/IronClaude/issue-1774/.dev/tasks/to-do/TASK-WF-part6Source-20261228-022144/artifacts/t2-2-1.delta.diff
Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:409 anchor=src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:348 chk=n,y,n,n family=live-default-line fix=say a commented alternative replaces the matching line first=A1 origin=new: run as written, --base and --pr runs use the default branch.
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
