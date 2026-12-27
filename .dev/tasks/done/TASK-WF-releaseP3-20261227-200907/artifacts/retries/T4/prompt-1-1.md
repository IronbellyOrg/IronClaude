301bd25aee9c9ac1e2884a7f039fc19165663133
Review one task for spec compliance.

Task brief: ## Task 4: Leave a complete manifest unchanged

C-0830: in `cmd_finish` of `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py`, when the manifest being finished in place (no `.new` pair) is already complete, answer done without writing if its stored lineage equals the given one, and refuse with a named reason without writing if it differs. Keep the script's header, the `finish` paragraph, the refusal list and the `finish is refused` row of the failure table in `sc-post-release-protocol/SKILL.md` true (the new refusal leaves a complete pair complete).

Acceptance criteria:
- T4.AC1: A new test in `tests/skills/test_post_release_resolve.py` or `tests/skills/test_post_release_manifest.py` fails on the old script: a second finish with another lineage leaves both files unchanged and is refused.
- T4.AC2: A second finish with the same lineage answers done and writes no file (the modification times of both files are unchanged); a run stopped after the report was written but before the manifest still finishes.
- T4.AC3: `uv run pytest tests/skills tests/release_prep -q` passes.
- T4.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:832
- T4.AC5: `./artifacts/outcomes-part3.md` has a line for C-0830.
Global constraints: - One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Each task records one line per statement it handles in `./artifacts/outcomes-part3.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: 301bd25aee9c9ac1e2884a7f039fc19165663133
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md b/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
index 3c5687a51e..55f5c31a8b 100644
--- a/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
+++ b/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
@@ -6,7 +6,8 @@
 - C-0836 known note: forks are removed after the list is cut to 20 (50 in the state step), so very many fork pull requests with the same branch name would hide the real one, and the step would stop.
 - C-0864: fixed for the headers. `release.sh` and the four release-testing scripts say they work only in this repository; `release.sh` says the same on standard error when it refuses the origin. Known note: the four release-testing scripts say it in their headers only, not in their first refusal message.
 - C-0865: the two origin reductions and the two private-checkout checks are pinned by `tests/skills/test_release_shared_helpers.py`. Known notes: the two origin reductions differ for a trailing slash and a user part (listed in the test); the lookup of another skill's script in four release scripts stays unpinned; the copies in the pr-submit scripts are outside this issue's folders.
-- C-0854: fixed. `branch-landed.sh` and `settle.sh` accept an https origin with a user part and a trailing slash without printing the user part. Known notes: an ssh host alias stays refused; the origin parse stays written twice.
-- C-0788: fixed. The title rule in `settle.sh` applies only to titles of 12 characters or 3 words; section 6 of `refs/settle.md` says so.
+- C-0854: fixed. `branch-landed.sh` and `settle.sh` accept an https origin with a user part and a trailing slash without printing the user part; test in `tests/skills/test_closeout_protocol.py`. Known notes: an ssh host alias stays refused; the origin parse stays written twice.
+- C-0788: fixed. The title rule in `settle.sh` applies only to titles of 12 characters or 3 words; section 6 of `refs/settle.md` says so; test in `tests/skills/test_closeout_protocol.py`.
 - C-0789: fixed. A merger's profile name that fails the text checks is replaced by the login in the closing note and the not-done note; tests in `tests/skills/test_closeout_protocol.py`.
-- C-0850: fixed. The usage message of `settle.sh` names `precedent`, and the two unused `cut` lines are gone.
+- C-0850: fixed. The usage message of `settle.sh` names `precedent`, and the two unused `cut` lines are gone; the usage message has a test in `tests/skills/test_closeout_protocol.py`.
+- C-0830: fixed. `sc-post-release-protocol/scripts/resolve.py finish` no longer rewrites a finished manifest: the same lineage answers done, another is refused (`manifest-complete-other-lineage`); tests in `tests/skills/test_post_release_manifest.py`. Known note: a manifest marked complete by hand before `finish` leaves the report's first line as it was; the skill says so.
diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 602d3601ba..6d117e9058 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -280,7 +280,7 @@ On the anchor route the report names the exact commit scanned in its `Version /
 
 ### Finish the run
 
