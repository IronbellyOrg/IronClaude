b461eeb435a4038bf0f1eac20598c2ae3afe2424
Review one task for spec compliance.

Task brief: ## Task 5: Add the H2 and level-none sentences to the worker contract

Depends on: Task 2

In `src/superclaude/core/WORKER-CONTRACT.md` add the H2 sentence of design spec section 4.3 (run `steps-check` on the claim's copy of `next-steps.md` with the record's stage and level for every record; the printed `sha256` must equal the stored hash; a refusal or different hash is reported and nothing starts) beside the existing H2 hash comparison, and the level-none adoption sentence (before `adopt-create`, run `steps-check` with the stage from the fresh `claim-status` live Status and level `none`; a refusal is reported and does not stop the start). Extend `tests/skills/test_worker_contract.py` to assert H2 names `steps-check` and the sha256 comparison and that the level-none sentence is present.

Acceptance criteria:
T5.AC1: `WORKER-CONTRACT.md` contains both sentences, edited at `src/superclaude/core/`.
T5.AC2: `uv run pytest tests/skills/test_worker_contract.py` passes with the new assertions.
Global constraints: ## Constraints
- Design spec: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` is the authority for wording and behavior; its section numbers are cited per task. `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` is secondary context (R-D1 Full sentence, R-T1 relaunch line).
- No change to `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py`, the `END_STATUS` and `STAGE_MOVES` tables, or `orca_worktree.py`.
- Edit installed primitives at their source under `src/superclaude/` (never `.claude/`), then run `make sync-dev`. Never stage anything under `.claude/`. Primitives must not name `src/superclaude/...` paths for another primitive to read.
- Full Submit through the coordinator stays refused until amendment A5, and the ship gate is not changed. The five other out-of-date sentences go to issue 774 and are not touched here.
- The two UNVERIFIED items of the source (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED; no text may call Full verified end to end.
- Use `uv run` for every Python command. Make no commit, push or pull request in this plan; the submit step belongs to the caller.
Start sha: b461eeb435a4038bf0f1eac20598c2ae3afe2424
Diff against the start snapshot: ### src/superclaude/core/WORKER-CONTRACT.md
diff --git aa/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index a1446d991..af2556a05 100644
--- aa/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -391,14 +391,14 @@ Rule WC-18 (peer coordinator question, read-only) applies to every duty listed i
 
 These duties apply only to an issue that the issue watcher claimed with `/sc:issue --claim <N> --pipeline <level> --stage <stage>` (any level), or, for a claim of a Ready issue, with `/sc:issue --claim <N> --pipeline <level>` and no `--stage`, and that this coordinator now owns. Each project (repository) has one coordinator, and that coordinator owns every watcher-claimed issue of its project; nothing starts for a project while its coordinator is down. The CLI verbs named here are the `superclaude issue-pipeline` group.
 
-- **Adopt from sources that exist after a `--pipeline none` claim.** Such a claim creates no worktree and writes no worktree record, so the coordinator reads only the watcher store's `claimed` entry in `dispatch.json` (read-only) and `.dev/issues/<N>/issue-summary.md` and `next-steps.md` in the checkout that ran the claim. The claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`. The coordinator never trusts a Status it remembers: it rereads the Project item itself with a read-only Project read at each gate. For every step except the plan-hash approval of the existing plan boundary, the read of approval, assignment, labels, edits since approval and the live Status is `superclaude issue-pipeline claim-status --repo <the issue's repo> <N>` (read-only; it refuses no Status, so an approved issue at In review is accepted with its Status printed as data); `stage-status` stays for the plan-hash approval only.
+- **Adopt from sources that exist after a `--pipeline none` claim.** Such a claim creates no worktree and writes no worktree record, so the coordinator reads only the watcher store's `claimed` entry in `dispatch.json` (read-only) and `.dev/issues/<N>/issue-summary.md` and `next-steps.md` in the checkout that ran the claim. The claim's stage and level are the `Stage:` and `Level:` lines of `next-steps.md`. The coordinator never trusts a Status it remembers: it rereads the Project item itself with a read-only Project read at each gate. For every step except the plan-hash approval of the existing plan boundary, the read of approval, assignment, labels, edits since approval and the live Status is `superclaude issue-pipeline claim-status --repo <the issue's repo> <N>` (read-only; it refuses no Status, so an approved issue at In review is accepted with its Status printed as data); `stage-status` stays for the plan-hash approval only. Before `adopt-create`, run `superclaude issue-pipeline steps-check --next-steps <the checkout's next-steps.md> --stage <stage> --level none`, where `<stage>` is derived from the fresh `claim-status` live Status through the Status table below. A refusal is reported to the person; it does not stop the start, because the brief is built from that table and the chain written in the file is not run. No hash is stored at level `none`, so the file can change between the check and the start.
 - **Status to command (level `none` only).** By this table the coordinator starts a worker only for a `none` claim, and the brief it passes to `worker-start --spec` is built by `superclaude.cli.issue_pipeline.brief` with one row per Status: Research runs `/sc:research`; Spec runs `/sc:design` when `issue-summary.md` has `spec-route: design` and `/sc:brainstorm` (with `--handoff design`) when it has `spec-route: brainstorm`; Plan runs `/sc:workflow` and stops before `/sc:implement` and `/task`; Debug runs `/sc:troubleshoot` without `--fix`. Implement at level `none` ends `implement_level_none` in the watcher and starts no worker, and no brief row exists for it. Backlog, In progress, In review and Done start nothing. Ready starts nothing at level `none` (the watcher ends it `ready_level_none`: a Pipeline is required); a Ready claim at the other levels carries no stage word in its prompt and is started through the Handoff duty below. Claims at the other levels (`worktree`, `full`, `full-submit`) are started by the coordinator through the Handoff duty below, from a handoff record the claim wrote; that agent runs the stage command from its launch prompt, and the brief for it is built with a `level` slot (the `launch` row), not with the table above. The end Status of every stage is In review. After the coordinator mirrors the Status or moves it to In review, the Project values have changed, so a relaunch needs the owner to move the Status back to an allowed value, because In review fails the project check.
 - **Reserve before starting.** Create the adoption row (`adopt-create`) before `worker-start`; only a `created` result may start a worker. Mark the row `started` with the Dispatch id (`adopt-mark`) when `worker-start` returns ready, and `uncertain` when it does not. Never start again for an `uncertain` row: settle it by reading `worker-list`.
 - **Worktree, then worker.** Run the existing worktree step of the installed `sc-issue-protocol` skill (the script orca_worktree.py, subcommand worktree, with `--repo <R> --number <N> --base origin/<B> --source <the claim's issue folder>`), which creates or reuses the worktree without launching an agent of its own (it must copy the claim's issue folder in first), then run `worker-start --worktree path:<exact path it printed> --agent claude --spec <the worker brief for the issue>` straight after it, so the worker is that worktree's agent and the worktree is never left without one or used by anyone else.
 - **Worker settings.** For a claimed issue, the worktree step also writes a worker-only `.claude/settings.local.json` that is intended to switch Claude Code's prompt suggestions off in the worker started there; a live check has not yet confirmed the effect. It covers only worktrees that step prepared: a worker started in any other worktree, a worker already running and a person's own session are not covered. The input veto and the idle, empty prompt gates above apply unchanged: text after the prompt mark is never an empty prompt.
 - **Handoff duty (levels `worktree`, `full` and `full-submit`).** A claim at one of these levels starts no agent. It writes one JSON handoff record (`superclaude issue-pipeline handoff-create`) in the issue folder and ends. The coordinator then starts the one work agent, at each wake, for each issue whose handoff is not `settled`, after the `claim-status` read of step 1 of the Wake order. Every read of Orca in these steps is read-only. The steps run in this order, and a failed step stops the later ones:
   1. **H1 Discover.** Run `superclaude issue-pipeline handoff-show <the issue folder> --issue <N>` over the `.dev/issues/*/handoff/` folders of the checkout that ran the claim. It prints a list, because a worktree can have several attempts. Nothing found: nothing to do.
-  2. **H2 Validate.** A handoff that is already `cleaned-up` skips this step and goes straight to the settlement part of H10, because its worktree may be gone by then and settling must not wait for it. For any other state the record must have a known schema, closed enums, a mode of 0600, no symlink in its parents, a `worktree_path` that is a canonical Orca worktree of this repository, and an `outcome` equal to `ready`. Each `inputs` hash must equal the sha256 of the file now on disk: `handoff-show` prints the stored path and sha256 of `launch-prompt.md`, `next-steps.md` and `issue-summary.md`, and the coordinator hashes each of those files and compares. The hash covers the claim's copy of each file only; the worktree's own copy of the launch prompt is compared with the claim's at step H6, where `enforce` runs the same stale-prompt comparison as `launch` and a stale prompt refuses the start. A hash mismatch, a malformed record, or an `outcome` of `failed` or `blocked` is reported to the person and nothing starts. A person's decision to close such a handoff is `handoff-mark --to settled` (allowed from `handed-off` for those two outcomes only).
+  2. **H2 Validate.** A handoff that is already `cleaned-up` skips this step and goes straight to the settlement part of H10, because its worktree may be gone by then and settling must not wait for it. For any other state the record must have a known schema, closed enums, a mode of 0600, no symlink in its parents, a `worktree_path` that is a canonical Orca worktree of this repository, and an `outcome` equal to `ready`. Each `inputs` hash must equal the sha256 of the file now on disk: `handoff-show` prints the stored path and sha256 of `launch-prompt.md`, `next-steps.md` and `issue-summary.md`, and the coordinator hashes each of those files and compares. The hash covers the claim's copy of each file only; the worktree's own copy of the launch prompt is compared with the claim's at step H6, where `enforce` runs the same stale-prompt comparison as `launch` and a stale prompt refuses the start. For every record, also run `superclaude issue-pipeline steps-check --next-steps <the claim's copy of next-steps.md> --stage <the record's stage> --level <the record's level>`: the `sha256` it prints must equal the stored hash of `next-steps.md`, and a `refused:<reason>` is a refusal. The stage and level of every record H2 sees are real, because the coordinator adopts only issues the watcher claimed with `--stage`; a claim the watcher did not make is never adopted. The worktree's own copy of `next-steps.md` is not hashed. A hash mismatch, a different `steps-check` hash, a `steps-check` refusal, a malformed record, or an `outcome` of `failed` or `blocked` is reported to the person and nothing starts. A person's decision to close such a handoff is `handoff-mark --to settled` (allowed from `handed-off` for those two outcomes only).
   3. **H3 Eligibility.** Run `claim-status --repo <the issue's repo> <N>` (approval, assignment, labels, live Status). Read the watcher store's `claimed` entry (read-only), write its approval event into the handoff with `handoff-mark` (`approval_event_id`, a write without a state change), and refuse when the handoff `level` differs from the `Level:` line of the claim's `next-steps.md` in the issue folder (`full --submit` there is `full-submit` in the handoff); the watcher's entry keeps no pipeline value and `claim-status` prints none, so the claim's own file is the source. Level `full-submit` is refused here, before `adopt-create`, with `blocked:submit-not-authorized`, so a refusal leaves no adoption row; it stays refused until the owner approves amendment A5. Any mismatch: record the `error_code`, report it, start nothing.
   4. **H4 Count agents.** Run `orca terminal list --worktree path:<the worktree> --json` and `worker-list` (both read-only). The only agent allowed is the claim session. Recovery exception: when the handoff is already `start-reserved` or `coordinator-agent-started`, or an adoption row for it exists, an agent that `worker-list` shows as this handoff's own Dispatch (or the Dispatch the adoption row names) is not foreign, because the coordinator started it; skip H5 to H8 for that handoff and go to the H9 reconciliation (to H10 for a handoff already `coordinator-agent-started`; a handoff already `cleaned-up` runs only the settlement part of H10, that is `handoff-mark --to settled` when `complete` ran or the worktree is gone, and never H5 to H9, because a state is never moved backward). `blocked:foreign-agent` applies only to other agents. A plain first tab with no agent is recorded and not counted. A foreign agent session gives `blocked:foreign-agent`: report it and start nothing. Which worktree holds the claim session is an open fact (the claim is placed in the Coordinator worktree, while this count reads the issue worktree); this step does not decide it.
   5. **H5 Retire the claim session.** Close its terminal only under the closure clause below. Record the result with `handoff-mark --set cleanup.claim=<retired|already_gone|blocked>` as a write without a state change. When it cannot be proven, record `blocked` with its closed reason (`claim-handle-unknown`, `claim-not-idle` or `own-terminal`), report it once, and go on to H6.

### tests/skills/test_worker_contract.py
diff --git aa/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index b8b60ddf9..1f1380dab 100644
--- aa/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4445,6 +4445,30 @@ def test_the_duties_read_the_status_through_stage_status_with_the_issues_repo():
     assert "claim-status --repo <the issue's repo> <N>" in duties
 
 
+def test_h2_runs_steps_check_and_compares_its_sha256_with_the_stored_hash__i772():
+    duties = _duties()
+    h2 = duties[duties.index("**H2 Validate.**") :].split("\n", 1)[0]
+    assert "For every record, also run `superclaude issue-pipeline steps-check" in h2
+    assert "--stage <the record's stage> --level <the record's level>" in h2
+    assert "the `sha256` it prints must equal the stored hash of `next-steps.md`" in h2
+    assert "a `refused:<reason>` is a refusal" in h2
+    assert "a different `steps-check` hash, a `steps-check` refusal" in h2
+    assert "is reported to the person and nothing starts" in h2
+    # no flag or marker: only watcher stage claims are adopted, so the stage is real
+    assert "the coordinator adopts only issues the watcher claimed with `--stage`" in h2
+    assert "The worktree's own copy of `next-steps.md` is not hashed" in h2
+
+
+def test_level_none_adoption_reports_a_steps_check_refusal_and_goes_on__i772():
+    duties = _duties()
+    sentence = duties[duties.index("Before `adopt-create`, run `superclaude") :]
+    sentence = sentence.split("\n", 1)[0]
+    assert "--stage <stage> --level none`" in sentence
+    assert "derived from the fresh `claim-status` live Status" in sentence
+    assert "A refusal is reported to the person; it does not stop the start" in sentence
+    assert "the chain written in the file is not run" in sentence
+
+
 def test_the_duties_name_the_claim_time_approval_and_the_adoption_row_as_the_automatic_record():
     duties = _duties()
     assert "claim-time approval kept in `dispatch.json` plus the adoption row" in duties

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
