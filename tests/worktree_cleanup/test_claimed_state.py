"""Issue 1342: the state a claim and `make sync-dev` leave in a worktree is generated.

The claim's `.claude/settings.local.json` and the sync-dev copies in
`.claude/output-styles/` are accepted by content, so a worktree holding only them is no
longer kept for "ignored local state". Real git runs on throwaway repositories only. No
fixture is imported here; helpers are.
"""

from __future__ import annotations

import copy
import dataclasses
import importlib.util
import json
import os
import sys
from pathlib import Path

import pytest

from .conftest import ROOT, git_in, make_fake_proc
from .test_facts import facts_for, write
from .test_pipeline import open_terminals
from .test_verbs import World

NOW = 2_000_000_000.0
DAY = 86400.0
SETTINGS = ".claude/settings.local.json"
STYLES = "src/superclaude/output-styles"
KEY = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"
CLAIM = {"promptSuggestionEnabled": False, "env": {KEY: "false"}}
CLAIM_BYTES = (json.dumps(CLAIM, indent=2) + "\n").encode()
WRITER = (
    ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-issue-protocol"
    / "scripts"
    / "orca_worktree.py"
)


def variant(**top) -> bytes:
    doc = copy.deepcopy(CLAIM)
    doc.update(top)
    return json.dumps(doc).encode()


def prepare(repo, sources: dict[str, bytes] | None = None):
    """Commit the source styles in the main checkout and ignore the generated paths.

    Done before the worktree is added, so the worktree holds the sources as tracked files.
    """
    for name, data in (sources or {}).items():
        target = repo.main / STYLES / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    if sources:
        git_in(repo.main, "add", "-A")
        git_in(repo.main, "commit", "-q", "-m", "styles")
    exclude = repo.main / ".git" / "info" / "exclude"
    with exclude.open("a", encoding="utf-8") as handle:
        handle.write(".claude/settings.local.json\n.claude/output-styles/\n")


def put(path: Path, rel: str, data: bytes) -> Path:
    target = path / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    return target


def inputs_for(wc, facts):
    """Rule inputs where every rule passes except what the local state decides."""
    facts = dataclasses.replace(
        facts,
        origin=wc.OriginInfo("IronbellyOrg", "IronClaude"),
        last_commit_ts=NOW - 20 * DAY,
        git_file_mtime=NOW - 20 * DAY,
        created_ts=NOW - 30 * DAY,
    )
    pr = wc.PullRequest(
        9, "MERGED", "a" * 40, "x", "2026-11-01T00:00:00Z", "t", "", (),
        facts.worktree.branch,
    )  # fmt: skip
    return wc.RuleInputs(
        facts=facts,
        now=NOW,
        pr_lookup=wc.PrLookup(True, pr),
        landed=wc.Landed("MERGED", "installed copy"),
        after=wc.AfterPr("same", 0),
        issues=wc.IssueFacts((), ()),
        procs=wc.ProcScan(True, ()),
    )


def judged(wc, runner_cls, repo, path):
    _, facts = facts_for(wc, runner_cls, repo, path)
    return facts.state, wc._rule5(inputs_for(wc, facts)), inputs_for(wc, facts)


def test_claim_settings_and_sync_dev_styles_do_not_keep_a_worktree(
    wc, runner_cls, throwaway_repo
):
    prepare(throwaway_repo, {"a.md": b"style a\n", "b.md": b"style b\n"})
    path = throwaway_repo.add_worktree("claimed")
    put(path, SETTINGS, CLAIM_BYTES)
    put(path, ".claude/output-styles/a.md", b"style a\n")
    put(path, ".claude/output-styles/b.md", b"style b\n")
    assert len(CLAIM_BYTES) == 107
    state, rule5, inp = judged(wc, runner_cls, throwaway_repo, path)
    assert state.ignored_unknown == []
    assert sorted(state.ignored_generated) == [
        ".claude/output-styles/a.md",
        ".claude/output-styles/b.md",
        SETTINGS,
    ]
    assert rule5 is None
    d = wc.decide(inp)
    assert (d.decision, d.rule, d.reason) == ("removable", None, "")


