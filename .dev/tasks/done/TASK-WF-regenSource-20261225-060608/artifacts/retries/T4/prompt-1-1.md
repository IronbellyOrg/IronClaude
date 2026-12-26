a10b47ef93efca84e6e3c8175d2c343676986b53
Review one task for spec compliance.

Task brief: ## Task 4: Add the result-present rule to the coordinator's Decide step and pin it

Depends on: Task 2

Edit `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`. Line 26 starts "Otherwise start one one-shot subagent (general-purpose)." Put one new bullet directly before it, word for word: "When `build` prints `result_present` true, the run folder already holds a result: start no subagent and go straight to `route` with that folder." Also change the end of the bullet that starts "Never run Decide twice" (line 34 before the new bullet is added): replace the words "reuse the run folder `build` printed and do not build again." with "run `build` again: it returns that run folder or refuses." Change nothing else in the file (review finding M2 of the second plan review).

In `tests/skills/test_coordinator_decide_step.py`, add one entry to the `PINNED` dictionary (lines 26-73), named `a present result is routed, not run again`, whose words are "start no subagent and go straight to `route` with that folder". The existing tests of the file then check that `refs/watch.md` holds it and that removing it fails the check.

Run `make sync-dev` so the development copy under `.claude/` matches (that copy is ignored by git and is never staged), then `make verify-sync`. Run `uv run pytest tests/skills/test_coordinator_decide_step.py tests/skills/test_coordinator_decide_depth.py -q` and save the output to `./artifacts/t4-watch.log`.

