d9189e9029ffb6441d7db8f0cbb706fe3e5ca9aa
Review one task for spec compliance.

Task brief: ## Task 4: Do not report the pre-push hook as owned when its exclude baseline was not written

In `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `check_enforcement` (line 2122) drops the answer of `install_l2(wt)` and reports only `l2_status(wt)`, which does not look at the baseline that `_l2_with_baseline` writes. When `l2_status` says `owned` but `install_l2` answered neither `installed` nor `owned` (the baseline was not written), give `W-L2-ABSENT` with the reason from `install_l2` and say that the hook is installed but will refuse this session's pushes; the note, its remedy text and the `L2 pre-push` layer line of this case do not say that the hook is not in effect or that only the L1 guard applies (M6). In step H6 of `src/superclaude/core/WORKER-CONTRACT.md` (line 500), add that on an `ok` result with the warning `W-L2-ABSENT` the coordinator reports it and its detail to the person, then goes on (M7).

Covers: REQ-1777002

Acceptance criteria:
- With the baseline write failing, the enforce result carries `W-L2-ABSENT` with "the exclude baseline could not be written", says that the hook is installed but will refuse pushes and nowhere that it is not in effect or that only the L1 guard applies (M6), and no line says the hook is owned; this test (in `tests/skills/test_issue_l2_install.py` or `tests/skills/test_issue_orca_worktree.py`) fails without the fix.
- With a successful write the result is unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2122
- `uv run pytest tests/skills/test_issue_l2_install.py tests/skills/test_issue_orca_worktree.py tests/hooks/test_launch_level_pre_push.py -q` passes.


AC ids in order:
T4.AC1: With the baseline write failing, the enforce result carries `W-L2-ABSENT` with "the exclude baseline could not be written", says that the hook is installed but will refuse pushes and nowhere that it is not in effect or that only the L1 guard applies (M6), and no line says the hook is owned; this test (in `tests/skills/test_issue_l2_install.py` or `tests/skills/test_issue_orca_worktree.py`) fails without the fix.
T4.AC2: With a successful write the result is unchanged.
T4.AC3: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2122
T4.AC4: `uv run pytest tests/skills/test_issue_l2_install.py tests/skills/test_issue_orca_worktree.py tests/hooks/test_launch_level_pre_push.py -q` passes.
Global constraints: 

- This plan is Part 1 of 4 inside issue 1777, one pull request per part. The other parts are not implemented here and no follow-up issue is filed for them.
- Part 2, input checks: C-0797, C-0798, C-0799, C-0800, C-0801, C-0806, C-0813, C-0815.
- Part 3, per-script correctness: C-0802, C-0803, C-0804, C-0805, C-0807, C-0808, C-0809, C-0810, C-0812, C-0814, C-0816, C-0817, C-0818.
- Part 4, cross-script cleanup: C-0856, C-0857, C-0858, C-0859, C-0860.
- C-0811 is already fixed by PR 1835 (commit 19739c3ac8).
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Open pull request 2025 also edits `orca_worktree.py` near line 1019; keep the change there small.


Start sha: d9189e9029ffb6441d7db8f0cbb706fe3e5ca9aa
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 04e8cf81f3..b66376eca0 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -497,7 +497,7 @@ These duties apply only to an issue that the issue watcher claimed with `/sc:iss
   3. **H3 Eligibility.** Run `claim-status --repo <the issue's repo> <N>` (approval, assignment, labels, live Status). Read the watcher store's `claimed` entry (read-only), write its approval event into the handoff with `handoff-mark` (`approval_event_id`, a write without a state change), and refuse when the handoff `level` differs from the level in the watcher's launch prompt for the issue (the `launch_prompt` of the `claimed` entry, which belongs to that launch attempt, or for an older entry that has none the kept claim line in `launch-prompts.json`, which counts as a mismatch when it disagrees with the `Level:` line of `next-steps.md`, because a re-arm can leave a line from an earlier attempt), or, when neither exists, from the `Level:` line of the claim's `next-steps.md` in the issue folder, which is its copy (`full --submit` in any of them is `full-submit` in the handoff); the store keeps no pipeline value of its own and `claim-status` prints none, so the launch prompt is the source. Any mismatch: record the `error_code`, report it, start nothing.
   4. **H4 Count agents.** Run `orca terminal list --worktree path:<the worktree> --json` and `worker-list` (both read-only). The only agent allowed is the claim session. Recovery exception: when the handoff is already `start-reserved` or `coordinator-agent-started`, or a not-yet-`settled` adoption row for it exists, an agent that `worker-list` shows as this handoff's own Dispatch (or the Dispatch the adoption row names) is not foreign, because the coordinator started it; skip H5 to H8 for that handoff and go to the H9 reconciliation (to H10 for a handoff already `coordinator-agent-started`; a handoff already `cleaned-up` runs only the settlement part of H10, that is `adopt-mark --state settled`, then `handoff-mark --to settled`, under the conditions of H10, and never H5 to H9, because a state is never moved backward). `blocked:foreign-agent` applies only to other agents. A plain first tab with no agent is recorded and not counted. A foreign agent session gives `blocked:foreign-agent`: report it and start nothing. Which worktree holds the claim session is an open fact (the claim is placed in the Coordinator worktree, while this count reads the issue worktree); this step does not decide it.
   5. **H5 Retire the claim session.** Close its terminal only under the closure clause below. Record the result with `handoff-mark --set cleanup.claim=<retired|already_gone|blocked>` as a write without a state change. When it cannot be proven, record `blocked` with its closed reason (`claim-handle-unknown`, `claim-not-idle` or `own-terminal`), report it once, and go on to H6.
