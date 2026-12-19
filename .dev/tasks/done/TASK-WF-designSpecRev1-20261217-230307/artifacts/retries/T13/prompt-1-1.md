737fcf58cbeee5ad2f7eb6b0e28f3646a0622ed6
Review one task for spec compliance.

Task brief: ## Task 13: Rename a damaged asks.json instead of overwriting it

In `src/superclaude/cli/asks/store.py` keep `read_store` (lines 48 to 60) unchanged for readers, and before a write (`observe` at line 104 and the other writers of the store) rename an unreadable, non-object or wrong-version `asks.json` to `asks.json.invalid-<UTC time>` and mark rows created afterwards `duplicate_possible: true` until the next complete scan, reusing the existing field (`begin_relay` already sets it for an expired relay). `observe` has one production caller, `relay._scan` at `src/superclaude/cli/asks/relay.py:391`; many tests in `tests/asks/test_asks.py` call it directly. Never rebuild a delivery receipt from memory. Extend `tests/asks/test_asks.py`.

Covers: REQ-989002

Acceptance criteria:
- `uv run pytest tests/asks/test_asks.py -v` passes with new tests: a corrupt file is renamed to `asks.json.invalid-<time>` and not overwritten; rows created after the rename carry `duplicate_possible: true`; a valid ledger is untouched; a successful relay receipt still suppresses a second send.
- No key is added to `asks.json` rows beyond the existing fields (the delivery index stays a delivery index).
- The existing tests `test_a_missing_ask_is_resolved_only_by_a_complete_scan` and `test_a_new_ask_is_open_and_pending_and_seen_twice_is_one_row` still pass.

AC ids (source order): T13.AC1; T13.AC2; T13.AC3
T13.AC1 = `uv run pytest tests/asks/test_asks.py -v` passes with new tests: a corrupt file is renamed to `asks.json.invalid-<time>` and not overwritten; rows created after the rename carry `duplicate_possible: true`; a valid ledger is untouched; a successful relay receipt still suppresses a second send.
T13.AC2 = No key is added to `asks.json` rows beyond the existing fields (the delivery index stays a delivery index).
T13.AC3 = The existing tests `test_a_missing_ask_is_resolved_only_by_a_complete_scan` and `test_a_new_ask_is_open_and_pending_and_seen_twice_is_one_row` still pass.
Global constraints: - Shorthand used by every task. "Design" is `./source.md`, the design spec; "design section N" is its numbered section. "Requirements" is `.dev/brainstorms/20261217-190230-outstanding-decision-ledger/merged-requirements.md` (885 lines, committed together with this plan); "requirements section N" is its numbered section, and FR-, NFR- and INV- ids are defined there (requirements section 11). The requirements file wins on behavior; the design wins on code structure. "Design section 14" is Revision 1, added after the reflect review of the first plan; it wins over design sections 1 to 13 where they conflict, and findings M-1 to M-11 and N-1 to N-6 name its items.
- All code is under `src/superclaude/cli/`; new modules are in `src/superclaude/cli/asks/` unless a task says otherwise. Run tests with `uv run pytest <file> -v`. The regression gate is `make test`, `make lint` (it runs `lint-architecture` first), then `make sync-dev` and `make verify-sync` (`make verify-sync` fails in a fresh checkout until `make sync-dev` has written the `.claude/` copies; M-4), the commands `CLAUDE.md` names. It runs after every package and again at the end (design section 11; M-10). The packages: package 1 is Tasks 1 to 4, package 2 Tasks 5 to 8, package 3 Tasks 9 to 14, package 4 Tasks 15 to 17, package 5 Tasks 18 to 21, package 6 Tasks 22 to 25, package 7 Task 26; the last task of each package ends with that gate. A task is not finished while its own tests or `make lint` fail.
- No second store: `asks.json` gains no key, there is no Decide store and no dashboard store. No new engine module, timer or wake. Ledger code never stages, commits or pushes. Only the owner's own answer closes a decision; automated events, worker completion and Decide output never do.
- Not delivered by this plan (held): edits to `src/superclaude/core/WORKER-CONTRACT.md` (only a patch artifact is prepared), the live checks of requirements section 14.4, any flip of `DASHBOARD_ANSWERS_RELEASED` or `WORKER_SESSION_CLOSURE_RELEASED` (both stay False), and any `classified` event. Worker-session free text and dashboard answers are specified and refused in version 1; they only write flags or exit 2.
- Tests use temporary worktree roots, temporary private state directories and synthetic approval records and never real owner approvals; each ledger test fixture asserts that every writable root is under `tmp_path` (M-7).
- Edit only `src/superclaude/`, `tests/`, `docs/` and `scripts/`, plus the one package file `./artifacts/worker-contract-patch.md` written by Task 25 (M-11); never hand-edit or stage anything under `.claude/` (`make sync-dev` regenerates the gitignored copies; M-4). A claim about code that a task marks UNVERIFIED must be checked by reading the file before the task relies on it.
Start sha: 737fcf58cbeee5ad2f7eb6b0e28f3646a0622ed6
Diff against the start snapshot: diff --git a/src/superclaude/cli/asks/store.py b/src/superclaude/cli/asks/store.py
index 373c4a50c..9a9ae9764 100644
--- a/src/superclaude/cli/asks/store.py
+++ b/src/superclaude/cli/asks/store.py
@@ -60,6 +60,38 @@ def read_store(path: Path) -> dict:
     return data
 
 
