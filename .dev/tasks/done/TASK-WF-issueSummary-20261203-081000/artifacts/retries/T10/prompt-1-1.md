cc5fb4f4108c146238e0a714b6c0515af05b9f5e
Review one task for spec compliance.

Task brief: ## Task 10: Sync the installed copies and run the full gate

Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 9

Run `make sync-dev` to copy the `src/superclaude/` edits into `.claude/`, then `make verify-sync`, `make lint` and `uv run pytest`. Fix any failure at its source under `src/` or `tests/`. Copy no file to `.claude/` by hand and stage nothing under `.claude/`. Run `git add .dev/tasks` for this package. Run one real watcher claim per stage if the owner makes one available; otherwise record in the final report that the real-claim check of design spec section 7 was not run.

Acceptance criteria:
T10.AC1: `make verify-sync`, `make lint` and `uv run pytest` all exit 0.
T10.AC2: `git status --short` shows no path under `.claude/` staged and no change to `cycle.py`, `record.py`, `launch.py` or `orca_worktree.py`.
T10.AC3: The final report states whether the real-claim check was run.
Global constraints: ## Constraints
- Design spec: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` is the authority for wording and behavior; its section numbers are cited per task. `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` is secondary context (R-D1 Full sentence, R-T1 relaunch line).
- No change to `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py`, the `END_STATUS` and `STAGE_MOVES` tables, or `orca_worktree.py`.
- Edit installed primitives at their source under `src/superclaude/` (never `.claude/`), then run `make sync-dev`. Never stage anything under `.claude/`. Primitives must not name `src/superclaude/...` paths for another primitive to read.
- Full Submit through the coordinator stays refused until amendment A5, and the ship gate is not changed. The five other out-of-date sentences go to issue 774 and are not touched here.
- The two UNVERIFIED items of the source (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED; no text may call Full verified end to end.
- Use `uv run` for every Python command. Make no commit, push or pull request in this plan; the submit step belongs to the caller.
Start sha: cc5fb4f4108c146238e0a714b6c0515af05b9f5e
Diff against the start snapshot: ### src/superclaude/core/WORKER-CONTRACT.md
diff --git aa/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 57507f5ef..a9ca0c92f 100644
--- aa/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -398,7 +398,7 @@ These duties apply only to an issue that the issue watcher claimed with `/sc:iss
 - **Worker settings.** For a claimed issue, the worktree step also writes a worker-only `.claude/settings.local.json` that is intended to switch Claude Code's prompt suggestions off in the worker started there; a live check has not yet confirmed the effect. It covers only worktrees that step prepared: a worker started in any other worktree, a worker already running and a person's own session are not covered. The input veto and the idle, empty prompt gates above apply unchanged: text after the prompt mark is never an empty prompt.
 - **Handoff duty (levels `worktree`, `full` and `full-submit`).** A claim at one of these levels starts no agent. It writes one JSON handoff record (`superclaude issue-pipeline handoff-create`) in the issue folder and ends. The coordinator then starts the one work agent, at each wake, for each issue whose handoff is not `settled`, after the `claim-status` read of step 1 of the Wake order. Every read of Orca in these steps is read-only. The steps run in this order, and a failed step stops the later ones:
   1. **H1 Discover.** Run `superclaude issue-pipeline handoff-show <the issue folder> --issue <N>` over the `.dev/issues/*/handoff/` folders of the checkout that ran the claim. It prints a list, because a worktree can have several attempts. Nothing found: nothing to do.
