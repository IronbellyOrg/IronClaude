start=15a9483155f9a661265c04d9abc6ac049e968ea9
Review one task for spec compliance.

Task brief: ## Task 2: Activate the pipeline from its command

Depends on: Task 1

Add src/superclaude/commands/release-pipeline.md following the activation pattern in src/superclaude/commands/release.md for the corrected personal release path of issue 1472.

Acceptance criteria:
- Start state: none, reads no runtime id at start: ./source.md:1
- Only an explicit no-argument personal invocation activates sc:release-pipeline-protocol through Skill. Arguments and worker use stop before action. Explain writes, waits, restart and the final human pin merge without duplicating stage instructions.
AC ids in order: T2.AC1, T2.AC2
Global constraints: ## Constraints
- Issue 1472 and its correction of 19 Dec govern. Use plain English without long dashes. Keep Tier 0 inherited. No real release, pin dispatch or merge during development. Only the requested fork pull request after implementation, with reuse and separate code and test line counts.
- Follow the size and shape of release, closeout, workflow and implement, not iteration planning or ClickUp. No new script, state file, design rules, stage edits, copied checks, new tests, template activation stop or fast path. Leave live behavior to rehearsal #1476. Keep all four standalone commands including post-release.
Start sha: 15a9483155f9a661265c04d9abc6ac049e968ea9
Diff against the start snapshot: diff --git a/src/superclaude/commands/release-pipeline.md b/src/superclaude/commands/release-pipeline.md
new file mode 100644
index 000000000..378d6392c
--- /dev/null
+++ b/src/superclaude/commands/release-pipeline.md
@@ -0,0 +1,26 @@
+---
+name: release-pipeline
+description: "Start or resume a release through the merge of the Coder pin pull request"
+category: workflow
+complexity: standard
+mcp-servers: []
+---
+
+# /sc:release-pipeline
+
+## Usage
+
+`/sc:release-pipeline` takes no arguments. Run it once in your own IronClaude session. After an interruption, the same command finds unfinished work from git and GitHub.
+
+It prepares a temporary checkout and runs prep, testing and release. These stages can commit, push, open and merge pull requests, file and close issues, build the test template, tag and publish. The pipeline starts the Coder pin workflow if needed. It waits in the background for the prep merge and for a person to approve held Coder checks and merge the pin request. It never approves or merges that request itself.
+
+## Stop before activation
+
+Reject any argument, worker invocation or request other than a person's explicit invocation. State the reason and do nothing else.
+
+## Activation
+
+**MANDATORY**: Before executing any protocol steps, invoke:
+> Skill sc:release-pipeline-protocol
+
+Do not run the stages from this command file. Use `~/.claude/skills/sc-release-pipeline-protocol/SKILL.md` first, then `.claude/skills/sc-release-pipeline-protocol/SKILL.md` in a development checkout. Return the pipeline result, including any work left for a person.
Codegraph context
codegraph: index_state=fresh access=mcp checked_at=2026-12-20T03:29:14Z
worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1472 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1472
call codegraph only when index_state: fresh, never to widen scope
Grep/Read floor for Markdown. Dependents: release catalogue, command and guide parity checks.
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
