7bcff7aad33e75a1a2a11418edde5ba23c9e262e
Review one task for spec compliance.

Task brief: Task T6. Its text and acceptance criteria (AC ids in source order):

## Task 6: Retarget the command test from size to structure

Depends on: Task 4

Edit `tests/commands/test_iteration_clickup_command.py` (535 lines). Follow revised-design.md sections 3.10 and 4.5.

- Delete `MAX_LINES = 100` (line 78), the line-count assert in `check_text_rules` (line 223 onward; the other rules stay: no source path, no wide dash, no Unattended section, no literal) and the long-file case `"\n" + "x\n" * 100` (line 502) in `test_an_unattended_section_a_source_path_a_literal_a_dash_or_a_long_file_fails` (defined at line 505).
- Rename `test_size_dashes_worker_rule_and_no_literal` (line 282) and the test at line 505 so no name says "size" or "long_file".
- Add `"Examples"` to `SECTIONS` (line 21) after `"Usage"`; `check_section_order` (line 141) then requires the order Triggers, Usage, Examples, Outputs, Boundaries, Activation, the STOP rules heading, Related Commands. Failing cases: drop `## Examples`; move it after Activation.
- Add `check_examples`: every line of the Examples text block starts `/sc:iteration-clickup` and is one start form (exactly one of `--plan-run`, `--resume`, `--status`; only flags in `USAGE_FLAGS`; no flag in `REMOVED_FLAGS`; `--iteration` and `--previous` only with `--plan-run`; `--refresh` and `--take-over` only with `--resume`), and `check_text_rules` applies to the block too. Failing cases: an example with `--unattended`; one with two start forms; one with `--refresh` beside `--plan-run`.
- Turn the usage block "exactly 3 lines" assert (lines 164 to 165 and the case at 413) into a set check against `TABLE_FORMS`.
- Keep the two imports from `tests/skills/test_iteration_plan_protocol.py` (`DENY_BRANCHES`, `DENY_NAMES`).

Acceptance criteria:
- `git grep -n -E "MAX_LINES|long_file|more than 100 lines" tests/commands/test_iteration_clickup_command.py` prints nothing and no test name says "size".
- `uv run pytest tests/commands/test_iteration_clickup_command.py -q` passes under the env guard, including each new failing case.

AC ids:
T6.AC1: `git grep -n -E "MAX_LINES|long_file|more than 100 lines" tests/commands/test_iteration_clickup_command.py` prints nothing and no test name says "size".
T6.AC2: `uv run pytest tests/commands/test_iteration_clickup_command.py -q` passes under the env guard, including each new failing case.
Global constraints: 
## Constraints

