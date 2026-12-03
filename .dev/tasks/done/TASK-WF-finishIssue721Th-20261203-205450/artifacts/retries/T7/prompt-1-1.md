0c53c506b059e9f11493eaf60a2ecddf90a8b722
Review one task for spec compliance.

Task brief: 
## Task 7: Let `build-table` record the adopted arm

Depends on: Task 6

`build` in `src/superclaude/cli/estimate/estimate_table.py` hard-codes `"adopted_arm": None` in the header (line 123), and `_headline` in `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` (starts at line 1467; the test `table["header"]["adopted_arm"] is not None` is at line 1479) writes the class p50 as the `Effort estimate:` only when that header value is not null. Add an optional `adopted_arm` argument to `build` and `run` of `estimate_table.py` and a `--adopted-arm TEXT` option to `build_table_command` in `src/superclaude/cli/estimate/cli.py` (default none, so every existing call keeps its output). Extend `tests/estimate/test_estimate_table.py` with a test that the option puts the text in the header and that without it the header stays `null`.

Acceptance criteria:
- T7.AC1: `uv run superclaude estimate build-table --help` lists `--adopted-arm`; a run without it, with `--source-commit` set to the value `jq -r .header.source_commit src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` prints (the value Task 6 used, never the new HEAD), writes a table byte-identical to the one of Task 6.
- T7.AC2: The new test in `tests/estimate/test_estimate_table.py` fails when the option is ignored.
- T7.AC3: `uv run pytest tests/estimate/test_estimate_table.py tests/cli/test_estimate_registered.py tests/skills/test_issue_estimate_lookup.py -q` passes.
Global constraints: 
## Constraints

- The owner's brief is `.dev/issues/721/owner-wrapup-1.md`; its decisions are final and are restated in the tasks. Owner values: floor 3, primary idle threshold 900 seconds, clock end `merge`, range quantiles p25 and p75, no extra allowance (`allowance_form` `total_share` with `allowance` 0), simple versus medium line recomputed from the rebuilt data (4 hours unless the data moves it). Acceptance margin, confusion cap and minimum evaluable coverage (id O-9) are "not applicable: no earlier estimator, owner decision 3 Dec 2026". Do not build `superclaude estimate backtest`.
- Work on the branch `clayphi/issue-721-wrapup` (already created from `origin/integration`). Never commit to `integration`, `master` or `main`. Never merge. Never force-push. Never add a remote. Push and the pull request are made by the coordinator session with `/sc:pr-submit --monitor 3`, not by a task. After the pull request is open and its reviews are handled, the coordinator (not a task) writes `.dev/issues/721/result.md` as `owner-wrapup-1.md` asks under "Report back": the new coverage counts, the final values, what the table says for the classes that now have a figure, anything the code refused, and the pull request link. Task 3, Task 4 and Task 9 leave the figures for that report in their evidence files.
- Use UV for every Python run (`uv run pytest`, `uv run python -I`, `uv run superclaude ...`). No network call is needed or allowed in this plan (`rebuild` is offline).
- Commit nothing from a non-public repository: everything under `.dev/estimation/local/` stays ignored by `.dev/estimation/.gitignore`. Public and non-public records stay in their own folders as the snapshot rules say.
- Edit skill text only under `src/superclaude/skills/sc-issue-protocol/`; run `make sync-dev` then `make verify-sync` after a skill text change. The dev copies that `make sync-dev` writes under `.claude/` are never staged and `git add -f` is never used.
- `.dev/tasks/` is always staged with `git add .dev/tasks` when a commit is made. Commit messages end with the line `Co-Authored-By: Claude Code <noreply@anthropic.com>`. Untracked `.dev/issues/` and `.dev/reflect/` files may stay untracked.
- Order matters: `policy.json` is edited before the dataset is rebuilt (a snapshot records the policy hash and `estimate build-table` refuses a mismatch), and `data/estimate-table.json` is rebuilt after the last edit of `refs/estimate.md` (its header holds the definitions hash and the lookup refuses a table whose hash differs).
- Snapshot names: `4af79006e845` is the first snapshot (it holds `survey.json`, `survey-local.json`, `raw/` and `transcript-intervals.jsonl`, and is the input of the rebuild); `4ee616f7a807` is the old rebuilt dataset (the one the old counts 7, 16 and 32 of its 55 public records come from, and the one several tests name). The rebuild writes a third snapshot, called the new snapshot below, and its id is read from the command output.
Start sha: 0c53c506b059e9f11493eaf60a2ecddf90a8b722
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/estimate/cli.py b/src/superclaude/cli/estimate/cli.py
index f7cb023b1..1e1a1e0c6 100644
--- a/src/superclaude/cli/estimate/cli.py
+++ b/src/superclaude/cli/estimate/cli.py
@@ -146,12 +146,23 @@ def collect_command(root: str, checkouts: tuple[str, ...]) -> None:
     type=click.Path(exists=True, dir_okay=False),
     help="The definitions file whose hash goes into the header.",
 )
