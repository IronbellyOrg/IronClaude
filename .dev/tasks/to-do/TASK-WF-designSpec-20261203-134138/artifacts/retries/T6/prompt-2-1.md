9cd92cc4380971695a9b5c5a5465dc051ee00f9b
Review one task for spec compliance.

Task brief: ## Task 6: Publish the sweep JSON as a file beside the report

Gate: the owner ruling recorded in the Constraints (Q1 = option (a)) must be readable in `./artifacts/owner-answers.md`. If the record names anything else, stop and report; do not improvise another source.

In `src/superclaude/cli/sweep/commands.py`, generalise `_publish` (line 155) so that a second call after the report is published takes the exact path of the report just published (returned by the first call) and the suffix `.json`, and tries only the name `<report stem>.json` under the same temp-file-then-link rule, never probing for another free name; so `<stem>-2.md` pairs with `<stem>-2.json`, and when that one name is taken or the write fails the JSON is not written. The JSON is still printed to standard output (lines 317 to 320), unchanged. A failure to publish the JSON file is not fatal: one stderr line `[sweep publish] json file not written: <reason>`, exit code 0, report and standard output unchanged. Update the module docstring (lines 5 and 6) that calls `_publish` the only writer. The caller of `_publish` is the `run` command only. The reader of the standard output is `src/superclaude/cli/asks/relay.py` (`run_sweep` reads `payload["asks"]`); Task 8 lists every reader found by search.

