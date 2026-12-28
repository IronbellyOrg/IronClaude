65b0b62517164331ad305d3eeb5f9c5a134800f1
Review one task for spec compliance.

Task brief: ## Task 3: Impact calls, publish, open check, and the scan over every document

Depends on: Task 2

In `SKILL.md`: Wave 3 and VG-1 pass the impact skill the base commit id, read with `git rev-parse -q --verify "origin/${BASE:?}^{commit}"` (C1) after `BASE` is read in that call, as `--diff <base_sha>`; a failed read counts as `graph:absent`, as a blocked impact run does today. Wave 6 publishes `"<target_sha>:${HEAD_BRANCH:?}"` with `HEAD_BRANCH` read in the same call, keeping the rules that it is the pull request's own head branch, never the default or a protected branch, never forced. The Wave 6 open check reads `HEAD_BRANCH` in the same call and lists `"refs/heads/${HEAD_BRANCH:?}"` in both forms; a failed read stays `pr_not_open`. In `refs/merge-guard.md`, write the lost-create lookup of the create path as `gh pr list --repo "${REPO:?}" --head "${HEAD_BRANCH:?}" --state all`, in one inline span, not a fenced block (C4: `tests/pr_submit/test_merge_guard_protocol.py` refuses a fenced line that starts with an assignment), that sets `REPO` with the Repository lines (F1) and `HEAD_BRANCH` itself and refuses empty values, with `HEAD_BRANCH` read as the create command reads it (Task 2), and add to `SKILL.md` one sentence: any command composed with a branch name, one described in words included, follows the same rule (B2). Add one more sentence there: a Python call gets a branch name from an environment variable set in the same shell call and read inside Python, never written into the Python text (R2:M2). Widen the scan to every `.md` of the skill and `commands/pr-submit.md`, and fix whatever else it finds in the same way. Convert every repository command of the Constraints documents, and have the widened scan refuse in them `--repo` with any value other than `"${REPO:?}"` or `<checked-owner/name>`, an `<owner/repo>`, `<owner>` or `<repo>` placeholder in command text, `$REPO` or `${REPO}` outside the Repository lines, a `REPO=` assignment, inline or fenced, that is not both Repository lines (F1), a `repos/` path without `${REPO:?}`, and a document that passes the repository without the Repository lines sentence, with a self-check for each (D1). In `refs/thread-reply.md` (C2), the conversation comment of section 4 takes its text from a file written by the Write tool, as `-F body=@<file>`, and the section 5 fallback follow-up is posted the same way; the pinned comment line in `tests/skills/test_worker_contract.py` moves with it.

Acceptance criteria:
T3.AC1: The widened scan fails on 4e8221db74 and passes after the edit.
T3.AC2: `tests/pr_submit/test_static_grep.py` fails when a `scripts/*.sh` with a `gh` command line is missing from `_RESOLUTION_SCRIPTS`, whose existing refusal test covers each listed script (D1).
T3.AC3: The tests that pin the old repository form move to the new one, assert no less and pass: `tests/skills/test_worker_contract.py` and, under `tests/pr_submit/`, `test_static_grep.py`, `test_conflict_sync_protocol.py`, `test_pre_pr_checks.py`, `test_pr_open_check.py` (`READ_STATE`) and `test_merge_guard_protocol.py` (`CLEAR_COMMAND` and its `gh pr view` and `gh pr create` lines) (D1).
T3.AC4: `sc-impact-protocol` accepts the value passed (its `--diff` rule verifies `<base>^{commit}`), and no impact call names a branch.
T3.AC5: A test in `tests/pr_submit/test_static_grep.py` fails when the lookup command in `refs/merge-guard.md`, or in `SKILL.md` the general sentence, the Python sentence or the level 0 `git rebase "origin/${BASE:?}"` command, is missing (C5) (R1:F2).
T3.AC6: `tests/pr_submit/` and `tests/skills/` pass (this includes `tests/skills/test_decide_pipeline_suite.py`), `make lint`, the format check, and `make sync-dev` with `make verify-sync` on a clean copy pass.
T3.AC7: Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:363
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
Start sha: 65b0b62517164331ad305d3eeb5f9c5a134800f1
Diff against the start snapshot: read the file /home/coder/workspaces/worktrees/IronClaude/issue-1774/.dev/tasks/to-do/TASK-WF-part6Source-20261228-022144/artifacts/t3-1-1.diff (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1774; public repository)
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