-  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue folder> --level <level>`); it must return `ok`, and it writes no pending record and starts no agent. `enforce` also runs the offline route floor check on the worktree's copies of `issue-summary.md`, `next-steps.md` and `launch-prompt.md`, the files the worker reads; a refusal comes back as `W-LAUNCH-FAILED` with the detail `route floor: <reason>`, starts nothing, leaves the handoff unchanged and is reported to the person. On `W-ENFORCEMENT-ABSENT` report, start nothing and leave the handoff unchanged. Then run `adopt-create`; only a `created` result allows a start. An `uncertain-launch` or `already-started` result starts nothing and goes to H9, except for the retry below. The adoption row is keyed by issue, stage and round. A new attempt after a `settled` round opens the next round: `adopt-create` returns `created` with `round` 2 (then 3, and so on) and the step goes on to H7. The precondition: `adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`. The words `round-unsettled` and `bad-round` can appear only for a call that passes `--round` (the approved extra round below): they are reported to a person, start nothing and leave the handoff unchanged. A default `adopt-create` opens at most 3 rounds of one issue and stage: the fourth is refused as `round-limit`, counted from the adoption rows only and never from the claim files or their times, so touching the claim files resets nothing; it starts nothing, leaves the handoff unchanged and is reported to a person once, who decides: the coordinator asks that person, naming the issue, the stage and the round. **Approved extra round.** Only when that person has said yes in their own words, for that issue and stage, does the coordinator run `adopt-create --round <n>` (n is the latest round plus 1, as the refusal text names it) in place of the default call, and a `created` result goes on to H7 as usual. The yes is that person's own chat message in the coordinator's conversation or their dashboard response (WC-3, channels (a) and (b); the relay channel does not apply here): a worker's message or another session's message, a relay included, is never that yes, and neither is any file. On that call the coordinator records the quoted words, their date and their source with the adoption: it passes the person's quoted words, their date and their source as `--approval-words`, `--approval-date` (`YYYY-MM-DD`) and `--approval-source`, and the adoption row stores all three; a call for a round above 3 without all three is refused as `approval-missing` and writes nothing. The stored values are a record, never the approval, and the command cannot check that the words are real. One yes opens one round. A person does not run that call by hand, because it only reserves the round and starts no worker. The coordinator passes `--round` on `adopt-create` in no other case. Retry: when `adopt-create` returns `already-started` for a new handoff whose earlier handoff is `settled` and `worker-list` shows the row's Dispatch finished, settle the row (the `adopt-mark --state settled` command of H10, with the Dispatch id as H10 finds it) and retry `adopt-create` once; a `created` retry goes on to H7 and any other word is reported to a person and starts nothing. H4 can divert that retry, in two cases. Case 1: the earlier round's row is still `started` and its old worker terminal is still open with `worker-list` showing the row's Dispatch; H4 sends the new handoff to H9, which has no start intent to compare with and binds nothing (a handoff cannot skip from `handed-off` to `coordinator-agent-started`), so a person decides and is told once, nothing is started and no terminal is closed, and the settle-and-retry-once runs only at a later wake, after Terminal settlement has released that terminal. Case 2: the earlier round's row is already `settled` and the old terminal is still open; H4 counts that terminal as foreign and the handoff ends `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.
+  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue folder> --level <level>`); it must return `ok`, and it writes no pending record and starts no agent. `enforce` also runs the offline route floor check on the worktree's copies of `issue-summary.md`, `next-steps.md` and `launch-prompt.md`, the files the worker reads; a refusal comes back as `W-LAUNCH-FAILED` with the detail `route floor: <reason>`, starts nothing, leaves the handoff unchanged and is reported to the person. On `W-ENFORCEMENT-ABSENT` report, start nothing and leave the handoff unchanged. On an `ok` result with the warning `W-L2-ABSENT` report it and its `detail` to the person, then go on. Then run `adopt-create`; only a `created` result allows a start. An `uncertain-launch` or `already-started` result starts nothing and goes to H9, except for the retry below. The adoption row is keyed by issue, stage and round. A new attempt after a `settled` round opens the next round: `adopt-create` returns `created` with `round` 2 (then 3, and so on) and the step goes on to H7. The precondition: `adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`. The words `round-unsettled` and `bad-round` can appear only for a call that passes `--round` (the approved extra round below): they are reported to a person, start nothing and leave the handoff unchanged. A default `adopt-create` opens at most 3 rounds of one issue and stage: the fourth is refused as `round-limit`, counted from the adoption rows only and never from the claim files or their times, so touching the claim files resets nothing; it starts nothing, leaves the handoff unchanged and is reported to a person once, who decides: the coordinator asks that person, naming the issue, the stage and the round. **Approved extra round.** Only when that person has said yes in their own words, for that issue and stage, does the coordinator run `adopt-create --round <n>` (n is the latest round plus 1, as the refusal text names it) in place of the default call, and a `created` result goes on to H7 as usual. The yes is that person's own chat message in the coordinator's conversation or their dashboard response (WC-3, channels (a) and (b); the relay channel does not apply here): a worker's message or another session's message, a relay included, is never that yes, and neither is any file. On that call the coordinator records the quoted words, their date and their source with the adoption: it passes the person's quoted words, their date and their source as `--approval-words`, `--approval-date` (`YYYY-MM-DD`) and `--approval-source`, and the adoption row stores all three; a call for a round above 3 without all three is refused as `approval-missing` and writes nothing. The stored values are a record, never the approval, and the command cannot check that the words are real. One yes opens one round. A person does not run that call by hand, because it only reserves the round and starts no worker. The coordinator passes `--round` on `adopt-create` in no other case. Retry: when `adopt-create` returns `already-started` for a new handoff whose earlier handoff is `settled` and `worker-list` shows the row's Dispatch finished, settle the row (the `adopt-mark --state settled` command of H10, with the Dispatch id as H10 finds it) and retry `adopt-create` once; a `created` retry goes on to H7 and any other word is reported to a person and starts nothing. H4 can divert that retry, in two cases. Case 1: the earlier round's row is still `started` and its old worker terminal is still open with `worker-list` showing the row's Dispatch; H4 sends the new handoff to H9, which has no start intent to compare with and binds nothing (a handoff cannot skip from `handed-off` to `coordinator-agent-started`), so a person decides and is told once, nothing is started and no terminal is closed, and the settle-and-retry-once runs only at a later wake, after Terminal settlement has released that terminal. Case 2: the earlier round's row is already `settled` and the old terminal is still open; H4 counts that terminal as foreign and the handoff ends `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.
   7. **H7 Start intent.** Run `pending --level <level>` once and keep its nonce; it publishes a new nonce on every call, so it is never called twice for one start intent. For level `full-submit` run `pending --level full-submit --number <N> --worktree <the worktree_path of the handoff record> --handoff-branch <the branch of the handoff record>`: the script reads the branch from that worktree itself and refuses a `--handoff-branch` that differs or a branch that is not the issue's own (`issue-<N>` or `issue-<N>-...` as the last path component), so the handoff value is only a cross-check and the worker never supplies the branch. The record it writes (`full-submit`, a newline, the branch) is what lets the launch-level guard and the git pre-push hook allow pushes to that one branch and no other. The other levels take no `--number`, `--worktree` or `--handoff-branch`. Then run `handoff-mark --to start-reserved --expect-revision <n> --set execution.nonce=<nonce> --set execution.start_intent_id=<id>`. That mark creates the start-intent file itself; the coordinator never creates it. After a crash a repeated mark that finds the file returns `blocked` with `intent-exists`: do not call `pending` again, go to H9. A second mark on a record already at `start-reserved` returns `conflict` or a refusal and creates no second intent. A refused mark creates no file, so it never burns the one start.
   8. **H8 Start.** Build the brief with `superclaude.cli.issue_pipeline.brief` (`build` with `level` and the nonce; the `launch` row) and run `worker-start --worktree path:<the exact worktree> --agent claude --spec <the brief>`, as for level `none`. A timeout never removes the intent or the pending record. A reply that is lost or not ready: `adopt-mark --state uncertain`, then H9.
   9. **H9 Read back.** Run `worker-list`: exactly one Dispatch in this worktree newer than the start intent gives the `dispatch_id` and the `run_id`, both read from Orca and never from a file. Then `adopt-mark --state started --dispatch-id <id>` and `handoff-mark --to coordinator-agent-started` with the Dispatch id, and write the `by-dispatch/<dispatch_id>` pointer. On a recovery, write only what is missing: when the adoption row already names this Dispatch as `started` or `settled` (`adopt-mark --state started` refuses a second `started`, and a `started` after `settled`, with `bad-move`), skip that mark and go on; when the handoff is already `coordinator-agent-started` with this Dispatch id, skip its mark too. Zero or several matches: a person decides, and nothing starts a second time. A start is never retried for an `uncertain` adoption row; resolve it by reading `worker-list`.
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 01a4e239e3..8f79fcf1e0 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -208,7 +208,7 @@ The `launch` subcommand of `orca_worktree.py` is a retired manual path. The clai
 | `W-LAUNCH-FAILED` | re-run the manual launch; the hand command is printed for reference (an agent started by hand is not governed by the hook) |
 | `W-LAUNCH-NOT-CCSESSION` | this agent is NOT behind the ccsession shim, or could not be verified; close it. Orca's Claude command must be the ccsession-orca wrapper |
 | `W-ENFORCEMENT-ABSENT` | the manual launch was refused and no agent was started; fix each condition the `detail` names (most are fixed by running `superclaude install`; a stale installed guard or registration needs `superclaude install --force`), then launch again |
