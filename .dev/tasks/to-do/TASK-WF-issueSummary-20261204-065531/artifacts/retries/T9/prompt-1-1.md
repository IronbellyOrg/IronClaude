a1e2661230218bd02910c9c5dde394850b798510
Review one task for spec compliance.

Task brief: ## Task 9: Add keep-at-admit and the pre-removal gate to the worker contract

Depends on: Task 4

Edit `src/superclaude/core/WORKER-CONTRACT.md`, section "Feature worktree and child worktrees". Leave the removal sentence at line 292 and the guard sentence at line 293 byte-identical (the test `tests/skills/test_worker_contract.py` pins words of both: the rule entry `worktrees` at lines 488 to 497 requires "the coordinator merges the child branch into the feature branch, then removes the child" and "It never removes a worktree or branch that holds unmerged commits"). Insert new bullets directly after line 293 stating: only the coordinator writes a kept copy (workers write only in their report folder, and the sweep is read-only); at admit, for the Run the coordinator is bound to, it runs `superclaude contract keep --root <Coordinator checkout> --dispatch <dispatch id> --run <run id> --from <absolute contract path: the contract file path the brief names, or the brief's report folder joined with `return-contract.yaml`, a relative path or folder being resolved against the worker's worktree path> --task <task id>`, and after a restart it runs `run-use` for the right Run first, because for any other Run nothing is kept at admit; before the removal named at line 292 it never runs `orca worktree rm` until `superclaude contract keep --check --root <Coordinator checkout> --dispatch <dispatch id>` has exited 0 for that dispatch, and it confirms that the printed `root:` line is the checkout the sweep runs from; a passing `--check` is necessary and not sufficient, because it cannot test the run id, the brief-named source path or the dispatch window, which only the sweep tests; a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check`; a kept copy is looked up by dispatch id, never by worktree or Run alone, because several Runs can share one worktree, and its source path comes from the brief, never from `reportPath`; the copies sit in the Coordinator checkout's `.dev/run-contracts/`, are untracked, and count only when the sweep runs from that checkout, and they go with that checkout if it is retired.

In `tests/skills/test_worker_contract.py` add a new `RULE_PHRASES` entry, key `contract-keep`, shape `(None, [phrases])`, whose phrases carry the new rules and occur nowhere else in the file: `superclaude contract keep --check`, `necessary and not sufficient`, `only the coordinator writes a kept copy`, `is exempt from keep and `--check``, `looked up by dispatch id`, `absolute contract path`. Add one test that asserts each of those phrases occurs exactly once in `WORKER-CONTRACT.md` (so a phrase that already exists elsewhere, such as "bound to", which is in the file at lines 93, 367 and 438, can never stand in for the new rule), and that the existing `worktrees` entry still passes.

Dependents that read the file: `tests/skills/test_coordinator_startup_contract.py` and `tests/commands/test_worktrees_command.py`.

Acceptance criteria:
T9.AC1: Lines 292 and 293 of `WORKER-CONTRACT.md` are unchanged and the new bullets follow them; `grep -n 'src/superclaude' src/superclaude/core/WORKER-CONTRACT.md` shows no new hit from this change.
T9.AC2: `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/commands/test_worktrees_command.py -q` passes, including the new `contract-keep` entry and the exactly-once test.
Global constraints: - Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- Route: this plan was built through `/sc:workflow` from the issue summary. The summary's own route line names `/sc:design`, and the saved issue names `/sc:workflow`; no design document exists, so every design choice is stated inside a task, and the owner decisions below are listed for confirmation.
- Reading of "the sweep writes no file": the sweep writes no file except the reports it already publishes under `.dev/sweeps/` (the report, its JSON pair, `latest.json` and the history trim), and the new fallback writes nothing. The issue's acceptance wording is literally unmeetable by any sweep run, so this is the plan's reading and is flagged for the owner.
- The sweep stays read-only apart from that publication. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (the test `test_probes_source_holds_no_write_verb_even_as_a_string` checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file; the Run id is also taken from Orca. No kept copy is ever written under `.dev/issues/` or `.dev/tasks/`; files a plan task writes under its own `./artifacts/` folder are plan artifacts and are not kept copies.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`); a worktree-gone contract with no kept-copy folder still yields the source row `unscanned: worktree removed: contract gone`; a live original always wins over a copy; the guard-refused rule of `_rule_finished` is unchanged.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects. The sentence at line 292 and the guard sentence at line 293 stay byte-identical.
- Files under `.claude/` are generated copies and are never edited; edit only under `src/superclaude/`, `tests/`, `docs/memory/` if a skill writes there, and the repository root file `.gitignore`.
- Decisions this plan makes and flags for the owner: the slack between `dispatch_ended` and `kept_at` (Task 6 stops blocked until the owner states it); the reading of "writes no file" above; a kept `partial` copy with an Orca outcome of `partial` is treated as a conflict (the source is silent, Task 7); a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check` (Task 9); and a second Orca Run for the live check, which the executor never creates and only the owner decides in chat (Task 10; src/superclaude/core/WORKER-CONTRACT.md lines 95 to 99 allow one Run per project, B2).
Start sha: a1e2661230218bd02910c9c5dde394850b798510
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 09a9fcd5d..6013963f6 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -291,6 +291,9 @@ A WC-3 re-invocation keeps every token of the `Command:` line and only adds the
 - A Task placed in a child gets an absolute report directory inside that child, which the coordinator reads by absolute path before merge-back; concurrent `/sc:implement` runs in different worktrees use distinct plan slugs. A resume runs in its existing child, selected with `--worktree id:<worktree id>`.
 - After a child's result is admitted, the coordinator merges the child branch into the feature branch, then removes the child with `orca worktree rm` and deletes its branch; a discarded experiment is removed without merging; a merge conflict is stopped and reported, never resolved automatically.
 - It never removes a worktree or branch that holds unmerged commits, an open PR, uncommitted changes, an unfinished `/sc:implement` ledger, or a report it has not read, without the user's instruction. It never runs one managed package in two worktrees at once.
+- A worker's return contract is kept at admit, because the worktree that holds it is removed later and the sweep can call a worker finished only by reading that contract; only the coordinator writes a kept copy (workers write only in their report folder, and the sweep is read-only). For the Run the coordinator is bound to, it runs `superclaude contract keep --root <Coordinator checkout> --dispatch <dispatch id> --run <run id> --from <absolute contract path: the contract file path the brief names, or the brief's report folder joined with `return-contract.yaml`, a relative path or folder being resolved against the worker's worktree path> --task <task id>`; after a restart it runs `run-use` for the right Run first, because for any other Run nothing is kept at admit.
+- Before the removal named above, it never runs `orca worktree rm` until `superclaude contract keep --check --root <Coordinator checkout> --dispatch <dispatch id>` has exited 0 for that dispatch, and it confirms that the printed `root:` line is the checkout the sweep runs from. A passing `--check` is necessary and not sufficient, because it cannot test the run id, the brief-named source path or the dispatch window, which only the sweep tests. A child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check`.
+- A kept copy is looked up by dispatch id, never by worktree or Run alone, because several Runs can share one worktree; its source path comes from the brief, never from `reportPath`. The copies sit in the Coordinator checkout's `.dev/run-contracts/`, are untracked, count only when the sweep runs from that checkout, and go with that checkout if it is retired.
 
 ### Git and GitHub ownership
 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 9d429f5d4..0978afc2e 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -495,6 +495,19 @@ RULE_PHRASES = {
             "It never removes a worktree or branch that holds unmerged commits",
         ],
     ),
