6bfe932c7d930823e514bcc78d68d95539f03271
Review one task for spec compliance.

Task brief: ## Task 5: Register the `superclaude estimate` command group

Depends on: Task 4

Create `src/superclaude/cli/estimate/cli.py` with a Click group `estimate_group` named `estimate`, following `src/superclaude/cli/issue_pipeline/cli.py:57-59`, with one subcommand for each promoted module that has an entry point today: `survey` (`survey.run`), `acquire` (`acquire.run`), `build-dataset` (`build_dataset.run`), `rebuild` (`rebuild.rebuild`, read `rebuild.py:98` for the real call) and `table` (`table.run`); each prints its one-line result. The command `backtest` is not part of this plan (see Task 4). Register the group in `src/superclaude/cli/main.py` after the `observe` registration (`main.py:594-596`) and before `if __name__ == "__main__":`, with the deferred-import pattern and `# noqa: E402,I001` comment used at `main.py:577-583`. Add `tests/cli/test_estimate_registered.py` modelled on `tests/cli/test_issue_pipeline_registered.py:10-15`.

Acceptance criteria:
- T5.AC1: `uv run superclaude estimate --help` exits 0 and lists `survey`, `acquire`, `build-dataset`, `rebuild` and `table`; `tests/cli/test_estimate_registered.py` asserts `"estimate" in main.commands` and that each subcommand's `--help` exits 0.
- T5.AC2: `uv run superclaude estimate table <snapshot folder>` run twice on a scratch copy of `.dev/estimation/dataset/4ee616f7a807` prints the same one-line result and writes byte-identical files.
- T5.AC3: `uv run pytest tests/cli tests/estimate -q` passes and `uv run ruff check src/superclaude/cli` passes.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: 6bfe932c7d930823e514bcc78d68d95539f03271
Diff against the start snapshot: diff --git a/src/superclaude/cli/estimate/cli.py b/src/superclaude/cli/estimate/cli.py
new file mode 100644
index 000000000..399273bed
--- /dev/null
+++ b/src/superclaude/cli/estimate/cli.py
@@ -0,0 +1,84 @@
+"""The ``superclaude estimate`` command group.
+
+Each verb calls the entry point of one promoted evidence module with that
+module's defaults (the estimation root is ``.dev/estimation`` under the working
+directory) and prints the one-line result the module printed when run as a
+script.
+"""
+
+from __future__ import annotations
+
+import click
+
+from superclaude.cli.estimate import (
+    acquire,
+    build_dataset,
+    rebuild,
+    survey,
+    table,
+    visibility,
+)
+
+
+@click.group(name="estimate")
+def estimate_group() -> None:
+    """Build and read the evidence behind the claim estimate."""
+
+
+@estimate_group.command("survey")
+def survey_command() -> None:
+    """Survey the owner's repositories for claim comments (read-only GitHub)."""
+    result = survey.run()
+    click.echo(
+        f"in scope: {len(result['in_scope'])}, "
+        f"out of scope: {len(result['out_of_scope'])}, "
+        f"unreadable: {len(result['unreadable'])}, "
+        f"recall check: {result['recall_check']}, "
+        f"complexity endpoint: {result['complexity_endpoint']}"
+    )
+
+
+@estimate_group.command("acquire")
+def acquire_command() -> None:
+    """Acquire the raw pages of every in-scope repository (read-only GitHub)."""
+    result = acquire.run()
+    for entry in result["repositories"]:
+        click.echo(
+            f"{entry['repository']} {entry['visibility']} "
+            f"files per kind: {entry['files']} items: {entry['items']}"
+        )
+
+
+@estimate_group.command("build-dataset")
+def build_dataset_command() -> None:
+    """Build the dataset from the pending pages, then finalize the snapshot."""
+    interval = (
+        visibility.pending_root(visibility.NON_PUBLIC, visibility.ROOT)
+        / "transcript-intervals.jsonl"
+    )
+    result = build_dataset.run(interval_path=interval)
+    click.echo(
+        f"included {result['included']}, excluded {result['excluded']}; "
+        f"manifest policy {result['policy_sha256'][:12]}"
+    )
+    click.echo(f"snapshot {build_dataset.finalize()}")
+
+
+@estimate_group.command("rebuild")
+@click.argument("first_snapshot_id")
+def rebuild_command(first_snapshot_id: str) -> None:
+    """Rebuild snapshot FIRST_SNAPSHOT_ID with the subsystem registry (no network)."""
+    click.echo(f"new snapshot {rebuild.rebuild(first_snapshot_id)}")
+
+
+@estimate_group.command("table")
+@click.argument("folder", type=click.Path())
+def table_command(folder: str) -> None:
+    """Write table.json and table-report.md into the snapshot FOLDER."""
+    result = table.run(folder)
+    click.echo(
+        f"table of snapshot {result['snapshot_id']}: "
+        f"{result['counts']['records']} records, "
+        f"{result['counts']['active_authoritative']} with authoritative "
+        "active hours"
+    )
diff --git a/src/superclaude/cli/main.py b/src/superclaude/cli/main.py
index 9d561f7ca..55e702451 100644
--- a/src/superclaude/cli/main.py
+++ b/src/superclaude/cli/main.py
@@ -595,5 +595,9 @@ from superclaude.cli.observe.commands import observe_group  # noqa: E402,I001  #
 
 main.add_command(observe_group, name="observe")
 
