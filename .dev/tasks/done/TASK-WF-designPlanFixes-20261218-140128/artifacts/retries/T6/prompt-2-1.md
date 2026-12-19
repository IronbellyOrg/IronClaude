06226c9dca8027322801cc0a46dbc056f752fb8e
Review one task for spec compliance.

Task brief: ## Task 6: Add the whole-script guard tests

Depends on: Task 5

Add the last cases to `tests/skills/test_release_testing_build_template.py` (design tests 8c, 9 and 10 and the A6 check of section 5): with the `GH_TOKEN` canary of `ScratchRepo.env()` set, the canary is in no stdout, stderr or recorded body; the script writes no file (the scratch checkout and the temp folder hold the same tree before and after); the set of `gh` subcommands called is a subset of `workflow run`, `run list`, `run view`, and the script text has no `api`, `enable`, `disable`, `rerun` or `cancel` word on a `gh` line; run the A6 scan of `tests/skills/test_release_testing_baselines.py` (its helper `unscoped_gh_lines`, defined at line 207; read it for its exact input) over `build-template.sh` alone and require no unscoped line, which means every `gh run ...` and `gh workflow ...` string of the script, including those inside `printf` or note messages, carries `--repo` or is not written as a `gh` command; a scratch `promote.sh run` that ends `PROMOTED commit=<m> source=<x> pr=<n>` (reuse the fixtures of `tests/skills/test_release_testing_promote.py` lines 906 to 940) has its `commit=` value parsed by the test and passed to the helper, and the dispatch carries `m`, never `x`; the constants named in the script header (poll interval, wait bound, find bound, `GH_TIMEOUT`, `SCAN_BOUND`, list size) exist as assignments in the script; and the skill text (`SKILL.md` and the refs) states none of those numbers as a bound (design test 10, the rule read back from the script that `tests/skills/test_release_testing_protocol.py` line 1190 already follows). If the A6 scan reports a line, change the message text of the script so it no longer reads as an unscoped `gh` command; do not add the script's lines to `docs/testing/release/a6-baseline.md`.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_baselines.py -q` passes with every case of section 7 present in the new file (tests 1 to 10, 8b and 8c; test 3 is split between Tasks 2, 3 and 5 as those tasks say).
- The guard tests are proven live: each one fails against a copy of the script that has the forbidden thing added (a leaked canary, a `gh api` call, an unscoped message), and the three failing runs are saved to `./artifacts/t6-mutations.log`.
- The run of `promote.sh run` in the real-promotion test is the existing script, unchanged, and its `PROMOTED` line is parsed, not typed.
- `docs/testing/release/a6-baseline.md` has no new entry.

AC ids (in source order):
T6.AC1: `uv run pytest tests/skills/test_release_testing_build_template.py tests/skills/test_release_testing_baselines.py -q` passes with every case of section 7 present in the new file (tests 1 to 10, 8b and 8c; test 3 is split between Tasks 2, 3 and 5 as those tasks say).
T6.AC2: The guard tests are proven live: each one fails against a copy of the script that has the forbidden thing added (a leaked canary, a `gh api` call, an unscoped message), and the three failing runs are saved to `./artifacts/t6-mutations.log`.
T6.AC3: The run of `promote.sh run` in the real-promotion test is the existing script, unchanged, and its `PROMOTED` line is parsed, not typed.
T6.AC4: `docs/testing/release/a6-baseline.md` has no new entry.
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: 06226c9dca8027322801cc0a46dbc056f752fb8e
Diff against the start snapshot: diff -- src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh (untracked file, compared with the start snapshot)
diff -- tests/skills/test_release_testing_build_template.py (untracked file, compared with the start snapshot)
--- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -11,7 +11,9 @@
 
 from __future__ import annotations
 
+import hashlib
 import json
+import os
 import re
 import shutil
 import stat
@@ -231,7 +233,9 @@
 # Task 3: the script, its argument rules, its files-table row
 # ---------------------------------------------------------------------------
 
