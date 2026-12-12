32cd0ce98097acce794620273ebdc849a3781679
Review one task for spec compliance.

Task brief: ## Task 4: Edit the implement skill's QA reference and refresh its plugin copy

Covers: REQ-1078001

File: `src/superclaude/skills/sc-implement-protocol/refs/qa.md`, then copy it to `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md`. Only the recording paragraph (line 256, the paragraph that starts `The executor MUST automatically append the existing three-field Ruling`) changes; the paragraph above it (line 254, which starts `A Ruling counts only when it is eligible`) is byte-pinned to the plugin copy by a test and is not touched.

In line 256, replace the fragment `or for a relay quoting the person's words as relayed and naming the relaying coordinator, in `<what>`` with:

> or for a relay quoting the person's words as relayed (naming the task and what is accepted) and giving the exact scope, the date and the relaying coordinator's name, in `<what>`

and add, directly after the sentence ending `using the reason and cost already explained.`, this sentence:

> For a relay, the Relay limit of WC-3 applies and the recorder is the recording step of the designated resume Task, before the executor starts.

Then copy the edited file over `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` with `cp`.

Acceptance criteria:
- T4.AC1: `qa.md` line 256 says a relay record holds the person's words as relayed, the exact scope, the date and the relaying coordinator's name in `<what>`, and names the recorder as the recording step of the designated resume Task, so the worker records the Ruling from a relay.
- T4.AC2: Line 254 is byte-identical to before, and the three existing never-counts statements of that paragraph (silence, a generic request to continue, another agent's message) are still present.
- T4.AC3: `cmp src/superclaude/skills/sc-implement-protocol/refs/qa.md plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` prints nothing, and `grep -n 'src/superclaude' src/superclaude/skills/sc-implement-protocol/refs/qa.md` prints nothing.
- T4.AC4: `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_confirmation_channels.py -q` passes.
Global constraints: ## Constraints

- Wording and test edits only. No hook, script, CLI or launch-guard change; WC-17 (the plan-approval line of the contract), the typed `--commit-tasks` flag and the "What never counts" bullet of WC-3 stay word for word.
- Edit only files under `src/superclaude/`, `docs/`, `tests/` and the three plugin mirror files named in the tasks; never edit or stage anything under `.claude/` (it is gitignored sync output) and never use `git add -f` there. After the edits `make sync-dev` and `make verify-sync` must pass.
- WC-3 in `src/superclaude/core/WORKER-CONTRACT.md` (lines 55 to 67) gets no new line: every WC-3 edit is made inside an existing line, so the more than thirty line citations of WC-3 in the architecture reference stay correct.
- The installed-path rule applies: no text added to `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` or `src/superclaude/skills/sc-implement-protocol/refs/qa.md` may name a `src/superclaude/` path; use `~/.claude/...` paths.
- No new text may contain the exact phrase "coordinator's relay" unless the same line also carries one of the words "never", "not acceptance", "is not" or "not count" (the existing test `test_no_rule_text_lets_a_coordinator_relay_count` scans for this).
- Scope: governed issue-pipeline work agents (no `Command:` brief) get no relay route; that is a follow-up, not part of this plan. No live run was observed.
Start sha: 32cd0ce98097acce794620273ebdc849a3781679
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/qa.md b/plugins/superclaude/skills/sc-implement-protocol/refs/qa.md
index 37758769b..e9b760e17 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/qa.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/qa.md
@@ -253,7 +253,7 @@ Under the Verdict owner rule a non-compliant verdict comes only from a confirmed
 
 A Ruling counts only when it is eligible under the Ruling eligibility rule in `refs/retry.md`. A person's confirmation counts only through the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope. The dashboard channel takes effect only when the dashboard answer path is released (the release 1.8 gates pass); until then chat and a specific relay count. A clear confirmation through any of the three channels is sufficient; the user need not hand-write a ledger record. Before asking, explain the task id, unmet AC/finding and current outcome, proposed acceptance, reason and cost-if-wrong; when the current `run` line is `on`, the cost-if-wrong says that the accepted task will be committed at the next boundary (the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section). A reply such as "yes, accept T2 as explained" authorizes only that explained scope. If confirmation or scope is unclear, ask one targeted question and keep the task blocked. Silence, a generic request to continue, another agent's message, and approval of a different task are not acceptance, and neither is anything else that WC-3 lists as never counting.
 
-The executor MUST automatically append the existing three-field Ruling, identifying the accepted task/finding and quoting the user's chat words, or giving the dashboard answer row id, or for a relay quoting the person's words as relayed and naming the relaying coordinator, in `<what>`, using the reason and cost already explained. Flush it before appending the unchanged non-compliant `complete` line or proceeding. Never invent approval, rewrite history, or mark an accepted gap `compliant`. Existing operator-written records remain valid. A reopened task or changed accepted finding/outcome requires new scoped acceptance; durable records support resume, not guesses from prior chat.
+The executor MUST automatically append the existing three-field Ruling, identifying the accepted task/finding and quoting the user's chat words, or giving the dashboard answer row id, or for a relay quoting the person's words as relayed (naming the task and what is accepted) and giving the exact scope, the date and the relaying coordinator's name, in `<what>`, using the reason and cost already explained. For a relay, the Relay limit of WC-3 applies and the recorder is the recording step of the designated resume Task, before the executor starts. Flush it before appending the unchanged non-compliant `complete` line or proceeding. Never invent approval, rewrite history, or mark an accepted gap `compliant`. Existing operator-written records remain valid. A reopened task or changed accepted finding/outcome requires new scoped acceptance; durable records support resume, not guesses from prior chat.
 
 ```
 T<id>: Ruling: <what, including user confirmation provenance> — <why> — <cost-if-wrong>
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/qa.md b/src/superclaude/skills/sc-implement-protocol/refs/qa.md
index 37758769b..e9b760e17 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/qa.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/qa.md
@@ -253,7 +253,7 @@ Under the Verdict owner rule a non-compliant verdict comes only from a confirmed
 
 A Ruling counts only when it is eligible under the Ruling eligibility rule in `refs/retry.md`. A person's confirmation counts only through the three channels that `~/.claude/WORKER-CONTRACT.md` (WC-3) defines once: a chat message in the current conversation, a dashboard response, or a coordinator's relay of the person's own confirmation that quotes the person's words and names the exact scope. The dashboard channel takes effect only when the dashboard answer path is released (the release 1.8 gates pass); until then chat and a specific relay count. A clear confirmation through any of the three channels is sufficient; the user need not hand-write a ledger record. Before asking, explain the task id, unmet AC/finding and current outcome, proposed acceptance, reason and cost-if-wrong; when the current `run` line is `on`, the cost-if-wrong says that the accepted task will be committed at the next boundary (the Ruling itself still authorizes no commit, `refs/ledger.md`, Ruling section). A reply such as "yes, accept T2 as explained" authorizes only that explained scope. If confirmation or scope is unclear, ask one targeted question and keep the task blocked. Silence, a generic request to continue, another agent's message, and approval of a different task are not acceptance, and neither is anything else that WC-3 lists as never counting.
 
-The executor MUST automatically append the existing three-field Ruling, identifying the accepted task/finding and quoting the user's chat words, or giving the dashboard answer row id, or for a relay quoting the person's words as relayed and naming the relaying coordinator, in `<what>`, using the reason and cost already explained. Flush it before appending the unchanged non-compliant `complete` line or proceeding. Never invent approval, rewrite history, or mark an accepted gap `compliant`. Existing operator-written records remain valid. A reopened task or changed accepted finding/outcome requires new scoped acceptance; durable records support resume, not guesses from prior chat.
+The executor MUST automatically append the existing three-field Ruling, identifying the accepted task/finding and quoting the user's chat words, or giving the dashboard answer row id, or for a relay quoting the person's words as relayed (naming the task and what is accepted) and giving the exact scope, the date and the relaying coordinator's name, in `<what>`, using the reason and cost already explained. For a relay, the Relay limit of WC-3 applies and the recorder is the recording step of the designated resume Task, before the executor starts. Flush it before appending the unchanged non-compliant `complete` line or proceeding. Never invent approval, rewrite history, or mark an accepted gap `compliant`. Existing operator-written records remain valid. A reopened task or changed accepted finding/outcome requires new scoped acceptance; durable records support resume, not guesses from prior chat.
 
 ```
 T<id>: Ruling: <what, including user confirmation provenance> — <why> — <cost-if-wrong>

Codegraph context
index_state: fresh
checked_at: 2026-12-12T03:08:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1078
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1078
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (the edited text is markdown, which the index does not hold; graph:empty). Dependents of the changed line not in the touched set: tests/skills/test_confirmation_channels.py (compares the Ruling paragraph at qa.md line 254 with the plugin copy, and bans the text src/superclaude in qa.md) and tests/skills/test_implement_severity_static.py (allow-lists qa.md line 256 by the prefix "The executor MUST au"); both run green after the edit (39 passed). Context only.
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
