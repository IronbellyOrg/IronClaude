e063d4eaee27185a62ce43df877aa7053d01ca5c
Review one task for spec compliance.

Task brief: ## Task 5: Correct the `build` row of the decision-ledger reference

Depends on: Task 2

Edit only the `build` row of the subcommand table in `docs/reference/decision-ledger.md` (line 155). Today it says the request is written "in a new run folder" and that "The folder must not exist yet, so a planted link is never followed". Reword those two statements to say (the wrong-kind cases answer review finding M3 of the second plan review): when the question already has one run folder of that depth under the out-root and no recorded result, `build` returns it (with `reused` and `result_present` in its output) if it holds only its request or a readable result, and writes no run folder and no request; a folder that is a link, half-written, built for another question, started and not finished, holding a damaged result, or one of several is refused `run_dir_exists` with the folder and the next step named in `detail`; a link is never followed, and a linked out-root or lock file is refused the same way, as is an out-root that is not a folder or a lock file that is not a regular file; a build takes the lock file `build.lock` in the out-root. Keep the row's other sentences and its last cell as they are. Add one sentence that a limit on the number of runs per coordinator wake is not part of this command.

Run `uv run pytest tests/asks/test_decision_decide_docs.py -q` and save the output to `./artifacts/t5-docs.log`.