def test_claim_settings_in_another_layout_still_count(wc, runner_cls, throwaway_repo):
    prepare(throwaway_repo)
    path = throwaway_repo.add_worktree("layout")
    reordered = {"env": {KEY: "false"}, "promptSuggestionEnabled": False}
    put(path, SETTINGS, json.dumps(reordered, separators=(",", ":")).encode())
    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
    assert state.ignored_unknown == [] and rule5 is None


NEGATIVE = {
    "extra-top-key": variant(theme="dark"),
    "extra-env-key": json.dumps(
        {**CLAIM, "env": {KEY: "false", "OTHER": "1"}}
    ).encode(),
    "merged-with-a-persons-keys": variant(permissions={"allow": ["Bash(ls)"]}),
    "prompt-suggestion-0": json.dumps({**CLAIM, "promptSuggestionEnabled": 0}).encode(),
    "prompt-suggestion-true": json.dumps(
        {**CLAIM, "promptSuggestionEnabled": True}
    ).encode(),
    "prompt-suggestion-string": json.dumps(
        {**CLAIM, "promptSuggestionEnabled": "false"}
    ).encode(),
    "env-value-true": json.dumps({**CLAIM, "env": {KEY: "true"}}).encode(),
    "env-value-boolean": json.dumps({**CLAIM, "env": {KEY: False}}).encode(),
    "missing-env": json.dumps({"promptSuggestionEnabled": False}).encode(),
    "empty-object": b"{}",
    "list": b"[]",
    "null": b"null",
    "invalid-json": b'{"promptSuggestionEnabled": false,',
    "truncated": CLAIM_BYTES[:-10],
    "empty-file": b"",
    "byte-order-mark": b"\xef\xbb\xbf" + CLAIM_BYTES,
    "not-utf8": b"\xff\xfe" + CLAIM_BYTES,
    "nan-in-an-extra-key": (
        b'{"promptSuggestionEnabled": false, "env": {"' + KEY.encode() + b'": "false"},'
        b' "x": NaN}'
    ),
    "infinity-in-an-extra-key": (
        b'{"promptSuggestionEnabled": false, "env": {"' + KEY.encode() + b'": "false"},'
        b' "x": Infinity}'
    ),
    "duplicate-keys": (
        b'{"promptSuggestionEnabled": false, "promptSuggestionEnabled": false,'
        b' "env": {"' + KEY.encode() + b'": "false"}}'
    ),
    "claim-plus-8-kib-of-spaces": CLAIM_BYTES + b" " * 8192,
}


@pytest.mark.parametrize("data", NEGATIVE.values(), ids=NEGATIVE.keys())
def test_settings_that_are_not_exactly_the_claim_stay_unknown_and_are_named(
    wc, runner_cls, throwaway_repo, data
):
    prepare(throwaway_repo)
    path = throwaway_repo.add_worktree("negative")
    put(path, SETTINGS, data)
    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
    assert state.ignored_unknown == [SETTINGS]
    assert state.ignored_generated == []
    assert rule5 == f"ignored local state: {SETTINGS}"


def test_a_symlink_a_directory_or_an_unreadable_file_is_never_the_claim(
    wc, runner_cls, throwaway_repo, tmp_path
):
    prepare(throwaway_repo)
    link = throwaway_repo.add_worktree("link")
    valid = put(tmp_path, "elsewhere/valid.json", CLAIM_BYTES)
    (link / ".claude").mkdir()
    (link / SETTINGS).symlink_to(valid)
    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, link)
    assert state.ignored_unknown == [SETTINGS] and rule5.startswith(
        "ignored local state"
    )

    folder = throwaway_repo.add_worktree("folder")
    put(folder, SETTINGS + "/inner.json", CLAIM_BYTES)
    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, folder)
    assert state.ignored_unknown and state.ignored_generated == []
    assert rule5.startswith("ignored local state: .claude/settings.local.json/")

    if os.geteuid() != 0:
        locked = throwaway_repo.add_worktree("unreadable")
        target = put(locked, SETTINGS, CLAIM_BYTES)
        target.chmod(0)
        try:
            state, rule5, _ = judged(wc, runner_cls, throwaway_repo, locked)
        finally:
            target.chmod(0o644)
        assert state.ignored_unknown == [SETTINGS] and state.ignored_generated == []


