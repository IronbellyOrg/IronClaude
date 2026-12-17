efae6a1f36e8b72cd70f1695e22e1495c9452328
Review one task for spec compliance.

Task brief: ## Task 6: Make the fake `gh` count every kind of write

`FakeGh.write_calls()` in `<tests>/conftest.py` (lines 52 to 68) counts a call only when it has `-X`, `--method`, `--input`, a `mutation` text, or field flags on `gh api`. The four Project kinds (`board-add`, `iteration`, `pipeline`, `status`) are written with `gh project item-add` and `gh project item-edit`, which none of these tests see, so every "no write call" and "exactly N write calls" assertion of the later tasks would pass vacuously. Count also any `gh project` call whose subcommand is not `view`, `field-list` or `item-list`, and any `gh issue` or `gh pr` call whose subcommand is not `list` or `view`.

Test in `<tests>/test_gh.py`: `write_calls()` returns the call for `project item-add`, `project item-edit`, `api -X POST`, `api --input`, a `mutation` and `issue edit`, and returns nothing for `project item-list`, `api repos/o/r/issues/1`, `issue view` and `auth status`.

Acceptance criteria:
- The test fails on the base commit for `project item-add` and `project item-edit` and passes after.
- `<nolive> uv run pytest <tests>/test_gh.py -q` passes and no existing test changes behaviour (`<nolive> uv run pytest <tests> -q` passes).

AC ids (source order):
T6.AC1: The test fails on the base commit for `project item-add` and `project item-edit` and passes after.
T6.AC2: `<nolive> uv run pytest <tests>/test_gh.py -q` passes and no existing test changes behaviour (`<nolive> uv run pytest <tests> -q` passes).
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: efae6a1f36e8b72cd70f1695e22e1495c9452328
Diff against the start snapshot: diff --git a/tests/skills/iteration_plan/conftest.py b/tests/skills/iteration_plan/conftest.py
index 2be95318a..5e829d780 100644
--- a/tests/skills/iteration_plan/conftest.py
+++ b/tests/skills/iteration_plan/conftest.py
@@ -50,7 +50,9 @@ class FakeGh:
         return gh.Result(1, "", f"fake gh: no rule for: {text}")
 
     def write_calls(self) -> list[list[str]]:
-        """Calls that look like a write: a method flag, an input flag, a field flag outside graphql, or a mutation query."""
+        """Calls that look like a write: a method flag, an input flag, a field flag outside graphql, a mutation query, a `gh project`
+        subcommand that is not a read (`item-add`, `item-edit` ... : four of the eight write kinds are made that way), or a `gh issue` /
+        `gh pr` subcommand other than `list` and `view`."""
         out = []
         for c in self.calls:
             text = " ".join(c)
@@ -59,6 +61,11 @@ class FakeGh:
                 or "mutation" in text.lower()
             ):
                 out.append(c)
+            elif (
+                c[:1] == ["project"]
+                and c[1:2] not in (["view"], ["field-list"], ["item-list"])
+            ) or (c[:1] in (["issue"], ["pr"]) and c[1:2] not in (["list"], ["view"])):
+                out.append(c)
             elif (
                 c[:1] == ["api"]
                 and "graphql" not in c
diff --git a/tests/skills/iteration_plan/test_gh.py b/tests/skills/iteration_plan/test_gh.py
index 517a76bc0..e5d094406 100644
--- a/tests/skills/iteration_plan/test_gh.py
+++ b/tests/skills/iteration_plan/test_gh.py
@@ -178,6 +178,47 @@ def test_pagination_is_flattened_and_helpers_read(team_config, recorded):
     assert fake.write_calls() == []
 
 
+# ---------------------------------------------------------------- the fake counts every kind of write
+@pytest.mark.parametrize(
+    "call",
+    [
+        ["project", "item-add", "7", "--owner", "sample-org", "--url", "u"],
+        ["project", "item-edit", "--id", "I", "--project-id", "P", "--field-id", "F"],
+        ["project", "item-create", "7", "--owner", "sample-org"],
+        ["project", "item-delete", "7", "--owner", "sample-org"],
+        ["api", "-X", "POST", "repos/sample-org/web/issues/1/labels", "--input", "f"],
+        ["api", "repos/sample-org/web/issues/1/assignees", "--input", "f"],
+        ["api", "graphql", "-f", "query=mutation { x }"],
+        ["issue", "edit", "1", "--repo", "sample-org/web", "--add-label", "x"],
+        ["pr", "merge", "1", "--repo", "sample-org/web"],
+    ],
+)
+def test_write_calls_counts_a_project_item_add_or_edit_and_every_other_write(call):
+    fake = FakeGh()
+    fake.calls.append(call)
+    assert fake.write_calls() == [call]
+
+
+@pytest.mark.parametrize(
+    "call",
+    [
+        ["project", "item-list", "7", "--owner", "sample-org"],
+        ["project", "field-list", "7", "--owner", "sample-org"],
+        ["project", "view", "7", "--owner", "sample-org"],
+        ["api", "repos/sample-org/web/issues/1"],
+        ["api", "graphql", "-f", "query=query { viewer { login } }"],
+        ["issue", "view", "1", "--repo", "sample-org/web"],
+        ["issue", "list", "--repo", "sample-org/web"],
+        ["pr", "view", "1", "--repo", "sample-org/web"],
+        ["auth", "status"],
+    ],
+)
+def test_write_calls_counts_no_read(call):
+    fake = FakeGh()
+    fake.calls.append(call)
+    assert fake.write_calls() == []
+
+
 # ---------------------------------------------------------------- the module has no write call, tests never reach gh
 def test_gh_py_holds_no_write_verb_or_issue_field_write():
     text = (SKILL / "scripts" / "lib" / "gh.py").read_text()


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `FakeGh.write_calls` is called by tests in tests/skills/iteration_plan (test_gh.py, test_intake.py, test_ongoing_live.py ... none in the diff). The whole folder runs: 853 passed, 1 failed, 1 skipped; the one failure is test_replay_fixture.py::test_the_replay_reaches_the_approval_brief_offline (E-ITER-NO-ITERATION, date-dependent), which fails identically on a clean export of the base commit (artifacts/t5-base.log), so it is not caused by this task.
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
