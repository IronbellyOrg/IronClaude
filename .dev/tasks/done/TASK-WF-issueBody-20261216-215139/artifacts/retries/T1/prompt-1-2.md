b6efa154123b6114412c92eca1e0b762941ae673
Review one task for spec compliance.

Task brief: ## Task 1: Add the failing-first large-catalogue test for build and post

Add two tests to `tests/skills/test_release_testing_record.py`, next to the existing build and post tests (the `world` fixture at line 1058, `arm_build(..., subs=...)` at 1120, `run_build` at 1146, `run_post` at 2974). Each builds sub-issue records with `sub(...)`-shaped fields but with padded bodies: the marker line stays on its own line, a long filler line follows, every body is below 131,072 bytes and the sum of all bodies is above 131,072 bytes (use enough rows from `ROW_NUMS`, or extra sub-issues through `extra_subs`, to reach the sum). Give every row a passing result for the live head (`all_pass`) so that only the transport can fail. The first test runs `run_build`; the second runs `run_post` with `GO`.

Before any script change, run the two tests and save their output to `./artifacts/task1-fail-before.txt`. Both must fail at the transport (the `REFUSE gh_failed: jq failed while matching the rows to their issues` line, exit code 1) and the post test must show that `comment_calls(repo)` is empty, so the failure is the defect and not a missing fixture.

Acceptance criteria:
- A test in `tests/skills/test_release_testing_record.py` asserts, with explicit numbers, that the combined UTF-8 size of the padded bodies is above 131072 and that each single body is below 131072.
- The build test asserts exit code 0, the line `VERDICT PASS` and a full `RECORD` block once the defect is fixed; the post test asserts `POSTED record #41 GO <head>` and exactly one `issue comment` call on the parent once the defect is fixed.
- `./artifacts/task1-fail-before.txt` shows both new tests failing on the unfixed scripts with `jq failed while matching the rows to their issues` and an empty list of comment calls for post.
- No existing test in `tests/skills/test_release_testing_record.py` is changed by this task.

AC ids (in source order):
T1.AC1: A test in `tests/skills/test_release_testing_record.py` asserts, with explicit numbers, that the combined UTF-8 size of the padded bodies is above 131072 and that each single body is below 131072.
T1.AC2: The build test asserts exit code 0, the line `VERDICT PASS` and a full `RECORD` block once the defect is fixed; the post test asserts `POSTED record #41 GO <head>` and exactly one `issue comment` call on the parent once the defect is fixed.
T1.AC3: `./artifacts/task1-fail-before.txt` shows both new tests failing on the unfixed scripts with `jq failed while matching the rows to their issues` and an empty list of comment calls for post.
T1.AC4: No existing test in `tests/skills/test_release_testing_record.py` is changed by this task.
Global constraints: ## Constraints

- Allowed files: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, `docs/testing/release/rehearsal.md`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_step_files.py`. No size limit is placed on the diff. A change that needs another file stops and asks first.
- Keep every refusal token and message of the scripts exactly as it is, including `REFUSE gh_failed: jq failed while matching the rows to their issues`, and keep every JSON shape the scripts build.
- Do not truncate data, shrink the catalogue or raise the argument limit as a substitute for moving the data off the command line.
- New tests read only tracked repository files, use temporary fixtures and the fake `gh` of `tests/skills/release_testing_fakes.py`, and need no live GitHub or Orca call. Delete nothing with `rm`.
- The runbook edits are instructions for a person. Nothing in this plan runs a GitHub or Orca write.
- The runbook keeps its writing rules: no em dash or en dash, times in US Central, no upstream repository name, every `gh` command names its repository, every shell variable is set in the block that uses it.
Start sha: b6efa154123b6114412c92eca1e0b762941ae673
Diff against the start snapshot: diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index df817fa43..053358a9b 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -3024,6 +3024,65 @@ def test_post_go_writes_one_record_comment_on_the_parent(
     assert "{{" not in body and body.count("```") == 2
 
 
