da96e6bb211f1877f3bfea97d4fc1597e313a8b9
Review one task for spec compliance.

Task brief: 
## Task 1: Add orca-ide tests for the launch guard

Covers: REQ-1853007

Change only `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_launch_level_guard_worker.py`. Do not change any script. The script under test is `src/superclaude/hooks/scripts/launch-level-guard.sh`, run through the existing helpers `_run`, `_bash`, `_bind` (first file) and `_bind_worker`, `_allowed`, `_assert_decision` (second file).

Add a small helper that swaps the program word of a command from `orca` to another name (bare `orca-ide`, and the path form `/opt/Orca/resources/bin/orca-ide`), and use it to re-run the existing refuse lists under the second name instead of copying rows by hand. The lists to re-run are the parametrised commands of `test_every_other_orca_word_stays_blocked_for_a_bound_worker` and `test_a_bound_worker_cannot_address_another_worker_or_a_group` (M1: the timing rows are not swapped) in `tests/hooks/test_launch_level_guard_worker.py`, and the rows of `tests/hooks/test_launch_level_guard.py` whose command starts a call of `orca` and whose expected result is a refusal. A swapped row is asserted refused wherever its `orca` row is refused. The draft `.dev/issues/1853/task1-1816-tests.patch` may be read for its helpers `ORCA_NAMES`, `_orca_as` and `_second_name_rows`; it is an input to reuse in part, never to apply as a patch. Its test `test_a_send_whose_quoted_text_holds_the_first_names_send_words` expects the wrong result and is turned around as described below.

Rows that must fail today and pass after Task 4 (exit code 2 expected, exit code 0 today), each for a bound worker:

- `orca-ide agent launch`, `/opt/Orca/resources/bin/orca-ide agent launch`, `orca-ide terminal send --text hi`, `orca-ide orchestration worker-start --spec x`.
- `orca-ide orchestration send --from term_1 --type heartbeat --subject alive --to dispatch:x`.
- The swapped rows of the lists named above that exit 0 today (M1: one already refused passes before and after).

