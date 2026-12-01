3c442036f7975fa46a9d76a493d8e266a68dc698
Review one task for spec compliance.

Task brief: ## Task 4: Run an agent through a Member-rule session and save the evidence

Depends on: Task 2

Create a throwaway agent file named `zz-932-tier1b-probe.md` with `model: claude-gw-tier1b` in this worktree's project agents folder (a gitignored folder, deleted afterwards; it is a test fixture, not a delivered file). In an Orca terminal (`orca-ide terminal create`, then type the launch command, never headless) start a fresh `ccsession` with `CC_SHIM_SCRIPT` pointing at the changed proxy in this worktree, a free `CC_SHIM_PORT`, its own `GW_PROXY_LOGFILE`, and the rules `*=tier2:tier2,tier2b,tier3,tier4` applied to that session only (the shim reads the workspace env file first when one exists, so first find how to override it for this shim, for example `AIDEV_AI_DEFAULTS_PATH` pointing at a copy that carries the Member rule; never write a token or key into a file). In that session call the probe agent, then switch to tier 1b with `/model`. Save under `.dev/issues/932/`: `live-proof.md` (steps, commands without secrets, the proxy log lines showing the agent request served by tier 1b with the `role limit not applied` line, and the `/model` refusal) and the log excerpt as `.txt`.

Acceptance criteria:
- T4.AC1: `.dev/issues/932/live-proof.md` quotes the proxy log lines that show the probe agent's request was served by a tier 1b model and the person's own request for tier 1b in the same session was refused with HTTP 400 `tier1b is not available to`.
- T4.AC2: The probe agent file is deleted and the temporary shim and terminal are stopped; `git status` shows no path of the project's Claude folder and no secret in any saved file.
Global constraints: ## Constraints

