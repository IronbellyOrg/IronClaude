0aa15f4fff0018db9124de87dc7743dfb2b971e0
Review one task for spec compliance.

Task brief: ## Task 2: Give the ask send a sender name, a Run override and a time check

Files: `src/superclaude/cli/asks/policy.py` (`ASK_FROM`, `ASK_SEND`, `ASK_ROOT_GIT`), `src/superclaude/cli/asks/relay.py` (`orca_send`, `_scan`, `send`), `tests/asks/test_asks.py` (the two new relay tests).

A process with no terminal, such as the engine tick, needs `--from` on `orchestration send` (Orca refuses it otherwise: `no_active_sender_terminal`). `policy.ASK_FROM` is the literal `ask-relay`; the `ASK_SEND` template ends `... --body <body> --from ask-relay --json`; `relay.orca_send` builds the same argv with the literal `ask-relay` spelled in its own source (the call-site tests read literals, not imported names). `policy.ASK_ROOT_GIT` is the read `git -C <root> remote get-url origin` with `<root>` an absolute path (`/[^\x00]*`), equal to the template of `coord_watch/policy.py` `WATCH_READ_GIT` (spelled in `asks/policy.py` because `coord_watch/policy.py` imports that file). `relay._scan(sweep, ledger_file, now, run_id=None)` stamps observed asks with `run_id or single_run(payload)`; `relay.send(now, ledger_file, run_ledger_file, sweep, sender, run_id=None, ready=None)` uses `run_id or single_run(payload)` for the pending list and the send target, and when `ready` is given and returns false before a send, that ask is added to `skipped` and left pending (no `begin_relay`, so its delivery state is unchanged). With neither keyword given, `send` behaves as before; `relay_command` in `asks/commands.py` and the existing relay tests keep working. The two new tests are added to `tests/asks/test_asks.py`, one for `run_id` against a scan whose `scope.runs` holds two Runs and one for `ready=lambda: False`; their names contain `send`, so the filter `-k "send or relay"` below selects them.

Acceptance criteria:
- `uv run pytest tests/asks/test_asks.py -q -k "send or relay"` passes: the existing relay tests are unchanged in outcome, `orca_send` puts `--from ask-relay` in the argv it runs, the `run_id` test shows asks are stamped with and sent to the given Run when the scan holds two, and the `ready` test shows the ask is in `skipped`, no send ran and its ledger row is still `open`.
- `check(ASK_SEND, <argv built by orca_send>)` accepts it, and the same argv without `--from`, with another sender name, or with `--from` placed elsewhere is refused.
- `ASK_ROOT_GIT.templates` and `.placeholders` equal those of `coord_watch.policy.WATCH_READ_GIT`.
- The dependents of `relay.send` and `orca_send` (`asks/commands.py` `relay_command`, `tests/lifecycle` through its fake Orca) still work after Task 4 updates the fake.

AC ids (source order): T2.AC1, T2.AC2, T2.AC3, T2.AC4
Global constraints: ## Constraints

- This is a delta plan on top of the finished package `TASK-WF-planSource-20261215-190732`: only the ask-net parts change. The `coordinator-standing` verb group, the `/sc:handoff` command and the restart and closure rules stay as they are. The `## Revision 2` section of `./source.md` lists the corrections that win over the earlier text of the source.
- A first draft of most source and test changes is already in the working tree (a direct edit made before the order to plan). Each task starts from the files it names, reads them in full, corrects them to its acceptance criteria and adds what is missing; no task throws the draft away wholesale. Because the draft is part of each task's start snapshot, a reviewer reads the named files in full, not only the increment.
- Edit `src/superclaude/`, `tests/` and the documents named in the tasks only. The `.claude/` copies come from `make sync-dev` and are never staged. Use `uv run` for every Python command. Nothing in this plan stages, commits or pushes.
- No task runs a live Orca call, and no task edits the Coder repository or its script `coordinator-ensure`. The removal command is tested with fakes only. No secret is printed or written.
- Text written into an installed primitive (`src/superclaude/core/WORKER-CONTRACT.md`, commands, skills) names installed paths only, never a `src/superclaude/...` path.
- The paid-run case C5 keeps its own copy of the old create argv (`LEGACY_NET_CREATE` in `tests/paid/harness.py`); a new paid case that drives a live engine tick needs a paid run and the owner's go, and is not built here.
- Two failures in `tests/cli/eval/test_claude_process_adapter.py` ("No module named ruff") fail without this branch and are not caused by it; every other failure is a defect.
- The net-status statement, written once and copied word for word by Task 8, Task 10, Task 11 and Task 12: `superclaude asks net-status` prints one JSON object with the keys `engine_module` ("asks"), `legacy_job` ("present", "absent", or null when the Orca list cannot be read), `enabled` (true when any listed job of the name is enabled, false when every listed job is disabled, null when none is listed or the state is unknown), `last_scan_at`, `lapsed`, and `problem` only when the Orca list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 600 seconds old or less. It exits 1 for an enabled or unknown-state old job, for a scan older than 10 minutes, for no scan recorded, and for an unreadable list.
- Order of removal, copied by Task 8 and Task 10: the old job is removed with `retire-net` only after the engine build that holds this branch is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay.
Start sha: 0aa15f4fff0018db9124de87dc7743dfb2b971e0
Diff against the start snapshot: 

--- a/tests/asks/test_asks.py
+++ b/tests/asks/test_asks.py
@@ -498,6 +498,48 @@
     )
 
 
+def test_send_with_a_given_run_id_stamps_and_sends_to_that_run_when_the_scan_holds_two(
+    tmp_path, files
+):
+    ledger_file, run_file = files
+    other = "run_ffffffffffff"
+    payload = payload_of(tmp_path, [an_ask()])
+    payload["scope"]["runs"] = [RUN, other]  # two Runs: the scan alone names none
+    sent: list[tuple] = []
+
+    def sender(run_id, subject, body):
+        sent.append((run_id, subject))
+        return True, "msg_1"
+
+    out = relay.send(
+        NOW, ledger_file, run_file, sweep_of(payload), sender, run_id=other
+    )
+
+    assert out["relayed"] == ["ask1:S1:rec:u-1#0"] and out["failed"] == []
+    assert sent == [(other, "Ask relay")]
+    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
+    assert row["run_id"] == other  # the ask is stamped with the given Run
+
+
+def test_send_skips_an_ask_and_leaves_it_open_when_ready_says_no(tmp_path, files):
+    ledger_file, run_file = files
+    payload = payload_of(tmp_path, [an_ask()])
+    sent: list[tuple] = []
+    out = relay.send(
+        NOW,
+        ledger_file,
+        run_file,
+        sweep_of(payload),
+        lambda *a: sent.append(a) or (True, "m"),
+        ready=lambda: False,
+    )
+
+    assert out["skipped"] == ["ask1:S1:rec:u-1#0"] and out["relayed"] == []
+    assert sent == []  # no send started
+    row = store.read_store(ledger_file)["asks"]["ask1:S1:rec:u-1#0"]
+    assert row["delivery"] == "open"  # begin_relay was never called
+
+
 def test_a_failed_scan_sends_nothing(files):
     ledger_file, run_file = files
     out = relay.send(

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