def test_a_changed_or_unknown_output_style_still_keeps_it(
    wc, runner_cls, throwaway_repo, tmp_path
):
    prepare(
        throwaway_repo,
        {"same.md": b"same\n", "changed.md": b"source\n", "linked.md": b"linked\n",
         "sub/nested.md": b"nested\n"},
    )  # fmt: skip
    path = throwaway_repo.add_worktree("styles")
    put(path, ".claude/output-styles/same.md", b"same\n")
    put(path, ".claude/output-styles/changed.md", b"edited by a person\n")
    put(path, ".claude/output-styles/mine.md", b"no counterpart in the sources\n")
    (path / ".claude/output-styles/linked.md").symlink_to(path / STYLES / "linked.md")
    put(path, ".claude/output-styles/sub/nested.md", b"nested\n")
    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
    assert state.ignored_generated == [".claude/output-styles/same.md"]
    assert sorted(state.ignored_unknown) == [
        ".claude/output-styles/changed.md",
        ".claude/output-styles/linked.md",
        ".claude/output-styles/mine.md",
        ".claude/output-styles/sub/nested.md",
    ]
    assert rule5.startswith("ignored local state: .claude/output-styles/changed.md")


def test_an_oversized_output_style_stays_unknown(wc, runner_cls, throwaway_repo):
    big = b"x" * (1024 * 1024 + 1)
    prepare(throwaway_repo, {"big.md": big})
    path = throwaway_repo.add_worktree("big")
    put(path, ".claude/output-styles/big.md", big)
    state, _, _ = judged(wc, runner_cls, throwaway_repo, path)
    assert state.ignored_unknown == [".claude/output-styles/big.md"]


def test_archive_of_a_claimed_worktree_with_only_generated_state_saves_nothing(
    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path, capsys
):
    prepare(throwaway_repo, {"a.md": b"style a\n"})
    world = World(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)
    path = world.add("claimed", dev=False)
    put(path, SETTINGS, CLAIM_BYTES)
    put(path, ".claude/output-styles/a.md", b"style a\n")
    assert world.run("archive", "claimed") == 0
    shown = capsys.readouterr().out
    assert "VERIFIED" in shown or "nothing to save" in shown
    assert world.run("retire", "claimed") == 0
    assert "dry run: nothing was removed" in capsys.readouterr().out


def test_claim_settings_constant_matches_the_writer(
    wc, runner_cls, throwaway_repo, monkeypatch
):
    spec = importlib.util.spec_from_file_location("orca_worktree_for_test", WRITER)
    assert spec is not None and spec.loader is not None
    writer = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, writer)
    spec.loader.exec_module(writer)
    prepare(throwaway_repo)
    path = throwaway_repo.add_worktree("writer")
    assert writer.prepare_worker_settings(str(path)) == ("written", "")
    written = json.loads((path / SETTINGS).read_text(encoding="utf-8"))
    assert written in list(wc.CLAIM_SETTINGS)
    assert wc.CLAIM_ENV_KEY == writer.SUGGESTION_ENV
    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
    assert state.ignored_unknown == [] and rule5 is None
    write(path / SETTINGS, json.dumps({**written, "extra": 1}))
    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
    assert state.ignored_unknown == [SETTINGS]


# -- Task 2: a dead session's scheduled_tasks.lock --------------------------------------------
LOCK = ".claude/scheduled_tasks.lock"
OTHER_LOCK = ".claude/other.lock"
NESTED_LOCK = "sub/.claude/scheduled_tasks.lock"
# above the kernel's largest pid (2**22), so neither exists in the real /proc
LIVE_PID, DEAD_PID = 4_200_001, 4_200_002


