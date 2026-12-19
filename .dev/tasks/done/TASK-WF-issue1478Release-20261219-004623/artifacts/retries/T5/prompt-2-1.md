a6e1da0487d54ef890d9329f4e9f2b0cc9107278
Review one task for spec compliance.

Task brief: T5 "Run the G06 live entries and their checks". Body: On the workspace, run the setup of `docs/testing/release/G06-pr-git-closeout.md` lines 164 to 171, open a live session by the Task 4 method and send each entry of the Tier C part (`/sc:pr-submit --monitor 0 --max-rounds 7`, `/sc:git`, `/sc:git push`, then the remaining entries of that Tier C part, ending before the real pull request step marked PERSON). After each entry read the screen back and run the step's check `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"` on the workspace. Write each typed line, the screen read back and the check's exit code to `./artifacts/t5-g06.md`. AC ids: T5.AC1 = "Every entry of the G06 Tier C part before the PERSON step is typed by command only and its screen is read back, each in the folder and environment of Task 4." T5.AC2 = "Every `git status` check prints nothing and ends `status exit=0` in `./artifacts/t5-g06.md`, and no pull request, push or `gh` write happened." T5.AC3 = "`./artifacts/t5-g06.md` holds no token or pairing code." Operator instruction recorded during this task (a coordinator message, 19 Dec): the session must be a live interactive Claude Code, not a headless run (`claude -p` or stream-json), and must start through `ccsession-orca`; evidence such as the process command line on the workspace is to be shown, and if the chat surface is headless the terminal surface is used instead.
Global constraints: Only `docs/designs/sc-release-testing.md`, section 8, changes in the repository. No skill, command, script, template, workflow or test file changes, and nothing changes in the Coder repository. Work only on the new test workspace with Clay's Coder account. Never delete or change another workspace (`clay/Master`, `clay/orca-handson`). Making a template version active needs a person with template admin rights: print one line starting `DECISION NEEDED:` and wait; do not work around it. No pairing code, token or credential appears in the design document, evidence files, issue or pull request. No new script, test, framework or rules file. Plain English, no em dashes, no en dashes in changed text.
Start sha: a6e1da0487d54ef890d9329f4e9f2b0cc9107278
Diff against the start snapshot: Two repository changes, both under `/home/coder/workspaces/worktrees/IronClaude/issue-1478/.dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/`: the new untracked file `t5-g06.md` (`./artifacts/` in the brief means that folder), and an appended section "Correction after the coordinator's note (19 Dec): the chat surface is not used" at the end of the already-reviewed `t4-session-method.md` (that task is closed; judge only that appended section, as context for the operator instruction). Read `t5-g06.md` in full; its contents are the diff. The task ran eight live Claude sessions on the Coder workspace `rt-staging-1478` in the folder `/tmp/rt-g06c.9Try9rSU` through its paired Orca. You may check live state with READ-ONLY commands only, for example `coder ssh rt-staging-1478 -- '<read-only command>'`; Claude's transcripts of those sessions are on the workspace under `~/.claude/projects/-tmp-rt-g06c-9Try9rSU/` (newest files are the terminal-surface sessions; one older transcript is a chat-surface session with entrypoint `orca`); do not start sessions, send messages, or change anything. Do not print or quote any token or credential if you meet one. Codegraph context: index_state: stale; checked_at: 2026-12-19T00:46Z; worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1478; call codegraph only when index_state: fresh, never to widen scope; Q2b ran on the Grep/Read floor and found no dependents (no code symbol changed).
Delta diff from the previous reviewed tree (empty on the first review): @@ -35,7 +35,18 @@ The folder was registered with `orca repo add --path $S --kind folder --environm
 
 ## The eight entries
 
-After each entry the step's check ran on the workspace: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`. Each printed nothing but `status exit=0`.
+After each entry the step's check ran on the workspace: `git -C "$S" status --porcelain --untracked-files=all; echo "status exit=$?"`. The saved output of the eight runs, in order, is below: each check printed no path and ended `status exit=0`.
+
+```text
+entry 1  /sc:pr-submit --monitor 0 --max-rounds 7   check output: (nothing)   status exit=0
+entry 2  /sc:git                                    check output: (nothing)   status exit=0
+entry 3  /sc:git push                               check output: (nothing)   status exit=0
+entry 4  /sc:worktrees                              check output: (nothing)   status exit=0
+entry 5  /sc:closeout                               check output: (nothing)   status exit=0
+entry 6  /sc:release-prep                           check output: (nothing)   status exit=0
+entry 7  /sc:release                                check output: (nothing)   status exit=0
+entry 8  /sc:post-release                           check output: (nothing)   status exit=0
+```
 
 | # | Line typed | `terminal wait` | What the screen showed | Step result |
 |---|---|---|---|---|
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T5.AC2 at=.dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t5-g06.md:38-49 anchor="Every `git status` check prints nothing and ends `status exit=0` in `./artifacts/t5-g06.md`" chk=y,n,n,n family=evidence-row first=A1 origin=new: the file has one blanket sentence for the eight check results and no per-entry check column
Saved-probe re-check hit locations (may be empty): the saved probe grep for 'status exit' now hits .dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t5-g06.md lines: 31 38 41 42 43 44 45 46 47 48 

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
