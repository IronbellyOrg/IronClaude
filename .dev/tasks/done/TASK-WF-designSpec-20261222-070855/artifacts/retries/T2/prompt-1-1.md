2d1f3aa1abb82d7238205ff4d149cfa32da4817f
Review one task for spec compliance.

Task brief: ## Task 2: Write and run the git-only probes in a new test module

Depends on: Task 1

Create `tests/hooks/test_launch_level_pre_push_probes.py`. Each probe builds temporary repositories with Python `subprocess` using the same isolation as `Repo.env` in `tests/hooks/test_launch_level_pre_push.py` (lines 108-121: no inherited `GIT_*` variables, `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` set to `/dev/null`, fixed author and committer names, `HOME` in the temporary directory). Each probe asserts the behaviour the design relies on and names, in its assertion message, the fallback from the source's probe table. Probes of this task, by the source's numbers: probe 1 (`/usr/bin/git` exists; `env -i /usr/bin/git -C <top>` finds the repository from the top of a linked worktree), probe 3 (`check-ignore --no-index --stdin -z` reports `secrets/token.txt` and `logs/a.txt` with nothing on disk, given the repository's directory-only patterns), probe 5 (`log -c --no-renames --diff-filter=A --format= --name-only -z` reports a path added only by an evil merge and not a path carried from the second parent), probe 6 (the exact bytes between commits of `log -z --format=`, and how `check-ignore` treats an empty path), probe 7 (`check-ignore` exit codes 0, 1, 128 and the exit on empty stdin), probe 8 (`diff --raw -z --no-renames` status letters and `diff -U0` lines for a removed line, an added `!` line, a deleted rule file and a binary rule file), probe 9 (`ls-files -z -o --exclude-standard -- ':(glob)**/.gitignore'` omits an untracked `.codegraph/.gitignore` inside a directory excluded from the root and lists an untracked `sub/.gitignore` in a normal folder), probe 12 (`:(glob)` pathspecs work under `--literal-pathspecs`), probe 17 (`ls-tree -r -z <oid> -- <paths>` lists exactly the named blob and no directory or prefix entry) and probe 18 (`cat-file --batch-check` prints `<oid> missing` for an absent object and exits 0).

Acceptance criteria:
- T2.AC1: `uv run pytest tests/hooks/test_launch_level_pre_push_probes.py -v` runs one test per probe listed above and each test either passes or fails with the fallback named in its message; no test is skipped silently.
- T2.AC2: The probe for `.codegraph/.gitignore` builds a directory excluded by a root pattern (as the repository's `.gitignore` line 280 excludes `.codegraph/`) and holds an inner `.gitignore` with `*` and `!.gitignore`, so it reproduces the real case.
- T2.AC3: No source file other than the new test module is edited.
Global constraints: ## Constraints

- Scope: the only behaviour change is one new stage, `l2_paths`, in `src/superclaude/hooks/scripts/launch-level-pre-push.sh` and its byte-equal plugin mirror `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`. The first-layer guard `src/superclaude/hooks/scripts/launch-level-guard.sh` (version 6) is not edited; its xargs and parallel refusal (lines 324-327) and its tests (`tests/hooks/test_launch_level_guard.py` lines 2403-2411) stay as they are. No pre-commit hook, no change to the claim's install logic in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` except the version constant, no unknown-actor policy change, no content scanning, no network call from the hook, no file written by the hook.
- Owner choices: the five open owner decisions of the source (new-ref route, unknown actors, stale-hook replacement, a `.gitignore` negation for issue logs, residual sentences) are built at their recommended defaults, which keep today's behaviour. Nothing in this plan waits on an owner answer; a non-default choice is a separate change.
- Source of truth: edit `src/superclaude/` and `plugins/superclaude/` only. `.claude/` holds gitignored copies made by `make sync-dev`; nothing under `.claude/` is ever staged.
- Python and tests: all Python runs through `uv run` (`uv run pytest <path> -v`); never `python -m`, bare `pip` or `python script.py`.
- The agent's own shell runs under the launch guard, which refuses forced adds and other git forms. Every git operation of a test (preparing leak shapes with `git add -f`, plumbing commits, probes) runs inside pytest through Python `subprocess`, the way the `Repo` fixture in `tests/hooks/test_launch_level_pre_push.py` already does; the plan never asks the agent to run a forced add in its own shell.
- Test environment and evidence: a red gate is fixed by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as mode 755). Run one full test run alone, in the background, and wait on the process itself or bound the wait. Keep only the summary and failure lines of full test runs as evidence in `./artifacts/` (never a whole verbose log). A failure that remains is shown to fail identically on a clean copy of `origin/integration` and is named.
- Git: feature branch only, never `master` or `main`; `.dev/tasks/` is staged by the executor; no commit or push happens inside these tasks.
- Every behavioural test is written before the hook change and must fail against the version 4 hook; a probe that contradicts the source's design records the fallback named in the source's probe table and the later tasks follow it.
- Version constants move with the hook: Task 10 changes `L2_VERSION_LINE` in `orca_worktree.py` and in the `tests/cli` install-hooks test file together with the hook's own version line, so the `Repo` fixture can still install the hook. From Task 10 until Task 14 re-pins the sha256, exactly two digest-pin tests are expected to fail because the hook bytes change with every edit: `test_t23_hook_sha256_pinned_with_version_line` in `tests/hooks/test_launch_level_pre_push.py` and the sha256 pin test of the `tests/cli` install-hooks test file. Every pytest acceptance of Tasks 10 to 12 that runs `tests/hooks/test_launch_level_pre_push.py` adds `-k "not test_t23_hook_sha256_pinned_with_version_line"`; the pin tests of the `tests/cli` folder are run only in Tasks 13 and 14, selected with `-k "launch_level_pre_push_script"`, and show the sha256 pin failing until Task 14.
- Shell commands and the launch guard: the agent's shell refuses any command whose text contains the name of the install-hooks test file (the guard reads it as tampering with hooks). No shell command in any task names that file: run the `tests/cli` folder (`uv run pytest tests/cli -q`) or select with `-k`, and read or edit the file only with the file tools. If a file tool is also refused for it, stop that task, report blocked with the guard's text and do not work around it.
Start sha: 2d1f3aa1abb82d7238205ff4d149cfa32da4817f
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_pre_push_probes.py b/tests/hooks/test_launch_level_pre_push_probes.py
new file mode 100644
index 000000000..72e4f87b4
--- /dev/null
+++ b/tests/hooks/test_launch_level_pre_push_probes.py
@@ -0,0 +1,511 @@
+"""Git-only probes for the committed-path stage of the L2 pre-push hook (issue 1169).
+
+Each test proves one behaviour of the installed git that the design in the
+issue 1169 source (section 9, probe table) relies on, before the hook relies on
+it. The numbers and names follow that table. A failing assertion names the
+fallback from the "If it fails" column, so a failure says what the later tasks
+change. Nothing here needs the hook itself.
+
+Every repository is built with real git under a temporary HOME, with the same
+isolation as ``Repo.env`` in ``test_launch_level_pre_push.py``: no inherited
+``GIT_*`` variable, ``GIT_CONFIG_GLOBAL`` and ``GIT_CONFIG_SYSTEM`` at
+``/dev/null``, fixed author and committer names.
+"""
+
+import os
+import subprocess
+from pathlib import Path
+
+import pytest
+
+GIT = "/usr/bin/git"
+ZERO40 = "0" * 40
+GLOB_RULES = ":(glob)**/.gitignore"  # the rule-file pathspec of the design
+
+
+def finding(text):
+    """Print what a probe observed (visible with ``pytest -s``)."""
+    print(f"PROBE-FINDING {text}")
+
+
+class Sandbox:
+    """A temporary HOME plus an isolated git environment."""
+
+    def __init__(self, tmp):
+        self.tmp = tmp
+        self.home = tmp / "home"
+        self.home.mkdir()
+        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
+        self.env.update(
+            HOME=str(self.home),
+            GIT_CONFIG_GLOBAL="/dev/null",
+            GIT_CONFIG_SYSTEM="/dev/null",
+            GIT_CONFIG_NOSYSTEM="1",
+            GIT_TERMINAL_PROMPT="0",
+            GIT_AUTHOR_NAME="L2 probe",
+            GIT_AUTHOR_EMAIL="probe@example.invalid",
+            GIT_COMMITTER_NAME="L2 probe",
+            GIT_COMMITTER_EMAIL="probe@example.invalid",
+        )
+
+    def run(self, *args, cwd=None, input=None, env=None):
+        return subprocess.run(
+            [str(a) for a in args],
+            cwd=cwd,
+            env=self.env if env is None else env,
+            input=input,
+            capture_output=True,
+            timeout=30,
+        )
+
+    def git(self, repo, *args, input=None, check=True, env=None):
+        result = self.run(GIT, "-C", repo, *args, input=input, env=env)
+        if check:
+            assert result.returncode == 0, (
+                f"git {args} failed rc={result.returncode}: {result.stderr!r}"
+            )
+        return result
+
+    def out(self, repo, *args, **kw):
+        return self.git(repo, *args, **kw).stdout.decode().strip()
+
+    def init(self, name="repo"):
+        repo = self.tmp / name
+        repo.mkdir()
+        self.git(repo, "init", "-q", "--initial-branch=main")
+        return repo
+
+    def write(self, repo, rel, data):
+        path = Path(repo) / rel
+        path.parent.mkdir(parents=True, exist_ok=True)
+        path.write_bytes(data if isinstance(data, bytes) else data.encode())
+
+    def commit(self, repo, message, *paths):
+        self.git(repo, "add", "-f", "--", *(paths or ["."]))
+        self.git(repo, "commit", "-q", "-m", message)
+        return self.out(repo, "rev-parse", "HEAD")
+
+
+@pytest.fixture
+def sb(tmp_path):
+    return Sandbox(tmp_path)
+
+
+def records(raw):
+    """Split a NUL-terminated byte list into its records (no trailing empty)."""
+    if not raw:
+        return []
+    assert raw.endswith(b"\0"), f"list is not NUL-terminated: {raw!r}"
+    return raw[:-1].split(b"\0")
+
+
+def test_probe_01_probe_git_path_and_discovery(sb):
+    fallback = (
+        "fallback: derive the git directory without git (read $L2_WT/.git; a "
+        "directory is the git directory, a file 'gitdir: <path>' names it) and "
+        "pass --git-dir and --work-tree instead of -C (source sections 4 and 9)"
+    )
+    assert os.access(GIT, os.X_OK), f"/usr/bin/git is not executable; {fallback}"
+    main = sb.init("main")
+    sb.write(main, "a.txt", "a\n")
+    sb.commit(main, "a")
+    linked = sb.tmp / "linked"
+    sb.git(main, "worktree", "add", "-q", "-b", "wt", linked)
+    assert (linked / ".git").is_file(), "linked worktree must have a .git file"
+    # Same shape as the hook runner: cleared environment, git called by -C.
+    result = sb.run(
+        "/usr/bin/env",
+        "-i",
+        f"HOME={sb.home}",
+        "PATH=/usr/bin:/bin",
+        "LC_ALL=C",
+        "GIT_CONFIG_NOSYSTEM=1",
+        GIT,
+        "-C",
+        linked,
+        "rev-parse",
+        "--show-toplevel",
+        env={},
+    )
+    finding(f"probe1 rc={result.returncode} out={result.stdout!r}")
+    assert result.returncode == 0, (
+        f"env -i git -C <linked worktree top> failed rc={result.returncode} "
+        f"{result.stderr!r}; {fallback}"
+    )
+    assert Path(result.stdout.decode().strip()).resolve() == linked.resolve(), (
+        f"discovery returned {result.stdout!r}, not the linked worktree; {fallback}"
+    )
+    common = sb.run(
+        "/usr/bin/env", "-i", f"HOME={sb.home}", "PATH=/usr/bin:/bin", GIT,
+        "-C", linked, "rev-parse", "--git-common-dir", env={},
+    )  # fmt: skip
+    assert common.returncode == 0, f"--git-common-dir failed; {fallback}"
+
+
+def test_probe_03_probe_parent_dir_patterns(sb):
+    fallback = (
+        "fallback: feed each candidate's leading directories with a trailing "
+        "'/' to check-ignore, inside the same 1 MiB cap (source section 5.P6)"
+    )
+    repo = sb.init()
+    sb.write(repo, ".gitignore", "secrets/\nlogs/\n")
+    # Nothing else is on disk: neither secrets/ nor logs/ exist.
+    result = sb.git(
+        repo,
+        "check-ignore",
+        "--no-index",
+        "--stdin",
+        "-z",
+        input=b"secrets/token.txt\0logs/a.txt\0src/ok.txt\0",
+        check=False,
+    )
+    finding(f"probe3 rc={result.returncode} out={result.stdout!r}")
+    assert result.returncode == 0, (
+        f"check-ignore exit {result.returncode}, wanted 0 (some path ignored); "
+        f"{result.stderr!r}; {fallback}"
+    )
+    assert records(result.stdout) == [b"secrets/token.txt", b"logs/a.txt"], (
+        f"directory-only patterns missed a path below them: {result.stdout!r}; "
+        f"{fallback}"
+    )
+
+
+def test_probe_05_probe_combined_diff_filter_a(sb):
+    fallback = (
+        "fallback: use --diff-merges=combined; if that fails too, --no-merges "
+        "plus 'diff-tree --root -c --diff-filter=A' per merge commit, inside "
+        "the budget (source section 9, probe 5)"
+    )
+    repo = sb.init()
+    sb.write(repo, "base.txt", "base\n")
+    base = sb.commit(repo, "base")
+    sb.git(repo, "checkout", "-q", "-b", "side")
+    sb.write(repo, "carried.txt", "from parent 2\n")
+    side = sb.commit(repo, "side adds carried.txt")
+    sb.git(repo, "checkout", "-q", "main")
+    sb.write(repo, "main2.txt", "from parent 1\n")
+    main2 = sb.commit(repo, "main adds main2.txt")
+    sb.git(repo, "merge", "-q", "--no-ff", "--no-commit", "side")
+    sb.write(repo, "evil.txt", "only the merge adds this\n")  # the evil merge
+    sb.git(repo, "add", "-f", "evil.txt")
+    sb.git(repo, "commit", "-q", "-m", "evil merge")
+    merge = sb.out(repo, "rev-parse", "HEAD")
+    log = (
+        "log", "-c", "--no-renames", "--diff-filter=A", "--format=",
+        "--name-only", "-z",
+    )  # fmt: skip
+    # Push whose remote already holds both parents: only the merge is new.
+    result = sb.git(repo, *log, merge, f"^{main2}", f"^{side}", check=False)
+    finding(f"probe5 merge-only rc={result.returncode} out={result.stdout!r}")
+    assert result.returncode == 0, f"log failed: {result.stderr!r}; {fallback}"
+    got = [r for r in records(result.stdout) if r]
+    assert got == [b"evil.txt"], (
+        f"combined add filter gave {got!r}; wanted exactly [evil.txt] (not "
+        f"carried.txt from parent 2, not main2.txt from parent 1); {fallback}"
+    )
+    # Whole range against the base: all three adds appear once each.
+    full = sb.git(repo, *log, merge, f"^{base}", check=False)
+    names = sorted(r for r in records(full.stdout) if r)
+    assert names == [b"carried.txt", b"evil.txt", b"main2.txt"], (
+        f"range against the base listed {names!r}; {fallback}"
+    )
+
+
+def test_probe_06_probe_log_z_empty_records(sb):
+    fallback = (
+        "fallback: drop empty records before calling check-ignore (already "
+        "designed, source section 5.P5)"
+    )
+    repo = sb.init()
+    sb.write(repo, "a.txt", "a\n")
+    sb.write(repo, "b.txt", "b\n")
+    sb.commit(repo, "c1 adds a and b")
+    sb.write(repo, "c.txt", "c\n")
+    sb.commit(repo, "c2 adds c")
+    sb.write(repo, "a.txt", "a changed\n")
+    sb.commit(repo, "c3 adds nothing")
+    sb.write(repo, "d.txt", "d\n")
+    sb.commit(repo, "c4 adds d")
+    head = sb.out(repo, "rev-parse", "HEAD")
+    result = sb.git(
+        repo, "log", "-c", "--no-renames", "--diff-filter=A", "--format=",
+        "--name-only", "-z", head, check=False,
+    )  # fmt: skip
+    raw = result.stdout
+    finding(f"probe6 raw log -z --format= bytes: {raw!r}")
+    assert result.returncode == 0, f"log failed: {result.stderr!r}"
+    # Observed on git 2.47.3: the path groups of consecutive commits follow each
+    # other with no empty record between them (c3, which adds nothing, leaves
+    # no trace either). The design expected possible empty records and drops
+    # them anyway, so the stage is correct either way; this pins the real bytes.
+    assert raw == b"d.txt\0c.txt\0a.txt\0b.txt\0", (
+        f"log -z --format= bytes are {raw!r}; expected (observed) one NUL after "
+        f"each path and no empty record between commits; {fallback}"
+    )
+    assert b"\0\0" not in raw, f"empty record found in {raw!r}; {fallback}"
+    # What check-ignore does with an empty path inside a -z list.
+    sb.write(repo, ".gitignore", "*.log\n")
+    empty = sb.git(
+        repo, "check-ignore", "--no-index", "--stdin", "-z",
+        input=b"a.log\0\0b.log\0", check=False,
+    )  # fmt: skip
+    finding(
+        f"probe6 check-ignore with empty record rc={empty.returncode} "
+        f"out={empty.stdout!r} err={empty.stderr!r}"
+    )
+    assert empty.returncode == 128, (
+        f"check-ignore with an empty path exited {empty.returncode} out="
+        f"{empty.stdout!r}, wanted 128 (fatal); {fallback}"
+    )
+
+
+def test_probe_07_probe_check_ignore_exit_codes(sb):
+    fallback = (
+        "fallback: rewrite the verdict table of source section 5.P6 to the "
+        "real statuses and call check-ignore only with a non-empty list "
+        "(already designed)"
+    )
+    repo = sb.init()
+    sb.write(repo, ".gitignore", "*.log\n")
+    ci = ("check-ignore", "--no-index", "--stdin", "-z")
+    hit = sb.git(repo, *ci, input=b"a.log\0", check=False)
+    miss = sb.git(repo, *ci, input=b"a.txt\0", check=False)
+    outside = sb.git(repo, *ci, input=b"/etc/passwd\0", check=False)
+    empty = sb.git(repo, *ci, input=b"", check=False)
+    finding(
+        f"probe7 hit={hit.returncode} miss={miss.returncode} "
+        f"outside={outside.returncode} empty-stdin={empty.returncode} "
+        f"empty-out={empty.stdout!r} empty-err={empty.stderr!r}"
+    )
+    assert hit.returncode == 0 and records(hit.stdout) == [b"a.log"], (
+        f"ignored path: rc={hit.returncode} out={hit.stdout!r}; {fallback}"
+    )
+    assert miss.returncode == 1 and miss.stdout == b"", (
+        f"no ignored path: rc={miss.returncode} out={miss.stdout!r}; {fallback}"
+    )
+    assert outside.returncode == 128, (
+        f"path outside the repository: rc={outside.returncode}; {fallback}"
+    )
+    assert empty.returncode == 1 and empty.stdout == b"", (
+        f"empty stdin: rc={empty.returncode} out={empty.stdout!r}; {fallback}"
+    )
+
+
+def _rule_commit(sb, label, change):
+    """Return (base, tip) of a commit that applies ``change(repo)`` to a base."""
+    repo = sb.init(f"r8-{label}")
+    sb.write(repo, ".gitignore", "a\nb\n")
+    sb.write(repo, "sub/.gitignore", "x\n")
+    sb.write(repo, "bin/.gitignore", b"p\x00q\n")
+    sb.write(repo, "other.txt", "o\n")
+    base = sb.commit(repo, "base")
+    change(repo)
+    sb.git(repo, "add", "-A", "-f")
+    sb.git(repo, "commit", "-q", "-m", label)
+    return repo, base, sb.out(repo, "rev-parse", "HEAD")
+
+
+def test_probe_08_probe_diff_u0_shape(sb):
+    fallback = (
+        "fallback: refuse any rule-file change on update records too, as the "
+        "new-ref rule does (source section 9, probe 8)"
+    )
+    cases = {
+        "removed": lambda r: sb.write(r, ".gitignore", "a\n"),
+        "negation": lambda r: sb.write(r, ".gitignore", "a\nb\n!keep.env\n"),
+        "added": lambda r: sb.write(r, ".gitignore", "a\nb\nc\n"),
+        "deleted": lambda r: (r / "sub/.gitignore").unlink(),
+        "binary": lambda r: sb.write(r, "bin/.gitignore", b"p\x00q\x00r\n"),
+        "created": lambda r: sb.write(r, "new/.gitignore", "n\n"),
+    }
+    seen = {}
+    for label, change in cases.items():
+        repo, base, tip = _rule_commit(sb, label, change)
+        raw = sb.git(
+            repo, "diff", "--raw", "-z", "--no-renames", base, tip, "--", GLOB_RULES
+        ).stdout
+        parts = raw.split(b"\0")[:-1]
+        # raw -z: ":<meta> <letter>" NUL path NUL, repeated
+        letters = [parts[i].split()[-1].decode() for i in range(0, len(parts), 2)]
+        paths = [parts[i].decode() for i in range(1, len(parts), 2)]
+        text = sb.git(
+            repo, "diff", "-U0", "--no-renames", base, tip, "--", GLOB_RULES
+        ).stdout.decode()
+        lines = text.splitlines()
+        hunk = [x for x in lines if x[:1] in "+-" and not x.startswith(("+++", "---"))]
+        seen[label] = (letters, paths, hunk, text)
+        finding(f"probe8 {label}: letters={letters} paths={paths} hunk={hunk}")
+    assert seen["removed"][0] == ["M"] and "-b" in seen["removed"][2], (
+        f"removed line: {seen['removed'][:3]}; {fallback}"
+    )
+    assert seen["negation"][0] == ["M"] and "+!keep.env" in seen["negation"][2], (
+        f"added '!' line: {seen['negation'][:3]}; {fallback}"
+    )
+    assert seen["added"][0] == ["M"] and seen["added"][2] == ["+c"], (
+        f"plain added line must show only '+c' and no '-' line: "
+        f"{seen['added'][:3]}; {fallback}"
+    )
+    assert seen["deleted"][0] == ["D"] and seen["deleted"][1] == ["sub/.gitignore"], (
+        f"deleted rule file: {seen['deleted'][:3]}; {fallback}"
+    )
+    assert seen["created"][0] == ["A"] and seen["created"][1] == ["new/.gitignore"], (
+        f"created rule file: {seen['created'][:3]}; {fallback}"
+    )
+    assert seen["binary"][0] == ["M"] and "Binary files" in seen["binary"][3], (
+        f"binary rule file must show a 'Binary files ... differ' line: "
+        f"{seen['binary'][3]!r}; {fallback}"
+    )
+
+
+def test_probe_09_probe_untracked_rules_listing(sb):
+    fallback = (
+        "fallback: list with -o only and drop files whose directory "
+        "check-ignore --no-index reports ignored (directory path with a "
+        "trailing '/') (source section 9, probe 9)"
+    )
+    repo = sb.init()
+    # As the repository's own .gitignore line 280: the tool folder is excluded
+    # from the root, so git does not read the inner .gitignore.
+    sb.write(repo, ".gitignore", ".codegraph/\n")
+    sb.commit(repo, "root rules", ".gitignore")
+    sb.write(repo, ".codegraph/.gitignore", "*\n!.gitignore\n")
+    sb.write(repo, ".codegraph/index.db", "db\n")
+    sb.write(repo, "sub/.gitignore", "scratch\n")
+    listing = ("ls-files", "-z", "-o", "--exclude-standard", "--", GLOB_RULES)
+    result = sb.git(repo, *listing, check=False)
+    finding(f"probe9 rc={result.returncode} out={result.stdout!r}")
+    assert result.returncode == 0, f"ls-files failed: {result.stderr!r}; {fallback}"
+    assert records(result.stdout) == [b"sub/.gitignore"], (
+        f"expected only sub/.gitignore, got {result.stdout!r}; {fallback}"
+    )
+    # Control: without --exclude-standard the tool folder's file is listed, so
+    # the omission above is the root exclude at work.
+    raw = sb.git(repo, "ls-files", "-z", "-o", "--", GLOB_RULES).stdout
+    assert b".codegraph/.gitignore" in records(raw), (
+        f"control without --exclude-standard lacks the tool file: {raw!r}"
+    )
+
+
+def test_probe_12_probe_glob_magic_with_literal_pathspecs(sb):
+    fallback = (
+        "fallback: rule-file calls (ls-tree, diff, log, ls-files with "
+        "':(glob)**/.gitignore') run without --literal-pathspecs (source "
+        "sections 4 and 9)"
+    )
+    repo = sb.init()
+    sb.write(repo, "base.txt", "x\n")
+    first = sb.commit(repo, "base")
+    sb.write(repo, ".gitignore", "a\n")
+    sb.write(repo, "sub/deep/.gitignore", "b\n")
+    sb.write(repo, "sub/other.txt", "o\n")
+    tip = sb.commit(repo, "rules")
+    sb.write(repo, "untracked/.gitignore", "u\n")
+    tracked = [b".gitignore", b"sub/deep/.gitignore"]
+    # Every command shape of the design that carries the rule-file pathspec:
+    # (label, git arguments, expected sorted records).
+    shapes = [
+        ("ls-tree (P2)", ["ls-tree", "-r", "-z", "--name-only", tip], tracked),
+        (
+            "diff (P3)",
+            ["diff", "--name-only", "-z", "--no-renames", first, tip],
+            tracked,
+        ),
+        (
+            "log --name-only (P3 new ref)",
+            ["log", "--name-only", "-z", "--no-renames", "--format=", "-c", tip],
+            tracked,
+        ),
+        (
+            "ls-files -o (P4)",
+            ["ls-files", "-z", "-o", "--exclude-standard"],
+            [b"untracked/.gitignore"],
+        ),
+    ]
+    table, failures = [], []
+    for label, args, want in shapes:
+        plain = sb.run(GIT, "-C", repo, *args, "--", GLOB_RULES)
+        lit = sb.run(GIT, "--literal-pathspecs", "-C", repo, *args, "--", GLOB_RULES)
+        got = (
+            sorted(r for r in records(lit.stdout) if r) if lit.returncode == 0 else None
+        )
+        table.append(
+            f"{label}: without flag rc={plain.returncode} out={plain.stdout!r} "
+            f"err={plain.stderr.decode().strip()!r}; with flag rc={lit.returncode} "
+            f"out={lit.stdout!r} err={lit.stderr.decode().strip()!r}"
+        )
+        if got != want:
+            failures.append(label)
+    finding("probe12 " + " | ".join(table))
+    assert not failures, (
+        f":(glob) under --literal-pathspecs did not list the rule files for "
+        f"{failures}; observed: {' | '.join(table)}; {fallback}"
+    )
+
+
+def test_probe_17_probe_ls_tree_exact_entry(sb):
+    fallback = (
+        "fallback: verify name and type in the hook (already designed) and "
+        "add a per-path ls-tree call (source section 9, probe 17)"
+    )
+    repo = sb.init()
+    sb.write(repo, "a.txt", "a\n")
+    sb.write(repo, "dir/b.txt", "b\n")
+    sb.write(repo, "dir/b.txt.bak", "bak\n")
+    sb.write(repo, "dir/sub/c.txt", "c\n")
+    tip = sb.commit(repo, "tree")
+    blob = sb.out(repo, "rev-parse", f"{tip}:dir/b.txt")
+    result = sb.run(
+        GIT, "--literal-pathspecs", "-C", repo,
+        "ls-tree", "-r", "-z", tip, "--", "dir/b.txt", "dir/missing.txt", "dir/sub",
+    )  # fmt: skip
+    finding(f"probe17 rc={result.returncode} out={result.stdout!r}")
+    assert result.returncode == 0, f"ls-tree failed: {result.stderr!r}; {fallback}"
+    entries = {}
+    for rec in records(result.stdout):
+        meta, name = rec.split(b"\t", 1)
+        mode, kind, oid = meta.decode().split()
+        entries[name.decode()] = (kind, oid)
+    # dir/sub is a directory pathspec: -r lists the blobs below it, never a
+    # 'tree' entry; the hook therefore also checks name equality.
+    assert entries.get("dir/b.txt") == ("blob", blob), (
+        f"named blob not listed exactly: {entries}; {fallback}"
+    )
+    assert all(kind == "blob" for kind, _ in entries.values()), (
+        f"a non-blob (directory) entry was listed: {entries}; {fallback}"
+    )
+    assert "dir/b.txt.bak" not in entries and "dir" not in entries, (
+        f"a prefix or sibling entry was listed: {entries}; {fallback}"
+    )
+    # Exact-name-only request returns exactly one record.
+    one = sb.run(
+        GIT, "--literal-pathspecs", "-C", repo,
+        "ls-tree", "-r", "-z", tip, "--", "dir/b.txt",
+    )  # fmt: skip
+    assert len(records(one.stdout)) == 1, (
+        f"one named blob must give one record: {one.stdout!r}; {fallback}"
+    )
+
+
+def test_probe_18_probe_cat_file_batch_check_missing(sb):
+    fallback = (
+        "fallback: map the real output and status of cat-file --batch-check "
+        "in l2_objects (source section 9, probe 18)"
+    )
+    repo = sb.init()
+    sb.write(repo, "a.txt", "a\n")
+    real = sb.commit(repo, "a")
+    absent = "a" * 40
+    result = sb.git(
+        repo, "cat-file", "--batch-check",
+        input=f"{real}\n{absent}\n".encode(), check=False,
+    )  # fmt: skip
+    finding(f"probe18 rc={result.returncode} out={result.stdout!r}")
+    assert result.returncode == 0, (
+        f"cat-file --batch-check exited {result.returncode} for an absent "
+        f"object, wanted 0; {fallback}"
+    )
+    lines = result.stdout.decode().splitlines()
+    assert lines[0].startswith(f"{real} commit "), f"real object: {lines}; {fallback}"
+    assert lines[1] == f"{absent} missing", (
+        f"absent object line is {lines[1:]!r}, wanted '{absent} missing'; {fallback}"
+    )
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
