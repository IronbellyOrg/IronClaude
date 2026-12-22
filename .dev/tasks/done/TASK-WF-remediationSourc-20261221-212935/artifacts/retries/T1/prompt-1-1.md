<!-- trimmed 2026-12-22 from 472 lines; full copy: git show e133ffb4513b:.dev/tasks/done/TASK-WF-remediationSourc-20261221-212935/artifacts/retries/T1/prompt-1-1.md -->
67740964ff90b053514f487e4103a1301b499f95
Review one task for spec compliance.

Task brief: 
## Task 1: Accept the claim's settings file and sync-dev output styles by content
[trimmed: 10 lines copied from .dev/tasks/done/TASK-WF-remediationSourc-20261221-212935/TASK-WF-remediationSourc-20261221-212935.md (lines 30-39)]

AC ids (in source order):
T1.AC1: A new file tests/worktree_cleanup/test_claimed_state.py (do not import fixtures into it) holds test_claim_settings_and_sync_dev_styles_do_not_keep_a_worktree: on a real throwaway repo with the claim's 107-byte file and two byte-identical style files ignored through .git/info/exclude, rule 5 returns None, decide is removable and state.ignored_unknown is empty; the same case fails on the current code with the text ignored local state followed by the three paths.
T1.AC2: Negative cases stay in ignored_unknown and are named in the refusal: an extra top-level key, an extra key in env, a merge with a person's keys, promptSuggestionEnabled set to 0, true or "false", env value "true" or false, missing env, an empty object, a list, null, invalid or truncated JSON, an empty file, a byte order mark, NaN in an extra key (must not raise), duplicate keys, a symlink to a valid claim file, a directory at the path, the claim plus 8 KiB of spaces, an unreadable file (skip when running as root).
T1.AC3: test_archive_of_a_claimed_worktree_with_only_generated_state_saves_nothing (R2:F7): archive of a real worktree holding only the claim settings file and byte-identical sync-dev output styles prints VERIFIED or nothing to save.
T1.AC4: test_a_changed_or_unknown_output_style_still_keeps_it: a style file with different bytes, a style file with no counterpart under src/superclaude/output-styles, a symlinked style file and a style file in a subfolder all stay refused.
T1.AC5: test_claim_settings_constant_matches_the_writer loads orca_worktree.py by file path with importlib, runs prepare_worker_settings on a real linked worktree from throwaway_repo.add_worktree and asserts the parsed file equals an entry of the script's CLAIM_SETTINGS, and that the same file plus one extra key does not.
T1.AC6: tests/worktree_cleanup/test_facts.py and test_rules.py tests that pin .env and uv.lock behaviour (test_facts.py lines 358 to 410, test_rules.py lines 613 to 621) still pass unchanged.
Global constraints: [trimmed: 10 lines copied from .dev/tasks/done/TASK-WF-remediationSourc-20261221-212935/TASK-WF-remediationSourc-20261221-212935.md (lines 16-25)]
Start sha: 67740964ff90b053514f487e4103a1301b499f95
Diff against the start snapshot: 
diff --git a/scripts/worktree_cleanup.py b/scripts/worktree_cleanup.py
index 72cc8d32c..fd103bcb0 100644
--- a/scripts/worktree_cleanup.py
+++ b/scripts/worktree_cleanup.py
@@ -104,6 +104,19 @@ BUILD_OUTPUT_PATHS = (
     (".claude", "templates"),
 )
 
+# What the issue claim writes to `.claude/settings.local.json` in a worker worktree
+# (`prepare_worker_settings` in the sc-issue-protocol `orca_worktree.py`; a test keeps
+# the two in step). A file that parses to exactly one of these is generated state.
+CLAIM_SETTINGS_PATH = ".claude/settings.local.json"
+CLAIM_SETTINGS_MAX_BYTES = 4096
+CLAIM_ENV_KEY = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"
+CLAIM_SETTINGS: tuple[dict[str, Any], ...] = (
+    {"promptSuggestionEnabled": False, "env": {CLAIM_ENV_KEY: "false"}},
+)
+# `make sync-dev` copies `src/superclaude/output-styles/NAME` to `.claude/output-styles/NAME`.
+OUTPUT_STYLES_SOURCE = "src/superclaude/output-styles"
+OUTPUT_STYLES_MAX_BYTES = 1024 * 1024
+
 EXIT_OK = 0
 EXIT_USAGE = 64
 EXIT_FAILED = 69
