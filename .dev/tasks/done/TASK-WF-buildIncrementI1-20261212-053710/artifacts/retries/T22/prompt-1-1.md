00802609adc466ae8faaf40dc22a591fc0d6ca72
Review one task for spec compliance.

Task brief: ## Task 22: Build the watcher name drift test

Depends on: Task 1, Task 2

Create `tests/skills/iteration_plan/test_names_match_watcher.py` as design section 14 describes, modeled on the helper-name comparison in `tests/skills/test_issue_prepare.py` (around its watcher-name checks): the `release` names of the example config fixture (`tests/skills/iteration_plan/fixtures/team-sample.json`, made in Task 2) equal `APPROVAL_FIELD_NAME` and `APPROVAL_FIELD_VALUE` of `src/superclaude/cli/issue_watch/predicates.py`, `DEFAULT_TRIGGER_LABEL` of `src/superclaude/cli/issue_watch/cycle.py`, and the Status and Pipeline field names as `fieldValueByName(name: "<name>")` in the watcher's items query; the Status vocabulary of `data/release-pieces.json` equals `ALLOWED_STATUSES` of `src/superclaude/cli/issue_watch/predicates.py` (line 435), and the Pipeline and stage vocabularies equal `READY_STATUS`, `STAGE_OF_STATUS` and `PIPELINE_ARGS` of `src/superclaude/cli/issue_watch/launch.py`; each of the nine watcher skip words of `data/release-pieces.json` is a row of `REASON_TABLE` in `src/superclaude/cli/issue_watch/audit.py` whose kind is `skip`, spelled the same; and the constants copied from `/sc:issue --prepare`'s helper equal `STATUS_WORDS`, `REFUSED_STATUS_WORDS`, `LEVEL_WORDS`, `APPROVAL_FIELD_NAME`, `APPROVAL_FIELD_VALUE` and `BUILTIN_TRIGGER_LABEL` of `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`, all read as text and never imported or changed.

Acceptance criteria:
- The test passes against the current repository files and fails when one copied word in `data/release-pieces.json` is changed in a temporary copy (paired negative), including a skip word absent from `REASON_TABLE`.
- Neither the watcher files nor `issue_prepare.py` is modified (`git diff` of those paths is empty).

