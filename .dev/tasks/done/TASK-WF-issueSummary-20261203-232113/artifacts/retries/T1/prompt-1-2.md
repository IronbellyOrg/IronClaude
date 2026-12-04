ff6053b576a65e13a20806b771a1a5ff83453a5e
Review one task for spec compliance.

Task brief: ## Task 1: Test both ruleset forms on a scratch repository and record the result

In a scratch repository the owner names (ask for it before any GitHub write; it must be public and on the same plan as IronbellyOrg/IronClaude, and must not be an IronClaude or Coder repository), test two ways to make review by the code owner mandatory for `.github/issue-watch-approvers/` only: form A, a branch ruleset whose `pull_request` rule sets `require_code_owner_review` to true (with `required_approving_review_count` 0, then 1 if 0 does not enforce it) plus a CODEOWNERS line for that directory; form B, a separate ruleset with the `file_path_restriction` rule on that directory. Source requirements: the protection step and the three open decisions in `./source.md`. Existing files for context: `.github/rulesets/protect-master.json` and `.github/rulesets/protect-integration.json` (0 required reviews, no code-owner review, bypass actor RepositoryRole 5 in mode `pull_request`).

Under each form also test a pull request that edits only `.github/CODEOWNERS` (form A: the file carries the line `/.github/CODEOWNERS @ironbelly`; form B: the restricted paths include `.github/CODEOWNERS`) (MF-2). Write the result to `./artifacts/t1-ruleset-test.md`.

Acceptance criteria:
- T1.AC1: `./artifacts/t1-ruleset-test.md` exists and states, for each form, whether GitHub accepted the ruleset on this plan, quoting the API reply when it refused.
- T1.AC2: For each accepted form it states whether a pull request that changes only the list directory was blocked without the code owner's review, and whether a pull request that changes another path still merged with 0 reviews.
- T1.AC3: It states, for each accepted form, whether a pull request that edits only `.github/CODEOWNERS` was blocked without the code owner's review (MF-2).
- T1.AC4: It states whether a repository admin (the bypass actor) could merge the list change without the code owner's review, for each form.
- T1.AC5: It ends with one recommended form and the exact `required_approving_review_count` it needs, which Task 11 and the owner's decision read.
Global constraints: ## Constraints

- Open owner decisions (not answered on issue 900 as of this plan). The plan uses the recommendation as its default and names the tasks that read the answer: trusted branch is `integration` (recommended; read by Task 9); the limit for using a last-known-good copy is 3600 seconds (recommended; read by Task 6); the ruleset form is the code-owner-review form unless the Task 1 evidence says otherwise (read by Task 11). The plan is not implemented before the owner answers these three.
- Build on issue 753 (PR 1167, merged 2026-12-03): maintainers and admins already approve through the role read each cycle (`approver_roles` set to "on"), and an empty approvers list is already valid when roles are on. That behaviour stays. The "holds no id" refusal of this issue therefore applies only when `approver_roles` is off.
- Fail closed means: when the fresh list is unusable (fetch failed, text invalid, no id with roles off) the watcher uses a cached last-known-good copy only if it is not older than the stale limit, writes an `approvers_stale` audit line, and otherwise accepts no approval by stopping the cycle with a closed reason.
- The config file that names the source stays a local file, and the cached copy is a local file the same user can edit. The stale limit only bounds how old an untampered cached copy may be; it does not stop a same-user edit of the cache, because the fetch time is stored in that file. Hardening this is not part of this plan.
- Out of scope: the shared owner GitHub login (issues 722 and 928) and the Free-plan limit for private repositories (issue 839).
- Exactly one added GitHub read per cycle, counted as a shared call (`CallBudget.spend_shared`), so the budget work of issues 817 and 815 can account for it.
- Python work uses UV only: `uv run pytest tests/issue_watch -v`, `uv run pytest tests/issue_pipeline tests/org_rulesets -v`, and `make lint`. Code stays inside the import rules pinned by `tests/issue_watch/test_module_boundaries.py`.
- Live GitHub writes and host changes (creating a scratch repository, running the ruleset PUT or POST commands (N1), editing the host config files, filing the Coder issue) are not done by the implementing session without the owner's explicit go; the tasks produce the commands and drafts. Nothing in this plan pushes to, or talks to, the upstream SuperClaude repository.
Start sha: ff6053b576a65e13a20806b771a1a5ff83453a5e
Diff against the start snapshot: the full diff (git diff against the start snapshot, then new files in full, then the Codegraph context block) is in the file /home/coder/workspaces/worktrees/IronClaude/issue-900/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/review-input/T1-diff-1-2.md; read all of it
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T1.AC5 at=artifacts/t1-ruleset-test.md:39 anchor=source.md:7 chk=amiss:n,false:y,harm:n,constraint:n family=recommendation-states-open-decision-as-settled fix=say the plan default and the chat relay, not "already the owner's choice" first=A1 origin=new: the recommendation said the form is the owner's choice already while source.md:7 lists it as open.
F1.2 sev=blocking trigger=B2 ac=T1.AC1 at=artifacts/t1-ruleset-test.md:9 anchor=artifacts/t1-ruleset-test.sh:148 chk=amiss:n,false:y,harm:n,constraint:n family=test-conditions-overstated fix=say "Each Form A round" and describe the Form B request first=A1 origin=new: the conditions sentence said every round used a pull_request rule; the Form B round sent a push ruleset.
Saved-probe re-check hit locations (may be empty): (empty)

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