+def _set_aside_damaged(path: Path, now: datetime) -> bool:
+    """Rename an unreadable, non-object or wrong-version ledger; True when one was renamed.
+
+    The file becomes ``asks.json.invalid-<UTC time>`` (a ``-<n>`` suffix is added when that name
+    exists, so an earlier invalid file is never overwritten). A missing or valid file is left
+    alone. Only ``observe`` calls this: it is the one writer that can save over a damaged file
+    (``begin_relay`` and ``finish_relay`` find no row in it and return before writing). A rename
+    that fails raises ``OSError``, so the caller never writes over the damaged file.
+    """
+    path = Path(path)
+    try:
+        data = json.loads(path.read_text(encoding="utf-8"))
+    except FileNotFoundError:
+        return False
+    except (OSError, ValueError):
+        data = None
+    if (
+        isinstance(data, dict)
+        and data.get("version") == LEDGER_VERSION
+        and isinstance(data.get("asks"), dict)
+    ):
+        return False
+    stamp = iso_utc(now).replace("-", "").replace(":", "")
+    target = path.with_name(f"{path.name}.invalid-{stamp}")
+    n = 0
+    while target.exists():
+        n += 1
+        target = path.with_name(f"{path.name}.invalid-{stamp}-{n}")
+    path.rename(target)
+    return True
+
+
 def payload_hash(ask: dict) -> str:
     """Hash of what an ask says: a changed payload under the same id is a conflict."""
     body = {
@@ -124,12 +156,18 @@ def observe(
     transcript asks (issue 1324 item a). A row with no key (an ``orca:`` worker row, or a row stored
     before this change) keeps closing as before, so no data migration is needed; it gains a key
     the next time a scan sees it. ``scanned_keys=None`` keeps the old rule for direct callers.
+
+    A damaged ledger file (not JSON, not an object, not version 1) is first renamed to
+    ``asks.json.invalid-<UTC time>`` and never overwritten; the rows this call creates then carry
+    ``duplicate_possible`` (the existing flag of an expired relay), because a receipt that was in
+    the lost file is never rebuilt. Nothing in this module clears the flag.
     """
     stamp = iso_utc(now)
     new: list[str] = []
     resolved: list[str] = []
     closed_excluded: list[str] = []
     with locked(path, lock_name=LOCK_NAME):
+        recovered = _set_aside_damaged(path, now)
         data = read_store(path)
         rows = data["asks"]
         seen = set()
@@ -153,6 +191,9 @@ def observe(
                     "delivery": "open",
                     "resolution": "pending",
                 }
+                if recovered:
+                    # the lost file may hold a receipt: a repeat relay is labelled, not hidden
+                    rows[ask_id]["duplicate_possible"] = True
                 new.append(ask_id)
                 continue
             row["last_seen"] = stamp
diff --git a/tests/asks/test_asks.py b/tests/asks/test_asks.py
index 63fd07a96..dc1b4b0c6 100644
--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -299,6 +299,127 @@ def test_an_expired_relaying_pass_is_taken_over_and_never_counts_as_answered(fil
     assert row["duplicate_possible"] is True and row["resolution"] == "pending"
 
 
+# --- a damaged ledger file is set aside, never overwritten -------------------------------
+
+DAMAGED = [
+    pytest.param(b"{not json", id="not-json"),
+    pytest.param(b"[1, 2]", id="not-an-object"),
+    pytest.param(b'{"version": 2, "asks": {}}', id="wrong-version"),
+    pytest.param(b'{"version": 1, "asks": []}', id="asks-not-an-object"),
+    pytest.param(b"\xff\xfe\x00", id="not-utf8"),
+]
+
+
+def invalid_files(ledger_file):
+    return sorted(ledger_file.parent.glob(f"{ledger_file.name}.invalid-*"))
+
+
+@pytest.mark.parametrize("content", DAMAGED)
+def test_a_damaged_ledger_is_renamed_not_overwritten_and_new_rows_are_duplicate_possible(
+    tmp_path, files, content
+):
+    ledger_file, _ = files
+    assert ledger_file.is_relative_to(tmp_path)
+    ledger_file.parent.mkdir(parents=True, exist_ok=True)
+    ledger_file.write_bytes(content)
+    # readers still see an empty ledger and never rename anything
+    assert store.read_store(ledger_file) == {"version": 1, "asks": {}}
+    assert ledger_file.read_bytes() == content and invalid_files(ledger_file) == []
+    done = store.observe(ledger_file, [an_ask()], NOW, True)
+    (kept,) = invalid_files(ledger_file)
+    assert kept.name == "asks.json.invalid-20261108T120000Z"
+    assert kept.read_bytes() == content  # the damaged bytes are kept whole
+    assert done["new"] == ["ask1:S1:rec:u-1#0"]
+    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
+    assert row["duplicate_possible"] is True
+    assert "[ASK-RELAY]" in relay.format_body(row)
+    assert "may already have been sent" in relay.format_body(row)
+
+
+def test_an_existing_invalid_file_is_never_overwritten(tmp_path, files):
+    ledger_file, _ = files
+    assert ledger_file.is_relative_to(tmp_path)
+    ledger_file.parent.mkdir(parents=True, exist_ok=True)
+    for i, content in enumerate([b"first damage", b"second damage", b"third damage"]):
+        ledger_file.write_bytes(content)
+        store.observe(ledger_file, [], NOW, True)  # same second every time
+        assert len(invalid_files(ledger_file)) == i + 1  # each one is a new file
+    assert sorted(f.read_bytes() for f in invalid_files(ledger_file)) == [
+        b"first damage",
+        b"second damage",
+        b"third damage",
+    ]
+
+
+def test_a_missing_ledger_is_not_renamed_and_its_rows_carry_no_flag(tmp_path, files):
+    ledger_file, _ = files
+    assert ledger_file.is_relative_to(tmp_path)
+    store.observe(ledger_file, [an_ask()], NOW, True)
+    assert invalid_files(ledger_file) == []
+    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
+    assert "duplicate_possible" not in row
+
+
+def test_a_valid_ledger_is_untouched_by_the_recovery_step(tmp_path, files):
+    ledger_file, _ = files
+    assert ledger_file.is_relative_to(tmp_path)
+    store.observe(ledger_file, [an_ask()], NOW, True)
+    before = ledger_file.read_bytes()
+    store.observe(ledger_file, [an_ask()], NOW, True)  # nothing new to say
+    assert ledger_file.read_bytes() == before
+    assert invalid_files(ledger_file) == []
+    store.observe(ledger_file, [an_ask(S9_ASK, row_id="transcript:S9")], NOW, True)
+    rows = store.read_store(ledger_file)["asks"]
+    assert all("duplicate_possible" not in r for r in rows.values())
+    assert invalid_files(ledger_file) == []
+
+
+def test_a_successful_receipt_still_suppresses_a_second_send_and_adds_no_key(
+    tmp_path, files
+):
+    ledger_file, _ = files
+    assert ledger_file.is_relative_to(tmp_path)
+    ask_id = "ask1:S1:rec:u-1#0"
+    store.observe(ledger_file, [an_ask()], NOW, True)
+    assert store.begin_relay(ledger_file, ask_id, NOW) is True
+    store.finish_relay(ledger_file, ask_id, NOW, True, "msg_1")
+    store.observe(ledger_file, [an_ask()], NOW + timedelta(minutes=5), True)
+    assert store.begin_relay(ledger_file, ask_id, NOW) is False
+    assert store.pending_relays(ledger_file, NOW) == []
+    row = store.read_store(ledger_file)["asks"][ask_id]
+    assert (row["delivery"], row["receipt"]) == ("delivered", "msg_1")
+    assert set(row) == {
+        "ask_id",
+        "kind",
+        "row_id",
+        "question",
+        "options",
+        "payload_hash",
+        "project_key",
+        "first_seen",
+        "last_seen",
+        "run_id",
+        "delivery",
+        "resolution",
+        "delivered_at",
+        "receipt",
+    }
+    assert invalid_files(ledger_file) == []
+
+
+@pytest.mark.parametrize("call", ["begin", "finish"])
+def test_the_relay_writers_never_save_over_a_damaged_ledger(tmp_path, files, call):
+    ledger_file, _ = files
+    assert ledger_file.is_relative_to(tmp_path)
+    ledger_file.parent.mkdir(parents=True, exist_ok=True)
+    ledger_file.write_bytes(b"{broken")
+    if call == "begin":
+        assert store.begin_relay(ledger_file, "ask1:S1:rec:u-1#0", NOW) is False
+    else:
+        store.finish_relay(ledger_file, "ask1:S1:rec:u-1#0", NOW, True, "msg_1")
+    assert ledger_file.read_bytes() == b"{broken"
+
+
 # --- the precheck and the relay -----------------------------------------------------------
 
 


Codegraph context
index_state: fresh
checked_at: 2026-12-17T23:13:43Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-989
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-989
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols (grep, confirmed by the parent):
- observe (src/superclaude/cli/asks/store.py): one production caller, relay._scan (src/superclaude/cli/asks/relay.py:~391); many tests in tests/asks/test_asks.py call it directly. The new helper _set_aside_damaged is called only from observe.
- duplicate_possible: written at store.py:196 (new), :263 and :265 (begin_relay, existing); read at relay.py:341 (adds the "a copy may already have been sent" line). Nothing clears it anywhere in src today. src/superclaude/cli/coord_watch/ has its own unrelated duplicate_possible field in its own state.
- read_store is unchanged. begin_relay and finish_relay are unchanged.
- Implementer's statement (verify it, do not trust it): the plan text says rows created after the rename carry the flag "until the next complete scan", but no code clears duplicate_possible today, and the implementer chose not to add a clearing rule because (a) no new key is allowed, so a recovery flag cannot be told from begin_relay's flag, and (b) check and send run _scan before the send, so clearing would remove the label before the repeat relay goes out. The acceptance criteria name no clearing test. Judge this against the acceptance criteria as written; a missing clearing rule is blocking only if an acceptance criterion requires it.
- Task evidence: the implementer's log is .dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-230307/artifacts/t13-test.log (test_asks.py 103 passed; tests/asks plus tests/engine 1184 passed; ruff check and format pass; four engine pin tests 106 passed).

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
