e603991a72cb37dd6b2084bc0350aec61a14cd3d
Review one task for spec compliance.

Task brief: ## Task 6: Register the `pending-list` verb

Depends on: Task 5

In `src/superclaude/cli/issue_pipeline/cli.py` add `pending_list_command`, registered with `@issue_pipeline_group.command("pending-list")` beside `claim_status_command` and `handoff_show_command`, with the options of source section 4: required `--approvals-dir` and `--worktrees-root` (paths), optional `--repo`, `--config` and `--all`. Argument handling follows `claim_status_command`: a repo that fails `gh.valid_repo` prints `refused:bad-repo` and exits 1; the config path comes from `_config_for_repo(repo)` or `_DEFAULT_CONFIG`; `cycle.load_config` supplies only `state_dir` and `repo` (the approvers file is not read), and a `cycle.ConfigError` prints `refused:<reason>` and exits 2; a repo that differs from the config repo prints `refused:repo-mismatch` and exits 1. Then call `discover.build`, add the config `repo`, and print one `json.dumps(result, sort_keys=True)` line. Closed refusals from `discover` print `refused:<word>` and exit 1; a successful read exits 0 even when `report` is not empty. Put the config loading in a small module-level helper so tests can replace it, as `_load_claim_inputs` allows for `claim-status`. The help text names the verb as read-only. Create `tests/issue_pipeline/test_pending_list_cli.py` and extend `tests/cli/test_issue_pipeline_registered.py`.

Acceptance criteria:
- `uv run superclaude issue-pipeline --help` lists `pending-list`, and `tests/cli/test_issue_pipeline_registered.py` asserts it, alongside the existing `plan-hash` assertion.
- CLI tests cover exit 0 with unadopted, report and files rows; `--all` adds the `adopted` and `governed` arrays; each refusal word with exit 1 (`bad-repo`, `repo-mismatch`, `store_missing`, `store_invalid`, `approvals-dir-missing`, `worktrees-root-missing`); a configuration error with exit 2; a missing required option is a usage error; the printed output holds only closed JSON and no issue or file text.
- Existing verbs and their tests are untouched: `tests/issue_pipeline/test_claim_status.py`, `test_handoff_cli.py`, `test_complete_cli.py`, `test_steps_check_cli.py` and `test_approval_record.py` pass; `src/superclaude/cli/main.py`, which registers `issue_pipeline_group`, needs no change.
- `make lint` reports nothing for the new and edited files.

AC ids (source order):
T6.AC1: `uv run superclaude issue-pipeline --help` lists `pending-list`, and `tests/cli/test_issue_pipeline_registered.py` asserts it, alongside the existing `plan-hash` assertion.
T6.AC2: CLI tests cover exit 0 with unadopted, report and files rows; `--all` adds the `adopted` and `governed` arrays; each refusal word with exit 1 (`bad-repo`, `repo-mismatch`, `store_missing`, `store_invalid`, `approvals-dir-missing`, `worktrees-root-missing`); a configuration error with exit 2; a missing required option is a usage error; the printed output holds only closed JSON and no issue or file text.
T6.AC3: Existing verbs and their tests are untouched: `tests/issue_pipeline/test_claim_status.py`, `test_handoff_cli.py`, `test_complete_cli.py`, `test_steps_check_cli.py` and `test_approval_record.py` pass; `src/superclaude/cli/main.py`, which registers `issue_pipeline_group`, needs no change.
T6.AC4: `make lint` reports nothing for the new and edited files.
Global constraints: ## Constraints