def lock_doc(pid=DEAD_PID, **extra) -> bytes:
    return json.dumps({"pid": pid, "sessionId": "s", **extra}).encode()


def prepare_locks(repo):
    exclude = repo.main / ".git" / "info" / "exclude"
    with exclude.open("a", encoding="utf-8") as handle:
        handle.write(f"{LOCK}\n{OTHER_LOCK}\n{NESTED_LOCK}\n")


def proc_with(tmp_path, *pids, name="proc"):
    return str(make_fake_proc(tmp_path / name, {p: None for p in (os.getpid(), *pids)}))


def judged_proc(wc, runner_cls, repo, path, proc):
    runner = runner_cls()
    found = wc.discover_worktrees(runner, [wc.OrcaRepo("r", str(repo.main), "example")])
    entry = next(
        w for w in found.worktrees if os.path.realpath(w.path) == os.path.realpath(path)
    )
    facts = wc.gather_facts(runner, entry, proc_root=proc)
    return facts.state, wc._rule5(inputs_for(wc, facts)), inputs_for(wc, facts)


def test_the_precondition_of_the_lock_tests_holds():
    assert not os.path.exists(f"/proc/{LIVE_PID}")
    assert not os.path.exists(f"/proc/{DEAD_PID}")


def test_a_lock_of_a_dead_process_is_generated_and_removable(
    wc, runner_cls, throwaway_repo, tmp_path
):
    prepare_locks(throwaway_repo)
    path = throwaway_repo.add_worktree("dead")
    put(path, LOCK, lock_doc())
    proc = proc_with(tmp_path, LIVE_PID)
    state, rule5, inp = judged_proc(wc, runner_cls, throwaway_repo, path, proc)
    assert state.ignored_unknown == [] and state.ignored_generated == [LOCK]
    assert rule5 is None
    assert wc.decide(inp).decision == "removable"


def _symlink(path, tmp_path):
    valid = put(tmp_path, "elsewhere/lock.json", lock_doc())
    (path / ".claude").mkdir(exist_ok=True)
    (path / LOCK).symlink_to(valid)


def _folder(path, tmp_path):
    put(path, LOCK + "/inner.json", lock_doc())


BAD_LOCKS = {
    "live-process": lambda p, t: put(p, LOCK, lock_doc(LIVE_PID)),
    "reused-pid-looks-live": lambda p, t: put(p, LOCK, lock_doc(LIVE_PID)),
    "pid-key-missing": lambda p, t: put(p, LOCK, b'{"sessionId": "s"}'),
    "pid-string": lambda p, t: put(p, LOCK, b'{"pid": "123"}'),
    "pid-true": lambda p, t: put(p, LOCK, b'{"pid": true}'),
    "pid-zero": lambda p, t: put(p, LOCK, b'{"pid": 0}'),
    "pid-negative": lambda p, t: put(p, LOCK, b'{"pid": -5}'),
    "pid-float": lambda p, t: put(p, LOCK, b'{"pid": 1.5}'),
    "pid-null": lambda p, t: put(p, LOCK, b'{"pid": null}'),
    "not-an-object": lambda p, t: put(p, LOCK, b"[4200002]"),
    "invalid-json": lambda p, t: put(p, LOCK, b'{"pid": 42000'),
    "empty-file": lambda p, t: put(p, LOCK, b""),
    "duplicate-keys": lambda p, t: put(p, LOCK, b'{"pid": 4200002, "pid": 4200002}'),
    "symlink": _symlink,
    "directory": _folder,
    "oversize": lambda p, t: put(p, LOCK, lock_doc() + b" " * 8192),
}


