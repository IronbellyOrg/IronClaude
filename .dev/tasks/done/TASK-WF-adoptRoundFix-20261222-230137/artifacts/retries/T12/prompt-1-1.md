a3dd822d0b04ddccc6b751ceccf5045d100f968e
Review one task for spec compliance.

Task brief: ## Task 12: Rewrite H4, H6 and H9 in `WORKER-CONTRACT.md` with tests

Depends on: Task 4

Edit `src/superclaude/core/WORKER-CONTRACT.md` after re-reading lines 449 to 495. H4 (line 460): "or an adoption row for it exists" becomes "or a not-yet-`settled` adoption row for it exists"; the H4 sentence that restates the settlement ("that is `handoff-mark --to settled` when `complete` ran or the worktree is gone") becomes "`adopt-mark --state settled`, then `handoff-mark --to settled`", kept under the conditions of H10 (V1-1); H4 gets no `adopt-create` text (pinned by `tests/skills/test_issue_handoff_agreement.py` near lines 105 to 108, which forbids `adopt-create` in H1, H2, H4 and H5 and `full-submit` in H6). H6 (line 462): replace "The adoption row is keyed by issue and stage only and nothing retires it ... (this feature does not change that key)" with the round rule: the key is issue, stage and round; a new attempt after a `settled` round opens the next round; `round-unsettled` and `bad-round` (reachable only by hand with `--round`; H6 passes none) are reported to a person, start nothing and leave the handoff unchanged; when `adopt-create` returns `already-started` for a new handoff whose earlier handoff is `settled` and `worker-list` shows the row's Dispatch finished, settle the row (H10 command, with the Dispatch id from the source Task 13 names, P2-1) and retry `adopt-create` once; and say what the coordinator does when H4 diverts that retry, in two cases (V1-1). Case 1: the earlier round's row is still `started` and its old worker terminal is still open with `worker-list` showing the row's Dispatch; H4 sends the new handoff to H9, which has no start intent to compare with and binds nothing (a handoff cannot skip from `handed-off` to `coordinator-agent-started`), so a person decides and is told once, nothing is started and no terminal is closed, and the settle-and-retry-once runs only at a later wake, after Terminal settlement has released that terminal. Case 2: the earlier round's row is already `settled` and the old terminal is still open; H4 counts that terminal as foreign and the handoff ends `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached; state the precondition sentence (`adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`). H9 (line 465): add "or `settled`" beside `started` where a repeated mark gives `bad-move`, and optionally the sentence that the coordinator passes the round from the run note as `--round` to `adopt-mark --state started`. No `full-submit` text in H6. Write the pin tests first in `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_handoff_agreement.py`.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` no longer contains "nothing retires it" or "this feature does not change that key" and contains the round rule, `round-unsettled`, `bad-round`, the retry-once sentence and the H4 diversion sentence in both cases (V1-1); H4 and H9 read as described and the H4 restatement names `adopt-mark` first.
- New text pins in `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_handoff_agreement.py` check each of those sentences (including the precondition sentence and, for the H4 diversion, the phrases "sends the new handoff to H9" and "ends `blocked:foreign-agent`" (V1-1), plus an absence pin that "is a foreign agent under H4, so the retry is reported as blocked" is not in H6 (V1-1), with `full-submit` still out of H6 as the pin at `tests/skills/test_issue_handoff_agreement.py` line 108 requires); the existing pins at `tests/skills/test_worker_contract.py` lines 791 to 792, 5836 to 5848, 6088 to 6101, 6625 to 6650, 6653 to 6656 and 6687 to 6694, the H4 pin, and the H1 to H10 step splitter (`tests/skills/test_issue_handoff_agreement.py` lines 44 to 56) stay green.
- The contract text names no path that starts with `src/superclaude/`.
- Red and green logs `./artifacts/t12-red.log` and `./artifacts/t12-green.log` exist.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:462

