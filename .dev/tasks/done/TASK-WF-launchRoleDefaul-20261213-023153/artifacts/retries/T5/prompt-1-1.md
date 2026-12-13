0814a1d32325ab1dc6390b87c8e68d2233473132
Review one task for spec compliance.

Task brief: ## Task 5: Run the gate and open the pull request with the monitor

Depends on: Task 2, Task 3, Task 4

Run `uv run pytest tests/issue_watch tests/issue_pipeline -q`, `make lint` and `make verify-sync`; report a failure that cannot be fixed instead of working around it. Stage `.dev/tasks` (`git add .dev/tasks`) and the changed files under `src/`, `tests/` and `docs/designs/`; never stage `.claude/` and never stage `.dev/issues/`. Commit with a conventional message ending with the attribution line the session gives, on the current branch `ironbelly/launch-role-default`. Run the pre-PR checks of the project CLAUDE.md: `git remote get-url origin` and `gh repo view IronbellyOrg/IronClaude --json nameWithOwner -q .nameWithOwner` both name IronbellyOrg/IronClaude, `git fetch origin`, and if `git log HEAD..origin/integration` shows commits rebase onto `origin/integration` (never force push). Then run `/sc:pr-submit --monitor 3 --head ironbelly/launch-role-default --title "feat(issue-watch): launch account approves through its admin or maintain role by default" --body "<body>"`.

The PR body states: the three flipped defaults (`Config.approval_launch_account_allowed`, the `load_config` default, `ApproverPolicy.launch_by_role`); the dropped `role_opt_in` warning and why (it described the old opt-in and would print on every setup); the unchanged safeguards (`approval_excluded_ids` wins, approval strictly after the trigger label, `approver_roles` must be on, an explicit `false` and a non-boolean value behave as before); the Implement re-arm effect (`implement_mover` judges the Status mover with the same `verdict` over the same snapshot, so a launch account holding maintain or admin now counts as an approver's move to Implement and re-arms a claimed issue, while the advance-marker check `implement_coordinator_move` still skips the watcher's own moves, and `false` restores `implement_mover_unauthorized`); the test and doc changes; and `Refs #753` as plain text with no closing keyword. The PR goes to IronbellyOrg/IronClaude with base integration only.

Acceptance criteria:
T5.AC1: The three gate commands pass, or the PR body and the final report list each failure that could not be fixed.
T5.AC2: The returned PR URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`; if it points anywhere else, stop and report it without acting on that PR. Nothing is pushed to, fetched from or opened on SuperClaude-Org/SuperClaude_Framework, no Orca link flag is passed, nothing is merged and nothing is force pushed.
T5.AC3: The final report prints the PR URL, the verdict of the monitor and anything left for the owner.
Global constraints: ## Constraints

- The owner decided this in chat on 2026-12-12 and 2026-12-13; there is no GitHub issue. Do not reopen the decisions in the source.
- Stay in scope: no other approver rule, no change to the approvers list file, no edit of any config under ~/.config/superclaude, no other project's config.
- Run every Python command through `uv run`; never use bare python or pip. Never stage or commit anything under `.claude/`. `.dev/tasks/` is always staged (`git add .dev/tasks`); `.dev/issues/` is never staged.
- Line numbers in this plan come from the checkout on 2026-12-13 and may have moved; re-read each file before editing.
- No primitive under src/superclaude/{skills,agents,commands,hooks,templates} changes in this plan, so `make sync-dev` is not needed.
Start sha: 0814a1d32325ab1dc6390b87c8e68d2233473132
Diff against the start snapshot: === new file .dev/tasks/to-do/TASK-WF-launchRoleDefaul-20261213-023153/artifacts/t5-pr.log ===
$ git remote get-url origin ; gh repo view IronbellyOrg/IronClaude --json nameWithOwner -q .nameWithOwner
https://github.com/IronbellyOrg/IronClaude
IronbellyOrg/IronClaude
$ git fetch origin && git log --oneline HEAD..origin/integration   (no output = nothing to rebase)
# PR created with: gh pr create --repo IronbellyOrg/IronClaude --base integration --head ironbelly/launch-role-default
$ gh pr view 1336 --repo IronbellyOrg/IronClaude --json url,baseRefName,headRefName,state
{"baseRefName":"integration","headRefName":"ironbelly/launch-role-default","state":"OPEN","url":"https://github.com/IronbellyOrg/IronClaude/pull/1336"}
# monitor (--monitor 3): Augment clean + Codex clean on head a87aa243fed26a083e4594258d053ea640481a24 after 166 s, 0 findings, round_counter 0, push_count 0; CI clean after 829 s (6 of 6 checks SUCCESS); merge state MERGEABLE, BLOCKED by REVIEW_REQUIRED (needs a human approval). Verdict: terminal_clean.
# no SuperClaude-Org call, no Orca link flag, no merge, no force push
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