Acceptance criteria:
- The `build` row describes the reuse, the two added output keys, the lock file and the `run_dir_exists` cases, and matches the behaviour of `build_command` after Task 2.
- `tests/asks/test_decision_decide_docs.py` passes in `./artifacts/t5-docs.log`.
- `git diff --stat` for this task names only `docs/reference/decision-ledger.md`.
- Start state: none, launch path unchanged: src/superclaude/cli/asks/decide_commands.py:282
Global constraints: - Product code changes only in `src/superclaude/cli/asks/decide_commands.py`: the body and docstring of `build_command` (lines 282-335), one import of `locked`, and at most two small private helpers beside `_read_json` (lines 165-181). No change to `src/superclaude/cli/asks/decision_decide.py`: `BUILD_REFUSALS` keeps its tokens and no refusal token is added. A folder that cannot be reused is refused with the existing token `run_dir_exists` and a `detail` text.
- In `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, one bullet is added and the end of one other bullet changes (Task 4; review finding M2 of the second plan review). The scope decision behind it is recorded in `./source.md`, section "Review findings the new plan must answer": the coordinator did not answer the scope question, the orchestration run told the worker to decide, and the worker chose this. It is the worker's choice, not the owner's, and the pull request says so. No other skill, agent or command file changes.
- Tests change only in `tests/asks/test_decision_decide_commands.py` and `tests/skills/test_coordinator_decide_step.py`. The one documentation change is the `build` row of `docs/reference/decision-ledger.md` (line 155).
- The source's scope limits hold: no redesign of the decision pipeline, no run-count policy, no enabling of a switched-off run depth, and the request-construction and eligibility rules of `decision_decide.py` (tested in `tests/asks/test_decision_decide_build.py`) stay as they are. A limit on the number of Decide runs in one coordinator wake is separate work and is named as such in the pull request.
- No task starts a Decide run or calls a model. Tests use invented text, the pinned clock of the test module and saved files under `tmp_path`.
- Recovery never writes into, renames or deletes an existing run folder. No path it opens is reached through a symbolic link: a linked out-root, a linked lock file, a linked run folder and a linked `request.json` or `result.json` are each refused. The link checks for the out-root and the lock file are a check followed by an open, the same pattern as `src/superclaude/cli/asks/decision_store.py:390`; they are not atomic.
- Known limit, to be written in the pull request: a helper that has started and has not yet run its intake step leaves a folder that still holds only `request.json`. A build in that short gap returns the folder. The change narrows the two-helper case; it does not close it.
- Wording rule for code comments, docstrings, the reference row and test names: say "no run folder and no request is written" for a reuse or a refusal, never "nothing is written", because the lock file `build.lock` is created in the out-root.
- While building, run only the affected test files. Before the commit, outside this plan: `tests/sweep` and `tests/asks` are run on the branch (it already holds `origin/integration` at `62c0bbaaf`), then the full test run once.
Start sha: e063d4eaee27185a62ce43df877aa7053d01ca5c
Diff against the start snapshot: diff --git a/docs/reference/decision-ledger.md b/docs/reference/decision-ledger.md
index a562a6486..afc72338e 100644
--- a/docs/reference/decision-ledger.md
+++ b/docs/reference/decision-ledger.md
@@ -152,7 +152,7 @@ The coordinator runs these subcommands on each newly relayed question; the four
 
 | Subcommand | What it does | Refusals (exit 2) |
 |---|---|---|
-| `build <ask id> [--out-root DIR] [--depth quick\|standard\|deep]` | Writes `request.json` in a new run folder `<out-root>/<UTC stamp>-<code>-standard/` (default `.dev/decide` of the Coordinator checkout). Only `v0` runs for now (issue 917): the request's `config` is `v0` whatever the category, `--depth` is refused, and it names no model. The folder must not exist yet, so a planted link is never followed. The request names the worker's checkout as `origin.worktree` (the path of the one registered checkout whose folder name is the row's `worktree`) and the output prints it as `worktree`: Decide reads the files of the question there, and the absolute `output_dir` stays in the Coordinator checkout | the nine build refusals below, `run_dir_exists` and `depth_not_ready` |
+| `build <ask id> [--out-root DIR] [--depth quick\|standard\|deep]` | Writes `request.json` in a new run folder `<out-root>/<UTC stamp>-<code>-standard/` (default `.dev/decide` of the Coordinator checkout). When the question already has one run folder of that depth under the out-root and no recorded result, `build` returns that folder (its output adds `reused` and `result_present`) if it holds only its request or a readable result, and writes no run folder and no request. Only `v0` runs for now (issue 917): the request's `config` is `v0` whatever the category, `--depth` is refused, and it names no model. A run folder that is a link, half-written, built for another question, started and not finished, holding a damaged result, or one of several is refused `run_dir_exists`, with the folder and the next step named in `detail`. A link is never followed, and a linked out-root or lock file is refused the same way, as is an out-root that is not a folder or a lock file that is not a regular file. A build takes the lock file `build.lock` in the out-root. A limit on the number of runs per coordinator wake is not part of this command. The request names the worker's checkout as `origin.worktree` (the path of the one registered checkout whose folder name is the row's `worktree`) and the output prints it as `worktree`: Decide reads the files of the question there, and the absolute `output_dir` stays in the Coordinator checkout | the nine build refusals below, `run_dir_exists` and `depth_not_ready` |
 | `route <ask id> --run-dir DIR [--live] [--dry-run] [--timed-out]` | Reads `request.json` and `result.json`, applies the rule, records one `decided` line before it prints (its `pipeline` is the `depth` of the result and its `config` the result's `config`; with no result, or no depth in it, both come from `request.json`, a `v0` config as `standard`; its `attempt` is the folder name), and prints `route`, `reason`, `would_route`, the matched reserved entry and, only for the route `answer`, the `delivery` (`reply` for a Dispatch ask, with its `reply_text`; `type` for a screen question, with no `reply_text`). Who asked is proven from the session's saved conversation and Orca, never from the row's stored `dispatch`. `--timed-out` records a run that left no `result.json` as `timed_out` with no pick. An ask that is no longer open gets a draft with the reason `ask_closed`, never `answer`, when the folder holds a result or `--timed-out` is given; a run folder that already has a line gets no second one. `--dry-run` records nothing | `unmatched`, `not_open` (a closed ask with no result and no `--timed-out`), `no_request`, `request_mismatch` (the folder was built for another ask) |
 | `reply-text <ask id> --kind decide\|fact\|owner [--run-dir DIR] [--fact TEXT] [--source CITATION ...]` | Prints the text a coordinator sends a worker: a labelled Decide recommendation (only for a run whose recorded route is `answer`), a cited fact labelled "Not an owner decision" (needs a source), or the owner's recorded words quoted with channel and date | `unmatched`, `no_request`, `request_mismatch`, `record_changed` (the folder no longer gives the pick and rationale `route` recorded), `not_routed_answer`, `no_fact`, `no_source`, `not_answered`, `no_pick`, `confidence_not_high`; for `--kind decide` also `screen_row` (a screen question is answered by `type-answer`), `ask_closed`, `not_dispatch`, `person_typed` |
 | `type-answer <ask id> --run-dir DIR` | For a screen question with a recorded route `answer`: checks again who asked, that nobody typed, that the session did not go on and that the screen shows an idle, empty prompt, writes `typed.json` in the run folder and types one line beginning `[coordinator]` into the worker's terminal, once | `unmatched`, `not_screen_row`, `ask_closed`, `not_routed_answer`, `no_request`, `request_mismatch`, `record_changed`, `already_typed`, `not_dispatch`, `person_typed`, `no_terminal`, `session_moved`, `moved_on`, `not_idle`; exit 3 `send_failed` (the line may or may not have arrived and is never typed again) |
diff --git a/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t5-docs.log b/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t5-docs.log
new file mode 100644
index 000000000..f335b7ff0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-regenSource-20261225-060608/artifacts/t5-docs.log
@@ -0,0 +1,9 @@
+........................................................................ [ 94%]
+....                                                                     [100%]
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1646/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1646
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+76 passed, 1 warning in 0.17s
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
