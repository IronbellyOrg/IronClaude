78491c1c93edde3b363237ad91acbe00dd39ae0c
Review one task for spec compliance.

Task brief: ## Task 13: Write the G2 design note for the governed worker

Depends on: Task 20

Create `docs/designs/issue-pipeline-guard-g2.md`. It states the two collisions measured in ./artifacts/validation.md and chooses the release route (Q38 is answered: the default stands, so no route is chosen before this note). Collision one: `launch-level-guard.sh` blocks every `orca` command except a short read-only list (lines 458-478), so a bound worker cannot run `orchestration send` or `ask`. Collision two: the guard lifts its blocks only on a typed user prompt `approved` or `/sc:implement` (lines 347-364), while B's approval arrives as the result of the worker's `ask`. The note works out how a worker is bound (a `[sc-launch:v1:<nonce>]` marker in its Task spec matches the guard's strict marker rule at line 318, with a `pending/<nonce>` file the coordinator creates) and how a coordinator approval releases it (route A: the coordinator writes the session's `.ok` file after recording the approval, which needs the worker's session id and is UNVERIFIED; route B: a signed approval file the guard reads). It lists the facts to measure before choosing.

The note also decides the address a bound worker may send to. Letting a bound worker run `orchestration send` and `ask` would otherwise let it message another worker or every worker (`@all`). The note chooses a coordinator-only address: the allow-list admits `orchestration send` and `ask` only when the command either has no `--to` (the coordinator is the default recipient for heartbeat, status and `worker_done`) or names the run's own coordinator address (`run:<id>`, used for blockers), and refuses `--to dispatch:<other>` and `@all`. If the first live test shows the guard cannot check the address (the address forms are UNVERIFIED), the note instead states the residual risk in one paragraph: a bound worker could message another worker, and the coordinator treats any message it did not ask for as untrusted data.

Start condition: can be written once the recorded first live test (Task 20) has shown how a worker's session id can be found.

Acceptance criteria:
- T13.AC1: The note names both routes with the exact guard lines each changes, the facts to measure, the tests it would add, and a recommendation.
- T13.AC2: The note states the coordinator-only address rule (or the residual risk) in words that Task 14 turns into a test.
- T13.AC3: It states that the guard is a security hook and that any change needs its own independent review before merge.
Global constraints: 
- Plan only. This is Plan B of two; Plan A (package `TASK-WF-planDecision6BFo-20261114-174909`) holds Tasks 16, 1, 2, 8, 3 to 7 and 19. The owner decisions are answered in Plan A Task 19; what stays open are facts the first live test must measure (Plan A Task 8). Task numbers are stable across both plans, so they are not contiguous here.
- File order is the gate. `/sc:implement` runs items in file order and ignores `Depends on` and `Start condition` text, so Task 20 (the owner-run gate: the first live test run and recorded in docs/designs/issue-pipeline-fu1.md) comes first and no later item runs before the owner has recorded it. This file has no managed-plan front matter on purpose, so `/sc:implement` cannot run it as a managed plan; run it only on the owner's separate go (it is already in its own package, so Plan A's archive does not touch it). A `Depends on` line names only a task earlier in this file or a task of Plan A. No push, PR, GitHub write or Orca write verb is authorized by this plan.
- Rebase first. This plan was written on base 0406ef5b0. origin/master is now d4d1662a8 and already holds PR #539 (sweep) and PR #548 (the D2 "claim-only" superseded note in docs/designs/issue-watcher.md). Every task below starts from a worktree based on current origin/master.
- Evidence for every factual claim is in ./artifacts/validation.md (read-only measurements, file and line citations, and what is UNVERIFIED). Real code locations are in ./artifacts/codegraph-grounding.md.
- Chosen claim-side change: B1b, the watcher claims with `--pipeline none` and the coordinator runs the existing `orca_worktree.py worktree` step, then `worker-start --worktree path:<that worktree>`. The owner confirmed it on 2026-11-14 and again on 2026-11-15 (Q35 = B1b; the first reply wrote "Q53 b1b" next to "2. Approved", read as Q35). B2, a new claim level, is not built.
- Owner answers: see Plan A Task 19.
- Owner decision Q34 (2026-11-14): the plan-writing worker runs without the launch-level guard (G1) for ONE test issue only. The written acceptance must cover the loss of the guard itself (no block on commit, push, merge, GitHub writes or /sc:implement), the owner writes that issue's text, and it is not stretched from the Decision 1 acceptance of permission checks off. Before any other issue runs through this flow, the guard is changed (G2, Tasks 13 to 15 of this file).
- Accepted earlier and carried here: only the coordinator tells the worker to proceed; one person-opened coordinator owns all watcher-claimed issues on this host with a lock per issue; nothing starts while the coordinator is down; one grant row per pipeline issue; one GitHub login on this host means an agent could apply the approval label or post the approval comment (Decision 4, accepted).
- New code goes in a new package `src/superclaude/cli/issue_pipeline/` and tests in `tests/issue_pipeline/`. The tests in tests/issue_watch/test_module_boundaries.py pin what each issue_watch module may import, and tests/issue_watch/test_no_text.py forbids a gh call that asks for comment text, so issue_pipeline imports from issue_watch and never the reverse.
- Never edit `.claude/` mirrors; edit `src/superclaude/` and run `make sync-dev`. Always stage `.dev/tasks` and the `src/` changes, never `.claude/`; commit only when the owner asks.
- The merged requirements file in the brainstorm folder is not edited by any task; Plan A Task 19 writes the change list for it inside this package.
- Every command is run with `uv run`.
Start sha: 78491c1c93edde3b363237ad91acbe00dd39ae0c
Diff against the start snapshot (git diff 78491c1c93edde3b363237ad91acbe00dd39ae0c ed2c4a520edd5f49bc132f8b4c60fa8278882360, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T05:53:42Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Q2b: as in the first review.
diff --git a/docs/designs/issue-pipeline-guard-g2.md b/docs/designs/issue-pipeline-guard-g2.md
new file mode 100644
index 000000000..063b35ae5
--- /dev/null
+++ b/docs/designs/issue-pipeline-guard-g2.md
@@ -0,0 +1,49 @@
+# Issue pipeline guard G2: letting a bound worker ask and be released
+
+**Status:** design note, written 2026-11-17 for Plan B Task 13. No code is changed by this note. Task 14 builds what it chooses.
+
+**This note concerns a security hook.** `src/superclaude/hooks/scripts/launch-level-guard.sh` is a security control. Any change to it (and to its plugin copy `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, which a test requires to be byte-identical) needs its own independent review before it merges, separate from the review of this note.
+
+## 1. Why G2 exists
+
+Under the coordinator handoff (Plan B) the plan-writing worker is started by a coordinator, not launched by the claim script. For the one first test issue the owner accepted that this worker runs without the launch-level guard (G1; recorded in `docs/designs/issue-pipeline-fu1.md`). Before any other issue runs through the flow, the worker must be bound to the guard (G2). Binding a worker exposes two collisions between the guard and the handoff. Both were measured against the live guard on base a98541153.
+
+## 2. The two collisions (live source)
+
+1. **A bound session cannot use the Orca verbs a worker needs.** Any `orca` word is classed ESCAPE (blocked) unless it is one of a short read-only list: `status`, `help`, `--version`, `worktree current|list|show`, `terminal list|show|read` (`launch-level-guard.sh:471-472`) and `orchestration check|inbox|run-current|task-list|worker-show` (`:473`); everything else, `--help` and `-h` aside, adds ESCAPE (`:474`). `orchestration send` (heartbeat, ack, `worker_done`, escalation) and `orchestration ask` are not on the list, so a bound worker could not heartbeat, ask or finish.
+2. **The guard lifts its blocks only on a typed user prompt, and route B's approval is not one.** A bound session at the worktree level is released only when the first line of a user prompt, leading whitespace removed, starts `/sc:implement`, `/sc:task` or `/task` as a whole word (`:347-351`); the release is a no-replace create of the session's `.ok` file (`:352-359`), which later reads as level `WA` (`:270-271`). The Plan B source text says the release word is `approved`; the live guard no longer accepts a plain `approved` (it was removed by PR #583), so only the three command forms release. Under the handoff the approval arrives as the result of the worker's own `ask`, so the guard never sees a user prompt and never writes `.ok`.
+
+## 3. How a worker is bound
+
+A worker is bound by the strict launch marker: its first prompt carries `[sc-launch:v1:<32 hex>]` (`:318-319`), and a matching `pending/<nonce>` record exists in the store `~/.claude/state/launch-level/pending/` (`:331-336`). One rename wins the nonce (`:372-376`) and a regular `sessions/<session id>` file appears (`:377-384`). The coordinator creates the `pending` record through the `pending` subcommand Task 15 adds to `orca_worktree.py` (it exposes the existing `publish_pending`), and Task 15 puts the marker line into the brief. A worker whose prompt carries no marker is never bound (`:363-365`). Task 14's hook tests bind their test worker the same way, with a prompt that holds the marker and a pending record written by the test.
+
+## 4. How a coordinator approval releases a bound worker
+
+**Route A: the coordinator writes the worker's `.ok` file.** After the coordinator records the approval row and before it replies to the worker's `ask`, it creates `sessions/<worker session id>.ok` in the store, the file the guard already reads (`:270`). No new release logic is added to the guard. The worker cannot do this itself: a command that names the store path is TAMPER and is blocked for a bound session (`:703`, `LL-TAMPER`). The coordinator's own session is ordinary (not bound), so it can write. **Guard lines changed by route A:** only the `orca` allow-list at `launch-level-guard.sh:471-474` (the `orchestration send` and `ask` entries and the address check of section 5); the release itself changes no guard line, because `:270-271` already read the `.ok` file, and a coordinator-side helper writes it. What route A needs is the worker's session id. How the coordinator learns it is UNVERIFIED: the first live test did not try it (`docs/designs/issue-pipeline-fu1.md`, precondition f).
+
+**Route B: a signed approval file the guard reads.** The coordinator writes a file that carries the issue, the plan hash and a signature, and the guard verifies it before it releases. This adds key handling and a new parsing path inside the security hook, and it still needs the worker's session id to know which session to release. **Guard lines changed by route B:** the same allow-list lines `:471-474` as route A; the release branch `:347-361`, which would gain a case that reads and verifies the signed file instead of (or besides) the `/sc:implement`, `/sc:task` and `/task` first-line test; the level read `:270-271`, which would accept a verified approval as level `WA`; and a new signature-verification block.
+
+**Recommendation: route A**, because it reuses the release the guard already has and adds no new release code to the hook; the only guard change is the allow-list and the address check of section 5. Route B is kept only if the facts below show that a session id cannot be found reliably.
+
+## 5. The address a bound worker may send to
+
+Letting a bound worker run `orchestration send` and `ask` would otherwise let it message another worker or every worker. Orca's own help (`orca orchestration send --help`, 2026-11-17) lists the address forms `run:<id>`, `dispatch:<id>`, a legacy handle and the groups `@all`, `@idle` and `@worktree:<id>`; it says that from an active Dispatch an omitted recipient defaults to the owning Run mailbox, and that `heartbeat` and `worker_done` cannot target groups. `ask` takes only `--to <run:id>`.
+
+**The coordinator-only address rule (Task 14 turns this into tests):** the allow-list admits `orchestration send` and `orchestration ask` for a bound session only when the command has no `--to`, or its `--to` names `run:<id>`; a command with `--to dispatch:<anything>`, `--to @all`, any other group, a legacy handle or any other `--to` value is blocked as ESCAPE. Every other orca word stays blocked.
+
+If the first measurement below shows the guard cannot read the address reliably, Task 14 records the residual risk instead, in one paragraph in this note: a bound worker could message another worker, and the coordinator treats any message it did not ask for as untrusted data.
+
+## 6. Facts to measure before Task 14 chooses
+
+1. How the coordinator can read a worker's session id (the `sessions/<id>` file name, `worker-show`, a transcript or a ccsession file), and that it is the same id the guard uses. UNVERIFIED.
+2. That a worker's `orchestration send` and `ask` reach the guard with their full command text, `--to` and `--from` included, so the address can be read at all. UNVERIFIED.
+3. That an omitted `--to` really reaches the coordinator's Run mailbox for each verb the worker uses (`heartbeat`, `status` ack, `worker_done`, `escalation`, `ask`). The help text says so; it was not run against a bound worker.
+4. That a `.ok` file written by another session changes the bound worker's next `/sc:implement` from blocked to allowed, and that a forged write from the worker's own session is blocked as `LL-TAMPER`.
+
+## 7. What Task 14 adds (tests)
+
+- Hook tests that create the bound worker by the marker path (a prompt holding the marker, a pending record), never a hand-written `sessions/<id>` file.
+- One chain test on that worker: bound, `orchestration send` and `ask` allowed, `/sc:implement` blocked, release, `/sc:implement` allowed.
+- A bound worker may run `orchestration send` and `ask` to the coordinator address and is still blocked from `git push`, `gh pr create`, `/sc:implement` and every other orca verb.
+- Negative tests for the address rule of section 5: `--to dispatch:<other worker>` and `--to @all` are each blocked (or, if the residual risk is recorded instead, a test pins that paragraph).
+- A forged release from the worker's own session is blocked as `LL-TAMPER`; all existing launch-level cases and the byte-identity test of the plugin copy keep passing.
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/designs/issue-pipeline-guard-g2.md b/docs/designs/issue-pipeline-guard-g2.md
index 56321cdf4..063b35ae5 100644
--- a/docs/designs/issue-pipeline-guard-g2.md
+++ b/docs/designs/issue-pipeline-guard-g2.md
@@ -6,12 +6,12 @@
 
 ## 1. Why G2 exists
 
-Under the coordinator handoff (route B) the plan-writing worker is started by a coordinator, not launched by the claim script. For the one first test issue the owner accepted that this worker runs without the launch-level guard (G1; recorded in `docs/designs/issue-pipeline-fu1.md`). Before any other issue runs through the flow, the worker must be bound to the guard (G2). Binding a worker exposes two collisions between the guard and route B. Both were measured against the live guard on base a98541153.
+Under the coordinator handoff (Plan B) the plan-writing worker is started by a coordinator, not launched by the claim script. For the one first test issue the owner accepted that this worker runs without the launch-level guard (G1; recorded in `docs/designs/issue-pipeline-fu1.md`). Before any other issue runs through the flow, the worker must be bound to the guard (G2). Binding a worker exposes two collisions between the guard and the handoff. Both were measured against the live guard on base a98541153.
 
 ## 2. The two collisions (live source)
 
 1. **A bound session cannot use the Orca verbs a worker needs.** Any `orca` word is classed ESCAPE (blocked) unless it is one of a short read-only list: `status`, `help`, `--version`, `worktree current|list|show`, `terminal list|show|read` (`launch-level-guard.sh:471-472`) and `orchestration check|inbox|run-current|task-list|worker-show` (`:473`); everything else, `--help` and `-h` aside, adds ESCAPE (`:474`). `orchestration send` (heartbeat, ack, `worker_done`, escalation) and `orchestration ask` are not on the list, so a bound worker could not heartbeat, ask or finish.
-2. **The guard lifts its blocks only on a typed user prompt, and route B's approval is not one.** A bound session at the worktree level is released only when the first line of a user prompt, leading whitespace removed, starts `/sc:implement`, `/sc:task` or `/task` as a whole word (`:347-351`); the release is a no-replace create of the session's `.ok` file (`:352-359`), which later reads as level `WA` (`:270-271`). The Plan B source text says the release word is `approved`; the live guard no longer accepts a plain `approved` (it was removed by PR #583), so only the three command forms release. Under route B the approval arrives as the result of the worker's own `ask`, so the guard never sees a user prompt and never writes `.ok`.
+2. **The guard lifts its blocks only on a typed user prompt, and route B's approval is not one.** A bound session at the worktree level is released only when the first line of a user prompt, leading whitespace removed, starts `/sc:implement`, `/sc:task` or `/task` as a whole word (`:347-351`); the release is a no-replace create of the session's `.ok` file (`:352-359`), which later reads as level `WA` (`:270-271`). The Plan B source text says the release word is `approved`; the live guard no longer accepts a plain `approved` (it was removed by PR #583), so only the three command forms release. Under the handoff the approval arrives as the result of the worker's own `ask`, so the guard never sees a user prompt and never writes `.ok`.
 
 ## 3. How a worker is bound
 
@@ -19,9 +19,9 @@ A worker is bound by the strict launch marker: its first prompt carries `[sc-lau
 
 ## 4. How a coordinator approval releases a bound worker
 
-**Route A: the coordinator writes the worker's `.ok` file.** After the coordinator records the approval row and before it replies to the worker's `ask`, it creates `sessions/<worker session id>.ok` in the store, the file the guard already reads (`:270`). No new release logic is added to the guard. The worker cannot do this itself: a command that names the store path is TAMPER and is blocked for a bound session (`:703`, `LL-TAMPER`). The coordinator's own session is ordinary (not bound), so it can write. What route A needs is the worker's session id. How the coordinator learns it is UNVERIFIED: the first live test did not try it (`docs/designs/issue-pipeline-fu1.md`, precondition f).
+**Route A: the coordinator writes the worker's `.ok` file.** After the coordinator records the approval row and before it replies to the worker's `ask`, it creates `sessions/<worker session id>.ok` in the store, the file the guard already reads (`:270`). No new release logic is added to the guard. The worker cannot do this itself: a command that names the store path is TAMPER and is blocked for a bound session (`:703`, `LL-TAMPER`). The coordinator's own session is ordinary (not bound), so it can write. **Guard lines changed by route A:** only the `orca` allow-list at `launch-level-guard.sh:471-474` (the `orchestration send` and `ask` entries and the address check of section 5); the release itself changes no guard line, because `:270-271` already read the `.ok` file, and a coordinator-side helper writes it. What route A needs is the worker's session id. How the coordinator learns it is UNVERIFIED: the first live test did not try it (`docs/designs/issue-pipeline-fu1.md`, precondition f).
 
-**Route B: a signed approval file the guard reads.** The coordinator writes a file that carries the issue, the plan hash and a signature, and the guard verifies it before it releases. This adds key handling and a new parsing path inside the security hook, and it still needs the worker's session id to know which session to release.
+**Route B: a signed approval file the guard reads.** The coordinator writes a file that carries the issue, the plan hash and a signature, and the guard verifies it before it releases. This adds key handling and a new parsing path inside the security hook, and it still needs the worker's session id to know which session to release. **Guard lines changed by route B:** the same allow-list lines `:471-474` as route A; the release branch `:347-361`, which would gain a case that reads and verifies the signed file instead of (or besides) the `/sc:implement`, `/sc:task` and `/task` first-line test; the level read `:270-271`, which would accept a verified approval as level `WA`; and a new signature-verification block.
 
 **Recommendation: route A**, because it reuses the release the guard already has and adds no new release code to the hook; the only guard change is the allow-list and the address check of section 5. Route B is kept only if the facts below show that a session id cannot be found reliably.
 
Earlier blocking findings of this start (empty on the first review): 
F1.1 ac=T13.AC1 at=docs/designs/issue-pipeline-guard-g2.md:60-64 anchor="names both routes with the exact guard lines each changes" chk=y,n,n,n family=ac1-route-lines fix=add a Guard lines changed line to each route: neither route listed the guard lines it changes and route B named none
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
