f1be83cf1c950f0060ef74d18d8f96c5b6dcc402
Review one task for spec compliance.

Task brief: ## Task 3: Edit the implement skill's ledger reference and refresh its plugin copy

Covers: REQ-1078001

File: `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`, then copy it to `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md`.

First edit, line 68 (the paragraph after the Ruling line template): replace the sentence `The `<what>` field carries the provenance: the user's quoted chat words, the dashboard answer row id, or for a relay the person's words as relayed and the relaying coordinator's name.` with:

> The `<what>` field carries the provenance: the user's quoted chat words, the dashboard answer row id, or for a relay the person's words as relayed (naming the task and what is accepted), the exact scope, the date and the relaying coordinator's name. Which relay counts, and by which route, is the Relay limit of WC-3 and is not restated here. For a relay the recorder is the recording step of the designated resume Task (`~/.claude/WORKER-CONTRACT.md`, After an `/sc:implement` stop), before the executor starts.

Keep the rest of the line (the sentence that says a coordinator's own word, or a relay that does not quote the person's words and name the exact scope, is never the provenance) unchanged.

Second edit, the example block near line 205 to 209: change the introduction `(the person's words as relayed and the relaying coordinator are the provenance)` to `(the person's words as relayed, the date and the relaying coordinator are the provenance)`, and replace the example line (the one that starts `T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName,`) with this single line, em dashes as shown:

```
T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName on 2026-12-08, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated
```

Third step: copy the edited file over `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` with `cp` so the two files are byte-identical (the plugin copy is generated, never hand edited).

Acceptance criteria:
- T3.AC1: `ledger.md` line 68 says a relay record holds the person's words as relayed, the exact scope, the date and the relaying coordinator's name in `<what>`, points to the Relay limit of WC-3 without restating it, and names the recorder as the recording step of the designated resume Task; the worker records the Ruling from a relay through that step.
- T3.AC2: The relay example carries the date `2026-12-08` and the task id `T2` inside the quoted words and matches the Ruling regex `^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$` (three non-empty fields, two ` — ` separators).
- T3.AC3: `cmp src/superclaude/skills/sc-implement-protocol/refs/ledger.md plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` prints nothing, and `grep -n 'src/superclaude' src/superclaude/skills/sc-implement-protocol/refs/ledger.md` prints nothing.
- T3.AC4: `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_implement_commit_rules.py tests/skills/test_confirmation_channels.py -q` passes.
Global constraints: ## Constraints

- Wording and test edits only. No hook, script, CLI or launch-guard change; WC-17 (the plan-approval line of the contract), the typed `--commit-tasks` flag and the "What never counts" bullet of WC-3 stay word for word.
- Edit only files under `src/superclaude/`, `docs/`, `tests/` and the three plugin mirror files named in the tasks; never edit or stage anything under `.claude/` (it is gitignored sync output) and never use `git add -f` there. After the edits `make sync-dev` and `make verify-sync` must pass.
- WC-3 in `src/superclaude/core/WORKER-CONTRACT.md` (lines 55 to 67) gets no new line: every WC-3 edit is made inside an existing line, so the more than thirty line citations of WC-3 in the architecture reference stay correct.
- The installed-path rule applies: no text added to `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` or `src/superclaude/skills/sc-implement-protocol/refs/qa.md` may name a `src/superclaude/` path; use `~/.claude/...` paths.
- No new text may contain the exact phrase "coordinator's relay" unless the same line also carries one of the words "never", "not acceptance", "is not" or "not count" (the existing test `test_no_rule_text_lets_a_coordinator_relay_count` scans for this).
- Scope: governed issue-pipeline work agents (no `Command:` brief) get no relay route; that is a follow-up, not part of this plan. No live run was observed.
Start sha: f1be83cf1c950f0060ef74d18d8f96c5b6dcc402
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md b/plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md
index 39f947021..edc3ec382 100644
--- a/plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md
+++ b/plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md
@@ -65,7 +65,7 @@ T<id>: <status> verdict=<verdict> ac=<ac-list> evidence=<ev-list> extras=lint:<l
 T<id>: Ruling: <what> — <why> — <cost-if-wrong>
 ```
 
-Em dashes as shown. Three non-empty fields. On a clear confirmation by the user through a chat message, a dashboard response or a coordinator's specific relay (the three channels `~/.claude/WORKER-CONTRACT.md` defines in WC-3; the dashboard channel applies only once the dashboard answer path is released, and the relay has no release gate) the executor MUST automatically append this line; the confirmation gate is the Halt table in `refs/qa.md`. The `<what>` field carries the provenance: the user's quoted chat words, the dashboard answer row id, or for a relay the person's words as relayed and the relaying coordinator's name. A coordinator's own word, or a relay that does not quote the person's words and name the exact scope, is never the provenance.
+Em dashes as shown. Three non-empty fields. On a clear confirmation by the user through a chat message, a dashboard response or a coordinator's specific relay (the three channels `~/.claude/WORKER-CONTRACT.md` defines in WC-3; the dashboard channel applies only once the dashboard answer path is released, and the relay has no release gate) the executor MUST automatically append this line; the confirmation gate is the Halt table in `refs/qa.md`. The `<what>` field carries the provenance: the user's quoted chat words, the dashboard answer row id, or for a relay the person's words as relayed (naming the task and what is accepted), the exact scope, the date and the relaying coordinator's name. Which relay counts, and by which route, is the Relay limit of WC-3 and is not restated here. For a relay the recorder is the recording step of the designated resume Task (`~/.claude/WORKER-CONTRACT.md`, After an `/sc:implement` stop), before the executor starts. A coordinator's own word, or a relay that does not quote the person's words and name the exact scope, is never the provenance.
 
 ```
 ^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$