-When both files are filled, run `uv run --no-project python "<skill base>/scripts/resolve.py" finish <version> --dir <output-dir> --lineage <passed|failed|unverified>`, with the lineage result of Wave 1 (a run whose tag word was `TAG_LOCAL_UNVERIFIED` is `unverified`). It is the last write of the run: it checks that the manifest is valid JSON for this version and names this version as its tag, sets `status` to `complete` and `lineage` to the given value, replaces the report's first line with `Status: complete`, and moves a `.new` pair over the final names (no file is deleted). The manifest is `complete` also when the return contract says `partial`, because the run finished and recorded every result it could, red ones included. A `REFUSED` word (`manifest-missing`, `manifest-invalid`, `manifest-other-version`, `manifest-other-tag`, `manifest-anchor-dropped`, `manifest-anchor-invalid`, `output-symlink` or `report-missing`) leaves the pair `incomplete`: fix what its `reason` names and run `finish` again; until it succeeds, report the run as `failed`, never `success`.
+When both files are filled, run `uv run --no-project python "<skill base>/scripts/resolve.py" finish <version> --dir <output-dir> --lineage <passed|failed|unverified>`, with the lineage result of Wave 1 (a run whose tag word was `TAG_LOCAL_UNVERIFIED` is `unverified`). It is the last write of the run: it checks that the manifest is valid JSON for this version and names this version as its tag, sets `status` to `complete` and `lineage` to the given value, replaces the report's first line with `Status: complete`, and moves a `.new` pair over the final names (no file is deleted). The manifest is `complete` also when the return contract says `partial`, because the run finished and recorded every result it could, red ones included. A `REFUSED` word (`manifest-missing`, `manifest-invalid`, `manifest-other-version`, `manifest-other-tag`, `manifest-anchor-dropped`, `manifest-anchor-invalid`, `output-symlink` or `report-missing`) leaves the pair `incomplete`: fix what its `reason` names and run `finish` again; until it succeeds, report the run as `failed`, never `success`. One refusal is different: `manifest-complete-other-lineage` means the manifest is already `complete` with another lineage; nothing is written and the pair stays as it was, so report the run as `failed`. A second `finish` with the same lineage prints `DONE` and writes nothing. The same holds when someone marked the manifest `complete` by hand before `finish`: `finish` then writes nothing, so the report's first line can still say `Status: incomplete`.
 
 `manifest-anchor-dropped` means a tag-route rerun's pair lost, or changed, the `anchor_commit` of the finished manifest beside it; `manifest-anchor-invalid` means an anchored pair whose `anchor_commit` is not 40 hex characters. An anchor-route manifest still names `<version>` as its `tag`, so it finishes like any other.
 
@@ -409,7 +409,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 | `audit.log` cannot be opened for append (the output directory is not writable) | STOP in Wave 0; nothing is written and the reason is stated in chat only | choose another output directory |
 | The output directory is unclear | WARN and ask the user to confirm; otherwise use the default and say where the artifacts landed | the default `docs/testing/<version>/` |
 | An interrupted run leaves a stub | the stub is `incomplete` and never a baseline; `baseline` counts it in `skipped_incomplete`, and the next run of the same version replaces it | run the command again |
-| `finish` is refused | the pair stays `incomplete`; fix what the `reason` names (`manifest-anchor-dropped` and `manifest-anchor-invalid` included), run `finish` again, and report the run as `failed` until it succeeds | none |
+| `finish` is refused | the pair stays `incomplete`; fix what the `reason` names (`manifest-anchor-dropped` and `manifest-anchor-invalid` included), run `finish` again, and report the run as `failed` until it succeeds; `manifest-complete-other-lineage` instead leaves a finished pair unchanged | none |
 | A discovery surface is absent (no deploy assets) | Record as a finding; propose the artifact where useful | honest "none", never fabricate |
 | Workstream C e2e cannot reach green | Report RED with the failure point + transcript; do NOT mark C done | valid honest outcome |
 | A fan-out scanner/subagent fails | Retry once, then proceed with the remaining scanners; note reduced coverage | narrow the partition |