-| `W-L2-ABSENT` | the L2 pre-push hook is not in effect for this worktree, so the limits are enforced by the L1 guard only |
+| `W-L2-ABSENT` | two cases. When the `detail` says the hook is installed but may refuse this session's pushes (its exclude baseline was not written): clear that reason and claim again. Otherwise the L2 pre-push hook is not in effect for this worktree, so the limits are enforced by the L1 guard only |
 
 When a handoff for the issue is already open and the stage is `implement` (a re-armed claim), read it with `handoff-show`. Only when that open handoff's outcome is `ready`: create no new handoff and write the file `continue.md` with the one line `continue: implement` into the worktree copy of the issue folder that Wave 7 made, `<wt>/.dev/issues/<N>/continue.md` (`<wt>` is the `path` Wave 7 printed), never into the claim checkout folder `<D>`. The coordinator reads `continue.md` from the worktree only. When that open handoff's outcome is `failed` or `blocked`, write nothing, print the stored reason and say that a person settles the record first: such a handoff never starts an agent, so a `continue.md` would sit in a worktree with no agent.
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 4b4a269421..aea6cdba29 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1009,12 +1009,21 @@ IR7_REFUSAL = (
 )
 
 
-def remedy(code: str) -> str:
-    """REMEDY[code], or the IR-7 refusal text for W-L2-ABSENT when IR7_REFUSE is on (FR-062)."""
-    return IR7_REFUSAL if code == "W-L2-ABSENT" and IR7_REFUSE else REMEDY[code]
+def remedy(code: str, text: str = "") -> str:
+    """The remedy of ``code``; W-L2-ABSENT has its own for IR-7 refusal (FR-062) and for
+    a hook that is linked but has no fresh exclude baseline."""
+    if code == "W-L2-ABSENT" and IR7_REFUSE:
+        return IR7_REFUSAL
+    if code == "W-L2-ABSENT" and text.startswith(L2_UNBASELINED_WHY):
+        return L2_UNBASELINED_REMEDY
+    return REMEDY[code]
 
 
 L2_ABSENT_WHY = "the owned L2 pre-push hook is not in effect for this worktree: "
