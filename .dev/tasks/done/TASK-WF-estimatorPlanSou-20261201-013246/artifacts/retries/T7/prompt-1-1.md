eac261b615a767654bcbcdaf7f3cf840dc2415bd
Review one task for spec compliance.

Task brief: ## Task 7: Build the reference table `data/estimate-table.json` with a `build-table` command

Depends on: Task 5, Task 6

Add `build-table` to `src/superclaude/cli/estimate/cli.py` and a module `src/superclaude/cli/estimate/estimate_table.py` that reads a finalized snapshot (`dataset.jsonl`, `table.json`, `manifest.json` of `.dev/estimation/dataset/4ee616f7a807/`), the policy `.dev/estimation/policy.json`, the registry `.dev/estimation/subsystems.json` and `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` (an option names it; the installed skill path is the default), and writes `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` (design section 3.2) in the deterministic JSON style of `build_dataset.dumps`. The header holds exactly these fields: `schema_version`, `snapshot_date` (the `raw_data_captured` value of the manifest), `source_commit` (a required option `--source-commit`, recorded as given, so the same arguments give the same bytes), `dataset_sha256` (of `dataset.jsonl`), `registry_sha256`, `definitions_sha256`, `repositories_covered` (the public repositories of the manifest), `policies` (`gap_rule`, `idle_thresholds_s`, `primary_idle_s` as `null`, `clock_end` as `null`, `range_quantiles` as the illustration of `policy.json`), and `adopted_arm` as `null`. `definitions_sha256` is the SHA-256 of `refs/estimate.md` with its constants block (the fenced block that holds `estimate_constants`) removed, so that Clay changing an owner value never invalidates the table. The body holds aggregates only (no record, no issue number, no repository other than public ones): for each class of the two families of `table.json` (issue type plus recorded complexity word; issue type plus `complex` or `not-complex`) and each idle threshold, n, p25, p50, p75, min and max of active hours and of elapsed hours at both clock ends, the same figures for each overhead component kept apart (human wait, interruption, downtime) and for their share of working time, and the class-to-class p50 step ratios with both n (`ratios` of `table.json`). No class is marked thin in the file (the floor is an owner value); n is stored so the lookup applies the floor. Create the `data/` folder (no skill has one today) and leave the built table in it as the shipped table.

