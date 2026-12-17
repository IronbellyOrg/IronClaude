8a6803acb840a1edb5b030f364a966381b39908b
Review one task for spec compliance.

Task brief: ## Task 4: Turn the exact code counts of `test_data_files.py` into named-list set checks (R-1)

Depends on: Task 3

Edit `tests/skills/iteration_clickup/test_data_files.py`. Remove `KIND_COUNTS` (line 69) and its loop in `check_error_codes` (about line 168), the `len(codes) != 32` check (line 131) and the `len(EXPECTED_CODES) == 32` assert with its `KIND_COUNTS` comparison in `test_every_expected_code_is_named_once_with_its_exit_and_kind` (lines 342 to 344). The named check that stays is `EXPECTED_CODES`: the set of names in the data equals the set of `EXPECTED_CODES` (the existing "missing from the data file" and "not in the expected table" problems), each code's `(exit, kind)` equals its entry, and every kind is in `KINDS`. Rewrite that test as `test_every_expected_kind_is_a_known_kind`: it asserts that every kind in `EXPECTED_CODES` is in `KINDS`, without any number (a duplicate-name assert on the dict literal would never fail, so none is added). Reword the module docstring at line 5 so it names no count (for example "`EXPECTED_CODES` names every code literally with its exit and kind"). Rename the failing cases "33rd code" and "third wait" to "code not in the expected table" and "kind changed to wait", and keep every other failing case.

