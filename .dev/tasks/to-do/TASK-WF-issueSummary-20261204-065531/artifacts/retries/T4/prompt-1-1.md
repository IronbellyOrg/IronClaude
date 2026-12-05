35c7a9564f565e8b6b1443b2c8370b54436443a0
Review one task for spec compliance.

Task brief: ## Task 4: Register the group on the main CLI and ignore the kept-copy folder

Depends on: Task 3

In `src/superclaude/cli/main.py` register the group after the `sweep` registration (lines 585 to 587), with the same deferred-import form and `# noqa: E402,I001` comment the neighbouring registrations use: `from superclaude.cli.contract import contract_group` then `main.add_command(contract_group, name="contract")`. In `.gitignore`, directly after the `.dev/sweeps/` rule (line 256), add a comment saying the kept return contracts are operator-local copies that are never tracked, then the rule `.dev/run-contracts/`. Do not touch any rule about `.dev/tasks/`.

Extend `tests/cli/test_contract_keep.py` with a registration test in the style of `tests/cli/test_issue_pipeline_registered.py` (`"contract" in main.commands`; `main contract keep --help` exits 0 and names `--check` and `--root`), and a `.gitignore` test that reads the file, skips comment lines and lines that start with `!` (lines 83 to 85 mention `.dev/tasks` as a comment and negations), asserts the exact line `.dev/run-contracts/` is present, and asserts that no remaining line ignores `.dev/tasks`.

Acceptance criteria:
T4.AC1: `uv run superclaude contract keep --help` lists `--dispatch`, `--run`, `--from`, `--root`, `--task` and `--check`.
T4.AC2: `git check-ignore .dev/run-contracts/ctx_000000000001/receipt.yaml` reports the new rule, and `git check-ignore .dev/tasks/x/x.md` reports nothing.
T4.AC3: `uv run pytest tests/cli/ -q` passes, including the existing registration tests.
Global constraints: - Scope is the six items of the source: the `contract keep` command with its receipt, the `--check` gate, the ignore rule, the sweep fallback with its trust checks, the coordinator rule text, and the live check on a new Run. Not in scope: recovering the 194 contracts already lost on the measured Run (those rows stay "could not determine"), and reading removed worktrees' transcripts as a second proof.
- Route: this plan was built through `/sc:workflow` from the issue summary. The summary's own route line names `/sc:design`, and the saved issue names `/sc:workflow`; no design document exists, so every design choice is stated inside a task, and the owner decisions below are listed for confirmation.
- Reading of "the sweep writes no file": the sweep writes no file except the reports it already publishes under `.dev/sweeps/` (the report, its JSON pair, `latest.json` and the history trim), and the new fallback writes nothing. The issue's acceptance wording is literally unmeetable by any sweep run, so this is the plan's reading and is flagged for the owner.
- The sweep stays read-only apart from that publication. New string constants in `src/superclaude/cli/sweep/probes.py` must not equal any verb in `FORBIDDEN_VERBS` of `tests/sweep/test_probes_allowlist.py` (the test `test_probes_source_holds_no_write_verb_even_as_a_string` checks every string constant of the file).
- Only the coordinator writes a kept copy. The key is the dispatch id taken from Orca, never from the contract file; the Run id is also taken from Orca. No kept copy is ever written under `.dev/issues/` or `.dev/tasks/`; files a plan task writes under its own `./artifacts/` folder are plan artifacts and are not kept copies.
- Existing behaviour stays: `probes._read_contracts` keeps its positional signature (tests call it as `_read_contracts(rows, (root,), now, sources[, budget])`); a worktree-gone contract with no kept-copy folder still yields the source row `unscanned: worktree removed: contract gone`; a live original always wins over a copy; the guard-refused rule of `_rule_finished` is unchanged.
- New text in `src/superclaude/core/WORKER-CONTRACT.md` names the installed CLI (`superclaude contract keep`) and no `src/superclaude/...` path, because that file is installed into other projects. The sentence at line 292 and the guard sentence at line 293 stay byte-identical.
- Files under `.claude/` are generated copies and are never edited; edit only under `src/superclaude/`, `tests/`, `docs/memory/` if a skill writes there, and the repository root file `.gitignore`.
- Decisions this plan makes and flags for the owner: the slack between `dispatch_ended` and `kept_at` (Task 6 stops blocked until the owner states it); the reading of "writes no file" above; a kept `partial` copy with an Orca outcome of `partial` is treated as a conflict (the source is silent, Task 7); a child that was never admitted, or a discarded experiment, has no kept copy and is exempt from keep and `--check` (Task 9); and a second Orca Run for the live check, which the executor never creates and only the owner decides in chat (Task 10; src/superclaude/core/WORKER-CONTRACT.md lines 95 to 99 allow one Run per project, B2).
Start sha: 35c7a9564f565e8b6b1443b2c8370b54436443a0
Diff against the start snapshot: diff --git a/.gitignore b/.gitignore
index 2200fc9f9..5f56fdc31 100644
--- a/.gitignore
+++ b/.gitignore
@@ -254,6 +254,8 @@ uv.lock
 .dev/sprint-state/
 # superclaude sweep reports: dated, operator-local, never posted (WC-16). Never tracked.
 .dev/sweeps/