@@ -202,10 +202,10 @@ The same Ruling recorded from a dashboard response (the answer row and its quest
 T2: Ruling: accept T2 missing pagination; user confirmed by dashboard answer row ans_0000042 (question q_0000017) — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated
 ```
 
-A relay that quotes the person's own confirmation is recorded in the same form (the person's words as relayed and the relaying coordinator are the provenance):
+A relay that quotes the person's own confirmation is recorded in the same form (the person's words as relayed, the date and the relaying coordinator are the provenance):
 
 ```
-T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated
+T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName on 2026-12-08, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated
 ```
 
 The earlier operator-written form (`T2: Ruling: drop pagination — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated`) remains valid.
diff --git a/src/superclaude/skills/sc-implement-protocol/refs/ledger.md b/src/superclaude/skills/sc-implement-protocol/refs/ledger.md
index 39f947021..edc3ec382 100644
--- a/src/superclaude/skills/sc-implement-protocol/refs/ledger.md
+++ b/src/superclaude/skills/sc-implement-protocol/refs/ledger.md
@@ -65,7 +65,7 @@ T<id>: <status> verdict=<verdict> ac=<ac-list> evidence=<ev-list> extras=lint:<l
 T<id>: Ruling: <what> — <why> — <cost-if-wrong>
 ```
 
-Em dashes as shown. Three non-empty fields. On a clear confirmation by the user through a chat message, a dashboard response or a coordinator's specific relay (the three channels `~/.claude/WORKER-CONTRACT.md` defines in WC-3; the dashboard channel applies only once the dashboard answer path is released, and the relay has no release gate) the executor MUST automatically append this line; the confirmation gate is the Halt table in `refs/qa.md`. The `<what>` field carries the provenance: the user's quoted chat words, the dashboard answer row id, or for a relay the person's words as relayed and the relaying coordinator's name. A coordinator's own word, or a relay that does not quote the person's words and name the exact scope, is never the provenance.
+Em dashes as shown. Three non-empty fields. On a clear confirmation by the user through a chat message, a dashboard response or a coordinator's specific relay (the three channels `~/.claude/WORKER-CONTRACT.md` defines in WC-3; the dashboard channel applies only once the dashboard answer path is released, and the relay has no release gate) the executor MUST automatically append this line; the confirmation gate is the Halt table in `refs/qa.md`. The `<what>` field carries the provenance: the user's quoted chat words, the dashboard answer row id, or for a relay the person's words as relayed (naming the task and what is accepted), the exact scope, the date and the relaying coordinator's name. Which relay counts, and by which route, is the Relay limit of WC-3 and is not restated here. For a relay the recorder is the recording step of the designated resume Task (`~/.claude/WORKER-CONTRACT.md`, After an `/sc:implement` stop), before the executor starts. A coordinator's own word, or a relay that does not quote the person's words and name the exact scope, is never the provenance.
 
 ```
 ^T([0-9A-Za-z.-]+): Ruling: .+ — .+ — .+$
@@ -202,10 +202,10 @@ The same Ruling recorded from a dashboard response (the answer row and its quest
 T2: Ruling: accept T2 missing pagination; user confirmed by dashboard answer row ans_0000042 (question q_0000017) — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated
 ```
 
-A relay that quotes the person's own confirmation is recorded in the same form (the person's words as relayed and the relaying coordinator are the provenance):
+A relay that quotes the person's own confirmation is recorded in the same form (the person's words as relayed, the date and the relaying coordinator are the provenance):
 
 ```
-T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated
+T2: Ruling: accept T2 missing pagination; user confirmed through a relay by COORD-ProjectName on 2026-12-08, who quoted the person's words "yes, accept T2 as explained" — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated
 ```
 
 The earlier operator-written form (`T2: Ruling: drop pagination — AC-2 deferred to next spec — cost-if-wrong: list stays unpaginated`) remains valid.

Codegraph context
index_state: fresh
checked_at: 2026-12-12T03:08:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1078
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1078
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (the edited text is markdown, which the index does not hold; graph:empty). Dependents of the changed text that are not in the touched set: tests/skills/test_confirmation_channels.py and tests/skills/test_implement_severity_static.py and tests/skills/test_implement_commit_rules.py read ledger.md (all three run green after the edit; the severity-static test requires every line holding halt, E-HALT-QA or Ruling to match an allow-list prefix, and the new line 68 text holds none of those words), the installed copy under the home folder is not part of the repository, and the plugin copy is in the touched set. Context only.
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