AC ids (source order):
T22.AC1: The test passes against the current repository files and fails when one copied word in `data/release-pieces.json` is changed in a temporary copy (paired negative), including a skip word absent from `REASON_TABLE`.
T22.AC2: Neither the watcher files nor `issue_prepare.py` is modified (`git diff` of those paths is empty).
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: 00802609adc466ae8faaf40dc22a591fc0d6ca72
Diff against the start snapshot: diff --git a/tests/skills/iteration_plan/test_names_match_watcher.py b/tests/skills/iteration_plan/test_names_match_watcher.py
new file mode 100644
index 000000000..cdf638bf6
--- /dev/null
+++ b/tests/skills/iteration_plan/test_names_match_watcher.py
@@ -0,0 +1,139 @@
+"""The names the release writes are the names the watcher reads (design section 14, "names match the watcher").
+
+The skill copies the watcher's words into `data/release-pieces.json` and into the `release` block of the team config. This test compares those
+copies with the watcher (`src/superclaude/cli/issue_watch/`) and with the `/sc:issue --prepare` helper, reading every file as text: nothing
+of the watcher or the helper is imported, run or changed. A copied word that drifts makes `drift()` name it, and the paired negative cases below
+show that each kind of drift is caught in a temporary copy of the data file.
+"""
+import ast
+import json
+from pathlib import Path
+
+import pytest
+
+REPO = Path(__file__).resolve().parents[3]
+SKILL = REPO / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+WATCH = REPO / "src" / "superclaude" / "cli" / "issue_watch"
+HELPER = REPO / "src" / "superclaude" / "skills" / "sc-issue-protocol" / "scripts" / "issue_prepare.py"
+PIECES = SKILL / "data" / "release-pieces.json"
+TEAM = Path(__file__).parent / "fixtures" / "team-sample.json"
+
+
+def constants(path: Path) -> dict:
+    """The module-level `NAME = <literal>` values of a file, read as text (an assignment that is not a literal is left out)."""
+    found = {}
+    for node in ast.parse(path.read_text(encoding="utf-8")).body:
+        target = node.targets[0] if isinstance(node, ast.Assign) and len(node.targets) == 1 else getattr(node, "target", None)
+        if isinstance(target, ast.Name) and getattr(node, "value", None) is not None:
+            try:
+                found[target.id] = ast.literal_eval(node.value)
+            except ValueError:
+                pass
+    return found
+
+
+def drift(pieces: dict, release: dict) -> list[str]:
+    """Every place a copied word differs from the watcher's or the helper's: an empty list means the names match."""
+    predicates, cycle, launch, audit = (constants(WATCH / f"{n}.py") for n in ("predicates", "cycle", "launch", "audit"))
+    helper = constants(HELPER)
+    items_query = constants(WATCH / "github.py")["PROJECT_ITEMS_QUERY"]
+    out = []
+
+    def same(label: str, ours, theirs):
+        if ours != theirs:
+            out.append(f"{label}: {ours!r} is not {theirs!r}")
+
+    # the release block of the team config
+    same("release.trigger_label", release["trigger_label"], cycle["DEFAULT_TRIGGER_LABEL"])
+    same("release.approved_field", release["approved_field"], predicates["APPROVAL_FIELD_NAME"])
+    same("release.approved_option", release["approved_option"], predicates["APPROVAL_FIELD_VALUE"])
+    for field in ("status_field", "pipeline_field"):
+        if f'fieldValueByName(name: "{release[field]}")' not in items_query:
+            out.append(f"release.{field}: {release[field]!r} is not read by the watcher's items query")
+    if release["status_word"] not in pieces["status_words"]:
+        out.append(f"release.status_word: {release['status_word']!r} is not a status word")
+
+    # the Status and Pipeline vocabularies against the watcher
+    same("acting_statuses", pieces["acting_statuses"], list(predicates["ALLOWED_STATUSES"]))
+    same("stage_of_status", pieces["stage_of_status"], launch["STAGE_OF_STATUS"])
+    same("ready_status", pieces["ready_status"], launch["READY_STATUS"])
+    same("pipeline_args", pieces["pipeline_args"], {k: v for k, v in launch["PIPELINE_ARGS"].items() if k is not None})
+    same("level_words values", sorted(pieces["level_words"].values()), sorted(k for k in launch["PIPELINE_ARGS"] if k is not None))
+    same("approval_field_name", pieces["approval_field_name"], predicates["APPROVAL_FIELD_NAME"])
+    same("approval_field_value", pieces["approval_field_value"], predicates["APPROVAL_FIELD_VALUE"])
+
+    # the watcher's skip words: each one a `skip` row of the closed reason table, spelled the same
+    table = audit["REASON_TABLE"]
+    for word in pieces["watcher_skip_words"]:
+        if word not in table:
+            out.append(f"watcher_skip_words: {word!r} is not a row of REASON_TABLE")
+        elif table[word][0] != "skip":
+            out.append(f"watcher_skip_words: {word!r} is a {table[word][0]} row of REASON_TABLE, not a skip row")
+
+    # the constants copied from the helper of `/sc:issue --prepare`
+    same("status_words", pieces["status_words"], helper["STATUS_WORDS"])
+    same("refused_status_words", pieces["refused_status_words"], list(helper["REFUSED_STATUS_WORDS"]))
+    same("level_words", pieces["level_words"], helper["LEVEL_WORDS"])
+    same("approval_field_name (helper)", pieces["approval_field_name"], helper["APPROVAL_FIELD_NAME"])
+    same("approval_field_value (helper)", pieces["approval_field_value"], helper["APPROVAL_FIELD_VALUE"])
+    same("builtin_trigger_label", pieces["builtin_trigger_label"], helper["BUILTIN_TRIGGER_LABEL"])
+    return out
+
+
+def release_block() -> dict:
+    return json.loads(TEAM.read_text(encoding="utf-8"))["release"]
+
+
+def pieces_copy(tmp_path: Path, change) -> dict:
+    """A temporary copy of `release-pieces.json` with one change applied; the real file is never touched."""
+    data = json.loads(PIECES.read_text(encoding="utf-8"))
+    change(data)
+    copy = tmp_path / "release-pieces.json"
+    copy.write_text(json.dumps(data), encoding="utf-8")
+    return json.loads(copy.read_text(encoding="utf-8"))
+
+
+def test_the_names_of_the_release_match_the_watcher_and_the_helper():
+    assert drift(json.loads(PIECES.read_text(encoding="utf-8")), release_block()) == []
+
+
+def test_the_constants_are_read_as_text_and_the_watcher_files_stay_unimported():
+    watcher = constants(WATCH / "predicates.py")
+    assert watcher["APPROVAL_FIELD_NAME"] == "Approved" and watcher["ALLOWED_STATUSES"][0] == "Research"
+    assert constants(WATCH / "audit.py")["REASON_TABLE"]["not_approved"] == ("skip", 0)
+    assert None in constants(WATCH / "launch.py")["PIPELINE_ARGS"]                                  # a literal with a `None` key reads fine as text
+
+
+# each case changes one copied word in the data file; every one of them must be named by `drift`
+CHANGES = {
+    "status word": lambda d: d["status_words"].update(ready="Ready!"),
+    "refused status word": lambda d: d["refused_status_words"].append("debug"),
+    "acting status": lambda d: d["acting_statuses"].remove("Debug"),
+    "stage of a status": lambda d: d["stage_of_status"].update(Plan="planning"),
+    "ready status": lambda d: d.update(ready_status="Go"),
+    "pipeline level word": lambda d: d["level_words"].update(full="Complete"),
+    "pipeline argument": lambda d: d["pipeline_args"].update(Worktree="tree"),
+    "approval field name": lambda d: d.update(approval_field_name="Approval"),
+    "approval field value": lambda d: d.update(approval_field_value="Approved"),
+    "trigger label": lambda d: d.update(builtin_trigger_label="issue-watch:go"),
+    "skip word spelled differently": lambda d: d["watcher_skip_words"].__setitem__(0, "Unassigned"),
+    "skip word absent from REASON_TABLE": lambda d: d["watcher_skip_words"].append("not_a_watcher_reason"),
+    "skip word that is a cycle row": lambda d: d["watcher_skip_words"].append("disabled"),
+}
+
+
+@pytest.mark.parametrize("name", sorted(CHANGES))
+def test_a_changed_copy_of_one_word_is_named_by_the_drift_check(name, tmp_path):
+    assert drift(pieces_copy(tmp_path, CHANGES[name]), release_block()) != []
+
+
+def test_a_skip_word_absent_from_the_reason_table_is_named_in_the_report(tmp_path):
+    report = drift(pieces_copy(tmp_path, CHANGES["skip word absent from REASON_TABLE"]), release_block())
+    assert report == ["watcher_skip_words: 'not_a_watcher_reason' is not a row of REASON_TABLE"]
+
+
+@pytest.mark.parametrize("field,word", [("trigger_label", "issue-watch:go"), ("approved_field", "Approval"), ("approved_option", "Approved"),
+                                        ("status_field", "State"), ("pipeline_field", "Level"), ("status_word", "go")])
+def test_a_changed_release_name_of_the_team_config_is_named_by_the_drift_check(field, word):
+    release = {**release_block(), field: word}
+    assert drift(json.loads(PIECES.read_text(encoding="utf-8")), release) != []


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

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
