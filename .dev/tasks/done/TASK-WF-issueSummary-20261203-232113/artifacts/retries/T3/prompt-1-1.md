ca894d9231e40a06b115c5f83dd737e292d3e23b
Review one task for spec compliance.

Task brief: ## Task 3: Add the one-call approvers read to `github.py`

Depends on: Task 2

In `src/superclaude/cli/issue_watch/github.py`, add `argv_approvers_source(repo, branch, path) -> list[str]` and `read_approvers_source(runner, timeout_for, *, repo, branch, path) -> Read` next to `repo_role_holders` (github.py:883), reusing `_call`, `classify` and `_failed` (github.py:749, 772) with `budget` None (a shared call the caller counts). One `gh api graphql` query reads, from the named repository, the blob at the expression `refs/heads/<branch>:<path>` (fields `text`, `oid`, `byteSize`, `isBinary`, `isTruncated`) and the branch tip commit `ref(qualifiedName: "refs/heads/<branch>") { target { oid } }`, so the text and the commit SHA come from one request. Branch, path, owner and name are passed as GraphQL variables with `-f`, never joined into the query text, and the expression always starts with `refs/heads/` so a tag of the same name cannot stand in. The value of a good read is a small frozen dataclass with the text as bytes, the 40-hex commit SHA and the blob oid. A missing branch or file, a truncated or binary blob, a commit id that is not 40 lowercase hex, a GraphQL `errors` key and a non-JSON reply are each a failed `Read` with a closed kind; timeouts, rate limits and auth failures map as the role read maps them. The module must still import only `runner` and `predicates` (test_module_boundaries).

Acceptance criteria:
- T3.AC1: `tests/issue_watch/test_github.py` gains tests with `FakeRunner` (tests/issue_watch/conftest.py) showing: a good reply returns the exact bytes and the commit SHA; a null object gives a failed read with kind `not_found`; `isTruncated` or `isBinary` true gives `malformed`; a commit id that is not 40 lowercase hex gives `malformed`; a reply with `errors` fails; timeout, rate limit and auth failure give the same kinds as the role read.
- T3.AC2: A test of the argv shows the branch and path appear only as variables, never inside the query text, and the expression begins with `refs/heads/`.
- T3.AC3: The function makes exactly one runner call per read and never spends the per-issue budget (`CallBudget.calls` unchanged).
- T3.AC4: `uv run pytest tests/issue_watch/test_github.py tests/issue_watch/test_module_boundaries.py -v` passes.
Global constraints: ## Constraints

- Open owner decisions (not answered on issue 900 as of this plan). The plan uses the recommendation as its default and names the tasks that read the answer: trusted branch is `integration` (recommended; read by Task 9); the limit for using a last-known-good copy is 3600 seconds (recommended; read by Task 6); the ruleset form is the code-owner-review form unless the Task 1 evidence says otherwise (read by Task 11). The plan is not implemented before the owner answers these three.
- Build on issue 753 (PR 1167, merged 2026-12-03): maintainers and admins already approve through the role read each cycle (`approver_roles` set to "on"), and an empty approvers list is already valid when roles are on. That behaviour stays. The "holds no id" refusal of this issue therefore applies only when `approver_roles` is off.
- Fail closed means: when the fresh list is unusable (fetch failed, text invalid, no id with roles off) the watcher uses a cached last-known-good copy only if it is not older than the stale limit, writes an `approvers_stale` audit line, and otherwise accepts no approval by stopping the cycle with a closed reason.
- The config file that names the source stays a local file, and the cached copy is a local file the same user can edit. The stale limit only bounds how old an untampered cached copy may be; it does not stop a same-user edit of the cache, because the fetch time is stored in that file. Hardening this is not part of this plan.
- Out of scope: the shared owner GitHub login (issues 722 and 928) and the Free-plan limit for private repositories (issue 839).
- Exactly one added GitHub read per cycle, counted as a shared call (`CallBudget.spend_shared`), so the budget work of issues 817 and 815 can account for it.
- Python work uses UV only: `uv run pytest tests/issue_watch -v`, `uv run pytest tests/issue_pipeline tests/org_rulesets -v`, and `make lint`. Code stays inside the import rules pinned by `tests/issue_watch/test_module_boundaries.py`.
- Live GitHub writes and host changes (creating a scratch repository, running the ruleset PUT or POST commands (N1), editing the host config files, filing the Coder issue) are not done by the implementing session without the owner's explicit go; the tasks produce the commands and drafts. Nothing in this plan pushes to, or talks to, the upstream SuperClaude repository.
Start sha: ca894d9231e40a06b115c5f83dd737e292d3e23b
Diff against the start snapshot: the full diff (git diff against the start snapshot, then new files in full, then the Codegraph context block) is in the file /home/coder/workspaces/worktrees/IronClaude/issue-900/.dev/tasks/to-do/TASK-WF-issueSummary-20261203-232113/artifacts/review-input/T3-diff-1-1.md; read all of it
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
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
