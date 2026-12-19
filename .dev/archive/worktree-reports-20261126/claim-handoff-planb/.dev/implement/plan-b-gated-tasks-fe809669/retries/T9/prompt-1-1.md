771c61712e88b027eba28b6bc6823fc79e3b00c2
Review one task for spec compliance.

Task brief: ## Task 9: Add the issue-pipeline duties to the coordinator rules

Depends on: Task 3, Task 6, Task 7, Task 20

Edit `src/superclaude/core/WORKER-CONTRACT.md` section 4 and its pin test `tests/skills/test_worker_contract.py`; run `make sync-dev` and stage only the `src/` side. Add a subsection "Issue pipeline duties" stating, in the contract's style: adopt a claimed issue from sources that exist after a `--pipeline none` claim, which writes no `worktree.json` and creates no worktree (`refs/claim.md:93`): the watcher store's `claimed` entry in `dispatch.json`, read-only, and `.dev/issues/<N>/issue-summary.md` and `next-steps.md` in the checkout that ran the claim; take the per-issue reservation by creating the adoption row (Task 3) before `worker-start`, mark it `started` with the Dispatch id when `worker-start` returns ready and `uncertain` when it does not, and never start again for an `uncertain` row (settle it by reading `worker-list`); create the plan-hash approval row only when the worker's `ask` carries the plan hash; run the existing `orca_worktree.py worktree` step from the installed skill and then `worker-start --worktree path:<exact path> --agent claude --spec <Task 7 brief>`; read the worker's `ask`, post the plan reply with the hash and file list and mention the assignee, then read GitHub through `stage-status` at each gate or wake; on approval write the row, then `reply` with `approved <record-id> plan-sha256=<hash>`, then mirror the label and Status; mark the row from the worker's ack. It adds to the never-list: never tell a worker to pass its plan boundary without a row, never act on a Status move alone, never relaunch a dead worker by itself, never post an issue write without the issue's grant row. It does not add any exception to "never answer a person prompt", because route B needs none. It also extends the `Worktree:` slot of the brief template in section 5 (WORKER-CONTRACT.md line 308, inside the template block of lines 302-311), which today allows only the shared feature worktree or `new-child`, to allow `path:<existing worktree>`, a form section 4 already uses for resume Tasks (line 280).

Start condition: waits on the recorded first live test (Task 20) showing the `ask` and `reply` round trip, and on a coordinator existing.

