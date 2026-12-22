"""Git-only probes for the committed-path stage of the L2 pre-push hook (issue 1169).

Each test proves one behaviour of the installed git that the design in the
issue 1169 source (section 9, probe table) relies on, before the hook relies on
it. The numbers and names follow that table. A failing assertion names the
fallback from the "If it fails" column, so a failure says what the later tasks
change. Nothing here needs the hook itself.

Every repository is built with real git under a temporary HOME, with the same
isolation as ``Repo.env`` in ``test_launch_level_pre_push.py``: no inherited
``GIT_*`` variable, ``GIT_CONFIG_GLOBAL`` and ``GIT_CONFIG_SYSTEM`` at
``/dev/null``, fixed author and committer names.
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

GIT = "/usr/bin/git"
ZERO40 = "0" * 40
GLOB_RULES = ":(glob)**/.gitignore"  # the rule-file pathspec of the design


def finding(text):
    """Print what a probe observed (visible with ``pytest -s``)."""
    print(f"PROBE-FINDING {text}")


class Sandbox:
    """A temporary HOME plus an isolated git environment."""

    def __init__(self, tmp):
        self.tmp = tmp
        self.home = tmp / "home"
        self.home.mkdir()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(
            HOME=str(self.home),
            GIT_CONFIG_GLOBAL="/dev/null",
            GIT_CONFIG_SYSTEM="/dev/null",
            GIT_CONFIG_NOSYSTEM="1",
            GIT_TERMINAL_PROMPT="0",
            GIT_AUTHOR_NAME="L2 probe",
            GIT_AUTHOR_EMAIL="probe@example.invalid",
            GIT_COMMITTER_NAME="L2 probe",
            GIT_COMMITTER_EMAIL="probe@example.invalid",
        )

    def run(self, *args, cwd=None, input=None, env=None):
        return subprocess.run(
            [str(a) for a in args],
            cwd=cwd,
            env=self.env if env is None else env,
            input=input,
            capture_output=True,
            timeout=30,
        )

    def git(self, repo, *args, input=None, check=True, env=None):
        result = self.run(GIT, "-C", repo, *args, input=input, env=env)
        if check:
            assert result.returncode == 0, (
                f"git {args} failed rc={result.returncode}: {result.stderr!r}"
            )
        return result

    def out(self, repo, *args, **kw):
        return self.git(repo, *args, **kw).stdout.decode().strip()

    def init(self, name="repo"):
        repo = self.tmp / name
        repo.mkdir()
        self.git(repo, "init", "-q", "--initial-branch=main")
        return repo

    def write(self, repo, rel, data):
        path = Path(repo) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else data.encode())

    def commit(self, repo, message, *paths):
        self.git(repo, "add", "-f", "--", *(paths or ["."]))
        self.git(repo, "commit", "-q", "-m", message)
        return self.out(repo, "rev-parse", "HEAD")


@pytest.fixture
def sb(tmp_path):
    return Sandbox(tmp_path)


def records(raw):
    """Split a NUL-terminated byte list into its records (no trailing empty)."""
    if not raw:
        return []
    assert raw.endswith(b"\0"), f"list is not NUL-terminated: {raw!r}"
    return raw[:-1].split(b"\0")


def test_probe_01_probe_git_path_and_discovery(sb):
    fallback = (
        "fallback: derive the git directory without git (read $L2_WT/.git; a "
        "directory is the git directory, a file 'gitdir: <path>' names it) and "
        "pass --git-dir and --work-tree instead of -C (source sections 4 and 9)"
    )
    assert os.access(GIT, os.X_OK), f"/usr/bin/git is not executable; {fallback}"
    main = sb.init("main")
    sb.write(main, "a.txt", "a\n")
    sb.commit(main, "a")
    linked = sb.tmp / "linked"
    sb.git(main, "worktree", "add", "-q", "-b", "wt", linked)
    assert (linked / ".git").is_file(), "linked worktree must have a .git file"
    # Same shape as the hook runner: cleared environment, git called by -C.
    result = sb.run(
        "/usr/bin/env",
        "-i",
        f"HOME={sb.home}",
        "PATH=/usr/bin:/bin",
        "LC_ALL=C",
        "GIT_CONFIG_NOSYSTEM=1",
        GIT,
        "-C",
        linked,
        "rev-parse",
        "--show-toplevel",
        env={},
    )
    finding(f"probe1 rc={result.returncode} out={result.stdout!r}")
    assert result.returncode == 0, (
        f"env -i git -C <linked worktree top> failed rc={result.returncode} "
        f"{result.stderr!r}; {fallback}"
    )
    assert Path(result.stdout.decode().strip()).resolve() == linked.resolve(), (
        f"discovery returned {result.stdout!r}, not the linked worktree; {fallback}"
    )
    common = sb.run(
        "/usr/bin/env", "-i", f"HOME={sb.home}", "PATH=/usr/bin:/bin", GIT,
        "-C", linked, "rev-parse", "--git-common-dir", env={},
    )  # fmt: skip
    assert common.returncode == 0, f"--git-common-dir failed; {fallback}"


def test_probe_03_probe_parent_dir_patterns(sb):
    fallback = (
        "fallback: feed each candidate's leading directories with a trailing "
        "'/' to check-ignore, inside the same 1 MiB cap (source section 5.P6)"
    )
    repo = sb.init()
    sb.write(repo, ".gitignore", "secrets/\nlogs/\n")
    # Nothing else is on disk: neither secrets/ nor logs/ exist.
    result = sb.git(
        repo,
        "check-ignore",
        "--no-index",
        "--stdin",
        "-z",
        input=b"secrets/token.txt\0logs/a.txt\0src/ok.txt\0",
        check=False,
    )
    finding(f"probe3 rc={result.returncode} out={result.stdout!r}")
    assert result.returncode == 0, (
        f"check-ignore exit {result.returncode}, wanted 0 (some path ignored); "
        f"{result.stderr!r}; {fallback}"
    )
    assert records(result.stdout) == [b"secrets/token.txt", b"logs/a.txt"], (
        f"directory-only patterns missed a path below them: {result.stdout!r}; "
        f"{fallback}"
    )


def test_probe_05_probe_combined_diff_filter_a(sb):
    fallback = (
        "fallback: use --diff-merges=combined; if that fails too, --no-merges "
        "plus 'diff-tree --root -c --diff-filter=A' per merge commit, inside "
        "the budget (source section 9, probe 5)"
    )
    repo = sb.init()
    sb.write(repo, "base.txt", "base\n")
    base = sb.commit(repo, "base")
    sb.git(repo, "checkout", "-q", "-b", "side")
    sb.write(repo, "carried.txt", "from parent 2\n")
    side = sb.commit(repo, "side adds carried.txt")
    sb.git(repo, "checkout", "-q", "main")
    sb.write(repo, "main2.txt", "from parent 1\n")
    main2 = sb.commit(repo, "main adds main2.txt")
    sb.git(repo, "merge", "-q", "--no-ff", "--no-commit", "side")
    sb.write(repo, "evil.txt", "only the merge adds this\n")  # the evil merge
    sb.git(repo, "add", "-f", "evil.txt")
    sb.git(repo, "commit", "-q", "-m", "evil merge")
    merge = sb.out(repo, "rev-parse", "HEAD")
    log = (
        "log", "-c", "--no-renames", "--diff-filter=A", "--format=",
        "--name-only", "-z",
    )  # fmt: skip
    # Push whose remote already holds both parents: only the merge is new.
    result = sb.git(repo, *log, merge, f"^{main2}", f"^{side}", check=False)
    finding(f"probe5 merge-only rc={result.returncode} out={result.stdout!r}")
    assert result.returncode == 0, f"log failed: {result.stderr!r}; {fallback}"
    got = [r for r in records(result.stdout) if r]
    assert got == [b"evil.txt"], (
        f"combined add filter gave {got!r}; wanted exactly [evil.txt] (not "
        f"carried.txt from parent 2, not main2.txt from parent 1); {fallback}"
    )
    # Whole range against the base: all three adds appear once each.
    full = sb.git(repo, *log, merge, f"^{base}", check=False)
    names = sorted(r for r in records(full.stdout) if r)
    assert names == [b"carried.txt", b"evil.txt", b"main2.txt"], (
        f"range against the base listed {names!r}; {fallback}"
    )


def test_probe_06_probe_log_z_empty_records(sb):
    fallback = (
        "fallback: drop empty records before calling check-ignore (already "
        "designed, source section 5.P5)"
    )
    repo = sb.init()
    sb.write(repo, "a.txt", "a\n")
    sb.write(repo, "b.txt", "b\n")
    sb.commit(repo, "c1 adds a and b")
    sb.write(repo, "c.txt", "c\n")
    sb.commit(repo, "c2 adds c")
    sb.write(repo, "a.txt", "a changed\n")
    sb.commit(repo, "c3 adds nothing")
    sb.write(repo, "d.txt", "d\n")
    sb.commit(repo, "c4 adds d")
    head = sb.out(repo, "rev-parse", "HEAD")
    result = sb.git(
        repo, "log", "-c", "--no-renames", "--diff-filter=A", "--format=",
        "--name-only", "-z", head, check=False,
    )  # fmt: skip
    raw = result.stdout
    finding(f"probe6 raw log -z --format= bytes: {raw!r}")
    assert result.returncode == 0, f"log failed: {result.stderr!r}"
    # Observed on git 2.47.3: the path groups of consecutive commits follow each
    # other with no empty record between them (c3, which adds nothing, leaves
    # no trace either). The design expected possible empty records and drops
    # them anyway, so the stage is correct either way; this pins the real bytes.
    assert raw == b"d.txt\0c.txt\0a.txt\0b.txt\0", (
        f"log -z --format= bytes are {raw!r}; expected (observed) one NUL after "
        f"each path and no empty record between commits; {fallback}"
    )
    assert b"\0\0" not in raw, f"empty record found in {raw!r}; {fallback}"
    # What check-ignore does with an empty path inside a -z list.
    sb.write(repo, ".gitignore", "*.log\n")
    empty = sb.git(
        repo, "check-ignore", "--no-index", "--stdin", "-z",
        input=b"a.log\0\0b.log\0", check=False,
    )  # fmt: skip
    finding(
        f"probe6 check-ignore with empty record rc={empty.returncode} "
        f"out={empty.stdout!r} err={empty.stderr!r}"
    )
    assert empty.returncode == 128, (
        f"check-ignore with an empty path exited {empty.returncode} out="
        f"{empty.stdout!r}, wanted 128 (fatal); {fallback}"
    )


def test_probe_07_probe_check_ignore_exit_codes(sb):
    fallback = (
        "fallback: rewrite the verdict table of source section 5.P6 to the "
        "real statuses and call check-ignore only with a non-empty list "
        "(already designed)"
    )
    repo = sb.init()
    sb.write(repo, ".gitignore", "*.log\n")
    ci = ("check-ignore", "--no-index", "--stdin", "-z")
    hit = sb.git(repo, *ci, input=b"a.log\0", check=False)
    miss = sb.git(repo, *ci, input=b"a.txt\0", check=False)
    outside = sb.git(repo, *ci, input=b"/etc/passwd\0", check=False)
    empty = sb.git(repo, *ci, input=b"", check=False)
    finding(
        f"probe7 hit={hit.returncode} miss={miss.returncode} "
        f"outside={outside.returncode} empty-stdin={empty.returncode} "
        f"empty-out={empty.stdout!r} empty-err={empty.stderr!r}"
    )
    assert hit.returncode == 0 and records(hit.stdout) == [b"a.log"], (
        f"ignored path: rc={hit.returncode} out={hit.stdout!r}; {fallback}"
    )
    assert miss.returncode == 1 and miss.stdout == b"", (
        f"no ignored path: rc={miss.returncode} out={miss.stdout!r}; {fallback}"
    )
    assert outside.returncode == 128, (
        f"path outside the repository: rc={outside.returncode}; {fallback}"
    )
    assert empty.returncode == 1 and empty.stdout == b"", (
        f"empty stdin: rc={empty.returncode} out={empty.stdout!r}; {fallback}"
    )


def _rule_commit(sb, label, change):
    """Return (base, tip) of a commit that applies ``change(repo)`` to a base."""
    repo = sb.init(f"r8-{label}")
    sb.write(repo, ".gitignore", "a\nb\n")
    sb.write(repo, "sub/.gitignore", "x\n")
    sb.write(repo, "bin/.gitignore", b"p\x00q\n")
    sb.write(repo, "other.txt", "o\n")
    base = sb.commit(repo, "base")
    change(repo)
    sb.git(repo, "add", "-A", "-f")
    sb.git(repo, "commit", "-q", "-m", label)
    return repo, base, sb.out(repo, "rev-parse", "HEAD")


def test_probe_08_probe_diff_u0_shape(sb):
    fallback = (
        "fallback: refuse any rule-file change on update records too, as the "
        "new-ref rule does (source section 9, probe 8)"
    )
    cases = {
        "removed": lambda r: sb.write(r, ".gitignore", "a\n"),
        "negation": lambda r: sb.write(r, ".gitignore", "a\nb\n!keep.env\n"),
        "added": lambda r: sb.write(r, ".gitignore", "a\nb\nc\n"),
        "deleted": lambda r: (r / "sub/.gitignore").unlink(),
        "binary": lambda r: sb.write(r, "bin/.gitignore", b"p\x00q\x00r\n"),
        "created": lambda r: sb.write(r, "new/.gitignore", "n\n"),
    }
    seen = {}
    for label, change in cases.items():
        repo, base, tip = _rule_commit(sb, label, change)
        raw = sb.git(
            repo, "diff", "--raw", "-z", "--no-renames", base, tip, "--", GLOB_RULES
        ).stdout
        parts = raw.split(b"\0")[:-1]
        # raw -z: ":<meta> <letter>" NUL path NUL, repeated
        letters = [parts[i].split()[-1].decode() for i in range(0, len(parts), 2)]
        paths = [parts[i].decode() for i in range(1, len(parts), 2)]
        text = sb.git(
            repo, "diff", "-U0", "--no-renames", base, tip, "--", GLOB_RULES
        ).stdout.decode()
        lines = text.splitlines()
        hunk = [x for x in lines if x[:1] in "+-" and not x.startswith(("+++", "---"))]
        seen[label] = (letters, paths, hunk, text)
        finding(f"probe8 {label}: letters={letters} paths={paths} hunk={hunk}")
    assert seen["removed"][0] == ["M"] and "-b" in seen["removed"][2], (
        f"removed line: {seen['removed'][:3]}; {fallback}"
    )
    assert seen["negation"][0] == ["M"] and "+!keep.env" in seen["negation"][2], (
        f"added '!' line: {seen['negation'][:3]}; {fallback}"
    )
    assert seen["added"][0] == ["M"] and seen["added"][2] == ["+c"], (
        f"plain added line must show only '+c' and no '-' line: "
        f"{seen['added'][:3]}; {fallback}"
    )
    assert seen["deleted"][0] == ["D"] and seen["deleted"][1] == ["sub/.gitignore"], (
        f"deleted rule file: {seen['deleted'][:3]}; {fallback}"
    )
    assert seen["created"][0] == ["A"] and seen["created"][1] == ["new/.gitignore"], (
        f"created rule file: {seen['created'][:3]}; {fallback}"
    )
    assert seen["binary"][0] == ["M"] and "Binary files" in seen["binary"][3], (
        f"binary rule file must show a 'Binary files ... differ' line: "
        f"{seen['binary'][3]!r}; {fallback}"
    )


def test_probe_09_probe_untracked_rules_listing(sb):
    fallback = (
        "fallback: list with -o only and drop files whose directory "
        "check-ignore --no-index reports ignored (directory path with a "
        "trailing '/') (source section 9, probe 9)"
    )
    repo = sb.init()
    # As the repository's own .gitignore line 280: the tool folder is excluded
    # from the root, so git does not read the inner .gitignore.
    sb.write(repo, ".gitignore", ".codegraph/\n")
    sb.commit(repo, "root rules", ".gitignore")
    sb.write(repo, ".codegraph/.gitignore", "*\n!.gitignore\n")
    sb.write(repo, ".codegraph/index.db", "db\n")
    sb.write(repo, "sub/.gitignore", "scratch\n")
    listing = ("ls-files", "-z", "-o", "--exclude-standard", "--", GLOB_RULES)
    result = sb.git(repo, *listing, check=False)
    finding(f"probe9 rc={result.returncode} out={result.stdout!r}")
    assert result.returncode == 0, f"ls-files failed: {result.stderr!r}; {fallback}"
    assert records(result.stdout) == [b"sub/.gitignore"], (
        f"expected only sub/.gitignore, got {result.stdout!r}; {fallback}"
    )
    # Control: without --exclude-standard the tool folder's file is listed, so
    # the omission above is the root exclude at work.
    raw = sb.git(repo, "ls-files", "-z", "-o", "--", GLOB_RULES).stdout
    assert b".codegraph/.gitignore" in records(raw), (
        f"control without --exclude-standard lacks the tool file: {raw!r}"
    )


def test_probe_12_probe_glob_magic_with_literal_pathspecs(sb):
    fallback = (
        "fallback: rule-file calls (ls-tree, diff, log, ls-files with "
        "':(glob)**/.gitignore') run without --literal-pathspecs (source "
        "sections 4 and 9)"
    )
    repo = sb.init()
    sb.write(repo, "base.txt", "x\n")
    first = sb.commit(repo, "base")
    sb.write(repo, ".gitignore", "a\n")
    sb.write(repo, "sub/deep/.gitignore", "b\n")
    sb.write(repo, "sub/other.txt", "o\n")
    tip = sb.commit(repo, "rules")
    sb.write(repo, "untracked/.gitignore", "u\n")
    tracked = [b".gitignore", b"sub/deep/.gitignore"]
    # Every command shape of the design that carries the rule-file pathspec:
    # (label, git arguments, expected sorted records).
    shapes = [
        ("ls-tree (P2)", ["ls-tree", "-r", "-z", "--name-only", tip], tracked),
        (
            "diff (P3)",
            ["diff", "--name-only", "-z", "--no-renames", first, tip],
            tracked,
        ),
        (
            "log --name-only (P3 new ref)",
            ["log", "--name-only", "-z", "--no-renames", "--format=", "-c", tip],
            tracked,
        ),
        (
            "ls-files -o (P4)",
            ["ls-files", "-z", "-o", "--exclude-standard"],
            [b"untracked/.gitignore"],
        ),
    ]
    table, failures = [], []
    for label, args, want in shapes:
        plain = sb.run(GIT, "-C", repo, *args, "--", GLOB_RULES)
        lit = sb.run(GIT, "--literal-pathspecs", "-C", repo, *args, "--", GLOB_RULES)
        table.append(
            f"{label}: without flag rc={plain.returncode} out={plain.stdout!r} "
            f"err={plain.stderr.decode().strip()!r}; with flag rc={lit.returncode} "
            f"out={lit.stdout!r} err={lit.stderr.decode().strip()!r}"
        )
        # Real behaviour (git 2.47.3), asserted below: with the flag every shape
        # exits 0 and lists nothing (':(glob)...' becomes a literal name that no
        # file has); without it ls-tree rejects 'glob' magic (128) and the other
        # three list the rule files. The design expected the listing in both.
        with_flag_silent = lit.returncode == 0 and lit.stdout == b""
        plain_ok = (
            plain.returncode == 128 and plain.stdout == b""
            if label.startswith("ls-tree")
            else plain.returncode == 0 and sorted(records(plain.stdout)) == want
        )
        if not (with_flag_silent and plain_ok):
            failures.append(label)
    finding("probe12 " + " | ".join(table))
    assert not failures, (
        f"real behaviour changed for {failures}; the design expected ':(glob)' to "
        f"list the rule files under --literal-pathspecs (it matches nothing there); "
        f"observed: {' | '.join(table)}; {fallback}"
    )


def test_probe_17_probe_ls_tree_exact_entry(sb):
    fallback = (
        "fallback: verify name and type in the hook (already designed) and "
        "add a per-path ls-tree call (source section 9, probe 17)"
    )
    repo = sb.init()
    sb.write(repo, "a.txt", "a\n")
    sb.write(repo, "dir/b.txt", "b\n")
    sb.write(repo, "dir/b.txt.bak", "bak\n")
    sb.write(repo, "dir/sub/c.txt", "c\n")
    tip = sb.commit(repo, "tree")
    blob = sb.out(repo, "rev-parse", f"{tip}:dir/b.txt")
    result = sb.run(
        GIT, "--literal-pathspecs", "-C", repo,
        "ls-tree", "-r", "-z", tip, "--", "dir/b.txt", "dir/missing.txt", "dir/sub",
    )  # fmt: skip
    finding(f"probe17 rc={result.returncode} out={result.stdout!r}")
    assert result.returncode == 0, f"ls-tree failed: {result.stderr!r}; {fallback}"
    entries = {}
    for rec in records(result.stdout):
        meta, name = rec.split(b"\t", 1)
        mode, kind, oid = meta.decode().split()
        entries[name.decode()] = (kind, oid)
    # dir/sub is a directory pathspec: -r lists the blobs below it, never a
    # 'tree' entry; the hook therefore also checks name equality.
    assert entries.get("dir/b.txt") == ("blob", blob), (
        f"named blob not listed exactly: {entries}; {fallback}"
    )
    assert all(kind == "blob" for kind, _ in entries.values()), (
        f"a non-blob (directory) entry was listed: {entries}; {fallback}"
    )
    assert "dir/b.txt.bak" not in entries and "dir" not in entries, (
        f"a prefix or sibling entry was listed: {entries}; {fallback}"
    )
    # Exact-name-only request returns exactly one record.
    one = sb.run(
        GIT, "--literal-pathspecs", "-C", repo,
        "ls-tree", "-r", "-z", tip, "--", "dir/b.txt",
    )  # fmt: skip
    assert len(records(one.stdout)) == 1, (
        f"one named blob must give one record: {one.stdout!r}; {fallback}"
    )


def test_probe_18_probe_cat_file_batch_check_missing(sb):
    fallback = (
        "fallback: map the real output and status of cat-file --batch-check "
        "in l2_objects (source section 9, probe 18)"
    )
    repo = sb.init()
    sb.write(repo, "a.txt", "a\n")
    real = sb.commit(repo, "a")
    absent = "a" * 40
    result = sb.git(
        repo, "cat-file", "--batch-check",
        input=f"{real}\n{absent}\n".encode(), check=False,
    )  # fmt: skip
    finding(f"probe18 rc={result.returncode} out={result.stdout!r}")
    assert result.returncode == 0, (
        f"cat-file --batch-check exited {result.returncode} for an absent "
        f"object, wanted 0; {fallback}"
    )
    lines = result.stdout.decode().splitlines()
    assert lines[0].startswith(f"{real} commit "), f"real object: {lines}; {fallback}"
    assert lines[1] == f"{absent} missing", (
        f"absent object line is {lines[1:]!r}, wanted '{absent} missing'; {fallback}"
    )


BASH = "/bin/bash"
# Read snippet of the design (source section 5.P5): CHILD is replaced by the
# command. Run with the hook's own interpreter flags (shebang '#!/bin/bash -p').
READ_SNIPPET = r"""
set -f
LC_ALL=C
export LC_ALL
exec {fd}< <(CHILD)
pid=$!
mapfile -d '' -t arr <&"$fd"
wait "$pid"
st=$?
exec {fd}<&-
printf 'ST=%s N=%s FLAGS=%s\n' "$st" "${#arr[@]}" "$-"
if ((${#arr[@]})); then printf '%s\0' "${arr[@]}"; fi
"""


def read_snippet(sb, child):
    """Run READ_SNIPPET under ``bash -p``; return (status, count, flags, records)."""
    script = READ_SNIPPET.replace("CHILD", child)
    result = sb.run(BASH, "-p", "-c", script)
    assert result.returncode == 0, f"snippet failed: {result.stderr!r}"
    head, _, body = result.stdout.partition(b"\n")
    fields = dict(f.split("=", 1) for f in head.decode().split())
    return int(fields["ST"]), int(fields["N"]), fields["FLAGS"], records(body)


def test_probe_04_probe_procsub_wait_mapfile(sb):
    fallback = (
        "fallback: stage the output through a bash variable per call with an "
        "explicit marker the data cannot contain (source section 9, probe 4)"
    )
    big_child = (
        "pad=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx; i=0; "
        'while ((i<2500)); do printf \'record-%05d-%s\\0\' "$i" "$pad"; '
        "i=$((i+1)); done"
    )
    big = [f"record-{i:05d}-{'x' * 30}".encode() for i in range(2500)]
    assert sum(len(r) + 1 for r in big) > 64 * 1024
    cases = {
        "exit 0": (
            "printf 'one\\0two words\\0new\\nline\\0'",
            0,
            [b"one", b"two words", b"new\nline"],
        ),
        "exit 3 after output": ("printf 'x\\0y\\0'; exit 3", 3, [b"x", b"y"]),
        "over 64 KiB": (big_child, 0, big),
    }
    for label, (child, want_status, want_records) in cases.items():
        status, count, flags, got = read_snippet(sb, child)
        finding(f"probe4 {label}: status={status} count={count} flags={flags}")
        assert "p" in flags and "f" in flags, (
            f"{label}: snippet ran without -p or set -f (flags {flags!r}); {fallback}"
        )
        assert status == want_status, (
            f"{label}: wait returned {status}, wanted {want_status}; {fallback}"
        )
        assert count == len(want_records) and got == want_records, (
            f"{label}: mapfile read {count} records, wanted {len(want_records)}; "
            f"{fallback}"
        )


def test_probe_10_probe_lower_precedence_cannot_unignore(sb):
    fallback = (
        "fallback: an isolated rule-source design (named residual today; source "
        "section 9, probe 10)"
    )
    ci = ("check-ignore", "--no-index", "--stdin", "-z")
    global_file = sb.home / "global-excludes"
    cfg = ("-c", f"core.excludesFile={global_file}")
    setups = {
        "info/exclude": (True, False),
        "global excludes": (False, True),
        "both": (True, True),
    }
    for label, (use_info, use_global) in setups.items():
        repo = sb.init(f"r10-{label.replace('/', '-').replace(' ', '-')}")
        sb.write(repo, ".gitignore", ".env\n")
        sb.write(repo, ".git/info/exclude", "!.env\n" if use_info else "")
        global_file.write_text("!.env\n" if use_global else "")
        result = sb.git(repo, *cfg, *ci, input=b".env\0", check=False)
        finding(f"probe10 {label}: rc={result.returncode} out={result.stdout!r}")
        assert result.returncode == 0 and records(result.stdout) == [b".env"], (
            f"'!.env' in {label} undid the repository .gitignore: rc="
            f"{result.returncode} out={result.stdout!r}; {fallback}"
        )
    # Control: the same '!' line in the higher-precedence .gitignore does undo.
    repo = sb.init("r10-control")
    sb.write(repo, ".gitignore", "!.env\n")
    sb.write(repo, ".git/info/exclude", ".env\n")
    global_file.write_text("")
    control = sb.git(repo, *cfg, *ci, input=b".env\0", check=False)
    finding(f"probe10 control rc={control.returncode} out={control.stdout!r}")
    assert control.returncode == 1, (
        f"control (rule in info/exclude, '!' in .gitignore) exited "
        f"{control.returncode}; the probe would not detect precedence"
    )


def test_probe_11_probe_grafts_and_replace(sb):
    fallback = (
        "fallback: refuse when info/grafts exists in the common git directory "
        "(source section 9, probe 11)"
    )
    no_replace = dict(sb.env, GIT_NO_REPLACE_OBJECTS="1")
    subjects = ("log", "--format=%s", "main")

    def log(repo, env=None):
        return sb.out(repo, *subjects, env=env).splitlines()

    # Replace ref: a root commit "substitute" stands in for the real tip.
    repo = sb.init("r11-replace")
    sb.write(repo, "a.txt", "a\n")
    sb.commit(repo, "first")
    sb.write(repo, "a.txt", "a2\n")
    real = sb.commit(repo, "second")
    tree = sb.out(repo, "rev-parse", f"{real}^{{tree}}")
    sub = sb.out(repo, "commit-tree", tree, "-m", "substitute")
    sb.git(repo, "replace", real, sub)
    replaced = log(repo)
    ignored = log(repo, env=no_replace)
    finding(f"probe11 replace: default={replaced} with-env={ignored}")
    assert replaced == ["substitute"], f"control: replace ref not applied: {replaced}"
    # Push (no env, the harder case, and with env): the real object arrives and
    # no replace ref travels.
    pushed = []
    for label, env in (("default", None), ("env", no_replace)):
        bare = sb.tmp / f"r11-{label}.git"
        sb.run(GIT, "init", "-q", "--bare", bare)
        sb.git(repo, "push", "-q", str(bare), "main", env=env)
        has_real = sb.git(bare, "cat-file", "-e", real, check=False).returncode == 0
        refs = sb.out(bare, "for-each-ref", "refs/replace")
        subj = sb.out(bare, "log", "--format=%s", "main").splitlines()
        pushed.append((label, has_real, refs, subj))
    finding(f"probe11 push: {pushed}")
    # Grafts: the tip skips its parent through .git/info/grafts.
    grepo = sb.init("r11-grafts")
    oids = []
    for name in ("c1", "c2", "c3"):
        sb.write(grepo, f"{name}.txt", f"{name}\n")
        oids.append(sb.commit(grepo, name))
    sb.write(grepo, ".git/info/grafts", f"{oids[2]} {oids[0]}\n")
    grafted = log(grepo)
    graft_env = log(grepo, env=no_replace)
    finding(f"probe11 grafts: default={grafted} with-env={graft_env}")
    assert grafted == ["c3", "c1"], f"control: graft not applied: {grafted}"
    assert ignored == ["second", "first"], (
        f"GIT_NO_REPLACE_OBJECTS=1 did not ignore the replace ref: {ignored}; "
        f"{fallback}"
    )
    for label, has_real, refs, subj in pushed:
        assert has_real and refs == "" and subj == ["second", "first"], (
            f"push ({label}) did not send the real object alone: has_real="
            f"{has_real} replace refs={refs!r} log={subj}; {fallback}"
        )
    # Real behaviour (git 2.47.3): the variable leaves info/grafts in force; the
    # design expected ["c3", "c2", "c1"]. Hence the fallback: refuse when the file
    # exists. The file sits in the COMMON git directory, so a linked worktree is
    # affected too, and 'rev-parse --git-common-dir' is relative in a main
    # worktree and absolute in a linked one (join it with the worktree path).
    assert graft_env == ["c3", "c1"] == grafted, (
        f"GIT_NO_REPLACE_OBJECTS=1 changed the grafted log to {graft_env} "
        f"(default {grafted}); the design expected it to disable info/grafts "
        f"(['c3', 'c2', 'c1']); {fallback}"
    )
    linked = sb.tmp / "r11-linked"
    sb.git(grepo, "worktree", "add", "-q", "-b", "wt11", linked, oids[2])
    common = sb.out(linked, "rev-parse", "--git-common-dir")
    assert (linked / common / "info" / "grafts").is_file(), common
    assert sb.out(linked, "log", "--format=%s", "HEAD").splitlines() == ["c3", "c1"], (
        f"a linked worktree does not apply the common info/grafts; {fallback}"
    )
    main_common = sb.out(grepo, "rev-parse", "--git-common-dir")
    quiet = dict(sb.env, GIT_GRAFT_FILE="/dev/null")  # an alternative, not adopted
    quieted = log(grepo, env=quiet)
    finding(
        f"probe11 common dir main={main_common!r} linked={common!r} GIT_GRAFT_FILE={quieted}"
    )
    assert quieted == ["c3", "c2", "c1"], f"GIT_GRAFT_FILE=/dev/null gave {quieted}"


def test_probe_13_probe_lazy_fetch_env(sb):
    fallback = (
        "fallback: a partial clone refuses (missing objects); record the "
        "over-block (source section 9, probe 13)"
    )
    src = sb.init("r13-src")
    sb.write(src, "big.txt", "payload that a blob:none clone leaves behind\n")
    sb.commit(src, "c")
    blob = sb.out(src, "rev-parse", "HEAD:big.txt")
    sb.git(src, "config", "uploadpack.allowFilter", "true")
    sb.git(src, "config", "uploadpack.allowAnySHA1InWant", "true")
    dst = sb.tmp / "r13-dst"
    sb.git(
        sb.tmp, "clone", "-q", "--no-checkout", "--filter=blob:none",
        f"file://{src}", dst,
    )  # fmt: skip
    missing = sb.out(dst, "rev-list", "--objects", "--all", "--missing=print")
    assert f"?{blob}" in missing.splitlines(), (
        f"setup: the clone is not partial, missing list: {missing!r}"
    )
    flag = sb.git(dst, "--no-lazy-fetch", "version", check=False)
    no_fetch = dict(sb.env, GIT_NO_LAZY_FETCH="1")
    held = sb.git(dst, "cat-file", "-p", blob, env=no_fetch, check=False)
    still = sb.out(dst, "rev-list", "--objects", "--all", "--missing=print")
    finding(
        f"probe13 --no-lazy-fetch rc={flag.returncode}; with env cat-file "
        f"rc={held.returncode} err={held.stderr!r} still-missing="
        f"{f'?{blob}' in still.splitlines()}"
    )
    assert held.returncode != 0 and f"?{blob}" in still.splitlines(), (
        f"GIT_NO_LAZY_FETCH=1 did not stop the fetch of a missing blob: rc="
        f"{held.returncode} out={held.stdout!r}; {fallback}"
    )
    # Control: without the variable the same read fetches the blob.
    fetched = sb.git(dst, "cat-file", "-p", blob, check=False)
    finding(f"probe13 control rc={fetched.returncode}")
    assert fetched.returncode == 0 and b"payload" in fetched.stdout, (
        f"control: the blob was not lazy-fetched without the variable "
        f"(rc={fetched.returncode} err={fetched.stderr!r}), so the probe above "
        f"proves nothing; {fallback}"
    )


def test_probe_14_probe_seconds_import(sb):
    fallback = (
        "fallback: none needed; the stage sets SECONDS=0 either way (source "
        "section 9, probe 14)"
    )
    env = dict(sb.env, SECONDS="-100000")
    first = sb.run(BASH, "-p", "-c", 'printf "%s" "$SECONDS"', env=env)
    second = sb.run(BASH, "-p", "-c", 'SECONDS=0; printf "%s" "$SECONDS"', env=env)
    finding(f"probe14 imported={first.stdout!r} after SECONDS=0: {second.stdout!r}")
    imported = int(first.stdout)
    assert -100000 <= imported <= -99990, (
        f"bash -p did not import SECONDS=-100000 from the environment (printed "
        f"{imported}); {fallback}"
    )
    assert 0 <= int(second.stdout) <= 5, (
        f"SECONDS=0 did not reset the counter (printed {second.stdout!r}); {fallback}"
    )


def test_probe_15_probe_symlink_submodule_candidates(sb):
    fallback = (
        "fallback: none; status 128 stays L2-PATHS-UNKNOWN (source section 9, probe 15)"
    )
    lit = ("--literal-pathspecs",)
    ci = ("check-ignore", "--no-index", "--stdin", "-z")
    repo = sb.init("r15")
    sb.write(repo, ".gitignore", "*.log\n")
    sb.write(repo, "real/f.txt", "f\n")
    os.symlink("real", repo / "link")
    sb.commit(repo, "base")
    # The symlink and submodule calls run without --literal-pathspecs so that
    # status 128 can only come from the candidate; the clean control proves it.
    clean = sb.git(repo, *ci, input=b"a.log\0real/f.txt\0", check=False)
    assert clean.returncode == 0 and records(clean.stdout) == [b"a.log"], (
        f"control: a clean list gave rc={clean.returncode} out={clean.stdout!r} "
        f"err={clean.stderr!r}; {fallback}"
    )
    below = sb.git(repo, *ci, input=b"a.log\0link/f.txt\0", check=False)
    finding(
        f"probe15 symlink rc={below.returncode} out={below.stdout!r} "
        f"err={below.stderr!r}"
    )
    assert below.returncode == 128, (
        f"candidate below a symlinked folder gave rc={below.returncode} "
        f"out={below.stdout!r}, wanted 128; {fallback}"
    )
    subsrc = sb.init("r15-subsrc")
    sb.write(subsrc, "s.txt", "s\n")
    sb.commit(subsrc, "sub")
    sb.git(  # file transport is allowed for this setup command only
        repo, "-c", "protocol.file.allow=always", "submodule", "add", "-q",
        str(subsrc), "sm",
    )  # fmt: skip
    sb.git(repo, "commit", "-q", "-m", "add submodule")
    inside = sb.git(repo, *ci, input=b"a.log\0sm/s.txt\0", check=False)
    finding(
        f"probe15 submodule rc={inside.returncode} out={inside.stdout!r} "
        f"err={inside.stderr!r}"
    )
    # Real behaviour (git 2.47.3): a path inside a submodule is an ordinary path
    # for check-ignore (no 128): reported when a rule matches, silent otherwise.
    # The design expected 128. 'log --diff-filter=A' never lists such a path, only
    # the gitlink (and '.gitmodules'), so the case cannot reach check-ignore.
    assert inside.returncode == 0 and records(inside.stdout) == [b"a.log"], (
        f"candidate inside a submodule gave rc={inside.returncode} "
        f"out={inside.stdout!r} err={inside.stderr!r}; the design expected 128 "
        f"(L2-PATHS-UNKNOWN); the observed 0 is a plain verdict; {fallback}"
    )
    sm_log = sb.git(repo, *ci, input=b"sm/x.log\0", check=False)
    assert sm_log.returncode == 0 and records(sm_log.stdout) == [b"sm/x.log"], sm_log
    shutil.rmtree(
        repo / "sm"
    )  # an unpopulated submodule folder gives the same verdicts
    bare = sb.git(repo, *ci, input=b"sm/x.log\0sm/s.txt\0", check=False)
    assert bare.returncode == 0 and records(bare.stdout) == [b"sm/x.log"], bare
    sb.write(repo, ".gitignore", "*.log\nsmig\n")
    sb.git(repo, "update-index", "--add", "--cacheinfo", f"160000,{'1' * 40},smig")
    sb.git(repo, "commit", "-q", "-m", "ignored gitlink")
    added = sb.git(
        repo, "log", "-c", "--no-renames", "--diff-filter=A", "--format=",
        "--name-only", "-z", "HEAD", "--not", "HEAD~2",
    )  # fmt: skip
    got = sorted(r for r in records(added.stdout) if r)
    assert got == [b".gitmodules", b"sm", b"smig"], f"log lists {got}"
    gitlink = sb.git(repo, *ci, input=b"smig\0", check=False)
    assert records(gitlink.stdout) == [b"smig"], f"gitlink path verdict {gitlink}"
    # Names that start with ':' (observed): WITHOUT the flag check-ignore reads
    # ':weird.log' and ':(top)a.log' as pathspecs (the ':' is magic, not part of
    # the name; see the supplement), ':!x.log' (exclude magic) is fatal; WITH the
    # flag every call is fatal, even for a plain name. The design expected the
    # flag to make the three names literal.
    seen = {}
    for name in (b":weird.log", b":(top)a.log", b":!x.log"):
        one = name + b"\0"  # one call per name, so each error is attributed
        plain = sb.git(repo, *ci, input=one, check=False)
        single = sb.git(repo, *lit, *ci, input=one, check=False)
        seen[name] = (plain.returncode, plain.stdout, single.returncode)
        finding(
            f"probe15 colon name {name!r}: without flag rc={plain.returncode} "
            f"out={plain.stdout!r} err={plain.stderr!r}; with flag "
            f"rc={single.returncode} out={single.stdout!r} err={single.stderr!r}"
        )
    literal = sb.git(repo, *lit, *ci, input=b"a.log\0", check=False)
    finding(
        f"probe15 plain 'a.log' under --literal-pathspecs: rc={literal.returncode} "
        f"out={literal.stdout!r} err={literal.stderr!r}"
    )
    assert seen == {
        b":weird.log": (0, b":weird.log\0", 128),
        b":(top)a.log": (0, b":(top)a.log\0", 128),
        b":!x.log": (128, b"", 128),
    }, (
        f"':'-names: {seen}; the design expected 0 and all three listed under "
        f"--literal-pathspecs; {fallback}"
    )
    assert literal.returncode == 128 and b"'literal'" in literal.stderr, (
        f"check-ignore under --literal-pathspecs, plain name: rc={literal.returncode} "
        f"err={literal.stderr!r}; {fallback}"
    )


def test_probe_15_supplement_colon_names_with_dot_slash_prefix(sb):
    fallback = (
        "fallback: feed check-ignore every candidate as './<path>' (never the "
        "flag), read the verdict from the printed './<path>' and strip exactly "
        "one leading './' to get the path back"
    )
    ci = ("check-ignore", "--no-index", "--stdin", "-z")
    repo = sb.init("r15s")
    sb.write(repo, ".gitignore", ":*.key\n*.log\n/anch.txt\nsecrets/\n")
    sb.write(repo, "sub/.gitignore", "n.txt\n")
    sb.write(repo, ":weird.key", "k\n")
    # Git itself: the file ':weird.key' is ignored by the rule ':*.key'.
    ignored = sb.out(
        repo, "status", "--porcelain", "--ignored", "-z", "--", "./:weird.key"
    )
    assert ignored.rstrip("\0") == "!! :weird.key", f"not ignored: {ignored!r}"
    verdict = {}
    for name in (":weird.key", ":(top)zz.key", ":!x.log", ":weird.log"):
        for prefix in ("", "./"):
            one = (prefix + name).encode() + b"\0"
            res = sb.git(repo, *ci, input=one, check=False)
            verdict[prefix + name] = (res.returncode, records(res.stdout))
    finding(f"probe15s colon names: {verdict}")
    # Unprefixed: the ':' is eaten as magic, so a name git DOES ignore is passed
    # (under-block) or the call is fatal. Prefixed: the whole name is the path.
    assert verdict[":weird.key"] == (1, []), f"{verdict}; {fallback}"
    assert verdict[":(top)zz.key"] == (1, []), f"{verdict}; {fallback}"
    assert verdict[":!x.log"][0] == 128, f"{verdict}; {fallback}"
    for name in (":weird.key", ":(top)zz.key", ":!x.log", ":weird.log"):
        assert verdict["./" + name] == (0, [b"./" + name.encode()]), (
            f"{name!r} with './' gave {verdict['./' + name]}; {fallback}"
        )
    # The prefix keeps the other rules working and maps back by stripping './'.
    paths = [b"a.log", b"anch.txt", b"secrets/t.txt", b"sub/n.txt", b"sub/ok.txt"]
    bare = sb.git(repo, *ci, input=b"\0".join(paths) + b"\0", check=False)
    pre = sb.git(
        repo, *ci, input=b"\0".join(b"./" + p for p in paths) + b"\0", check=False
    )
    assert pre.returncode == 0 and [r[2:] for r in records(pre.stdout)] == paths[:4], (
        f"prefixed batch: {pre}; {fallback}"
    )
    assert records(bare.stdout) == paths[:4], f"unprefixed batch: {bare}; {fallback}"


def test_probe_12_supplement_literal_pathspecs_per_command(sb):
    fallback = (
        "fallback: the runner passes --literal-pathspecs only on the ls-tree "
        "allowance call (P6), never on check-ignore, and runs the constant "
        "':(glob)**/.gitignore' calls without it"
    )
    lit = ("--literal-pathspecs",)
    repo = sb.init("r12s")
    sb.write(repo, "dir/b.txt", "b\n")
    sb.write(repo, ":weird.log", "w\n")
    first = sb.commit(repo, "c1")
    sb.write(repo, "e.txt", "e\n")
    tip = sb.commit(repo, "c2")
    log = (
        "log",
        "-c",
        "--no-renames",
        "--diff-filter=A",
        "--format=",
        "--name-only",
        "-z",
    )
    shapes = {
        "cat-file --batch-check": (["cat-file", "--batch-check"], f"{tip}\n".encode()),
        "ls-tree": (["ls-tree", "-r", "-z", tip, "--", "dir/b.txt"], None),
        "diff --raw": (["diff", "--raw", "-z", "--no-renames", first, tip], None),
        "diff -U0": (["diff", "-U0", "--no-renames", first, tip, "--", "e.txt"], None),
        "log": ([*log, tip, f"^{first}"], None),
        "ls-files -o": (["ls-files", "-z", "-o", "--exclude-standard"], None),
        "hash-object": (["hash-object", "--no-filters", "--", "dir/b.txt"], None),
        "rev-parse": (["rev-parse", "--git-common-dir"], None),
        "check-ignore": (["check-ignore", "--no-index", "--stdin", "-z"], b"a.log\0"),
    }
    status = {}
    for label, (args, data) in shapes.items():
        plain = sb.run(GIT, "-C", repo, *args, input=data)
        flagged = sb.run(GIT, *lit, "-C", repo, *args, input=data)
        status[label] = (plain.returncode, flagged.returncode)
        finding(
            f"probe12s {label}: plain rc={plain.returncode} flag rc={flagged.returncode}"
        )
        if label == "check-ignore":
            assert flagged.returncode == 128 and b"'literal'" in flagged.stderr, (
                f"check-ignore under --literal-pathspecs: rc={flagged.returncode} "
                f"err={flagged.stderr!r}; {fallback}"
            )
            env = dict(
                sb.env, GIT_LITERAL_PATHSPECS="1"
            )  # the variable is no way round it
            viaenv = sb.run(GIT, "-C", repo, *args, input=data, env=env)
            assert viaenv.returncode == 128, f"GIT_LITERAL_PATHSPECS=1: {viaenv}"
        else:
            assert status[label] == (0, 0), f"{label}: {status[label]}; {fallback}"
    # The flag as the runner would place it: after -C, before the subcommand.
    run_shape = ("-c", "core.fsmonitor=false", "--no-pager", "-C", repo, *lit)
    shaped = sb.run(GIT, *run_shape, "ls-tree", "-r", "-z", tip, "--", ":weird.log")
    assert records(shaped.stdout) != [], f"runner-shaped ls-tree: {shaped}; {fallback}"
    # A name that starts with ':' in ls-tree: the flag finds it; without the flag
    # git reads ':weird.log' as magic and finds nothing (rc 0, silent empty);
    # a './' prefix finds it without the flag too.
    ls = ("ls-tree", "-r", "-z", "--name-only", tip, "--")
    found = {
        "flag": sb.run(GIT, *lit, "-C", repo, *ls, ":weird.log"),
        "plain": sb.run(GIT, "-C", repo, *ls, ":weird.log"),
        "plain ./": sb.run(GIT, "-C", repo, *ls, "./:weird.log"),
    }
    finding(
        "probe12s ls-tree ':weird.log': " + str({k: v.stdout for k, v in found.items()})
    )
    assert records(found["flag"].stdout) == [b":weird.log"], (
        f"{found['flag']}; {fallback}"
    )
    assert found["plain"].returncode == 0 and found["plain"].stdout == b"", (
        f"without the flag ':weird.log' gave {found['plain']}; {fallback}"
    )
    assert records(found["plain ./"].stdout) == [b":weird.log"], f"{found['plain ./']}"


def test_probe_12_supplement_rule_files_without_glob_on_ls_tree(sb):
    fallback = (
        "fallback: list a tip's rule files with 'diff --raw -z --no-abbrev "
        "--no-renames <empty tree> <tip> -- :(glob)**/.gitignore' (no flag) or "
        "with 'ls-tree -r -z <tip>' filtered to names '.gitignore' or '*/.gitignore'"
    )
    wanted = [
        b".gitignore", b":c/.gitignore", b"a/.gitignore", b"a/b/.gitignore",
        b"ln/.gitignore", b"nl\nx/.gitignore", b"sp ace/.gitignore",
    ]  # fmt: skip
    decoys = [
        "x.gitignore",
        "a/not.gitignore",
        "a/.gitignore.bak",
        ".gitignorex",
        "d/.gitignore/inner.txt",
        "n.txt",
    ]  # a directory named '.gitignore' and look-alike names
    for fmt in ("sha1", "sha256"):
        repo = sb.tmp / f"r12r-{fmt}"
        repo.mkdir()
        sb.git(repo, "init", "-q", "--initial-branch=main", f"--object-format={fmt}")
        for name in (*(w.decode() for w in wanted if w != b"ln/.gitignore"), *decoys):
            sb.write(repo, name, f"rules {name}\n")
        os.symlink("target", repo / "l.gitignore")  # a symlink with a decoy name
        os.makedirs(repo / "ln")
        os.symlink("target", repo / "ln/.gitignore")  # a symlinked rule file
        tip = sb.commit(repo, "tree")
        empty = sb.out(repo, "hash-object", "-t", "tree", "--stdin", input=b"")
        raw = sb.git(
            repo, "diff", "--raw", "-z", "--no-abbrev", "--no-renames", empty, tip,
            "--", GLOB_RULES,
        ).stdout  # fmt: skip
        parts = raw.split(b"\0")[:-1]
        metas = [parts[i].split() for i in range(0, len(parts), 2)]
        names = [parts[i] for i in range(1, len(parts), 2)]
        full = sb.git(repo, "ls-tree", "-r", "-z", tip).stdout
        listing = [r.split(b"\t", 1) for r in records(full)]
        kept = [
            (m, n)
            for m, n in listing
            if n == b".gitignore" or n.endswith(b"/.gitignore")
        ]
        finding(
            f"probe12r {fmt}: glob diff names={names} ls-tree filter={[n for _, n in kept]}"
        )
        assert sorted(names) == wanted == sorted(n for _, n in kept), (
            f"{fmt}: glob diff {names} / ls-tree filter {[n for _, n in kept]} "
            f"differ from {wanted}; {fallback}"
        )
        # The diff form also carries mode and full blob id (what stage P2 compares).
        by_name = {n: (m[1].decode(), m[3].decode()) for m, n in zip(metas, names)}
        width = 64 if fmt == "sha256" else 40
        assert by_name[b"ln/.gitignore"][0] == "120000", f"symlink mode: {by_name}"
        assert all(len(o) == width for _, o in by_name.values()), f"ids: {by_name}"
        for meta, name in kept:
            mode, kind, oid = meta.decode().split()
            assert (mode, oid) == by_name[name] and kind == "blob", f"{name!r}: {meta}"
        disk = [n for n in names if by_name[n][0] != "120000"]
        ids = sb.out(
            repo, "hash-object", "--no-filters", "--", *(n.decode() for n in disk)
        )
        assert ids.split("\n") == [by_name[n][1] for n in disk], (
            f"{fmt}: hash-object ids differ from the tip's blob ids; {fallback}"
        )


def test_probe_16_probe_apply_intent_to_add_ignored(sb):
    fallback = (
        "fallback: e2e_intent_to_add records the disproof and uses "
        "'git add -N -f .env'; an uncommitted entry never counts (source "
        "section 9, probe 16)"
    )
    repo = sb.init("r16")
    sb.write(repo, ".gitignore", ".env\n")
    sb.write(repo, "keep.txt", "k\n")
    sb.commit(repo, "base")
    patch = (
        "diff --git a/.env b/.env\n"
        "new file mode 100644\n"
        "--- /dev/null\n"
        "+++ b/.env\n"
        "@@ -0,0 +1 @@\n"
        "+TOKEN=placeholder-not-a-secret\n"
    )
    applied = sb.git(repo, "apply", "-N", "-", input=patch.encode(), check=False)
    assert applied.returncode == 0, (
        f"git apply -N failed rc={applied.returncode} {applied.stderr!r}; {fallback}"
    )
    staged = sb.out(repo, "ls-files", "--stage", "--", ".env")
    status = sb.out(repo, "status", "--porcelain", "--", ".env")
    finding(f"probe16 after apply -N: stage={staged!r} status={status!r}")
    assert staged.startswith("100644 e69de29bb2d1d6434b8b29ae775ad8c2e48c5391 0"), (
        f"apply -N did not leave an intent-to-add entry for .env: stage="
        f"{staged!r} status={status!r}; {fallback}"
    )
    committed = sb.git(repo, "commit", "-q", "-a", "-m", "commit -a", check=False)
    tree = sb.out(repo, "ls-tree", "HEAD", "--", ".env")
    content = sb.git(repo, "show", "HEAD:.env", check=False)
    finding(
        f"probe16 commit rc={committed.returncode} ls-tree={tree!r} "
        f"content={content.stdout!r}"
    )
    assert committed.returncode == 0 and tree != "", (
        f"git commit -a did not record the ignored .env: rc="
        f"{committed.returncode} ls-tree={tree!r} err={committed.stderr!r}; "
        f"{fallback}"
    )
    assert content.stdout == b"TOKEN=placeholder-not-a-secret\n", (
        f"committed .env content is {content.stdout!r}; {fallback}"
    )