+    # Issue 954: keep each worker's return contract at admit; the phrases occur nowhere else in the
+    # file (``test_contract_keep_phrases_occur_exactly_once``), so no older sentence can stand in.
+    "contract-keep": (
+        None,
+        [
+            "superclaude contract keep --check",
+            "necessary and not sufficient",
+            "only the coordinator writes a kept copy",
+            "is exempt from keep and `--check`",
+            "looked up by dispatch id",
+            "absolute contract path",
+        ],
+    ),
     "child-setup": (
         "`--setup skip`",
         [
@@ -5527,3 +5540,25 @@ def test_walkthrough_cases_are_covered_by_phrases(case):
     block = _post_merge_block()
     for phrase in _PM_WALKTHROUGH[case]:
         assert phrase in block, (case, phrase)
+
+
+def test_contract_keep_phrases_occur_exactly_once():
+    """Each rule phrase of ``contract-keep`` occurs once in WORKER-CONTRACT.md (issue 954).
+
+    A phrase that already exists elsewhere in the file (such as "bound to", at three other places)
+    could stand in for the new rule, so each one must be unique to it. The older ``worktrees``
+    rule must still pass beside it.
+    """
+    text = _contract()
+    for phrase in RULE_PHRASES["contract-keep"][1]:
+        assert text.count(phrase) == 1, f"{phrase!r} occurs {text.count(phrase)} times"
+    _check_rule(text, "worktrees")
+    _check_rule(text, "contract-keep")
+
+
+def test_the_kept_copy_rule_names_no_repository_source_path():
+    """The text installed into other projects names the CLI, never a ``src/superclaude`` path."""
+    text = _contract()
+    start = text.index("A worker's return contract is kept at admit")
+    end = text.index("### Git and GitHub ownership", start)
+    assert "src/superclaude" not in text[start:end]


Codegraph context
index_state: fresh
checked_at: 2026-12-04T07:32:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-954
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-954
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: src/superclaude/core/WORKER-CONTRACT.md is read by tests/skills/test_worker_contract.py (edited here), tests/skills/test_coordinator_startup_contract.py, tests/commands/test_worktrees_command.py and tests/skills/test_run_use_procedure.py; all four run and pass (artifact t9-tests.log, 1186 passed). The diff of the contract file is three added bullets only; lines 292 and 293 are byte-identical (the only removed or changed lines in `git diff` of that file: none). The file holds no src/superclaude path before or after. No mirror copy of the file is tracked outside .dev/experiments.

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