+# Kept worker return contracts (superclaude contract keep): operator-local copies, never tracked.
+.dev/run-contracts/
 # e2e-reflect harness sprint-state (same ephemeral exitcode/state, nested
 # under per-scenario test dirs). FU-001 forbids tracking .sprint-exitcode.
 .dev/e2e-reflect/**/sprint-state/
diff --git a/src/superclaude/cli/main.py b/src/superclaude/cli/main.py
index 2109469ff..a66f275ab 100644
--- a/src/superclaude/cli/main.py
+++ b/src/superclaude/cli/main.py
@@ -586,6 +586,10 @@ from superclaude.cli.sweep import sweep_group  # noqa: E402,I001  # intentional:
 
 main.add_command(sweep_group, name="sweep")
 
+from superclaude.cli.contract import contract_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports
+
+main.add_command(contract_group, name="contract")
+
 from superclaude.cli.asks import asks_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports
 
 main.add_command(asks_group, name="asks")

--- tests/cli/test_contract_keep.py: diff against the start snapshot (untracked file) ---
diff --git a/tmp/tmpf54zf05f.old b/tests/cli/test_contract_keep.py
index 9e479d429..d21cb658b 100644
--- a/tmp/tmpf54zf05f.old
+++ b/tests/cli/test_contract_keep.py
@@ -427,3 +427,36 @@ def test_check_needs_a_dispatch(root):
 
     assert result.exit_code == 2
     assert "--dispatch is required" in result.output
+
+
+# --- registration on the main CLI and the ignore rule ---------------------------------------------------
+
+
+def test_the_contract_group_is_registered_on_the_main_cli():
+    from superclaude.cli.main import main
+
+    assert "contract" in main.commands
+    assert "sweep" in main.commands  # the neighbouring registration is untouched
+    result = CliRunner().invoke(main, ["contract", "keep", "--help"])
+    assert result.exit_code == 0
+    for option in ("--dispatch", "--run", "--from", "--root", "--task", "--check"):
+        assert option in result.output
+
+
+def _gitignore_rules() -> list[str]:
+    path = Path(__file__).resolve().parents[2] / ".gitignore"
+    lines = path.read_text(encoding="utf-8").splitlines()
+    # Comment lines and negations (lines 83 to 85 of the file mention .dev/tasks) are not ignore rules.
+    return [
+        ln.strip()
+        for ln in lines
+        if ln.strip() and not ln.lstrip().startswith(("#", "!"))
+    ]
+
+
+def test_gitignore_ignores_the_kept_copy_folder_and_never_ignores_dev_tasks():
+    rules = _gitignore_rules()
+
+    assert ".dev/run-contracts/" in rules
+    assert not [r for r in rules if r.rstrip("/") in {".dev/tasks", ".dev/tasks/**"}]
+    assert not [r for r in rules if r.startswith(".dev/tasks")]


Codegraph context
index_state: fresh
checked_at: 2026-12-04T07:32:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-954
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-954
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: main.py registers command groups by deferred import; tests/cli/test_cli_registration.py and tests/cli/test_issue_pipeline_registered.py read main.commands and both pass in the full tests/cli run (artifact t4-tests.log). The .gitignore rule is read by git only. Five tests in tests/cli fail for environment reasons in files this task did not touch (missing dev sync copies; the ruff module is absent from the venv); see the note at the end of t4-tests.log.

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