- Inputs are snapshots in this package: ./artifacts/inputs/audit-result.md (section 4 is the change list), ./artifacts/inputs/revised-design.md (the governing wording; sections 3, 4 and 5), ./artifacts/inputs/merged-requirements.md (sections 4.2 to 4.4 hold the eleven matrix rows and the check list) and ./artifacts/inputs/evidence.md. Where revised-design.md and merged-requirements.md differ, revised-design.md wins (its section 2 lists the differences). Verify each line number against the live files before acting; line numbers were read on 15 December 2026 at the head of this branch.
- No replacement number: a count may appear only as a measured fact, never as a limit or a rule. Closed lists (the 32 codes, the 14 templates) are compared by name. The runtime guards of the scripts (the team file 64 KB bound, the page limit `max_pages` with `E-CLK-PAGE-CAP`) stay.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit the finished C-1 package under `.dev/tasks/done/`, `tests/skills/test_iteration_plan_protocol.py`, any script under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`, any template, or the four data files other than the five `told` sentences of `data/error-codes.json`. The ClickUp tests import nine names from the planning test module (`DENY_BRANCHES`, `DENY_NAMES`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows` in the protocol test; `DENY_BRANCHES`, `DENY_NAMES` in the command test); `_section(text, start, end)` raises `ValueError` when a heading is missing because it uses `text.index`.
- The skill text may not hold the words `gh api` or `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py`), nor a turn-end marker phrase such as "approve the plan" (`tests/skills/test_turn_end_marker.py` lines 30 to 41, which scans `.md` files only) without a `DECISION NEEDED:` line near it. No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call or a GitHub write. Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff version pinned by the project. Never print the token.
- Review cap: three review attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1b.md`; the executor's later attempts (A4 and A5 of its retry ladder) are not used.
- The per-kind and per-count asserts of `tests/skills/iteration_clickup/test_data_files.py` (`KIND_COUNTS` and the `len(codes)` check) are not edited: the request names only the two static tests. The result file records this as a known gap.
- The skill text and the command are also scanned for git and GitHub write verbs by `tests/skills/test_worker_contract.py` (`git add`, `commit`, `push`, `merge`, `stash`, `update-ref`, `worktree add` and `remove`, as well as `gh api` and `gh pr`); the new text avoids all of them.
- The second copy of the design in the planning-skill worktree is another worktree's file and is not touched.
- C-1's plan criterion that a ref may not be over-long is superseded by this increment: no test limits the length of a skill text file.
Start sha: 7bcff7aad33e75a1a2a11418edde5ba23c9e262e
Diff against the start snapshot: 
diff --git a/tests/commands/test_iteration_clickup_command.py b/tests/commands/test_iteration_clickup_command.py
index 6abbd7d16..84284b790 100644
--- a/tests/commands/test_iteration_clickup_command.py
+++ b/tests/commands/test_iteration_clickup_command.py
@@ -21,6 +21,7 @@ STOP_HEADING = "STOP rules (checked after Activation)"
 SECTIONS = [
     "Triggers",
     "Usage",
+    "Examples",
     "Outputs",
     "Boundaries",
     "Activation",
@@ -75,7 +76,7 @@ FRONTMATTER = {
 }
 WORKER_RULE = "- Started as a worker:"
 WIDE_DASH_RE = re.compile("[" + chr(0x2013) + chr(0x2014) + "]")
-MAX_LINES = 100
+START_FLAGS = ["--plan-run", "--resume", "--status"]
 
 
 def _command() -> str:
@@ -162,7 +163,9 @@ def check_usage(text: str) -> None:
     usage = _section(text, "Usage")
     block = usage.split("```text", 1)[1].split("```", 1)[0]
     lines = [ln for ln in block.splitlines() if ln.strip()]
-    assert len(lines) == 3, "the usage block has the three start forms"
+    assert sorted(_start_flag(ln) for ln in lines) == START_FLAGS, (
+        "the usage block has the start forms of the named list"
+    )
     assert all(ln.startswith("/sc:iteration-clickup --") for ln in lines), (
         "usage lines start with the command"
     )
@@ -175,6 +178,35 @@ def check_usage(text: str) -> None:
     assert _table_forms(text) == TABLE_FORMS, "the flags table forms"
 
 
+def _start_flag(line: str) -> str:
+    """The one start flag of a usage or example line, or a message when it has none or several."""
+    found = [f for f in START_FLAGS if re.search(rf"(?<![\w-]){f}(?![\w-])", line)]
+    return found[0] if len(found) == 1 else f"not one start flag: {line}"
+
+
+def check_examples(text: str) -> None:
+    examples = _section(text, "Examples")
+    block = examples.split("```text", 1)[1].split("```", 1)[0]
+    lines = [ln for ln in block.splitlines() if ln.strip()]
+    assert lines, "the Examples block is empty"
+    for line in lines:
+        assert line.startswith("/sc:iteration-clickup --"), f"not a command: {line}"
+        flags = set(re.findall(r"--[a-z][a-z-]*", line))
+        assert flags <= USAGE_FLAGS, f"a flag outside the flags table: {line}"
+        assert not flags & set(REMOVED_FLAGS), f"a removed flag: {line}"
+        start = _start_flag(line)
+        assert start in START_FLAGS, f"not exactly one start form: {line}"
+        if start != "--plan-run":
+            assert not flags & {"--iteration", "--previous"}, (
+                f"--iteration or --previous without --plan-run: {line}"
+            )
+        if start != "--resume":
+            assert not flags & {"--refresh", "--take-over"}, (
+                f"--refresh or --take-over without --resume: {line}"
+            )
+    assert not WIDE_DASH_RE.search(block), "a dash in the Examples block"
+
+
 def check_removed_flag(text: str, flag: str) -> None:
     rules = _section(text, STOP_HEADING)
     assert f"`{flag}`" in rules, f"STOP rules do not name {flag}"
@@ -221,7 +253,6 @@ def check_read_only_and_triggers(text: str) -> None:
 
 
 def check_text_rules(text: str) -> None:
-    assert len(text.splitlines()) <= MAX_LINES, "more than 100 lines"
     assert "src/superclaude" not in text
     assert not WIDE_DASH_RE.search(text), "an em dash or an en dash"
     assert not re.search(r"^#+\s*Unattended mode", text, re.M | re.I)
@@ -279,10 +310,14 @@ def test_read_only_sentence_and_triggers():
     check_read_only_and_triggers(_command())
 
 
-def test_size_dashes_worker_rule_and_no_literal():
+def test_dashes_worker_rule_and_no_literal():
     check_text_rules(_command())
 
 
+def test_every_example_is_one_start_form_of_the_flags_table():
+    check_examples(_command())
+
+
 # -- negative tests: break one thing and the check raises -----------------------------
 
 
@@ -411,7 +446,7 @@ def test_a_dropped_table_row_fails_the_usage_check():
 
 
 def test_a_fourth_start_form_fails_the_usage_check():
-    with pytest.raises(AssertionError, match="three start forms"):
+    with pytest.raises(AssertionError, match="named list"):
         check_usage(
             _command().replace(
                 "--status <run id> [--config <path>]\n```",
