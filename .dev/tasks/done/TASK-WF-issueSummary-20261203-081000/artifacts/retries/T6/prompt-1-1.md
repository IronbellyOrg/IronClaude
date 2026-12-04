ff8d1e934788269f245200d22dd4e1dffc42e849
Review one task for spec compliance.

Task brief: ## Task 6: Replace the relaunch sentence in four places

Replace the sentence that says moving the Status back relaunches a claimed issue with the one-line text of design spec section 6.3 (R-T1 of `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md`) in `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` (line 27), `src/superclaude/core/WORKER-CONTRACT.md` (line 395, the last sentence of the Continuation text; the first check wrongly said it was clean), and `docs/designs/issue-watcher-status-pipelines.md` (lines 81 and 95). Update the pinned tests, found by the text they assert (line numbers drift): in `tests/issue_pipeline/test_brief.py` the `Relaunch:` fixture line and the assertion `"move the Status back" in relaunch[0]` (about lines 30 and 317), and in `tests/skills/test_worker_contract.py` the assertion `"needs the owner to move the Status back to an allowed value" in duties` (about line 4438) plus any other test that reads the old sentence (grep the tests folder for `move the Status back`). Add a test that the phrase "move the Status back to an allowed value" appears in none of the four files.

Acceptance criteria:
T6.AC1: `grep -rn "move the Status back to an allowed value" src docs` finds nothing in the four files.
T6.AC2: The new absence test fails if the phrase is put back in any one of the four files.
T6.AC3: `uv run pytest tests/issue_pipeline/test_brief.py tests/skills/test_worker_contract.py` passes.
Global constraints: ## Constraints
- Design spec: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` is the authority for wording and behavior; its section numbers are cited per task. `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` is secondary context (R-D1 Full sentence, R-T1 relaunch line).
- No change to `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py`, the `END_STATUS` and `STAGE_MOVES` tables, or `orca_worktree.py`.
- Edit installed primitives at their source under `src/superclaude/` (never `.claude/`), then run `make sync-dev`. Never stage anything under `.claude/`. Primitives must not name `src/superclaude/...` paths for another primitive to read.
- Full Submit through the coordinator stays refused until amendment A5, and the ship gate is not changed. The five other out-of-date sentences go to issue 774 and are not touched here.
- The two UNVERIFIED items of the source (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED; no text may call Full verified end to end.
- Use `uv run` for every Python command. Make no commit, push or pull request in this plan; the submit step belongs to the caller.
Start sha: ff8d1e934788269f245200d22dd4e1dffc42e849
Diff against the start snapshot: ### src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
diff --git aa/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
index ad025d609..e7d810faa 100644
--- aa/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
+++ b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
@@ -24,7 +24,7 @@ Report directory: .dev/issues/{N}/worker-{STAGE}
 Worktree: path:<existing worktree>
 Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
 Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.
-Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value.
+Relaunch: for this already claimed issue, In review and every Status other than Implement start no new watcher claim. At Implement, level none is skipped before re-arm; otherwise an approver's move can re-arm the claim only when the watcher's last observed Status was Backlog, Ready or In review and no newer coordinator advance marker blocks it; re-arm does not guarantee a worker start. After a person's recorded move out of In review to Research, Spec, Plan or Debug, the coordinator sends that stage's command into this existing session only after a fresh claim-status read confirms eligibility and the agent is live with an idle, empty prompt; a dead agent is not relaunched and a person decides. A move to Ready, Backlog, In progress or Done starts nothing for this claim.
 [marker]
 Launch marker: [sc-launch:v1:{NONCE}]
 [handoff]

### src/superclaude/core/WORKER-CONTRACT.md
diff --git aa/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index af2556a05..57507f5ef 100644
--- aa/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -392,7 +392,7 @@ Rule WC-18 (peer coordinator question, read-only) applies to every duty listed i
 These duties apply only to an issue that the issue watcher claimed with `/sc:issue --claim <N> --pipeline <level> --stage <stage>` (any level), or, for a claim of a Ready issue, with `/sc:issue --claim <N> --pipeline <level>` and no `--stage`, and that this coordinator now owns. Each project (repository) has one coordinator, and that coordinator owns every watcher-claimed issue of its project; nothing starts for a project while its coordinator is down. The CLI verbs named here are the `superclaude issue-pipeline` group.
 
 - **Adopt from sources that exist after a `--pipeline none` claim.** Such a claim creates no worktree and writes no worktree record, so the coordinator reads only the watcher store's `claimed` entry in `dispatch.json` (read-only) and `.dev/issues/<N>/issue-summary.md` and `next-steps.md` in the checkout that ran the claim. The claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`. The coordinator never trusts a Status it remembers: it rereads the Project item itself with a read-only Project read at each gate. For every step except the plan-hash approval of the existing plan boundary, the read of approval, assignment, labels, edits since approval and the live Status is `superclaude issue-pipeline claim-status --repo <the issue's repo> <N>` (read-only; it refuses no Status, so an approved issue at In review is accepted with its Status printed as data); `stage-status` stays for the plan-hash approval only. Before `adopt-create`, run `superclaude issue-pipeline steps-check --next-steps <the checkout's next-steps.md> --stage <stage> --level none`, where `<stage>` is derived from the fresh `claim-status` live Status through the Status table below. A refusal is reported to the person; it does not stop the start, because the brief is built from that table and the chain written in the file is not run. No hash is stored at level `none`, so the file can change between the check and the start.
