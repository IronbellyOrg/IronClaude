15ad7f51998548219b2977507a102dc5dcb57f8b
Review one task for spec compliance.

Task brief: ## Task 5: Add the naming and precedence tests

Depends on: Task 3, Task 4

Covers: REQ-925001, REQ-925003

Add these tests to `tests/unit/test_ccsession_tag.py` after the existing Orca tests, using the helpers of Task 4 and `origin=https://github.com/Org/Repo.git` so the name is `COORD-Repo` (MF1: here and in Tasks 6 and 7, `Repo` and `SESSION_ID` stand for a repository name and a seeded session id unique to that test, not the shared `SESSION_ID`, so each name is `COORD-Repo<n>`; each case gets its own `tmp_path`, with its own fake `ps` and `record.json`; every refused or started case asserts the exit status):
- `test_orca_coordinator_folder_gets_coord_name`: parametrized over no terminal (`_orca_no_tty`) and a terminal (`_orca_tty` with `keys=None`); asserts `--name COORD-Repo` occurs once in the recorded argv, `record["topic"] == "COORD-Repo"`, `record["origin"] == "agent"`, and the question text `ORCA_QUESTION` is never printed.
- `test_orca_coordinator_rule_only_for_exact_folder_name`: folders `work`, `coordinator` and `Coordinator-2`; asserts the recorded name does not start with `COORD-` and is that folder's automatic name (folder name, then stamp), checked by a pattern built from the folder name and not by `AUTO_LABEL`, which is anchored to `work`.
- `test_orca_explicit_name_and_resume_beat_coordinator_default`: parametrized over `CCSESSION_NAME=mine`, `--name x`, `-n x`, `--name=x`, `--resume <id>`, `--continue`, `--session-id <id>`, `-p hi`, `--version` and `CCSESSION_AUTOSTART=0`; asserts no `COORD-` in argv.
- `test_orca_coordinator_prompt_reaches_claude_last`: a prompt argument in the Coordinator folder gives `--name COORD-Repo` and the prompt as the last argument.
- `test_orca_coordinator_symlinks_use_physical_folder`: a link named `Coordinator` to another folder leaves the rule off; a link named `x` to a real `Coordinator` folder turns it on.
- `test_orca_coordinator_nested_folder_counts` (MF7): in an ordinary repository made with `_coord_repo(..., folder="work")`, a launch from its subfolder `notes/Coordinator` gets `--name COORD-Repo`, because any folder named `Coordinator` counts.

Acceptance criteria:
- `uv run pytest tests/unit/test_ccsession_tag.py -k coord -v` shows each test above passing: a fake `claude` in a folder named `Coordinator` starts with `--name COORD-Repo`, the same launch in any other folder does not, an explicit `CCSESSION_NAME` or `--name` still wins, and `--resume` is untouched.
- The tests that assert `COORD-Repo` is present (folder name, nested folder, prompt, symlink-on) fail when the Coordinator block of Task 3 is removed; the negative tests (other folders, explicit name or resume, symlink-off) are regression checks and are not asked to fail. Check by commenting the block out, running the tests, restoring it and confirming with `git diff` that the file is back as it was (MF2); the tests leave nothing outside `tmp_path`.

AC ids (source order):
T5.AC1: `uv run pytest tests/unit/test_ccsession_tag.py -k coord -v` shows each test above passing: a fake `claude` in a folder named `Coordinator` starts with `--name COORD-Repo`, the same launch in any other folder does not, an explicit `CCSESSION_NAME` or `--name` still wins, and `--resume` is untouched.
T5.AC2: The tests that assert `COORD-Repo` is present (folder name, nested folder, prompt, symlink-on) fail when the Coordinator block of Task 3 is removed; the negative tests (other folders, explicit name or resume, symlink-off) are regression checks and are not asked to fail. Check by commenting the block out, running the tests, restoring it and confirming with `git diff` that the file is back as it was (MF2); the tests leave nothing outside `tmp_path`.
Global constraints: - Owner decision (2026-12-22, chat, quoted in `./source.md` section 1): "925 - yes resume, refuse 2nd copy". Resume the saved conversation; refuse a second live copy; never fall back to an automatic name when a holder is found.
- Edit only `src/superclaude/skills/ccsession-tag/ccsession`, `src/superclaude/skills/ccsession-tag/ccsession-orca`, `src/superclaude/skills/ccsession-tag/README.md` and `tests/unit/test_ccsession_tag.py`. `src/superclaude/` is the source of truth: run `make sync-dev` afterwards and never stage a `.claude/` path.
- No lock, no new state file, no change to ccsession's own resume code (`ccsession` lines 2502-2568), no guard inside `ccsession --name`, and no change to which sessions the ordinary list shows (the session stays agent-named, so `ccsession --here --agents` shows it). The issue words Coder's check as `ccsession --here`, which hides an agent-named session, so this plan checks `ccsession --here --agents` instead; showing Coordinator launches in the ordinary list is the owner's decision, not this plan's (MF5).
- The new wrapper block must never prompt or wait: Orca fails a supervised worker whose Claude is not ready within 60 seconds (`ccsession-orca` header, lines 38-40).
- Explicit names and resume choices keep their behavior: `CCSESSION_NAME`, Claude `--name` / `-n` / `--name=`, resume options, `--session-id`, print mode, `CCSESSION_AUTOSTART=0`, no-session launches and the plain-tab reopen all stay ahead of the new default.
- Run Python through `uv run`; never `python -m` or bare `pip`.
Start sha: 15ad7f51998548219b2977507a102dc5dcb57f8b
Diff against the start snapshot: diff --git a/tests/unit/test_ccsession_tag.py b/tests/unit/test_ccsession_tag.py
index 1b1607103..867ab9eb9 100644
--- a/tests/unit/test_ccsession_tag.py
+++ b/tests/unit/test_ccsession_tag.py
@@ -7523,3 +7523,127 @@ def test_ccsession_tests_never_copy_the_whole_environment():
     files = [here / "test_ccsession_tag.py", here / "test_ccsession_tiers.py"]
     hits = [hit for path in files for hit in _whole_environment_copies(path)]
     assert not hits, f"{len(hits)} whole-environment copies: {hits}"