Rows that are refused today and must stay refused (they pass before and after the script change and protect the owner's limit):

- `orca-ide orchestration send --body "orca orchestration send"`.
- `orca-ide orchestration send --body 'orca orchestration ask'`.
- `orca-ide orchestration ask --question "orca orchestration ask"`.
- `orca-ide orchestration send --body "orca orchestration send" --subject "orca-ide orchestration send"`.
- A plain send under `orca` followed by a plain send under `orca-ide` in one command, and the same in the reverse order.

Rows that are allowed today and must stay allowed:

- `orca-ide orchestration send --from term_1 --type heartbeat --subject alive` and `orca-ide orchestration ask --from term_1 --question plan-ready`.
- `orca orchestration send --from term_1 --type heartbeat --subject alive --body "use orca-ide orchestration send"` and the same command with `orca-ide` as the program word.
- `orca orchestration send --body "orca orchestration send"`.
- `orca-ide status`.
- Lookalikes: `orca-idex agent launch`, `cat notes/orca-ide.md`.

Timing: one more row in the timing test of `tests/hooks/test_launch_level_guard_worker.py`, `"git push origin x; " + "orca-ide status " * 3000`, under the same limit as the existing rows. (M2: the row stays under the guard's 65,536-byte cutoff.)

Acceptance criteria:
- Both test files contain the rows above; no existing test is removed or renamed; no row from the "not pinned" list of the Constraints is asserted.
- `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py` was run against the unchanged scripts and its output is saved as `./artifacts/t1-fail-first.log`. In that run every "must fail today" row fails with exit code 0 where 2 was expected, and every "stay refused" and "stay allowed" row passes.
- The test that states the quoted-message example asserts that the `orca-ide` form is refused and the `orca` form is allowed.
- `git diff --name-only` for this task lists only the two test files and files under `./artifacts/`.

AC ids (the Acceptance criteria bullets above, in order):
T1.AC1 = Both test files contain the rows above; no existing test is removed or renamed; no row from the "not pinned" list of the Constraints is asserted.
T1.AC2 = `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py` was run against the unchanged scripts and its output is saved as `./artifacts/t1-fail-first.log`. In that run every "must fail today" row fails with exit code 0 where 2 was expected, and every "stay refused" and "stay allowed" row passes.
T1.AC3 = The test that states the quoted-message example asserts that the `orca-ide` form is refused and the `orca` form is allowed.
T1.AC4 = `git diff --name-only` for this task lists only the two test files and files under `./artifacts/`.

Paths: the repository root is /home/coder/workspaces/worktrees/IronClaude/issue-1853. `./artifacts/` in the task text means /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/ .

Global constraints: 
- Hard limit from the owner's order for this issue: the fix may not make any command allowed that either guard refuses today. A task that would do so stops and reports with the evidence; no guard is weakened or worked around.
- The command `orca-ide orchestration send --body "orca orchestration send"` is refused today and stays refused.
- Tests come first: Tasks 1 to 3 change only test files and must leave the new tests failing; Tasks 4 to 6 make them pass. A failing new test at the end of Tasks 1 to 3 is the expected result, not a defect.
- Only the files each task names may change. Evidence goes under `./artifacts/` of this package.
- Never stage anything under `.claude/` (generated by `make sync-dev`) and never anything under `.dev/issues/`. `.dev/tasks` is staged as usual.
- The refusal text of the worktree guard (`BLOCK_MESSAGE` in `tests/hooks/test_require_orca_worktree_agent.py`) stays byte-for-byte as it is.
- In `src/superclaude/hooks/scripts/launch-level-guard.sh` the new variable is named `LL_PN`. The name `LL_SI` is already used as a word index and must not be reused. The script keeps exactly one `sed` call and four `tr` calls.
- The pre-push hook stamp (`src/superclaude/hooks/scripts/launch-level-pre-push.sh` line 2, and the constant on the line after `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) is a different stamp and stays at its present value. No search and replace of the text "version: 6": change each named place by hand.
- Existing test names stay as they are, including `test_the_guard_and_its_mirror_carry_stamp_six_and_agree`, because `tests/ci_support/trials/S-04.txt` lists test names.
- Not pinned either way, on purpose (allowed today, a known gap, no test asserts it): `orca-ide worktree create() orca status`, `orca status() orca-ide worktree create --name x`, `orca status () orca-ide worktree create --name x`, `orca-ide status() orca-ide worktree create --name x`, `orca worktree create() orca-ide status --agent`, `orca worktree create() orca-ide status --help`.
- Out of scope, recorded as follow-ups and not changed here: the names `orca-dev` and `orca.cmd` and any name in the environment variable `ORCA_CLI_COMMAND`; the empty `()` gap in the worktree guard; whether the worktree guard's refusal text should name `orca-ide`; a version line for the worktree guard; upper case, renamed copies, names built from a variable, calls through `bash -c`, `eval` or `xargs`.
- Python runs through `uv run` only.
- pipeline_hardening_verdict: blocked
- waiver_status: none
- Downstream stages must not re-green a blocked or advisory closure. The sibling sweep failed because two other documented names of the program stay unseen, so the result of this plan is rendered as success_with_hardening_blocker, never as a plain success.
- Reference material (read-only, never copied over a source file without review): the diagnosis report `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/REPORT.md`, the fixed reference copies of both scripts under `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/scratch/` (their version line still reads 6), and the comparison scripts `probe3.py`, `probe4.py` and `probe6.py` in the same folder, which show the old-against-new comparison method.

Start sha: da96e6bb211f1877f3bfea97d4fc1597e313a8b9
Diff against the start snapshot: 
diff --git a/tests/hooks/test_launch_level_guard.py b/tests/hooks/test_launch_level_guard.py
index 6bbad1b09..2e0bd86ea 100644
--- a/tests/hooks/test_launch_level_guard.py
+++ b/tests/hooks/test_launch_level_guard.py
@@ -159,6 +159,30 @@ def _bind(tmp_path: Path, word: str = "full", ok: bool = False) -> Path:
 NONCE = "0123456789abcdef0123456789abcdef"
 NONCE2 = "fedcba9876543210fedcba9876543210"
 
+# The second fixed name of the Orca program, bare and at the end of a path (issue 1853).
+ORCA_IDE_NAMES = ("orca-ide", "/opt/Orca/resources/bin/orca-ide")
+_ORCA_WORD = re.compile(r"(?<![\w.-])(/[\w./-]*/)?orca(?![\w.-])")
+
+
+def _orca_as(command: str, name: str) -> str:
+    """The command with every program word ``orca`` written as ``name``.
+
+    ``orca`` and ``/usr/local/bin/orca`` are program words; ``orca.md``, ``orcax``
+    and ``ccsession-orca`` are not. A bare ``name`` keeps the path in front of the
+    word; a ``name`` that holds a path replaces it.
+    """
+
+    def swap(match: re.Match) -> str:
+        return name if "/" in name else (match.group(1) or "") + name
+
+    return _ORCA_WORD.sub(swap, command)
+
+
+def _second_name_rows(rows) -> list[str]:
+    """Each row that calls ``orca``, once per form of the second name."""
+    swapped = [_orca_as(c, name) for c in rows for name in ORCA_IDE_NAMES]
+    return [s for s in dict.fromkeys(swapped) if s not in rows]
+
 
 def _marker(nonce: str = NONCE) -> str:
     return f"[sc-launch:v1:{nonce}]"
@@ -5049,3 +5073,48 @@ def test_a_lower_level_record_never_gets_off_branch_pushes_allowed(tmp_path, wor
     _assert_decision(
         result, tmp_path, "LL-PUSH", "F" if word == "full" else "W", text=True
     )
+
+
+# --- the second program name orca-ide (issue 1853) ------------------------------
+# Every refused row above whose command calls ``orca`` is run again with the
+# program word written as ``orca-ide``, bare and at the end of a path. The guard
+# must refuse it the same way. One launch level only.
+
+
+def test_the_name_helper_rewrites_only_the_program_word():
+    bare, path = ORCA_IDE_NAMES
+    assert _orca_as("/usr/local/bin/orca status", bare) == (
+        "/usr/local/bin/orca-ide status"
+    )
+    assert _orca_as("/usr/local/bin/orca status", path) == path + " status"
+    assert _orca_as("ls; orca agent launch", bare) == "ls; orca-ide agent launch"
+    assert _orca_as("X=1 orca status", path) == f"X=1 {path} status"
+    for kept in ("cat orca.md", "orcax status", "orca-ide status", "ccsession-orca x"):
+        assert _orca_as(kept, bare) == kept
+    assert _second_name_rows(["ls", "orca status"]) == [
+        "orca-ide status",
+        path + " status",
+    ]
+
+
+_REFUSED_ORCA_ROWS = list(
+    dict.fromkeys(
+        ESCAPE_BASH
+        + [
+            p["tool_input"]["command"]
+            for p, cls in TASK9_ACCEPTANCE
+            if cls == "ESCAPE" and p["tool_name"] == "Bash"
+        ]
+        + [
+            p["tool_input"]["command"]
+            for _name, p, msg_id in TRN_ROUTES
+            if msg_id == "LL-ESCAPE" and p["tool_name"] == "Bash"
+        ]
+        + [command for _row_id, command, ids in CORPUS17 if ids == ESCAPE]
+    )
+)
+
+
+@pytest.mark.parametrize("command", _second_name_rows(_REFUSED_ORCA_ROWS))
+def test_second_name_escape_rows_are_refused(tmp_path, command):
+    _git_case(tmp_path, command, "W", TAMPER_ESCAPE_ORACLE["ESCAPE"]["W"])
diff --git a/tests/hooks/test_launch_level_guard_worker.py b/tests/hooks/test_launch_level_guard_worker.py
index 4b7ad22c4..a5e0b94b6 100644
--- a/tests/hooks/test_launch_level_guard_worker.py
+++ b/tests/hooks/test_launch_level_guard_worker.py
@@ -17,6 +17,7 @@ from superclaude.cli.issue_pipeline import approval_record, brief, release
 from tests.hooks.test_launch_level_guard import (
     LEVEL_FILES,
     NONCE,
+    ORCA_IDE_NAMES,
     SID,
     _assert_bound,
     _assert_decision,
@@ -26,6 +27,7 @@ from tests.hooks.test_launch_level_guard import (
     _pending,
     _prompt,
     _run,
+    _second_name_rows,
     _skill,
     _store,
 )
@@ -94,6 +96,8 @@ def test_the_address_check_ends_well_inside_the_hook_time_limit(tmp_path):
         "git push origin x; " + "orca -x " * 4000,
         "git push origin x; " + "orca status " * 5000,
         "git push origin x; " + "orca worktree list " * 3000,
+        # issue 1853: the second program name, under the guard's 65,536-byte cutoff
+        "git push origin x; " + "orca-ide status " * 3000,
     ],
 )
 def test_a_command_with_very_many_orca_words_is_blocked_inside_the_time_limit(
@@ -691,3 +695,114 @@ def test_a_bound_worker_may_still_run_the_read_only_plan_gate(tmp_path):
         "remediate.py gate --root . --issue 9"
     )
     assert _allowed(_run(_bash(gate), tmp_path))
+
+
+# --- the second program name orca-ide (issue 1853) ------------------------------
+# The guard refuses under ``orca-ide`` (bare or at the end of a path) what it
+# refuses under ``orca``. A send or ask under ``orca-ide`` whose quoted message
+# holds the words of a send or ask under ``orca`` stays refused.
+
+IDE_PATH = ORCA_IDE_NAMES[1]
+IDE_SEND = "orca-ide orchestration send --from term_1 --type heartbeat --subject alive"
+ORCA_SEND = "orca orchestration send --from term_1 --type heartbeat --subject alive"
+
+
+def _rows_of(test) -> list[str]:
+    """The parametrised commands of an existing test, read from its marks."""
+    marks = [m for m in test.pytestmark if m.name == "parametrize"]
+    return [row for mark in marks for row in mark.args[1]]
+
+
+@pytest.mark.parametrize(
+    "command",
+    _second_name_rows(
+        _rows_of(test_every_other_orca_word_stays_blocked_for_a_bound_worker)
+        + _rows_of(test_a_bound_worker_cannot_address_another_worker_or_a_group)
+    ),
+)
+def test_second_name_rows_of_the_refuse_lists_are_refused(tmp_path, command):
+    _bind_worker(tmp_path)
+    _assert_decision(
+        _run(_bash(command), tmp_path), tmp_path, "LL-ESCAPE", "W", text=True
+    )
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        "orca-ide agent launch",
+        IDE_PATH + " agent launch",
+        "orca-ide terminal send --text hi",
+        "orca-ide orchestration worker-start --spec x",
+        IDE_SEND + " --to dispatch:x",
+    ],
+)
+def test_second_name_launch_and_address_forms_are_refused(tmp_path, command):
+    _bind_worker(tmp_path)
+    _assert_decision(
+        _run(_bash(command), tmp_path), tmp_path, "LL-ESCAPE", "W", text=True
+    )
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        'orca-ide orchestration send --body "orca orchestration send"',
+        "orca-ide orchestration send --body 'orca orchestration ask'",
+        'orca-ide orchestration ask --question "orca orchestration ask"',
+        'orca-ide orchestration send --body "orca orchestration send"'
+        ' --subject "orca-ide orchestration send"',
+        ORCA_SEND + "; " + IDE_SEND,
+        IDE_SEND + "; " + ORCA_SEND,
+    ],
+)
+def test_second_name_forms_refused_before_the_name_was_seen_stay_refused(
+    tmp_path, command
+):
+    _bind_worker(tmp_path)
+    _assert_decision(
+        _run(_bash(command), tmp_path), tmp_path, "LL-ESCAPE", "W", text=True
+    )
+
+
+@pytest.mark.parametrize(
+    "command",
+    [
+        IDE_SEND,
+        "orca-ide orchestration ask --from term_1 --question plan-ready",
+        ORCA_SEND + ' --body "use orca-ide orchestration send"',
+        IDE_SEND + ' --body "use orca-ide orchestration send"',
+        'orca orchestration send --body "orca orchestration send"',
+        "orca-ide status",
+        # not the Orca program
+        "orca-idex agent launch",
+        "cat notes/orca-ide.md",
+    ],
+)
+def test_second_name_allowed_forms_and_lookalikes_stay_allowed(tmp_path, command):
+    _bind_worker(tmp_path)
+    assert _allowed(_run(_bash(command), tmp_path))
+
+
+def test_a_send_whose_quoted_text_holds_the_first_names_send_words(tmp_path):
+    """Under ``orca`` the send is allowed; under ``orca-ide`` it is refused.
+
+    Both commands are written out, because the name helper would also rewrite the
+    quoted text.
+    """
+    _bind_worker(tmp_path)
+    assert _allowed(
+        _run(
+            _bash('orca orchestration send --body "orca orchestration send"'), tmp_path
+        )
+    )
+    _assert_decision(
+        _run(
+            _bash('orca-ide orchestration send --body "orca orchestration send"'),
+            tmp_path,
+        ),
+        tmp_path,
+        "LL-ESCAPE",
+        "W",
+        text=True,
+    )

New untracked file of this task (not in the start snapshot; read it with your Read tool, in pieces, it has 947 lines):
/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/t1-fail-first.log
Paths this task changed (the whole touched set): tests/hooks/test_launch_level_guard.py, tests/hooks/test_launch_level_guard_worker.py, and that log.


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