-- **Status to command (level `none` only).** By this table the coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it has `spec-route: brainstorm`; Plan runs `/sc:workflow` and stops before `/sc:implement` and `/task`; Debug runs `/sc:troubleshoot` without `--fix`. Implement at level `none` ends `implement_level_none` in the watcher and starts no worker, and no brief row exists for it. Backlog, In progress, In review and Done start nothing. Ready starts nothing at level `none` (the watcher ends it `ready_level_none`: a Pipeline is required); a Ready claim at the other levels carries no stage word in its prompt and is started through the Handoff duty below. Claims at the other levels (`worktree`, `full`, `full-submit`) are started by the coordinator through the Handoff duty below, from a handoff record the claim wrote; that agent runs the stage command from its launch prompt, and the brief for it is built with a `level` slot (the `launch` row), not with the table above. The end Status of every stage is In review. After the coordinator mirrors the Status or moves it to In review, the Project values have changed, so a relaunch needs the owner to move the Status back to an allowed value, because In review fails the project check.
+- **Status to command (level `none` only).** By this table the coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it has `spec-route: brainstorm`; Plan runs `/sc:workflow` and stops before `/sc:implement` and `/task`; Debug runs `/sc:troubleshoot` without `--fix`. Implement at level `none` ends `implement_level_none` in the watcher and starts no worker, and no brief row exists for it. Backlog, In progress, In review and Done start nothing. Ready starts nothing at level `none` (the watcher ends it `ready_level_none`: a Pipeline is required); a Ready claim at the other levels carries no stage word in its prompt and is started through the Handoff duty below. Claims at the other levels (`worktree`, `full`, `full-submit`) are started by the coordinator through the Handoff duty below, from a handoff record the claim wrote; that agent runs the stage command from its launch prompt, and the brief for it is built with a `level` slot (the `launch` row), not with the table above. The end Status of every stage is In review. For this already claimed issue, In review and every Status other than Implement start no new watcher claim. At Implement, level none is skipped before re-arm; otherwise an approver's move can re-arm the claim only when the watcher's last observed Status was Backlog, Ready or In review and no newer coordinator advance marker blocks it; re-arm does not guarantee a worker start. After a person's recorded move out of In review to Research, Spec, Plan or Debug, the coordinator sends that stage's command into this existing session only after a fresh `claim-status` read confirms eligibility and the agent is live with an idle, empty prompt; a dead agent is not relaunched and a person decides. A move to Ready, Backlog, In progress or Done starts nothing for this claim.
 - **Reserve before starting.** Create the adoption row (`adopt-create`) before `worker-start`; only a `created` result may start a worker. Mark the row `started` with the Dispatch id (`adopt-mark`) when `worker-start` returns ready, and `uncertain` when it does not. Never start again for an `uncertain` row: settle it by reading `worker-list`.
 - **Worktree, then worker.** Run the existing worktree step of the installed `sc-issue-protocol` skill (the script orca_worktree.py, subcommand worktree, with `--repo <R> --number <N> --base origin/<B> --source <the claim's issue folder>`), which creates or reuses the worktree without launching an agent of its own (it must copy the claim's issue folder in first), then run `worker-start --worktree path:<exact path it printed> --agent claude --spec <the worker brief for the issue>` straight after it, so the worker is that worktree's agent and the worktree is never left without one or used by anyone else.
 - **Worker settings.** For a claimed issue, the worktree step also writes a worker-only `.claude/settings.local.json` that is intended to switch Claude Code's prompt suggestions off in the worker started there; a live check has not yet confirmed the effect. It covers only worktrees that step prepared: a worker started in any other worktree, a worker already running and a person's own session are not covered. The input veto and the idle, empty prompt gates above apply unchanged: text after the prompt mark is never an empty prompt.

### docs/designs/issue-watcher-status-pipelines.md
diff --git aa/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index 5de210c81..64be882b8 100644
--- aa/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -78,7 +78,7 @@ The claim worker that writes `issue-summary.md` judges it, from the Complexity i
 
 ## 7. The worker brief (levels `none` only)
 
-`src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `brief.py` carry one row per allowed Status instead of one row per complexity. The brief's `Command:` line is the command of the Status (the table), built from a closed template; the issue number is a validated integer and the Status a closed set, so no issue text reaches the brief. The brief states that `In review` fails the project check, so after the coordinator's move to `In review` a relaunch needs the owner to move the Status back to an allowed value (section 9). `brief.py` keeps the closed-set checks and refuses a bad Status, issue number or nonce with a closed reason. The Debug row at `none` has no `--fix`.
+`src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `brief.py` carry one row per allowed Status instead of one row per complexity. The brief's `Command:` line is the command of the Status (the table), built from a closed template; the issue number is a validated integer and the Status a closed set, so no issue text reaches the brief. The brief carries one `Relaunch:` line: for this already claimed issue, In review and every Status other than Implement start no new watcher claim; at Implement, level none is skipped before re-arm, and otherwise an approver's move can re-arm the claim only when the watcher's last observed Status was Backlog, Ready or In review and no newer coordinator advance marker blocks it; after a person's recorded move out of In review to Research, Spec, Plan or Debug, the coordinator sends that stage's command into the existing session only after a fresh `claim-status` read confirms eligibility and the agent is live with an idle, empty prompt, and a dead agent is not relaunched (section 9). `brief.py` keeps the closed-set checks and refuses a bad Status, issue number or nonce with a closed reason. The Debug row at `none` has no `--fix`.
 
 ## 8. The approval record (decision 6, R19, R29, R35)
 
@@ -92,7 +92,7 @@ Only the coordinator writes to an issue, a label or a Project item, and only und
 - **Closed format of `result.md`.** Three lines, no free text: `outcome: succeeded|failed|blocked|partial`, `artifacts: <repo-relative paths, comma separated, may be empty>`, `pull_request: <number or none>`. The coordinator reads only these three keys; nothing else of the file is posted. The run id (the approval event id) is not in the file: the agent cannot know it and must not choose it, so the coordinator takes it from the issue's entry in `dispatch.json` (Task 10 amended this from four lines).
 - **The result comment.** One comment per run, carrying the per-run marker `<!-- sc:issue:result issue=<N> run=<approval_event_id> -->` and the outcome word, the artifact paths and the pull request number. The marker never contains the claim marker. The approval event id keys it, so a run started on a later approval has a different id; a marker already written by the coordinator's own login for the same run suppresses a second comment (idempotency).
 - **Only `succeeded` moves the Status**, with a compare-and-set that has two sets by run type: a stage run (the default, no `--began-at`) moves the Status only from `Research`, `Spec`, `Plan`, `Implement` or `Debug`, and a Ready run (`--began-at ready`, section 14.11) moves it only from `Ready` or `In progress`; outside the set of its run type, any other current Status (for example a person moved it to `Done`) posts the comment and returns `status_moved_by_person` without a move. A `failed`, `blocked` or `partial` outcome posts the comment only. The end Status comes from one table keyed by the allowed Status (all six, and `In progress`, end at `In review`), so an exception is a one-line change. For a Ready claim the coordinator passes `--began-at ready`; without that flag a person's move to Ready or In progress during one of the five stage runs is left alone. The read then write is not atomic; the module says so.
-- **Effect on the approval.** The coordinator's own comment never voids an approval (comments by the watcher's own login are skipped, `predicates.py` `unchanged_since`). Its move to `In review` no longer voids the approval (R36 withdrew R31, 2026-11-20); `In review` still fails `project_check`, so a relaunch needs the owner to move the Status back to an allowed value. The same holds for the coordinator's mirror of the Status at line 298 of the duties.
+- **Effect on the approval.** The coordinator's own comment never voids an approval (comments by the watcher's own login are skipped, `predicates.py` `unchanged_since`). Its move to `In review` no longer voids the approval (R36 withdrew R31, 2026-11-20); `In review` still fails `project_check`. For this already claimed issue, In review and every Status other than Implement start no new watcher claim; only an approver's move to Implement can re-arm it, and after a person's recorded move out of In review to Research, Spec, Plan or Debug the coordinator sends that stage's command into the existing session only after a fresh `claim-status` read confirms eligibility and the agent is live with an idle, empty prompt (a dead agent is not relaunched). The same holds for the coordinator's mirror of the Status at line 298 of the duties.
 
 ## 10. The Full Submit push rule (decision 8)
 