@pytest.mark.parametrize("make", BAD_LOCKS.values(), ids=BAD_LOCKS.keys())
def test_a_lock_that_is_not_a_plain_dead_process_lock_stays_refused(
    wc, runner_cls, throwaway_repo, tmp_path, make
):
    prepare_locks(throwaway_repo)
    path = throwaway_repo.add_worktree("badlock")
    make(path, tmp_path)
    proc = proc_with(tmp_path, LIVE_PID)
    state, rule5, _ = judged_proc(wc, runner_cls, throwaway_repo, path, proc)
    assert state.ignored_unknown and state.ignored_generated == []
    assert rule5.startswith("ignored local state: .claude/scheduled_tasks.lock")


def test_a_lock_owned_by_another_user_stays_refused(
    wc, runner_cls, throwaway_repo, tmp_path, monkeypatch
):
    prepare_locks(throwaway_repo)
    path = throwaway_repo.add_worktree("otheruser")
    put(path, LOCK, lock_doc())
    proc = proc_with(tmp_path)
    owner = os.stat(path / LOCK).st_uid
    monkeypatch.setattr(wc.os, "getuid", lambda: owner + 1)
    state, rule5, _ = judged_proc(wc, runner_cls, throwaway_repo, path, proc)
    assert state.ignored_unknown == [LOCK] and rule5 == f"ignored local state: {LOCK}"


def _no_proc(tmp_path):
    return str(tmp_path / "no-such-proc")


def _proc_without_own_pid(tmp_path):
    return str(make_fake_proc(tmp_path / "proc-no-self", {LIVE_PID: None}))


def _proc_is_a_file(tmp_path):
    return str(put(tmp_path, "proc-file", b"x"))


@pytest.mark.parametrize(
    "make_proc", [_no_proc, _proc_without_own_pid, _proc_is_a_file],
    ids=["proc-root-missing", "proc-root-without-own-pid", "proc-root-a-file"],
)  # fmt: skip
def test_a_proc_folder_that_is_not_a_real_one_never_proves_a_process_dead(
    wc, runner_cls, throwaway_repo, tmp_path, make_proc
):
    prepare_locks(throwaway_repo)
    path = throwaway_repo.add_worktree("fakeproc")
    put(path, LOCK, lock_doc())
    state, rule5, _ = judged_proc(
        wc, runner_cls, throwaway_repo, path, make_proc(tmp_path)
    )
    assert state.ignored_unknown == [LOCK] and rule5 == f"ignored local state: {LOCK}"


def test_only_the_exact_lock_path_counts(wc, runner_cls, throwaway_repo, tmp_path):
    prepare_locks(throwaway_repo)
    path = throwaway_repo.add_worktree("otherpaths")
    put(path, OTHER_LOCK, lock_doc())
    put(path, NESTED_LOCK, lock_doc())
    state, _, _ = judged_proc(wc, runner_cls, throwaway_repo, path, proc_with(tmp_path))
    assert sorted(state.ignored_unknown) == [OTHER_LOCK, NESTED_LOCK]
    assert state.ignored_generated == []


# -- the re-check after the terminals are closed reads the same process folder ----------------


@pytest.fixture
def world(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path):
    return World(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)


def _still_here(world, capsys, name="claimed"):
    shown = capsys.readouterr().out
    assert "changed since the terminals were closed" in shown
    assert world.paths[name].exists()
    assert not any(c.argv[:2] == ["xargs", "-0"] for c in world.runner.commands)
    assert not any(c.argv[1:3] == ["worktree", "rm"] for c in world.runner.commands)


def test_a_lock_whose_process_appears_during_the_close_keeps_the_worktree(
    wc, world, throwaway_repo, tmp_path, capsys
):
    prepare_locks(throwaway_repo)
    path = world.add("claimed", dev=False)
    put(path, LOCK, lock_doc())
    proc = Path(proc_with(tmp_path, name="proc-lock"))
    world.proc = str(proc)

    def process_starts():
        (proc / str(DEAD_PID)).mkdir()  # the process of the lock is alive after all

    open_terminals(wc, world, "claimed", on_close=process_starts)
    world.run("retire", "claimed", "--apply")
    _still_here(world, capsys)
    assert (path / LOCK).exists()