Acceptance criteria:
T4.AC1: `rg -n 'KIND_COUNTS|!= 32|== 32|not 32|33rd|third wait|all 32' tests/skills/iteration_clickup/test_data_files.py` prints nothing.
T4.AC2: Adding a valid code to both the data and `EXPECTED_CODES` makes `check_error_codes` return no problem (a new test builds that case from a deep copy of the data and a copy of `EXPECTED_CODES` passed in or patched, and asserts an empty problem list; it passes on the real data because Tasks 1 and 3 are done).
T4.AC3: The failing cases still fail by name: "code not in the expected table" and "missing code" make `check_error_codes` return a problem, and a new case "kind of a code changed" (an `EXPECTED_CODES` code given another kind) returns a problem.
T4.AC4: `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md` (findings F-1 to F-5, N-1, N-2). The first plan of this increment failed its review; the report is `.dev/reflect/pre-incrementC1CForT-20261215043934/REPORT.md` and this plan fixes its findings. Verify each cited line before editing it; the lines in the brief were true at commit `1ba4ac196`.
- No replacement size number anywhere: a count may appear only as a measured fact, never as a limit, and a closed list is compared by name.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit: any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, the planning skill or its tests (`tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), anything under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (the driver's behaviour is fixed; the S9 tests only document it), the audit items 9 to 11, or the brainstorm history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md` and the result file.
- Finding F-6 (the C-1b plan review ran as Tier 1 with one reviewer) is not fixed here. It is recorded in the result file only.
- Open question on S9 (brief line 14 says to stop and write the question in the result file when the driver is wrong against the design). The design is split: page rows 493, 817, 819 and 821 of `docs/designs/sc-iteration-clickup.md` agree with the driver (only the page cap is a note at S9), and rows 864 to 866 say "stop (in S9 a note only)" for `E-CLK-RATE-LIMITED`, `E-CLK-READ` and the page cap. Brief line 7 orders the data corrected from the driver, and this increment changes neither the driver nor those design rows, so its edits are the same whatever the owner answers and the run does not halt. Task 11 writes the question into the result file with both row sets.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`). No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 11). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff pinned by the project (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 10 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md`.
Start sha: 8a6803acb840a1edb5b030f364a966381b39908b
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/test_data_files.py b/tests/skills/iteration_clickup/test_data_files.py
index 828c13d0e..91597b777 100644
--- a/tests/skills/iteration_clickup/test_data_files.py
+++ b/tests/skills/iteration_clickup/test_data_files.py
@@ -2,7 +2,7 @@
 
 Each file has one check function that returns a list of problems. The real file must give
 an empty list; a paired negative breaks one thing in a copy and the same function must
-report it. ``EXPECTED_CODES`` names all 32 codes literally with their exit and kind, so a
+report it. ``EXPECTED_CODES`` names every code literally with its exit and kind, so a
 code missing from the data file, or missing from this table, fails.
 """
 
@@ -64,7 +64,6 @@ SECOND_FIELDS = {
     "E-CLK-CONFIG-MISSING": ("contract_status", "skipped"),
     "E-CLK-NO-TOKEN": ("contract_status", "skipped"),
 }
-KIND_COUNTS = {"wait": 2, "finding": 3, "stop-no-block": 1, "stop": 26}
 
 # the lists whose members the task names exactly
 EXACT_LISTS = {
@@ -118,7 +117,7 @@ def raw(name):
     return (DATA / name).read_text(encoding="utf-8")
 
 
-def check_error_codes(data):
+def check_error_codes(data, expected=EXPECTED_CODES):
     problems = []
     codes = data.get("codes")
     if not isinstance(codes, list):
@@ -126,13 +125,10 @@ def check_error_codes(data):
     names = [c.get("code") for c in codes]
     for name in {n for n in names if names.count(n) > 1}:
         problems.append(f"{name}: listed twice")
-    if len(codes) != 32:
-        problems.append(f"{len(codes)} codes, not 32")
-    for name in set(EXPECTED_CODES) - set(names):
+    for name in set(expected) - set(names):
         problems.append(f"{name}: missing from the data file")
-    for name in set(names) - set(EXPECTED_CODES):
+    for name in set(names) - set(expected):
         problems.append(f"{name}: not in the expected table")
-    counts = {}
     for item in codes:
         name = item.get("code")
         if not isinstance(name, str) or not name.startswith("E-CLK-"):
@@ -144,10 +140,9 @@ def check_error_codes(data):
         kind = item.get("kind")
         if kind not in KINDS:
             problems.append(f"{name}: kind {kind!r} is not one of {sorted(KINDS)}")
-        counts[kind] = counts.get(kind, 0) + 1
-        if name in EXPECTED_CODES and (code_exit, kind) != EXPECTED_CODES[name]:
+        if name in expected and (code_exit, kind) != expected[name]:
             problems.append(
-                f"{name}: exit and kind are {(code_exit, kind)}, expected {EXPECTED_CODES[name]}"
+                f"{name}: exit and kind are {(code_exit, kind)}, expected {expected[name]}"
             )
         steps = item.get("steps")
         if not (
@@ -163,9 +158,6 @@ def check_error_codes(data):
         wanted = SECOND_FIELDS.get(name)
         if extras != ({wanted[0]: wanted[1]} if wanted else {}):
             problems.append(f"{name}: second fields are {extras}, expected {wanted}")
-    for kind, number in KIND_COUNTS.items():
-        if counts.get(kind, 0) != number:
-            problems.append(f"{counts.get(kind, 0)} codes of kind {kind}, not {number}")
     return problems
 
 
@@ -311,7 +303,7 @@ def _find(codes, name):
 
 ERROR_CODE_BREAKS = {
     "duplicate code": lambda codes: codes.__setitem__(1, copy.deepcopy(codes[0])),
-    "33rd code": lambda codes: codes.append(
+    "code not in the expected table": lambda codes: codes.append(
         {**copy.deepcopy(codes[1]), "code": "E-CLK-EXTRA"}
     ),
     "code without the prefix": lambda codes: codes[1].update(code="E-XXX-RUN"),
@@ -319,7 +311,12 @@ ERROR_CODE_BREAKS = {
     "exit that is not an integer": lambda codes: _find(codes, "E-CLK-AUTH").update(
         exit="4"
     ),
-    "third wait": lambda codes: _find(codes, "E-CLK-AUTH").update(kind="wait"),
+    "kind changed to wait": lambda codes: _find(codes, "E-CLK-AUTH").update(
+        kind="wait"
+    ),
+    "kind of a code changed": lambda codes: _find(codes, "E-CLK-LIST").update(
+        kind="finding"
+    ),
     "unknown kind": lambda codes: _find(codes, "E-CLK-AUTH").update(kind="halt"),
     "wrong exit": lambda codes: _find(codes, "E-CLK-AUTH").update(exit=3),
     "missing code": lambda codes: codes.pop(),
@@ -345,10 +342,19 @@ def test_error_code_check_fails_on(name):
     assert _codes(ERROR_CODE_BREAKS[name]) != []
 
 
-def test_every_expected_code_is_named_once_with_its_exit_and_kind():
-    assert len(EXPECTED_CODES) == 32
-    kinds = [kind for _, kind in EXPECTED_CODES.values()]
-    assert {k: kinds.count(k) for k in KIND_COUNTS} == KIND_COUNTS
+def test_every_expected_kind_is_a_known_kind():
+    assert {kind for _, kind in EXPECTED_CODES.values()} <= KINDS
+
+
+def test_a_new_valid_code_in_the_data_and_the_expected_table_is_not_a_problem():
+    data = copy.deepcopy(load("error-codes.json"))
+    data["codes"].append(
+        {**copy.deepcopy(_find(data["codes"], "E-CLK-LIST")), "code": "E-CLK-NEW-ONE"}
+    )
+    expected = {**EXPECTED_CODES, "E-CLK-NEW-ONE": EXPECTED_CODES["E-CLK-LIST"]}
+    assert check_error_codes(data, expected) == []
+    # without the table entry the same data fails by name, never by a count
+    assert check_error_codes(data) == ["E-CLK-NEW-ONE: not in the expected table"]
 
 
 def _vocabulary(mutate):

Codegraph context
index_state: fresh
checked_at: 2026-12-15T15:34:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Q2b: dependents of check_error_codes (new optional second argument, default EXPECTED_CODES) are test_error_codes_file_is_clean and _codes in this file; no other module imports it. Grep/Read floor.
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