+@click.option(
+    "--adopted-arm",
+    default=None,
+    help="Text the header records for the adopted arm (default: none, the header holds null).",
+)
 def build_table_command(
-    snapshot: str, source_commit: str, out: str, definitions: str
+    snapshot: str,
+    source_commit: str,
+    out: str,
+    definitions: str,
+    adopted_arm: str | None,
 ) -> None:
     """Write the shipped reference table from a finalized SNAPSHOT."""
     try:
-        result = estimate_table.run(snapshot, source_commit, out, definitions)
+        result = estimate_table.run(
+            snapshot, source_commit, out, definitions, adopted_arm
+        )
     except (estimate_table.EstimateTableError, build_dataset.PolicyMismatch) as exc:
         raise click.ClickException(str(exc)) from exc
     head = result["header"]
diff --git a/src/superclaude/cli/estimate/estimate_table.py b/src/superclaude/cli/estimate/estimate_table.py
index 90ab73ac1..1874862f2 100644
--- a/src/superclaude/cli/estimate/estimate_table.py
+++ b/src/superclaude/cli/estimate/estimate_table.py
@@ -75,8 +75,11 @@ def _public_repositories(manifest):
     )
 
 
-def build(snapshot, source_commit, definitions=DEFINITIONS_PATH):
-    """The table dict of a snapshot folder (``<estimation root>/dataset/<id>``)."""
+def build(snapshot, source_commit, definitions=DEFINITIONS_PATH, adopted_arm=None):
+    """The table dict of a snapshot folder (``<estimation root>/dataset/<id>``).
+
+    ``adopted_arm`` is the text the header records for the arm the claim adopts (null until one is adopted).
+    """
     if not source_commit:
         raise EstimateTableError("--source-commit is required")
     snapshot, definitions = Path(snapshot), Path(definitions)
@@ -120,15 +123,21 @@ def build(snapshot, source_commit, definitions=DEFINITIONS_PATH):
                 "clock_end": None,
                 "range_quantiles": list(policy["range_quantiles"]["illustration"]),
             },
-            "adopted_arm": None,
+            "adopted_arm": adopted_arm,
         },
         "families": built["families"],
     }
 
 
-def run(snapshot, source_commit, out=TABLE_PATH, definitions=DEFINITIONS_PATH):
+def run(
+    snapshot,
+    source_commit,
+    out=TABLE_PATH,
+    definitions=DEFINITIONS_PATH,
+    adopted_arm=None,
+):
     """Write the table to ``out`` and return it."""
-    result = build(snapshot, source_commit, definitions)
+    result = build(snapshot, source_commit, definitions, adopted_arm)
     text = build_dataset.dumps(result, order=("header", "families")) + "\n"
     found = FORBIDDEN.search(text)
     if found:
diff --git a/tests/estimate/test_estimate_table.py b/tests/estimate/test_estimate_table.py
index 53e068d8f..253542120 100644
--- a/tests/estimate/test_estimate_table.py
+++ b/tests/estimate/test_estimate_table.py
@@ -126,6 +126,27 @@ def test_header_has_exactly_the_listed_fields(built):
     assert header["dataset_sha256"] == sha((SNAPSHOT / "dataset.jsonl").read_bytes())
 
 
+@needs_snapshot
+def test_adopted_arm_option_is_recorded_in_the_header_and_defaults_to_null(
+    tmp_path, built
+):
+    out = tmp_path / "adopted.json"
+    args = ["estimate", "build-table", "--snapshot", str(SNAPSHOT)]
+    args += ["--source-commit", COMMIT, "--out", str(out)]
+    args += ["--definitions", str(DEFINITIONS)]
+    result = CliRunner().invoke(main, args + ["--adopted-arm", "class-median"])
+    assert result.exit_code == 0, result.output
+    assert load(out)["header"]["adopted_arm"] == "class-median"
+    # the option changes nothing but that one header value
+    plain = load(built)
+    plain["header"]["adopted_arm"] = "class-median"
+    assert load(out) == plain
+    # the API takes the same argument, and without it the header stays null
+    assert et.build(SNAPSHOT, COMMIT, DEFINITIONS, "x")["header"]["adopted_arm"] == "x"
+    assert et.build(SNAPSHOT, COMMIT, DEFINITIONS)["header"]["adopted_arm"] is None
+    assert load(built)["header"]["adopted_arm"] is None
+
+
 @needs_snapshot
 def test_no_class_is_marked_thin(built):
     assert not re.search(r"thin", built.read_text(encoding="utf-8"))


Codegraph context
index_state: fresh
checked_at: 2026-12-03T20:32:18Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721
call codegraph only when index_state: fresh, never to widen scope
Q2b: symbols whose signature changed: estimate_table.build, estimate_table.run, cli.build_table_command (new optional argument adopted_arm, default None).
Dependents outside the touched set (Grep over *.py): none. The only callers of estimate_table.run and estimate_table.build are cli.py:163 (touched) and tests/estimate/test_estimate_table.py (touched); the shipped table checks in tests/estimate/test_table.py, tests/cli/test_estimate_registered.py and tests/skills/test_issue_estimate_lookup.py read the table file only.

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
