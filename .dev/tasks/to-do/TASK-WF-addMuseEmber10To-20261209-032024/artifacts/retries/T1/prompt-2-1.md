0feb1ec4e8ad4f49e48a9eafa950d269533e889d
Review one task for spec compliance.

Task brief: 
## Task 1: Store the baseline test evidence and write the comparison script

Covers: REQ-06, REQ-07

The clean-HEAD baseline full-suite run wrote /tmp/ember-tier4-runs/baseline.xml (JUnit, about 4.9 MB) and /tmp/ember-tier4-runs/baseline.txt (console log, run with uv run pytest -q -p no:randomly -rfE). Keep the XML where it is (too large to stage). Stop and report if either file is missing; rebuilding it needs a fresh run on commit 8ba750f63. Copy the log to ./artifacts/pytest-before.log. Write ./artifacts/baseline-summary.txt with the HEAD sha 8ba750f63, the size and sha256 of baseline.xml, the final pytest line (19 failed, 34693 passed, 96 skipped, 2 xfailed, 11 errors) and the 30 failing ids copied from the FAILED and ERROR lines of the log (they sit in tests/audit/, tests/cli/test_verify_sync_hooks.py, tests/cli/eval/test_claude_process_adapter.py, tests/skills/test_issue_orca_worktree.py and tests/unit/test_ccsession_tiers.py::test_forced_in_window_shim_port_is_skipped). While the tracked files are still unedited, run uv run pytest --collect-only -qq -p no:randomly and save the list of collected test ids to ./artifacts/collect-before.txt.

Write ./artifacts/compare_junit.py (run with uv run python). Arguments: BEFORE.xml AFTER.xml --collect-before FILE --collect-after FILE. It prints four lists: regressions (ids that passed in BEFORE and are not passed in AFTER, except ids that vanished from collection and are allowed renames); allowed renames (ids in collect-before and not in collect-after that live in tests/skills/test_model_alias_policy.py and contain claude-gw-muse-ember-1.0; any other vanished id is a regression); new ids (in collect-after and not in collect-before, split into "new tests" and "renamed or added parametrizations"); and ids that failed or errored before and pass now (reported only). It exits 1 only when the regression list is not empty. It uses no hard-coded counts. To map a JUnit record to a collected id it takes the dotted classname: the module path is the longest leading run of dotted parts that, with dots turned into slashes and ".py" added, is an existing file under the repo; the remaining parts are class names; the id is path::Class::name (path::name when there is no class); a parametrization suffix is kept as written in brackets.

Acceptance criteria (ids T1.AC1 to T1.AC5):
- T1.AC1: ./artifacts/pytest-before.log, ./artifacts/baseline-summary.txt, ./artifacts/collect-before.txt and ./artifacts/compare_junit.py exist; the summary lists exactly 30 ids, the counts above, and the size and sha256 of the baseline XML.
- T1.AC2: uv run python ./artifacts/compare_junit.py /tmp/ember-tier4-runs/baseline.xml /tmp/ember-tier4-runs/baseline.xml --collect-before ./artifacts/collect-before.txt --collect-after ./artifacts/collect-before.txt exits 0 and prints empty regression, rename and new-id lists.
- T1.AC3: Every line of ./artifacts/collect-before.txt except blank lines and the final "N tests collected" summary line contains "::".
- T1.AC4: A synthetic non-identity test of the script (two tiny JUnit files and two tiny collect files under /tmp, with one class-based id and one renamed id) gives the expected lists and exits 1 only for a true regression.
- T1.AC5: No file under src/ or tests/ changed in this task.
Global constraints: 
## Constraints