### tests/issue_pipeline/test_brief.py
diff --git aa/tests/issue_pipeline/test_brief.py b/tests/issue_pipeline/test_brief.py
index e2d4863b0..7aecc7a65 100644
--- aa/tests/issue_pipeline/test_brief.py
+++ b/tests/issue_pipeline/test_brief.py
@@ -27,7 +27,7 @@ Report directory: .dev/issues/452/worker-{stage}
 Worktree: path:<existing worktree>
 Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
 Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.
-Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value.
+Relaunch: for this already claimed issue, In review and every Status other than Implement start no new watcher claim. At Implement, level none is skipped before re-arm; otherwise an approver's move can re-arm the claim only when the watcher's last observed Status was Backlog, Ready or In review and no newer coordinator advance marker blocks it; re-arm does not guarantee a worker start. After a person's recorded move out of In review to Research, Spec, Plan or Debug, the coordinator sends that stage's command into this existing session only after a fresh claim-status read confirms eligibility and the agent is live with an idle, empty prompt; a dead agent is not relaunched and a person decides. A move to Ready, Backlog, In progress or Done starts nothing for this claim.
 """
 S = '"issue 452 @.dev/issues/452/issue-summary.md"'
 D = ".dev/issues/452"
@@ -310,16 +310,35 @@ def test_level_none_still_refuses_implement() -> None:
     assert err.value.reason == "bad-stage"
 
 
-def test_the_brief_says_a_relaunch_needs_the_status_moved_back() -> None:
+def test_the_brief_states_the_relaunch_rules_of_an_already_claimed_issue() -> None:
     lines = brief.build(452, "plan").splitlines()
     relaunch = [line for line in lines if line.startswith("Relaunch:")]
     assert len(relaunch) == 1
-    assert "In review" in relaunch[0] and "move the Status back" in relaunch[0]
-    assert lines.index(relaunch[0]) < next(
-        i for i, line in enumerate(lines) if line.startswith("Command:")
+    line = relaunch[0]
+    assert "In review" in line
+    assert "every Status other than Implement start no new watcher claim" in line
+    assert "level none is skipped before re-arm" in line
+    assert "re-arm does not guarantee a worker start" in line
+    assert "fresh claim-status read" in line and "idle, empty prompt" in line
+    assert "a dead agent is not relaunched" in line
+    assert lines.index(line) < next(
+        i for i, ln in enumerate(lines) if ln.startswith("Command:")
     )
 
 
+def test_the_old_relaunch_sentence_is_in_none_of_the_four_places() -> None:
+    old = "move the Status back to an allowed value"
+    for path in (
+        TEMPLATE,
+        CONTRACT,
+        ROOT / "docs/designs/issue-watcher-status-pipelines.md",
+    ):
+        assert old not in path.read_text(encoding="utf-8"), path.name
+    # the second copy in the design file and the tests that once pinned the sentence
+    design = (ROOT / "docs/designs/issue-watcher-status-pipelines.md").read_text()
+    assert design.count("Relaunch") >= 1 and "needs the owner to move" not in design
+
+
 def test_fixed_lines_equal_the_contract_template_word_for_word() -> None:
     contract = CONTRACT.read_text()
     block = (

### tests/skills/test_worker_contract.py
diff --git aa/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 1f1380dab..e1aee8783 100644
--- aa/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4435,7 +4435,12 @@ def test_the_duties_name_the_status_to_command_table_and_the_brief_at_level_none
     assert "no brief has a level slot" not in duties
     assert "the coordinator starts no worker for them" not in duties
     assert "through the Handoff duty below" in duties
-    assert "needs the owner to move the Status back to an allowed value" in duties
+    assert "needs the owner to move the Status back to an allowed value" not in duties
+    assert (
+        "For this already claimed issue, In review and every Status other than Implement start no new watcher claim"
+        in duties
+    )
+    assert "a dead agent is not relaunched and a person decides" in duties
 
 
 def test_the_duties_read_the_status_through_stage_status_with_the_issues_repo():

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
