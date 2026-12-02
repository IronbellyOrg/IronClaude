d015f8c31fc46656a16b4f81814fbf9529dace11
Review one task for spec compliance.

Task brief: ## Task 4: State the second-approver gate as dropped by owner decision

Depends on: Task 3

In `docs/designs/issue-watcher-live-test.md` add the section "Second-approver gate: dropped by owner decision". State that on 2026-12-01 the owner decided to drop the gate (no block, no flag, no refusal code), so nothing here refuses or flags a second approver. Give the evidence, each re-checked at write time: merged pull request 1027 (`gh pr view 1027 --repo IronbellyOrg/IronClaude --json mergedAt,body`) whose body says "The second-approver rule is dropped as a gate (owner decision 2026-12-01): no block, no flag", its merge commit on `origin/integration`, the R19 row of `docs/designs/issue-watcher-setup.md` section 15.1 (proposed, awaits the owner's acceptance), and the FU-6 row of section 15.3 ("After #722 gives agents their own login"). Say that the owner's own words are in chat, so the record cites the pull request and not a file the owner wrote, and that R19 stays proposed and is not marked accepted here. Do not build, and do not describe as built, any code that refuses a second approver.

Acceptance criteria:
- The section names the date 2026-12-01, pull request 1027 and the quoted body sentence exactly as `gh pr view` returns it.
- The R19 and FU-6 quotes match the text now in `docs/designs/issue-watcher-setup.md` (checked with grep).
- The section says R19 is proposed and awaits acceptance.
- Against the start commit in `./artifacts/start-commit.txt`, `git diff --stat <that commit> -- src tests` prints nothing and `git status --porcelain -- src tests` prints nothing, so no file there changed or was added.

AC ids (source order, one per acceptance bullet):
T4.AC1: The section names the date 2026-12-01, pull request 1027 and the quoted body sentence exactly as `gh pr view` returns it.
T4.AC2: The R19 and FU-6 quotes match the text now in `docs/designs/issue-watcher-setup.md` (checked with grep).
T4.AC3: The section says R19 is proposed and awaits acceptance.
T4.AC4: Against the start commit in `./artifacts/start-commit.txt`, `git diff --stat <that commit> -- src tests` prints nothing and `git status --porcelain -- src tests` prints nothing, so no file there changed or was added.
Global constraints: ## Constraints

- Documentation only. No file under `src/` or `tests/` changes, and no refusal, flag or check for a second approver is built.
- No commit, no push. Do not stage `.dev/issues/`. Staging `.dev/tasks` follows the repo rule.
- The only file this plan creates or edits in the repo is `docs/designs/issue-watcher-live-test.md` (plus the package's own `./artifacts/` files). Gate text in `docs/designs/issue-watcher-setup.md` (sections 8.5, 8.6, 14.1, 14.2, 15) is not edited.
- The verdict rule is copied from `docs/designs/issue-watcher-setup.md` section 14.1.2 and is not weakened. A verdict is never taken from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. The token `--allow-dangerously-skip-permissions` is not bypass. A row for one session kind never covers another kind.
- Read process arguments only through the filtered commands of Task 1, which print counts and non-secret fields and nothing else. Never print or store a raw process argv, a process environment, a token value, or the content of a `--settings` argument. The elided quote `--settings {...}` taken from `docs/designs/issue-pipeline-fu1.md` is allowed; real `--settings` JSON content is not.
- Process facts are time-bound. The executor reads them at write time and writes what it sees with the UTC time. The figures in `./source.md` section 3 are planning-time readings that already moved (25 processes at 21:14 UTC and 32 at 21:27 UTC on 2026-12-01) and are used only if the executor cannot read.
- The final report of the run that executes this plan, not the file, carries the six-item list of issue text that conflicts with the owner's decision and the request that the coordinator ask the owner to amend it (`./source.md` section 7, with item 3 as corrected in Revision 1).
- Plain English, no em dashes. Mark every row that was not observed `unobserved` and say what was tried and what would observe it.
Start sha: d015f8c31fc46656a16b4f81814fbf9529dace11
Diff against the start snapshot: --- a/docs/designs/issue-watcher-live-test.md
+++ b/docs/designs/issue-watcher-live-test.md
@@ -83,3 +83,15 @@
 - The claim launcher in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (lines 2012 to 2016; the `argv = ["orca", "agent", "launch", "--agent", "claude", "--worktree"]` block starts at line 2013) builds `orca agent launch --agent claude --worktree path:<wt> --surface terminal --prompt "[sc-launch:v1:<nonce>] Read .dev/issues/<N>/launch-prompt.md and follow it." --json`. It has no permission flag.
 
 Because neither launch adds a permission flag, the mode of a poll launch comes from Orca's Claude command, its environment, `CC_CLAUDE_FLAGS` and Claude Code settings, as section 14.2 of the runbook says.
+
+## Second-approver gate: dropped by owner decision
+
+On 2026-12-01 the owner decided to drop the second-approver gate: no block, no flag and no refusal code for a second approver. So nothing in this record, and nothing built with it, refuses or flags a second approver, and no such code is described here as built.
+
+The evidence, each item re-checked on 2026-12-02 at about 06:11 UTC:
+
+- Pull request 1027 on `IronbellyOrg/IronClaude`, merged 2026-12-01T21:11:31Z as merge commit `51fc6270156bf7cb090c991ecc562a51bb6bcb80`, which is on `origin/integration`. Its body says: "The second-approver rule is dropped as a gate (owner decision 2026-12-01): no block, no flag."
+- Row R19 of section 15.1 of `docs/designs/issue-watcher-setup.md` (line 679): "An approval is trusted by login only: while the owner and the AI helpers share one login (#722) the watcher cannot tell a person's approval from an agent's, whatever the number of approvers (#753)". R19 is proposed and awaits the owner's acceptance. This record does not mark it accepted.
+- Row FU-6 of section 15.3 of the same file (line 706): "Per-actor permission checks in the launched session", due "After #722 gives agents their own login".
+
+The owner's own words are in chat, so this record cites the pull request and not a file the owner wrote.
diff --git a/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t4-checks.log b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t4-checks.log
new file mode 100644
index 000000000..f4ff1fa57
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-w10BSource-20261202-053413/artifacts/t4-checks.log
@@ -0,0 +1,18 @@
+## T4 acceptance checks 2026-12-02T06:12:01Z
+# AC1 date, PR, quoted sentence
+date 2026-12-01 in section: 2
+pull request 1027 in section: 1
+sentence in record: 1
+sentence in gh pr view 1027 body: 1
+# AC2 R19 and FU-6 quotes match the runbook
+R19 quote in record: 1
+R19 quote in runbook: 1
+FU-6 text in record: 1
+FU-6 row in runbook: 1
+# AC3 R19 proposed
+1
+# AC4 scope against the start commit
+git diff --stat 51fc6270156bf7cb090c991ecc562a51bb6bcb80 -- src tests:
+git status --porcelain -- src tests:
+# token and secret checks
+(end)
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