- The requirements are REQ-01 to REQ-14 and the corrections COR-1 to COR-5 in ./source.md. Each task has a Covers line naming the ids it delivers. Where a requirement and a correction differ, the correction wins: no CCSESSION_MODELS_REFRESH on the models.py commands; compare pgrep output for local-gateway-alias-proxy.py before and after; key from LITELLM_API_KEY through stdin with one retry using ANTHROPIC_AUTH_TOKEN on HTTP 401; max_tokens 64 in the completion call; read the proxy log only after curl returns.
- "./artifacts/" in this plan always means the artifacts folder of this package (the package folder under .dev/tasks/ that holds this plan). It is staged with git add .dev/tasks like the rest of the package.
- The folder .dev/brainstorms/20261208-ember-tier4-model-tiers-v5/ (the long requirements and design files) is local and untracked; it is never committed and the pull request text never depends on it. ./source.md carries every requirement the tasks need.
- Line numbers below are as of commit 8ba750f63 and may drift. Re-read a file before editing it.
- No code change: models.py, local-gateway-alias-proxy.py and ccsession are not edited. No other tier, window or model changes. GPT-6.2 Sol and GPT-6.2 Astra stay unplaced. Do not write suggested tier changes or recommendations to remove or replace a model.
- Nothing under ~/.claude is written, the Coder repo is not changed, and port 4078 (the shared proxy) is never contacted. Nothing under .claude/ is edited by hand (it is gitignored output of make sync-dev); never stage .claude/. Stage named paths plus git add .dev/tasks.
- A key or token is never printed, passed as a command argument, or saved in a file or log. Keys go in through stdin.
- Write plain English. No em dashes and no en dashes in any file this plan writes. A quote copied from a web page into the evidence file keeps its words but any dash character in it is replaced by a plain hyphen and the row notes "normalized".
- Date rule: the work started on 2026-12-08 UTC and ran past midnight. The ccsession data version is the UTC date on which Task 2 runs (date -u +%F) plus .1, and later tasks call it "the Task 2 version". Wherever this plan writes a date for "when Ember joined Tier 4", use the date part of that same version. If the run crosses UTC midnight again between Task 2 and commit 1, the Task 2 version stands; it only has to be higher than the versions already published.
- The baseline full-suite run on the clean HEAD (8ba750f63) had 19 failed and 11 errors (30 ids, listed in ./artifacts/baseline-summary.txt after Task 1). "No test that passed before may fail" is measured against the tests that passed in that run. The baseline ran without the gitignored .claude/ copies; later full runs have them (made by make sync-dev in Task 13), and the compare report lists any id that changes result because of that.
- The installed copy of MODEL-TIERS.md under ~/.claude changed during the work (23:22:36Z on 2026-12-08) and is a cross-check only; ./artifacts/earlier-read-values.csv holds the numbers read from it before it changed. Every number written to the repo comes from a fresh Artificial Analysis page read.
- Host-state preconditions, checked where used and never assumed: /etc/aidev02/aienv.d/defaults.sh holds T4Model04, T4Model04_WINDOW and T4_WINDOW; CCSESSION_GATEWAY_URL is set and is not the shared shim on 4078; LITELLM_API_KEY is set; the gateway serves muse-ember-1.0; the Artificial Analysis pages show Intelligence Index v5.0.2. Each failure has a stop path in the task that needs it (BLOCKED comment, no PR).
- Accepted risk: no test guards MODEL-TIERS.md (only tests/unit/test_cli_install.py:168 mentions its name), so the table checker of Task 22 is the only gate for Part A numbers.
- Commit order is fixed: commit 1 is Part B (Tasks 2 to 13), commit 2 is Part A (Tasks 14 to 27). The pull request is opened only with /sc:pr-submit --monitor 3 against base integration on IronbellyOrg/IronClaude, never merged, and only if the proof in Task 12 passed.
Start sha: 0feb1ec4e8ad4f49e48a9eafa950d269533e889d
Diff against the start snapshot: 
Reviewed tree: 71b938eb8df37ae175c36d889bb2f3c990c6d23e   (start tree: 0feb1ec4e8ad4f49e48a9eafa950d269533e889d)
== files changed since the start snapshot (git diff --name-status, untracked files included) ==
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/baseline-summary.txt
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/collect-before.txt
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py
A	.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/pytest-before.log

