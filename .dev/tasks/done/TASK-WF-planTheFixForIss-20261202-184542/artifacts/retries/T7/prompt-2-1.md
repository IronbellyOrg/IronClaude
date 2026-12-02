6d09a46d5f8e2e49bbd08a92ecc780bd6f9474ad
Review one task for spec compliance.

Task brief: ## Task 7: Record what the Coder launch prompt must say

Depends on: Task 3

Write `./artifacts/coder-launch-prompt-requirements.md`. It records, for the owner or the Coder coordinator, the paragraph the Coder template (the single `PROMPT_TEMPLATE` rendered by `/usr/local/bin/coordinator-ensure`, Coder issue 516) must add so the standing coordinator prompt states the same scope as WC-19: project name and Run id slots filled by the script, the inbox filter (keep only `run_id` equal to the bound Run), the terminal, worktree and prompt-wait filter (worktree folder of the project), filtering before any screen, transcript or worker read and before any relay of a session's content (a foreign worker's question is never relayed as the coordinator's own project's), and the WC-18 read-only peer question as the only exception. Give the paragraph as paste-ready text, then state plainly that the Coder change is separate, is not made in this repository, that the installed script was read as evidence only, and that Coder issue 516's current status and the template's source were not checked. The coordinator, not the worker, posts or files it.

Acceptance criteria:
- `./artifacts/coder-launch-prompt-requirements.md` holds the paste-ready paragraph, and every clause in it matches a clause of WC-19 in `src/superclaude/core/WORKER-CONTRACT.md` (same filters, same exception, same order: filter first, then read).
- The file states that `/usr/local/bin/coordinator-ensure` was not edited and that no file outside this repository was changed.
- The file lists the open points a Coder owner must settle (where the template source lives, how the Run id and project folder reach the prompt) as questions, not as decisions.

AC ids, in the order of the Acceptance criteria bullets: T7.AC1, T7.AC2, T7.AC3
Global constraints: ## Constraints

