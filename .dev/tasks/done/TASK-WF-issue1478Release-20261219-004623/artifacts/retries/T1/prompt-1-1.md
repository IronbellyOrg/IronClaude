771e0f004c4a88327f0ffbf7ef147c4e99657532
Review one task for spec compliance.

Task brief: T1 "Create the test workspace from the staging test template". Body: Read `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` and `src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md` without changing them. Run `coder templates list` (the template `VSCode-AIDev02-Staging` exists) and read its active version. If the active version does not carry the staging head commit, print `DECISION NEEDED:` asking the coordinator to have a person with template admin rights make the right version active, and wait. Then create one new workspace from that template with `coder create` under Clay's account, with a name that is not `Master` or `orca-handson`, and wait until `coder list` shows it Started and healthy. Write the commands and their output, with no secret, to `./artifacts/t1-workspace.md`. AC ids: T1.AC1 = "`coder list` shows the new workspace from `VSCode-AIDev02-Staging`, Started, healthy, and `clay/Master` and `clay/orca-handson` are unchanged." T1.AC2 = "`./artifacts/t1-workspace.md` names the workspace, the template version it runs, and shows that a template admin step was either not needed or was requested through the coordinator and answered."
Global constraints: Only `docs/designs/sc-release-testing.md`, section 8, changes in the repository. No skill, command, script, template, workflow or test file changes, and nothing changes in the Coder repository. Work only on the new test workspace with Clay's Coder account. Never delete or change another workspace (`clay/Master`, `clay/orca-handson`). Making a template version active needs a person with template admin rights: print one line starting `DECISION NEEDED:` and wait; do not work around it. No pairing code, token or credential appears in the design document, evidence files, issue or pull request. No new script, test, framework or rules file. Plain English, no em dashes, no en dashes in changed text.
Start sha: 771e0f004c4a88327f0ffbf7ef147c4e99657532
Diff against the start snapshot: The only product change is one new untracked file, `.dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t1-workspace.md` (its path from the repository root; `./artifacts/` in the brief means the folder `.dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/`). `git diff` against the start tree shows no change to tracked files. Read that file in full; its contents are the diff. The task also acted on the live Coder deployment (`coder create`); you may check the live state with read-only commands such as `coder list`, `coder templates versions list VSCode-AIDev02-Staging` and `git ls-remote origin refs/heads/staging`. Codegraph context: index_state: stale; checked_at: 2026-12-19T00:46Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1478; call codegraph only when index_state: fresh, never to widen scope; Q2b ran on the Grep/Read floor and found no dependents (no code symbol changed).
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