@@ -499,10 +534,9 @@ def test_an_outputs_section_that_lets_the_worker_stop_print_a_block_fails():
         "\nthe list 90123 is used\n",
         "\nfirst, then " + chr(0x2014) + " next\n",
         "\n1" + chr(0x2013) + "2\n",
-        "\n" + "x\n" * 100,
     ],
 )
-def test_an_unattended_section_a_source_path_a_literal_a_dash_or_a_long_file_fails(
+def test_an_unattended_section_a_source_path_a_literal_or_a_dash_fails(
     extra,
 ):
     with pytest.raises(AssertionError):
@@ -533,3 +567,37 @@ def test_triggers_that_drop_the_recorded_authorization_fail():
     )
     with pytest.raises(AssertionError):
         check_read_only_and_triggers(broken)
+
+
+# the Examples section
+
+
+def test_dropping_the_examples_section_fails_the_order_check():
+    text = _command()
+    block = _section(text, "Examples")
+    with pytest.raises(AssertionError, match="sections are"):
+        check_section_order(text.replace(block, "", 1))
+
+
+def test_moving_the_examples_after_activation_fails_the_order_check():
+    text = _command()
+    block = _section(text, "Examples")
+    moved = text.replace(block, "", 1).replace(
+        "## Related Commands", block + "## Related Commands", 1
+    )
+    with pytest.raises(AssertionError, match="sections are"):
+        check_section_order(moved)
+
+
+@pytest.mark.parametrize(
+    ("old", "new", "match"),
+    [
+        ("--resume <run id> --refresh", "--resume <run id> --unattended", "outside the flags table"),
+        ("--status <run id> --config <path>", "--status <run id> --resume <run id>", "not exactly one start form"),
+        ("--resume <run id> --refresh", "--plan-run <dir> --iteration <id> --refresh", "without --resume"),
+        ("--status <run id> --config <path>", "--status <run id> --previous none", "without --plan-run"),
+    ],
+)  # fmt: skip
+def test_a_bad_example_fails(old, new, match):
+    with pytest.raises(AssertionError, match=match):
+        check_examples(_command().replace(old, new, 1))

Q2b note: tests only; the test imports DENY_BRANCHES and DENY_NAMES from tests/skills/test_iteration_plan_protocol.py, unchanged. Result: 124 passed (command test, planning command test, frontmatter test); pinned ruff 0.15.20 clean.


Codegraph context:
index_state: fresh
checked_at: 2026-12-15T02:59:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): see the note after the diff, if any.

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