- Wording and tests only. The sweep CLI (`src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/commands.py`) and `tests/sweep/test_readonly.py` stay unchanged. The accuracy check showed that the sweep CLI is not limited to the checkout it is given (it reads every worktree that the host-wide `worktree ps` lists), so no sentence written by this plan calls the sweep checkout-scoped. Project isolation inside the CLI is a follow-up the owner decides; if the owner includes it, effort and subsystem scope are reassessed first.
- PR 1087 (command frontmatter fix) is unrelated and is cited nowhere.
- The Coder launch prompt (`/usr/local/bin/coordinator-ensure`, Coder issue 516) is outside this repository: it is read as evidence and never edited, and this plan makes no Coder change.
- Edit `src/superclaude/` first, then run `make sync-dev`; never stage anything under `.claude/`. Do not pass Orca link flags (`--issue`, `--pr`) to any command.
- Use installed paths (`~/.claude/WORKER-CONTRACT.md`) inside primitives, never `src/superclaude/...`. The contract was read from `origin/integration`; the checkout has no diff against it (both at 94e9ca1a98d20e246655e4d9730222e899ec665b).
- The new rule text uses MUST and never the word "may", as WC-18 does.
Start sha: 6d09a46d5f8e2e49bbd08a92ecc780bd6f9474ad
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md
new file mode 100644
index 000000000..f8a01fa41
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md
@@ -0,0 +1,31 @@
+# What the Coder launch prompt must say (issue 1094, Task 7)
+
+For the owner or the Coder coordinator. The Coder change is a separate piece of work and is **not made in this repository**. The coordinator (not the worker that wrote this file) posts or files it.
+
+## Evidence read, nothing edited
+
+The standing coordinator prompt is the single `PROMPT_TEMPLATE` heredoc in `/usr/local/bin/coordinator-ensure` (header comment: issue 516). It names the project through one slot, `{repo}`, and says nothing about which listings to filter: it points the coordinator to `~/.claude/WORKER-CONTRACT.md` section 4 and tells it to keep watching, and that is all. The script's own discovery filters by repo and worktree, but that is the script, not an instruction to the coordinator it launches.
+
+`/usr/local/bin/coordinator-ensure` was **not edited**. No file outside this repository was changed by this work: no Coder-owned file and no installed file. The scratch files this run wrote under `/tmp` (helper scripts and review prompts) are not delivery files and are deleted when the run ends. Coder issue 516's current status and where the template's source lives were not checked.
+
+## Paste-ready paragraph for the template
+
+The paragraph states the same rule as WC-19 in `src/superclaude/core/WORKER-CONTRACT.md` (installed as `~/.claude/WORKER-CONTRACT.md`): the same filters, the same single exception, in the same order (filter first, then read). `{repo}` is the slot the script already fills; `{worktree_folder}` is a new slot, see the questions below.
+
+```text
+Project scope: you read only the sessions of {repo}. Orca's inbox, terminal, worktree and prompt-wait listings cover every project on this host, and so does the worktree discovery behind the /sc:sweep report, so filter each listing to {repo} before you read or relay anything.
+Messages: keep only inbox messages whose run_id equals the Run you are bound to (orca orchestration run-current), and run worker-list with --run <that Run>. Read, relay or act on no other message.
+Terminals, worktrees and prompt-wait rows (orca terminal list, orca worktree ps, orca worktree ps --agent-wait): keep only rows under {repo}'s own worktree folder, {worktree_folder}. The repo id is a second check only, because older worktrees still carry a stale project id. A row whose project cannot be established is foreign.
+Filter before any screen, transcript or worker read and before any relay of a session's content. Filter the rows of the /sc:sweep report the same way.
+A title match such as issue- never shows that a session belongs to {repo}.
+Ignore a foreign session: do not monitor it, relay for it, resume it or start it, and never relay a foreign worker's question as {repo}'s.
+The only exception is the read-only peer question of WC-18, which you send to another project's open coordinator and which reads none of that project's sessions.
+The full rule is WC-19 in ~/.claude/WORKER-CONTRACT.md.
+```
+
+## Questions for the Coder owner (not decisions)
+
+- Where does the template source live (the script is installed from somewhere), and who owns changing it? Coder issue 516 is the only pointer found.
+- How should the project's worktree folder reach the prompt? The script only substitutes `{repo}` today. Is the folder known to the script (it filters worktrees itself), or should the coordinator derive it from `orca worktree current --json` at start?
+- How should the bound Run id reach the coordinator? The paragraph tells it to read `run-current`, which needs the Run to be bound before the first listing; is that guaranteed at launch, or should the prompt say to bind first under the Run rule of the contract?
+- Should the sweep CLI also filter by project (a separate IronClaude decision; this work leaves it unchanged)? The paragraph tells the coordinator to ignore foreign rows in the report either way.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md
index c1a296343..f8a01fa41 100644
--- a/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md
+++ b/.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md
@@ -6,7 +6,7 @@ For the owner or the Coder coordinator. The Coder change is a separate piece of
 
 The standing coordinator prompt is the single `PROMPT_TEMPLATE` heredoc in `/usr/local/bin/coordinator-ensure` (header comment: issue 516). It names the project through one slot, `{repo}`, and says nothing about which listings to filter: it points the coordinator to `~/.claude/WORKER-CONTRACT.md` section 4 and tells it to keep watching, and that is all. The script's own discovery filters by repo and worktree, but that is the script, not an instruction to the coordinator it launches.
 
-`/usr/local/bin/coordinator-ensure` was **not edited**. No Coder-owned or installed file was changed. (Scratch files used by this run lived under `/tmp` and are not part of any delivery.) Coder issue 516's current status and where the template's source lives were not checked.
+`/usr/local/bin/coordinator-ensure` was **not edited**. No file outside this repository was changed by this work: no Coder-owned file and no installed file. The scratch files this run wrote under `/tmp` (helper scripts and review prompts) are not delivery files and are deleted when the run ends. Coder issue 516's current status and where the template's source lives were not checked.
 
 ## Paste-ready paragraph for the template
 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T7.AC2 at=.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-184542/artifacts/coder-launch-prompt-requirements.md:9 anchor="The file states that `/usr/local/bin/coordinator-ensure` was not edited and that no file outside this repository was changed." chk=y,n,n,n family=ac-statement fix=State plainly that no file outside this repository was changed and say the /tmp scratch files are not delivery and are removed when the run ends covers="no file outside this repository was changed" first=A1 origin=new: the file states a narrower claim and concedes /tmp scratch files, so the required statement is absent.
Saved-probe re-check hit locations (may be empty): 9:`/usr/local/bin/coordinator-ensure` was **not edited**. No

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
