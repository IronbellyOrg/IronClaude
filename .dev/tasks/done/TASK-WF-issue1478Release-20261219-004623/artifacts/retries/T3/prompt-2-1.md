e682ba64a2bc9fb1560bf7dae23aa68164de208e
Review one task for spec compliance.

Task brief: T3 "Read the installed commit on the workspace and compare it with the staging head". Body: Find how the installed IronClaude commit is read on the workspace (for example the installed package or `superclaude --version` or a file the template build writes; read the template's own files on the workspace to find it; do not use a build's version name or this machine's installed version). Read the staging head commit with `gh api repos/IronbellyOrg/IronClaude/commits/staging --jq .sha` (the repository's staging branch; confirm its name in `src/superclaude/skills/sc-release-testing-protocol/SKILL.md` shared parameters). Write both values and the method to `./artifacts/t3-commit.md`. AC ids: T3.AC1 = "The commit read on the workspace equals the staging head, or the difference is written down with the template version it came from and a `DECISION NEEDED:` line is printed." T3.AC2 = "`./artifacts/t3-commit.md` names the exact command used on the workspace to read the commit."
Global constraints: Only `docs/designs/sc-release-testing.md`, section 8, changes in the repository. No skill, command, script, template, workflow or test file changes, and nothing changes in the Coder repository. Work only on the new test workspace with Clay's Coder account. Never delete or change another workspace (`clay/Master`, `clay/orca-handson`). Making a template version active needs a person with template admin rights: print one line starting `DECISION NEEDED:` and wait; do not work around it. No pairing code, token or credential appears in the design document, evidence files, issue or pull request. No new script, test, framework or rules file. Plain English, no em dashes, no en dashes in changed text.
Start sha: e682ba64a2bc9fb1560bf7dae23aa68164de208e
Diff against the start snapshot: The only repository change is the new untracked file `/home/coder/workspaces/worktrees/IronClaude/issue-1478/.dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t3-commit.md` (`./artifacts/` in the brief means the folder `.dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/` under the repository root /home/coder/workspaces/worktrees/IronClaude/issue-1478). Read it in full; its contents are the diff. The task read live state on the Coder workspace `rt-staging-1478` and on GitHub. You may check live state with READ-ONLY commands only, for example `gh api repos/IronbellyOrg/IronClaude/commits/staging --jq .sha`, `coder ssh rt-staging-1478 -- '<read-only command>'` and `git show <sha>:<path> | sha256sum`. Do not print or quote any token or credential if you meet one. Codegraph context: index_state: stale; checked_at: 2026-12-19T00:46Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1478; call codegraph only when index_state: fresh, never to widen scope; Q2b ran on the Grep/Read floor and found no dependents (no code symbol changed).
Delta diff from the previous reviewed tree (empty on the first review): @@ -15,7 +15,7 @@ $ gh api repos/IronbellyOrg/IronClaude/commits/staging --jq .sha
 
 ## Installed commit, read on the workspace
 
-The image build writes the pinned commit in three places. Each is read with a plain `coder ssh` command and none needs a login shell except the second:
+The image build writes the pinned commit in three places. Each is read with a plain `coder ssh` command (the second one runs `bash -lc` only to be sure the variable comes from a login shell; a plain command prints the same value):
 
 ```text
 $ coder ssh rt-staging-1478 -- "sed -n 's/^git_sha=//p' /etc/aidev02/ironclaude-provenance"
@@ -26,7 +26,7 @@ $ coder ssh rt-staging-1478 -- 'tail -1 ~/.aidev/installed/ironclaude.configured
 35c13f457b947d1e3dd6d6b90abe7381bcc41261
 ```
 
-`/etc/aidev02/ironclaude-provenance` is the source: it holds `git_sha=` and `install_url=git+https://github.com/IronbellyOrg/IronClaude.git@<sha>`. A plain (not login) `coder ssh` command does not see `IRONCLAUDE_GIT_SHA`; a login shell does.
+`/etc/aidev02/ironclaude-provenance` is the source: it holds `git_sha=` and `install_url=git+https://github.com/IronbellyOrg/IronClaude.git@<sha>`.
 
 All three values equal the staging head: the check printed `ALL EQUAL`.
 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T3.AC2 at=.dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t3-commit.md:29 anchor=live: a plain non-login coder ssh command prints the full commit for $IRONCLAUDE_GIT_SHA chk=n,y,n,n family=incidental-claim fix=delete line 29 sentence and the clause on line 18 first=A1 origin=new: A plain coder ssh command does see IRONCLAUDE_GIT_SHA, so the login-shell remark is false.
Saved-probe re-check hit locations (may be empty): the saved probe grep for login now hits:
18:The image build writes the pinned commit in three places. Each is read with a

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