-SCRIPT = SCRIPTS_DIR / "build-template.sh"
+# BUILD_TEMPLATE_UNDER_TEST is a test-only setting: the guard tests are run against a copy of the
+# script that has a forbidden thing added, to prove that each guard fails when it should.
+SCRIPT = Path(os.environ.get("BUILD_TEMPLATE_UNDER_TEST") or SCRIPTS_DIR / "build-template.sh")
 UPSTREAM_MIXED = "SuperClaude-Org/SuperClaude_Framework"
 GOOD = {
     "--commit": GOOD_COMMIT,
@@ -1177,3 +1181,167 @@
     text = SCRIPT.read_text(encoding="utf-8")
     assert "not installed yet" not in text
     assert "Interim body" not in text
+
+
+# ---------------------------------------------------------------------------
+# Task 6: the guard tests of the whole script (each one is proven live by a mutated copy of the
+# script that has the forbidden thing added, see artifacts/t6-mutations.log of the plan package)
+# ---------------------------------------------------------------------------
+
+CANARY = "canary-gh-token-0001"  # the GH_TOKEN value that ScratchRepo.env() puts in the environment
+
+
+def file_state(*roots: Path) -> dict[str, str]:
+    """Every file under the roots with a hash of its bytes, and every folder: a tree snapshot."""
+    state: dict[str, str] = {}
+    for root in roots:
+        for path in sorted(root.rglob("*")):
+            key = str(path)
+            if path.is_symlink():
+                state[key] = "link:" + os.readlink(path)
+            elif path.is_dir():
+                state[key] = "dir"
+            else:
+                state[key] = hashlib.sha256(path.read_bytes()).hexdigest()
+    return state
+
+
+def test_guard_the_gh_token_canary_is_in_no_output_and_no_recorded_call(repo: ScratchRepo) -> None:
+    assert repo.env()["GH_TOKEN"] == CANARY
+    finished_build(repo)
+    ok = scan(repo, env=FAST)
+    assert ok.code == 0, (ok.stdout, ok.stderr)
+    # a refused dispatch and a failed build print other lines: the canary is in none of them
+    fake_runs(repo, [], dispatch=[])
+    repo.gh.on(r"^workflow run", stderr="HTTP 403: no permission", code=1)
+    denied = scan(repo, env=FAST)
+    assert denied.code == 1
+    for res in (ok, denied):
+        assert CANARY not in res.stdout and CANARY not in res.stderr
+    assert all(CANARY not in " ".join(c) for c in repo.gh.calls())
+    assert repo.gh.bodies() == []
+
+
+def test_guard_the_script_writes_no_file_and_makes_no_folder(repo: ScratchRepo) -> None:
+    finished_build(repo)
+    before = file_state(repo.work, repo.tmp, repo.home)
+    res = scan(repo, env=FAST)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert file_state(repo.work, repo.tmp, repo.home) == before
+
+
+def test_guard_only_the_three_gh_subcommands_are_called_and_none_of_the_forbidden_ones(
+    repo: ScratchRepo,
+) -> None:
+    finished_build(repo)
+    res = scan(repo, env=FAST)
+    assert res.code == 0, (res.stdout, res.stderr)
+    used = {" ".join(c[:2]) for c in repo.gh.calls()}
+    assert used <= {"workflow run", "run list", "run view"}, used
+    assert used == {"workflow run", "run list", "run view"}, used
+    for call in repo.gh.calls():
+        assert call[0] != "api" and not {"enable", "disable", "rerun", "cancel", "delete"} & set(call[:2]), call
+        assert "allow_unreleased_tree" not in " ".join(call)
+    # and no gh line of the text names a forbidden word, whether it is written gh or gh_call
+    for ln in code_lines(SCRIPT.read_text(encoding="utf-8")):
+        if re.search(r"\bgh(_call)?\b", ln):
+            assert not re.search(r"\b(api|enable|disable|rerun|cancel|delete|allow_unreleased_tree)\b", ln), ln
+
+
+def test_guard_the_a6_scan_finds_no_unscoped_gh_line_in_the_script_alone(tmp_path: Path) -> None:
+    from tests.skills.test_release_testing_baselines import unscoped_gh_lines
+
+    copy = tmp_path / "src" / "superclaude" / "skills" / "sc-release-testing-protocol" / "scripts"
+    copy.mkdir(parents=True)
+    shutil.copyfile(SCRIPT, copy / "build-template.sh")
+    # every gh run ... and gh workflow ... string of the script, also in printf or note text,
+    # carries --repo or is not written as a gh command
+    assert unscoped_gh_lines(tmp_path) == {}
+
+
+def test_guard_a_real_promoted_line_gives_the_commit_the_dispatch_carries(repo: ScratchRepo) -> None:
+    from tests.skills import test_release_testing_promote as promote_tests
+
+    m = repo.make_merge()
+    promote_tests.gh_merge_flow(repo, m)
+    poll = promote_tests.Poll(
+        repo, [promote_tests.poll_json(repo.x, "polling"), promote_tests.poll_json(repo.x)]
+    )
+    promoted = promote_tests.run_cmd(repo, poll)  # the existing promote.sh run, unchanged
+    assert promoted.code == 0, (promoted.stdout, promoted.stderr)
+    found = re.fullmatch(
+        r"PROMOTED commit=([0-9a-f]{40}) source=([0-9a-f]{40}) pr=[0-9]+", promoted.lines[-1]
+    )
+    assert found, promoted.lines
+    commit, source = found.groups()  # the value comes from the line, it is not typed here
+    assert commit == m and source == repo.x and commit != source
+    before = len(repo.gh.calls())
+    finished_build(repo, log=proof_for(commit, NEW_RUN))
+    res = scan(repo, env=FAST, commit=commit)
+    assert res.code == 0, (res.stdout, res.stderr)
+    (call,) = [c for c in repo.gh.calls()[before:] if c[0] == "workflow"]
+    assert call[-2:] == ["-f", f"sha={commit}"]
+    assert all(source not in " ".join(c) for c in repo.gh.calls()[before:])
+
+
+def test_guard_the_bounds_of_the_header_are_assignments_of_the_script() -> None:
+    text = SCRIPT.read_text(encoding="utf-8")
+    values = {
+        name: int(num)
+        for name, num in re.findall(
+            r"^(POLL_INTERVAL|WAIT_BOUND|FIND_BOUND|GH_TIMEOUT|SCAN_BOUND|LIST_SIZE)=([0-9]+)$", text, re.M
+        )
+    }
+    assert set(values) == {"POLL_INTERVAL", "WAIT_BOUND", "FIND_BOUND", "GH_TIMEOUT", "SCAN_BOUND", "LIST_SIZE"}
+    header = " ".join(" ".join(text.split("\nset -u")[0].splitlines()).replace("#", " ").split())
+    for name, words in {
+        "POLL_INTERVAL": r"poll interval ([0-9]+)",
+        "WAIT_BOUND": r"wait bound ([0-9]+)",
+        "FIND_BOUND": r"find bound ([0-9]+)",
+        "GH_TIMEOUT": r"one gh call ([0-9]+)",
+        "SCAN_BOUND": r"as a whole ([0-9]+)",
+        "LIST_SIZE": r"list size of ([0-9]+)",
+    }.items():
+        found = re.search(words, header)
+        assert found and int(found.group(1)) == values[name], (name, words)
+
+
+BOUND_NAMES = ("POLL_INTERVAL", "WAIT_BOUND", "FIND_BOUND", "GH_TIMEOUT", "SCAN_BOUND", "LIST_SIZE")
+
+
+def bound_numbers(script_text: str) -> set[int]:
+    """The values of the bound constants of the script, read from its assignments."""
+    found = re.findall(rf"^({'|'.join(BOUND_NAMES)})=([0-9]+)$", script_text, re.M)
+    assert {name for name, _ in found} == set(BOUND_NAMES), found
+    return {int(value) for _, value in found}
+
+
+def states_a_bound(text: str, numbers: set[int]) -> bool:
+    """True when a sentence about the template build names one of the bound numbers."""
+    for sentence in re.split(r"(?<=[.!?])\s+|\n+", text):
+        if not re.search(r"build-template|TEMPLATE_BUILD|template build", sentence, re.I):
+            continue
+        for n in re.findall(r"(?<![\w.-])[0-9]+(?![\w.-])", sentence):
+            if int(n) in numbers:
+                return True
+    return False
+
+
+def test_guard_the_numbers_of_the_skill_text_check_are_read_from_the_script() -> None:
+    text = SCRIPT.read_text(encoding="utf-8")
+    assert bound_numbers(text) == {30, 3600, 120, 600, 20}  # the six values the script holds today
+    # change a constant of the script and the checked numbers follow it
+    changed = text.replace("\nWAIT_BOUND=3600\n", "\nWAIT_BOUND=4242\n").replace("\nLIST_SIZE=20\n", "\nLIST_SIZE=7\n")
+    assert changed != text
+    assert bound_numbers(changed) == {30, 4242, 120, 600, 7}
+
+
+def test_guard_the_skill_text_states_none_of_the_bound_numbers() -> None:
+    numbers = bound_numbers(SCRIPT.read_text(encoding="utf-8"))
+    # the check itself: it finds a bound in a sentence about the build and ignores other numbers
+    assert states_a_bound("The TEMPLATE_BUILD wait is 3600 seconds.", numbers)
+    assert states_a_bound("build-template.sh polls every 30 seconds", numbers)
+    assert not states_a_bound("The TEMPLATE_BUILD line has 4 words.", numbers)
+    assert not states_a_bound("Rows 120 to 130 of the catalogue.", numbers)
+    for path in [SKILL_MD, *sorted((SKILL_DIR / "refs").glob("*.md"))]:
+        assert not states_a_bound(path.read_text(encoding="utf-8"), numbers), path.name


Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Dependents (Q2b, Grep on the floor: test code; context only, not in the touched set):
- The new tests import unscoped_gh_lines from tests/skills/test_release_testing_baselines.py and Poll, poll_json, gh_merge_flow, run_cmd from tests/skills/test_release_testing_promote.py (existing helpers, unchanged).
- SCRIPT in the test file now honours the test-only environment variable BUILD_TEMPLATE_UNDER_TEST so a guard can be run against a copy of the script with a forbidden thing added; the three mutation runs the plan asks for (and four more) are in .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-140128/artifacts/t6-mutations.log.
- scripts/build-template.sh is NOT changed by this task (its text is read by the guards); docs/testing/release/a6-baseline.md is unchanged.
- The acceptance runs and lint are in artifacts/t6-green.log.

Delta diff from the previous reviewed tree (empty on the first review): --- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -1306,6 +1306,16 @@
         assert found and int(found.group(1)) == values[name], (name, words)
 
 
+BOUND_NAMES = ("POLL_INTERVAL", "WAIT_BOUND", "FIND_BOUND", "GH_TIMEOUT", "SCAN_BOUND", "LIST_SIZE")
+
+
+def bound_numbers(script_text: str) -> set[int]:
+    """The values of the bound constants of the script, read from its assignments."""
+    found = re.findall(rf"^({'|'.join(BOUND_NAMES)})=([0-9]+)$", script_text, re.M)
+    assert {name for name, _ in found} == set(BOUND_NAMES), found
+    return {int(value) for _, value in found}
+
+
 def states_a_bound(text: str, numbers: set[int]) -> bool:
     """True when a sentence about the template build names one of the bound numbers."""
     for sentence in re.split(r"(?<=[.!?])\s+|\n+", text):
@@ -1317,8 +1327,17 @@
     return False
 
 
+def test_guard_the_numbers_of_the_skill_text_check_are_read_from_the_script() -> None:
+    text = SCRIPT.read_text(encoding="utf-8")
+    assert bound_numbers(text) == {30, 3600, 120, 600, 20}  # the six values the script holds today
+    # change a constant of the script and the checked numbers follow it
+    changed = text.replace("\nWAIT_BOUND=3600\n", "\nWAIT_BOUND=4242\n").replace("\nLIST_SIZE=20\n", "\nLIST_SIZE=7\n")
+    assert changed != text
+    assert bound_numbers(changed) == {30, 4242, 120, 600, 7}
+
+
 def test_guard_the_skill_text_states_none_of_the_bound_numbers() -> None:
-    numbers = {30, 3600, 120, 600, 20}
+    numbers = bound_numbers(SCRIPT.read_text(encoding="utf-8"))
     # the check itself: it finds a bound in a sentence about the build and ignores other numbers
     assert states_a_bound("The TEMPLATE_BUILD wait is 3600 seconds.", numbers)
     assert states_a_bound("build-template.sh polls every 30 seconds", numbers)

Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=tests/skills/test_release_testing_build_template.py:1321 anchor="the rule read back from the script that `tests/skills/test_release_testing_protocol.py` line 1190 already follows" chk=n,n,n,y family=test10-bound-numbers fix=build `numbers` from the `values` parsed out of the script's assignments (as the test at :1287 does) instead of the literal `{30, 3600, 120, 600, 20}`, and add `LIST_SIZE` to the check covers="the rule read back from the script": The skill-text test types the bound numbers in the test, so it does not read them back from the script. If a constant in build-template.sh changes, this test goes on checking the old numbers.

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