diff --git a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
index 8323741dec..4a03e6846d 100755
--- a/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
+++ b/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
@@ -33,7 +33,9 @@ reads the word and acts on it; it never re-derives by hand what this script deci
                        mark the pair `complete`; a rerun's `.new` pair replaces the old pair; a pair
                        that dropped or changed the stored anchor on the tag route, or an anchored
                        pair whose anchor is not 40 hex, is refused (manifest-anchor-dropped,
-                       manifest-anchor-invalid)
+                       manifest-anchor-invalid); a finished manifest with no `.new` pair is left
+                       unchanged: DONE for the same lineage, else refused
+                       (manifest-complete-other-lineage)
 
 Writes: `tag`, `baseline`, `outdir` and `drift` write nothing (`drift` only reads, with `git rev-parse`,
 `show`, `log`, `diff` and `merge-base`). `lineage` writes only remote-tracking refs and, when
@@ -829,6 +831,20 @@ def cmd_finish(args):
     if not report_path.is_file():
         emit("finish", "REFUSED", reason="report-missing")
         return
+    done = {
+        "version": version,
+        "lineage": lineage,
+        "mode": "beside" if beside else "inplace",
+        "manifest": out / MANIFEST_NAME,
+        "report": out / REPORT_NAME,
+    }
+    # A finished manifest is never rewritten: a repeated finish only confirms it.
+    if not beside and _is_complete(data):
+        if data.get("lineage") != lineage:
+            emit("finish", "REFUSED", reason="manifest-complete-other-lineage")
+            return
+        emit("finish", "DONE", **done)
+        return
     data.update(status="complete", lineage=lineage)
     # The report first and the manifest last: the manifest is what makes this run a baseline.
     _write_text(
@@ -839,15 +855,7 @@ def cmd_finish(args):
     if beside:
         os.replace(report_path, out / REPORT_NAME)
         os.replace(manifest_path, out / MANIFEST_NAME)
-    emit(
-        "finish",
-        "DONE",
-        version=version,
-        lineage=lineage,
-        mode="beside" if beside else "inplace",
-        manifest=out / MANIFEST_NAME,
-        report=out / REPORT_NAME,
-    )
+    emit("finish", "DONE", **done)
 
 
 # --- drift -------------------------------------------------------------------------------------
diff --git a/tests/skills/test_post_release_manifest.py b/tests/skills/test_post_release_manifest.py
index ce0954cce3..66d553f8e0 100644
--- a/tests/skills/test_post_release_manifest.py
+++ b/tests/skills/test_post_release_manifest.py
@@ -536,6 +536,39 @@ def test_stub_leaves_an_earlier_incomplete_stub_replaceable(tmp_path):
     assert word == "CREATED" and fields["mode"] == "fresh"
 
 
+def test_a_second_finish_never_rewrites_a_finished_pair(tmp_path):
+    repos = make_repos(tmp_path)
+    rel = ".dev/releases/v1.0.0"
+    _stub(repos, "v1.0.0", rel)
+    _finish(repos, "v1.0.0", rel, "passed")
+    paths = [repos.work / rel / name for name in (_MANIFEST_NAME, _REPORT_NAME)]
+
+    def state():
+        return [(p.read_bytes(), p.stat().st_mtime_ns) for p in paths]
+
+    before = state()
+    word, fields = _finish(repos, "v1.0.0", rel, "failed")
+    assert word == "REFUSED"
+    assert fields["reason"] == "manifest-complete-other-lineage"
+    assert state() == before
+    word, fields = _finish(repos, "v1.0.0", rel, "passed")
+    assert word == "DONE" and fields["mode"] == "inplace"
+    assert state() == before
+
+
+def test_finish_completes_a_run_stopped_after_the_report_was_written(tmp_path):
+    repos = make_repos(tmp_path)
+    _stub(repos, "v1.0.0", "out")
+    report = repos.work / "out" / _REPORT_NAME
+    report.write_text(
+        report.read_text(encoding="utf-8").replace("incomplete", "complete", 1),
+        encoding="utf-8",
+    )
+    word, _ = _finish(repos, "v1.0.0", "out")
+    assert word == "DONE"
+    assert json.loads(_read(repos, "out", _MANIFEST_NAME))["status"] == "complete"
+
+
 @pytest.mark.parametrize("pair", [False, True], ids=["inplace", "beside"])
 def test_finish_writes_the_report_before_the_manifest_becomes_complete(
     tmp_path, monkeypatch, pair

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