Acceptance criterion ids (in source order):
T12.AC1: `src/superclaude/core/WORKER-CONTRACT.md` no longer contains "nothing retires it" or "this feature does not change that key" and contains the round rule, `round-unsettled`, `bad-round`, the retry-once sentence and the H4 diversion sentence in both cases (V1-1); H4 and H9 read as described and the H4 restatement names `adopt-mark` first.
T12.AC2: New text pins in `tests/skills/test_worker_contract.py` and `tests/skills/test_issue_handoff_agreement.py` check each of those sentences (including the precondition sentence and, for the H4 diversion, the phrases "sends the new handoff to H9" and "ends `blocked:foreign-agent`" (V1-1), plus an absence pin that "is a foreign agent under H4, so the retry is reported as blocked" is not in H6 (V1-1), with `full-submit` still out of H6 as the pin at `tests/skills/test_issue_handoff_agreement.py` line 108 requires); the existing pins at `tests/skills/test_worker_contract.py` lines 791 to 792, 5836 to 5848, 6088 to 6101, 6625 to 6650, 6653 to 6656 and 6687 to 6694, the H4 pin, and the H1 to H10 step splitter (`tests/skills/test_issue_handoff_agreement.py` lines 44 to 56) stay green.
T12.AC3: The contract text names no path that starts with `src/superclaude/`.
T12.AC4: Red and green logs `./artifacts/t12-red.log` and `./artifacts/t12-green.log` exist.
T12.AC5: Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:462
Global constraints: ## Constraints