Acceptance criteria:
- T9.AC1: WORKER-CONTRACT.md has the new subsection and the new never-list lines, and no line that permits typing into a worker's prompt.
- T9.AC2: The adoption sentence names only sources that exist after a `--pipeline none` claim, and a pin test in tests/skills/test_worker_contract.py fails if `worktree.json` is named as an adoption source; the `Worktree:` slot at line 308 allows `path:<existing worktree>` and Task 7's template test still passes against it.
- T9.AC3: `uv run pytest tests/skills/test_worker_contract.py -v` passes with new pins for the subsection heading and for the sentence that route B adds no exception.
- T9.AC4: `make verify-sync` passes and `git status` shows no staged `.claude/` path.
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
Start sha: 771c61712e88b027eba28b6bc6823fc79e3b00c2
Diff against the start snapshot (git diff 771c61712e88b027eba28b6bc6823fc79e3b00c2 4365942f14bff6590af0816a5e6d72ebe1b2ec9f, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T05:53:42Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents of changed text are only the two tests files in the diff.
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index ff830402c..c2031b413 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -287,6 +287,17 @@ For N input Tasks feeding one merge Task (for example N `/sc:troubleshoot` worke
 
 The coordinator keeps watching its Run until every Task it created is settled and every result has been inspected and its admission or rejection recorded. It never stops watching on its own. When a wait on Orca expires, the coordinator re-arms it. On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts. `/sc:sweep` is an added read: it does not replace that sweep, it is not a second pass, and it does not update heartbeat records or run the `worktree ps --agent-wait` listing. Its own reads are not L1 probes and do not count against the L1 cap; the coordinator's own L1 probes stay limited to workers a trigger fired for. The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler. The `/sc:sweep` classes follow WC-10: only Orca's stall proofs make a worker stalled; anything else it cannot prove is could not determine. A missing heartbeat is absence, never death. The coordinator escalates to the person, and does not act alone, on: a failed or blocked result it cannot retry under WC-6, a partial result it judges unusable, a third brief-guard refusal, a ready Task it did not create, needing ownership review, a frozen plan, and a fan-in with fewer than 2 admitted inputs. Person-started sessions appear in the report, observed from transcripts and ccsession files; they are never messaged. The `/sc:sweep` report is a dated local file; it is never posted. `/sc:sweep` recommends nothing: no stop, retry, release, merge or removal. The coordinator decides and performs any action under those rules. The coordinator records each admission or rejection in its run notes; `/sc:sweep` does not observe them.
 
+### Issue pipeline duties
+
+These duties apply only to an issue that the issue watcher claimed with `/sc:issue --claim <N> --pipeline none` and that this coordinator now owns. One person-opened coordinator owns every watcher-claimed issue on the host; nothing starts while it is down. The CLI verbs named here are the `superclaude issue-pipeline` group.
+
+- **Adopt from sources that exist after a `--pipeline none` claim.** Such a claim creates no worktree and writes no worktree record, so the coordinator reads only the watcher store's `claimed` entry in `dispatch.json` (read-only) and `.dev/issues/<N>/issue-summary.md` and `next-steps.md` in the checkout that ran the claim.
+- **Reserve before starting.** Create the adoption row (`adopt-create`) before `worker-start`; only a `created` result may start a worker. Mark the row `started` with the Dispatch id (`adopt-mark`) when `worker-start` returns ready, and `uncertain` when it does not. Never start again for an `uncertain` row: settle it by reading `worker-list`.
+- **Worktree, then worker.** Run the existing worktree step of the installed `sc-issue-protocol` skill (the script orca_worktree.py, subcommand worktree, with `--repo <R> --number <N> --base origin/<B> --source <the claim's issue folder>`), which creates or reuses the worktree with no agent, then run `worker-start --worktree path:<exact path it printed> --agent claude --spec <the worker brief for the issue>` straight after it.
+- **Plan approval.** The worker asks once with the plan path, file list and plan hash. Post the plan reply with the hash and file list and mention the assignee, then read GitHub through `stage-status` at each gate or wake. Create the plan-hash approval row (`record-create`) only when the worker's `ask` carries the plan hash. On approval write the row, then `reply` with `approved <record-id> plan-sha256=<hash>`, then mirror the label and Status; mark the row `instructed` and then, from the worker's ack, `acked` (`record-mark`).
+- **Route B adds no exception to "never answer a person prompt".** The worker's plan boundary is crossed by the reply to its own `ask`, which is not a person prompt, so the coordinator types nothing into a worker's terminal for this flow.
+- **Never:** tell a worker to pass its plan boundary without an approval row; act on a Status move alone; relaunch a dead worker by itself (WC-6 and the person decide); post an issue write without that issue's grant row.
+
 ### Worked example: gate hit, answer, new Task
 
 1. Task T1 brief, in the brief layout above: the guard line, `On a blocked gate: report blocked`, then `Command: /sc:tdd "auth" --unattended --output .dev/tdd/auth-1/tdd.md --report-dir .dev/tdd/auth-1/`.
@@ -305,7 +316,7 @@ Chain: run every Command: line in one turn without stopping between them (WC-14)
 On a blocked gate: report blocked
 Local commit: not authorized
 Report directory: <directory unique to this Task>
-Worktree: <shared feature worktree | child worktree created by Orca with worker-start --worktree new-child --base-branch <feature branch> --setup <skip | run (only when named in the user's instruction)>>
+Worktree: <shared feature worktree | child worktree created by Orca with worker-start --worktree new-child --base-branch <feature branch> --setup <skip | run (only when named in the user's instruction)> | path:<existing worktree>>
 Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
 Command: /sc:<name> <arguments> --unattended <report-directory-flag> <other flags this command's brief rule requires>
 ```
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 3ecff0dc6..eb75a60ed 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -420,6 +420,23 @@ RULE_PHRASES = {
             "A refusal is report-only: the worker never installs or refreshes a command copy and never rewrites its own brief",
         ],
     ),
+    "issue-pipeline-duties": (
+        None,
+        [
+            "### Issue pipeline duties",
+            'Route B adds no exception to "never answer a person prompt"',
+            "only a `created` result may start a worker",
+            "Never start again for an `uncertain` row",
+            "worker-start --worktree path:<exact path it printed>",
+            "Create the plan-hash approval row (`record-create`) only when the worker's `ask` carries the plan hash",
+            "act on a Status move alone",
+            "post an issue write without that issue's grant row",
+        ],
+    ),
+    "brief-worktree-path-slot": (
+        None,
+        ["| path:<existing worktree>>"],
+    ),
 }
 
 GUARD_LINE = (
@@ -3315,3 +3332,38 @@ def test_audit_fails_on_unclassified_write_verb(tmp_path, monkeypatch):
     ]
     with pytest.raises(AssertionError, match="unclassified"):
         _check_all_classified()
+
+
+# --- Issue pipeline duties (Plan B Task 9) -----------------------------------
+
+
+def _adoption_bullet(text: str) -> str:
+    bullets = [ln for ln in text.splitlines() if ln.startswith("- **Adopt from sources")]
+    assert len(bullets) == 1, "expected one adoption bullet"
+    return bullets[0]
+
+
+def _check_adoption_sources(text: str) -> None:
+    bullet = _adoption_bullet(text)
+    assert "worktree.json" not in bullet, "adoption names worktree.json as a source"
+    assert "dispatch.json" in bullet
+    assert ".dev/issues/<N>/issue-summary.md" in bullet
+
+
+def test_adoption_names_only_sources_that_exist_after_pipeline_none():
+    _check_adoption_sources(_contract())
+
+
+def test_adoption_check_fails_when_worktree_json_is_named(tmp_path, monkeypatch):
+    text = _contract().replace(
+        "writes no worktree record", "writes no `worktree.json`, but read `worktree.json`"
+    )
+    _patched_copy(tmp_path, monkeypatch, text)
+    with pytest.raises(AssertionError):
+        _check_adoption_sources(_contract())
+
+
+def test_issue_pipeline_duties_allow_no_typing_into_a_worker_prompt():
+    section = _contract().split("### Issue pipeline duties", 1)[1].split("\n### ", 1)[0]
+    assert "terminal send" not in section
+    assert "types nothing into a worker's terminal" in section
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