+# -- a catalogue whose row bodies together are larger than one argument can carry -------
+
+# Linux refuses one command-line argument above 131072 bytes (32 pages of 4 KiB), so a jq
+# call that is given all the row issue bodies as one --argjson stops with "Argument list too
+# long". The first live rehearsal hit this with 47 rows and 156408 bytes of bodies.
+ARG_LIMIT = 131072
+
+
+def padded_subs(per_body: int = 30_000) -> list[dict]:
+    """The six fixture rows as sub-issues whose bodies are long: each stays well below the
+    limit of one argument, together they are above it."""
+    padded = []
+    for row, number in ROW_NUMS.items():
+        s = sub(number, row)
+        s["body"] += "x" * per_body + "\n"
+        padded.append(s)
+    return padded
+
+
+def test_the_padded_bodies_are_each_below_and_together_above_one_argument(
+    repo: ScratchRepo, world: World
+) -> None:
+    sizes = [len(s["body"].encode("utf-8")) for s in padded_subs()]
+    assert max(sizes) < ARG_LIMIT
+    assert sum(sizes) > ARG_LIMIT
+
+
+def test_build_accepts_row_bodies_larger_than_one_argument_can_carry(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head), subs=padded_subs())
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
+    assert "VERDICT PASS" in res.lines
+    lines, pairs = record_of(res)  # the fenced record block, parsed
+    assert list(pairs) == template_keys()
+    assert pairs["verdict"] == "PASS" and pairs["commit"] == head
+    assert len(lines) > 4
+    assert "jq failed while matching the rows to their issues" not in res.stdout
+
+
+def test_post_accepts_row_bodies_larger_than_one_argument_can_carry(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head), subs=padded_subs())
+    res = run_post(repo, world, "GO")
+    assert res.code == 0, (
+        res.stdout[-600:],
+        res.stderr[-600:],
+        f"comment calls: {comment_calls(repo)}",
+    )
+    assert res.stdout == f"POSTED record #{PARENT_N} GO {head}\n"
+    calls = comment_calls(repo)
+    assert len(calls) == 1
+    assert calls[0][:5] == ["issue", "comment", str(PARENT_N), "--repo", REPO_SLUG]
+
+
 def test_post_runs_the_same_computation_as_build(
     repo: ScratchRepo, world: World
 ) -> None:

diff --git a/.dev/tasks/to-do/TASK-WF-issueBody-20261216-215139/artifacts/task1-fail-before.txt b/.dev/tasks/to-do/TASK-WF-issueBody-20261216-215139/artifacts/task1-fail-before.txt
new file mode 100644
index 000000000..45ce9a465
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueBody-20261216-215139/artifacts/task1-fail-before.txt
@@ -0,0 +1,34 @@
+# Task 1: new tests on the UNFIXED scripts (before Task 2), 2026-12-16T21:58:19Z
+# command: uv run pytest tests/skills/test_release_testing_record.py -k 'padded or larger_than_one_argument' -q -p no:cacheprovider
+============================= test session starts ==============================
+platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
+SuperClaude: 6.4.1
+rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-record-sh-rehearsal-gaps
+configfile: pyproject.toml
+plugins: anyio-4.16.0, superclaude-6.4.1
+collected 422 items / 419 deselected / 3 selected
+
+tests/skills/test_release_testing_record.py .FF                          [100%]
+
+=================================== FAILURES ===================================
+_______ test_build_accepts_row_bodies_larger_than_one_argument_can_carry _______
+tests/skills/test_release_testing_record.py:3060: in test_build_accepts_row_bodies_larger_than_one_argument_can_carry
+    assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
+E   AssertionError: ('REFUSE gh_failed: jq failed while matching the rows to their issues
+E     ', '/tmp/pytest-of-coder/pytest-1929/test_build_accepts_row_bodies_0/skill-copy/scripts/record.sh: line 669: /usr/bin/jq: Argument list too long
+E     ')
+E   assert 1 == 0
+E    +  where 1 = Result(stdout='REFUSE gh_failed: jq failed while matching the rows to their issues\n', stderr='/tmp/pytest-of-coder/py...test_build_accepts_row_bodies_0/skill-copy/scripts/record.sh: line 669: /usr/bin/jq: Argument list too long\n', code=1).code
+_______ test_post_accepts_row_bodies_larger_than_one_argument_can_carry ________
+tests/skills/test_release_testing_record.py:3072: in test_post_accepts_row_bodies_larger_than_one_argument_can_carry
+    assert res.code == 0, (
+E   AssertionError: ('REFUSE gh_failed: jq failed while matching the rows to their issues
+E     ', '/tmp/pytest-of-coder/pytest-1929/test_post_accepts_row_bodies_l0/skill-copy/scripts/record.sh: line 669: /usr/bin/jq: Argument list too long
+E     ', 'comment calls: []')
+E   assert 1 == 0
+E    +  where 1 = Result(stdout='REFUSE gh_failed: jq failed while matching the rows to their issues\n', stderr='/tmp/pytest-of-coder/py...test_post_accepts_row_bodies_l0/skill-copy/scripts/record.sh: line 669: /usr/bin/jq: Argument list too long\n', code=1).code
+=========================== short test summary info ============================
+FAILED tests/skills/test_release_testing_record.py::test_build_accepts_row_bodies_larger_than_one_argument_can_carry
+FAILED tests/skills/test_release_testing_record.py::test_post_accepts_row_bodies_larger_than_one_argument_can_carry
+================= 2 failed, 1 passed, 419 deselected in 2.81s ==================
+rc=1

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index 9b12f4b64..053358a9b 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -3059,7 +3059,10 @@ def test_build_accepts_row_bodies_larger_than_one_argument_can_carry(
     res = run_build(repo, world)
     assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
     assert "VERDICT PASS" in res.lines
-    assert "\nRECORD\n" in res.stdout
+    lines, pairs = record_of(res)  # the fenced record block, parsed
+    assert list(pairs) == template_keys()
+    assert pairs["verdict"] == "PASS" and pairs["commit"] == head
+    assert len(lines) > 4
     assert "jq failed while matching the rows to their issues" not in res.stdout
 
 

diff --git a/.dev/tasks/to-do/TASK-WF-issueBody-20261216-215139/artifacts/task1-fail-before.txt b/.dev/tasks/to-do/TASK-WF-issueBody-20261216-215139/artifacts/task1-fail-before.txt
deleted file mode 100644
index 45ce9a465..000000000
--- a/.dev/tasks/to-do/TASK-WF-issueBody-20261216-215139/artifacts/task1-fail-before.txt
+++ /dev/null
@@ -1,34 +0,0 @@
-# Task 1: new tests on the UNFIXED scripts (before Task 2), 2026-12-16T21:58:19Z
-# command: uv run pytest tests/skills/test_release_testing_record.py -k 'padded or larger_than_one_argument' -q -p no:cacheprovider
-============================= test session starts ==============================
-platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
-SuperClaude: 6.4.1
-rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-record-sh-rehearsal-gaps
-configfile: pyproject.toml
-plugins: anyio-4.16.0, superclaude-6.4.1
-collected 422 items / 419 deselected / 3 selected
-
-tests/skills/test_release_testing_record.py .FF                          [100%]
-
-=================================== FAILURES ===================================
-_______ test_build_accepts_row_bodies_larger_than_one_argument_can_carry _______
-tests/skills/test_release_testing_record.py:3060: in test_build_accepts_row_bodies_larger_than_one_argument_can_carry
-    assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
-E   AssertionError: ('REFUSE gh_failed: jq failed while matching the rows to their issues
-E     ', '/tmp/pytest-of-coder/pytest-1929/test_build_accepts_row_bodies_0/skill-copy/scripts/record.sh: line 669: /usr/bin/jq: Argument list too long
-E     ')
-E   assert 1 == 0
-E    +  where 1 = Result(stdout='REFUSE gh_failed: jq failed while matching the rows to their issues\n', stderr='/tmp/pytest-of-coder/py...test_build_accepts_row_bodies_0/skill-copy/scripts/record.sh: line 669: /usr/bin/jq: Argument list too long\n', code=1).code
-_______ test_post_accepts_row_bodies_larger_than_one_argument_can_carry ________
-tests/skills/test_release_testing_record.py:3072: in test_post_accepts_row_bodies_larger_than_one_argument_can_carry
-    assert res.code == 0, (
-E   AssertionError: ('REFUSE gh_failed: jq failed while matching the rows to their issues
-E     ', '/tmp/pytest-of-coder/pytest-1929/test_post_accepts_row_bodies_l0/skill-copy/scripts/record.sh: line 669: /usr/bin/jq: Argument list too long
-E     ', 'comment calls: []')
-E   assert 1 == 0
-E    +  where 1 = Result(stdout='REFUSE gh_failed: jq failed while matching the rows to their issues\n', stderr='/tmp/pytest-of-coder/py...test_post_accepts_row_bodies_l0/skill-copy/scripts/record.sh: line 669: /usr/bin/jq: Argument list too long\n', code=1).code
-=========================== short test summary info ============================
-FAILED tests/skills/test_release_testing_record.py::test_build_accepts_row_bodies_larger_than_one_argument_can_carry
-FAILED tests/skills/test_release_testing_record.py::test_post_accepts_row_bodies_larger_than_one_argument_can_carry
-================= 2 failed, 1 passed, 419 deselected in 2.81s ==================
-rc=1

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC2 at=tests/skills/test_release_testing_record.py:3062 anchor="a full `RECORD` block" chk=y,n,n,n family=record-block-assertion fix=Replace the header-only check at line 3062 with a call to the existing record_of(res) helper (line 1181); optionally assert pairs["verdict"] == "PASS" and list(pairs) == template_keys() covers="a full `RECORD` block once the defect is fixed" first=A1 origin=new: The build test checks only that the RECORD header line exists; a fix that prints the header but breaks the fenced block would still pass.
Saved-probe re-check hit locations (may be empty): probe-1-1 family record-block-assertion hits:
1183:    assert "\nRECORD\n" in res.stdout, res.stdout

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
