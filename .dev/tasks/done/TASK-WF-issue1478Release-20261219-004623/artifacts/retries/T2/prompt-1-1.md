0c7a99b52922973331c3a33111da818beb71069d
Review one task for spec compliance.

Task brief: T2 "Point the workspace's Orca at `ccsession-orca` and pair it with this machine's Orca". Body: On the new workspace (with `coder ssh <workspace>`), set its Orca's Claude command to `ccsession-orca` (check with `command -v ccsession-orca` that the workspace has it). Get a pairing code from the workspace's Orca, save it here with `orca environment add`, and confirm with `orca environment list` and `orca environment show`. Write the commands, with the pairing code replaced by `<code>`, to `./artifacts/t2-pairing.md`. AC ids: T2.AC1 = "`orca environment list` on this machine shows the workspace's Orca as a saved server, and `orca environment status` or `orca worktree list --environment <name>` answers from it." T2.AC2 = "`./artifacts/t2-pairing.md` holds no pairing code, token or credential." T2.AC3 = "A short Claude session started on the workspace through `orca agent launch --agent claude --prompt` reaches the gateway through `ccsession-orca` with no Claude login screen (screen read back with `orca terminal read --screen --environment <name>`)."
Global constraints: Only `docs/designs/sc-release-testing.md`, section 8, changes in the repository. No skill, command, script, template, workflow or test file changes, and nothing changes in the Coder repository. Work only on the new test workspace with Clay's Coder account. Never delete or change another workspace (`clay/Master`, `clay/orca-handson`). Making a template version active needs a person with template admin rights: print one line starting `DECISION NEEDED:` and wait; do not work around it. No pairing code, token or credential appears in the design document, evidence files, issue or pull request. No new script, test, framework or rules file. Plain English, no em dashes, no en dashes in changed text.
Start sha: 0c7a99b52922973331c3a33111da818beb71069d
Diff against the start snapshot: The only repository change is the new untracked file `/home/coder/workspaces/worktrees/IronClaude/issue-1478/.dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t2-pairing.md` (`./artifacts/` in the brief means the folder `.dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/` under the repository root /home/coder/workspaces/worktrees/IronClaude/issue-1478). Read it in full; its contents are the diff. The task acted on live state: this machine's Orca (a saved server entry) and the Coder workspace `rt-staging-1478` (a Claude first-run config seeded in ~/.claude.json, a folder /tmp/rt-t2, a short session). You may check live state with READ-ONLY commands only, for example `orca environment list`, `orca worktree list --environment rt-staging-1478` (works while a `coder port-forward rt-staging-1478 --tcp 16768:6768` runs on this machine) and `coder ssh rt-staging-1478 -- '<read-only command>'`. Do not print, copy or quote any pairing offer, token or credential if you meet one; never run `orca pair` or `orca environment add/rm`. Codegraph context: index_state: stale; checked_at: 2026-12-19T00:46Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1478; call codegraph only when index_state: fresh, never to widen scope; Q2b ran on the Grep/Read floor and found no dependents (no code symbol changed).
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