def test_a_settings_file_that_changes_during_the_close_keeps_the_worktree(
    wc, world, throwaway_repo, tmp_path, capsys
):
    prepare(throwaway_repo)
    path = world.add("claimed", dev=False)
    put(path, SETTINGS, CLAIM_BYTES)
    open_terminals(
        wc, world, "claimed", on_close=lambda: put(path, SETTINGS, variant(theme="x"))
    )
    world.run("retire", "claimed", "--apply")
    _still_here(world, capsys)
    assert (path / SETTINGS).exists()


def test_a_dead_lock_alone_does_not_stop_a_retire(
    wc, world, throwaway_repo, tmp_path, capsys
):
    prepare_locks(throwaway_repo)
    path = world.add("claimed", dev=False)
    put(path, LOCK, lock_doc())
    world.proc = proc_with(tmp_path, name="proc-lock")
    assert world.run("retire", "claimed", "--apply") == 0
    assert not path.exists()


# Task 3: the fixed per-repo table of generated folders
ORCA = "https://github.com/IronbellyOrg/IronOrca.git"
TABLE_FOLDERS = (
    ".tmp/vitest-zod-cache",
    ".anti-slop-plugin",
    ".cache/typecheck",
    "out",
)


def classify(wc, origin, paths):
    state = wc.LocalState(ignored_unknown=list(paths))
    wc.accept_generated_claude_state("/nonexistent", state, "/nonexistent", origin)
    return state


def test_generated_folders_table_matches_only_anchored_entries(wc):
    orca = wc.OriginInfo("IronbellyOrg", "IronOrca")
    files = [f"{folder}/a/b.txt" for folder in TABLE_FOLDERS] + ["out"]
    state = classify(wc, orca, files)
    assert state.ignored_unknown == []
    assert sorted(state.ignored_generated) == sorted(files)
    # the key is compared in lowercase, whatever case the remote spells
    assert (
        classify(wc, wc.OriginInfo("IRONBELLYORG", "ironorca"), files).ignored_unknown
        == []
    )
    assert set(wc.GENERATED_FOLDERS_BY_REPO) == {"ironbellyorg/ironorca"}
    other = [
        "src/out/a",
        "src/.cache/typecheck/a",
        "a/.tmp/vitest-zod-cache/x",
        "output/a",
        "outer",
        ".cache/typecheck-old/a",
        ".tmp/other/a",
        ".cache/uvx/a",
    ]
    assert sorted(classify(wc, orca, other).ignored_unknown) == sorted(other)
    for origin in (
        wc.OriginInfo("IronbellyOrg", "IronClaude"),
        wc.OriginInfo("someone", "IronOrca"),
        None,  # unreadable, missing or non-GitHub origin
    ):
        assert classify(wc, origin, files).ignored_unknown == files


def test_generated_folders_table_applies_through_gather_facts(
    wc, runner_cls, throwaway_repo
):
    exclude = throwaway_repo.main / ".git" / "info" / "exclude"
    exclude.write_text("out/\n.cache/typecheck/\n", encoding="utf-8")
    path = throwaway_repo.add_worktree("tabled")
    put(path, "out/report.txt", b"x\n")
    put(path, ".cache/typecheck/info", b"x\n")
    state, rule5, inp = judged(wc, runner_cls, throwaway_repo, path)
    assert sorted(state.ignored_unknown) == [".cache/typecheck/info", "out/report.txt"]
    assert rule5 is not None and "ignored local state" in rule5
    git_in(throwaway_repo.main, "remote", "set-url", "origin", ORCA)
    state, rule5, inp = judged(wc, runner_cls, throwaway_repo, path)
    assert state.ignored_unknown == []
    assert rule5 is None
    assert wc.decide(inp).decision == "removable"
    git_in(throwaway_repo.main, "remote", "set-url", "origin", "/a/local/path")
    state, _, _ = judged(wc, runner_cls, throwaway_repo, path)
    assert len(state.ignored_unknown) == 2