Acceptance criteria:
- T7.AC1: `uv run superclaude estimate build-table --snapshot .dev/estimation/dataset/4ee616f7a807 --source-commit <hash> --out <path>` run twice gives byte-identical files, and a test in `tests/estimate/test_estimate_table.py` compares every figure of at least five classes with the same figure in `.dev/estimation/dataset/4ee616f7a807/table.json` (skipped when the snapshot is absent).
- T7.AC2: A test greps the written file and finds no `#` followed by a digit, no `record_key`, no `<non-public repository>`, no `<non-public repository>` and no path of `.dev/estimation/local/`, and asserts the header has exactly the fields above.
- T7.AC3: A test changes only the constants block of a copy of `refs/estimate.md` (for example `floor` to 5) and shows `definitions_sha256` unchanged, then changes a definition sentence and shows it changed.
- T7.AC4: A test in `tests/estimate/test_estimate_table.py` (no skip except when the registry file `.dev/estimation/subsystems.json` is absent) reads the SHIPPED `data/estimate-table.json`, the shipped `refs/estimate.md` and the registry and fails when `registry_sha256` or `definitions_sha256` of the shipped table differs from the files (requirement FR-67).
- T7.AC5: `tests/skills/test_issue_protocol.py:941-983` still pass with the `data/` file present, and `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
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
Start sha: eac261b615a767654bcbcdaf7f3cf840dc2415bd
Diff against the start snapshot: diff --git a/src/superclaude/cli/estimate/cli.py b/src/superclaude/cli/estimate/cli.py
index 399273bed..e4eafd5a4 100644
--- a/src/superclaude/cli/estimate/cli.py
+++ b/src/superclaude/cli/estimate/cli.py
@@ -13,6 +13,7 @@ import click
 from superclaude.cli.estimate import (
     acquire,
     build_dataset,
+    estimate_table,
     rebuild,
     survey,
     table,
@@ -82,3 +83,42 @@ def table_command(folder: str) -> None:
         f"{result['counts']['active_authoritative']} with authoritative "
         "active hours"
     )
+
+
+@estimate_group.command("build-table")
+@click.option(
+    "--snapshot",
+    required=True,
+    type=click.Path(exists=True, file_okay=False),
+    help="Finalized snapshot folder, for example .dev/estimation/dataset/<id>.",
+)
+@click.option(
+    "--source-commit", required=True, help="Commit hash recorded in the header."
+)
+@click.option(
+    "--out",
+    default=str(estimate_table.TABLE_PATH),
+    show_default=True,
+    type=click.Path(dir_okay=False),
+    help="Where to write the table.",
+)
+@click.option(
+    "--definitions",
+    default=str(estimate_table.DEFINITIONS_PATH),
+    show_default=True,
+    type=click.Path(exists=True, dir_okay=False),
+    help="The definitions file whose hash goes into the header.",
+)
+def build_table_command(
+    snapshot: str, source_commit: str, out: str, definitions: str
+) -> None:
+    """Write the shipped reference table from a finalized SNAPSHOT."""
+    try:
+        result = estimate_table.run(snapshot, source_commit, out, definitions)
+    except (estimate_table.EstimateTableError, build_dataset.PolicyMismatch) as exc:
+        raise click.ClickException(str(exc)) from exc
+    head = result["header"]
+    click.echo(
+        f"wrote {out}: snapshot {head['snapshot_date']}, "
+        f"{sum(len(f['classes']) for f in result['families'])} classes"
+    )
diff --git a/src/superclaude/cli/estimate/estimate_table.py b/src/superclaude/cli/estimate/estimate_table.py
new file mode 100644
index 000000000..d72cfa6cf
--- /dev/null
+++ b/src/superclaude/cli/estimate/estimate_table.py
@@ -0,0 +1,135 @@
+"""Build the shipped reference table ``data/estimate-table.json`` from a finalized snapshot.
+
+Run from the repository root: ``uv run superclaude estimate build-table --snapshot
+.dev/estimation/dataset/<id> --source-commit <hash>``.
+
+The file holds a header and aggregates only (design section 3.2): per class of each
+family of ``table.json`` (issue type plus the recorded complexity word; issue type plus
+``complex`` or ``not-complex``) and each idle threshold, n, p25, p50, p75, min and max of
+active hours, of elapsed hours at both clock ends and of each overhead component (human
+wait, interruption, downtime) in hours and as a share of working time, and the class to
+class p50 step ratios with both n. No class is marked thin (the floor is an owner value,
+so the lookup applies it to the stored n). No record, issue number, record key or
+non-public repository is written. The same arguments give the same bytes.
+
+``definitions_sha256`` rule (copied exactly by the standalone lookup script, see
+``definitions_hash``): take the text of ``refs/estimate.md``; find the fenced code block
+whose lines contain ``estimate_constants`` (a fence line is a line whose first
+non-blank characters are three backticks; the block runs from its opening fence line to
+the next fence line); remove every line from the opening fence line to the closing fence
+line, inclusive; encode the remaining text as UTF-8 and take its SHA-256. A text with no
+such block, or with more than one, is an error. Changing an owner value inside the block
+therefore never changes the hash.
+"""
+
+from __future__ import annotations
+
+import json
+import re
+from pathlib import Path
+
+from superclaude.cli.estimate import build_dataset, table
+
+SCHEMA_VERSION = "1"
+DEFINITIONS_PATH = Path("src/superclaude/skills/sc-issue-protocol/refs/estimate.md")
+TABLE_PATH = Path("src/superclaude/skills/sc-issue-protocol/data/estimate-table.json")
+CONSTANTS_KEY = "estimate_constants"
+FENCE = "```"
+# Nothing here may reach the shipped file: record, issue number, non-public repository, local data.
+FORBIDDEN = re.compile(r"#\d|record_key|<non-public repository>|<non-public repository>|\.dev/estimation/local")
+
+
+class EstimateTableError(Exception):
+    """A snapshot or definitions file the table build refuses."""
+
+
+def definitions_hash(text):
+    """SHA-256 (hex) of ``text`` with the fenced block that holds ``estimate_constants`` removed."""
+    lines = text.splitlines(keepends=True)
+    blocks, opened = [], None
+    for i, line in enumerate(lines):
+        if not line.lstrip().startswith(FENCE):
+            continue
+        if opened is None:
+            opened = i
+        else:
+            blocks.append((opened, i))
+            opened = None
+    hits = [b for b in blocks if any(CONSTANTS_KEY in ln for ln in lines[b[0] : b[1]])]
+    if len(hits) != 1:
+        raise EstimateTableError(
+            f"expected one fenced block holding {CONSTANTS_KEY}, found {len(hits)}"
+        )
+    start, end = hits[0]
+    kept = "".join(lines[:start] + lines[end + 1 :])
+    return build_dataset.sha256_bytes(kept.encode("utf-8"))
+
+
+def _public_repositories(manifest):
+    return sorted(
+        r["repository"] for r in manifest["repositories"] if r["visibility"] == "public"
+    )
+
+
+def build(snapshot, source_commit, definitions=DEFINITIONS_PATH):
+    """The table dict of a snapshot folder (``<estimation root>/dataset/<id>``)."""
+    if not source_commit:
+        raise EstimateTableError("--source-commit is required")
+    snapshot, definitions = Path(snapshot), Path(definitions)
+    root = snapshot.resolve().parents[1]
+    policy, policy_sha, _ = build_dataset.check_policy(root)
+    manifest = json.loads((snapshot / "manifest.json").read_text(encoding="utf-8"))
+    if (
+        manifest["policy_sha256"] != policy_sha
+        or manifest["snapshot_id"] != snapshot.name
+    ):
+        raise EstimateTableError(
+            f"{snapshot}: the manifest does not match policy.json or the folder name"
+        )
+    registry_sha = build_dataset.file_hash(root / "subsystems.json")
+    if registry_sha is None or registry_sha != manifest.get("registry_sha256"):
+        raise EstimateTableError(
+            f"{root / 'subsystems.json'} differs from the registry the snapshot was built with"
+        )
+    dataset = snapshot / "dataset.jsonl"
+    built = table.build_table(table.load(dataset), policy, manifest)
+    stored = (snapshot / "table.json").read_text(encoding="utf-8")
+    if stored != build_dataset.dumps(built) + "\n":
+        raise EstimateTableError(
+            f"{snapshot / 'table.json'} is not the table of {dataset.name}; run `estimate table` first"
+        )
+    return {
+        "header": {
+            "schema_version": SCHEMA_VERSION,
+            "snapshot_date": manifest["raw_data_captured"],
+            "source_commit": source_commit,
+            "dataset_sha256": build_dataset.sha256_bytes(dataset.read_bytes()),
+            "registry_sha256": registry_sha,
+            "definitions_sha256": definitions_hash(
+                definitions.read_bytes().decode("utf-8")
+            ),
+            "repositories_covered": _public_repositories(manifest),
+            "policies": {
+                "gap_rule": policy["gap_rule"]["rule"],
+                "idle_thresholds_s": built["idle_thresholds_seconds"],
+                "primary_idle_s": None,
+                "clock_end": None,
+                "range_quantiles": list(policy["range_quantiles"]["illustration"]),
+            },
+            "adopted_arm": None,
+        },
+        "families": built["families"],
+    }
+
+
+def run(snapshot, source_commit, out=TABLE_PATH, definitions=DEFINITIONS_PATH):
+    """Write the table to ``out`` and return it."""
+    result = build(snapshot, source_commit, definitions)
+    text = build_dataset.dumps(result, order=("header", "families")) + "\n"
+    found = FORBIDDEN.search(text)
+    if found:
+        raise EstimateTableError(f"the table would hold {found.group()!r}")
+    out = Path(out)
+    out.parent.mkdir(parents=True, exist_ok=True)
+    out.write_bytes(text.encode("utf-8"))
+    return result
diff --git a/tests/estimate/test_estimate_table.py b/tests/estimate/test_estimate_table.py
new file mode 100644
index 000000000..2c3f2162a
--- /dev/null
+++ b/tests/estimate/test_estimate_table.py
@@ -0,0 +1,215 @@
+"""Task 7: the shipped reference table and the ``estimate build-table`` command."""
+
+from __future__ import annotations
+
+import hashlib
+import json
+import re
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.estimate import estimate_table as et
+from superclaude.cli.main import main
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+ESTIMATION = REPO_ROOT / ".dev" / "estimation"
+SNAPSHOT = ESTIMATION / "dataset" / "4ee616f7a807"
+REGISTRY = ESTIMATION / "subsystems.json"
+SKILL = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-issue-protocol"
+DEFINITIONS = SKILL / "refs" / "estimate.md"
+SHIPPED = SKILL / "data" / "estimate-table.json"
+COMMIT = "0123456789abcdef0123456789abcdef01234567"
+HEADER_FIELDS = {
+    "schema_version",
+    "snapshot_date",
+    "source_commit",
+    "dataset_sha256",
+    "registry_sha256",
+    "definitions_sha256",
+    "repositories_covered",
+    "policies",
+    "adopted_arm",
+}
+POLICY_FIELDS = {
+    "gap_rule",
+    "idle_thresholds_s",
+    "primary_idle_s",
+    "clock_end",
+    "range_quantiles",
+}
+
+needs_snapshot = pytest.mark.skipif(
+    not (SNAPSHOT / "table.json").is_file() or not REGISTRY.is_file(),
+    reason="snapshot folder or registry is absent",
+)
+
+
+def sha(data: bytes) -> str:
+    return hashlib.sha256(data).hexdigest()
+
+
+def load(path: Path):
+    return json.loads(path.read_text(encoding="utf-8"), parse_float=Decimal)
+
+
+@pytest.fixture(scope="module")
+def built(tmp_path_factory) -> Path:
+    out = tmp_path_factory.mktemp("table") / "estimate-table.json"
+    et.run(SNAPSHOT, COMMIT, out, DEFINITIONS)
+    return out
+
+
+# ---- the build ----
+
+
+@needs_snapshot
+def test_two_builds_are_byte_identical(tmp_path, built):
+    again = tmp_path / "again.json"
+    result = CliRunner().invoke(
+        main,
+        [
+            "estimate",
+            "build-table",
+            "--snapshot",
+            str(SNAPSHOT),
+            "--source-commit",
+            COMMIT,
+            "--out",
+            str(again),
+            "--definitions",
+            str(DEFINITIONS),
+        ],
+    )
+    assert result.exit_code == 0, result.output
+    assert again.read_bytes() == built.read_bytes()
+
+
+@needs_snapshot
+def test_every_figure_of_every_class_matches_the_snapshot_table(built):
+    stored = load(SNAPSHOT / "table.json")
+    ours = load(built)
+    assert [f["name"] for f in ours["families"]] == [
+        f["name"] for f in stored["families"]
+    ]
+    checked = 0
+    for mine, theirs in zip(ours["families"], stored["families"]):
+        assert mine["ratios"] == theirs["ratios"]
+        assert mine["class_key"] == theirs["class_key"]
+        assert len(mine["classes"]) == len(theirs["classes"])
+        for a, b in zip(mine["classes"], theirs["classes"]):
+            assert a == b
+            checked += 1
+    assert checked >= 5
+    assert ours["header"]["policies"]["idle_thresholds_s"] == [
+        int(t) for t in stored["idle_thresholds_seconds"]
+    ]
+
+
+@needs_snapshot
+def test_header_has_exactly_the_listed_fields(built):
+    header = load(built)["header"]
+    assert set(header) == HEADER_FIELDS
+    assert set(header["policies"]) == POLICY_FIELDS
+    assert header["schema_version"] == "1"
+    assert header["source_commit"] == COMMIT
+    assert header["adopted_arm"] is None
+    assert header["policies"]["primary_idle_s"] is None
+    assert header["policies"]["clock_end"] is None
+    assert header["policies"]["range_quantiles"] == ["p25", "p50", "p75"]
+    assert header["repositories_covered"] == ["IronbellyOrg/IronClaude"]
+    manifest = json.loads((SNAPSHOT / "manifest.json").read_text())
+    assert header["snapshot_date"] == manifest["raw_data_captured"]
+    assert header["registry_sha256"] == manifest["registry_sha256"]
+    assert header["dataset_sha256"] == sha((SNAPSHOT / "dataset.jsonl").read_bytes())
+
+
+@needs_snapshot
+def test_no_class_is_marked_thin(built):
+    assert not re.search(r"thin", built.read_text(encoding="utf-8"))
+
+
+FORBIDDEN = [r"#\d", "record_key", "<non-public repository>", "<non-public repository>", r"\.dev/estimation/local"]
+
+
+@needs_snapshot
+@pytest.mark.parametrize("pattern", FORBIDDEN)
+def test_written_file_holds_no_record_or_private_name(built, pattern):
+    assert re.search(pattern, built.read_text(encoding="utf-8")) is None
+
+
+@needs_snapshot
+def test_build_refuses_a_missing_source_commit(tmp_path):
+    result = CliRunner().invoke(
+        main,
+        ["estimate", "build-table", "--snapshot", str(SNAPSHOT)],
+    )
+    assert result.exit_code != 0
+    assert "--source-commit" in result.output
+
+
+# ---- definitions_sha256 ----
+
+
+def test_constants_block_changes_leave_the_definitions_hash_unchanged():
+    text = DEFINITIONS.read_bytes().decode("utf-8")
+    changed = text.replace('"floor": null', '"floor": 5')
+    assert changed != text
+    assert et.definitions_hash(changed) == et.definitions_hash(text)
+
+
+def test_a_definition_sentence_change_changes_the_hash():
+    text = DEFINITIONS.read_bytes().decode("utf-8")
+    changed = text.replace("Definition: complexity.", "Definition: complexity!", 1)
+    assert changed != text
+    assert et.definitions_hash(changed) != et.definitions_hash(text)
+
+
+def test_definitions_hash_rule_on_a_small_text():
+    block = '```json\n{"estimate_constants": {"floor": null}}\n```\n'
+    other = "```text\nkept\n```\n"
+    text = f"head\n{other}{block}tail\n"
+    assert et.definitions_hash(text) == sha(f"head\n{other}tail\n".encode())
+
+
+@pytest.mark.parametrize(
+    "text",
+    [
+        "no block\n",
+        '```json\n{"estimate_constants": 1}\n```\n```json\n{"estimate_constants": 2}\n```\n',
+    ],
+)
+def test_definitions_hash_needs_exactly_one_constants_block(text):
+    with pytest.raises(et.EstimateTableError):
+        et.definitions_hash(text)
+
+
+# ---- the shipped table ----
+
+
+def test_shipped_table_exists_and_is_valid_json():
+    table = load(SHIPPED)
+    assert set(table) == {"header", "families"}
+    assert set(table["header"]) == HEADER_FIELDS
+
+
+@pytest.mark.skipif(not REGISTRY.is_file(), reason="registry file is absent")
+def test_shipped_table_matches_the_registry_and_the_definitions():
+    header = load(SHIPPED)["header"]
+    assert header["registry_sha256"] == sha(REGISTRY.read_bytes())
+    assert header["definitions_sha256"] == et.definitions_hash(
+        DEFINITIONS.read_bytes().decode("utf-8")
+    )
+
+
+def test_shipped_table_passes_the_skill_folder_text_checks():
+    text = SHIPPED.read_text(encoding="utf-8")
+    assert "src/superclaude/" not in text
+    assert "{owner}/{repo}" not in text
+    for pattern in FORBIDDEN:
+        assert re.search(pattern, text) is None
+    assert not re.search(
+        r"\b(?:git\s+(?:add|commit|push|merge|stash)|gh\s+(?:pr|api))(?![\w-])", text
+    )

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t7-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.
Not inlined: src/superclaude/skills/sc-issue-protocol/data/estimate-table.json is the generated shipped table (about 65 KB, header plus `families`); read it from the file. The build arguments are in ./artifacts/t7-build-args.txt of the package.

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
