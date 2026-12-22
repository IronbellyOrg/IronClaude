5f29ce932de0908eaced0b5c5a7355774e9fffb8
Review one task for spec compliance.

Task brief: ## Task 4: Record the probe results and the fallbacks that apply

Depends on: Task 2, Task 3

Run `uv run pytest tests/hooks/test_launch_level_pre_push_probes.py -v` and write `./artifacts/t4-probe-decisions.md`: one table row per probe (probe number, name, pass or fail, and for a failure the exact fallback from the source's probe table that every later task must follow, for example: feed each candidate's leading directories with a trailing slash when probe 3 fails; refuse when `info/grafts` exists when probe 11 shows grafts are not disabled; run rule-file listing calls without `--literal-pathspecs` when probe 12 fails; derive the git directory from `.git` without git when probe 1 fails). For a probe whose real behaviour differs from the expectation, change the probe test to assert the real behaviour and keep the old expectation in its message, so the module stays green and documents the finding.

Acceptance criteria:
- T4.AC1: `./artifacts/t4-probe-decisions.md` lists all probes of the source except probe 2, each with a result and, for every failure, the single fallback that applies; it holds the pytest summary line of the probe module and no verbose log.
- T4.AC2: `uv run pytest tests/hooks/test_launch_level_pre_push_probes.py -q` passes after the expectations that contradicted reality are corrected.
- T4.AC3: Tasks 10, 11 and 12 name this file as the place where fallbacks are read.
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
Start sha: 5f29ce932de0908eaced0b5c5a7355774e9fffb8
Diff against the start snapshot: diff --git a/tests/hooks/test_launch_level_pre_push_probes.py b/tests/hooks/test_launch_level_pre_push_probes.py
deleted file mode 100644
index 6895b8e18..000000000
--- a/tests/hooks/test_launch_level_pre_push_probes.py
+++ /dev/null
@@ -1,858 +0,0 @@
-"""Git-only probes for the committed-path stage of the L2 pre-push hook (issue 1169).
-
-Each test proves one behaviour of the installed git that the design in the
-issue 1169 source (section 9, probe table) relies on, before the hook relies on
-it. The numbers and names follow that table. A failing assertion names the
-fallback from the "If it fails" column, so a failure says what the later tasks
-change. Nothing here needs the hook itself.
-
-Every repository is built with real git under a temporary HOME, with the same
-isolation as ``Repo.env`` in ``test_launch_level_pre_push.py``: no inherited
-``GIT_*`` variable, ``GIT_CONFIG_GLOBAL`` and ``GIT_CONFIG_SYSTEM`` at
-``/dev/null``, fixed author and committer names.
-"""
-
-import os
-import subprocess
-from pathlib import Path
-
-import pytest
-
-GIT = "/usr/bin/git"
-ZERO40 = "0" * 40
-GLOB_RULES = ":(glob)**/.gitignore"  # the rule-file pathspec of the design
-
-
-def finding(text):
-    """Print what a probe observed (visible with ``pytest -s``)."""
-    print(f"PROBE-FINDING {text}")
-
-
-class Sandbox:
-    """A temporary HOME plus an isolated git environment."""
-
-    def __init__(self, tmp):
-        self.tmp = tmp
-        self.home = tmp / "home"
-        self.home.mkdir()
-        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
-        self.env.update(
-            HOME=str(self.home),
-            GIT_CONFIG_GLOBAL="/dev/null",
-            GIT_CONFIG_SYSTEM="/dev/null",
-            GIT_CONFIG_NOSYSTEM="1",
-            GIT_TERMINAL_PROMPT="0",
-            GIT_AUTHOR_NAME="L2 probe",
-            GIT_AUTHOR_EMAIL="probe@example.invalid",
-            GIT_COMMITTER_NAME="L2 probe",
-            GIT_COMMITTER_EMAIL="probe@example.invalid",
-        )
-
-    def run(self, *args, cwd=None, input=None, env=None):
-        return subprocess.run(
-            [str(a) for a in args],
-            cwd=cwd,
-            env=self.env if env is None else env,
-            input=input,
-            capture_output=True,
-            timeout=30,
-        )
-
-    def git(self, repo, *args, input=None, check=True, env=None):
-        result = self.run(GIT, "-C", repo, *args, input=input, env=env)
-        if check:
-            assert result.returncode == 0, (
-                f"git {args} failed rc={result.returncode}: {result.stderr!r}"
-            )
-        return result
-
-    def out(self, repo, *args, **kw):
-        return self.git(repo, *args, **kw).stdout.decode().strip()
-
-    def init(self, name="repo"):
-        repo = self.tmp / name
-        repo.mkdir()
-        self.git(repo, "init", "-q", "--initial-branch=main")
-        return repo
-
-    def write(self, repo, rel, data):
-        path = Path(repo) / rel
-        path.parent.mkdir(parents=True, exist_ok=True)
-        path.write_bytes(data if isinstance(data, bytes) else data.encode())
-
-    def commit(self, repo, message, *paths):
-        self.git(repo, "add", "-f", "--", *(paths or ["."]))
-        self.git(repo, "commit", "-q", "-m", message)
-        return self.out(repo, "rev-parse", "HEAD")
-
-
-@pytest.fixture
-def sb(tmp_path):
-    return Sandbox(tmp_path)
-
-
-def records(raw):
-    """Split a NUL-terminated byte list into its records (no trailing empty)."""
-    if not raw:
-        return []
-    assert raw.endswith(b"\0"), f"list is not NUL-terminated: {raw!r}"
-    return raw[:-1].split(b"\0")
-
-
-def test_probe_01_probe_git_path_and_discovery(sb):
-    fallback = (
-        "fallback: derive the git directory without git (read $L2_WT/.git; a "
-        "directory is the git directory, a file 'gitdir: <path>' names it) and "
-        "pass --git-dir and --work-tree instead of -C (source sections 4 and 9)"
-    )
-    assert os.access(GIT, os.X_OK), f"/usr/bin/git is not executable; {fallback}"
-    main = sb.init("main")
-    sb.write(main, "a.txt", "a\n")
-    sb.commit(main, "a")
-    linked = sb.tmp / "linked"
-    sb.git(main, "worktree", "add", "-q", "-b", "wt", linked)
-    assert (linked / ".git").is_file(), "linked worktree must have a .git file"
-    # Same shape as the hook runner: cleared environment, git called by -C.
-    result = sb.run(
-        "/usr/bin/env",
-        "-i",
-        f"HOME={sb.home}",
-        "PATH=/usr/bin:/bin",
-        "LC_ALL=C",
-        "GIT_CONFIG_NOSYSTEM=1",
-        GIT,
-        "-C",
-        linked,
-        "rev-parse",
-        "--show-toplevel",
-        env={},
-    )
-    finding(f"probe1 rc={result.returncode} out={result.stdout!r}")
-    assert result.returncode == 0, (
-        f"env -i git -C <linked worktree top> failed rc={result.returncode} "
-        f"{result.stderr!r}; {fallback}"
-    )
-    assert Path(result.stdout.decode().strip()).resolve() == linked.resolve(), (
-        f"discovery returned {result.stdout!r}, not the linked worktree; {fallback}"
-    )
-    common = sb.run(
-        "/usr/bin/env", "-i", f"HOME={sb.home}", "PATH=/usr/bin:/bin", GIT,
-        "-C", linked, "rev-parse", "--git-common-dir", env={},
-    )  # fmt: skip
-    assert common.returncode == 0, f"--git-common-dir failed; {fallback}"
-
-
-def test_probe_03_probe_parent_dir_patterns(sb):
-    fallback = (
-        "fallback: feed each candidate's leading directories with a trailing "
-        "'/' to check-ignore, inside the same 1 MiB cap (source section 5.P6)"
-    )
-    repo = sb.init()
-    sb.write(repo, ".gitignore", "secrets/\nlogs/\n")
-    # Nothing else is on disk: neither secrets/ nor logs/ exist.
-    result = sb.git(
-        repo,
-        "check-ignore",
-        "--no-index",
-        "--stdin",
-        "-z",
-        input=b"secrets/token.txt\0logs/a.txt\0src/ok.txt\0",
-        check=False,
-    )
-    finding(f"probe3 rc={result.returncode} out={result.stdout!r}")
-    assert result.returncode == 0, (
-        f"check-ignore exit {result.returncode}, wanted 0 (some path ignored); "
-        f"{result.stderr!r}; {fallback}"
-    )
-    assert records(result.stdout) == [b"secrets/token.txt", b"logs/a.txt"], (
-        f"directory-only patterns missed a path below them: {result.stdout!r}; "
-        f"{fallback}"
-    )
-
-
-def test_probe_05_probe_combined_diff_filter_a(sb):
-    fallback = (
-        "fallback: use --diff-merges=combined; if that fails too, --no-merges "
-        "plus 'diff-tree --root -c --diff-filter=A' per merge commit, inside "
-        "the budget (source section 9, probe 5)"
-    )
-    repo = sb.init()
-    sb.write(repo, "base.txt", "base\n")
-    base = sb.commit(repo, "base")
-    sb.git(repo, "checkout", "-q", "-b", "side")
-    sb.write(repo, "carried.txt", "from parent 2\n")
-    side = sb.commit(repo, "side adds carried.txt")
-    sb.git(repo, "checkout", "-q", "main")
-    sb.write(repo, "main2.txt", "from parent 1\n")
-    main2 = sb.commit(repo, "main adds main2.txt")
-    sb.git(repo, "merge", "-q", "--no-ff", "--no-commit", "side")
-    sb.write(repo, "evil.txt", "only the merge adds this\n")  # the evil merge
-    sb.git(repo, "add", "-f", "evil.txt")
-    sb.git(repo, "commit", "-q", "-m", "evil merge")
-    merge = sb.out(repo, "rev-parse", "HEAD")
-    log = (
-        "log", "-c", "--no-renames", "--diff-filter=A", "--format=",
-        "--name-only", "-z",
-    )  # fmt: skip
-    # Push whose remote already holds both parents: only the merge is new.
-    result = sb.git(repo, *log, merge, f"^{main2}", f"^{side}", check=False)
-    finding(f"probe5 merge-only rc={result.returncode} out={result.stdout!r}")
-    assert result.returncode == 0, f"log failed: {result.stderr!r}; {fallback}"
-    got = [r for r in records(result.stdout) if r]
-    assert got == [b"evil.txt"], (
-        f"combined add filter gave {got!r}; wanted exactly [evil.txt] (not "
-        f"carried.txt from parent 2, not main2.txt from parent 1); {fallback}"
-    )
-    # Whole range against the base: all three adds appear once each.
-    full = sb.git(repo, *log, merge, f"^{base}", check=False)
-    names = sorted(r for r in records(full.stdout) if r)
-    assert names == [b"carried.txt", b"evil.txt", b"main2.txt"], (
-        f"range against the base listed {names!r}; {fallback}"
-    )
-
-
-def test_probe_06_probe_log_z_empty_records(sb):
-    fallback = (
-        "fallback: drop empty records before calling check-ignore (already "
-        "designed, source section 5.P5)"
-    )
-    repo = sb.init()
-    sb.write(repo, "a.txt", "a\n")
-    sb.write(repo, "b.txt", "b\n")
-    sb.commit(repo, "c1 adds a and b")
-    sb.write(repo, "c.txt", "c\n")
-    sb.commit(repo, "c2 adds c")
-    sb.write(repo, "a.txt", "a changed\n")
-    sb.commit(repo, "c3 adds nothing")
-    sb.write(repo, "d.txt", "d\n")
-    sb.commit(repo, "c4 adds d")
-    head = sb.out(repo, "rev-parse", "HEAD")
-    result = sb.git(
-        repo, "log", "-c", "--no-renames", "--diff-filter=A", "--format=",
-        "--name-only", "-z", head, check=False,
-    )  # fmt: skip
-    raw = result.stdout
-    finding(f"probe6 raw log -z --format= bytes: {raw!r}")
-    assert result.returncode == 0, f"log failed: {result.stderr!r}"
-    # Observed on git 2.47.3: the path groups of consecutive commits follow each
-    # other with no empty record between them (c3, which adds nothing, leaves
-    # no trace either). The design expected possible empty records and drops
-    # them anyway, so the stage is correct either way; this pins the real bytes.
-    assert raw == b"d.txt\0c.txt\0a.txt\0b.txt\0", (
-        f"log -z --format= bytes are {raw!r}; expected (observed) one NUL after "
-        f"each path and no empty record between commits; {fallback}"
-    )
-    assert b"\0\0" not in raw, f"empty record found in {raw!r}; {fallback}"
-    # What check-ignore does with an empty path inside a -z list.
-    sb.write(repo, ".gitignore", "*.log\n")
-    empty = sb.git(
-        repo, "check-ignore", "--no-index", "--stdin", "-z",
-        input=b"a.log\0\0b.log\0", check=False,
-    )  # fmt: skip
-    finding(
-        f"probe6 check-ignore with empty record rc={empty.returncode} "
-        f"out={empty.stdout!r} err={empty.stderr!r}"
-    )
-    assert empty.returncode == 128, (
-        f"check-ignore with an empty path exited {empty.returncode} out="
-        f"{empty.stdout!r}, wanted 128 (fatal); {fallback}"
-    )
-
-
-def test_probe_07_probe_check_ignore_exit_codes(sb):
-    fallback = (
-        "fallback: rewrite the verdict table of source section 5.P6 to the "
-        "real statuses and call check-ignore only with a non-empty list "
-        "(already designed)"
-    )
-    repo = sb.init()
-    sb.write(repo, ".gitignore", "*.log\n")
-    ci = ("check-ignore", "--no-index", "--stdin", "-z")
-    hit = sb.git(repo, *ci, input=b"a.log\0", check=False)
-    miss = sb.git(repo, *ci, input=b"a.txt\0", check=False)
-    outside = sb.git(repo, *ci, input=b"/etc/passwd\0", check=False)
-    empty = sb.git(repo, *ci, input=b"", check=False)
-    finding(
-        f"probe7 hit={hit.returncode} miss={miss.returncode} "
-        f"outside={outside.returncode} empty-stdin={empty.returncode} "
-        f"empty-out={empty.stdout!r} empty-err={empty.stderr!r}"
-    )
-    assert hit.returncode == 0 and records(hit.stdout) == [b"a.log"], (
-        f"ignored path: rc={hit.returncode} out={hit.stdout!r}; {fallback}"
-    )
-    assert miss.returncode == 1 and miss.stdout == b"", (
-        f"no ignored path: rc={miss.returncode} out={miss.stdout!r}; {fallback}"
-    )
-    assert outside.returncode == 128, (
-        f"path outside the repository: rc={outside.returncode}; {fallback}"
-    )
-    assert empty.returncode == 1 and empty.stdout == b"", (
-        f"empty stdin: rc={empty.returncode} out={empty.stdout!r}; {fallback}"
-    )
-
-
-def _rule_commit(sb, label, change):
-    """Return (base, tip) of a commit that applies ``change(repo)`` to a base."""
-    repo = sb.init(f"r8-{label}")
-    sb.write(repo, ".gitignore", "a\nb\n")
-    sb.write(repo, "sub/.gitignore", "x\n")
-    sb.write(repo, "bin/.gitignore", b"p\x00q\n")
-    sb.write(repo, "other.txt", "o\n")
-    base = sb.commit(repo, "base")
-    change(repo)
-    sb.git(repo, "add", "-A", "-f")
-    sb.git(repo, "commit", "-q", "-m", label)
-    return repo, base, sb.out(repo, "rev-parse", "HEAD")
-
-
-def test_probe_08_probe_diff_u0_shape(sb):
-    fallback = (
-        "fallback: refuse any rule-file change on update records too, as the "
-        "new-ref rule does (source section 9, probe 8)"
-    )
-    cases = {
-        "removed": lambda r: sb.write(r, ".gitignore", "a\n"),
-        "negation": lambda r: sb.write(r, ".gitignore", "a\nb\n!keep.env\n"),
-        "added": lambda r: sb.write(r, ".gitignore", "a\nb\nc\n"),
-        "deleted": lambda r: (r / "sub/.gitignore").unlink(),
-        "binary": lambda r: sb.write(r, "bin/.gitignore", b"p\x00q\x00r\n"),
-        "created": lambda r: sb.write(r, "new/.gitignore", "n\n"),
-    }
-    seen = {}
-    for label, change in cases.items():
-        repo, base, tip = _rule_commit(sb, label, change)
-        raw = sb.git(
-            repo, "diff", "--raw", "-z", "--no-renames", base, tip, "--", GLOB_RULES
-        ).stdout
-        parts = raw.split(b"\0")[:-1]
-        # raw -z: ":<meta> <letter>" NUL path NUL, repeated
-        letters = [parts[i].split()[-1].decode() for i in range(0, len(parts), 2)]
-        paths = [parts[i].decode() for i in range(1, len(parts), 2)]
-        text = sb.git(
-            repo, "diff", "-U0", "--no-renames", base, tip, "--", GLOB_RULES
-        ).stdout.decode()
-        lines = text.splitlines()
-        hunk = [x for x in lines if x[:1] in "+-" and not x.startswith(("+++", "---"))]
-        seen[label] = (letters, paths, hunk, text)
-        finding(f"probe8 {label}: letters={letters} paths={paths} hunk={hunk}")
-    assert seen["removed"][0] == ["M"] and "-b" in seen["removed"][2], (
-        f"removed line: {seen['removed'][:3]}; {fallback}"
-    )
-    assert seen["negation"][0] == ["M"] and "+!keep.env" in seen["negation"][2], (
-        f"added '!' line: {seen['negation'][:3]}; {fallback}"
-    )
-    assert seen["added"][0] == ["M"] and seen["added"][2] == ["+c"], (
-        f"plain added line must show only '+c' and no '-' line: "
-        f"{seen['added'][:3]}; {fallback}"
-    )
-    assert seen["deleted"][0] == ["D"] and seen["deleted"][1] == ["sub/.gitignore"], (
-        f"deleted rule file: {seen['deleted'][:3]}; {fallback}"
-    )
-    assert seen["created"][0] == ["A"] and seen["created"][1] == ["new/.gitignore"], (
-        f"created rule file: {seen['created'][:3]}; {fallback}"
-    )
-    assert seen["binary"][0] == ["M"] and "Binary files" in seen["binary"][3], (
-        f"binary rule file must show a 'Binary files ... differ' line: "
-        f"{seen['binary'][3]!r}; {fallback}"
-    )
-
-
-def test_probe_09_probe_untracked_rules_listing(sb):
-    fallback = (
-        "fallback: list with -o only and drop files whose directory "
-        "check-ignore --no-index reports ignored (directory path with a "
-        "trailing '/') (source section 9, probe 9)"
-    )
-    repo = sb.init()
-    # As the repository's own .gitignore line 280: the tool folder is excluded
-    # from the root, so git does not read the inner .gitignore.
-    sb.write(repo, ".gitignore", ".codegraph/\n")
-    sb.commit(repo, "root rules", ".gitignore")
-    sb.write(repo, ".codegraph/.gitignore", "*\n!.gitignore\n")
-    sb.write(repo, ".codegraph/index.db", "db\n")
-    sb.write(repo, "sub/.gitignore", "scratch\n")
-    listing = ("ls-files", "-z", "-o", "--exclude-standard", "--", GLOB_RULES)
-    result = sb.git(repo, *listing, check=False)
-    finding(f"probe9 rc={result.returncode} out={result.stdout!r}")
-    assert result.returncode == 0, f"ls-files failed: {result.stderr!r}; {fallback}"
-    assert records(result.stdout) == [b"sub/.gitignore"], (
-        f"expected only sub/.gitignore, got {result.stdout!r}; {fallback}"
-    )
-    # Control: without --exclude-standard the tool folder's file is listed, so
-    # the omission above is the root exclude at work.
-    raw = sb.git(repo, "ls-files", "-z", "-o", "--", GLOB_RULES).stdout
-    assert b".codegraph/.gitignore" in records(raw), (
-        f"control without --exclude-standard lacks the tool file: {raw!r}"
-    )
-
-
-def test_probe_12_probe_glob_magic_with_literal_pathspecs(sb):
-    fallback = (
-        "fallback: rule-file calls (ls-tree, diff, log, ls-files with "
-        "':(glob)**/.gitignore') run without --literal-pathspecs (source "
-        "sections 4 and 9)"
-    )
-    repo = sb.init()
-    sb.write(repo, "base.txt", "x\n")
-    first = sb.commit(repo, "base")
-    sb.write(repo, ".gitignore", "a\n")
-    sb.write(repo, "sub/deep/.gitignore", "b\n")
-    sb.write(repo, "sub/other.txt", "o\n")
-    tip = sb.commit(repo, "rules")
-    sb.write(repo, "untracked/.gitignore", "u\n")
-    tracked = [b".gitignore", b"sub/deep/.gitignore"]
-    # Every command shape of the design that carries the rule-file pathspec:
-    # (label, git arguments, expected sorted records).
-    shapes = [
-        ("ls-tree (P2)", ["ls-tree", "-r", "-z", "--name-only", tip], tracked),
-        (
-            "diff (P3)",
-            ["diff", "--name-only", "-z", "--no-renames", first, tip],
-            tracked,
-        ),
-        (
-            "log --name-only (P3 new ref)",
-            ["log", "--name-only", "-z", "--no-renames", "--format=", "-c", tip],
-            tracked,
-        ),
-        (
-            "ls-files -o (P4)",
-            ["ls-files", "-z", "-o", "--exclude-standard"],
-            [b"untracked/.gitignore"],
-        ),
-    ]
-    table, failures = [], []
-    for label, args, want in shapes:
-        plain = sb.run(GIT, "-C", repo, *args, "--", GLOB_RULES)
-        lit = sb.run(GIT, "--literal-pathspecs", "-C", repo, *args, "--", GLOB_RULES)
-        got = (
-            sorted(r for r in records(lit.stdout) if r) if lit.returncode == 0 else None
-        )
-        table.append(
-            f"{label}: without flag rc={plain.returncode} out={plain.stdout!r} "
-            f"err={plain.stderr.decode().strip()!r}; with flag rc={lit.returncode} "
-            f"out={lit.stdout!r} err={lit.stderr.decode().strip()!r}"
-        )
-        if got != want:
-            failures.append(label)
-    finding("probe12 " + " | ".join(table))
-    assert not failures, (
-        f":(glob) under --literal-pathspecs did not list the rule files for "
-        f"{failures}; observed: {' | '.join(table)}; {fallback}"
-    )
-
-
-def test_probe_17_probe_ls_tree_exact_entry(sb):
-    fallback = (
-        "fallback: verify name and type in the hook (already designed) and "
-        "add a per-path ls-tree call (source section 9, probe 17)"
-    )
-    repo = sb.init()
-    sb.write(repo, "a.txt", "a\n")
-    sb.write(repo, "dir/b.txt", "b\n")
-    sb.write(repo, "dir/b.txt.bak", "bak\n")
-    sb.write(repo, "dir/sub/c.txt", "c\n")
-    tip = sb.commit(repo, "tree")
-    blob = sb.out(repo, "rev-parse", f"{tip}:dir/b.txt")
-    result = sb.run(
-        GIT, "--literal-pathspecs", "-C", repo,
-        "ls-tree", "-r", "-z", tip, "--", "dir/b.txt", "dir/missing.txt", "dir/sub",
-    )  # fmt: skip
-    finding(f"probe17 rc={result.returncode} out={result.stdout!r}")
-    assert result.returncode == 0, f"ls-tree failed: {result.stderr!r}; {fallback}"
-    entries = {}
-    for rec in records(result.stdout):
-        meta, name = rec.split(b"\t", 1)
-        mode, kind, oid = meta.decode().split()
-        entries[name.decode()] = (kind, oid)
-    # dir/sub is a directory pathspec: -r lists the blobs below it, never a
-    # 'tree' entry; the hook therefore also checks name equality.
-    assert entries.get("dir/b.txt") == ("blob", blob), (
-        f"named blob not listed exactly: {entries}; {fallback}"
-    )
-    assert all(kind == "blob" for kind, _ in entries.values()), (
-        f"a non-blob (directory) entry was listed: {entries}; {fallback}"
-    )
-    assert "dir/b.txt.bak" not in entries and "dir" not in entries, (
-        f"a prefix or sibling entry was listed: {entries}; {fallback}"
-    )
-    # Exact-name-only request returns exactly one record.
-    one = sb.run(
-        GIT, "--literal-pathspecs", "-C", repo,
-        "ls-tree", "-r", "-z", tip, "--", "dir/b.txt",
-    )  # fmt: skip
-    assert len(records(one.stdout)) == 1, (
-        f"one named blob must give one record: {one.stdout!r}; {fallback}"
-    )
-
-
-def test_probe_18_probe_cat_file_batch_check_missing(sb):
-    fallback = (
-        "fallback: map the real output and status of cat-file --batch-check "
-        "in l2_objects (source section 9, probe 18)"
-    )
-    repo = sb.init()
-    sb.write(repo, "a.txt", "a\n")
-    real = sb.commit(repo, "a")
-    absent = "a" * 40
-    result = sb.git(
-        repo, "cat-file", "--batch-check",
-        input=f"{real}\n{absent}\n".encode(), check=False,
-    )  # fmt: skip
-    finding(f"probe18 rc={result.returncode} out={result.stdout!r}")
-    assert result.returncode == 0, (
-        f"cat-file --batch-check exited {result.returncode} for an absent "
-        f"object, wanted 0; {fallback}"
-    )
-    lines = result.stdout.decode().splitlines()
-    assert lines[0].startswith(f"{real} commit "), f"real object: {lines}; {fallback}"
-    assert lines[1] == f"{absent} missing", (
-        f"absent object line is {lines[1:]!r}, wanted '{absent} missing'; {fallback}"
-    )
-
-
-BASH = "/bin/bash"
-# Read snippet of the design (source section 5.P5): CHILD is replaced by the
-# command. Run with the hook's own interpreter flags (shebang '#!/bin/bash -p').
-READ_SNIPPET = r"""
-set -f
-LC_ALL=C
-export LC_ALL
-exec {fd}< <(CHILD)
-pid=$!
-mapfile -d '' -t arr <&"$fd"
-wait "$pid"
-st=$?
-exec {fd}<&-
-printf 'ST=%s N=%s FLAGS=%s\n' "$st" "${#arr[@]}" "$-"
-if ((${#arr[@]})); then printf '%s\0' "${arr[@]}"; fi
-"""
-
-
-def read_snippet(sb, child):
-    """Run READ_SNIPPET under ``bash -p``; return (status, count, flags, records)."""
-    script = READ_SNIPPET.replace("CHILD", child)
-    result = sb.run(BASH, "-p", "-c", script)
-    assert result.returncode == 0, f"snippet failed: {result.stderr!r}"
-    head, _, body = result.stdout.partition(b"\n")
-    fields = dict(f.split("=", 1) for f in head.decode().split())
-    return int(fields["ST"]), int(fields["N"]), fields["FLAGS"], records(body)
-
-
-def test_probe_04_probe_procsub_wait_mapfile(sb):
-    fallback = (
-        "fallback: stage the output through a bash variable per call with an "
-        "explicit marker the data cannot contain (source section 9, probe 4)"
-    )
-    big_child = (
-        "pad=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx; i=0; "
-        'while ((i<2500)); do printf \'record-%05d-%s\\0\' "$i" "$pad"; '
-        "i=$((i+1)); done"
-    )
-    big = [f"record-{i:05d}-{'x' * 30}".encode() for i in range(2500)]
-    assert sum(len(r) + 1 for r in big) > 64 * 1024
-    cases = {
-        "exit 0": (
-            "printf 'one\\0two words\\0new\\nline\\0'",
-            0,
-            [b"one", b"two words", b"new\nline"],
-        ),
-        "exit 3 after output": ("printf 'x\\0y\\0'; exit 3", 3, [b"x", b"y"]),
-        "over 64 KiB": (big_child, 0, big),
-    }
-    for label, (child, want_status, want_records) in cases.items():
-        status, count, flags, got = read_snippet(sb, child)
-        finding(f"probe4 {label}: status={status} count={count} flags={flags}")
-        assert "p" in flags and "f" in flags, (
-            f"{label}: snippet ran without -p or set -f (flags {flags!r}); {fallback}"
-        )
-        assert status == want_status, (
-            f"{label}: wait returned {status}, wanted {want_status}; {fallback}"
-        )
-        assert count == len(want_records) and got == want_records, (
-            f"{label}: mapfile read {count} records, wanted {len(want_records)}; "
-            f"{fallback}"
-        )
-
-
-def test_probe_10_probe_lower_precedence_cannot_unignore(sb):
-    fallback = (
-        "fallback: an isolated rule-source design (named residual today; source "
-        "section 9, probe 10)"
-    )
-    ci = ("check-ignore", "--no-index", "--stdin", "-z")
-    global_file = sb.home / "global-excludes"
-    cfg = ("-c", f"core.excludesFile={global_file}")
-    setups = {
-        "info/exclude": (True, False),
-        "global excludes": (False, True),
-        "both": (True, True),
-    }
-    for label, (use_info, use_global) in setups.items():
-        repo = sb.init(f"r10-{label.replace('/', '-').replace(' ', '-')}")
-        sb.write(repo, ".gitignore", ".env\n")
-        sb.write(repo, ".git/info/exclude", "!.env\n" if use_info else "")
-        global_file.write_text("!.env\n" if use_global else "")
-        result = sb.git(repo, *cfg, *ci, input=b".env\0", check=False)
-        finding(f"probe10 {label}: rc={result.returncode} out={result.stdout!r}")
-        assert result.returncode == 0 and records(result.stdout) == [b".env"], (
-            f"'!.env' in {label} undid the repository .gitignore: rc="
-            f"{result.returncode} out={result.stdout!r}; {fallback}"
-        )
-    # Control: the same '!' line in the higher-precedence .gitignore does undo.
-    repo = sb.init("r10-control")
-    sb.write(repo, ".gitignore", "!.env\n")
-    sb.write(repo, ".git/info/exclude", ".env\n")
-    global_file.write_text("")
-    control = sb.git(repo, *cfg, *ci, input=b".env\0", check=False)
-    finding(f"probe10 control rc={control.returncode} out={control.stdout!r}")
-    assert control.returncode == 1, (
-        f"control (rule in info/exclude, '!' in .gitignore) exited "
-        f"{control.returncode}; the probe would not detect precedence"
-    )
-
-
-def test_probe_11_probe_grafts_and_replace(sb):
-    fallback = (
-        "fallback: refuse when info/grafts exists in the common git directory "
-        "(source section 9, probe 11)"
-    )
-    no_replace = dict(sb.env, GIT_NO_REPLACE_OBJECTS="1")
-    subjects = ("log", "--format=%s", "main")
-
-    def log(repo, env=None):
-        return sb.out(repo, *subjects, env=env).splitlines()
-
-    # Replace ref: a root commit "substitute" stands in for the real tip.
-    repo = sb.init("r11-replace")
-    sb.write(repo, "a.txt", "a\n")
-    sb.commit(repo, "first")
-    sb.write(repo, "a.txt", "a2\n")
-    real = sb.commit(repo, "second")
-    tree = sb.out(repo, "rev-parse", f"{real}^{{tree}}")
-    sub = sb.out(repo, "commit-tree", tree, "-m", "substitute")
-    sb.git(repo, "replace", real, sub)
-    replaced = log(repo)
-    ignored = log(repo, env=no_replace)
-    finding(f"probe11 replace: default={replaced} with-env={ignored}")
-    assert replaced == ["substitute"], f"control: replace ref not applied: {replaced}"
-    # Push (no env, the harder case, and with env): the real object arrives and
-    # no replace ref travels.
-    pushed = []
-    for label, env in (("default", None), ("env", no_replace)):
-        bare = sb.tmp / f"r11-{label}.git"
-        sb.run(GIT, "init", "-q", "--bare", bare)
-        sb.git(repo, "push", "-q", str(bare), "main", env=env)
-        has_real = sb.git(bare, "cat-file", "-e", real, check=False).returncode == 0
-        refs = sb.out(bare, "for-each-ref", "refs/replace")
-        subj = sb.out(bare, "log", "--format=%s", "main").splitlines()
-        pushed.append((label, has_real, refs, subj))
-    finding(f"probe11 push: {pushed}")
-    # Grafts: the tip skips its parent through .git/info/grafts.
-    grepo = sb.init("r11-grafts")
-    oids = []
-    for name in ("c1", "c2", "c3"):
-        sb.write(grepo, f"{name}.txt", f"{name}\n")
-        oids.append(sb.commit(grepo, name))
-    sb.write(grepo, ".git/info/grafts", f"{oids[2]} {oids[0]}\n")
-    grafted = log(grepo)
-    graft_env = log(grepo, env=no_replace)
-    finding(f"probe11 grafts: default={grafted} with-env={graft_env}")
-    assert grafted == ["c3", "c1"], f"control: graft not applied: {grafted}"
-    assert ignored == ["second", "first"], (
-        f"GIT_NO_REPLACE_OBJECTS=1 did not ignore the replace ref: {ignored}; "
-        f"{fallback}"
-    )
-    for label, has_real, refs, subj in pushed:
-        assert has_real and refs == "" and subj == ["second", "first"], (
-            f"push ({label}) did not send the real object alone: has_real="
-            f"{has_real} replace refs={refs!r} log={subj}; {fallback}"
-        )
-    assert graft_env == ["c3", "c2", "c1"], (
-        f"GIT_NO_REPLACE_OBJECTS=1 did not disable info/grafts: log shows "
-        f"{graft_env}, default shows {grafted}; {fallback}"
-    )
-
-
-def test_probe_13_probe_lazy_fetch_env(sb):
-    fallback = (
-        "fallback: a partial clone refuses (missing objects); record the "
-        "over-block (source section 9, probe 13)"
-    )
-    src = sb.init("r13-src")
-    sb.write(src, "big.txt", "payload that a blob:none clone leaves behind\n")
-    sb.commit(src, "c")
-    blob = sb.out(src, "rev-parse", "HEAD:big.txt")
-    sb.git(src, "config", "uploadpack.allowFilter", "true")
-    sb.git(src, "config", "uploadpack.allowAnySHA1InWant", "true")
-    dst = sb.tmp / "r13-dst"
-    sb.git(
-        sb.tmp, "clone", "-q", "--no-checkout", "--filter=blob:none",
-        f"file://{src}", dst,
-    )  # fmt: skip
-    missing = sb.out(dst, "rev-list", "--objects", "--all", "--missing=print")
-    assert f"?{blob}" in missing.splitlines(), (
-        f"setup: the clone is not partial, missing list: {missing!r}"
-    )
-    flag = sb.git(dst, "--no-lazy-fetch", "version", check=False)
-    no_fetch = dict(sb.env, GIT_NO_LAZY_FETCH="1")
-    held = sb.git(dst, "cat-file", "-p", blob, env=no_fetch, check=False)
-    still = sb.out(dst, "rev-list", "--objects", "--all", "--missing=print")
-    finding(
-        f"probe13 --no-lazy-fetch rc={flag.returncode}; with env cat-file "
-        f"rc={held.returncode} err={held.stderr!r} still-missing="
-        f"{f'?{blob}' in still.splitlines()}"
-    )
-    assert held.returncode != 0 and f"?{blob}" in still.splitlines(), (
-        f"GIT_NO_LAZY_FETCH=1 did not stop the fetch of a missing blob: rc="
-        f"{held.returncode} out={held.stdout!r}; {fallback}"
-    )
-    # Control: without the variable the same read fetches the blob.
-    fetched = sb.git(dst, "cat-file", "-p", blob, check=False)
-    finding(f"probe13 control rc={fetched.returncode}")
-    assert fetched.returncode == 0 and b"payload" in fetched.stdout, (
-        f"control: the blob was not lazy-fetched without the variable "
-        f"(rc={fetched.returncode} err={fetched.stderr!r}), so the probe above "
-        f"proves nothing; {fallback}"
-    )
-
-
-def test_probe_14_probe_seconds_import(sb):
-    fallback = (
-        "fallback: none needed; the stage sets SECONDS=0 either way (source "
-        "section 9, probe 14)"
-    )
-    env = dict(sb.env, SECONDS="-100000")
-    first = sb.run(BASH, "-p", "-c", 'printf "%s" "$SECONDS"', env=env)
-    second = sb.run(BASH, "-p", "-c", 'SECONDS=0; printf "%s" "$SECONDS"', env=env)
-    finding(f"probe14 imported={first.stdout!r} after SECONDS=0: {second.stdout!r}")
-    imported = int(first.stdout)
-    assert -100000 <= imported <= -99990, (
-        f"bash -p did not import SECONDS=-100000 from the environment (printed "
-        f"{imported}); {fallback}"
-    )
-    assert 0 <= int(second.stdout) <= 5, (
-        f"SECONDS=0 did not reset the counter (printed {second.stdout!r}); {fallback}"
-    )
-
-
-def test_probe_15_probe_symlink_submodule_candidates(sb):
-    fallback = (
-        "fallback: none; status 128 stays L2-PATHS-UNKNOWN (source section 9, probe 15)"
-    )
-    lit = ("--literal-pathspecs",)
-    ci = ("check-ignore", "--no-index", "--stdin", "-z")
-    repo = sb.init("r15")
-    sb.write(repo, ".gitignore", "*.log\n")
-    sb.write(repo, "real/f.txt", "f\n")
-    os.symlink("real", repo / "link")
-    sb.commit(repo, "base")
-    # The symlink and submodule calls run without --literal-pathspecs so that
-    # status 128 can only come from the candidate; the clean control proves it.
-    clean = sb.git(repo, *ci, input=b"a.log\0real/f.txt\0", check=False)
-    assert clean.returncode == 0 and records(clean.stdout) == [b"a.log"], (
-        f"control: a clean list gave rc={clean.returncode} out={clean.stdout!r} "
-        f"err={clean.stderr!r}; {fallback}"
-    )
-    below = sb.git(repo, *ci, input=b"a.log\0link/f.txt\0", check=False)
-    finding(
-        f"probe15 symlink rc={below.returncode} out={below.stdout!r} "
-        f"err={below.stderr!r}"
-    )
-    assert below.returncode == 128, (
-        f"candidate below a symlinked folder gave rc={below.returncode} "
-        f"out={below.stdout!r}, wanted 128; {fallback}"
-    )
-    subsrc = sb.init("r15-subsrc")
-    sb.write(subsrc, "s.txt", "s\n")
-    sb.commit(subsrc, "sub")
-    sb.git(  # file transport is allowed for this setup command only
-        repo, "-c", "protocol.file.allow=always", "submodule", "add", "-q",
-        str(subsrc), "sm",
-    )  # fmt: skip
-    sb.git(repo, "commit", "-q", "-m", "add submodule")
-    inside = sb.git(repo, *ci, input=b"a.log\0sm/s.txt\0", check=False)
-    finding(
-        f"probe15 submodule rc={inside.returncode} out={inside.stdout!r} "
-        f"err={inside.stderr!r}"
-    )
-    # The colon-name part below still runs when this one differs from the
-    # source, so one run records all three findings; the failure is asserted last.
-    submodule_msg = (
-        f"candidate inside a submodule gave rc={inside.returncode} "
-        f"out={inside.stdout!r} err={inside.stderr!r}, wanted 128; {fallback}"
-    )
-    # Names that start with ':' are read literally under --literal-pathspecs.
-    names = [b":weird.log", b":(top)a.log", b":!x.log"]
-    data = b"\0".join(names) + b"\0"
-    for name in names:  # one call per name, so each error is attributed
-        one = name + b"\0"
-        plain = sb.git(repo, *ci, input=one, check=False)
-        single = sb.git(repo, *lit, *ci, input=one, check=False)
-        finding(
-            f"probe15 colon name {name!r}: without flag rc={plain.returncode} "
-            f"out={plain.stdout!r} err={plain.stderr!r}; with flag "
-            f"rc={single.returncode} out={single.stdout!r} err={single.stderr!r}"
-        )
-    literal = sb.git(repo, *lit, *ci, input=b"a.log\0", check=False)
-    finding(
-        f"probe15 plain 'a.log' under --literal-pathspecs: rc={literal.returncode} "
-        f"out={literal.stdout!r} err={literal.stderr!r}"
-    )
-    literal = sb.git(repo, *lit, *ci, input=data, check=False)
-    failures = []
-    if inside.returncode != 128:
-        failures.append(submodule_msg)
-    if literal.returncode != 0 or records(literal.stdout) != names:
-        failures.append(
-            f"':'-names under --literal-pathspecs: rc={literal.returncode} out="
-            f"{literal.stdout!r} err={literal.stderr!r}, wanted all three listed "
-            f"as ignored; {fallback}"
-        )
-    assert not failures, " || ".join(failures)
-
-
-def test_probe_16_probe_apply_intent_to_add_ignored(sb):
-    fallback = (
-        "fallback: e2e_intent_to_add records the disproof and uses "
-        "'git add -N -f .env'; an uncommitted entry never counts (source "
-        "section 9, probe 16)"
-    )
-    repo = sb.init("r16")
-    sb.write(repo, ".gitignore", ".env\n")
-    sb.write(repo, "keep.txt", "k\n")
-    sb.commit(repo, "base")
-    patch = (
-        "diff --git a/.env b/.env\n"
-        "new file mode 100644\n"
-        "--- /dev/null\n"
-        "+++ b/.env\n"
-        "@@ -0,0 +1 @@\n"
-        "+TOKEN=placeholder-not-a-secret\n"
-    )
-    applied = sb.git(repo, "apply", "-N", "-", input=patch.encode(), check=False)
-    assert applied.returncode == 0, (
-        f"git apply -N failed rc={applied.returncode} {applied.stderr!r}; {fallback}"
-    )
-    staged = sb.out(repo, "ls-files", "--stage", "--", ".env")
-    status = sb.out(repo, "status", "--porcelain", "--", ".env")
-    finding(f"probe16 after apply -N: stage={staged!r} status={status!r}")
-    assert staged.startswith("100644 e69de29bb2d1d6434b8b29ae775ad8c2e48c5391 0"), (
-        f"apply -N did not leave an intent-to-add entry for .env: stage="
-        f"{staged!r} status={status!r}; {fallback}"
-    )
-    committed = sb.git(repo, "commit", "-q", "-a", "-m", "commit -a", check=False)
-    tree = sb.out(repo, "ls-tree", "HEAD", "--", ".env")
-    content = sb.git(repo, "show", "HEAD:.env", check=False)
-    finding(
-        f"probe16 commit rc={committed.returncode} ls-tree={tree!r} "
-        f"content={content.stdout!r}"
-    )
-    assert committed.returncode == 0 and tree != "", (
-        f"git commit -a did not record the ignored .env: rc="
-        f"{committed.returncode} ls-tree={tree!r} err={committed.stderr!r}; "
-        f"{fallback}"
-    )
-    assert content.stdout == b"TOKEN=placeholder-not-a-secret\n", (
-        f"committed .env content is {content.stdout!r}; {fallback}"
-    )
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t4-probe-decisions.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t4-probe-decisions.md
new file mode 100644
index 000000000..56345fd57
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t4-probe-decisions.md
@@ -0,0 +1,71 @@
+# Task 4: probe results and the fallbacks every later task follows
+
+Host: git 2.47.3 (/usr/bin/git), bash 5.2.37. Probe module: `tests/hooks/test_launch_level_pre_push_probes.py`.
+Probe 2 of the source (version 4 hook publishes a force-added file) is carried by Task 6 and is not in this table.
+
+Pytest summary line of the probe module after the corrections (`uv run pytest tests/hooks/test_launch_level_pre_push_probes.py -q`):
+
+```
+============================== 20 passed in 1.41s ==============================
+```
+
+Before the corrections the module ran 17 tests: 14 passed, 3 failed (probes 11, 12, 15). The 20 tests now are the 17 probes plus three supplements (`test_probe_12_supplement_literal_pathspecs_per_command`, `test_probe_12_supplement_rule_files_without_glob_on_ls_tree`, `test_probe_15_supplement_colon_names_with_dot_slash_prefix`). `ruff format --check` and `ruff check` on the module are clean.
+
+## Table
+
+"First run" is the result against the source's expectation. A FAIL row's test now asserts the real behaviour and keeps the old expectation in its message.
+
+| # | Probe | First run | Fallback every later task must follow |
+|---|---|---|---|
+| 1 | probe_git_path_and_discovery | pass | none: `env -i /usr/bin/git -C <linked worktree top>` works |
+| 3 | probe_parent_dir_patterns | pass | none: `check-ignore --no-index` reports `secrets/token.txt` and `logs/a.txt` with nothing on disk; no leading-directory feeding |
+| 4 | probe_procsub_wait_mapfile | pass | none: `exec {fd}< <(...)`, `$!`, `mapfile -d ''`, `wait "$pid"` give the child's status and the full list (also over 64 KiB) |
+| 5 | probe_combined_diff_filter_a | pass | none: `log -c --no-renames --diff-filter=A` lists the evil-merge add only |
+| 6 | probe_log_z_empty_records | pass | none: `log -z --format=` leaves no empty record between commits; `check-ignore` with an empty path exits 128, so still drop empty records |
+| 7 | probe_check_ignore_exit_codes | pass | none: 0 ignored, 1 none, 128 fatal (path outside the repository), empty stdin exits 1 with no output |
+| 8 | probe_diff_u0_shape | pass | none: letters M/D/A, `-b` and `+!keep.env` and `+c` hunk lines, binary shows "Binary files ... differ" |
+| 9 | probe_untracked_rules_listing | pass | none: `ls-files -z -o --exclude-standard -- ':(glob)**/.gitignore'` (no flag) omits `.codegraph/.gitignore` and lists `sub/.gitignore` |
+| 10 | probe_lower_precedence_cannot_unignore | pass | none |
+| 11 | probe_grafts_and_replace | FAIL | see F11 |
+| 12 | probe_glob_magic_with_literal_pathspecs | FAIL | see F12 (it also settles runner and P2) |
+| 13 | probe_lazy_fetch_env | pass | none: `GIT_NO_LAZY_FETCH=1` stops the fetch of a missing blob |
+| 14 | probe_seconds_import | pass | none needed: bash -p imports `SECONDS=-100000` from the environment, so the stage's `SECONDS=0` is required in practice |
+| 15 | probe_symlink_submodule_candidates | FAIL (2 of 3 parts) | see F15 |
+| 16 | probe_apply_intent_to_add_ignored | pass | none: `git apply -N` stages an empty intent-to-add `.env`; `git commit -a` records its content |
+| 17 | probe_ls_tree_exact_entry | pass | none: lists exactly the named blob; a directory pathspec lists blobs below it, never a `tree` entry (the hook still checks name and type) |
+| 18 | probe_cat_file_batch_check_missing | pass | none: prints `<oid> missing`, exit 0 |
+
+## Fallbacks (one rule per failing probe)
+
+**F12 (Task 10 runner, Task 11 P2 to P4, Task 12 P6).** Under `--literal-pathspecs` the `:(glob)**/.gitignore` pathspec matches nothing: diff, log and `ls-files -o` exit 0 with an empty list, silently (a fail-open if the flag stayed on). Without the flag diff, log and `ls-files -o` list the right files; `git ls-tree` without the flag rejects `:(glob)` magic outright (exit 128), and with the flag it exits 0 with an empty list (also silent), so it cannot list rule files either way.
+- Task 10: the runner `l2_git` does NOT carry `--literal-pathspecs`. Remove it from the runner command line of source section 4. The only call that passes candidate names as pathspecs is the P6 allowance `ls-tree`; it passes the flag itself as the first argument after the runner's `-C "$L2_WT"`: `l2_git --literal-pathspecs ls-tree -r -z "$oid" -- "${chunk[@]}"` (this exact shape is tested). Every other call runs without it. Tests must prove the constant-glob calls run without the flag.
+- Task 11 P3 and P4: keep the constant glob pathspec on `diff --raw`, `diff -U0`, `log --name-only` and `ls-files -z -o --exclude-standard`, without the flag.
+- Task 11 P2 (rule files of a tip): do not use `ls-tree ... ':(glob)...'`. Use `diff --raw -z --no-abbrev --no-renames <empty tree> <tip> -- ':(glob)**/.gitignore'`, no flag. The empty tree id comes from one `hash-object -t tree --stdin </dev/null` call (right for SHA-1 and SHA-256; never hardcode it). Records are `:<oldmode> <newmode> <oldoid> <newoid> A` NUL `<path>` NUL with full-length ids. Refuse `L2-IGNORE-RULES` when a mode is not 100644 or 100755 (a symlinked rule file shows 120000), and compare each `<newoid>` with the `hash-object --no-filters -- <paths>` output in the same order (proved equal for SHA-1 and SHA-256, 7 nested rule files including `:c/`, a space and a newline in names). Decoys `x.gitignore`, `a/not.gitignore`, `a/.gitignore.bak`, `.gitignorex` and a directory named `.gitignore` are not listed.
+- Equivalent but not chosen: `ls-tree -r -z <tip>` (records `<mode> <type> <oid>` TAB name) filtered in bash to name `.gitignore` or `*/.gitignore`. It gives the same names and ids (proved), but a full listing of a whole tree is unbounded (it grows with the repository; for this repository's HEAD it is megabytes), which breaks the hook's bounded-memory design. Use it only if the diff form is unavailable.
+
+**F11 (Task 10 and Task 11 gate).** `GIT_NO_REPLACE_OBJECTS=1` ignores `refs/replace/` (log shows the real history; a push sends the real object and no replace ref) but does NOT disable `info/grafts`: the grafted log is `[c3, c1]` with or without it.
+- Refuse a governed push when `<git-common-dir>/info/grafts` exists (test with `-e`), before the object and path stages, with code `L2-PATHS-UNKNOWN`. The source names no why for this; use the new why `history grafts present` (my wording, add it to the refusal table and to the tests of Task 9).
+- Find the directory with `l2_git rev-parse --git-common-dir`: it prints a path relative to `-C` in a main worktree (`.git`) and an absolute path in a linked worktree; join with `$L2_WT/` when it does not start with `/`. A linked worktree does apply the common directory's grafts (proved), so the worktree's own git directory is the wrong place to look.
+- Observed alternative, NOT adopted: `GIT_GRAFT_FILE=/dev/null` in the runner environment makes grafts inert (log `[c3, c2, c1]`). Adopting it instead of the refusal is a design change for the owner; do not mix both.
+- Keep `GIT_NO_REPLACE_OBJECTS=1` in the runner.
+
+**F15 (Task 9 byte tests, Task 10 runner, Task 12 P6 and its tests).**
+- `check-ignore` rejects `--literal-pathspecs` (exit 128, `pathspec magic not supported by this command: 'literal'`) even for a plain name, and also rejects `GIT_LITERAL_PATHSPECS=1`. The runner of source section 4 would refuse every governed push; F12 removes the flag from the default runner, so `check-ignore` never gets it.
+- Without the flag a name that starts with `:` is read as a pathspec, not literally: `:weird.key` is parsed as `weird.key` (the `:` is eaten), so a file that git ignores through a rule `:*.key` is reported NOT ignored (exit 1; an under-block); `:(top)zz.key` the same; `:!x.log` is fatal (exit 128). `:weird.log` and `:(top)a.log` only look literal because `*.log` and `a.log` also match the stripped name.
+- Rule for Task 12: feed every candidate to `check-ignore --no-index --stdin -z` as `./<path>`. The printed record is `./<path>`; strip exactly one leading `./` to get the path back (git forbids a `.` component, so this is unambiguous). Proved: with the prefix all four colon cases give exit 0 and the full original name; an anchored rule (`/anch.txt`), a directory rule (`secrets/`) and a nested rule file (`sub/.gitignore`) match as before, and an unignored path still gives exit 1. Ask git itself: `status --ignored` lists `:weird.key` as ignored. Apply the same `./` prefix to a name passed to `ls-tree` without the flag; with the flag the plain name works.
+- Submodule: a candidate inside a submodule does NOT make `check-ignore` exit 128; it is an ordinary path (exit 0 and reported when a rule matches, exit 1 otherwise; same for an unpopulated submodule folder). `log --diff-filter=A` never lists a path inside a submodule: it lists only `.gitmodules` and the gitlink path. So the design's "path in a submodule gives `L2-PATHS-UNKNOWN`" does not exist. Task 9 `path_in_submodule` must not expect `L2-PATHS-UNKNOWN` or "git failed": build it with a gitlink added at a name a rule matches (`update-index --add --cacheinfo 160000,<oid>,<name>` then commit) and expect `L2-IGNORED`. Task 15 (docs) and source section 12 must not name a submodule over-block.
+- Kept as designed: a candidate below a symlinked folder that exists on disk exits 128 (`pathspec ... is beyond a symbolic link`), so `L2-PATHS-UNKNOWN` with why `git failed` stays for `path_below_symlinked_folder`.
+
+## Supplement answers in one line each
+
+- (a) `--literal-pathspecs` is accepted (exit 0) by `cat-file --batch-check`, `ls-tree`, `diff --raw`, `diff -U0`, `log`, `ls-files -o`, `hash-object` and `rev-parse`; rejected (128) only by `check-ignore`. `ls-tree -r -z <tip> -- :weird.log` finds the entry only with the flag (without it: exit 0, empty) or as `./:weird.log`.
+- (b) Rule files of a tip: the empty-tree `diff --raw` form above (bounded), proved equal to the `ls-tree` name filter on SHA-1 and SHA-256.
+- (c) Submodule candidate: plain path for `check-ignore`; `log` never lists paths inside it (only the gitlink and `.gitmodules`), so no 128 case and no `L2-PATHS-UNKNOWN`.
+- (d) `:`-leading names are parsed as magic without the flag; neutralise with the `./` prefix and strip it from the printed record.
+
+## Where each later task reads this
+
+- Task 9: `path_in_submodule` (F15), `path_leading_colon` (F15: prefix `./`), a grafts refusal test (F11), a test that constant-glob calls run without the flag (F12).
+- Task 10: runner without `--literal-pathspecs` (F12), grafts gate and `rev-parse --git-common-dir` join (F11).
+- Task 11: P2 empty-tree diff (F12), P3 and P4 unchanged, no flag.
+- Task 12: `./` prefix for `check-ignore`, flag only on the allowance `ls-tree` (F12, F15), no submodule refusal.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T4.AC1 at=artifacts/t4-probe-decisions.md:40 anchor=tests/hooks/test_launch_level_pre_push_probes.py:438-443 chk=n,y,n,n family=probe12-ls-tree-claim fix=state 128 without the flag and exit 0 empty with the flag: the artifact said ls-tree exits 128 with or without the flag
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
