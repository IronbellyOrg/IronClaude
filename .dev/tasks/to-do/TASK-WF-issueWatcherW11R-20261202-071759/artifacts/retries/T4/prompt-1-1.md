a83f03dc2f6d584be686991bd24308f54926120a
Review one task for spec compliance.

Task brief: Task 4 of /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/TASK-WF-issueWatcherW11R-20261202-071759.md (section "## Task 4: Add the two entry fields, the pending-save binding and the schema 3 migration"; read the whole section: its body is one long paragraph that names the fields, the validation, `PendingContext`, `SCHEMA_VERSION` 3, `_migrate_2_to_3` with its stamp rule and damaged-store pass-through, the `_launch` change in cycle.py, and the list of existing tests to update). AC ids: T4.AC1 = "A schema 2 store loads, is migrated to 3 with the stamp rule above, and is saved by a real cycle; a dry run does not save it (`cycle.py:781-782`)."; T4.AC2 = "After a first launch in a test, the entry's `launch_prompt` equals the prompt sent to the fake launcher."; T4.AC3 = "A damaged store (`{\"schema_version\": 2}` with no `entries`, and an entry with no `state`) still ends as `store_invalid` (exit 6), and the existing cases at `tests/issue_watch/test_cycle.py:1690` and `tests/issue_watch/test_no_text.py:692` keep their result; a new test covers the two inputs."; T4.AC4 = "Existing `PendingContext(...)` callers (`tests/issue_watch/test_cycle.py:2477` and `:2034`, `tests/issue_watch/test_dispatch.py:230`, `tests/issue_watch/test_record.py:961`) still construct without change."; T4.AC5 = "`uv run pytest tests/issue_watch -q` passes." (`./artifacts/` is the package folder /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/.)
Global constraints: the plan's `## Constraints` section (plan lines 17-26 of the file named above; read it).
Start sha: a83f03dc2f6d584be686991bd24308f54926120a
Diff against the start snapshot: the patch file /home/coder/workspaces/worktrees/IronClaude/issue-819/.dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-071759/artifacts/review-input/T4-diff.patch (diff of src and tests against the start tree: record.py, cycle.py, test_record.py, test_cycle.py and test_security_invariants.py). Read it. Codegraph context: index_state=fresh checked_at=2026-12-02T07:21:05Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-819 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-819; call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: the store loaders that pass through `migrate` (cycle.py `_load` and `_read_store_doc`, cli.py, dispatch.py, first_run.py, issue_pipeline/cli.py) gain the new step and need no edit; `Entry(` and `PendingContext(` constructors elsewhere keep working because the new fields have defaults.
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