- Edit only the files named in the tasks. Do not edit `src/superclaude/cli/issue_pipeline/handoff.py`, `release.py`, `claim_status.py`, `approval_line.py`, the watcher's `src/superclaude/cli/issue_watch/record.py`, or the body of `record_create`. No revoke-on-settle, no `round` field on the `adopted` row of `discover`, no round cap, no use of `claimed_at`, and no check that every earlier round is settled (that state is unreachable without a hand edit).
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and `make verify-sync`; stage no file from the dot-claude mirror folder. No new text inside an installed primitive may tell an agent to read a path that starts with `src/superclaude/`.
- Never run `issue-pipeline adopt-*`, `record-*`, `release-worker` or `handoff-create`/`handoff-mark` against the live records under `~/.local/state/superclaude/issue-pipeline`; every test uses a temporary folder (`tmp_path`).
- A launch guard refuses any command line that names the approval-record module file. Run pytest on whole folders only, with `-k` filters, for example `uv run pytest tests/issue_pipeline -q -k "round or settled"` and `uv run pytest tests/skills -q -k "worker_contract or issue_protocol or handoff_agreement"`.
- Red and green logs: tasks that add behaviour write their new tests first, run them before the code change and save that failing output as `./artifacts/t<N>-red.log`; after the change they save the passing output as `./artifacts/t<N>-green.log`. The tasks that only add guard tests for behaviour that already exists when they run (the concurrency task, the crash task, the stage-status vocabulary task, the second-round task and the pending-list task) are green-only: they save only `./artifacts/t<N>-green.log`, because their setup needs the settle transition and the round helpers, so a run on the base tree fails at setup (the move guard `approval_record.py:279-280`, the validity check `approval_record.py:192`), not at the behaviour. The red and green logs of the CLI task are the runtime-entrypoint witness for the closure row: before that task `--state settled` is not a legal choice (`cli.py:130`) and `adopt-create` takes no `--round` (`cli.py:117-123`).
- The troubleshoot status was partial and the hardening closure verdict is blocked (no fix had been run). The independent review of the built change (closure row HC5) is run by the executor's final review and recorded afterwards; it is not a task here.
- The pull request for this work names issue 1626 with `Refs` only.
Start sha: a3dd822d0b04ddccc6b751ceccf5045d100f968e
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index b6e61a5d9..57e56732e 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -457,12 +457,12 @@ These duties apply only to an issue that the issue watcher claimed with `/sc:iss
   1. **H1 Discover.** Run `superclaude issue-pipeline handoff-show <the issue folder> --issue <N>` over the `.dev/issues/*/handoff/` folders of the checkout that ran the claim. It prints a list, because a worktree can have several attempts. Nothing found: nothing to do.
   2. **H2 Validate.** A handoff that is already `cleaned-up` skips this step and goes straight to the settlement part of H10, because its worktree may be gone by then and settling must not wait for it. For any other state the record must have a known schema, closed enums, a mode of 0600, no symlink in its parents, a `worktree_path` that is a canonical Orca worktree of this repository, and an `outcome` equal to `ready`. Each `inputs` hash must equal the sha256 of the file now on disk: `handoff-show` prints the stored path and sha256 of `launch-prompt.md`, `next-steps.md` and `issue-summary.md`, and the coordinator hashes each of those files and compares. The hash covers the claim's copy of each file only; the worktree's own copy of the launch prompt is compared with the claim's at step H6, where `enforce` runs the same stale-prompt comparison as `launch` and a stale prompt refuses the start, and also runs the same route floor check, which judges the worktree's own `next-steps.md` that H2 does not hash. A hash mismatch, a malformed record, or an `outcome` of `failed` or `blocked` is reported to the person and nothing starts. For every record, also run `superclaude issue-pipeline steps-check --next-steps <the claim's copy of next-steps.md> --stage <the record's stage> --level <the record's level>`: the `sha256` it prints must equal the stored hash of `next-steps.md`, and a `refused:<reason>` is a refusal. The stage and level of a record are real for a claim made with `--stage`, because the coordinator adopts only issues the watcher claimed; a claim the watcher did not make is never adopted. A claim of a Ready issue (issue 1057) carries no `--stage`: its chain is the recommended chain, not a stage chain, and Wave 5 step 4b of the claim does not check it, so when the watcher's launch prompt for the issue (the `launch_prompt` of the `claimed` entry, or for an older entry the kept claim line) has no `--stage` word, H2 skips `steps-check` for that record. The live Status is not the test, because the Status of a Ready claim moves to In progress once its worker begins, and a later H2 of the same handoff must keep the exemption. The worktree's own copy of `next-steps.md` is not hashed. A different `steps-check` hash or a `steps-check` refusal is likewise reported to the person and nothing starts. A person's decision to close such a handoff is `handoff-mark --to settled` (allowed from `handed-off` for those two outcomes only).
   3. **H3 Eligibility.** Run `claim-status --repo <the issue's repo> <N>` (approval, assignment, labels, live Status). Read the watcher store's `claimed` entry (read-only), write its approval event into the handoff with `handoff-mark` (`approval_event_id`, a write without a state change), and refuse when the handoff `level` differs from the level in the watcher's launch prompt for the issue (the `launch_prompt` of the `claimed` entry, which belongs to that launch attempt, or for an older entry that has none the kept claim line in `launch-prompts.json`, which counts as a mismatch when it disagrees with the `Level:` line of `next-steps.md`, because a re-arm can leave a line from an earlier attempt), or, when neither exists, from the `Level:` line of the claim's `next-steps.md` in the issue folder, which is its copy (`full --submit` in any of them is `full-submit` in the handoff); the store keeps no pipeline value of its own and `claim-status` prints none, so the launch prompt is the source. Any mismatch: record the `error_code`, report it, start nothing.
-  4. **H4 Count agents.** Run `orca terminal list --worktree path:<the worktree> --json` and `worker-list` (both read-only). The only agent allowed is the claim session. Recovery exception: when the handoff is already `start-reserved` or `coordinator-agent-started`, or an adoption row for it exists, an agent that `worker-list` shows as this handoff's own Dispatch (or the Dispatch the adoption row names) is not foreign, because the coordinator started it; skip H5 to H8 for that handoff and go to the H9 reconciliation (to H10 for a handoff already `coordinator-agent-started`; a handoff already `cleaned-up` runs only the settlement part of H10, that is `handoff-mark --to settled` when `complete` ran or the worktree is gone, and never H5 to H9, because a state is never moved backward). `blocked:foreign-agent` applies only to other agents. A plain first tab with no agent is recorded and not counted. A foreign agent session gives `blocked:foreign-agent`: report it and start nothing. Which worktree holds the claim session is an open fact (the claim is placed in the Coordinator worktree, while this count reads the issue worktree); this step does not decide it.
+  4. **H4 Count agents.** Run `orca terminal list --worktree path:<the worktree> --json` and `worker-list` (both read-only). The only agent allowed is the claim session. Recovery exception: when the handoff is already `start-reserved` or `coordinator-agent-started`, or a not-yet-`settled` adoption row for it exists, an agent that `worker-list` shows as this handoff's own Dispatch (or the Dispatch the adoption row names) is not foreign, because the coordinator started it; skip H5 to H8 for that handoff and go to the H9 reconciliation (to H10 for a handoff already `coordinator-agent-started`; a handoff already `cleaned-up` runs only the settlement part of H10, that is `adopt-mark --state settled`, then `handoff-mark --to settled`, under the conditions of H10, and never H5 to H9, because a state is never moved backward). `blocked:foreign-agent` applies only to other agents. A plain first tab with no agent is recorded and not counted. A foreign agent session gives `blocked:foreign-agent`: report it and start nothing. Which worktree holds the claim session is an open fact (the claim is placed in the Coordinator worktree, while this count reads the issue worktree); this step does not decide it.
   5. **H5 Retire the claim session.** Close its terminal only under the closure clause below. Record the result with `handoff-mark --set cleanup.claim=<retired|already_gone|blocked>` as a write without a state change. When it cannot be proven, record `blocked` with its closed reason (`claim-handle-unknown`, `claim-not-idle` or `own-terminal`), report it once, and go on to H6.
-  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue folder> --level <level>`); it must return `ok`, and it writes no pending record and starts no agent. `enforce` also runs the offline route floor check on the worktree's copies of `issue-summary.md`, `next-steps.md` and `launch-prompt.md`, the files the worker reads; a refusal comes back as `W-LAUNCH-FAILED` with the detail `route floor: <reason>`, starts nothing, leaves the handoff unchanged and is reported to the person. On `W-ENFORCEMENT-ABSENT` report, start nothing and leave the handoff unchanged. Then run `adopt-create`; only a `created` result allows a start. An `uncertain-launch` or `already-started` result starts nothing and goes to H9. The adoption row is keyed by issue and stage only and nothing retires it, so a new attempt at the same issue and stage after an earlier handoff settled also gets `already-started` here: it starts nothing and a person decides (this feature does not change that key).
+  6. **H6 Enforce and reserve.** Run the `enforce` subcommand of the installed `sc-issue-protocol` script (`--number <N> --source <the claim's issue folder> --level <level>`); it must return `ok`, and it writes no pending record and starts no agent. `enforce` also runs the offline route floor check on the worktree's copies of `issue-summary.md`, `next-steps.md` and `launch-prompt.md`, the files the worker reads; a refusal comes back as `W-LAUNCH-FAILED` with the detail `route floor: <reason>`, starts nothing, leaves the handoff unchanged and is reported to the person. On `W-ENFORCEMENT-ABSENT` report, start nothing and leave the handoff unchanged. Then run `adopt-create`; only a `created` result allows a start. An `uncertain-launch` or `already-started` result starts nothing and goes to H9, except for the retry below. The adoption row is keyed by issue, stage and round. A new attempt after a `settled` round opens the next round: `adopt-create` returns `created` with `round` 2 (then 3, and so on) and the step goes on to H7. The precondition: `adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`. The words `round-unsettled` and `bad-round` appear only when a person types `--round` by hand (H6 passes none): they are reported to a person, start nothing and leave the handoff unchanged. Retry: when `adopt-create` returns `already-started` for a new handoff whose earlier handoff is `settled` and `worker-list` shows the row's Dispatch finished, settle the row (the `adopt-mark --state settled` command of H10, with the Dispatch id as H10 finds it) and retry `adopt-create` once; a `created` retry goes on to H7 and any other word is reported to a person and starts nothing. H4 can divert that retry, in two cases. Case 1: the earlier round's row is still `started` and its old worker terminal is still open with `worker-list` showing the row's Dispatch; H4 sends the new handoff to H9, which has no start intent to compare with and binds nothing (a handoff cannot skip from `handed-off` to `coordinator-agent-started`), so a person decides and is told once, nothing is started and no terminal is closed, and the settle-and-retry-once runs only at a later wake, after Terminal settlement has released that terminal. Case 2: the earlier round's row is already `settled` and the old terminal is still open; H4 counts that terminal as foreign and the handoff ends `blocked:foreign-agent`, reported to a person, with nothing started or force-closed and `adopt-create` not reached.
   7. **H7 Start intent.** Run `pending --level <level>` once and keep its nonce; it publishes a new nonce on every call, so it is never called twice for one start intent. For level `full-submit` run `pending --level full-submit --number <N> --worktree <the worktree_path of the handoff record> --handoff-branch <the branch of the handoff record>`: the script reads the branch from that worktree itself and refuses a `--handoff-branch` that differs or a branch that is not the issue's own (`issue-<N>` or `issue-<N>-...` as the last path component), so the handoff value is only a cross-check and the worker never supplies the branch. The record it writes (`full-submit`, a newline, the branch) is what lets the launch-level guard and the git pre-push hook allow pushes to that one branch and no other. The other levels take no `--number`, `--worktree` or `--handoff-branch`. Then run `handoff-mark --to start-reserved --expect-revision <n> --set execution.nonce=<nonce> --set execution.start_intent_id=<id>`. That mark creates the start-intent file itself; the coordinator never creates it. After a crash a repeated mark that finds the file returns `blocked` with `intent-exists`: do not call `pending` again, go to H9. A second mark on a record already at `start-reserved` returns `conflict` or a refusal and creates no second intent. A refused mark creates no file, so it never burns the one start.
   8. **H8 Start.** Build the brief with `superclaude.cli.issue_pipeline.brief` (`build` with `level` and the nonce; the `launch` row) and run `worker-start --worktree path:<the exact worktree> --agent claude --spec <the brief>`, as for level `none`. A timeout never removes the intent or the pending record. A reply that is lost or not ready: `adopt-mark --state uncertain`, then H9.
-  9. **H9 Read back.** Run `worker-list`: exactly one Dispatch in this worktree newer than the start intent gives the `dispatch_id` and the `run_id`, both read from Orca and never from a file. Then `adopt-mark --state started --dispatch-id <id>` and `handoff-mark --to coordinator-agent-started` with the Dispatch id, and write the `by-dispatch/<dispatch_id>` pointer. On a recovery, write only what is missing: when the adoption row already names this Dispatch as `started` (`adopt-mark --state started` refuses a second `started` with `bad-move`), skip that mark and go on; when the handoff is already `coordinator-agent-started` with this Dispatch id, skip its mark too. Zero or several matches: a person decides, and nothing starts a second time. A start is never retried for an `uncertain` adoption row; settle it by reading `worker-list`.
+  9. **H9 Read back.** Run `worker-list`: exactly one Dispatch in this worktree newer than the start intent gives the `dispatch_id` and the `run_id`, both read from Orca and never from a file. Then `adopt-mark --state started --dispatch-id <id>` and `handoff-mark --to coordinator-agent-started` with the Dispatch id, and write the `by-dispatch/<dispatch_id>` pointer. On a recovery, write only what is missing: when the adoption row already names this Dispatch as `started` or `settled` (`adopt-mark --state started` refuses a second `started`, and a `started` after `settled`, with `bad-move`), skip that mark and go on; when the handoff is already `coordinator-agent-started` with this Dispatch id, skip its mark too. Zero or several matches: a person decides, and nothing starts a second time. A start is never retried for an `uncertain` adoption row; resolve it by reading `worker-list`.
   10. **H10 Verify.** Count again as in H4 (the handoff's own Dispatch is the expected agent, not a foreign one): governed starts for the issue at most 1 and live agent sessions reported (expected 1), then `handoff-mark --to cleaned-up`. Later, when `complete` ran or the worktree is gone, `handoff-mark --to settled`. A count of 2 is reported with the terminal handles; nothing is closed automatically.
 
   A handoff whose `outcome` is `failed` or `blocked` is reported and starts nothing. When the coordinator is down the records wait. A coordinator that returns cannot start twice: the start-intent file is an exclusive create and the adoption row refuses a second start.
diff --git a/tests/skills/test_issue_handoff_agreement.py b/tests/skills/test_issue_handoff_agreement.py
index a94bad0b6..403e96686 100644
--- a/tests/skills/test_issue_handoff_agreement.py
+++ b/tests/skills/test_issue_handoff_agreement.py
@@ -218,3 +218,68 @@ def test_a_mutated_text_fails_the_agreement_check(name: str) -> None:
     claim, skill, contract = MUTATIONS[name](*_read())
     with pytest.raises(AssertionError):
         check_texts(claim, skill, contract)
+
+
+# --- issue 1626 (plan Task 12): the adoption row has rounds; H4, H6 and H9 say how --------
+
+_OLD_H6_WORDS = (
+    "nothing retires it",
+    "this feature does not change that key",
+    # the first plan's wrong sentence: an old terminal of the row's own Dispatch is not foreign
+    "is a foreign agent under H4, so the retry is reported as blocked",
+)
+
+_ROUND_PINS = {
+    4: (
+        "a not-yet-`settled` adoption row for it exists",
+        "`adopt-mark --state settled`, then `handoff-mark --to settled`, under the conditions of H10",
+        "`blocked:foreign-agent` applies only to other agents",
+    ),
+    6: (
+        "The adoption row is keyed by issue, stage and round.",
+        "A new attempt after a `settled` round opens the next round",
+        "`round-unsettled` and `bad-round`",
+        "`adopt-create` runs only for a claim `pending-list` lists as `unadopted` with `ready` true in this wake, or for a handoff that is not `settled`",
+        "and retry `adopt-create` once",
+        "H4 sends the new handoff to H9",
+        "the handoff ends `blocked:foreign-agent`",
+    ),
+    9: (
+        "names this Dispatch as `started` or `settled`",
+        "resolve it by reading `worker-list`",
+    ),
+}
+
+
+def check_round_text(contract: str) -> None:
+    steps = _steps(contract)
+    for n, phrases in _ROUND_PINS.items():
+        for phrase in phrases:
+            assert phrase in steps[n][1], f"H{n} lost {phrase!r}"
+    for old in _OLD_H6_WORDS:
+        assert old not in contract, f"the contract still says {old!r}"
+    # the two cases of the diversion are in H6 only, and H4 gets no adopt-create text
+    assert "Case 1:" in steps[6][1] and "Case 2:" in steps[6][1]
+    assert "`adopt-create`" not in steps[4][1]
+    assert "full-submit" not in steps[6][1]
+
+
+def test_the_contract_says_how_the_round_rule_works_in_h4_h6_and_h9() -> None:
+    check_round_text(_read()[2])
+
+
+@pytest.mark.parametrize(
+    ("n", "phrase"), [(n, p) for n, ps in _ROUND_PINS.items() for p in ps]
+)
+def test_losing_a_round_phrase_fails_the_round_check(n: int, phrase: str) -> None:
+    contract = _read()[2]
+    assert phrase in _steps(contract)[n][1]
+    with pytest.raises(AssertionError):
+        check_round_text(contract.replace(phrase, "", 1))
+
+
+@pytest.mark.parametrize("old", _OLD_H6_WORDS)
+def test_putting_an_old_h6_sentence_back_fails_the_round_check(old: str) -> None:
+    contract = _read()[2]
+    with pytest.raises(AssertionError):
+        check_round_text(contract + "\n" + old)
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index ae87fec94..5b6d11968 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -8274,3 +8274,81 @@ def test_the_implement_text_names_no_checkout_path_and_no_orca_command():
         assert "src/superclaude/" not in phrase
         assert not _ORCA_NAME_RE.search(phrase)
         assert not WRITE_VERB_RE.search(phrase)
+
+
+# --- issue 1626 (plan Task 12): the adoption row has rounds; H4, H6 and H9 say how ---------
+
+
+def _step_line(label: str) -> str:
+    found = [ln for ln in _duties().splitlines() if f"**{label}.**" in ln]
+    assert len(found) == 1, f"expected one {label} step"
+    return found[0]
+
+
+_ROUND_RULE_PHRASES = {
+    "H4 Count agents": (
+        "or a not-yet-`settled` adoption row for it exists",
+        "`adopt-mark --state settled`, then `handoff-mark --to settled`, under the conditions of H10",
+    ),
+    "H6 Enforce and reserve": (
+        "The adoption row is keyed by issue, stage and round.",
+        "A new attempt after a `settled` round opens the next round",
+        "`round-unsettled` and `bad-round`",
+        "reported to a person, start nothing and leave the handoff unchanged",
+        "`adopt-create` runs only for a claim `pending-list` lists as `unadopted` with "
+        "`ready` true in this wake, or for a handoff that is not `settled`",
+        "settle the row (the `adopt-mark --state settled` command of H10",
+        "and retry `adopt-create` once",
+        "Case 1: the earlier round's row is still `started`",
+        "H4 sends the new handoff to H9",
+        "a person decides and is told once, nothing is started and no terminal is closed",
+        "after Terminal settlement has released that terminal",
+        "Case 2: the earlier round's row is already `settled`",
+        "the handoff ends `blocked:foreign-agent`",
+    ),
+    "H9 Read back": (
+        "names this Dispatch as `started` or `settled`",
+        "resolve it by reading `worker-list`",
+    ),
+}
+_ROUND_RULE_GONE = (
+    "nothing retires it",
+    "this feature does not change that key",
+    "is a foreign agent under H4, so the retry is reported as blocked",
+)
+
+
+def _round_rule_problems(text: str) -> list:
+    out = []
+    for label, phrases in _ROUND_RULE_PHRASES.items():
+        lines = [ln for ln in text.splitlines() if f"**{label}.**" in ln]
+        if len(lines) != 1:
+            out.append(f"{label}: expected one step")
+            continue
+        out += [f"{label}: {p}" for p in phrases if p not in lines[0]]
+    out += [f"still says: {old}" for old in _ROUND_RULE_GONE if old in text]
+    return out
+
+
+def test_h4_h6_and_h9_state_the_round_rule_and_drop_the_old_key_sentences():
+    assert _round_rule_problems(_duties()) == []
+
+
+@pytest.mark.parametrize(
+    ("label", "phrase"),
+    [(lb, p) for lb, ps in _ROUND_RULE_PHRASES.items() for p in ps],
+)
+def test_round_rule_phrase_deletion_is_detected(label, phrase):
+    line = _step_line(label)
+    assert phrase in line
+    assert _round_rule_problems(_duties().replace(phrase, "", 1))
+
+
+@pytest.mark.parametrize("old", _ROUND_RULE_GONE)
+def test_an_old_round_sentence_coming_back_is_detected(old):
+    assert _round_rule_problems(_duties() + "\n" + old)
+
+
+def test_h6_still_names_no_full_submit_and_h4_no_adopt_create():
+    assert "full-submit" not in _step_line("H6 Enforce and reserve")
+    assert "adopt-create" not in _step_line("H4 Count agents")

Codegraph context
index_state: fresh
checked_at: 2026-12-22T23:08:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1626
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1626
call codegraph only when index_state: fresh, never to widen scope
Dependents of the changed symbols that are not in the diff (Q2b): this task edits src/superclaude/core/WORKER-CONTRACT.md (steps H4, H6 and H9 of the Handoff duty) and adds pins to tests/skills/test_worker_contract.py and tests/skills/test_issue_handoff_agreement.py. The contract's other readers: the three copies of the coordinator-handoff paragraph (Task 14 appends to them) and the installed copy under the project's dot-claude folder (made by make sync-dev in Task 14). Existing pins kept green: tests/skills/test_issue_handoff_agreement.py:105-115 (adopt-create only in H6, no full-submit in H6, the H4 sentence "`blocked:foreign-agent` applies only to other agents"), the H1 to H10 step splitter (:44-56), and the pins of test_worker_contract.py. Evidence logs of this task are in the package artifacts folder: t12-red.log (new pins failing before the contract change), t12-green.log (the plan's filter -k "worker_contract or issue_protocol or handoff_agreement" after the change, 2097 passed) and t12-green-fullfolder-first-run.log (the whole tests/skills folder right after the contract change: 9231 passed and 2 failed, both failures being one pin of the new test in test_issue_handoff_agreement.py that had a lower-case first letter; fixed afterwards and re-run through the filter).
Also changed beyond the plan's literal words, in H9 only: "settle it by reading `worker-list`" became "resolve it by reading `worker-list`" so that `settled` has one meaning (the plan's Task 13 does the same for the Reserve line).
Evidence logs of this task (read-only context for the evidence ACs): /home/coder/workspaces/worktrees/IronClaude/issue-1626/.dev/tasks/to-do/TASK-WF-adoptRoundFix-20261222-230137/artifacts/t12-red.log and t12-green.log (a green-only task has only the green log) in the same folder.
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