--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/baseline-summary.txt (3678 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/baseline-summary.txt
@@ -0,0 +1,34 @@
+Baseline: clean HEAD 8ba750f63 (full commit 8ba750f631da73649eb2a96c7ad57ed77edd7308)
+baseline.xml: /tmp/ember-tier4-runs/baseline.xml size=4875335 bytes sha256=583d820daf58c69c50d4f7799382332a438291b9eedc27ef11e51cffd86ae0da
+Final pytest line: = 19 failed, 34693 passed, 96 skipped, 2 xfailed, 9 warnings, 11 errors in 2195.52s (0:36:35) =
+Failing ids (30): 19 FAILED and 11 ERROR, copied from the log
+ERROR tests/audit/test_axis_column_populated.py::TestAxisColumnCanonicalVocabulary::test_canonical_set_in_mirror
+ERROR tests/audit/test_axis_column_populated.py::TestAxisColumnSourceMirrorParity::test_files_byte_identical
+ERROR tests/audit/test_drift_axis_inactive_when_no_goal_baseline.py::TestDriftAnnotationRulePresent::test_annotation_token_in_mirror
+ERROR tests/audit/test_drift_axis_inactive_when_no_goal_baseline.py::TestDriftAnnotationSourceMirrorParity::test_files_byte_identical
+ERROR tests/audit/test_five_axes_overlay.py::TestFiveAxesHeaderPresent::test_axes_header_present_in_mirror
+ERROR tests/audit/test_five_axes_overlay.py::TestFiveAxesSourceMirrorParity::test_byte_identical_files
+ERROR tests/audit/test_nfr_conv_9_zero_trust.py::TestPassFailBulletsByteIdentical::test_fail_bullet_present_in_mirror
+ERROR tests/audit/test_nfr_conv_9_zero_trust.py::TestPassFailBulletsByteIdentical::test_pass_bullet_present_in_mirror
+ERROR tests/audit/test_nfr_conv_9_zero_trust.py::TestPassFailBulletsByteIdentical::test_source_and_mirror_byte_identical
+ERROR tests/audit/test_self_audit_inv_019.py::TestSelfAuditMirrorParity::test_source_and_mirror_byte_identical
+ERROR tests/audit/test_severity_floor_unweakened.py::TestRule6Verbatim::test_rule_6_present_in_mirror
+FAILED tests/audit/test_axis_column_populated.py::TestAxisColumnHeaderPresent::test_header_present_in_mirror
+FAILED tests/audit/test_axis_column_populated.py::TestAxisColumnSourceMirrorParity::test_header_line_number_matches
+FAILED tests/audit/test_dynamic_enumeration_inv_010.py::TestCanonicalFileUntouched::test_mirror_rf_qa_byte_identical_post_fixture
+FAILED tests/audit/test_five_axes_overlay.py::TestFiveAxesCanonicalAxes::test_all_five_axes_appear_in_mirror
+FAILED tests/audit/test_five_axes_overlay.py::TestFiveAxesHeaderOrdering::test_ordering_in_mirror
+FAILED tests/audit/test_five_axes_overlay.py::TestFiveAxesHeaderPresent::test_agent_mirror_exists
+FAILED tests/audit/test_self_audit_inv_019.py::TestSelfAuditHeadingPresent::test_agent_mirror_exists
+FAILED tests/audit/test_self_audit_inv_019.py::TestSelfAuditHeadingPresent::test_self_audit_heading_at_or_after_line_794_mirror
+FAILED tests/audit/test_sequencing_PR06_before_PR04.py::TestCanonicalRfQaUntouched::test_mirror_rf_qa_byte_identical_post_fixture
+FAILED tests/audit/test_severity_floor_unweakened.py::TestCriticalRulesBlockHash::test_block_hash_matches_baseline_mirror
+FAILED tests/audit/test_severity_floor_unweakened.py::TestCriticalRulesBlockHash::test_byte_diff_block_source_vs_mirror_is_zero
+FAILED tests/audit/test_severity_floor_unweakened.py::TestSeverityFloorSliceHash::test_slice_hash_matches_baseline_mirror
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
+FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
+FAILED tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero
+FAILED tests/cli/test_verify_sync_hooks.py::test_V2_missing_claude_hook_detected
+FAILED tests/cli/test_verify_sync_hooks.py::test_V7_regression_to_master
+FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
+FAILED tests/unit/test_ccsession_tiers.py::test_forced_in_window_shim_port_is_skipped
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/collect-before.txt (3404151 bytes)
(large file: read it at the path above)
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py (4493 bytes)
+++ b/.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py
@@ -0,0 +1,130 @@
+"""Compare two pytest JUnit runs and report regressions.
+
+Usage (run with uv run python):
+    compare_junit.py BEFORE.xml AFTER.xml --collect-before FILE --collect-after FILE [--root DIR]
+
+Prints four lists: regressions, allowed renames, new ids (new tests, renamed or
+added parametrizations) and ids that failed before and pass now. Exit status is
+1 only when the regression list is not empty. No count is hard coded.
+
+JUnit record to collected id: the dotted classname is split into parts. The module
+path is the longest leading run of parts that, with dots turned into slashes and
+".py" added, is an existing file under --root (default: current directory). The
+remaining parts are class names. The id is path::Class::name (path::name when
+there is no class). A parametrization suffix stays as written in brackets.
+"""
+import argparse
+import sys
+import xml.etree.ElementTree as ET
+from pathlib import Path
+
+RENAME_FILE = "tests/skills/test_model_alias_policy.py"
+RENAME_TOKEN = "claude-gw-muse-ember-1.0"
+
+
+def to_id(classname, name, root, cache):
+    if classname not in cache:
+        parts = classname.split(".") if classname else []
+        module_len = 0
+        for i in range(len(parts), 0, -1):
+            if (root / ("/".join(parts[:i]) + ".py")).is_file():
+                module_len = i
+                break
+        if module_len:
+            cache[classname] = ("/".join(parts[:module_len]) + ".py", parts[module_len:])
+        else:
+            cache[classname] = ("/".join(parts) + ".py", [])
+    path, classes = cache[classname]
+    return "::".join([path, *classes, name])
+
+
+def read_junit(xml_path, root):
+    """Return {id: status} with status passed, failed, skipped."""
+    cache = {}
+    result = {}
+    for _event, el in ET.iterparse(xml_path, events=("end",)):
+        if el.tag != "testcase":
+            continue
+        tid = to_id(el.get("classname", ""), el.get("name", ""), root, cache)
+        kinds = {c.tag for c in el}
+        if kinds & {"failure", "error"}:
+            status = "failed"
+        elif "skipped" in kinds:
+            status = "skipped"
+        else:
+            status = "passed"
+        prev = result.get(tid)
+        if prev == "failed" or status == "failed":
+            result[tid] = "failed"
+        elif prev == "skipped" and status == "skipped":
+            result[tid] = "skipped"
+        elif prev is None:
+            result[tid] = status
+        else:
+            result[tid] = "passed" if "passed" in (prev, status) else prev
+        el.clear()
+    return result
+
+
+def read_collect(path):
+    ids = set()
+    for line in Path(path).read_text(encoding="utf-8").splitlines():
+        line = line.strip()
+        if "::" in line:
+            ids.add(line)
+    return ids
+
+
+def allowed_rename(tid):
+    return tid.startswith(RENAME_FILE + "::") and RENAME_TOKEN in tid
+
+
+def base(tid):
+    return tid.split("[", 1)[0]
+
+
+def main():
+    ap = argparse.ArgumentParser()
+    ap.add_argument("before")
+    ap.add_argument("after")
+    ap.add_argument("--collect-before", required=True)
+    ap.add_argument("--collect-after", required=True)
+    ap.add_argument("--root", default=".")
+    args = ap.parse_args()
+    root = Path(args.root)
+
+    before = read_junit(args.before, root)
+    after = read_junit(args.after, root)
+    cb = read_collect(args.collect_before)
+    ca = read_collect(args.collect_after)
+
+    vanished = cb - ca
+    renames = sorted(t for t in vanished if allowed_rename(t))
+    regressions = set()
+    for tid, st in before.items():
+        if st == "passed" and after.get(tid) != "passed" and tid not in renames:
+            regressions.add(tid)
+    for tid in vanished:
+        if not allowed_rename(tid):
+            regressions.add(tid)
+    new_ids = ca - cb
+    before_bases = {base(t) for t in cb}
+    new_tests = sorted(t for t in new_ids if base(t) not in before_bases)
+    new_params = sorted(t for t in new_ids if base(t) in before_bases)
+    fixed = sorted(t for t, st in before.items() if st == "failed" and after.get(t) == "passed")
+
+    def show(title, items):
+        print(f"== {title} ({len(items)})")
+        for t in items:
+            print(t)
+
+    show("regressions", sorted(regressions))
+    show("allowed renames (vanished from collection)", renames)
+    show("new tests", new_tests)
+    show("renamed or added parametrizations", new_params)
+    show("failed or errored before, passed now (reported only)", fixed)
+    sys.exit(1 if regressions else 0)
+
+
+if __name__ == "__main__":
+    main()
--- A .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/pytest-before.log (148126 bytes)
(large file: read it at the path above)
Delta diff from the previous reviewed tree (empty on the first review): @@ -111,7 +111,7 @@ def main():
     before_bases = {base(t) for t in cb}
     new_tests = sorted(t for t in new_ids if base(t) not in before_bases)
     new_params = sorted(t for t in new_ids if base(t) in before_bases)
-    fixed = sorted(t for t, st in before.items() if st != "passed" and after.get(t) == "passed")
+    fixed = sorted(t for t, st in before.items() if st == "failed" and after.get(t) == "passed")
 
     def show(title, items):
         print(f"== {title} ({len(items)})")
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py:114 anchor="ids that failed or errored before and pass now (reported only)" chk=n,n,n,y family=compare-fixed-list-includes-skipped fix=change the filter at line 114 to st == "failed" first=A1 origin=new: line 114 uses st != "passed", which also lists tests that were skipped before and pass now.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py:52:        elif "skipped" in kinds:
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py:53:            status = "skipped"
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py:59:        elif prev == "skipped" and status == "skipped":
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py:60:            result[tid] = "skipped"
.dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/compare_junit.py:114:    fixed = sorted(t for t, st in before.items() if st == "failed" and after.get(t) == "passed")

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