-  2. **H2 Validate.** A handoff that is already `cleaned-up` skips this step and goes straight to the settlement part of H10, because its worktree may be gone by then and settling must not wait for it. For any other state the record must have a known schema, closed enums, a mode of 0600, no symlink in its parents, a `worktree_path` that is a canonical Orca worktree of this repository, and an `outcome` equal to `ready`. Each `inputs` hash must equal the sha256 of the file now on disk: `handoff-show` prints the stored path and sha256 of `launch-prompt.md`, `next-steps.md` and `issue-summary.md`, and the coordinator hashes each of those files and compares. The hash covers the claim's copy of each file only; the worktree's own copy of the launch prompt is compared with the claim's at step H6, where `enforce` runs the same stale-prompt comparison as `launch` and a stale prompt refuses the start. For every record, also run `superclaude issue-pipeline steps-check --next-steps <the claim's copy of next-steps.md> --stage <the record's stage> --level <the record's level>`: the `sha256` it prints must equal the stored hash of `next-steps.md`, and a `refused:<reason>` is a refusal. The stage and level of every record H2 sees are real, because the coordinator adopts only issues the watcher claimed with `--stage`; a claim the watcher did not make is never adopted. The worktree's own copy of `next-steps.md` is not hashed. A hash mismatch, a different `steps-check` hash, a `steps-check` refusal, a malformed record, or an `outcome` of `failed` or `blocked` is reported to the person and nothing starts. A person's decision to close such a handoff is `handoff-mark --to settled` (allowed from `handed-off` for those two outcomes only).
+  2. **H2 Validate.** A handoff that is already `cleaned-up` skips this step and goes straight to the settlement part of H10, because its worktree may be gone by then and settling must not wait for it. For any other state the record must have a known schema, closed enums, a mode of 0600, no symlink in its parents, a `worktree_path` that is a canonical Orca worktree of this repository, and an `outcome` equal to `ready`. Each `inputs` hash must equal the sha256 of the file now on disk: `handoff-show` prints the stored path and sha256 of `launch-prompt.md`, `next-steps.md` and `issue-summary.md`, and the coordinator hashes each of those files and compares. The hash covers the claim's copy of each file only; the worktree's own copy of the launch prompt is compared with the claim's at step H6, where `enforce` runs the same stale-prompt comparison as `launch` and a stale prompt refuses the start. A hash mismatch, a malformed record, or an `outcome` of `failed` or `blocked` is reported to the person and nothing starts. For every record, also run `superclaude issue-pipeline steps-check --next-steps <the claim's copy of next-steps.md> --stage <the record's stage> --level <the record's level>`: the `sha256` it prints must equal the stored hash of `next-steps.md`, and a `refused:<reason>` is a refusal. The stage and level of every record H2 sees are real, because the coordinator adopts only issues the watcher claimed with `--stage`; a claim the watcher did not make is never adopted. The worktree's own copy of `next-steps.md` is not hashed. A different `steps-check` hash or a `steps-check` refusal is likewise reported to the person and nothing starts. A person's decision to close such a handoff is `handoff-mark --to settled` (allowed from `handed-off` for those two outcomes only).
   3. **H3 Eligibility.** Run `claim-status --repo <the issue's repo> <N>` (approval, assignment, labels, live Status). Read the watcher store's `claimed` entry (read-only), write its approval event into the handoff with `handoff-mark` (`approval_event_id`, a write without a state change), and refuse when the handoff `level` differs from the `Level:` line of the claim's `next-steps.md` in the issue folder (`full --submit` there is `full-submit` in the handoff); the watcher's entry keeps no pipeline value and `claim-status` prints none, so the claim's own file is the source. Level `full-submit` is refused here, before `adopt-create`, with `blocked:submit-not-authorized`, so a refusal leaves no adoption row; it stays refused until the owner approves amendment A5. Any mismatch: record the `error_code`, report it, start nothing.
   4. **H4 Count agents.** Run `orca terminal list --worktree path:<the worktree> --json` and `worker-list` (both read-only). The only agent allowed is the claim session. Recovery exception: when the handoff is already `start-reserved` or `coordinator-agent-started`, or an adoption row for it exists, an agent that `worker-list` shows as this handoff's own Dispatch (or the Dispatch the adoption row names) is not foreign, because the coordinator started it; skip H5 to H8 for that handoff and go to the H9 reconciliation (to H10 for a handoff already `coordinator-agent-started`; a handoff already `cleaned-up` runs only the settlement part of H10, that is `handoff-mark --to settled` when `complete` ran or the worktree is gone, and never H5 to H9, because a state is never moved backward). `blocked:foreign-agent` applies only to other agents. A plain first tab with no agent is recorded and not counted. A foreign agent session gives `blocked:foreign-agent`: report it and start nothing. Which worktree holds the claim session is an open fact (the claim is placed in the Coordinator worktree, while this count reads the issue worktree); this step does not decide it.
   5. **H5 Retire the claim session.** Close its terminal only under the closure clause below. Record the result with `handoff-mark --set cleanup.claim=<retired|already_gone|blocked>` as a write without a state change. When it cannot be proven, record `blocked` with its closed reason (`claim-handle-unknown`, `claim-not-idle` or `own-terminal`), report it once, and go on to H6.

### tests/skills/test_worker_contract.py
diff --git aa/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 8d2162dba..36ca7cfdf 100644
--- aa/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4457,8 +4457,10 @@ def test_h2_runs_steps_check_and_compares_its_sha256_with_the_stored_hash__i772(
     assert "--stage <the record's stage> --level <the record's level>" in h2
     assert "the `sha256` it prints must equal the stored hash of `next-steps.md`" in h2
     assert "a `refused:<reason>` is a refusal" in h2
-    assert "a different `steps-check` hash, a `steps-check` refusal" in h2
-    assert "is reported to the person and nothing starts" in h2
+    assert (
+        "A different `steps-check` hash or a `steps-check` refusal is likewise "
+        "reported to the person and nothing starts"
+    ) in h2
     # no flag or marker: only watcher stage claims are adopted, so the stage is real
     assert "the coordinator adopts only issues the watcher claimed with `--stage`" in h2
     assert "The worktree's own copy of `next-steps.md` is not hashed" in h2

### tests/skills/test_issue_estimate_claim_wiring.py
diff --git aa/tests/skills/test_issue_estimate_claim_wiring.py b/tests/skills/test_issue_estimate_claim_wiring.py
index d1769de6d..2fdaab45d 100644
--- aa/tests/skills/test_issue_estimate_claim_wiring.py
+++ b/tests/skills/test_issue_estimate_claim_wiring.py
@@ -703,6 +703,17 @@ STEP3_SENTENCES = (
     "`--pipeline none` prints no level line.",
     "The `--submit` check of the command has already run: `--submit` needs an"
     " explicit `--pipeline full`.",
+    "What the levels mean: `full` also implements without a commit or a push: it"
+    " runs every step of `next-steps.md` through the last one, including"
+    " `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line,"
+    " makes no pull request and does not waive command-owned safety stops; the"
+    " commands it runs may stage `.dev/tasks/` and nothing else is staged; `full`"
+    " with `--submit` adds the regression gate, one commit, a push of the feature"
+    " branch and a pull request through `/sc:pr-submit --monitor 3`, and never"
+    " merges.",
+    "Manual versus watcher: the steps of a manual claim come from the recommended"
+    " chain and its level may be picked from the issue; the steps of a watcher claim"
+    " come from the stage table and its level is the Pipeline value.",
 )
 
 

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