Acceptance criteria:
- T6.AC1: After `superclaude sweep run`, the sweeps folder holds the report and its `.json` pair; a same-second second run gives `-2.md` and `-2.json`.
- T6.AC2: `tests/sweep/test_readonly.py` line 445 now expects exactly the report name and its `.json` name, and its snapshot diff still finds no other write; `uv run pytest tests/sweep -q` passes.
- T6.AC3: A test for the failing JSON publish shows exit code 0, one stderr line of the stated form, the report present and the standard output identical to a normal run.
- T6.AC4: A test shows a failed JSON publish followed by a same-second second run never leaves a mismatched pair: the second report is `-2.md` and its JSON is `-2.json`, or no JSON is written for it.
- T6.AC5: The existing relay tests in `tests/asks/` still pass.
Global constraints: - Plan only. This plan is executed later by `/sc:implement`; nothing here is implemented by `/sc:workflow`.
- The observer stays read-only: no approve, dispatch, retry, merge or message path, no new Orca command, and `FORBIDDEN_PREFIXES` in `src/superclaude/cli/observe/adapter.py` only ever grows. Question text stays on screen only and is never written to a record, snapshot or log.
- Unknown is shown as unknown. A sweep fixture field is never presented as an Orca field; every fact names its source.
- The two owner points below (Q4; Q5 to Q7) are open. Do not decide them. A task that is marked as gated must stop and report when its decision has no recorded answer.
- An owner answer counts as recorded only when the executor can read it in the run's brief or in a file the brief names. An answer that this plan quotes but the executor cannot find is unrecorded. When two recorded answers conflict, stop and report; never pick one.
- The quoted owner answers about items 5 and 7 ("2) B", "3) B and c" in the owner's comment of 2026-12-03 09:08Z on issue 706) were relayed to the planner by the coordinator. The planner could not find them in a file in the repository, so they are unverified here.
- OWNER RULING RECORDED (2026-12-03, final, relayed by the coordinator and written to `./artifacts/owner-answers.md` in this package): the dashboard does not read Orca directly; it reads the sweep report. Q1 is answered with option (a): the sweep's version 1 JSON plus additive keys, saved as a file beside the report that the observer reads. Q2 is answered yes: the observer may read that one local file besides Orca. Q3 is answered yes: the four dimensions become JSON keys (`detail.dimensions`). This reverses the ruling D1 on issue 409. The gates of Tasks 6, 8 and 10 are met by this record; a task still stops and reports if the record names anything other than (a), yes and yes.

DECISION NEEDED: Who runs the sweep, and how often (question Q4 of the design). The observer never runs the sweep, so the age limit that decides when a sweep fact is called stale cannot be given a number until the owner names the runner and the interval (a scheduled job, the coordinator in its loop, or by hand only). The limit option and the stale label are built anyway (Tasks 11 and 12) and are only active when `--sweep-max-age` is passed; until a number exists the view shows each fact's age and the note "no age limit set", never labels a fact stale, and shows "unknown" after a failed read.

DECISION NEEDED: Items 5 and 7 and the read-only boundary (questions Q5, Q6 and Q7). Item 7 (recommendation text and watcher state): the merged design recommends facts only with watcher state listed as unavailable, but the owner's comment of 2026-12-03 09:08Z on issue 706 answered "3) B and c", which is read-only recommendation text and showing watcher state. Item 5 (opening a session) follows the owner's relayed answer "2) B": disclose that the view cannot open sessions. The read-only boundary (Q7, "read-only here; stable ids only") has no recorded answer. Task 15 needs Q5 and Q7 recorded for the open-session line, and builds the ask-relay line only when Q6 is also recorded as facts only; Task 13 needs Q7 recorded as "read-only here; stable ids only" and stops and reports on any other answer, and Task 16 needs Q6 recorded.

- Release gate that needs a person with Orca access, outside this plan: the design's check V-8 (the observer's runtime dispatch id has the same text form as the sweep's `<dispatch>` in `orca:<dispatch>`) must be recorded as VERIFIED before the join of Task 13 reaches users. No task here can verify it without running an Orca command. The join is built behind one constant `JOIN_ENABLED` in `src/superclaude/cli/observe/view.py`, set to True only when V-8 is recorded as verified; until then, or when V-8 is recorded as failed, every row reads "unknown (no sweep row)" and everything else in Tasks 13 to 18 ships normally. The merge hold covers only the change that sets `JOIN_ENABLED` to True.
Start sha: 9cd92cc4380971695a9b5c5a5465dc051ee00f9b
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/commands.py b/src/superclaude/cli/sweep/commands.py
index c84ff5459..e815194e2 100644
--- a/src/superclaude/cli/sweep/commands.py
+++ b/src/superclaude/cli/sweep/commands.py
@@ -3,7 +3,9 @@
 ``sweep run`` is the one impure step: it checks the arguments (exit 2), binds a Run,
 calls ``probes.collect``, ``classify.classify_all`` and ``report.render`` (the pure
 steps), publishes the report with ``_publish`` (the only function in the package that
-writes), and prints one JSON object. Exit 0 means the report was published; 1 is an
+writes; a second call writes the optional ``<report stem>.json`` pair beside the report,
+and a failure there is one stderr line, not an error), and prints one JSON object.
+Exit 0 means the report was published; 1 is an
 internal error with a ``[sweep <stage>]`` stderr prefix; 2 is a usage error. Only
 ``run`` ends the process.
 """
@@ -152,9 +154,19 @@ def _write_all(fd: int, data: bytes) -> None:
     os.fsync(fd)
 
 
-def _publish(text: str, output_dir: Path, now: datetime) -> Path:
-    """Write ``text`` to a temp file, then link it to the first free report name."""
-    stem = now.strftime("%Y%m%d-%H%M%S") + "-sweep"
+def _publish(
+    text: str, output_dir: Path, now: datetime, pair_with: Path | None = None
+) -> Path:
+    """Write ``text`` to a temp file, then link it to the first free report name.
+
+    With ``pair_with`` (the path of the report just published) only one name is tried,
+    ``<report stem>.json`` beside it; it is never swapped for another free name.
+    """
+    stem = (
+        pair_with.stem
+        if pair_with is not None
+        else now.strftime("%Y%m%d-%H%M%S") + "-sweep"
+    )
     base = _sweeps_base(output_dir)
     try:
         os.makedirs(output_dir, exist_ok=True)
@@ -181,7 +193,10 @@ def _publish(text: str, output_dir: Path, now: datetime) -> Path:
             os.close(fd)
     except OSError as exc:
         raise _PublishError(f"[sweep publish] {exc}", *_drop_own_temp(tmp)) from exc
-    names = [f"{stem}.md"] + [f"{stem}-{n}.md" for n in range(2, MAX_SUFFIX + 1)]
+    if pair_with is not None:
+        names = [f"{stem}.json"]
+    else:
+        names = [f"{stem}.md"] + [f"{stem}-{n}.md" for n in range(2, MAX_SUFFIX + 1)]
     published: Path | None = None
     for name in names:
         try:
@@ -192,18 +207,23 @@ def _publish(text: str, output_dir: Path, now: datetime) -> Path:
             continue
         except OSError as exc:
             raise _PublishError(
-                f"[sweep publish] cannot link report: {exc}", *_drop_own_temp(tmp)
+                f"[sweep publish] cannot link {'json' if pair_with else 'report'}: {exc}",
+                *_drop_own_temp(tmp),
             ) from exc
         published = output_dir / name  # the commit point
         break
     if published is None:
-        raise _PublishError(
-            f"[sweep publish] report name space exhausted: {output_dir}",
-            *_drop_own_temp(tmp),
+        what = (
+            f"json name already taken: {output_dir / names[0]}"
+            if pair_with is not None
+            else f"report name space exhausted: {output_dir}"
         )
+        raise _PublishError(f"[sweep publish] {what}", *_drop_own_temp(tmp))
     try:
         os.unlink(tmp)
     except OSError as exc:  # the complete report stays; no success JSON
+        if pair_with is not None:
+            return published  # the json is linked and complete: it is written
         raise _PublishError(
             f"[sweep publish] could not remove temp file {tmp}"
         ) from exc
@@ -317,6 +337,13 @@ def run(
         report = _publish(text, output_dir, now)
         stage = "output"
         payload = json.dumps(to_json(result, ctx, str(report)))
+        try:  # the JSON pair is optional: a failure here never fails a good report
+            _publish(payload + "\n", output_dir, now, pair_with=report)
+        except _PublishError as exc:
+            reason = "; ".join(
+                line.removeprefix("[sweep publish] ") for line in exc.lines
+            )
+            click.echo(f"[sweep publish] json file not written: {reason}", err=True)
         click.echo(payload)
     except (click.UsageError, probes.BindingError) as exc:
         click.echo(getattr(exc, "message", None) or str(exc), err=True)
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index d770dd87e..84047a030 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -1603,3 +1603,122 @@ def test_publish_unlink_failure_after_a_successful_link_leaves_one_complete_repo
     assert _temp_files(env.sweeps) == [temp.name]
     assert temp.read_bytes() == report.read_bytes()
     assert os.stat(report).st_nlink == 2
+
+
+# =========================================================================================
+# The JSON pair beside the report (issue 706, task 6)
+# =========================================================================================
+
+
+def _jsons(folder: Path) -> list[str]:
+    return sorted(p.name for p in folder.iterdir() if p.name.endswith(".json"))
+
+
+def _json_link_fails(monkeypatch, state: dict) -> None:
+    """Make ``os.link`` fail for a ``.json`` name while ``state["fail"]`` is true."""
+
+    def link(real, src, dst, *args, **kwargs):
+        if state["fail"] and str(dst).endswith(".json"):
+            raise OSError(errno.EPERM, "Operation not permitted")
+        return real(src, dst, *args, **kwargs)
+
+    _fail_in_commands(monkeypatch, commands.os, "link", link)
+
+
+def test_a_run_publishes_the_report_and_its_json_pair_and_a_same_second_run_pairs_again(
+    env,
+):
+    _world(env)
+
+    first = _payload(_run(env, "--run", RUN))
+    second = _payload(_run(env, "--run", RUN))
+
+    assert _reports(env.sweeps) == [f"{STEM}-2.md", f"{STEM}.md"]
+    assert _jsons(env.sweeps) == [f"{STEM}-2.json", f"{STEM}.json"]
+    for payload, name in ((first, STEM), (second, f"{STEM}-2")):
+        assert payload["report_path"] == str(env.sweeps / f"{name}.md")
+        assert json.loads((env.sweeps / f"{name}.json").read_text("utf-8")) == payload
+    assert _temp_files(env.sweeps) == []
+
+
+def test_a_failing_json_publish_is_one_stderr_line_and_changes_nothing_else(
+    env, monkeypatch
+):
+    _world(env)
+    normal = _run(env, "--run", RUN)
+    normal_payload = _payload(normal)
+    for name in (f"{STEM}.md", f"{STEM}.json"):
+        (env.sweeps / name).unlink()
+    state = {"fail": True}
+    _json_link_fails(monkeypatch, state)
+
+    result = _run(env, "--run", RUN)
+
+    assert result.exit_code == 0
+    assert result.stderr == (
+        "[sweep publish] json file not written: "
+        "cannot link json: [Errno 1] Operation not permitted\n"
+    )
+    assert result.stdout == normal.stdout
+    assert json.loads(result.stdout) == normal_payload
+    assert _reports(env.sweeps) == [f"{STEM}.md"]
+    assert _jsons(env.sweeps) == []
+    assert _temp_files(env.sweeps) == []
+
+
+def test_a_failed_json_publish_then_a_same_second_run_never_leaves_a_mismatched_pair(
+    env, monkeypatch
+):
+    _world(env)
+    state = {"fail": True}
+    _json_link_fails(monkeypatch, state)
+    _payload_ok = _run(env, "--run", RUN)
+    assert _payload_ok.exit_code == 0
+    state["fail"] = False
+
+    second = _payload(_run(env, "--run", RUN))
+
+    assert second["report_path"] == str(env.sweeps / f"{STEM}-2.md")
+    assert _reports(env.sweeps) == [f"{STEM}-2.md", f"{STEM}.md"]
+    assert _jsons(env.sweeps) == [f"{STEM}-2.json"]  # never <stem>.json for -2.md
+
+
+def test_a_taken_json_name_is_never_replaced_or_swapped_for_another(env):
+    _world(env)
+    env.sweeps.mkdir(parents=True)
+    (env.sweeps / f"{STEM}.json").write_bytes(b"not ours\n")
+
+    result = _run(env, "--run", RUN)
+
+    assert result.exit_code == 0
+    assert result.stderr.startswith(
+        "[sweep publish] json file not written: json name already taken: "
+    )
+    assert result.stderr.count("\n") == 1
+    assert (env.sweeps / f"{STEM}.json").read_bytes() == b"not ours\n"
+    assert _jsons(env.sweeps) == [f"{STEM}.json"]
+    assert _reports(env.sweeps) == [f"{STEM}.md"]
+
+
+def test_a_json_that_is_linked_but_whose_temp_file_cannot_be_removed_is_not_reported_as_unwritten(
+    env, monkeypatch
+):
+    _world(env)
+    calls = {"n": 0}
+
+    def unlink(real, path, *args, **kwargs):
+        calls["n"] += 1
+        if calls["n"] == 2:  # the temp file of the json pair, after its link succeeded
+            raise OSError(errno.EPERM, "Operation not permitted")
+        return real(path, *args, **kwargs)
+
+    _fail_in_commands(monkeypatch, commands.os, "unlink", unlink)
+
+    result = _run(env, "--run", RUN)
+
+    assert result.exit_code == 0
+    assert "json file not written" not in result.stderr
+    assert _jsons(env.sweeps) == [f"{STEM}.json"]
+    assert json.loads((env.sweeps / f"{STEM}.json").read_text("utf-8")) == _payload(
+        result
+    )
diff --git a/tests/sweep/test_readonly.py b/tests/sweep/test_readonly.py
index 5f7459dc2..f063044a1 100644
--- a/tests/sweep/test_readonly.py
+++ b/tests/sweep/test_readonly.py
@@ -429,7 +429,9 @@ def test_sweep_run_adds_exactly_one_report_and_changes_nothing_else(
         "sweeps": [],
     }[existing]
     # Exactly the report, plus the folders that were new; nothing modified or removed.
-    assert_only_added(before, after, {report, *new_folders})
+    assert_only_added(
+        before, after, {report, report.with_suffix(".json"), *new_folders}
+    )
     kind, size, _, _ = after[str(report)]
     assert (kind, size > 0) == ("file", True)  # a real, non-empty file
 
@@ -442,9 +444,14 @@ def test_no_temp_file_and_no_second_name_remain_after_exit_0(sweep_env, existing
 
     assert result.exit_code == 0, result.output
     report = Path(json.loads(result.stdout)["report_path"])
-    assert sorted(p.name for p in sweep_env.sweeps.iterdir()) == [report.name]
+    pair = report.with_suffix(".json")
+    assert sorted(p.name for p in sweep_env.sweeps.iterdir()) == sorted(
+        [report.name, pair.name]
+    )
     # The temp file was a second hard-linked name; one name left means link count 1.
     assert os.stat(report).st_nlink == 1
+    assert os.stat(pair).st_nlink == 1
+    assert json.loads(pair.read_text("utf-8"))["report_path"] == str(report)
     everywhere = snapshot(sweep_env.paths)
     assert [p for p in everywhere if p.endswith(".tmp")] == []
 
@@ -454,9 +461,9 @@ def test_the_snapshot_check_catches_a_stray_write_made_during_the_run(
 ):
     real_publish = commands._publish
 
-    def publish_and_stray_write(text, output_dir, now):
+    def publish_and_stray_write(text, output_dir, now, *rest, **named):
         (sweep_env.sweep_root.home / "stray.txt").write_text("not allowed\n")
-        return real_publish(text, output_dir, now)
+        return real_publish(text, output_dir, now, *rest, **named)
 
     monkeypatch.setattr(commands, "_publish", publish_and_stray_write)
     before = snapshot(sweep_env.paths)
@@ -469,7 +476,12 @@ def test_the_snapshot_check_catches_a_stray_write_made_during_the_run(
         assert_only_added(
             before,
             snapshot(sweep_env.paths),
-            {report, sweep_env.root / ".dev", sweep_env.sweeps},
+            {
+                report,
+                report.with_suffix(".json"),
+                sweep_env.root / ".dev",
+                sweep_env.sweeps,
+            },
         )
 
 

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/sweep/commands.py b/src/superclaude/cli/sweep/commands.py
index b3f4644f8..e815194e2 100644
--- a/src/superclaude/cli/sweep/commands.py
+++ b/src/superclaude/cli/sweep/commands.py
@@ -207,18 +207,23 @@ def _publish(
             continue
         except OSError as exc:
             raise _PublishError(
-                f"[sweep publish] cannot link report: {exc}", *_drop_own_temp(tmp)
+                f"[sweep publish] cannot link {'json' if pair_with else 'report'}: {exc}",
+                *_drop_own_temp(tmp),
             ) from exc
         published = output_dir / name  # the commit point
         break
     if published is None:
-        raise _PublishError(
-            f"[sweep publish] report name space exhausted: {output_dir}",
-            *_drop_own_temp(tmp),
+        what = (
+            f"json name already taken: {output_dir / names[0]}"
+            if pair_with is not None
+            else f"report name space exhausted: {output_dir}"
         )
+        raise _PublishError(f"[sweep publish] {what}", *_drop_own_temp(tmp))
     try:
         os.unlink(tmp)
     except OSError as exc:  # the complete report stays; no success JSON
+        if pair_with is not None:
+            return published  # the json is linked and complete: it is written
         raise _PublishError(
             f"[sweep publish] could not remove temp file {tmp}"
         ) from exc
diff --git a/tests/sweep/test_cli_contract.py b/tests/sweep/test_cli_contract.py
index 9de9fc447..84047a030 100644
--- a/tests/sweep/test_cli_contract.py
+++ b/tests/sweep/test_cli_contract.py
@@ -1657,7 +1657,7 @@ def test_a_failing_json_publish_is_one_stderr_line_and_changes_nothing_else(
     assert result.exit_code == 0
     assert result.stderr == (
         "[sweep publish] json file not written: "
-        "cannot link report: [Errno 1] Operation not permitted\n"
+        "cannot link json: [Errno 1] Operation not permitted\n"
     )
     assert result.stdout == normal.stdout
     assert json.loads(result.stdout) == normal_payload
@@ -1691,8 +1691,34 @@ def test_a_taken_json_name_is_never_replaced_or_swapped_for_another(env):
     result = _run(env, "--run", RUN)
 
     assert result.exit_code == 0
-    assert result.stderr.startswith("[sweep publish] json file not written: ")
+    assert result.stderr.startswith(
+        "[sweep publish] json file not written: json name already taken: "
+    )
     assert result.stderr.count("\n") == 1
     assert (env.sweeps / f"{STEM}.json").read_bytes() == b"not ours\n"
     assert _jsons(env.sweeps) == [f"{STEM}.json"]
     assert _reports(env.sweeps) == [f"{STEM}.md"]
+
+
+def test_a_json_that_is_linked_but_whose_temp_file_cannot_be_removed_is_not_reported_as_unwritten(
+    env, monkeypatch
+):
+    _world(env)
+    calls = {"n": 0}
+
+    def unlink(real, path, *args, **kwargs):
+        calls["n"] += 1
+        if calls["n"] == 2:  # the temp file of the json pair, after its link succeeded
+            raise OSError(errno.EPERM, "Operation not permitted")
+        return real(path, *args, **kwargs)
+
+    _fail_in_commands(monkeypatch, commands.os, "unlink", unlink)
+
+    result = _run(env, "--run", RUN)
+
+    assert result.exit_code == 0
+    assert "json file not written" not in result.stderr
+    assert _jsons(env.sweeps) == [f"{STEM}.json"]
+    assert json.loads((env.sweeps / f"{STEM}.json").read_text("utf-8")) == _payload(
+        result
+    )

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/sweep/commands.py:341 anchor=src/superclaude/cli/sweep/commands.py:219-224 chk=n,y,n,n family=json-pair-message fix=do not raise when the json is already linked and only the temp-file removal fails; give the taken-name case its own reason first=A1 origin=new: if the JSON is linked but the temp unlink fails, run prints "json file not written" although the file exists; a taken JSON name prints the report-specific reason "report name space exhausted".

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