- Scope is option (c) of the source (section 1). Governed levels (`worktree`, `full`, `full-submit`) stay with the handoff duty (steps H1 to H10 of `src/superclaude/core/WORKER-CONTRACT.md`) and are only counted by the new command. Out of scope, each its own issue: a scheduler or wake timer (issue 757), any change to `/sc:sweep` or `src/superclaude/cli/sweep/`, any change to watcher launching, to the adoption row schema or to `dispatch.json`, a second claim store, and the proposed verbs of `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`.
- The command is read-only: no write, no lock, no rename, no subprocess, no network, no GitHub or ClickUp call, no migration save. Its output is data and authorizes nothing; claim-status, steps-check, the grant row and `adopt-create` still decide.
- Edit sources only under `src/superclaude/`, `tests/` and `docs/designs/`. The generated project mirrors made by `make sync-dev` are never edited by hand.
- Existing pinned tests must stay green. The wake-order bullet of the contract must stay word for word inside `docs/designs/issue-watcher-status-pipelines.md` (parity test in `tests/skills/test_worker_contract.py`); the step markers `(1) read` of `claim-status`, `(2) Leftover files`, `(3) Stage progress` and `(4) Continuations` keep their order. The write-sign scan of `tests/issue_watch/test_security_invariants.py` (only `complete.py` and `repo_init.py` may contain a write sign), the membership scan of `tests/issue_watch/test_membership_single_path.py`, and the import-boundary scan of `tests/issue_watch/test_module_boundaries.py` all cover the new module and the edited watcher files.
- The closed `report` word set is one module constant with seven words: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief`, `adoption-row-invalid`, `next-steps-unreadable` (source section 4.1) and `worktree-too-large` (source section 5, step 5, which section 4.1 omits). A `worktree-too-large` row carries the `worktree` path in place of an `issue`.
- The live run of source section 10 needs a test issue named by the owner and the outward-action grants of the contract. This plan only prepares its record; no task runs it, and every row stays `Not observed` until a run exists.
Start sha: e603991a72cb37dd6b2084bc0350aec61a14cd3d
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 94c6908b0..1cc70dc61 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -25,6 +25,7 @@ from . import (
     approval_record,
     claim_status,
     complete,
+    discover,
     handoff,
     plan_hash,
     reads,
@@ -917,6 +918,85 @@ def _claim_timeout() -> float | None:
     return cycle.GH_TIMEOUT_S
 
 
+# --- pending-list: read-only (issue 770) ---------------------------------------------
+
+
+def _load_pending_inputs(config_path: Path) -> tuple[Path, str]:
+    """The state directory and the repo of the watcher's configuration.
+
+    Only the two values the listing needs: the approvers file is not read.
+    """
+    config = cycle.load_config(config_path)
+    return config.state_dir, config.repo
+
+
+@issue_pipeline_group.command("pending-list")
+@click.option(
+    "--approvals-dir",
+    type=click.Path(path_type=Path),
+    required=True,
+    help="The coordinator's approvals directory; it must already exist.",
+)
+@click.option(
+    "--worktrees-root",
+    type=click.Path(path_type=Path),
+    required=True,
+    help="The project's own worktree folder; only its immediate children are read.",
+)
+@click.option(
+    "--repo",
+    default=None,
+    help="owner/name of the repository. Default: the `repo` key of --config. When both are "
+    "given and differ, the verb refuses with refused:repo-mismatch.",
+)
+@click.option(
+    "--config",
+    "config_path",
+    type=click.Path(path_type=Path),
+    default=None,
+    help="The watcher config to read. Default: the file in ~/.config/superclaude/issue-watch.d/ "
+    "whose `repo` key equals --repo, else ~/.config/superclaude/issue-watch.json.",
+)
+@click.option(
+    "--all",
+    "include_all",
+    is_flag=True,
+    help="Also list the adopted and governed claims (default: counts only).",
+)
+def pending_list_command(
+    approvals_dir: Path,
+    worktrees_root: Path,
+    repo: str | None,
+    config_path: Path | None,
+    include_all: bool,
+) -> None:
+    """Read-only: list the unadopted level-none claims and the new result and stage files.
+
+    Prints one JSON line. It is data, never an approval: claim-status, steps-check, the grant
+    row and adopt-create still decide. Writes nothing and prints no issue or file text.
+    """
+    if repo is not None and not gh.valid_repo(repo):
+        click.echo("refused:bad-repo")
+        raise SystemExit(_EXIT_REFUSED)
+    if config_path is None:
+        config_path = _config_for_repo(repo) or Path(_DEFAULT_CONFIG)
+    try:
+        state_dir, config_repo = _load_pending_inputs(config_path.expanduser())
+    except cycle.ConfigError as exc:
+        click.echo(f"refused:{exc.reason}")
+        raise SystemExit(_EXIT_CONFIG) from None
+    if repo is not None and repo.lower() != config_repo.lower():
+        click.echo("refused:repo-mismatch")
+        raise SystemExit(_EXIT_REFUSED)
+    try:
+        result = discover.build(state_dir, approvals_dir, worktrees_root, include_all)
+    except discover.Refused as exc:
+        click.echo(f"refused:{exc.word}")
+        raise SystemExit(_EXIT_REFUSED) from None
+    result["repo"] = config_repo
+    click.echo(json.dumps(result, sort_keys=True))
+
+
 # --- route-floor: the offline check of next-steps.md (issue 1083) ----------------------
 
 
diff --git a/tests/issue_pipeline/test_pending_list_cli.py b/tests/issue_pipeline/test_pending_list_cli.py
new file mode 100644
index 000000000..044e81731
--- /dev/null
+++ b/tests/issue_pipeline/test_pending_list_cli.py
@@ -0,0 +1,319 @@
+"""Issue 770: the read-only ``issue-pipeline pending-list`` verb.
+
+The verb loads the real watcher configuration file, reads a real ``dispatch.json``, real
+adoption rows and real worktree folders, and prints one closed JSON line. Nothing here is
+faked except the home directory.
+"""
+
+from __future__ import annotations
+
+import json
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.issue_pipeline import approval_record
+from superclaude.cli.issue_pipeline import cli as cli_mod
+from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
+from superclaude.cli.issue_watch import record
+from tests.issue_pipeline.test_discover import (
+    ROW_TIME,
+    World,
+    entry,
+    prompt,
+    put,
+    store,
+    tree_snapshot,
+    writers_forbidden,
+)
+from tests.issue_watch.conftest import PROJECT_ID
+
+REPO = "IronbellyOrg/IronClaude"
+SECRET = "SECRET-FILE-TEXT-77c1"
+
+TOP_KEYS = {"schema", "repo", "unadopted", "report", "files", "counts"}
+ROW_KEYS = {
+    "unadopted": {
+        "issue",
+        "stage",
+        "approval_event_id",
+        "claimed_at",
+        "level_source",
+        "ready",
+    },
+    "report": {"issue", "word"},
+    "files": {"issue", "kind", "worktree", "size", "copies"},
+    "adopted": {
+        "issue",
+        "stage",
+        "state",
+        "updated_at",
+        "claimed_at",
+        "level_source",
+    },
+    "governed": {"issue", "level", "claimed_at", "level_source"},
+}
+
+
+@pytest.fixture
+def world(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> World:
+    monkeypatch.setenv("HOME", str(tmp_path / "home"))
+    return World(tmp_path)
+
+
+def write_config(world: World, **extra: object) -> Path:
+    path = world.root.parent / "issue-watch.json"
+    raw = {
+        "schema_version": 1,
+        "project_id": PROJECT_ID,
+        "worktree": str(world.root.parent / "worktree"),
+        "approvers_file": str(world.root.parent / "no-such-approvers-file"),
+        "state_dir": str(world.state),
+        **extra,
+    }
+    path.write_text(json.dumps(raw))
+    return path
+
+
+def run(world: World, *args: str, config: bool = True):
+    argv = [
+        "pending-list",
+        "--approvals-dir",
+        str(world.approvals),
+        "--worktrees-root",
+        str(world.root),
+    ]
+    if config:
+        argv += ["--config", str(write_config(world))]
+    return CliRunner().invoke(issue_pipeline_group, [*argv, *args])
+
+
+def populate(world: World) -> None:
+    """One claim of each kind: unadopted, adopted, governed and a report row."""
+    approval_record.adopt_create(world.approvals, 2, "plan", ROW_TIME)
+    store(
+        world,
+        entry(1, launch_prompt=prompt(1, "none", "plan")),
+        entry(2, launch_prompt=prompt(2, "none", "plan")),
+        entry(3, launch_prompt=prompt(3, "full", "plan")),
+        entry(4),
+    )
+    put(world, "issue-1", 1, "result.md", SECRET)
+    put(world, "issue-1", 1, "stage.md", SECRET)
+
+
+def test_the_verb_is_listed_in_the_group_help_as_read_only() -> None:
+    top = CliRunner().invoke(issue_pipeline_group, ["--help"])
+    assert top.exit_code == 0 and "pending-list" in top.output
+    result = CliRunner().invoke(issue_pipeline_group, ["pending-list", "--help"])
+    assert result.exit_code == 0
+    for flag in ("--approvals-dir", "--worktrees-root", "--repo", "--config", "--all"):
+        assert flag in result.output
+    assert "read-only" in result.output.lower()
+
+
+def test_a_listing_prints_one_closed_json_line_with_unadopted_report_and_files(world):
+    populate(world)
+    result = run(world)
+    assert result.exit_code == 0, result.output
+    assert result.output.count("\n") == 1 and result.output.endswith("\n")
+    out = json.loads(result.output)
+    assert set(out) == TOP_KEYS
+    assert out["schema"] == "sc-pending-list/v1" and out["repo"] == REPO
+    assert [r["issue"] for r in out["unadopted"]] == [1]
+    assert out["report"] == [{"issue": 4, "word": "level-unknown"}]
+    assert [(r["issue"], r["kind"], r["copies"]) for r in out["files"]] == [
+        (1, "result", 1),
+        (1, "stage", 1),
+    ]
+    assert out["counts"] == {
+        "claimed": 4,
+        "unadopted": 1,
+        "adopted": 1,
+        "governed": 1,
+        "report": 1,
+        "files": 2,
+    }
+    assert result.output == json.dumps(out, sort_keys=True) + "\n"
+
+
+def test_a_successful_read_exits_zero_even_when_report_is_not_empty(world):
+    store(world, entry(4))
+    result = run(world)
+    assert result.exit_code == 0
+    assert json.loads(result.output)["counts"]["report"] == 1
+
+
+def test_the_all_flag_adds_the_adopted_and_governed_arrays(world):
+    populate(world)
+    out = json.loads(run(world, "--all").output)
+    assert set(out) == TOP_KEYS | {"adopted", "governed"}
+    assert [r["issue"] for r in out["adopted"]] == [2]
+    assert [r["issue"] for r in out["governed"]] == [3]
+    plain = json.loads(run(world).output)
+    assert plain["counts"] == out["counts"]
+    assert "adopted" not in plain and "governed" not in plain
+
+
+def test_the_output_holds_only_closed_keys_and_no_issue_or_file_text(world):
+    populate(world)
+    result = run(world, "--all")
+    out = json.loads(result.output)
+    assert SECRET not in result.output
+    for name, keys in ROW_KEYS.items():
+        for row in out[name]:
+            assert set(row) == keys, (name, row)
+    assert "approved" not in result.output.lower().replace("approval_event_id", "")
+
+
+@pytest.mark.parametrize(
+    ("fault", "word"),
+    [
+        ("bad-repo", "bad-repo"),
+        ("repo-mismatch", "repo-mismatch"),
+        ("store-missing", "store_missing"),
+        ("store-invalid", "store_invalid"),
+        ("approvals-missing", "approvals-dir-missing"),
+        ("root-missing", "worktrees-root-missing"),
+    ],
+)
+def test_each_closed_refusal_prints_its_word_and_exits_one(
+    world, tmp_path, fault, word
+):
+    if fault != "store-missing":
+        store(world, entry(1, launch_prompt=prompt(1, "none", "plan")))
+    args: list[str] = []
+    argv = [
+        "pending-list",
+        "--approvals-dir",
+        str(world.approvals),
+        "--worktrees-root",
+        str(world.root),
+        "--config",
+        str(write_config(world)),
+    ]
+    if fault == "bad-repo":
+        args = ["--repo", "not a repo"]
+    elif fault == "repo-mismatch":
+        args = ["--repo", "Other/Repo"]
+    elif fault == "store-invalid":
+        (world.state / record.STORE_FILE).write_text("{bad")
+    elif fault == "approvals-missing":
+        argv[2] = str(tmp_path / "typo")
+    elif fault == "root-missing":
+        argv[4] = str(tmp_path / "typo")
+    result = CliRunner().invoke(issue_pipeline_group, [*argv, *args])
+    assert result.exit_code == 1
+    assert result.output == f"refused:{word}\n"
+
+
+def test_a_repo_that_equals_the_configs_in_any_case_is_accepted(world):
+    store(world, entry(1, launch_prompt=prompt(1, "none", "plan")))
+    result = run(world, "--repo", REPO.upper())
+    assert result.exit_code == 0
+    assert json.loads(result.output)["repo"] == REPO
+
+
+def test_a_configuration_error_exits_two_with_its_word(world):
+    result = run(world, config=False)  # no --config and an empty home: no default file
+    assert result.exit_code == 2
+    assert result.output == "refused:config_invalid\n"
+    bad = world.root.parent / "bad.json"
+    bad.write_text("[]")
+    result = CliRunner().invoke(
+        issue_pipeline_group,
+        [
+            "pending-list",
+            "--approvals-dir",
+            str(world.approvals),
+            "--worktrees-root",
+            str(world.root),
+            "--config",
+            str(bad),
+        ],
+    )
+    assert result.exit_code == 2 and result.output == "refused:config_invalid\n"
+
+
+def test_a_missing_required_option_is_a_usage_error(world):
+    base = ["pending-list", "--approvals-dir", str(world.approvals)]
+    result = CliRunner().invoke(issue_pipeline_group, base)
+    assert result.exit_code == 2 and "--worktrees-root" in result.output
+    result = CliRunner().invoke(
+        issue_pipeline_group, ["pending-list", "--worktrees-root", str(world.root)]
+    )
+    assert result.exit_code == 2 and "--approvals-dir" in result.output
+
+
+def test_the_per_repository_config_is_found_from_the_repo_option(world, tmp_path):
+    store(world, entry(1, launch_prompt=prompt(1, "none", "plan")))
+    folder = tmp_path / "home" / ".config" / "superclaude" / "issue-watch.d"
+    folder.mkdir(parents=True)
+    path = write_config(world, repo=REPO)
+    (folder / "ironclaude.json").write_text(path.read_text())
+    result = CliRunner().invoke(
+        issue_pipeline_group,
+        [
+            "pending-list",
+            "--approvals-dir",
+            str(world.approvals),
+            "--worktrees-root",
+            str(world.root),
+            "--repo",
+            REPO,
+        ],
+    )
+    assert result.exit_code == 0, result.output
+    assert [r["issue"] for r in json.loads(result.output)["unadopted"]] == [1]
+
+
+def test_the_loader_returns_the_state_dir_and_repo_and_never_reads_approvers(world):
+    path = write_config(world, repo="Other/Repo")
+    before = tree_snapshot(world.state, world.root.parent / "issue-watch.json")
+    assert cli_mod._load_pending_inputs(path) == (world.state, "Other/Repo")
+    assert tree_snapshot(world.state, path) == before
+    assert not (world.root.parent / "no-such-approvers-file").exists()
+
+
+def test_the_verb_is_read_only_through_the_real_cli(world, tmp_path, monkeypatch):
+    launch_elsewhere = tmp_path / "launch-elsewhere"
+    steps = launch_elsewhere / ".dev" / "issues" / "10"
+    steps.mkdir(parents=True)
+    (steps / "issue-summary.md").write_text("s")
+    (steps / "next-steps.md").write_text("Stage: spec\nLevel: none\n")
+    approval_record.adopt_create(world.approvals, 11, "plan", ROW_TIME)
+    (world.approvals / "adoption-12-plan.json").write_text("junk")
+    cwd9 = world.cwd(9, steps="Stage: plan\nLevel: none\n")
+    store(
+        world,
+        entry(9, launch_cwd=cwd9),
+        entry(10, launch_cwd=str(launch_elsewhere)),
+        entry(11, launch_prompt=prompt(11, "none", "plan")),
+        entry(12, launch_prompt=prompt(12, "none", "plan")),
+        entry(13, launch_prompt=prompt(13, "worktree", "plan")),
+    )
+    put(world, "issue-9", 9, "result.md")
+    put(world, "issue-10", 10, "stage.md")
+    config = write_config(world)  # written before the snapshot, so it is part of it
+    roots = (world.state, world.approvals, world.root, launch_elsewhere, config)
+    before = tree_snapshot(*roots)
+    with writers_forbidden(monkeypatch) as attempts:
+        result = CliRunner().invoke(
+            issue_pipeline_group,
+            [
+                "pending-list",
+                "--approvals-dir",
+                str(world.approvals),
+                "--worktrees-root",
+                str(world.root),
+                "--config",
+                str(config),
+                "--all",
+            ],
+        )
+    assert attempts == []
+    assert result.exit_code == 0, result.output
+    assert tree_snapshot(*roots) == before
+    out = json.loads(result.output)
+    assert out["counts"]["claimed"] == 5 and out["counts"]["files"] == 2
diff --git a/tests/cli/test_issue_pipeline_registered.py b/tests/cli/test_issue_pipeline_registered.py
index 1d132f094..a744e9eb1 100644
--- a/tests/cli/test_issue_pipeline_registered.py
+++ b/tests/cli/test_issue_pipeline_registered.py
@@ -13,3 +13,4 @@ def test_issue_pipeline_group_is_registered() -> None:
     result = CliRunner().invoke(main, ["issue-pipeline", "--help"])
     assert result.exit_code == 0
     assert "plan-hash" in result.output
+    assert "pending-list" in result.output  # issue 770: the read-only wake listing

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:54:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-770
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-770
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): the verb adds a command to `issue_pipeline_group` in src/superclaude/cli/issue_pipeline/cli.py; the group is registered by src/superclaude/cli/main.py (unchanged, it registers the group object, so the new verb needs no edit there). The new importer of `discover` is cli.py itself (`discover.build`, `discover.Refused`). The existing verbs and their tests were not edited. Verification run for this task: `uv run pytest tests/issue_pipeline tests/cli/test_issue_pipeline_registered.py -q` gave 1119 passed; `make lint` printed "All checks passed!". A wider run (`tests/issue_pipeline tests/issue_watch tests/cli tests/skills`) gave 12183 passed and 5 failures that this change does not touch: `tests/cli/test_verify_sync_hooks.py` (3 tests; `make verify-sync` reports drift because `.claude/` in this worktree was never synced) and `tests/cli/eval/test_claude_process_adapter.py` (2 tests; `python -m ruff` is "No module named ruff" in the venv).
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