@@ -1346,6 +1359,84 @@ def classify_status(raw: str) -> LocalState:
     return state
 
 
+def _read_small_regular(path: str, limit: int) -> bytes | None:
+    """The bytes of a regular, non-symlink file of at most ``limit`` bytes; None otherwise."""
+    try:
+        if not stat.S_ISREG(os.lstat(path).st_mode):
+            return None
+        with open(path, "rb") as handle:
+            data = handle.read(limit + 1)
+    except OSError:
+        return None
+    return data if len(data) <= limit else None
+
+
+def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
+    keys = [k for k, _ in pairs]
+    if len(set(keys)) != len(keys):
+        raise ValueError("duplicate key")
+    return dict(pairs)
+
+
+def _reject_json_constant(name: str) -> None:
+    raise ValueError(f"{name} is not valid JSON")
+
+
+def _canonical_json(value: Any) -> str:
+    # dumps writes False as false and 0 as 0, so a number never passes for a boolean
+    return json.dumps(value, sort_keys=True, separators=(",", ":"))
+
+
+def _is_claim_settings(data: bytes | None) -> bool:
+    """True when the bytes are strict JSON equal to one entry of ``CLAIM_SETTINGS``."""
+    if data is None:
+        return False
+    try:
+        parsed = json.loads(
+            data.decode("utf-8"),
+            object_pairs_hook=_no_duplicate_keys,
+            parse_constant=_reject_json_constant,
+        )
+        return _canonical_json(parsed) in {_canonical_json(c) for c in CLAIM_SETTINGS}
+    except (ValueError, RecursionError):  # UnicodeDecodeError is a ValueError
+        return False
+
+
+def _is_generated_claude_file(worktree: str, rel: str) -> bool:
+    parts = PurePosixPath(rel).parts
+    if rel == CLAIM_SETTINGS_PATH:
+        return _is_claim_settings(
+            _read_small_regular(
+                os.path.join(worktree, *parts), CLAIM_SETTINGS_MAX_BYTES
+            )
+        )
+    if len(parts) == 3 and parts[:2] == (".claude", "output-styles"):
+        copy = _read_small_regular(
+            os.path.join(worktree, *parts), OUTPUT_STYLES_MAX_BYTES
+        )
+        source = _read_small_regular(
+            os.path.join(worktree, *OUTPUT_STYLES_SOURCE.split("/"), parts[2]),
+            OUTPUT_STYLES_MAX_BYTES,
+        )
+        return copy is not None and copy == source
+    return False
+
+
+def accept_generated_claude_state(worktree: str, state: LocalState) -> None:
+    """Move the claim's settings file and the sync-dev output styles to ``ignored_generated``.
+
+    Judged by content, so a person's own file of the same name stays in ``ignored_unknown``.
+    A file that cannot be read or checked also stays there (fail closed).
+    """
+    keep: list[str] = []
+    for path in state.ignored_unknown:
+        if _is_generated_claude_file(worktree, path):
+            state.ignored_generated.append(path)
+        else:
+            keep.append(path)
+    state.ignored_unknown[:] = keep
+
+
 @dataclass
 class WorktreeFacts:
     """Everything read about one worktree. A missing value is None; the reason is in failures."""
@@ -1462,6 +1553,8 @@ def gather_facts(
         "git status",
     )
     facts.state = classify_status(out) if out is not None else None
+    if facts.state is not None:
+        accept_generated_claude_state(wt.path, facts.state)
     out = read(["git", "log", "-1", "--format=%ct"], "git log")
     if out is not None and out.strip().isdigit():
         facts.last_commit_ts = float(out.strip())