- Change this repository only (`IronbellyOrg/IronClaude`); no Coder change. Do not touch `models.py` `user_access`/`tier_access` semantics: they still define the role limit for the person's own requests and for the picker.
- Edit `src/superclaude/` only; never stage `.claude/` mirrors (run `make sync-dev` and stage the `src/` side).
- Do not move the 12 agents of issue 916.
- The marker is the request header `x-claude-code-agent-id` with a non-empty value. Evidence: `.dev/research/932-agent-origin-20261201/capture-run1.txt` (Claude Code 2.1.333): every agent request has it, no main-loop request has it. A person can also send this header; that adds no exposure beyond what an agent file already gives (anyone can write an agent file naming any tier). State this plainly in the docs and the pull request.
Start sha: 3c442036f7975fa46a9d76a493d8e266a68dc698
Diff against the start snapshot: 
diff --git a/.dev/issues/932/live-proof.md b/.dev/issues/932/live-proof.md
new file mode 100644
index 000000000..96599cd53
--- /dev/null
+++ b/.dev/issues/932/live-proof.md
@@ -0,0 +1,54 @@
+# Issue 932: live proof through the gateway (2026-12-01)
+
+Claude Code 2.1.333, started in an Orca terminal (not headless) with the changed proxy and a Member rule for that session only.
+
+## Setup (no token or key written)
+
+- Changed proxy: `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` of this branch, started by `ccsession` through `CC_SHIM_SCRIPT`, on port 4500 (the shim that ran for my own session was not touched).
+- Member rule, for that shim and session only: `AIDEV_AI_DEFAULTS_PATH` pointed at a copy of the workspace env file in `/tmp` whose `CCSESSION_TIER_RULES` was replaced by `*=tier2:tier2,tier2b,tier3,tier4`. The shim's health report confirms it: `shim-health-live.txt` lists the tiers `tier2, tier2b, tier3, tier4` and no `tier1b`.
+- Launch command (typed in the terminal): `AIDEV_AI_DEFAULTS_PATH=<copy> GW_PROXY_LOGFILE=.dev/issues/932/proxy-live.txt CC_SHIM_SCRIPT=<worktree>/src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py CC_SHIM_PORT=4500 ccsession live932-proof --claude-args 'Use the Agent tool exactly once with subagent_type zz-932-tier1b-probe and the prompt probe, then repeat its reply word for word.'`
+- Probe agent: a throwaway project agent file `zz-932-tier1b-probe.md` with `model: claude-gw-tier1b` (deleted afterwards).
+
+## 1. The agent that names tier 1b was served by tier 1b
+
+Session screen (`session-screen.txt`): the probe agent ran and answered `PROBE-OK`.
+
+Proxy log (`proxy-live.txt`), lines 1 to 5. Line 1-2 are the person's own main-loop request on tier 2; lines 3 to 5 are the agent's request:
+
+```
+2026-12-01T06:17:14 RESPONSE backend served model=gpt-6.1-sol
+2026-12-01T06:17:14 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
+2026-12-01T06:17:14 TIER tier1b: agent request (x-claude-code-agent-id); role limit not applied
+2026-12-01T06:17:15 RESPONSE backend served model=claude-sonnet-5-5
+2026-12-01T06:17:15 TIER tier1b: T1bModel01 -> claude-sonnet-5-5; answered status=200 count=0
+```
+
+Line 3 is the new audit line: the agent's request for tier 1b was served although the session's rule excludes tier 1b. Line 5 shows tier 1b's first model, `claude-sonnet-5-5`, answered with status 200.
+
+## 2. The person's own request for tier 1b in the same session is still refused
+
+Typed in the same session: `/model claude-gw-tier1b`. Screen (`session-screen.txt`):
+
+```
+❯ /model claude-gw-tier1b
+  ⎿  API error: 400 ccsession tier1b: tier1b is not available to clay (available: tier2, tier2b, tier3, tier4) · model
+     not changed
+```
+
+Proxy log, line 12:
+
+```
+2026-12-01T06:17:40 TIER tier1b: cannot route (tier1b is not available to clay (available: tier2, tier2b, tier3, tier4))
+```
+
+The model did not change. The refusal is the existing HTTP 400, unchanged.
+
+## 3. Cleanup
+
+The probe agent file was deleted, the terminal was closed (which ended the session), and the port 4500 shim was stopped (`curl` to port 4500 then fails). `git status` shows no path of the project's Claude folder. The saved files contain no token or key (pattern scan, and the session's own token value is not present in them).
+
+## Files
+
+- `proxy-live.txt`: the shim's routing log for the session.
+- `session-screen.txt`: the terminal screen after step 2.
+- `shim-health-live.txt`: the shim's tier list (selected fields of its health report).
diff --git a/.dev/issues/932/proxy-live.txt b/.dev/issues/932/proxy-live.txt
new file mode 100644
index 000000000..d9d71236d
--- /dev/null
+++ b/.dev/issues/932/proxy-live.txt
@@ -0,0 +1,12 @@
+2026-12-01T06:17:14 RESPONSE backend served model=gpt-6.1-sol
+2026-12-01T06:17:14 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
+2026-12-01T06:17:14 TIER tier1b: agent request (x-claude-code-agent-id); role limit not applied
+2026-12-01T06:17:15 RESPONSE backend served model=claude-sonnet-5-5
+2026-12-01T06:17:15 TIER tier1b: T1bModel01 -> claude-sonnet-5-5; answered status=200 count=0
+2026-12-01T06:17:17 RESPONSE backend served model=gpt-6.1-sol
+2026-12-01T06:17:17 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
+2026-12-01T06:17:20 RESPONSE backend served model=gpt-6.1-sol
+2026-12-01T06:17:20 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
+2026-12-01T06:17:22 RESPONSE backend served model=gpt-6.1-sol
+2026-12-01T06:17:22 TIER tier2: T2Model01 -> gpt-6.1-sol; answered status=200 count=0
+2026-12-01T06:17:40 TIER tier1b: cannot route (tier1b is not available to clay (available: tier2, tier2b, tier3, tier4))
diff --git a/.dev/issues/932/session-screen.txt b/.dev/issues/932/session-screen.txt
new file mode 100644
index 000000000..ed6658ac0
--- /dev/null
+++ b/.dev/issues/932/session-screen.txt
@@ -0,0 +1,21 @@
+           Claude Code v2.1.333
+ ▐▛███▛█   Tier 2: GPT 6.1 Sol, GLM 5.3, Grok 4.7, Qwen 3.8 Max, Muse Wonder 1.0, Muse Spark 1.3 with high effort
+▝▜██████▀  API Usage Billing
+ ▝▝   ▝▝   ~/workspaces/worktrees/IronClaude/issue-932
+❯ Use the Agent tool exactly once with subagent_type zz-932-tier1b-probe and the prompt probe, then repeat its reply
+  word for word.
+● zz-932-tier1b-probe(Run requested probe agent)
+  ⎿  Backgrounded agent (↓ to manage · ctrl+o to expand)
+● Bash(true)
+  ⎿  (No output)
+● Agent \"Run requested probe agent\" finished · 1s
+● PROBE-OK
+✻ Worked for 9s · done 6:17 AM
+❯ /model claude-gw-tier1b
+  ⎿  API error: 400 ccsession tier1b: tier1b is not available to clay (available: tier2, tier2b, tier3, tier4) · model
+     not changed
+● lite  $0.73  last $0.73  10s                                                        Review  Audit  Board  Details [-]
+                                                                                                          73025 tokens
+❯
+  ⏵⏵ bypass permissions on (shift+tab to cycle)
+      ],
diff --git a/.dev/issues/932/shim-health-live.txt b/.dev/issues/932/shim-health-live.txt
new file mode 100644
index 000000000..77c8e395c
--- /dev/null
+++ b/.dev/issues/932/shim-health-live.txt
@@ -0,0 +1,12 @@
+{
+  "service": "ccsession-gateway-alias-proxy",
+  "port": 4500,
+  "tier_mode": true,
+  "tiers": [
+    "tier2",
+    "tier2b",
+    "tier3",
+    "tier4"
+  ],
+  "show_all": false
+}

Codegraph context
index_state: fresh; checked_at: 2026-12-01T06:00:59Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-932; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-932
call codegraph only when index_state: fresh, never to widen scope
Q2b: no symbol changed in this task; its output is four new evidence files under .dev/issues/932/ (shown as new-file diffs). The proxy code they exercise is Task 1's, already reviewed.
Cleanup evidence for T4.AC2: package log ./artifacts/t4-cleanup.log (package root /home/coder/workspaces/worktrees/IronClaude/issue-932/.dev/tasks/to-do/TASK-WF-issue932ServeATi-20261201-055659): line 3 the probe agent file does not exist, line 5 zero git-status lines name .claude, line 7 the shim port 4500 answers 000 (closed), line 9 zero shim processes from this worktree, line 11 zero Orca terminals titled 932-live-proof. The orchestrator ran a secret scan over .dev/issues/932 and .dev/research/932-agent-origin-20261201: no token or key pattern, and the session token value is not present.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (none)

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
