7416054f9a2d4b17bcdc9f273e1194953101897a
Review one task for spec compliance.

Task brief: ## Task 3: Count 31 rows in the catalogue checks and drop the rehearsal's GnnC names

Depends on: Task 1

In `tests/skills/test_release_testing_coverage.py`: `row_counts` (line 329) returns the row count without a `GnnC` addition and `test_the_catalogue_expands_to_the_expected_row_count` (line 438) asserts 31 expanded rows; the sample string of `test_a_row_id_the_skill_text_names_but_the_catalogue_lacks_fails` (line 638) loses `G05C`. In `tests/skills/test_release_testing_step_files.py`: delete `tier_c_group_rows` (line 941) and the asserts that use it in `test_the_catalogue_rows_are_the_ones_the_seed_paragraph_accounts_for` (line 1008), adding no new assert on the paragraph's wording, and delete the "`G01C` to `G15C` and `G17C`" item of `RUNBOOK_ADDITIONS` (line 622). In `docs/testing/release/rehearsal.md` line 79 delete the words that name `G01C` to `G15C` and `G17C`, keeping the sentence true.

Acceptance criteria:
- T3.AC1: `uv run pytest tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_step_files.py -q` passes, the evidence in `./artifacts/t3-tests.log`.
- T3.AC2: `grep -n 'G[0-9][0-9]C' docs/testing/release/rehearsal.md` prints nothing.
- T3.AC3: The expanded row count for the real catalogue is 31: `test_the_catalogue_expands_to_the_expected_row_count` asserts it.


Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/TASK-WF-workflowSource2-20261220-181924.md; `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/issue-1479/.dev/tasks/to-do/TASK-WF-workflowSource2-20261220-181924/artifacts/ (reading its logs is allowed; its retries/ folder is not).
Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1479 (you may Read any file there and run read-only commands).
Earlier task: Task 1 changed expand_rows to file one row per group (no GnnC rows).
Global constraints: ## Constraints

- Build small (issue 1479, "Build small" section): reuse the release stages and their scripts, delete first, the smallest script, one small test per behaviour of a script, no test that pins the wording of skill, command or step-file prose, no new rules file, nothing beyond the issue and the design. A prose-pinning test of changed or removed text, or its asserts that pin that text, is deleted, never rewritten to pin the new text; a test of script behaviour is updated.
- The design `.dev/issues/1479/design.md` is the source of every interface (section 4.1 for the script), and the issue's correction comments win over its body: `SUPERCLAUDE_CODEGRAPH_AUTOINIT=0` in A5 Parts 2 and 3; the session moves the test workspace itself and the template's active version is never changed.
- Sessions: every session is opened with `orca agent launch --agent claude --surface terminal`; never `claude -p`, never `--surface chat`. The two shell exceptions are G01 Step 8 and G17 Step 14 (`orca terminal create`), each because the step sets the environment Claude starts with, which `orca agent launch` cannot (`.dev/issues/1479/proof/home-env.txt`); both were decided by the coordinator on 20 Dec under Clay's standing direction, and Clay did not answer either himself. A second or later line of an entry is typed with `orca terminal send --enter` only into a session release testing opened for that entry, never into a worker, coordinator or person's terminal. G09 Step 13 opens no session: it runs through `check` under `script`.
- Safety: every session whose step puts a `gh` or `git` stand-in first (G01 Step 13, G06 Step 5, A5 Part 2, A5 Part 3) is set up with `--path-first ../bin`, so no session reaches the real, logged-in `gh` (sessions run with permission prompts off, `proof/typing-2.txt:46`).
- The test workspace is `clay/rt-staging-1478`, Orca environment `rt-staging-1478`. Moving it to a template version restarts it (empties `/tmp`, breaks the port forward, ends open sessions): only while no live session is open. No task before Task 12 runs a live entry.
- Plain English, no em or en dashes in every changed text; the new script and new skill text hold none of the words `integration`, `master` or `main`. Never stage `.claude/` copies (`make sync-dev` output); edit `src/superclaude/` and run `make sync-dev` before running tests that read `.claude/`. `.dev/tasks/` is staged. Never merge, never push to `integration`, `staging` or `master`.
- Not edited: `scripts/record.sh` (its group capture `C?` keeps working with one row per group), `human_rows` and the `human` Runner (design section 6), `docs/designs/sc-release-testing.md`.

Start sha: 7416054f9a2d4b17bcdc9f273e1194953101897a
Diff against the start snapshot: diff --git a/docs/testing/release/rehearsal.md b/docs/testing/release/rehearsal.md
index 05b9d2e35..b4ca989f4 100644
--- a/docs/testing/release/rehearsal.md
+++ b/docs/testing/release/rehearsal.md
@@ -76,7 +76,7 @@ If the account has to accept an invitation, accept it before going on. Link a Pr
 
 The seed is a small stub on purpose, enough for the promotion path and not a product (the next paragraph says what that leaves unproven). It holds the version files the promotion check reads (`pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md` with an empty `## [Unreleased]`), the roles file, the step files the rows read, a CODEOWNERS file, and a workflow named `Tests` (the script waits for a check run of that workflow on the pull request).
 
