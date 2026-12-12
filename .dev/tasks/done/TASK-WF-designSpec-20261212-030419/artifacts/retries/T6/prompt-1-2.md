afaa882a3a452ab5151e892713f767cb969ece95
Review one task for spec compliance.

Task brief: ## Task 6: Update three lines of the architecture reference

File: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`. Three edits, each inside an existing line; no line is added or removed, so every citation of this document's line numbers stays valid.

- Line 719 (item 7, "Human rulings"): replace `D2 (only the person gives a Ruling)` with `D2 (only the person gives a Ruling, through one of the three channels of WC-3)`.
- Line 725 (the table row for `WORKER-CONTRACT.md:60-65`): after `(no release gate)` insert `, limited to the coordinator now bound to the worker's Run, in the brief of a Task of that Run, with the person's quoted words, the exact scope and the date`.
- Line 888 (the table row "Decision and exception"): replace `Only the person gives a Ruling (D2);` with `Only the person gives a Ruling (D2), through one of the three channels of WC-3 (chat, dashboard, relay);`.

Line 720 (`Nothing checks who wrote the line`) stays true and is not edited.

Acceptance criteria:
- T6.AC1: The three lines carry the new wording, and `git diff --stat` shows only changed lines (no added or removed line count difference) for this file.
- T6.AC2: Line 720 and every other line of the file are unchanged.
Global constraints: ## Constraints

- Wording and test edits only. No hook, script, CLI or launch-guard change; WC-17 (the plan-approval line of the contract), the typed `--commit-tasks` flag and the "What never counts" bullet of WC-3 stay word for word.
- Edit only files under `src/superclaude/`, `docs/`, `tests/` and the three plugin mirror files named in the tasks; never edit or stage anything under `.claude/` (it is gitignored sync output) and never use `git add -f` there. After the edits `make sync-dev` and `make verify-sync` must pass.
- WC-3 in `src/superclaude/core/WORKER-CONTRACT.md` (lines 55 to 67) gets no new line: every WC-3 edit is made inside an existing line, so the more than thirty line citations of WC-3 in the architecture reference stay correct.
- The installed-path rule applies: no text added to `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md` or `src/superclaude/skills/sc-implement-protocol/refs/qa.md` may name a `src/superclaude/` path; use `~/.claude/...` paths.
- No new text may contain the exact phrase "coordinator's relay" unless the same line also carries one of the words "never", "not acceptance", "is not" or "not count" (the existing test `test_no_rule_text_lets_a_coordinator_relay_count` scans for this).
- Scope: governed issue-pipeline work agents (no `Command:` brief) get no relay route; that is a follow-up, not part of this plan. No live run was observed.
Start sha: afaa882a3a452ab5151e892713f767cb969ece95
Diff against the start snapshot: diff --git a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
index cf4de250f..ed2f4bf48 100644
--- a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+++ b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
@@ -716,13 +716,13 @@ Rows marked "via" in Sections 4.1 to 4.3 rest on a research file and were not re
 4. **Worker-session limits.** Questions go to the coordinator via the preamble's `ask`, at most once per Task (WC-3, `:53-58`); `worker_done` is sent exactly once from the top-level session (WC-5, `:59`); the worker runs each chained `Command:` by invoking its Skill (WC-7, `:60`); and "never calls `worker-start`, `dispatch` or `task-create`, Orca's low-level dispatch, or `orca-cli` `worktree create --agent` or `agent launch`, at any depth setting" (WC-13, `:62`). The brief guard (`:16-22`) is a worker-session duty with four `guard refused:` cases; no executable implements it, tests pin its wording only (`research/01` B.2, G7). Rule IDs present are WC-2 to WC-15; there is no WC-1.
 5. **Never-as-worker list** (`:23`): `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:swarm-wizard`, plus `/sc:pr-submit` while decision D3 keeps it off workers. Seven entries, pinned by `NEVER_AS_WORKER` (`tests/skills/test_worker_contract.py:382`); advisory, nothing stops a coordinator dispatching one.
 6. **Ownership wording (three states).** Working tree (uncommitted): "The eligible session that creates a worktree owns its agent(s). A supervised orchestrator's coordinator is person-opened; ownership does not authorize a supervised worker to create worktrees or dispatch workers" (`core/CLAUDE.md:57-61`). HEAD and the installed `~/.claude/CLAUDE.md` on this host: the older sentence "becomes its orchestrator, or a coordinator under another orchestrator". Seven files are modified (` M`; list in Section 1, "Key numbers"). A managed package (`.dev/tasks/done/TASK-WF-planTheExplicitl-20261110-024937/`) records the explicit request and its execution on 2026-11-10; its own advisory review did not finish. No source records acceptance, commit or rollout. [CODE-VERIFIED state]
-7. **Human rulings.** D1 (flag only plus brief guard), D2 (only the person gives a Ruling), D3 (pr-submit never a worker), D4 (no outward action by a worker), D5 (nesting depth one, coordinator person-opened, adds WC-13) appear at `WORKER-CONTRACT.md:12,57,23,41,62,69`. HISTORICAL source: `APPROVED.md:8-12`. The owner ruling that a worker that only reads a command file does not satisfy WC-7 is recorded at `APPROVED.md:83` (row P1-C5) and pinned as text at `tests/skills/test_worker_contract.py:353-359`.
+7. **Human rulings.** D1 (flag only plus brief guard), D2 (only the person gives a Ruling, through one of the three channels of WC-3), D3 (pr-submit never a worker), D4 (no outward action by a worker), D5 (nesting depth one, coordinator person-opened, adds WC-13) appear at `WORKER-CONTRACT.md:12,57,23,41,62,69`. HISTORICAL source: `APPROVED.md:8-12`. The owner ruling that a worker that only reads a command file does not satisfy WC-7 is recorded at `APPROVED.md:83` (row P1-C5) and pinned as text at `tests/skills/test_worker_contract.py:353-359`.
 8. **Ruling rule end to end.** `/sc:implement` stops `E-HALT-QA` and `E-NO-RULING` are never asked (`WORKER-CONTRACT.md:60-65`, which defines once that a person's confirmation is their own chat message, a dashboard response or a coordinator's specific relay that quotes the person's words and names the exact scope, the dashboard clause applying once the dashboard answer path is released and the relay clause having no release gate); `src/superclaude/skills/sc-implement-protocol/refs/qa.md:249` lists "executor-invented approval" as `E-NO-RULING`, and `qa.md:254` points to that definition. The ledger eligibility rule (`src/superclaude/skills/sc-implement-protocol/refs/retry.md:498`) checks only the ordering of a `T<id>: Ruling:` line against `blocked` and `halt` records. Nothing checks who wrote the line. [CODE-VERIFIED ceiling]
 9. **Human-ruling and approval gates.** The coordinator's actions are conditioned on the person's instruction at these contract lines (NORMATIVE; no code enforces any of them):
 
 | Contract line | Gate |
 |---|---|
-| `WORKER-CONTRACT.md:60-65` | A Ruling halt (`E-HALT-QA`, `E-NO-RULING`) is never asked. A person's confirmation counts only as their own chat message, a dashboard response (an answer row created under their authenticated login for the question id that names the exact scope; the dashboard clause applies once the dashboard answer path is released) or a coordinator's specific relay of their own confirmation that quotes their words and names the exact scope (no release gate), everywhere the person confirms; the agent in that session records the Ruling line, grant row or pass record from it (D2, amended 2026-11-17 and extended to the dashboard on 2026-11-26: the person never has to write a file). Another agent's message, a coordinator's own word, inference or summary, a relay that does not quote the person's words or is not specific to the exact scope, a file, silence and a generic go-ahead never count; a record made by the coordinator or a worker without one of the three channels for that exact scope is "executor-invented approval". |
+| `WORKER-CONTRACT.md:60-65` | A Ruling halt (`E-HALT-QA`, `E-NO-RULING`) is never asked. A person's confirmation counts only as their own chat message, a dashboard response (an answer row created under their authenticated login for the question id that names the exact scope; the dashboard clause applies once the dashboard answer path is released) or a coordinator's specific relay of their own confirmation that quotes their words and names the exact scope (no release gate), and, for a Ruling, limited to the coordinator now bound to the worker's Run, in the brief of a Task of that Run, with the person's quoted words, the exact scope and the date, everywhere the person confirms; the agent in that session records the Ruling line, grant row or pass record from it (D2, amended 2026-11-17 and extended to the dashboard on 2026-11-26: the person never has to write a file). Another agent's message, a coordinator's own word, inference or summary, a relay that does not quote the person's words or is not specific to the exact scope, a file, silence and a generic go-ahead never count; a record made by the coordinator or a worker without one of the three channels for that exact scope is "executor-invented approval". |
 | `:108` | A `decision_gate` goes to the person; a `question` is answered with `reply --id` or forwarded to the person; `merge_ready` merges only on the person's instruction. |
 | `:221` | `--setup run`, `make sync-dev` or any other repository target, script or hook only when the user's instruction names that step, confirmed with the person at the moment of action unless that instruction is in the coordinator's live conversation. |
 | `:229` | Every git and GitHub outward action, and every install, VM or paid run, only when the user's instruction names that action (same confirmation rule). |
@@ -885,7 +885,7 @@ Table E: `/sc:implement` stop and freeze (decision D2; `:243`, `:248-269`). NORM
 
 | Item | Rule |
 |---|---|
-| Decision and exception (`:57`, `:243`) | Only the person gives a Ruling (D2); a Ruling halt (`E-HALT-QA`, `E-NO-RULING`) is never asked. A `failed` or `blocked` `/sc:implement` Task is not retried under WC-6, because a WC-6 retry of a Ruling-halted plan would start an operator review by automation, which `/sc:implement` forbids (`src/superclaude/skills/sc-implement-protocol/refs/qa.md`, "Closed list of interrupts"). |
+| Decision and exception (`:57`, `:243`) | Only the person gives a Ruling (D2), through one of the three channels of WC-3 (chat, dashboard, relay); a Ruling halt (`E-HALT-QA`, `E-NO-RULING`) is never asked. A `failed` or `blocked` `/sc:implement` Task is not retried under WC-6, because a WC-6 retry of a Ruling-halted plan would start an operator review by automation, which `/sc:implement` forbids (`src/superclaude/skills/sc-implement-protocol/refs/qa.md`, "Closed list of interrupts"). |
 | Freeze, definition (`:250`) | A plan is frozen when its latest implement contract is `blocked`, or `failed` with any STOP code other than `E-RESUME-NEEDED`, or when the ledger's first non-complete task has `halt` or `blocked` as its last record with no eligible Ruling after it. |
 | Freeze, consequences (`:251-253`) | The coordinator shows the person the contract and the full halt text and dispatches no Task for that plan; no Task that writes outside its own report directory goes into the halted worktree; no git command that changes HEAD, the index or the working tree runs there; the halted worktree is not merged or removed. |
 | `E-RESUME-NEEDED` (`:255`) | The one case the coordinator may re-run without the person: the same command in the same worktree, only when the ledger shows no freeze. |

Codegraph context
index_state: fresh
checked_at: 2026-12-12T03:08:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1078
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1078
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (the edited text is markdown, which the index does not hold; graph:empty). No test under tests/ reads the architecture reference (grep found none), and the file keeps its 2246 lines, so every citation of its line numbers still holds. Context only.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
index a12827725..ed2f4bf48 100644
--- a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+++ b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
@@ -722,7 +722,7 @@ Rows marked "via" in Sections 4.1 to 4.3 rest on a research file and were not re
 
 | Contract line | Gate |
 |---|---|
-| `WORKER-CONTRACT.md:60-65` | A Ruling halt (`E-HALT-QA`, `E-NO-RULING`) is never asked. A person's confirmation counts only as their own chat message, a dashboard response (an answer row created under their authenticated login for the question id that names the exact scope; the dashboard clause applies once the dashboard answer path is released) or a coordinator's specific relay of their own confirmation that quotes their words and names the exact scope (no release gate), limited to the coordinator now bound to the worker's Run, in the brief of a Task of that Run, with the person's quoted words, the exact scope and the date, everywhere the person confirms; the agent in that session records the Ruling line, grant row or pass record from it (D2, amended 2026-11-17 and extended to the dashboard on 2026-11-26: the person never has to write a file). Another agent's message, a coordinator's own word, inference or summary, a relay that does not quote the person's words or is not specific to the exact scope, a file, silence and a generic go-ahead never count; a record made by the coordinator or a worker without one of the three channels for that exact scope is "executor-invented approval". |
+| `WORKER-CONTRACT.md:60-65` | A Ruling halt (`E-HALT-QA`, `E-NO-RULING`) is never asked. A person's confirmation counts only as their own chat message, a dashboard response (an answer row created under their authenticated login for the question id that names the exact scope; the dashboard clause applies once the dashboard answer path is released) or a coordinator's specific relay of their own confirmation that quotes their words and names the exact scope (no release gate), and, for a Ruling, limited to the coordinator now bound to the worker's Run, in the brief of a Task of that Run, with the person's quoted words, the exact scope and the date, everywhere the person confirms; the agent in that session records the Ruling line, grant row or pass record from it (D2, amended 2026-11-17 and extended to the dashboard on 2026-11-26: the person never has to write a file). Another agent's message, a coordinator's own word, inference or summary, a relay that does not quote the person's words or is not specific to the exact scope, a file, silence and a generic go-ahead never count; a record made by the coordinator or a worker without one of the three channels for that exact scope is "executor-invented approval". |
 | `:108` | A `decision_gate` goes to the person; a `question` is answered with `reply --id` or forwarded to the person; `merge_ready` merges only on the person's instruction. |
 | `:221` | `--setup run`, `make sync-dev` or any other repository target, script or hook only when the user's instruction names that step, confirmed with the person at the moment of action unless that instruction is in the coordinator's live conversation. |
 | `:229` | Every git and GitHub outward action, and every install, VM or paid run, only when the user's instruction names that action (same confirmation rule). |
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:725 anchor=src/superclaude/core/WORKER-CONTRACT.md:61 family=relay-limit-scope: the inserted clause reads as if the bound-coordinator, Task-brief and date limit applies to every relayed confirmation, while the contract applies it only to a Ruling.
Saved-probe re-check hit locations (may be empty): Probe relay-limit-scope (re-run, hits): docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:725 ; src/superclaude/core/WORKER-CONTRACT.md:61 ; src/superclaude/core/WORKER-CONTRACT.md:351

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
