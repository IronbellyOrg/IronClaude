33431d63a69b87601dec42346077cf7ede1a429d
Review one task for spec compliance.

Task brief: ## Task 3: Add the fixture repository and the twice-run and prep-scope tests

Depends on: Task 2

In `tests/release_prep/conftest.py` add one fixture, `writer_repo`, that builds a small real git repository in `tmp_path` (a bare `origin` plus a clone, git identity and `GIT_CONFIG_GLOBAL`/`GIT_CONFIG_NOSYSTEM` set through `monkeypatch.setenv` so no user config or hook applies) and changes into it. The clone holds: `.github/branch-roles.conf` with the three roles (`dev-branch`, `stg-branch`, `rel-branch`), `pyproject.toml` and `src/superclaude/__init__.py` at `6.1.0`, a `CHANGELOG.md` with `[Unreleased]` holding `### New` and the same entry line twice above an older `## [6.1.0] - 2026-11-01` section, a `SOURCE_TAGS = ("v6.0.0",)` file at `src/superclaude/cli/install_retired_data.py`, a committed `docs/old.md`, and a copy of `scripts/gen_retired_install_data.py` (the generator finds the repository from its own location and the writer calls it by its relative path; `release_prep` and the writer run in the test process, so they need no copy). Tags `v6.0.0` and `v6.1.0` sit on the first commit, a second commit adds the `[Unreleased]` entries, and `dev-branch`, `stg-branch`, `rel-branch` and the tags are pushed to `origin`; the work branch is `prep`. The fixture monkeypatches `rp._origin` to return `"o/r"` (the checker accepts only a GitHub origin) and loads the writer with `importlib.util.spec_from_file_location` as conftest already does for `release_prep`. It returns a small object with `run(*argv)` (calls the writer's `main`) and the paths.

In `tests/release_prep/test_check.py` add two tests that use it:

- `test_writer_twice_passes_prep_check`: run `edit 6.2.0`, write `docs/releases/v6.2.0.md` as the notes (the only hand edit), run `commit 6.2.0 --base origin/dev-branch`, assert `rp.main(["check", "6.2.0", "--base", "origin/dev-branch"]) == 0` (all nine legs pass), record `git rev-parse HEAD`, `git status --porcelain` and the bytes of the five paths, run `edit` and `commit` a second time, and assert all three records are unchanged. In the same test assert that `CHANGELOG.md` holds the line `Read the [6.2.0 release notes](docs/releases/v6.2.0.md).` once and the repeated entry line twice, because the check's `entries_kept` leg does not count the notes link.
- `test_writer_prep_commit_stays_in_scope`: stage a file under `.dev/tasks/` before `commit`, then assert `git show --name-only --format= HEAD` lists only prep paths and `git diff --cached --name-only` still lists the task file.

Acceptance criteria:
- T3.AC1: Both tests pass with the writer and fail without it (no `edit` means no `6.2.0` and the check fails).
- T3.AC2: The tests contact no network and no GitHub; they run the real `release_prep.py check`, not a fake world.
- T3.AC3: No new test file, no test per version file, per changelog line or per error, and the fixture is the only addition to `conftest.py`.
- T3.AC4: `uv run pytest tests/release_prep/ -v` passes.
Global constraints: ## Constraints

- Build small (Clay's order, issue 1474): do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`. The shape and size models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Reuse first, delete first, smallest script, one small test per behaviour, script behaviour only, no test that pins skill or command wording, no test per error code, no matrix.
- Module list: one new file, `scripts/release_prep_write.py`. Test list: three new tests (the fixture goes into the existing `tests/release_prep/conftest.py`). Nothing else is new. No state file, no option nobody asked for, no new rules file.
- `scripts/release_prep.py` and `scripts/gen_retired_install_data.py` stay unchanged. The writer imports the first by name and runs the second as it is.
- Allowed files: the writer, `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md`, existing files under `tests/release_prep/`, only the prose pins of the removed text in `tests/skills/test_release_prep_protocol.py`, `tests/skills/test_release_prep_recovery.py`, `tests/skills/test_release_prep_runs_post_release.py`, `tests/skills/test_worker_contract.py` and `tests/docs/test_release_procedure.py`, and one `CHANGELOG.md` entry under `[Unreleased]`. Stop and ask before leaving this list. `docs/developer-guide/release-procedure.md` and `docs/developer-guide/release-pipeline.md` are not in it and stay as they are.
- Plain English in every changed text; no em or en dashes. The `CHANGELOG.md` heading starts with one of the five labels.
- Edit skill files under `src/superclaude/`, then run `make sync-dev`; never stage `.claude/` files.
- The pull request states the lines added and removed (code and tests apart) and names what was reused: `_section`, `_tags`, `_docs_commit`, `_notes_path`, `PREP_PATHS`, `DOCS_TITLE_PREFIX` and `main` of `scripts/release_prep.py`, and `scripts/gen_retired_install_data.py`.
Start sha: 33431d63a69b87601dec42346077cf7ede1a429d
Diff against the start snapshot: diff --git a/tests/release_prep/conftest.py b/tests/release_prep/conftest.py
index 3de43e9b3..1ab33d32a 100644
--- a/tests/release_prep/conftest.py
+++ b/tests/release_prep/conftest.py
@@ -7,8 +7,12 @@ is written outside pytest's temporary folder.
 
 import importlib.util
 import json
+import os
+import shutil
+import subprocess
 import sys
 from pathlib import Path
+from types import SimpleNamespace
 
 import pytest
 
@@ -20,6 +24,13 @@ rp = importlib.util.module_from_spec(_spec)
 sys.modules["release_prep"] = rp
 _spec.loader.exec_module(rp)
 
+# The writer imports release_prep by name, so it is loaded after the line above.
+_spec = importlib.util.spec_from_file_location(
+    "release_prep_write", ROOT / "scripts" / "release_prep_write.py"
+)
+writer = importlib.util.module_from_spec(_spec)
+_spec.loader.exec_module(writer)
+
 DEV, STG, REL = "dev-branch", "stg-branch", "rel-branch"
 SHA = "a" * 40
 
@@ -160,6 +171,73 @@ def world(monkeypatch):
     return w
 
 
+@pytest.fixture
+def writer_repo(tmp_path, monkeypatch):
+    """A small real repository with a bare origin, release tags and the generator, for the
+    writer tests. The checker's GitHub-origin test is the only fake. Nothing leaves tmp_path."""
+    for key, value in {
+        "GIT_CONFIG_GLOBAL": os.devnull,
+        "GIT_CONFIG_NOSYSTEM": "1",
+        "GIT_AUTHOR_NAME": "t",
+        "GIT_AUTHOR_EMAIL": "t@t",
+        "GIT_COMMITTER_NAME": "t",
+        "GIT_COMMITTER_EMAIL": "t@t",
+    }.items():
+        monkeypatch.setenv(key, value)
+    origin, repo = tmp_path / "origin.git", tmp_path / "repo"
+    subprocess.run(["git", "init", "-q", "--bare", "-b", DEV, str(origin)], check=True)
+    subprocess.run(["git", "init", "-q", "-b", DEV, str(repo)], check=True)
+
+    def git(*args):
+        done = subprocess.run(
+            ["git", *args], cwd=repo, check=True, capture_output=True, text=True
+        )
+        return done.stdout
+
+    def put(path, text):
+        (repo / path).parent.mkdir(parents=True, exist_ok=True)
+        (repo / path).write_text(text, encoding="utf-8")
+
+    git("remote", "add", "origin", str(origin))
+    put(
+        ".github/branch-roles.conf",
+        f"[roles]\n\tdevelopment = {DEV}\n\tstaging = {STG}\n\trelease = {REL}\n",
+    )
+    put("pyproject.toml", '[project]\nname = "x"\nversion = "6.1.0"\n')
+    put("src/superclaude/__init__.py", '__version__ = "6.1.0"\n')
+    put(
+        "CHANGELOG.md",
+        "# Changelog\n\n## [Unreleased]\n\n## [6.1.0] - 2026-11-01\n- old\n",
+    )
+    put("src/superclaude/cli/install_retired_data.py", 'SOURCE_TAGS = ("v6.0.0",)\n')
+    put("docs/old.md", "old\n")
+    (repo / "scripts").mkdir()
+    shutil.copy(ROOT / "scripts" / "gen_retired_install_data.py", repo / "scripts")
+    git("add", ".")
+    git("commit", "-qm", "release 6.1.0")
+    git("tag", "v6.0.0")
+    git("tag", "v6.1.0")
+    git("branch", REL)
+    git("branch", STG)
+    put(
+        "CHANGELOG.md",
+        "# Changelog\n\n## [Unreleased]\n\n### New\n- an entry\n- an entry\n\n"
+        "## [6.1.0] - 2026-11-01\n- old\n",
+    )
+    git("commit", "-qam", "an entry")
+    git("push", "-q", "origin", DEV, REL, STG, "--tags")
+    git("switch", "-qc", "prep")
+    monkeypatch.chdir(repo)
+    monkeypatch.setattr(rp, "_origin", lambda: "o/r")
+    return SimpleNamespace(
+        repo=repo,
+        git=git,
+        put=put,
+        base=f"origin/{DEV}",
+        run=lambda *argv: writer.main(list(argv)),
+    )
+
+
 @pytest.fixture
 def call(world, capsys):
     """Run main(argv); return (exit code, last output line, all output)."""
diff --git a/tests/release_prep/test_check.py b/tests/release_prep/test_check.py
index e4c8c2e31..fd2537e6c 100644
--- a/tests/release_prep/test_check.py
+++ b/tests/release_prep/test_check.py
@@ -722,3 +722,50 @@ def test_each_lowercase_placeholder_line_of_the_real_template_fails_the_notes_le
     for line in lines:
         prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
         assert _legs_in(call("check", "6.2.0")[2])["notes"] == "fail", line
+
+
+# the writer (scripts/release_prep_write.py) on a real repository: see conftest `writer_repo`
+
+
+def _writer_prep(w):
+    """The whole prep: the writer's edit, the notes (the one hand edit), the prep commit."""
+    assert w.run("edit", "6.2.0") == 0
+    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
+    assert w.run("commit", "6.2.0", "--base", w.base) == 0
+
+
+def _writer_state(w):
+    return (
+        w.git("rev-parse", "HEAD"),
+        w.git("status", "--porcelain"),
+        [
+            (w.repo / path).read_bytes()
+            for path in (*rp.PREP_PATHS, rp._notes_path("6.2.0"))
+        ],
+    )
+
+
+def test_writer_twice_passes_prep_check(writer_repo):
+    w = writer_repo
+    _writer_prep(w)
+    assert rp.main(["check", "6.2.0", "--base", w.base]) == 0  # all nine legs
+    changelog = (w.repo / "CHANGELOG.md").read_text(encoding="utf-8")
+    assert (
+        changelog.count("Read the [6.2.0 release notes](docs/releases/v6.2.0.md).") == 1
+    )
+    assert changelog.count("- an entry") == 2
+    done = _writer_state(w)
+    _writer_prep(w)  # a rerun after a stop changes nothing that is done
+    assert _writer_state(w) == done
+
+
+def test_writer_prep_commit_stays_in_scope(writer_repo):
+    w = writer_repo
+    assert w.run("edit", "6.2.0") == 0
+    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
+    w.put(".dev/tasks/x/x.md", "task\n")
+    w.git("add", ".dev/tasks")
+    assert w.run("commit", "6.2.0", "--base", w.base) == 0
+    committed = set(w.git("show", "--name-only", "--format=", "HEAD").split())
+    assert committed == {*rp.PREP_PATHS, "docs/releases/v6.2.0.md"}
+    assert w.git("diff", "--cached", "--name-only").split() == [".dev/tasks/x/x.md"]


Codegraph context: index_state: fresh; checked_at: 2026-12-19T00:55:34Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1474; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1474
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the helper _writer_state is used only by test_writer_twice_passes_prep_check; the whole directory runs green

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/release_prep/test_check.py b/tests/release_prep/test_check.py
index ef3e378d9..fd2537e6c 100644
--- a/tests/release_prep/test_check.py
+++ b/tests/release_prep/test_check.py
@@ -738,7 +738,10 @@ def _writer_state(w):
     return (
         w.git("rev-parse", "HEAD"),
         w.git("status", "--porcelain"),
-        [(w.repo / path).read_bytes() for path in rp.PREP_PATHS],
+        [
+            (w.repo / path).read_bytes()
+            for path in (*rp.PREP_PATHS, rp._notes_path("6.2.0"))
+        ],
     )
 
 

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/release_prep/test_check.py:741 anchor="the bytes of the five paths" chk=n,n,n,y family=twice-run-record fix=record the bytes of [*rp.PREP_PATHS, rp._notes_path("6.2.0")] in _writer_state instead of rp.PREP_PATHS alone covers="record `git rev-parse HEAD`, `git status --porcelain` and the bytes of the five paths" first=A1 origin=new: _writer_state reads only the four rp.PREP_PATHS files. The brief's "five paths" are those four plus docs/releases/v6.2.0.md, which the writer's _prep_paths returns (scripts/release_prep_write.py:130-131). The notes file's bytes are never recorded. A change to it on the second run would show in git status --porcelain, which is compared, so the effect is small.

Saved-probe re-check hit locations (may be empty): 364:    prep(world, **{"docs/releases/v6.2.0.md": notes})
663:    prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
666:    assert f"docs/releases/v6.2.0.md:2: {line.strip()}" in out
683:    prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
701:    prep(world, **{"docs/releases/v6.2.0.md": path.read_text(encoding="utf-8")})
707:    prep(world, **{"docs/releases/v6.2.0.md": TEMPLATE.read_text(encoding="utf-8")})
723:        prep(world, **{"docs/releases/v6.2.0.md": f"# 6.2.0\n{line}\n"})
733:    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
743:            for path in (*rp.PREP_PATHS, rp._notes_path("6.2.0"))
754:        changelog.count("Read the [6.2.0 release notes](docs/releases/v6.2.0.md).") == 1
765:    w.put("docs/releases/v6.2.0.md", "Notes for 6.2.0\n")
770:    assert committed == {*rp.PREP_PATHS, "docs/releases/v6.2.0.md"}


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