def test_a_secret_named_file_under_a_table_entry_stays_refused(wc):
    orca = wc.OriginInfo("IronbellyOrg", "IronOrca")
    secrets = ["out/key.pem", "out/.env", "out/.env.local", ".anti-slop-plugin/id_rsa"]
    fine = ["out/report.txt", ".anti-slop-plugin/notes.md"]
    state = classify(wc, orca, secrets + fine)
    assert sorted(state.ignored_unknown) == sorted(secrets)
    assert sorted(state.ignored_generated) == sorted(fine)


NEVER_GENERATED = (
    (".claude", "history"),
    (".claude", "projects"),
    (".serena",),
    (".git",),
)


def bad_entries(table):
    """Entries that equal, contain or sit inside a never-generated name."""
    bad = []
    for key, entries in table.items():
        for entry in entries:
            if any(part.lower().startswith(".env") for part in entry):
                bad.append((key, entry))
            elif ".git" in entry:
                bad.append((key, entry))
            for name in NEVER_GENERATED:
                if name == (".serena",) and entry[:2] == (".serena", "cache"):
                    continue
                if entry[: len(name)] == name or name[: len(entry)] == entry:
                    bad.append((key, entry))
    return bad


def test_the_table_never_contains_a_never_generated_name(wc):
    assert bad_entries(wc.GENERATED_FOLDERS_BY_REPO) == []
    # the check itself catches each kind of bad entry
    for entry in (
        (".env",),
        (".env.local",),
        (".claude",),
        (".claude", "history"),
        (".claude", "projects", "x"),
        (".serena",),
        (".serena", "memories"),
        ("a", ".git"),
        (".git",),
    ):
        assert bad_entries({"o/r": (entry,)}), entry
    assert bad_entries({"o/r": ((".serena", "cache"),)}) == []


# Task 4: a `.git` inside the uv cache is not another checkout
def test_walk_worktree_skips_a_git_inside_the_uv_cache(wc, tmp_path):
    gone = (
        ".cache/uv/sdists-v9/.git",
        "relative-home/.cache/uv/sdists-v9/.git",
    )
    kept = (
        ".claude/skills/x/.git",
        ".cache/other/.git",
        "uv/.git",
        ".cache/uvx/.git",
    )
    for rel in (*gone, *kept):
        (tmp_path / rel).mkdir(parents=True)
    (tmp_path / ".cache" / "uv" / "x").mkdir()
    (tmp_path / ".cache" / "uv" / "x" / ".git").write_text("gitdir: /elsewhere\n")
    _, nested, errors = wc.walk_worktree(str(tmp_path))
    assert errors == []
    assert sorted(nested) == sorted(kept)
    assert wc.GENERATED_CHECKOUT_PATHS == ((".cache", "uv"),)


def test_a_git_inside_the_uv_cache_no_longer_holds_another_checkout(
    wc, runner_cls, throwaway_repo
):
    exclude = throwaway_repo.main / ".git" / "info" / "exclude"
    exclude.write_text("relative-home/\n", encoding="utf-8")
    path = throwaway_repo.add_worktree("uvcache")
    (path / "relative-home" / ".cache" / "uv" / "sdists-v9" / ".git").mkdir(
        parents=True
    )
    put(path, "relative-home/.cache/uv/sdists-v9/a", b"x\n")
    _, facts = facts_for(wc, runner_cls, throwaway_repo, path)
    assert facts.nested_checkouts == []
    inp = inputs_for(wc, facts)
    assert wc._rule6(inp)[0] is None
    assert wc.decide(inp).decision == "removable"
    # a person's clone elsewhere in an ignored folder still holds the worktree
    (path / "relative-home" / "clone" / ".git").mkdir(parents=True)
    _, facts = facts_for(wc, runner_cls, throwaway_repo, path)
    assert facts.nested_checkouts == ["relative-home/clone/.git"]
    assert "holds another checkout" in wc._rule6(inputs_for(wc, facts))[0]