diff --git a/tests/worktree_cleanup/test_claimed_state.py b/tests/worktree_cleanup/test_claimed_state.py
new file mode 100644
index 000000000..30a93368e
--- /dev/null
+++ b/tests/worktree_cleanup/test_claimed_state.py
@@ -0,0 +1,281 @@
+"""Issue 1342: the state a claim and `make sync-dev` leave in a worktree is generated.
+
+The claim's `.claude/settings.local.json` and the sync-dev copies in
+`.claude/output-styles/` are accepted by content, so a worktree holding only them is no
+longer kept for "ignored local state". Real git runs on throwaway repositories only. No
+fixture is imported here; helpers are.
+"""
+
+from __future__ import annotations
+
+import copy
+import dataclasses
+import importlib.util
+import json
+import os
+import sys
+from pathlib import Path
+
+import pytest
+
+from .conftest import ROOT, git_in
+from .test_facts import facts_for, write
+from .test_verbs import World
+
+NOW = 2_000_000_000.0
+DAY = 86400.0
+SETTINGS = ".claude/settings.local.json"
+STYLES = "src/superclaude/output-styles"
+KEY = "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"
+CLAIM = {"promptSuggestionEnabled": False, "env": {KEY: "false"}}
+CLAIM_BYTES = (json.dumps(CLAIM, indent=2) + "\n").encode()
+WRITER = (
+    ROOT
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-issue-protocol"
+    / "scripts"
+    / "orca_worktree.py"
+)
+
+
+def variant(**top) -> bytes:
+    doc = copy.deepcopy(CLAIM)
+    doc.update(top)
+    return json.dumps(doc).encode()
+
+
+def prepare(repo, sources: dict[str, bytes] | None = None):
+    """Commit the source styles in the main checkout and ignore the generated paths.
+
+    Done before the worktree is added, so the worktree holds the sources as tracked files.
+    """
+    for name, data in (sources or {}).items():
+        target = repo.main / STYLES / name
+        target.parent.mkdir(parents=True, exist_ok=True)
+        target.write_bytes(data)
+    if sources:
+        git_in(repo.main, "add", "-A")
+        git_in(repo.main, "commit", "-q", "-m", "styles")
+    exclude = repo.main / ".git" / "info" / "exclude"
+    with exclude.open("a", encoding="utf-8") as handle:
+        handle.write(".claude/settings.local.json\n.claude/output-styles/\n")
+
+
+def put(path: Path, rel: str, data: bytes) -> Path:
+    target = path / rel
+    target.parent.mkdir(parents=True, exist_ok=True)
+    target.write_bytes(data)
+    return target
+
+
+def inputs_for(wc, facts):
+    """Rule inputs where every rule passes except what the local state decides."""
+    facts = dataclasses.replace(
+        facts,
+        origin=wc.OriginInfo("IronbellyOrg", "IronClaude"),
+        last_commit_ts=NOW - 20 * DAY,
+        git_file_mtime=NOW - 20 * DAY,
+        created_ts=NOW - 30 * DAY,
+    )
+    pr = wc.PullRequest(
+        9, "MERGED", "a" * 40, "x", "2026-11-01T00:00:00Z", "t", "", (),
+        facts.worktree.branch,
+    )  # fmt: skip
+    return wc.RuleInputs(
+        facts=facts,
+        now=NOW,
+        pr_lookup=wc.PrLookup(True, pr),
+        landed=wc.Landed("MERGED", "installed copy"),
+        after=wc.AfterPr("same", 0),
+        issues=wc.IssueFacts((), ()),
+        procs=wc.ProcScan(True, ()),
+    )
+
+
+def judged(wc, runner_cls, repo, path):
+    _, facts = facts_for(wc, runner_cls, repo, path)
+    return facts.state, wc._rule5(inputs_for(wc, facts)), inputs_for(wc, facts)
+
+
+def test_claim_settings_and_sync_dev_styles_do_not_keep_a_worktree(
+    wc, runner_cls, throwaway_repo
+):
+    prepare(throwaway_repo, {"a.md": b"style a\n", "b.md": b"style b\n"})
+    path = throwaway_repo.add_worktree("claimed")
+    put(path, SETTINGS, CLAIM_BYTES)
+    put(path, ".claude/output-styles/a.md", b"style a\n")
+    put(path, ".claude/output-styles/b.md", b"style b\n")
+    assert len(CLAIM_BYTES) == 107
+    state, rule5, inp = judged(wc, runner_cls, throwaway_repo, path)
+    assert state.ignored_unknown == []
+    assert sorted(state.ignored_generated) == [
+        ".claude/output-styles/a.md",
+        ".claude/output-styles/b.md",
+        SETTINGS,
+    ]
+    assert rule5 is None
+    d = wc.decide(inp)
+    assert (d.decision, d.rule, d.reason) == ("removable", None, "")
+
+
+def test_claim_settings_in_another_layout_still_count(wc, runner_cls, throwaway_repo):
+    prepare(throwaway_repo)
+    path = throwaway_repo.add_worktree("layout")
+    reordered = {"env": {KEY: "false"}, "promptSuggestionEnabled": False}
+    put(path, SETTINGS, json.dumps(reordered, separators=(",", ":")).encode())
+    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
+    assert state.ignored_unknown == [] and rule5 is None
+
+
+NEGATIVE = {
+    "extra-top-key": variant(theme="dark"),
+    "extra-env-key": json.dumps(
+        {**CLAIM, "env": {KEY: "false", "OTHER": "1"}}
+    ).encode(),
+    "merged-with-a-persons-keys": variant(permissions={"allow": ["Bash(ls)"]}),
+    "prompt-suggestion-0": json.dumps({**CLAIM, "promptSuggestionEnabled": 0}).encode(),
+    "prompt-suggestion-true": json.dumps(
+        {**CLAIM, "promptSuggestionEnabled": True}
+    ).encode(),
+    "prompt-suggestion-string": json.dumps(
+        {**CLAIM, "promptSuggestionEnabled": "false"}
+    ).encode(),
+    "env-value-true": json.dumps({**CLAIM, "env": {KEY: "true"}}).encode(),
+    "env-value-boolean": json.dumps({**CLAIM, "env": {KEY: False}}).encode(),
+    "missing-env": json.dumps({"promptSuggestionEnabled": False}).encode(),
+    "empty-object": b"{}",
+    "list": b"[]",
+    "null": b"null",
+    "invalid-json": b'{"promptSuggestionEnabled": false,',
+    "truncated": CLAIM_BYTES[:-10],
+    "empty-file": b"",
+    "byte-order-mark": b"\xef\xbb\xbf" + CLAIM_BYTES,
+    "not-utf8": b"\xff\xfe" + CLAIM_BYTES,
+    "nan-in-an-extra-key": (
+        b'{"promptSuggestionEnabled": false, "env": {"' + KEY.encode() + b'": "false"},'
+        b' "x": NaN}'
+    ),
+    "infinity-in-an-extra-key": (
+        b'{"promptSuggestionEnabled": false, "env": {"' + KEY.encode() + b'": "false"},'
+        b' "x": Infinity}'
+    ),
+    "duplicate-keys": (
+        b'{"promptSuggestionEnabled": false, "promptSuggestionEnabled": false,'
+        b' "env": {"' + KEY.encode() + b'": "false"}}'
+    ),
+    "claim-plus-8-kib-of-spaces": CLAIM_BYTES + b" " * 8192,
+}
+
+
+@pytest.mark.parametrize("data", NEGATIVE.values(), ids=NEGATIVE.keys())
+def test_settings_that_are_not_exactly_the_claim_stay_unknown_and_are_named(
+    wc, runner_cls, throwaway_repo, data
+):
+    prepare(throwaway_repo)
+    path = throwaway_repo.add_worktree("negative")
+    put(path, SETTINGS, data)
+    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
+    assert state.ignored_unknown == [SETTINGS]
+    assert state.ignored_generated == []
+    assert rule5 == f"ignored local state: {SETTINGS}"
+
+
+def test_a_symlink_a_directory_or_an_unreadable_file_is_never_the_claim(
+    wc, runner_cls, throwaway_repo, tmp_path
+):
+    prepare(throwaway_repo)
+    link = throwaway_repo.add_worktree("link")
+    valid = put(tmp_path, "elsewhere/valid.json", CLAIM_BYTES)
+    (link / ".claude").mkdir()
+    (link / SETTINGS).symlink_to(valid)
+    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, link)
+    assert state.ignored_unknown == [SETTINGS] and rule5.startswith(
+        "ignored local state"
+    )
+
+    folder = throwaway_repo.add_worktree("folder")
+    put(folder, SETTINGS + "/inner.json", CLAIM_BYTES)
+    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, folder)
+    assert state.ignored_unknown and state.ignored_generated == []
+    assert rule5.startswith("ignored local state: .claude/settings.local.json/")
+
+    if os.geteuid() != 0:
+        locked = throwaway_repo.add_worktree("unreadable")
+        target = put(locked, SETTINGS, CLAIM_BYTES)
+        target.chmod(0)
+        try:
+            state, rule5, _ = judged(wc, runner_cls, throwaway_repo, locked)
+        finally:
+            target.chmod(0o644)
+        assert state.ignored_unknown == [SETTINGS] and state.ignored_generated == []
+
+
+def test_a_changed_or_unknown_output_style_still_keeps_it(
+    wc, runner_cls, throwaway_repo, tmp_path
+):
+    prepare(
+        throwaway_repo,
+        {"same.md": b"same\n", "changed.md": b"source\n", "linked.md": b"linked\n",
+         "sub/nested.md": b"nested\n"},
+    )  # fmt: skip
+    path = throwaway_repo.add_worktree("styles")
+    put(path, ".claude/output-styles/same.md", b"same\n")
+    put(path, ".claude/output-styles/changed.md", b"edited by a person\n")
+    put(path, ".claude/output-styles/mine.md", b"no counterpart in the sources\n")
+    (path / ".claude/output-styles/linked.md").symlink_to(path / STYLES / "linked.md")
+    put(path, ".claude/output-styles/sub/nested.md", b"nested\n")
+    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
+    assert state.ignored_generated == [".claude/output-styles/same.md"]
+    assert sorted(state.ignored_unknown) == [
+        ".claude/output-styles/changed.md",
+        ".claude/output-styles/linked.md",
+        ".claude/output-styles/mine.md",
+        ".claude/output-styles/sub/nested.md",
+    ]
+    assert rule5.startswith("ignored local state: .claude/output-styles/changed.md")
+
+
+def test_an_oversized_output_style_stays_unknown(wc, runner_cls, throwaway_repo):
+    big = b"x" * (1024 * 1024 + 1)
+    prepare(throwaway_repo, {"big.md": big})
+    path = throwaway_repo.add_worktree("big")
+    put(path, ".claude/output-styles/big.md", big)
+    state, _, _ = judged(wc, runner_cls, throwaway_repo, path)
+    assert state.ignored_unknown == [".claude/output-styles/big.md"]
+
+
+def test_archive_of_a_claimed_worktree_with_only_generated_state_saves_nothing(
+    wc, runner_cls, throwaway_repo, evidence_bare, tmp_path, capsys
+):
+    prepare(throwaway_repo, {"a.md": b"style a\n"})
+    world = World(wc, runner_cls, throwaway_repo, evidence_bare, tmp_path)
+    path = world.add("claimed", dev=False)
+    put(path, SETTINGS, CLAIM_BYTES)
+    put(path, ".claude/output-styles/a.md", b"style a\n")
+    assert world.run("archive", "claimed") == 0
+    shown = capsys.readouterr().out
+    assert "VERIFIED" in shown or "nothing to save" in shown
+    assert world.run("retire", "claimed") == 0
+    assert "dry run: nothing was removed" in capsys.readouterr().out
+
+
+def test_claim_settings_constant_matches_the_writer(
+    wc, runner_cls, throwaway_repo, monkeypatch
+):
+    spec = importlib.util.spec_from_file_location("orca_worktree_for_test", WRITER)
+    writer = importlib.util.module_from_spec(spec)
+    monkeypatch.setitem(sys.modules, spec.name, writer)
+    spec.loader.exec_module(writer)
+    prepare(throwaway_repo)
+    path = throwaway_repo.add_worktree("writer")
+    assert writer.prepare_worker_settings(str(path)) == ("written", "")
+    written = json.loads((path / SETTINGS).read_text(encoding="utf-8"))
+    assert written in list(wc.CLAIM_SETTINGS)
+    assert wc.CLAIM_ENV_KEY == writer.SUGGESTION_ENV
+    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
+    assert state.ignored_unknown == [] and rule5 is None
+    write(path / SETTINGS, json.dumps({**written, "extra": 1}))
+    state, rule5, _ = judged(wc, runner_cls, throwaway_repo, path)
+    assert state.ignored_unknown == [SETTINGS]

Codegraph context
index_state: fresh
checked_at: 2026-12-21T21:34:46Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1342
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1342
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: the dependents of changed symbols were not listed beyond the diff.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

[trimmed: 20 lines copied from src/superclaude/skills/sc-implement-protocol/refs/qa.md (lines 332-351)]
