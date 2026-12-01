9c2ba1e7ddfcfd986c159bc8b8a037dff0286642
Review one task for spec compliance.

Task brief: ## Task 5: Test the writer through the worktree step

Depends on: Task 2

In `tests/skills/test_issue_orca_worktree.py`, append a section headed "worker settings (issue 942)" at the end of the file. Drive the script the way the existing tests do (subprocess `run_wt(...)` with `fake_orca`, `git_repo`, `issue_dir`, the `created_scene`, `add_worktree`, `listing`, `row` and `main_row` helpers); do not import the script. Each test below is one function whose name starts with `test_ws`.

- New file: a created worktree has `.claude/settings.local.json` with exactly the text shown in Task 1, even when the worktree has no `.claude` directory (the fixture repository tracks only `README.md`).
- Merge: an existing file with other keys, nested `env` entries and a particular key order keeps all of them and gets the two keys; the other keys keep their relative order.
- Overwrite of the owned keys: an existing `promptSuggestionEnabled: true` and `env` value `"true"` become `false` and `"false"`; an existing `promptSuggestionEnabled: 0` also becomes `false`.
- Idempotent: a second run leaves the bytes, the inode and the modification time unchanged and reports no warning.
- Mode kept: an existing file at mode 0600 is still 0600 after the write, and is never published at 0644: in one test that may import the script's helper, `os.replace` is patched to record the temp file's mode and raise, which shows 0600 and leaves the old file intact.
- Refusals: invalid JSON, a non-UTF-8 file (for example the bytes `\xff\xfe`), a JSON array, an `env` that is not an object, and a `.claude` that is a regular file: bytes unchanged, status stays `created` or `reused`, `warning` is `W-WORKER-SETTINGS-FAILED`, and `detail` names the file.
- A symlinked `.claude` directory and a symlinked `settings.local.json`: nothing is written through the link and the warning is reported.
- A tracked `.claude/settings.local.json` (add and commit it in the worktree first): not modified, warning reported.
- Main checkout: a `worktree.json` record that points at the main checkout, with `orca worktree list` failing so the record is reused, leaves no settings file in the main checkout and reports the warning.
- Atomic write: after a successful write no `settings.local.json.*.tmp` file remains in `.claude`; a rewrite that changes the content gives the file a new inode (a copy over the old file would keep the inode, so this tells a rename from a copy); with `.claude` made read-only (skip the test when `os.geteuid() == 0`, and restore the directory mode in a `finally` so the pytest temporary folder can be cleaned) the write is refused, the original bytes are intact and no temp file remains.
- Reuse paths: the file is also written for a reused worktree, for a worktree reused from `worktree.json` when `orca worktree list` fails, and when the issue-folder source equals the destination (a claim run inside the issue worktree).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_orca_worktree.py -v` passes in full: the 118 existing tests are unedited and green, and the new tests fail when the call added in Task 2 is removed from `finish()`.
- The existing happy-path assertions that `warning is None` (for example `test_fo18_exact_commands_and_no_forbidden_flag`) still hold, because the fixture repository does not track the file and the writer adds no warning when it succeeds.
Global constraints: 
- Plan only until a person approves it: `/sc:implement` runs only after the coordinator relays the owner's approval of this plan's hash; nothing here is committed, pushed or posted, and no pull request is opened by the plan.
- Edit only the files a task names. Never edit `~/.claude/settings.json`, the installed `~/.claude/WORKER-CONTRACT.md` (the contract source is `src/superclaude/core/WORKER-CONTRACT.md`; `superclaude install` carries it to `~/.claude`) or `src/superclaude/skills/ccsession-tag/ccsession-orca`. Task 2 proves this with a checksum taken before and after the change.
- The file written into a worktree is `.claude/settings.local.json`. `.gitignore` line 127 (`.claude/*`, with `!.claude/settings.json` on line 128) ignores it; the planner confirmed that rule with `git check-ignore` when the plan was written, and the executor does not re-run it (Task 6 pins it inside pytest). It must never be staged. The only `.claude/` path that may ever be staged is `.claude/settings.json`; `make sync-dev` output under `.claude/` stays unstaged, and `make verify-sync` must pass before the end.
- Decision for the approver (consumer unknown): the "stays untracked" guarantee rests on this repository's `.gitignore` rule above, and the worktree step is written for the origin repository of a claim, which is this repository. In another repository without that rule the file would be untracked but not ignored; this plan does not add an ignore check to the writer, because every existing happy-path test builds a fixture repository without that rule and would then print a warning. Task 6 pins the rule in this repository instead.
- Keep the contract rule "send nothing when unsure" for person sessions and for any worker that still shows text in its input box: no line of `src/superclaude/core/WORKER-CONTRACT.md` is removed or reworded by this plan, and the lines holding the input veto and the idle, empty prompt gates stay byte-identical.
- Overlap with issue 949 (open, plan approved; per the source it also edits `orca_worktree.py` in its Tasks 10 to 12, the `enforce` subcommand and Wave 8): the order is that this change goes after 949's pull request or lands in separate code that touches none of 949's lines. Here the new code is one new function placed next to `write_record`, one added call inside `finish()`, one new entry in `WARNING_ORDER`, and appended tests and docs; `cmd_launch`, `enforcement_preflight`, `read_settings` and `install_l2` are not touched. When the first version of this plan was written, `git log origin/integration..ironbelly/issue-949` was empty and 949's plan was not readable from this worktree, so the line ranges 949 will edit are UNVERIFIED; Task 1's start condition therefore asks for evidence from 949's branch before any edit. Whoever lands second rebases on `origin/integration` and re-runs the test files named in Tasks 5 and 6.
- Workers already running when this change ships (issues 468, 942, 949 and 950) keep Claude Code's prompt suggestions until they are restarted: the file is read when a session starts, and the writer does not touch a running session. A worker started in a worktree that the worktree step did not prepare is not covered either.
- Facts from the official documentation (read by the coordinator on 2026-11-30, quoted in `./source.md`): `promptSuggestionEnabled` is a settings key allowed in user, project, local and managed files; `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION` set to `false` takes precedence over it, with off values `0`, `false`, `no`, `off` in any casing. NOT verified: whether one switch removes both the startup example and the next-prompt suggestion, the setting's default and complete allowed values, and whether a value in the settings `env` block is read before the suggestion feature starts. The plan writes the boolean `false` for the setting and the string `"false"` for the environment entry (settings `env` values are strings; this type choice is UNVERIFIED), and no document written by this plan states the result as established: the contract bullet says the file is intended to switch suggestions off, until the live check in Task 7 has been run.
- Decisions recorded by the planner, for the approver to accept or change: a failed or refused settings write is a warning (`W-WORKER-SETTINGS-FAILED`) and never changes the worktree `status`, matching the rule that every worktree-step failure is a warning (`src/superclaude/skills/sc-issue-protocol/SKILL.md`, Wave 7); the contract gets one bullet that states the coverage limit and does not require a coordinator to prepare other worktrees, because no step exists that prepares a worktree without an issue number and claim folder; an existing invalid or unsafe settings file is never rewritten.
- Not in scope: the technical reference and design documents that restate the worktree warning codes (`docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` lines 547, 1411 and 1621, and `docs/designs/sc-issue-claim-pipeline-flag.md` line 287) are not pinned by tests and are a follow-up; a new subcommand that prepares worktrees made by other paths is not built; the definition of "empty prompt" proposed by the earlier troubleshoot report for issue 942 is a separate change.
- The live check in Task 7 needs a disposable Claude Code session and `orca terminal read`, which the launch-level guard forbids an executor session from running; Task 7 therefore writes the procedure and a person or an authorized coordinator runs it. Whether `orca agent launch` accepts a launch without `--prompt` is UNVERIFIED; Task 7 names the fallback.
Start sha: 9c2ba1e7ddfcfd986c159bc8b8a037dff0286642
Diff against the start snapshot: diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index 036d78d7e..de99bdcc4 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -2641,3 +2641,296 @@ def test_pending_refuses_a_level_outside_the_guard_words(home: Path) -> None:
     )
     assert proc.returncode == 2
     assert not _pending_dir(home).exists()
+
+
+# --- worker settings (issue 942) -----------------------------------------------
+
+WS_FILE = ".claude/settings.local.json"
+WS_EXPECTED = (
+    "{\n"
+    '  "promptSuggestionEnabled": false,\n'
+    '  "env": {\n'
+    '    "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION": "false"\n'
+    "  }\n"
+    "}\n"
+)
+
+
+def ws_reused(fake: FakeOrca, git_repo: Path) -> Path:
+    """A real linked worktree that Orca lists, so the step reuses it."""
+    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
+    fake.respond("worktree-list", {"stdout": listing(main_row(git_repo), row(wt))})
+    return wt
+
+
+def ws_write(wt: Path, content: str | bytes, mode: int | None = None) -> Path:
+    target = wt / WS_FILE
+    target.parent.mkdir(exist_ok=True)
+    if isinstance(content, bytes):
+        target.write_bytes(content)
+    else:
+        target.write_text(content, encoding="utf-8")
+    if mode is not None:
+        target.chmod(mode)
+    return target
+
+
+def test_ws_new_file_for_a_created_worktree_without_a_claude_directory(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = created_scene(fake_orca, git_repo)
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    # The fake Orca answers no terminal call, so only the cosmetic tab warning shows.
+    assert data["status"] == "created"
+    assert "W-WORKER-SETTINGS-FAILED" not in (data["warning"] or "") + data["detail"]
+    assert not (wt / WS_FILE).parent.is_symlink()
+    assert (wt / WS_FILE).read_text(encoding="utf-8") == WS_EXPECTED
+    assert git(wt, "ls-files", "--", WS_FILE) == ""  # never tracked by the step
+
+
+def test_ws_merge_keeps_other_keys_nested_env_and_order(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    ws_write(
+        wt,
+        json.dumps(
+            {
+                "permissions": {"allow": ["Bash(ls)"], "deny": []},
+                "env": {"FOO": "1", "NESTED": "x"},
+                "model": "m",
+            }
+        ),
+    )
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["status"] == "reused" and data["warning"] is None
+    merged = json.loads((wt / WS_FILE).read_text(encoding="utf-8"))
+    assert merged["permissions"] == {"allow": ["Bash(ls)"], "deny": []}
+    assert merged["model"] == "m"
+    assert list(merged) == ["permissions", "env", "model", "promptSuggestionEnabled"]
+    assert list(merged["env"]) == [
+        "FOO",
+        "NESTED",
+        "CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION",
+    ]
+    assert merged["promptSuggestionEnabled"] is False
+    assert merged["env"]["CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"] == "false"
+
+
+@pytest.mark.parametrize("stored", [True, 0, "true"], ids=["true", "zero", "string"])
+def test_ws_owned_keys_are_overwritten(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, stored: object
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    ws_write(
+        wt,
+        json.dumps(
+            {
+                "promptSuggestionEnabled": stored,
+                "env": {"CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION": "true"},
+            }
+        ),
+    )
+    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] is None
+    assert (wt / WS_FILE).read_text(encoding="utf-8") == WS_EXPECTED
+
+
+def test_ws_second_run_changes_nothing(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] is None
+    target = wt / WS_FILE
+    before = (target.read_bytes(), target.stat().st_ino, target.stat().st_mtime_ns)
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["warning"] is None
+    after = (target.read_bytes(), target.stat().st_ino, target.stat().st_mtime_ns)
+    assert after == before
+
+
+def test_ws_existing_mode_is_kept(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    target = ws_write(wt, '{"env": {"TOKEN": "secret"}}', mode=0o600)
+    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] is None
+    assert stat.S_IMODE(target.stat().st_mode) == 0o600
+    written = json.loads(target.read_text(encoding="utf-8"))
+    assert written["env"]["TOKEN"] == "secret"
+    assert written["promptSuggestionEnabled"] is False  # the write happened
+    assert written["env"]["CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION"] == "false"
+
+
+def test_ws_a_new_file_is_world_readable_like_the_other_script_files(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] is None
+    assert stat.S_IMODE((wt / WS_FILE).stat().st_mode) == 0o644
+
+
+@pytest.mark.parametrize(
+    "content",
+    [
+        b"{not json",
+        b"\xff\xfe",
+        b"[1, 2]",
+        b'{"env": [1]}',
+        b"[" * 100000 + b"]" * 100000,
+    ],
+    ids=["invalid-json", "not-utf8", "array", "env-not-object", "too-deep"],
+)
+def test_ws_unusable_existing_file_is_left_as_it_is_and_reported(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, content: bytes
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    target = ws_write(wt, content)
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["status"] == "reused"
+    assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
+    assert "settings.local.json" in data["detail"]
+    assert target.read_bytes() == content
+    assert not list((wt / ".claude").glob("*.tmp"))
+
+
+def test_ws_claude_that_is_a_regular_file_is_reported(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    (wt / ".claude").write_text("not a directory\n")
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["status"] == "reused"
+    assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
+    assert ".claude" in data["detail"]
+    assert (wt / ".claude").read_text() == "not a directory\n"
+
+
+def test_ws_symlinked_claude_directory_is_not_written_through(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    elsewhere = tmp_path / "elsewhere"
+    elsewhere.mkdir()
+    (wt / ".claude").symlink_to(elsewhere)
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
+    assert list(elsewhere.iterdir()) == []
+
+
+def test_ws_symlinked_settings_file_is_not_written_through(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path, tmp_path: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    victim = tmp_path / "victim.json"
+    victim.write_text('{"keep": true}\n')
+    (wt / ".claude").mkdir()
+    (wt / WS_FILE).symlink_to(victim)
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
+    assert victim.read_text() == '{"keep": true}\n'
+    assert (wt / WS_FILE).is_symlink()
+
+
+def test_ws_tracked_settings_file_is_not_modified(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    target = ws_write(wt, '{"theme": "dark"}\n')
+    git(wt, "add", WS_FILE)
+    git(wt, "commit", "-m", "track local settings")
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
+    assert "tracked" in data["detail"]
+    assert target.read_text() == '{"theme": "dark"}\n'
+
+
+def test_ws_a_record_that_points_at_the_main_checkout_gets_no_file(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    (issue_dir / "worktree.json").write_text(
+        json.dumps({"path": str(git_repo), "status": "created"})
+    )
+    fake_orca.respond("worktree-list", {"stdout": "", "stderr": "down\n", "rc": 1})
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["warning"] == "W-ORCA-LIST-FAILED"
+    assert "also W-WORKER-SETTINGS-FAILED" in data["detail"]
+    assert "main checkout" in data["detail"]
+    assert not (git_repo / WS_FILE).exists()
+
+
+def test_ws_write_leaves_no_temp_file_and_replaces_the_file_by_rename(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    target = ws_write(wt, '{"other": 1}\n')
+    inode = target.stat().st_ino
+    assert run_wt(fake_orca, git_repo, issue_dir)["warning"] is None
+    assert target.stat().st_ino != inode  # a copy over the old file keeps the inode
+    assert not list((wt / ".claude").glob("settings.local.json.*.tmp"))
+
+
+@pytest.mark.skipif(os.geteuid() == 0, reason="root ignores directory modes")
+def test_ws_unwritable_claude_directory_is_refused_with_the_file_intact(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    target = ws_write(wt, '{"other": 1}\n')
+    (wt / ".claude").chmod(0o555)
+    try:
+        data = run_wt(fake_orca, git_repo, issue_dir)
+        assert data["warning"] == "W-WORKER-SETTINGS-FAILED"
+        assert target.read_text() == '{"other": 1}\n'
+        assert not list((wt / ".claude").glob("*.tmp"))
+    finally:
+        (wt / ".claude").chmod(0o755)
+
+
+def test_ws_a_narrow_file_is_never_published_at_a_wider_mode(
+    monkeypatch: pytest.MonkeyPatch, fake_orca: FakeOrca, git_repo: Path
+) -> None:
+    import importlib.util
+
+    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
+    target = ws_write(wt, '{"env": {"TOKEN": "secret"}}\n', mode=0o600)
+    spec = importlib.util.spec_from_file_location("orca_worktree_ws", SCRIPT)
+    module = importlib.util.module_from_spec(spec)
+    monkeypatch.setitem(sys.modules, spec.name, module)  # dataclasses need it
+    spec.loader.exec_module(module)
+    seen: list[int] = []
+
+    def fail_replace(src: str, dst: object) -> None:
+        seen.append(stat.S_IMODE(os.stat(src).st_mode))
+        raise OSError("injected failure before the rename")
+
+    monkeypatch.setattr(module.os, "replace", fail_replace)
+    state, why = module.prepare_worker_settings(str(wt))
+    assert state == "refused" and "injected failure" in why
+    assert seen == [0o600]  # the temp file never had a wider mode
+    assert target.read_text() == '{"env": {"TOKEN": "secret"}}\n'
+    assert stat.S_IMODE(target.stat().st_mode) == 0o600
+    assert not list((wt / ".claude").glob("*.tmp"))
+
+
+def test_ws_the_file_is_also_written_when_source_is_inside_the_worktree(
+    fake_orca: FakeOrca, git_repo: Path
+) -> None:
+    wt = ws_reused(fake_orca, git_repo)
+    source = wt / ".dev/issues/302"
+    source.mkdir(parents=True)
+    (source / "next-steps.md").write_text("steps\n")
+    data = run_wt(fake_orca, git_repo, source)
+    assert data["status"] == "reused" and data["warning"] is None
+    assert (wt / WS_FILE).read_text(encoding="utf-8") == WS_EXPECTED
+
+
+def test_ws_the_file_is_written_when_the_record_is_reused_after_a_list_failure(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    wt = add_worktree(git_repo, "issue-302", "ironbelly/issue-302")
+    (issue_dir / "worktree.json").write_text(
+        json.dumps({"path": str(wt), "status": "created"})
+    )
+    fake_orca.respond("worktree-list", {"stdout": "", "stderr": "down\n", "rc": 1})
+    data = run_wt(fake_orca, git_repo, issue_dir)
+    assert data["match_key"] == "record" and data["warning"] == "W-ORCA-LIST-FAILED"
+    assert (wt / WS_FILE).read_text(encoding="utf-8") == WS_EXPECTED


Codegraph context
index_state: fresh
checked_at: 2026-12-01T01:28:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-942
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-942
call codegraph only when index_state: fresh, never to widen scope
Orchestrator evidence (not part of the diff): the full file passes (the 187 existing tests unedited and green, no removed line in git diff); a mutation check (finish() call replaced by a constant, since reverted) made 21 of the 23 new cases fail; the two survivors were test_ws_existing_mode_is_kept (flagged in the first review as F1.1 and now fixed: it also asserts the two owned keys were written) and the direct-call patched-os.replace test the task text allows. Earlier blocking finding to re-mark: F1.1 (test_ws_existing_mode_is_kept never asserted that the write happened).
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