Acceptance criteria:
- `refs/watch.md` holds the new bullet between line 25 (run `build`; on a refusal stop) and the bullet that starts the subagent. Apart from it, only the end of the bullet that starts "Never run Decide twice" changed, and it now reads "run `build` again: it returns that run folder or refuses." (review finding M2 of the second plan review)
- `./artifacts/t4-watch.log` shows both test files passing, with the new pinned entry checked, and `make verify-sync` reports no difference.
- `git diff --stat` for this task names only `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` and `tests/skills/test_coordinator_decide_step.py`.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:26
Global constraints: - Product code changes only in `src/superclaude/cli/asks/decide_commands.py`: the body and docstring of `build_command` (lines 282-335), one import of `locked`, and at most two small private helpers beside `_read_json` (lines 165-181). No change to `src/superclaude/cli/asks/decision_decide.py`: `BUILD_REFUSALS` keeps its tokens and no refusal token is added. A folder that cannot be reused is refused with the existing token `run_dir_exists` and a `detail` text.
- In `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, one bullet is added and the end of one other bullet changes (Task 4; review finding M2 of the second plan review). The scope decision behind it is recorded in `./source.md`, section "Review findings the new plan must answer": the coordinator did not answer the scope question, the orchestration run told the worker to decide, and the worker chose this. It is the worker's choice, not the owner's, and the pull request says so. No other skill, agent or command file changes.
- Tests change only in `tests/asks/test_decision_decide_commands.py` and `tests/skills/test_coordinator_decide_step.py`. The one documentation change is the `build` row of `docs/reference/decision-ledger.md` (line 155).
- The source's scope limits hold: no redesign of the decision pipeline, no run-count policy, no enabling of a switched-off run depth, and the request-construction and eligibility rules of `decision_decide.py` (tested in `tests/asks/test_decision_decide_build.py`) stay as they are. A limit on the number of Decide runs in one coordinator wake is separate work and is named as such in the pull request.
- No task starts a Decide run or calls a model. Tests use invented text, the pinned clock of the test module and saved files under `tmp_path`.
- Recovery never writes into, renames or deletes an existing run folder. No path it opens is reached through a symbolic link: a linked out-root, a linked lock file, a linked run folder and a linked `request.json` or `result.json` are each refused. The link checks for the out-root and the lock file are a check followed by an open, the same pattern as `src/superclaude/cli/asks/decision_store.py:390`; they are not atomic.
- Known limit, to be written in the pull request: a helper that has started and has not yet run its intake step leaves a folder that still holds only `request.json`. A build in that short gap returns the folder. The change narrows the two-helper case; it does not close it.
- Wording rule for code comments, docstrings, the reference row and test names: say "no run folder and no request is written" for a reuse or a refusal, never "nothing is written", because the lock file `build.lock` is created in the out-root.
- While building, run only the affected test files. Before the commit, outside this plan: `tests/sweep` and `tests/asks` are run on the branch (it already holds `origin/integration` at `62c0bbaaf`), then the full test run once.
Start sha: a10b47ef93efca84e6e3c8175d2c343676986b53
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
index 3cd3aa793..d4cde9702 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
@@ -23,6 +23,7 @@ Do this for each `[ASK-RELAY] <ask id>` message of this wake:
 - Only the single-model `v0` runs for now. `build` writes it for every category and refuses `--depth` (`depth_not_ready`): the quick, `standard` and `deep` runs are switched off, so there is no rerun at another depth, and a person who asks for one is told it is switched off.
 - A result with `verified: false` is never relayed as an owner label or as class P evidence.
 - For class P, D or H, run `superclaude asks decide build <ask id>`. When it refuses, stop there: the question goes to the person as today, with no draft. A refusal of `no_worktree` or `worktree_gone` goes the same way with that token as its reason, because Decide must never read another checkout.
+- When `build` prints `result_present` true, the run folder already holds a result: start no subagent and go straight to `route` with that folder.
 - Otherwise start one one-shot subagent (general-purpose). Its brief: run `/sc:decide` on the printed `request.json` through the Skill tool and return only the run folder path. The brief also says that it never sets `CLAUDE_CODE_SUBAGENT_MODEL` or a remapping spawn hook, and that it starts only after the Decide seat files are installed. The question may cite a file that is only in the worker's branch, so the checkout root of that run is the `worktree` folder that `build` printed: it reads the question's files there, and the absolute `output_dir` stays in the Coordinator checkout.
 - Live answers are on (owner, chat, 2026-12-24: "Decide trial is also sufficien, we can turn that on officially and have it respond now to workers and start making decisions"). Run `superclaude asks decide route <ask id> --run-dir <folder> --live`. A draft (any result that is not `answer`) is shown to the person labelled "a recommendation, not an owner decision".
 - On `answer` with `delivery` `reply` (a Dispatch question), send `reply_text` with `orca orchestration reply --id <message id>`. The reply id is the id of the worker's `question` message as `check` shows it. Tell the person in one line. Only after the send succeeded, run `superclaude asks decide delivered <ask id> --run-dir <folder> --message-id <message id>`. When that id is not known, send nothing, run no `delivered` and relay the ask to the person.
@@ -31,7 +32,7 @@ Do this for each `[ASK-RELAY] <ask id>` message of this wake:
 - Every line you type into a worker starts with `[coordinator]`, so it is never taken for the person's words; the worker contract's own typed texts that open `[coordinator ` count the same. The one exception is a slash command, whose first line must be the command: Decide's check for a person's typing counts it as the person's.
 - On `escalate`, give the person Decide's pick and rationale as a draft, using `templates/escalation.md`.
 - Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action stay with the person.
-- Never run Decide twice for one ask id and pipeline; `build` refuses it once `route` has recorded a result, so after an interruption before `route`, reuse the run folder `build` printed and do not build again.
+- Never run Decide twice for one ask id and pipeline; `build` refuses it once `route` has recorded a result, so after an interruption before `route`, run `build` again: it returns that run folder or refuses.
 - A question of fact may instead be answered with `superclaude asks decide reply-text --kind fact` and a cited source. An owner answer that overrules a Decide answer sent to a Dispatch question is sent with `--kind owner`; for a screen question the person answers the worker.
 - Neither a fact reply nor an owner reply needs a `route` result; a Decide answer always does.
 - Whenever you show the outstanding decisions, print `superclaude asks decide sent --since <the time of your previous owner report, kept in your run notes>` right after them. It lists routed answers that have no recorded send under their own heading, so none is lost.
diff --git a/tests/skills/test_coordinator_decide_step.py b/tests/skills/test_coordinator_decide_step.py
index ed1cc1e71..01aa90715 100644
--- a/tests/skills/test_coordinator_decide_step.py
+++ b/tests/skills/test_coordinator_decide_step.py
@@ -52,6 +52,10 @@ PINNED = {
         "Every line you type into a worker starts with `[coordinator]`"
     ),
     "never twice": "Never run Decide twice for one ask id",
+    # issue 1646: a run folder that already holds a result is routed, not run again
+    "a present result is routed, not run again": (
+        "start no subagent and go straight to `route` with that folder"
+    ),
     "sent after outstanding": "superclaude asks decide sent --since",
     "right after the outstanding decisions": "right after them",
     "reply id is the question message id": (
diff --git a/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t4-watch.log b/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t4-watch.log
new file mode 100644
index 000000000..7f2e124c3
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t4-watch.log
@@ -0,0 +1,18 @@
+== make verify-sync
+
+=== Installer Registration ===
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+== pytest
+............................................                             [100%]
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1646
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+44 passed, 1 warning in 0.22s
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
