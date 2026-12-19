372a0880ad4a58102e2b93b443e89927cd31cec1
Review one task for spec compliance.

Task brief: 
Depends on: Task 22

Write `TD/test_token_never_leaks.py` and `TD/test_no_write_calls.py`, edit `TD/test_api_facts.py` (the constant `BUILT_VERBS` at line 516, the assertion `BUILT_VERBS <= set(verb_table(doc))` near line 673 and the tests around lines 670 to 691), the `verbs` lists of `SB/data/api-surface.json` and the `note` text of its work-report row, from DESIGN sections 16 (`test_token_never_leaks.py`, `test_api_facts.py`) and 18 (C-0 acceptance, C-1 acceptance 3). The token test runs every C-1 verb on every outcome (success, each error code reachable, an injected exception) with a sentinel token and asserts the sentinel is in no stdout, stderr, run-folder file, journal line, contract, prompt or recorded argv, and that a team file holding a `pk_` value is refused without echo. The no-write test asserts through the shared `TD/verbs.py` recorder that no C-1 verb test recorded a `POST`, `PUT` or `DELETE`, and statically that no C-1 verb passes an entry to `Client.allow(` (a copy that does fails). `BUILT_VERBS` gains the nine verbs; because `resume`, `texts` and `preview` call no ClickUp row, the assertion that every built verb is named by some row is narrowed to the verbs that call ClickUp, with the other three listed by name and a comment saying why. Because the live read probe was never run, rows `get_list` and `get_task` are UNVERIFIED and used by built read verbs (the Constraints record this as the request's own fixtures-only order): add a documented table `PENDING_READS` in the test holding exactly the pairs `(intake, get_list)`, `(import, get_task)`, `(read, get_task)`, `(derive, get_task)` and `(status, get_task)` (add `import` and `derive` to the `verbs` list of row `get_task` in `SB/data/api-surface.json`, with the row's other keys unchanged), each with the reason "the C-0 live read has not been run (result-build-c0.md)", and make the guard fail on any UNVERIFIED call or fact a built verb uses that is not in that table; the raw guard (without the table) must still fail for `intake` as the existing test at line 679 asserts. Never mark a row verified without a recorded read. The table must shrink: a test fails when a listed pair is no longer UNVERIFIED (so it is removed when C-0's read is recorded) and when a pair is listed that no built verb uses. Reword the `note` of the work-report row of `SB/data/api-surface.json` (its line 36 names a repository) so that it names no repository, person or workspace, keeping what it says about where the shapes were recorded.

Acceptance criteria:
T24.AC1: `TD/test_api_facts.py` passes with the nine verbs built; the raw guard still fails for `intake` on `get_list`; a made-up built verb that uses `post_comment` or an `update_task` fact is returned by the guard even with the table in place (a negative beside the passing case).
T24.AC2: `./artifacts/deviations.md` records the pending-read table as a departure from DESIGN 16 ("fails while any fact a built verb uses is UNVERIFIED") with the reason (the live read was never run; the request orders a fixtures-only build).
T24.AC3: `TD/test_token_never_leaks.py` and `TD/test_no_write_calls.py` pass; a copy of a verb that calls `allow(` or writes the token to the record makes the matching test fail.
T24.AC4: The reworded note passes the I-1 deny-name scan (`DENY_NAMES` of `tests/skills/test_iteration_plan_protocol.py`) and `E0 uv run pytest TD/test_probe_read.py TD/test_api_facts.py -q` still passes.
T24.AC5: Under E0 `uv run pytest TD -q` passes in full (C-0 tests included) and pinned ruff is clean.
Global constraints: 
- Scope. Only increment C-1 (design section 18, row C-1). Not built here: the C-0 write half (scratch task, `probe --cleanup`, probe journal and run folder, the `probe-delete` line, the `parse`, `record` and `current` parts of `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`), and C-2, C-3 and C-4 (`apply`, `ruling add`, `ruling approve`, any code that sends a ClickUp request other than a read, `recreate`, the push, rollover and hand-made writes, the nested call). The C-1 verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` (the C-0 verb `probe` stays and its tests must keep passing). Every C-1 verb passes no write allow-list entry to the ClickUp client; the fake transport must record no `POST`, `PUT` or `DELETE` in any test of a C-1 verb. Writing to the team's local state folder and to the run folder is not a ClickUp write and is in scope; so are the pieces of `writer.lock` and of the reconcile that S0 step 10 (import) and S2 (derive) need (the lock helper, and the reconcile's read side that adopts a task found by its recovery line); the send-side reconcile (`failed` with `not-sent` resend, `recreate`) and the push are C-2.
- Shorthand used by every task. SB is `src/superclaude/skills/sc-iteration-clickup-protocol`. TD is `tests/skills/iteration_clickup`. DESIGN is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (each task names the sections it needs). PLAN-DESIGN is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. C0-RESULT is `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md`. PLANSKILL is `src/superclaude/skills/sc-iteration-plan-protocol` (built by I-1, merged into this branch). IRONFLOW is `/home/coder/workspaces/IronFlow` (the IronFlow checkout; the real Iteration 3 and 4 files are under `IRONFLOW/.dev/onboarding-doc-20260831/clickup/`). E0 is the command prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`; every command, test run and script run of every task uses E0 and `uv run`.
- Hard limits for every task. No live ClickUp call and no live GitHub write. The variable `CLICKUP_API_TOKEN` is never printed, written to a file, put in a fixture, a log, a prompt or an argv; its name appears in no skill file but `SB/scripts/lib/clickup_api.py`. Never touch `~/.claude`, other worktrees or any real ClickUp list: a test that needs an installed agent or planning driver builds a temporary home folder and sets `HOME` to it, and lookups take an explicit `home` and `project_root` argument so tests never read the real ones. Fixtures hold made-up ids, names and urls only (the C-0 helper `TD/idrules.py` is the rule; read it before writing fixtures). The real Iteration 3 and 4 files in IRONFLOW may be read, read only, to copy a layout or a fixed wording; no real id, name, login or url is copied into the repository.
- Decisions the request already made (stated here so no task treats them as open, and so the result file can repeat them). First, the request orders C-1 built now, says the planning skill's I-1 is merged into this branch and says C-1 calls its `worker` verb. The built `worker` verb (`PLANSKILL/scripts/iterplan.py`, `_worker`, lines 834 to 896) takes `--wave` (an integer, required), works only inside a planning run and has no step name, caller run folder, end mode for a caller or cleanup form, which design section 15 (its "change request") says C-1 needs and design section 18 lists as a condition for starting C-1. The planning-side change is not C-1's to make and is not made here. C-1 builds `lib/texts.py` `worker_step` to the design's contract, with the argument names below, and tests it against a fake planning driver that records its argv; whether the real driver accepts those arguments is UNVERIFIED and the result file says so as its first open question. The arguments (constants in one place, documented as the request to the planning side): `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeatable) --root <dir> --caller-run <run dir> --caller-base <skill base> --caller-config <team file copy>`, the end mode `worker --step S3 --end-check --caller-run <run dir>` and the cleanup form `worker --cleanup --caller-run <run dir>`. Second, the live read probe (C-0 read half) was never run, so rows `get_list` and `get_task` of `SB/data/api-surface.json` stay UNVERIFIED and C-1 does not mark them verified; the request orders a fixtures-only C-1 ("C-1 runs on fixtures"), so task 24 keeps the raw guard of `test_api_facts.py` failing for any built verb and adds only an exact, shrinking table of the five pending read pairs, each printed by the preview as a finding.
- Where the design and the built code disagree, the built code and the facts here win, and the task records one line per deviation in `./artifacts/deviations.md` (package-relative file; append, never rewrite) with its reason, for the build's result file.
- Section 16 mixes cases that need a ClickUp write with cases that do not. C-1 builds the read-only cases of each test file and names the rest as not built: `test_reconcile_resume.py` (crash points of a push) and `test_inv001_fresh_state_root.py` (the refusal at S6) are C-2; the intent-before-send case of `test_mapping_journal.py`, the recording cases of `test_approvals.py` (`parse`, `record`, `current`, channels, the `probe-delete` line), the write cases of `test_drift.py` and the apply cases of `test_handmade.py` are C-2 or C-3. A C-1 `derive` that meets an unmapped match or an ambiguous recovery line reports it as a finding in part 4 of the preview and prints no push line, as design sections 7 and 12 say.
- Fixture folders. The folder `TD/fixtures/recorded/` and its `index.json` belong to the C-0 test `scan_fixtures` (`test_api_facts.py` lines 191 to 227: every file there must be listed once in `index.json` and pass the strict id rule); no C-1 task adds a file there. C-1 fixtures go in `TD/fixtures/planning/`, `TD/fixtures/receipts/`, `TD/fixtures/handoff/`, `TD/fixtures/preview/`, `TD/fixtures/golden/`, `TD/fixtures/result/` and `TD/fixtures/config/`. The strict id rule of `TD/idrules.py` refuses any token of four or more digits that is not a made-up form; keep provenance and prose text in fixtures free of such tokens (no calendar years), and where a fixture must hold a date or a millisecond value, scan that file in the non-strict mode as `scan_fixtures` does for `index.json` and say so in `./artifacts/deviations.md`.
- The read contract `iteration-plan-read/1` (design section 12.6) is not built on the planning side either: I-1 writes no `handoff/features/*.md` and no `schema` key in `plan/map.json`. `lib/inputs.py` reads the shapes the I-1 run really has (read the writers first: `PLANSKILL/scripts/lib/state.py`, `intake.py`, `workmap.py`, `data/tsv-schemas.json`), states the rest as the contract's keys, and the fixture planning runs follow the contract. Each key the real I-1 run lacks is named in `./artifacts/deviations.md` and as UNVERIFIED in the result.
- Notes carried from the review of the design (`.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, via C0-RESULT): the owner's "only the writer can open" statement is made once and not re-checked at cleanup; the approved sentence says "only you" where the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. All three concern the C-0 write half, not C-1; no C-1 task acts on them, and the result file repeats them.
- Repository rules. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copy only) and `.gitignore`; run `make sync-dev` after skill edits and never stage anything under `.claude/`. Skill text holds no `src/superclaude` path, no `orca ` command, no em dash or en dash, and avoids the words `gh api` and `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py` reads them; build the argv from separate words, as C-0 did). Data files that need a dash character hold it as a JSON escape. Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100. Scripts import only the standard library and their own `lib/`, and every `lib` import sits at the top of its module (task 1 explains why). Lint with the CI version: `uv run --no-project --with ruff==0.15.20 ruff check <paths>` and `ruff format --check <paths>`.
- Every task's tests run without network: the folder guard `TD/conftest.py` already clears the three variables and refuses real sockets; new test modules keep that guard. Acceptance commands never use `-x`: C0-RESULT records three environment failures that exist on the base commit (`tests/cli/eval/test_claude_process_adapter.py` two ruff-module tests and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); a task names any failure it meets that also fails on the base commit and does not fix it.
Start sha: 372a0880ad4a58102e2b93b443e89927cd31cec1
Diff against the start snapshot: # diff against the start snapshot 372a0880ad4a58102e2b93b443e89927cd31cec1 (tracked changes)
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/data/api-surface.json b/src/superclaude/skills/sc-iteration-clickup-protocol/data/api-surface.json
index 8a7940f6c..4ab4b47e3 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/data/api-surface.json
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/data/api-surface.json
@@ -33,7 +33,7 @@
       "write": false,
       "status": "verified",
       "evidence": "installed:~/.claude/skills/agent-work-report-protocol/scripts/clickup.py:118-124",
-      "note": "Read from the installed copy of the work report skill's script (its source lives in the IronFlow repository); its header records the shapes as verified live on 2026-10-30. Each workspace in the answer lists its members.",
+      "note": "Read from the installed copy of the work report skill's script; its header records the shapes as verified live on 2026-10-30. Each workspace in the answer lists its members.",
       "verbs": ["intake"]
     },
     {
@@ -100,7 +100,7 @@
       "status": "UNVERIFIED",
       "evidence": "",
       "note": "Both query keys come from reference documentation read on 2026-12-11, not yet recorded live.",
-      "verbs": ["read", "apply", "probe", "status"],
+      "verbs": ["import", "read", "derive", "apply", "probe", "status"],
       "facts": [
         {
           "name": "include_subtasks_lists_closed_and_archived_subtasks",
diff --git a/tests/skills/iteration_clickup/test_api_facts.py b/tests/skills/iteration_clickup/test_api_facts.py
index e43abda94..1b4529c45 100644
--- a/tests/skills/iteration_clickup/test_api_facts.py
+++ b/tests/skills/iteration_clickup/test_api_facts.py
@@ -12,8 +12,10 @@ import shutil
 
 import pytest
 
+from tests.skills.test_iteration_plan_protocol import DENY_NAMES, LITERAL_PATTERNS
+
 from . import idrules
-from .loader import DATA, RECORDED, REPO, load_api
+from .loader import DATA, RECORDED, REPO, load_api, load_iterclick
 
 SURFACE = DATA / "api-surface.json"
 
@@ -511,12 +513,45 @@ def test_the_id_rule_accepts_the_made_up_forms_and_refuses_the_real_ones():
 # === the cases that need the client (Task 5) ====================================================
 
 api = load_api()
+iterclick = load_iterclick()
 
 HELPER_METHODS = {"request", "allow"}  # helpers, not API calls: they have no row
-BUILT_VERBS = {"probe"}  # the verbs built so far; C-1 and later add theirs here
+# the verbs built so far: the probe (C-0) and the nine of increment C-1; later increments add theirs here
+BUILT_VERBS = {
+    "probe",
+    "intake",
+    "import",
+    "resume",
+    "read",
+    "derive",
+    "texts",
+    "preview",
+    "status",
+    "finish",
+}
 EXEMPT_VERBS = {
     "probe"
 }  # "the probe is the verb that records facts" (design section 14)
+# These three built verbs call no ClickUp row, so no row names them: resume reads only the run folder, texts only the run
+# folder and the planning skill's worker, preview only files of the run. The assertion that a built verb is named by some
+# row (a typo guard) is made for the other verbs only.
+NO_CLICKUP_ROW = {"resume", "texts", "preview"}
+
+# DEPARTURE FROM DESIGN 16, which says this test "fails while any fact a built verb uses is UNVERIFIED". The live read
+# probe (C-0 read half) was never run and the request orders increment C-1 built on fixtures, so rows get_list and get_task
+# of data/api-surface.json stay UNVERIFIED while five built read verbs use them (the preview prints the same five as
+# findings of its part 4: iterclick.pending_reads()). This table holds exactly those five (verb, row) pairs, each with its
+# reason. The guard fails on every other UNVERIFIED call or fact a built verb uses, and the table can only shrink: a test
+# fails for a pair that is no longer UNVERIFIED (the row was verified by a recorded read: remove the pair) and for a pair
+# no built verb uses. Never mark a row verified without a recorded read just to empty it.
+NOT_READ_YET = "the C-0 live read has not been run (result-build-c0.md)"
+PENDING_READS = {
+    ("intake", "get_list"): NOT_READ_YET,
+    ("import", "get_task"): NOT_READ_YET,
+    ("read", "get_task"): NOT_READ_YET,
+    ("derive", "get_task"): NOT_READ_YET,
+    ("status", "get_task"): NOT_READ_YET,
+}
 
 
 def api_call_methods(cls):
@@ -575,10 +610,25 @@ def unverified_calls_used(table, rows, verbs=None):
     return sorted(found)
 
 
-def guard_failures(table, rows, built=BUILT_VERBS, exempt=EXEMPT_VERBS):
+def guard_failures(table, rows, built=BUILT_VERBS, exempt=EXEMPT_VERBS, pending=()):
     """What the guard fails on: an UNVERIFIED call or fact used by a built verb that is
-    not exempt."""
-    return unverified_calls_used(table, rows, verbs=set(built) - set(exempt))
+    not exempt and not in ``pending`` (the pairs of ``PENDING_READS``; none by default,
+    the raw guard)."""
+    used = unverified_calls_used(table, rows, verbs=set(built) - set(exempt))
+    return [pair for pair in used if pair not in set(pending)]
+
+
+def pending_problems(
+    table, rows, pending=PENDING_READS, built=BUILT_VERBS, exempt=EXEMPT_VERBS
+):
+    """The pairs of ``pending`` that no longer hold: no built verb uses them as UNVERIFIED
+    (the row or fact is verified now, or the verb does not use it, or is not built)."""
+    used = set(unverified_calls_used(table, rows, verbs=set(built) - set(exempt)))
+    return [
+        f"({verb}, {what}) is listed as pending but no built verb uses it as UNVERIFIED: remove it"
+        for verb, what in sorted(pending)
+        if (verb, what) not in used
+    ]
 
 
 MADE_UP_ROWS = [
@@ -667,25 +717,157 @@ def test_the_verb_table_is_read_from_the_verbs_lists_of_the_real_file():
     ]
 
 
-def test_the_guard_reads_the_real_file_and_passes_today():
+def test_the_guard_reads_the_real_file_and_passes_today_with_the_pending_table():
     doc = load_surface()
-    assert set(BUILT_VERBS) == {"probe"}
-    assert BUILT_VERBS <= set(
-        verb_table(doc)
-    )  # a built verb that no row names would be a typo
-    assert guard_failures(verb_table(doc), doc["rows"]) == []
+    table = verb_table(doc)
+    assert BUILT_VERBS == {"probe", *iterclick.VERBS}  # the nine of C-1 and the probe
+    assert len(BUILT_VERBS) == 10
+    # a built verb that calls ClickUp and that no row names would be a typo
+    assert BUILT_VERBS - NO_CLICKUP_ROW <= set(table)
+    assert guard_failures(table, doc["rows"], pending=PENDING_READS) == []
+    assert pending_problems(table, doc["rows"]) == []
+
+
+def test_the_three_verbs_without_a_clickup_row_are_named_by_no_row():
+    # the list cannot go stale: a verb that a row names is no longer one of the three
+    assert NO_CLICKUP_ROW <= BUILT_VERBS
+    assert not NO_CLICKUP_ROW & set(verb_table(load_surface()))
+    assert {
+        v for v, _ in iterclick.C1_READS
+    } == BUILT_VERBS - EXEMPT_VERBS - NO_CLICKUP_ROW
 
 
-def test_the_guard_on_the_real_file_fails_for_a_verb_that_uses_an_unverified_call():
-    # the negative beside the passing case: the same file, with later verbs counted as built
+def test_the_table_of_the_file_agrees_with_the_reads_the_preview_lists():
+    # the preview prints iterclick.pending_reads() (built from iterclick.C1_READS): the same five pairs as the table here,
+    # and the C1_READS pairs are the rows the verbs lists of the file give the six verbs that call ClickUp
+    doc = load_surface()
+    shown = {(p["verb"], p["row"]) for p in iterclick.pending_reads(doc["rows"])}
+    assert shown == set(PENDING_READS)
+    calling = BUILT_VERBS - EXEMPT_VERBS - NO_CLICKUP_ROW
+    from_file = {
+        (verb, row)
+        for verb, used in verb_table(doc).items()
+        if verb in calling
+        for row in used
+    }
+    assert from_file == set(iterclick.C1_READS)
+
+
+def test_every_pending_pair_has_the_reason_and_is_a_pair_of_a_built_verb_and_a_row():
+    ids = {row["id"] for row in load_surface()["rows"]}
+    for (verb, row), reason in PENDING_READS.items():
+        assert verb in BUILT_VERBS - EXEMPT_VERBS and row in ids
+        assert reason == "the C-0 live read has not been run (result-build-c0.md)"
+    assert set(PENDING_READS) == {
+        ("intake", "get_list"),
+        ("import", "get_task"),
+        ("read", "get_task"),
+        ("derive", "get_task"),
+        ("status", "get_task"),
+    }
+
+
+def test_the_raw_guard_on_the_real_file_fails_for_the_five_pairs_without_the_table():
     doc = load_surface()
     table = verb_table(doc)
+    assert guard_failures(table, doc["rows"]) == sorted(PENDING_READS)
     assert guard_failures(table, doc["rows"], built={"intake"}) == [
         ("intake", "get_list")
     ]
+
+
+def test_the_guard_on_the_real_file_fails_for_a_verb_that_uses_an_unverified_call():
+    # the negative beside the passing case: the same file, with later verbs counted as built
+    doc = load_surface()
+    table = verb_table(doc)
     failures = guard_failures(table, doc["rows"], built={"apply"})
     assert ("apply", "post_comment") in failures
     assert ("apply", "update_task.status_change") in failures
     assert ("apply", "get_task") in failures
+    # the table does not hold them back
+    failures = guard_failures(
+        table, doc["rows"], built={"apply"}, pending=PENDING_READS
+    )
+    assert ("apply", "post_comment") in failures
+    assert ("apply", "update_task.status_change") in failures
+    assert ("apply", "get_task") in failures
     # a verb that uses only verified calls and facts passes
     assert guard_failures(table, doc["rows"], built={"finish"}) == []
+
+
+def test_a_made_up_built_verb_that_uses_post_comment_or_an_update_fact_is_returned_with_the_table():
+    doc = load_surface()
+    table = verb_table(doc)
+    built = BUILT_VERBS | {"other"}
+    # the passing case: without the made-up verb the table holds everything back
+    assert guard_failures(table, doc["rows"], built=built, pending=PENDING_READS) == []
+    table["other"] = {"post_comment": [], "update_task": ["status_change"]}
+    assert guard_failures(table, doc["rows"], built=built, pending=PENDING_READS) == [
+        ("other", "post_comment"),
+        ("other", "update_task.status_change"),
+    ]
+    # a made-up verb that reads the pending rows is held back by the table only when the pair is listed
+    table["other"] = {"get_list": [], "get_task": []}
+    assert guard_failures(table, doc["rows"], built=built, pending=PENDING_READS) == [
+        ("other", "get_list"),
+        ("other", "get_task"),
+    ]
+
+
+def test_an_unlisted_unverified_use_of_a_built_verb_fails_the_guard():
+    doc = load_surface()
+    table = verb_table(doc)
+    shorter = {pair: why for pair, why in PENDING_READS.items() if pair[0] != "derive"}
+    assert guard_failures(table, doc["rows"], pending=shorter) == [
+        ("derive", "get_task")
+    ]
+
+
+def _verified_copy(doc, row_id):
+    copy_ = copy.deepcopy(doc)
+    _row(copy_, row_id)["status"] = "verified"
+    return copy_
+
+
+def test_a_pair_that_is_no_longer_unverified_fails_the_shrinking_check():
+    doc = load_surface()
+    assert pending_problems(verb_table(doc), doc["rows"]) == []  # the passing case
+    # the live read recorded get_list: the row is verified, the intake pair has to go
+    done = _verified_copy(doc, "get_list")
+    problems = pending_problems(verb_table(done), done["rows"])
+    assert len(problems) == 1 and "(intake, get_list)" in problems[0]
+    # the same for get_task: four pairs
+    done = _verified_copy(doc, "get_task")
+    assert len(pending_problems(verb_table(done), done["rows"])) == 4
+    # and the guard itself is still quiet (the verified row is fine), so only this check catches the stale table
+    assert guard_failures(verb_table(done), done["rows"], pending=PENDING_READS) == []
+
+
+def test_a_pair_that_no_built_verb_uses_fails_the_shrinking_check():
+    doc = load_surface()
+    table, rows = verb_table(doc), doc["rows"]
+    for pair in [
+        ("finish", "list_tasks"),  # a built verb, a verified row
+        ("apply", "post_comment"),  # an UNVERIFIED row, a verb that is not built
+        ("intake", "get_task"),  # a built verb that does not use the row
+        ("probe", "get_list"),  # an exempt verb
+    ]:
+        problems = pending_problems(table, rows, pending={**PENDING_READS, pair: "x"})
+        assert len(problems) == 1 and f"({pair[0]}, {pair[1]})" in problems[0], pair
+
+
+def test_the_reworded_note_names_no_repository_person_or_workspace():
+    text = SURFACE.read_text(encoding="utf-8")
+    names = re.compile(r"\b(?:%s)\b" % "|".join(re.escape(n) for n in DENY_NAMES), re.I)
+    assert names.search(text) is None
+    assert not [p for p in LITERAL_PATTERNS.values() if p.search(text)]
+    note = _row(load_surface(), "get_members")["note"]
+    assert "installed copy of the work report skill's script" in note
+    assert (
+        "verified live on 2026-10-30" in note
+    )  # where the shapes were recorded is kept
+    # the negative: the wording before the change names a repository and is found
+    old = note.replace(
+        "script;", "script (its source lives in the IronFlow repository);"
+    )
+    assert names.search(old)

# untracked, non-ignored files created since the start (full contents)
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/handmade.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/parent-close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/preview.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/receipt.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/result.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/rollover.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/status.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/prompts/prompt-clickup-text.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/record.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/texts.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/finish_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-feature.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/301.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/302.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/303.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/304.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/305.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/306.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/307.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/308.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/309.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/310.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/311.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/321.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/322.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/611.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/701.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/702.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-3.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-5.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/1.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/129.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/17.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/35.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration3-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/awaiting_approval.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/complete.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/partial.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/skipped.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/stopped.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/journal_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun_replay.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/preview_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/replay_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/runs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_derive.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_drift.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_driver.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_finish.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_verb.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_intake.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_item_templates.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## FILE tests/skills/iteration_clickup/test_no_write_calls.py
```
"""No verb of increment C-1 writes to ClickUp (design 16 and 18, C-1 acceptance 3).

Two halves, each with a paired negative:

- the recorder: every C-1 verb test runs its verbs through ``verbs.VerbRunner``, which asserts after each call that the
  fake ClickUp recorded no ``POST``, ``PUT`` or ``DELETE``. Here: the runner really fails on each of the three methods,
  the test files that run C-1 verbs all reach it (no test calls ``main`` outside it, but the two C-0 probe files),
  and a whole run of every C-1 verb on the Iteration 4 shaped replay recorded GET requests and nothing else;
- the source: no C-1 verb passes an entry to ``Client.allow(``, found by reading the syntax tree of the driver and of
  every ``lib`` module but the client itself. A temporary modified copy of the driver text that does is found.
"""

import ast
import re
from pathlib import Path

import pytest

from .finish_kit import build
from .loader import SCRIPTS, load_lib
from .replay_kit import Replay
from .verbs import VerbRunner, iterclick, make_plan_run, make_run

api = load_lib("clickup_api")
HERE = Path(__file__).resolve().parent
DRIVER = SCRIPTS / "iterclick.py"
CLIENT = SCRIPTS / "lib" / "clickup_api.py"
C1_VERB_TESTS = (
    "test_derive.py",
    "test_drift.py",
    "test_driver.py",
    "test_finish.py",
    "test_import_verb.py",
    "test_intake.py",
    "test_preview.py",
    "test_preview_iteration4.py",
    "test_read.py",
    "test_real_planning_run.py",
    "test_resume_status.py",
    "test_rollover_worked_example.py",
    "test_texts_verbs.py",
    "test_token_never_leaks.py",
)
REACHES_THE_RUNNER = re.compile(
    r"VerbRunner\(|from \.(?:preview_kit|replay_kit|finish_kit) import"
)
C0_PROBE_FILES = {"test_live_smoke.py", "test_probe_read.py"}


# --- the source half ---------------------------------------------------------------------------------


def allow_calls(source):
    """``[(line, name of the enclosing function)]`` of every call that reaches an ``allow``: ``x.allow(...)``,
    a bare ``allow(...)`` and ``getattr(x, "allow")``."""
    found = []

    def walk(node, owner):
        for child in ast.iter_child_nodes(node):
            inner = child.name if isinstance(child, ast.FunctionDef) else owner
            if isinstance(child, ast.Call) and _is_allow(child):
                found.append((child.lineno, owner))
            walk(child, inner)

    walk(ast.parse(source), "<module>")
    return found


def _is_allow(call):
    func = call.func
    if isinstance(func, ast.Attribute) and func.attr == "allow":
        return True
    if isinstance(func, ast.Name) and func.id == "allow":
        return True
    if isinstance(func, ast.Name) and func.id == "getattr":
        return any(
            isinstance(a, ast.Constant) and a.value == "allow" for a in call.args
        )
    return False


def c1_sources():
    """The driver and every ``lib`` module but the client itself, as ``{name: text}``."""
    files = [DRIVER, *sorted((SCRIPTS / "lib").glob("*.py"))]
    return {
        p.name: p.read_text(encoding="utf-8") for p in files if p.resolve() != CLIENT
    }


def test_no_c1_verb_passes_an_entry_to_allow():
    sources = c1_sources()
    assert "iterclick.py" in sources and "journal.py" in sources and len(sources) >= 8
    assert {name: allow_calls(text) for name, text in sources.items()} == {
        name: [] for name in sources
    }


def test_the_scan_looks_at_the_one_place_that_defines_allow():
    # the passing case beside the negatives: the client does hold `def allow`, and the scan sees what it calls
    text = CLIENT.read_text(encoding="utf-8")
    assert "def allow(self, writes):" in text
    assert allow_calls(text) == []  # defining it is not calling it


# a verb handler added to a temporary copy of the driver text: each reaches `allow` in another way
COPIES = {
    "a call on the client": '    ctx.client().allow([("POST", "/list/{list_id}/task")])\n',
    "a call through the class": (
        '    api.Client.allow(ctx.client(), [("PUT", "/task/{task_id}")])\n'
    ),
    "a call through getattr": (
        '    getattr(ctx.client(), "allow")([("POST", "/task/{task_id}/comment")])\n'
    ),
    "a bare call": '    allow([("POST", "/task/{task_id}/comment")])\n',
}


@pytest.mark.parametrize("how", COPIES)
def test_a_copy_of_the_driver_that_calls_allow_is_found(how):
    text = DRIVER.read_text(encoding="utf-8")
    assert allow_calls(text) == []  # the passing case: the real driver
    copy = text + f'\n\n@register("read")\ndef _copy_of_read(ctx):\n{COPIES[how]}'
    (found,) = allow_calls(copy)
    assert found[1] == "_copy_of_read"
    assert "allow" in copy.splitlines()[found[0] - 1]


def test_a_verb_handler_that_calls_allow_is_named_by_its_function():
    source = (
        "def handler(ctx):\n"
        "    client = ctx.client()\n"
        '    client.allow([("POST", "/x")])\n'
        "def other(ctx):\n"
        "    return 1\n"
    )
    assert allow_calls(source) == [(3, "handler")]


# --- the recorder half -------------------------------------------------------------------------------


@pytest.fixture(autouse=True)
def made_up_token(monkeypatch):
    monkeypatch.setenv(api.TOKEN_VARIABLE, "sentinel-made-up-token")


@pytest.fixture
def runner(tmp_path, capsys):
    return VerbRunner(tmp_path, capsys)


@pytest.mark.parametrize("method", ["POST", "PUT", "DELETE"])
def test_the_runner_fails_on_each_write_method_and_passes_without_one(
    runner, tmp_path, monkeypatch, method
):
    run_dir = make_run(tmp_path, plan_run=make_plan_run(tmp_path))
    monkeypatch.setitem(iterclick.VERBS, "read", lambda ctx: {})
    assert runner.run("read", "--run", str(run_dir)).code == 0  # the passing case
    runner.fake.requests.append({"method": "GET", "path": "/user"})
    assert runner.run("read", "--run", str(run_dir)).code == 0  # a read is fine
    runner.fake.requests.append({"method": method, "path": "/task/abc"})
    with pytest.raises(AssertionError, match="ClickUp write"):
        runner.run("read", "--run", str(run_dir))


def test_every_test_file_of_a_c1_verb_reaches_the_runner():
    for name in C1_VERB_TESTS:
        text = (HERE / name).read_text(encoding="utf-8")
        assert REACHES_THE_RUNNER.search(text), (
            f"{name} does not run its verbs through the runner"
        )
    for kit in ("preview_kit.py", "replay_kit.py"):
        assert "VerbRunner(" in (HERE / kit).read_text(encoding="utf-8"), kit


def test_no_test_calls_main_outside_the_runner_but_the_two_c0_probe_files():
    callers = {
        path.name
        for path in HERE.glob("*.py")
        if re.search(r"\biterclick\.main\(", path.read_text(encoding="utf-8"))
        and path.name != "verbs.py"
        and path.name != Path(__file__).name
    }
    assert callers == C0_PROBE_FILES


def test_the_runner_source_still_asserts_on_every_write_method():
    text = (HERE / "verbs.py").read_text(encoding="utf-8")
    assert (
        'assert transport.writes() == [], "a verb of this increment made a ClickUp write"'
        in text
    )
    fake = (HERE / "fake_clickup.py").read_text(encoding="utf-8")
    assert '("POST", "PUT", "DELETE")' in fake


def test_a_whole_run_of_every_c1_verb_made_get_requests_and_nothing_else(
    tmp_path, capsys, monkeypatch
):
    world = Replay(tmp_path, capsys, monkeypatch)
    world.go()  # intake, read, derive, texts, preview
    config = ["--config", str(world.team_path)]
    assert world.finish().line.startswith("ITERCLICK finish ")
    assert world.runner.run("status", "--run-id", world.run_dir.name, *config).code == 0
    (world.run_dir / "run.lock").unlink(missing_ok=True)
    assert world.runner.run("resume", "--run-id", world.run_dir.name, *config).code == 0
    methods = {request["method"] for request in world.fake.requests}
    assert methods == {"GET"} and world.fake.writes() == []
    # the reads are real ones: the user, the list, the roster and the listing of the search scope
    assert {request["path"] for request in world.fake.requests} >= {
        "/user",
        f"/list/{world.team['list_id']}",
        "/team",
        f"/team/{world.team['workspace_id']}/task",
    }


def test_the_import_verb_made_get_requests_and_nothing_else(
    tmp_path, capsys, monkeypatch
):
    world = build(tmp_path, capsys, monkeypatch)
    assert world.verb("import").code == 0
    requests = world.runner.fake.requests
    assert requests and {r["method"] for r in requests} == {"GET"}
    assert world.runner.fake.writes() == []
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview_iteration4.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_real_planning_run.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_resume_status.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_worked_example.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts_verbs.py
## FILE tests/skills/iteration_clickup/test_token_never_leaks.py
```
"""The token never leaves the environment, in any outcome of any C-1 verb (design 16 ``test_token_never_leaks.py``).

A made-up sentinel stands in for the ClickUp token: it is set through ``monkeypatch`` for one test (the one place
that reads the variable is ``lib/clickup_api.py``, which reads ``os.environ``, so there is no other way to hand it
the value) and is put where a leak could start: in the body of every ClickUp error the fake sends back, in the text of
every injected exception, and in the fields of every stop. After each outcome the whole temporary folder is read (the
run folder, the state root with its journal and mapping, the planning run with its contract, the prompts, the log of the
fake planning driver), and so are the printed output and the recorded argv of every child process: the sentinel is in
none of them. Three groups of cases:

1. the framework: every verb with an injected exception, with the sentinel in its result and in a stop field, and
   every code of ``data/error-codes.json`` that is a stop or a wait, raised with the sentinel in a field;
2. real verbs on the Iteration 4 shaped replay (``replay_kit.Replay``): the whole run on success, and each error
   code a C-1 verb can reach on its own, with the sentinel in the body the fake ClickUp sends back;
3. a team file that holds a ``pk_`` value is refused without echoing it, wherever the value sits.

Each scan has a paired negative: a copy of a verb that writes the sentinel to the record is found by the same scan.
"""

import json
from pathlib import Path

import pytest

from . import planrun
from .fake_clickup import Response
from .finish_kit import build
from .loader import SKILL, load_lib
from .replay_kit import DRIVER, DRIVER_PATH, LISTING, Replay
from .runs import OWN_KEY
from .verbs import RUN_ID, VerbRunner, iterclick, make_plan_run, make_run

api = load_lib("clickup_api")
state_lib = load_lib("state")

SENTINEL = "sentinel-never-leaks-7d41c9"
PK_VALUE = "pk_424242_ABCDEFGHIJKLMNOPQRSTUVWXYZ012345"
CODES = json.loads((SKILL / "data" / "error-codes.json").read_text(encoding="utf-8"))[
    "codes"
]
STOPPING = [c for c in CODES if c["exit"] is not None and c["kind"] in ("stop", "wait")]
NINE = (
    "intake",
    "import",
    "resume",
    "read",
    "derive",
    "texts",
    "preview",
    "status",
    "finish",
)


@pytest.fixture(autouse=True)
def token(monkeypatch):
    monkeypatch.setenv(api.TOKEN_VARIABLE, SENTINEL)


# --- what is scanned -------------------------------------------------------------------------------


def where_it_is(value, root, dones=(), argv=(), skip=()):
    """Every place ``value`` shows up: a file under ``root`` (not one of ``skip``), a printed line, recorded argv."""
    found = []
    needle = value.encode("utf-8")
    for path in sorted(Path(root).rglob("*")):
        if path.is_file() and path not in skip and needle in path.read_bytes():
            found.append(f"file {path.relative_to(root).as_posix()}")
    for number, done in enumerate(dones):
        if value in done.out:
            found.append(f"stdout of call {number}")
        if value in done.err:
            found.append(f"stderr of call {number}")
    if value in repr(list(argv)):
        found.append("recorded argv")
    return found


class Tap:
    """Every ``Done`` a runner returned, in order."""

    def __init__(self, runner):
        self.seen = []
        inner = runner.run

        def run(*args, **kwargs):
            done = inner(*args, **kwargs)
            self.seen.append(done)
            return done

        runner.run = run

    def says(self, code):
        return any(code in done.line for done in self.seen if done.lines)


@pytest.fixture
def runner(tmp_path, capsys):
    return VerbRunner(tmp_path, capsys)


def argv_for(verb, run_dir, plan_run, mode="--prepare"):
    return {
        "intake": ["intake", "--plan-run", str(plan_run), "--iteration", "it-demo-1"],
        "resume": ["resume", "--run-id", RUN_ID],
        "status": ["status", "--run-id", RUN_ID],
        "texts": ["texts", mode, "--run", str(run_dir)],
    }.get(verb, [verb, "--run", str(run_dir)])


def stub(monkeypatch, verb, handler):
    monkeypatch.setitem(iterclick.VERBS, verb, handler)


def raising(error):
    def handler(ctx):
        raise error

    return handler


def run_stubbed(runner, tmp_path, monkeypatch, verb, handler, mode="--prepare"):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)
    stub(monkeypatch, verb, handler)
    done = runner.run(*argv_for(verb, run_dir, plan, mode))
    return done, where_it_is(SENTINEL, tmp_path, [done])


# --- 1. the framework: every verb, every kind of fault ----------------------------------------------

FAULTS = {
    "an exception that holds the token": lambda ctx: raising(
        RuntimeError(f"boom {SENTINEL}")
    )(ctx),
    "a result that holds the token": lambda ctx: {"note": SENTINEL},
    "a stop whose field holds the token": lambda ctx: raising(
        iterclick._Stop("E-CLK-READ", reason=SENTINEL)
    )(ctx),
}


@pytest.mark.parametrize("fault", FAULTS)
@pytest.mark.parametrize("verb", NINE)
def test_a_verb_that_would_print_the_token_ends_as_one_unexpected_stop(
    runner, tmp_path, monkeypatch, verb, fault
):
    done, hits = run_stubbed(runner, tmp_path, monkeypatch, verb, FAULTS[fault])
    assert hits == []
    assert done.code == 1 and done.err == ""
    assert done.line == f"ITERCLICK {verb} stop reason=unexpected"


def test_the_check_mode_of_texts_is_held_to_the_same_rule(
    runner, tmp_path, monkeypatch
):
    done, hits = run_stubbed(
        runner,
        tmp_path,
        monkeypatch,
        "texts",
        FAULTS["an exception that holds the token"],
        mode="--check",
    )
    assert hits == [] and done.line == "ITERCLICK texts stop reason=unexpected"


@pytest.mark.parametrize("entry", STOPPING, ids=lambda c: c["code"])
def test_every_stop_and_wait_of_the_table_refuses_a_field_that_holds_the_token(
    runner, tmp_path, monkeypatch, entry
):
    error = iterclick._Stop(entry["code"], key=SENTINEL)
    done, hits = run_stubbed(runner, tmp_path, monkeypatch, "read", raising(error))
    assert hits == []
    assert done.line == "ITERCLICK read stop reason=unexpected" and done.code == 1


@pytest.mark.parametrize("entry", STOPPING, ids=lambda c: c["code"])
def test_the_same_stop_without_the_token_prints_its_own_code(
    runner, tmp_path, monkeypatch, entry
):
    # the passing case beside the one above: the field is a plain word, so the stop is printed as it is
    error = iterclick._Stop(entry["code"], key="plain")
    done, hits = run_stubbed(runner, tmp_path, monkeypatch, "read", raising(error))
    assert hits == []
    assert f"code={entry['code']}" in done.line


@pytest.mark.parametrize(
    "reason", ["auth", "network", "bad_response", "unknown", "not_found", "page_cap"]
)
def test_a_typed_client_failure_carries_no_token(runner, tmp_path, monkeypatch, reason):
    error = api.ClickUpError(reason)
    done, hits = run_stubbed(runner, tmp_path, monkeypatch, "read", raising(error))
    assert hits == [] and done.code != 0 and SENTINEL not in str(error)


# --- 2. real verbs on the replay ---------------------------------------------------------------------


def world_of(tmp_path, capsys, monkeypatch, **kwargs):
    world = Replay(tmp_path, capsys, monkeypatch, **kwargs)
    monkeypatch.setenv(
        api.TOKEN_VARIABLE, SENTINEL
    )  # the kit sets its own sentinel first
    return world, Tap(world.runner)


def start(world, *extra):
    argv = [
        "intake",
        "--plan-run",
        str(world.plan_run),
        "--iteration",
        world.iteration_id,
        "--config",
        str(world.team_path),
    ]
    return world.runner.run(*argv, *extra)


def argv_of(world):
    return [call[0] for call in world.runner.gh.calls] + world.gh.calls


def leaks(world, tap, skip=()):
    return where_it_is(
        SENTINEL, world.tmp_path, tap.seen, argv=argv_of(world), skip=skip
    ) + (["recorded request"] if SENTINEL in json.dumps(world.fake.requests) else [])


@pytest.mark.parametrize("by_resume", [False, True], ids=["plan-run", "resume"])
def test_a_whole_run_on_success_leaves_the_token_nowhere(
    tmp_path, capsys, monkeypatch, by_resume
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    world.go()  # intake, read, derive, texts --prepare, texts --check, preview
    config = ["--config", str(world.team_path)]
    verbs = ["intake", "read", "derive", "texts", "texts", "preview"]
    if by_resume:
        (world.run_dir / "run.lock").unlink()  # the invocation that built the run ended
        done = world.runner.run("resume", "--run-id", world.run_dir.name, *config)
        assert done.code == 0
        verbs.append("resume")
    assert world.finish().line.startswith("ITERCLICK finish ")
    done = world.runner.run("status", "--run-id", world.run_dir.name, *config)
    assert done.line.startswith("ITERCLICK status ")
    verbs += ["finish", "status"]
    assert [d.lines[0].split()[1] for d in tap.seen if d.lines] == verbs
    assert leaks(world, tap) == []
    # the planning run's contract (a plan-run start writes one) and the fake driver's log are among the files scanned
    contract = world.plan_run / "clickup" / "return-contract.yaml"
    assert contract.is_file() == (not by_resume)
    calls = [json.loads(x) for x in (tmp_path / "driver.log").read_text().splitlines()]
    assert calls and [c["token_in_env"] for c in calls] == [False] * len(calls)


def test_the_import_verb_on_success_leaves_the_token_nowhere(
    tmp_path, capsys, monkeypatch
):
    world = build(tmp_path, capsys, monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, SENTINEL)
    tap = Tap(world.runner)
    assert world.verb("import").code == 0 and world.finish().line
    argv = [call[0] for call in world.driver.calls]
    assert where_it_is(SENTINEL, tmp_path, tap.seen, argv=argv) == []


def body(text="x"):
    return {"err": f"{text} {SENTINEL}", "ECODE": f"{SENTINEL}"}


def edit_team(world, change):
    team = json.loads(world.team_path.read_text(encoding="utf-8"))
    change(team)
    world.team_path.write_text(json.dumps(team), encoding="utf-8")


def plan_edit(path, change, approve=True):
    return lambda world: planrun.edit_json(world.plan_run, path, change, approve)


def route(key, answer):
    return lambda world: world.fake.routes.__setitem__(key, answer)


def drop_agent(world):
    for path in world.runner.project_root.rglob(f"{world.team['text_worker']}.md"):
        path.unlink()


def hold_writer_lock(world):
    state_lib.lock(
        world.state_root / "writer.lock", {"run": "icu-other-run", "verb": "derive"}
    )


def a_second_key(world):
    other = {"id": "other-id", "title": "Iteration 4", "start": "2026-11-02"}
    other["end"] = "2026-11-13"
    state_lib.iteration_key(world.state_root, other, "sample")


# a start that stops, by code: what is changed in the world first, and extra arguments of the start
STARTS = {
    "E-CLK-AUTH": (route(("GET", "/user"), Response(body(), 401)), ()),
    "E-CLK-RATE-LIMITED": (route(("GET", "/user"), Response(body(), 429)), ()),
    "E-CLK-READ": (route(("GET", "/team"), Response(body(), 500)), ()),
    "E-CLK-WRITER": (route(("GET", "/user"), {"user": {"id": 9000299}}), ()),
    "E-CLK-LIST": (route(("GET", "/list/{list_id}"), Response(body(), 404)), ()),
    "E-CLK-CONFIG-MISSING": (lambda world: world.team_path.unlink(), ()),
    "E-CLK-CONFIG-INVALID": (
        lambda world: edit_team(world, lambda t: t.update(priority=9)),
        (),
    ),
    "E-CLK-NEEDS-PLAN-SKILL": (drop_agent, ()),
    "E-CLK-PLAN-NOT-READY": (
        plan_edit("plan/map.json", lambda d: d.update(note="x"), approve=False),
        (),
    ),
    "E-CLK-PLAN-SHAPE": (
        plan_edit("plan/map.json", lambda d: d.update(schema="other/9")),
        (),
    ),
    "E-CLK-NO-DUE-DATE": (
        plan_edit("facts.json", lambda d: d["iteration"].pop("end")),
        (),
    ),
    "E-CLK-STATE-INVALID": (
        lambda world: edit_team(world, lambda t: t.update(state_root="/no/such/dir")),
        (),
    ),
    "E-CLK-PREVIOUS-MISSING": (lambda world: None, ("--previous", "/no/such/folder")),
    "E-CLK-RUN-LOCKED": (hold_writer_lock, ()),
    "E-CLK-ITERATION-KEY": (a_second_key, ()),
    "E-CLK-APPROVAL-REFUSED": (
        a_second_key,
        (
            *("--ruling", f"iteration-key it-sample-4 {OWN_KEY}"),
            *("--source", f"yes {SENTINEL}", "--by", "rhea", "--channel", "chat"),
            *("--at", "2026-12-11T10:00:00Z"),
        ),
    ),
}


@pytest.mark.parametrize("code", STARTS)
def test_a_start_that_stops_leaves_the_token_nowhere(
    tmp_path, capsys, monkeypatch, code
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    change, extra = STARTS[code]
    change(world)
    done = start(world, *extra)
    assert tap.says(f"code={code}"), done.out
    assert leaks(world, tap) == []


def bad_listing(answer):
    return lambda world: world.fake.routes.__setitem__(LISTING, answer)


def never_ends(request):
    return {"tasks": [], "last_page": False}


def worker_refuses(world):
    driver = world.runner.home / ".claude" / "skills" / DRIVER_PATH
    driver.write_text(
        DRIVER.replace('print("ok")', 'print("preflight-refused")'), encoding="utf-8"
    )


def lose_previous_projection(world):
    (world.run_dir / "inputs" / "previous-projection.json").unlink()


# a verb after a good start that stops: the verbs that must end well first, what is changed, and the verb that stops
LATER = {
    "E-CLK-READ": ((), bad_listing(Response(body(), 500)), ("read",)),
    "E-CLK-RATE-LIMITED": ((), bad_listing(Response(body(), 429)), ("read",)),
    "E-CLK-PAGE-CAP": ((), bad_listing(never_ends), ("read",)),
    "E-CLK-STATE-INVALID": ((), lose_previous_projection, ("read",)),
    "E-CLK-WORKER-STALLED": (
        ("read", "derive"),
        worker_refuses,
        ("texts", "--prepare"),
    ),
}


@pytest.mark.parametrize("code", LATER)
def test_a_later_verb_that_stops_leaves_the_token_nowhere(
    tmp_path, capsys, monkeypatch, code
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    assert world.intake().code == 0
    before, change, argv = LATER[code]
    for verb in before:
        assert world.verb(verb).code == 0
    change(world)
    done = world.verb(*argv)
    assert f"code={code}" in done.line, done.out
    assert leaks(world, tap) == []


def test_a_run_folder_that_is_not_there_is_run_not_found(tmp_path, capsys, monkeypatch):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    cases = [
        ("read", "--run", str(tmp_path / "no-such-run")),
        ("resume", "--run-id", "icu-nowhere-20990101-0000"),
        ("status", "--run-id", "icu-nowhere-20990101-0000"),
    ]
    for argv in cases:
        done = (
            world.runner.run(*argv, "--config", str(world.team_path))
            if (argv[0] != "read")
            else world.runner.run(*argv)
        )
        assert "code=E-CLK-RUN-NOT-FOUND" in done.line
    assert leaks(world, tap) == []


def test_a_resume_while_the_run_lock_is_held_is_run_locked(
    tmp_path, capsys, monkeypatch
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    assert world.intake().code == 0  # the start keeps run.lock for the next verb
    done = world.runner.run(
        "resume", "--run-id", world.run_dir.name, "--config", str(world.team_path)
    )
    assert "code=E-CLK-RUN-LOCKED" in done.line
    assert leaks(world, tap) == []


def test_a_planned_name_that_a_task_already_has_is_a_finding_and_leaks_nothing(
    tmp_path, capsys, monkeypatch
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    assert world.intake().code == 0 and world.verb("read").code == 0
    assert world.verb("derive").code == 0
    name = world.desired()["items"][0]["name"]
    task = {
        "id": "task0901",
        "name": name,
        "status": {"status": "to do", "type": "open"},
        "url": "https://app.clickup.com/t/task0901",
    }
    world.fake.routes[LISTING] = {"tasks": [task], "last_page": True}
    assert world.verb("read").code == 0
    assert " findings=1 no_push=true " in world.verb("derive").line
    assert "E-CLK-UNMAPPED-MATCH" in json.dumps(world.desired()["findings"])
    # the finding goes on into the text step and the preview
    assert world.verb("texts", "--prepare").code == 0
    world.fill_stub()
    assert world.verb("texts", "--check").code == 0
    assert world.verb("preview").code == 0
    assert leaks(world, tap) == []


# the codes that stop or wait that no start or later verb above reaches on its own, and why. Each of them is still
# raised with the sentinel in a field by the framework cases of group 1.
NOT_REACHED_BY_A_REAL_VERB = {
    "E-CLK-NO-TOKEN": "there is no token to leak when there is none (test_intake.py shows the stop)",
    "E-CLK-AMBIGUOUS": "needs an open create intent in the journal, which only the push of increment C-2 writes",
    "E-CLK-DUPLICATE-FOUND": "a finish whose listing shows two open tasks for one item (test_finish.py)",
    "E-CLK-IMPORT-UNMATCHED": "an import whose receipt task is gone (test_import_verb.py)",
    "E-CLK-TEXT-CHECK": "a stub the worker filled badly twice (test_texts_verbs.py)",
}


def test_every_code_is_reached_by_a_real_verb_or_named_with_its_reason():
    real = {
        *STARTS,
        *LATER,
        "E-CLK-RUN-NOT-FOUND",
        "E-CLK-RUN-LOCKED",
        "E-CLK-UNMAPPED-MATCH",  # a derive finding, carried into the preview
    }
    stops = {c["code"] for c in STOPPING}
    assert real <= stops
    assert not real & set(NOT_REACHED_BY_A_REAL_VERB)
    left = stops - real - set(NOT_REACHED_BY_A_REAL_VERB)
    # what is left is raised only by a verb of a later increment (writes, approvals, drift): none of them is a C-1 verb
    later = {
        "E-CLK-APPROVAL-STALE",
        "E-CLK-DELETE-REFUSED",
        "E-CLK-DRIFT",
        "E-CLK-NOT-APPROVED",
        "E-CLK-NOT-A-PERSON-SESSION",
        "E-CLK-WRITE-FAILED",
        "E-CLK-WRITE-UNKNOWN",
    }
    assert left <= later, sorted(left - later)


# --- 3. a team file with a pk_ value -----------------------------------------------------------------

PLACES = {
    "a value": lambda team: team.update(note=PK_VALUE),
    "a key": lambda team: team.update({PK_VALUE: "x"}),
    "inside a list": lambda team: team.update(tags_extra=["a", [PK_VALUE]]),
    "inside a person": lambda team: team["people"]["ceri"].update(login=PK_VALUE),
}


@pytest.mark.parametrize("place", PLACES)
def test_a_team_file_that_holds_a_pk_value_is_refused_without_echoing_it(
    tmp_path, capsys, monkeypatch, place
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    edit_team(world, PLACES[place])
    team_bytes = world.team_path.read_bytes()
    done = start(world)
    assert "code=E-CLK-CONFIG-INVALID" in done.line and done.code != 0
    assert PK_VALUE not in done.out + done.err and "pk_" not in done.out + done.err
    # the team file itself is the one place the value is allowed to be: the scan skips it
    assert where_it_is(PK_VALUE, tmp_path, tap.seen, skip=[world.team_path]) == []
    assert world.team_path.read_bytes() == team_bytes  # and it is left as it was
    assert world.fake.requests == []  # nothing was read from ClickUp with it either


def test_the_same_team_file_with_a_plain_alias_instead_is_accepted(
    tmp_path, capsys, monkeypatch
):
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    edit_team(
        world, lambda team: team["people"]["ceri"]["aliases"].append("Plain Alias")
    )
    assert start(world).code == 0
    assert leaks(world, tap) == []


# --- the scan has teeth: a copy of a verb that writes the token is found --------------------------------


def test_the_scan_finds_a_token_a_copy_of_a_verb_writes_to_the_record(
    runner, tmp_path, monkeypatch
):
    plan = make_plan_run(tmp_path)
    run_dir = make_run(tmp_path, plan_run=plan)

    def leaky(ctx):
        with (ctx.run_dir / "record.md").open("a", encoding="utf-8") as record:
            record.write(f"token {SENTINEL}\n")
        return {}

    stub(monkeypatch, "read", leaky)
    done = runner.run("read", "--run", str(run_dir))
    assert done.code == 0
    assert where_it_is(SENTINEL, tmp_path, [done]) == [
        f"file {run_dir.relative_to(tmp_path).as_posix()}/record.md"
    ]


def test_the_whole_run_scan_finds_a_real_verb_whose_copy_writes_the_token_to_the_record(
    tmp_path, capsys, monkeypatch
):
    real = iterclick.VERBS["read"]

    def leaky_read(ctx):
        result = real(ctx)
        with (ctx.run_dir / "record.md").open("a", encoding="utf-8") as record:
            record.write(f"token {SENTINEL}\n")
        return result

    stub(monkeypatch, "read", leaky_read)
    world, tap = world_of(tmp_path, capsys, monkeypatch)
    assert world.intake().code == 0 and world.verb("read").code == 0
    found = leaks(world, tap)
    assert found == [f"file {world.run_dir.relative_to(tmp_path).as_posix()}/record.md"]
    # the same run with the real verb is clean (the passing case beside it)
    monkeypatch.setitem(iterclick.VERBS, "read", real)
    (tmp_path / "clean").mkdir()
    clean, tap = world_of(tmp_path / "clean", capsys, monkeypatch)
    assert clean.intake().code == 0 and clean.verb("read").code == 0
    assert leaks(clean, tap) == []


def test_the_scan_finds_a_token_in_stdout_stderr_and_recorded_argv(tmp_path):
    class Done:
        out, err = f"a {SENTINEL}", f"b {SENTINEL}"

    assert where_it_is(SENTINEL, tmp_path, [Done()], argv=[["gh", SENTINEL]]) == [
        "stdout of call 0",
        "stderr of call 0",
        "recorded argv",
    ]
    assert where_it_is(SENTINEL, tmp_path, [], argv=[["gh", "plain"]]) == []
```
## CHANGED-SINCE-START tests/skills/iteration_clickup/verbs.py
## CHANGED-SINCE-START tests/skills/test_iteration_clickup_return_contract.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