-Because the seed is a stub, it can prove only two rows of the catalogue (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`): `C1` (the workflow named `Tests` runs and passes) and `R1` (the review of the promotion pull request). It cannot prove any other row: the group rows `G01` to `G18` and their Tier C rows `G01C` to `G15C` and `G17C` (`G16` and `G18` have no Tier C step), `B1` (the seed has no docs/releases/v0.0.1.md and no installable product), `U1` to `U3`, `A1` to `A6` and `P1`. The seed holds no product code, no `tests/` folder, no `plugins/` folder and no `docs/testing/v5.0.0` guides, so those rows end `FAIL`, `SKIP` or `MISSING`, the record verdict is `FAIL` and the decision is `NO-GO`. The rehearsal proves the promotion path, the filing of the rows and the record script, not the product.
+Because the seed is a stub, it can prove only two rows of the catalogue (`src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`): `C1` (the workflow named `Tests` runs and passes) and `R1` (the review of the promotion pull request). It cannot prove any other row: the group rows `G01` to `G18`, `B1` (the seed has no docs/releases/v0.0.1.md and no installable product), `U1` to `U3`, `A1` to `A6` and `P1`. The seed holds no product code, no `tests/` folder, no `plugins/` folder and no `docs/testing/v5.0.0` guides, so those rows end `FAIL`, `SKIP` or `MISSING`, the record verdict is `FAIL` and the decision is `NO-GO`. The rehearsal proves the promotion path, the filing of the rows and the record script, not the product.
 
 ```bash
 SEED=$(mktemp -d /tmp/rt-rehearsal.XXXXXX)
diff --git a/tests/skills/test_release_testing_coverage.py b/tests/skills/test_release_testing_coverage.py
index 11403b2dd..2c6701a2f 100644
--- a/tests/skills/test_release_testing_coverage.py
+++ b/tests/skills/test_release_testing_coverage.py
@@ -326,13 +326,10 @@ def complexity_problems(rows: list[Row], root: Path) -> list[str]:
     return problems
 
 
-def row_counts(rows: list[Row], root: Path) -> tuple[int, int, int]:
-    """(group rows, cross-cutting rows, expanded rows): a group with a Tier C step adds GnnC."""
+def row_counts(rows: list[Row]) -> tuple[int, int, int]:
+    """(group rows, cross-cutting rows, expanded rows): one filed row per catalogue row."""
     groups = [r for r in rows if is_group(r)]
-    with_c = sum(
-        any(t == "C" for t, _ in scan_steps(step_text(root, r) or "")) for r in groups
-    )
-    return len(groups), len(rows) - len(groups), len(rows) + with_c
+    return len(groups), len(rows) - len(groups), len(rows)
 
 
 def named_row_problems(rows: list[Row], texts: dict[str, str]) -> list[str]:
@@ -436,17 +433,13 @@ def test_every_pytest_path_named_in_a_step_file_exists(rows):
 
 
 def test_the_catalogue_expands_to_the_expected_row_count(rows):
-    groups, cross, expanded = row_counts(rows, REPO_ROOT)
+    groups, cross, expanded = row_counts(rows)
     assert (groups, cross) == (18, 13)
     # a parent holds at most as many sub-issues as file-tests.sh allows (GitHub's own limit)
     script = (SKILL_DIR / "scripts" / "file-tests.sh").read_text()
     limit = int(re.search(r"^ROW_CAP=(\d+)", script, re.M).group(1))
     assert expanded <= limit
-    assert expanded == 13 + 18 + sum(
-        any(t == "C" for t, _ in scan_steps(step_text(REPO_ROOT, r) or ""))
-        for r in rows
-        if is_group(r)
-    )
+    assert expanded == 31
 
 
 def test_ids_are_unique_and_safety_and_complexity_hold_their_values(rows):
@@ -635,7 +628,7 @@ def test_a_wrong_complexity_fails(copy):
 
 
 def test_a_row_id_the_skill_text_names_but_the_catalogue_lacks_fails(rows):
-    texts = {"SKILL.md": "Rows `C1`, `U1` to `U3`, `G05C` and `A1` to `A9`."}
+    texts = {"SKILL.md": "Rows `C1`, `U1` to `U3` and `A1` to `A9`."}
     assert named_row_problems(rows, texts) == [
         "SKILL.md names the row A7, which is not in the catalogue",
         "SKILL.md names the row A8, which is not in the catalogue",
diff --git a/tests/skills/test_release_testing_step_files.py b/tests/skills/test_release_testing_step_files.py
index 7d4952356..a0b037b59 100644
--- a/tests/skills/test_release_testing_step_files.py
+++ b/tests/skills/test_release_testing_step_files.py
@@ -619,7 +619,6 @@ RUNBOOK_ADDITIONS = {
         "can prove only two rows of the catalogue",
         "It cannot prove any other row",
         "`G01` to `G18`",
-        "`G01C` to `G15C` and `G17C`",
         "`B1`",
         "`U1` to `U3`",
         "`A1` to `A6`",
@@ -938,26 +937,6 @@ def catalogue_ids() -> list[str]:
     )
 
 
-def tier_c_group_rows() -> list[str]:
-    """The ``GnnC`` rows the catalogue expands to: a group whose step file holds at least one
-    ``####`` entry under ``### Tier C``."""
-    rows = []
-    for gid in catalogue_ids():
-        if not re.fullmatch(r"G\d\d", gid):
-            continue
-        (step_file,) = STEP_DIR.glob(f"{gid}-*.md")
-        in_c = False
-        for line in step_file.read_text(encoding="utf-8").splitlines():
-            if line.startswith("### "):
-                in_c = line.startswith("### Tier C")
-            elif line.startswith("## "):
-                in_c = False
-            elif in_c and line.startswith("#### "):
-                rows.append(f"{gid}C")
-                break
-    return rows
-
-
 def seed_paragraph(text: str) -> tuple[str, str]:
     """(the sentence naming the rows the seed proves, the sentence naming those it cannot)."""
     match = re.search(
@@ -1015,7 +994,6 @@ def test_the_catalogue_rows_are_the_ones_the_seed_paragraph_accounts_for(rehears
         "C1",
         "R1",
     }
-    assert {i for i in named if re.fullmatch(r"G\d\dC", i)} == set(tier_c_group_rows())
 
 
 def test_the_sub_issue_probe_counts_every_page(rehearsal):

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:25:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1479
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1479
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep/Read floor): row_counts has one caller, test_the_catalogue_expands_to_the_expected_row_count (in the diff); tier_c_group_rows had one caller (removed in the diff); the rehearsal sentence is read by seed_paragraph and RUNBOOK_ADDITIONS in tests/skills/test_release_testing_step_files.py (in the diff).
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