+
+
+# --- the Coordinator folder (issue 925) ---------------------------------------
+# A launch of ccsession-orca in a folder named exactly Coordinator, with no name
+# and no resume, is named COORD-<RepoName>. Every test takes its own repository
+# name (_repo_name) and its own tmp_path, so tests running side by side never see
+# each other's holders.
+
+
+def _coord_origin(repo: str) -> str:
+    return f"https://github.com/Org/{repo}.git"
+
+
+@pytest.mark.parametrize("terminal", [False, True], ids=["no terminal", "terminal"])
+def test_orca_coordinator_folder_gets_coord_name(
+    tmp_path: Path, terminal: bool
+) -> None:
+    repo = _repo_name()
+    name = f"COORD-{repo}"
+    folder = _coord_repo(tmp_path, _coord_origin(repo))
+    if terminal:
+        output, record = _orca_tty(tmp_path, keys=None, cwd=folder)
+    else:
+        output, record, status = _orca_no_tty(tmp_path, cwd=folder, check=False)
+        assert status == 0, output
+    argv = record["argv"]
+    assert argv.count("--name") == 1, argv
+    assert argv[argv.index("--name") + 1] == name
+    assert record["topic"] == name
+    assert record["origin"] == "agent"
+    assert ORCA_QUESTION not in output
+
+
+@pytest.mark.parametrize("folder", ["work", "coordinator", "Coordinator-2"])
+def test_orca_coordinator_rule_only_for_exact_folder_name(
+    tmp_path: Path, folder: str
+) -> None:
+    repo = _repo_name()
+    cwd = _coord_repo(tmp_path, _coord_origin(repo), folder)
+    output, record, status = _orca_no_tty(tmp_path, cwd=cwd, check=False)
+    assert status == 0, output
+    name = record["topic"]
+    assert not name.startswith("COORD-"), name
+    # The folder's automatic name: the folder, up to four words, a stamp (not
+    # AUTO_LABEL, which is anchored to "work").
+    pattern = rf"^{re.escape(folder)}(-[a-z0-9]+)*-\d{{4}}-\d{{6}}-[0-9a-f]{{4}}$"
+    assert re.match(pattern, name), name
+
+
+_COORD_OVERRIDES = [
+    pytest.param((), {"CCSESSION_NAME": "mine"}, id="CCSESSION_NAME=mine"),
+    pytest.param(("--name", "x"), {}, id="--name x"),
+    pytest.param(("-n", "x"), {}, id="-n x"),
+    pytest.param(("--name=x",), {}, id="--name=x"),
+    pytest.param(("--resume", str(uuid.uuid4())), {}, id="--resume <id>"),
+    pytest.param(("--continue",), {}, id="--continue"),
+    pytest.param(("--session-id", str(uuid.uuid4())), {}, id="--session-id <id>"),
+    pytest.param(("-p", "hi"), {}, id="-p hi"),
+    pytest.param(("--version",), {}, id="--version"),
+    pytest.param((), {"CCSESSION_AUTOSTART": "0"}, id="CCSESSION_AUTOSTART=0"),
+]
+
+
+@pytest.mark.parametrize(("args", "extra"), _COORD_OVERRIDES)
+def test_orca_explicit_name_and_resume_beat_coordinator_default(
+    tmp_path: Path, args: tuple[str, ...], extra: dict[str, str]
+) -> None:
+    folder = _coord_repo(tmp_path, _coord_origin(_repo_name()))
+    output, record, status = _orca_no_tty(
+        tmp_path, *args, cwd=folder, check=False, **extra
+    )
+    assert status == 0, output
+    assert not [a for a in record["argv"] if "COORD-" in a], record["argv"]
+    assert "COORD-" not in (record["topic"] or "")
+
+
+def test_orca_coordinator_prompt_reaches_claude_last(tmp_path: Path) -> None:
+    repo = _repo_name()
+    folder = _coord_repo(tmp_path, _coord_origin(repo))
+    output, record, status = _orca_no_tty(
+        tmp_path, "do the thing", cwd=folder, check=False
+    )
+    assert status == 0, output
+    argv = record["argv"]
+    assert argv.count("--name") == 1, argv
+    assert argv[argv.index("--name") + 1] == f"COORD-{repo}"
+    assert argv[-1] == "do the thing"
+
+
+@pytest.mark.parametrize(
+    "coordinator_link",
+    [True, False],
+    ids=["link named Coordinator", "link to Coordinator"],
+)
+def test_orca_coordinator_symlinks_use_physical_folder(
+    tmp_path: Path, coordinator_link: bool
+) -> None:
+    repo = _repo_name()
+    if coordinator_link:
+        # A link named Coordinator to some other folder: the rule is off.
+        real = _coord_repo(tmp_path, _coord_origin(repo), "real")
+        link = tmp_path / "Coordinator"
+    else:
+        # A link named x to a real Coordinator folder: the rule is on.
+        real = _coord_repo(tmp_path, _coord_origin(repo), "Coordinator")
+        link = tmp_path / "x"
+    link.symlink_to(real, target_is_directory=True)
+    output, record, status = _orca_no_tty(tmp_path, cwd=link, check=False)
+    assert status == 0, output
+    if coordinator_link:
+        assert not record["topic"].startswith("COORD-"), record["topic"]
+    else:
+        assert record["topic"] == f"COORD-{repo}"
+
+
+def test_orca_coordinator_nested_folder_counts(tmp_path: Path) -> None:
+    # Any folder named Coordinator counts, also one inside an ordinary worktree.
+    repo = _repo_name()
+    work = _coord_repo(tmp_path, _coord_origin(repo), folder="work")
+    nested = work / "notes" / "Coordinator"
+    nested.mkdir(parents=True)
+    output, record, status = _orca_no_tty(tmp_path, cwd=nested, check=False)
+    assert status == 0, output
+    assert record["topic"] == f"COORD-{repo}"

diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-030233/artifacts/t5-removal-check.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-030233/artifacts/t5-removal-check.log
new file mode 100644
index 000000000..7ff14df01
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-030233/artifacts/t5-removal-check.log
@@ -0,0 +1,9 @@
+Task 5 block-removal check (run 2026-12-22 by the executor, method: saved copy, restore, sha256 compare)
+Coordinator block of src/superclaude/skills/ccsession-tag/ccsession-orca (the comment through the holder check, up to `name=""`) removed from the working file; `uv run pytest tests/unit/test_ccsession_tag.py -k coord`:
+FAILED test_orca_coordinator_folder_gets_coord_name[no terminal]
+FAILED test_orca_coordinator_folder_gets_coord_name[terminal]
+FAILED test_orca_coordinator_prompt_reaches_claude_last
+FAILED test_orca_coordinator_symlinks_use_physical_folder[link to Coordinator]
+FAILED test_orca_coordinator_nested_folder_counts
+5 failed, 14 passed (the 14 are the negative tests: other folders, explicit name or resume, link named Coordinator)
+Restored from the saved copy: sha256 of the wrapper before and after are equal (521d1197b984845ac2f9f7b1177b2071f0719f72c5d3f5a5545c5e86b547c065) and its git diff against the task start snapshot is unchanged.

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T03:48:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-925
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-925
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the six new tests are appended at the end of tests/unit/test_ccsession_tag.py and call the helpers of Task 4 (`_repo_name`, `_coord_repo`, `_orca_no_tty`, `_orca_tty`) and `ORCA_QUESTION`; nothing calls the new tests, and the existing callers of the helpers are untouched (the 118 orca-group launcher tests passed after Task 4). The repository test `test_ccsession_tests_never_copy_the_whole_environment` scans this file for whole-environment copies; the new code makes none. The wrapper behaviour the tests exercise (`ccsession-orca` lines 198-243) is from Task 3 and is unchanged in this task; the removal check of the acceptance criteria is saved as ./artifacts/t5-removal-check.log (five tests failed with the block removed, the wrapper was restored byte for byte, sha256 equal).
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