+L2_UNBASELINED_WHY = (
+    "the owned L2 pre-push hook is installed but may refuse this session's pushes: "
+)
+L2_UNBASELINED_REMEDY = "clear the reason above and claim the issue again"
 # IR-4: what the claim checks before a governed launch. It reads files and the
 # environment only and never edits any configuration.
 GUARD_COMMAND = "~/.claude/hooks/launch-level-guard.sh"
@@ -1776,6 +1785,11 @@ def session_report(
         "launch-level state prints the exact rm command)"
     )
     state, reason = l2
+    if state == "unbaselined":
+        return release, [
+            "L1 guard: effective (the IR-4 preflight passed)",
+            f"L2 pre-push: installed, may refuse this session's pushes ({reason})",
+        ]
     l2_line = (
         "L2 pre-push: owned (the launch-level pre-push hook, version 1, refuses "
         "this session's pushes to main and master)"
@@ -2009,8 +2023,8 @@ def record_launch(
 def launch_result(status: str, notes: list[tuple[str, str]], **fields: object) -> dict:
     """One launch JSON object; ``warning`` is the first code, the rest go in detail."""
     warning = notes[0][0] if notes else None
-    parts = [f"{notes[0][1]} ({remedy(warning)})"] if notes else []
-    parts += [f"also {c}: {t} ({remedy(c)})" for c, t in notes[1:]]
+    parts = [f"{notes[0][1]} ({remedy(warning, notes[0][1])})"] if notes else []
+    parts += [f"also {c}: {t} ({remedy(c, t)})" for c, t in notes[1:]]
     base: dict = {
         "status": status,
         "warning": warning,
@@ -2119,9 +2133,13 @@ def check_enforcement(
     # Source §3.2 steps 4-6: claim the L2 hook (its answer is advisory), re-check
     # it read-only (that answer is the one reported), and warn when it is not
     # owned. With IR7_REFUSE on, the same note refuses here instead.
-    install_l2(wt)
+    installed, install_reason = install_l2(wt)
     l2, l2_reason = l2_status(wt)
-    l2_notes = [("W-L2-ABSENT", L2_ABSENT_WHY + l2_reason)] if l2 != "owned" else []
+    why = L2_ABSENT_WHY
+    # l2_status does not read the exclude baseline, so keep the installer's failure.
+    if l2 == "owned" and installed not in ("installed", "owned"):
+        l2, l2_reason, why = "unbaselined", install_reason, L2_UNBASELINED_WHY
+    l2_notes = [("W-L2-ABSENT", why + l2_reason)] if l2 != "owned" else []
     if IR7_REFUSE and l2_notes:
         return (
             launch_result("failed", l2_notes, enforcement_hook="installed"),
diff --git a/tests/skills/test_issue_l2_install.py b/tests/skills/test_issue_l2_install.py
index fb4fbe6d32..be75437964 100644
--- a/tests/skills/test_issue_l2_install.py
+++ b/tests/skills/test_issue_l2_install.py
@@ -640,6 +640,41 @@ def test_ir7_l2_switch(
             assert "W-L2-ABSENT" not in data["detail"]
 
 
+def test_enforce_does_not_report_owned_when_the_baseline_was_not_written(
+    fake_orca, git_repo, issue_dir, monkeypatch, capsys
+):
+    import argparse
+    import json
+
+    wt = launch_tests.launch_scene(fake_orca, git_repo, issue_dir)
+    module = _load()
+    for key, value in fake_orca.env(SC_ORCA_SHIM_INTERVAL="0").items():
+        monkeypatch.setenv(key, value)
+    monkeypatch.chdir(git_repo)
+    # The launch fixture's uv is a no-op; the installer needs the real selector.
+    (fake_orca.tools / "uv").unlink()
+    monkeypatch.setenv("UV_PYTHON", sys.executable)
+    monkeypatch.setenv("UV_PYTHON_DOWNLOADS", "never")
+    for origin in (HOOK, SELECTOR):
+        target = fake_orca.home / ".claude/hooks" / origin.name
+        shutil.copyfile(origin, target)
+        target.chmod(0o755)
+    assert module.install_l2(str(wt))[0] == "installed"
+    why = "the exclude baseline could not be written: No space left on device"
+    monkeypatch.setattr(module, "_l2_write_exclude_baseline", lambda *a: why)
+    args = argparse.Namespace(
+        source=str(issue_dir), number=launch_tests.NUMBER, level="full", submit=False
+    )
+    assert module.cmd_enforce(args) == 0
+    data = json.loads(capsys.readouterr().out)
+    assert data["status"] == "ok" and data["warning"] == "W-L2-ABSENT"
+    assert why in data["detail"]
+    assert "installed but may refuse this session's pushes" in data["detail"]
+    shown = data["detail"] + " ".join(data["layers"])
+    for wrong in ("not in effect", "L1 guard only", "L2 pre-push: owned"):
+        assert wrong not in shown
+
+
 def test_ir7_shipped_switch_is_off():
     assert _load().IR7_REFUSE is False
 

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 575a265ce7..8f79fcf1e0 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -208,7 +208,7 @@ The `launch` subcommand of `orca_worktree.py` is a retired manual path. The clai
 | `W-LAUNCH-FAILED` | re-run the manual launch; the hand command is printed for reference (an agent started by hand is not governed by the hook) |
 | `W-LAUNCH-NOT-CCSESSION` | this agent is NOT behind the ccsession shim, or could not be verified; close it. Orca's Claude command must be the ccsession-orca wrapper |
 | `W-ENFORCEMENT-ABSENT` | the manual launch was refused and no agent was started; fix each condition the `detail` names (most are fixed by running `superclaude install`; a stale installed guard or registration needs `superclaude install --force`), then launch again |
-| `W-L2-ABSENT` | the L2 pre-push hook is not in effect for this worktree, so the limits are enforced by the L1 guard only; when the `detail` says the hook is installed but may refuse this session's pushes (its exclude baseline was not written), clear that reason and claim again |
+| `W-L2-ABSENT` | two cases. When the `detail` says the hook is installed but may refuse this session's pushes (its exclude baseline was not written): clear that reason and claim again. Otherwise the L2 pre-push hook is not in effect for this worktree, so the limits are enforced by the L1 guard only |
 
 When a handoff for the issue is already open and the stage is `implement` (a re-armed claim), read it with `handoff-show`. Only when that open handoff's outcome is `ready`: create no new handoff and write the file `continue.md` with the one line `continue: implement` into the worktree copy of the issue folder that Wave 7 made, `<wt>/.dev/issues/<N>/continue.md` (`<wt>` is the `path` Wave 7 printed), never into the claim checkout folder `<D>`. The coordinator reads `continue.md` from the worktree only. When that open handoff's outcome is `failed` or `blocked`, write nothing, print the stored reason and say that a person settles the record first: such a handoff never starts an agent, so a `continue.md` would sit in a worktree with no agent.
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
index 97b2c054c5..aea6cdba29 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py
@@ -1023,9 +1023,7 @@ L2_ABSENT_WHY = "the owned L2 pre-push hook is not in effect for this worktree:
 L2_UNBASELINED_WHY = (
     "the owned L2 pre-push hook is installed but may refuse this session's pushes: "
 )
-L2_UNBASELINED_REMEDY = (
-    "clear the reason above and claim the issue again; the agent was started"
-)
+L2_UNBASELINED_REMEDY = "clear the reason above and claim the issue again"
 # IR-4: what the claim checks before a governed launch. It reads files and the
 # environment only and never edits any configuration.
 GUARD_COMMAND = "~/.claude/hooks/launch-level-guard.sh"

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T4.AC1 at=src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1027 anchor=src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:2155 chk=n,y,n,n family=remedy-says-agent-started fix=drop the words first=A1 origin=new: enforce prints a remedy that says the agent was started, and enforce starts none.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-issue-protocol/refs/claim.md:211 anchor=src/superclaude/hooks/scripts/launch-level-pre-push.sh:705 chk=n,y,n,n family=warning-table-contradiction fix=split the row first=A1 origin=new: the table still says not in effect for every case of the warning.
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