+from superclaude.cli.estimate.cli import estimate_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports
+
+main.add_command(estimate_group, name="estimate")
+
 if __name__ == "__main__":
     main()
diff --git a/tests/cli/test_estimate_registered.py b/tests/cli/test_estimate_registered.py
new file mode 100644
index 000000000..0c5b7b8ca
--- /dev/null
+++ b/tests/cli/test_estimate_registered.py
@@ -0,0 +1,60 @@
+"""Task 5: the ``estimate`` group is registered on the main CLI."""
+
+from __future__ import annotations
+
+import shutil
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.main import main
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+ESTIMATION = REPO_ROOT / ".dev" / "estimation"
+SNAPSHOT = ESTIMATION / "dataset" / "4ee616f7a807"
+SUBCOMMANDS = ["survey", "acquire", "build-dataset", "rebuild", "table"]
+
+
+def test_estimate_group_is_registered() -> None:
+    assert "estimate" in main.commands
+    # the neighbouring registration is untouched
+    assert "issue-pipeline" in main.commands
+    result = CliRunner().invoke(main, ["estimate", "--help"])
+    assert result.exit_code == 0
+    for name in SUBCOMMANDS:
+        assert name in result.output
+    assert "backtest" not in result.output
+
+
+@pytest.mark.parametrize("name", SUBCOMMANDS)
+def test_estimate_subcommand_help(name: str) -> None:
+    result = CliRunner().invoke(main, ["estimate", name, "--help"])
+    assert result.exit_code == 0
+    assert "Usage:" in result.output
+
+
+@pytest.mark.skipif(not SNAPSHOT.is_dir(), reason="snapshot folder is absent")
+def test_estimate_table_is_repeatable_and_matches_stored(tmp_path: Path) -> None:
+    root = tmp_path / "estimation"
+    scratch = root / "dataset" / SNAPSHOT.name
+    scratch.mkdir(parents=True)
+    for name in ("policy.json", "policy-hash.txt", "subsystems.json"):
+        shutil.copy(ESTIMATION / name, root / name)
+    for name in ("dataset.jsonl", "manifest.json", "rejects.jsonl"):
+        shutil.copy(SNAPSHOT / name, scratch / name)
+    outputs, files = [], []
+    for _ in range(2):
+        for name in ("table.json", "table-report.md"):
+            (scratch / name).unlink(missing_ok=True)
+        result = CliRunner().invoke(main, ["estimate", "table", str(scratch)])
+        assert result.exit_code == 0, result.output
+        outputs.append(result.output)
+        files.append(
+            {n: (scratch / n).read_bytes() for n in ("table.json", "table-report.md")}
+        )
+    assert outputs[0] == outputs[1]
+    assert outputs[0].count("\n") == 1
+    assert files[0] == files[1]
+    for name, data in files[0].items():
+        assert data == (SNAPSHOT / name).read_bytes()

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t5-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.
Test status outside the task: `uv run pytest tests/cli tests/estimate` shows 2 failures in tests/cli/eval/test_claude_process_adapter.py (test_ruff_flags_synthetic_anthropic_import_under_cli_eval and test_ruff_passes_on_real_adapter_module): they run `.venv/bin/python -m ruff`, and the venv has no ruff module (`uv run ruff` works through another install). That file is untouched by this task and the failures are environmental (unrelated-red). Judge the AC against what the task can change; cite the pytest runs of tests/cli/test_estimate_registered.py and tests/estimate.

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
