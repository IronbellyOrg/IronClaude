c537902252be538aff9106f907cfb476b560dbc5
Review one task for spec compliance.

Task brief: Task 12 "Add the command group with the prepare, scan, check and fallback verbs" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 12:`; read its body and "Acceptance criteria:" in full; they fix the verbs, the output paths, the run folder and run id, the exit codes and reasons, the seam helper and the redaction of printed text). Its acceptance-criteria bullets are, in order, T12.AC1 (`uv run pytest tests/review/test_review_handoff_cmd.py -v` passes using `click.testing.CliRunner`: `prepare` on a synthetic log writes the files above and prints a JSON object with `schema: handoff-prepare/1`; unreadable, empty and no-conversation logs exit 2 with the matching reason and write no run folder; an unwritable output folder exits 2; `scan` and `check` print counts and failures with no matched text), T12.AC2 (the run folder and its files have the modes of Task 2), T12.AC3 (a test asserts that `prepare` is the only verb that reads log content, that the only code that opens the log file is in `intake.py`, and that no other module under `handoff/` or `handoff_cmd.py` opens it), and a fourth bullet about the start state (read it in the plan: it ends with `none, reads no runtime id at start: src/superclaude/cli/review/__init__.py:19`; call it T12.AC4). The design text (section 5.3, the section "Departures from the design text", section 6.6 failure reasons and codes, section 6.1 run.json keys, and the run folder layout near source.md line 125) is in /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md. Known and intended: the group is not registered in src/superclaude/cli/review/__init__.py until Task 14; Task 16 adds the roles, route-proof, brief and reuse parts of `prepare`, so run.json keys policy_sha256, tiers_sha256, template_sha256, roles_sha256, briefs and chunk content_key stay empty for now; the accept verb is Task 13. The implementer did not write `chunks/<id>.txt` and page files (design layout near source.md line 126); judge whether the Task 12 text requires them, and if the text does not, record it as a note, not a blocker.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28 (read them in the plan file above).
Start sha: c537902252be538aff9106f907cfb476b560dbc5
Diff against the start snapshot: the product diff since the start snapshot (new files in full) is in /tmp/review-issue1402/T12-diff.patch; read it, and read the live files it names (src/superclaude/cli/review/handoff_cmd.py, tests/review/test_review_handoff_cmd.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1402, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope; handoff_cmd.py is a new module that imports the handoff package modules of earlier tasks (read-only) and is not yet imported by anything else.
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
