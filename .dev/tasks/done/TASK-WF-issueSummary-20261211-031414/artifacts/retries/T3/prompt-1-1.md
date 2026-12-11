444d995f5180bcc3573404d9be3435b3f918608a
Review one task for spec compliance.

Task brief: Task 3: Narrow the header comment of settle.sh. Edit `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. Change only the comment lines 20 to 27 (the sentence "with "differs" every step prints ... Next, every step reads the pull request and, when it has not merged (empty mergedAt), prints "escalated why=not_merged" and writes nothing."). Keep the `--match differs` statement. Say that after it the steps that read the pull request print `escalated why=not_merged` and write nothing to GitHub or Orca for an unmerged pull request, and add the two short exceptions: `evidence` makes its evidence folder and reads the issue before the pull request, and `task` without `--dispatch` and without `--issue-done` prints `escalated why=not_reached` before it reads the pull request. Do not touch any non-comment line; the file must stay executable.
Acceptance criteria:
T3.AC1: `git diff` of settle.sh shows only changed comment lines inside the header; `bash -n src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` exits 0.
T3.AC2: The header no longer says "Next, every step reads the pull request" without the exceptions.
T3.AC3: The line `tpj=$(gh pr view "$PR" --repo "$GH_REPO" --json mergedAt` (pinned by tests/skills/test_worker_contract.py) and every other code line are byte-identical to before; the file mode stays executable.
Global constraints: Documentation and test wording only. Do not move, add or remove any code line of settle.sh; only its header comment (lines 1 to 39) may change. Execution order, status tokens, output lines and exit codes stay as they are. Leave the entry step untouched: its code in settle.sh, its tests, the design section 5.3 and the `entry_command_failed` and `surface_absent` sentences belong to issue 1088. Author every change under `src/`, `docs/` and `tests/`, then copy the three changed skill files to `plugins/superclaude/skills/sc-closeout-protocol/`; the project `.claude/` folder is generated and never edited by hand. Keep the escalation table format exact: `settle.sh check` reads rows shaped `| <item> | `<why>` | <sentence> |`, expects 18 tokens in refs/settle.md, and no sentence row may hold an em dash or an en dash. Preserve the later closeout changes (multi-commit and reopen handling, the credential-shaped-text refusal and the criteria-source rules). Plain English, no em or en dashes, no secret printed or written, in every text this plan adds.
Start sha: 444d995f5180bcc3573404d9be3435b3f918608a
Diff against the start snapshot: Only file changed: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh (9 insertions, 6 deletions, all comment lines of the header, between the usage block and the "# Output  :" line). Changed lines:
BEFORE (6 lines):
#           "escalated why=merge_differs" and writes nothing. Next, every step reads the
#           pull request and, when it has not merged (empty mergedAt), prints
#           "escalated why=not_merged" and writes nothing. --dir D is required with
#           --verdict and is the dir= value of the EVIDENCE line. The repository is the
#           origin remote of the current directory and nothing else; every gh call
#           names it with --repo.
AFTER (9 lines):
#           "escalated why=merge_differs" and writes nothing. After that, every step that
#           reads the pull request prints "escalated why=not_merged" and writes nothing to
#           GitHub or Orca when it has not merged (empty mergedAt). The order inside a
#           step has exceptions: evidence makes its evidence folder and reads the issue
#           before the pull request, and task without --dispatch and without --issue-done
#           prints "escalated why=not_reached" before it reads the pull request.
#           --dir D is required with --verdict and is the dir= value of the EVIDENCE
#           line. The repository is the origin remote of the current directory and
#           nothing else; every gh call names it with --repo.
Checks run after the change: `bash -n` on the file exits 0 (ok); the file is still executable (git mode 100755); a filter of the diff for changed lines that do not start with `#` printed none; tests/skills/test_worker_contract.py closeout and settle tests 82 passed and tests/skills/test_closeout_protocol.py not_merged and check tests 48 passed (log ./artifacts/t3-test.log in the package).

Codegraph context: index_state=fresh checked_at=2026-12-11T03:18:38Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1053 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1053. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (a shell script is not indexed): dependents of the header comment outside the touched set are tests/skills/test_worker_contract.py (pins code lines of settle.sh by exact text, for example the `tpj=` line) and tests/skills/test_closeout_protocol.py (runs the script); the plugin copy plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh is copied by Task 8.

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
