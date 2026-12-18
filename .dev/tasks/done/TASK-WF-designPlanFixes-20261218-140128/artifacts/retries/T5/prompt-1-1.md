0c6383c63b00402895bc0b2ade585a67c858a1d9
Review one task for spec compliance.

Task brief: ## Task 5: Implement the dispatch, run identification, wait and judgment

Depends on: Task 4

In `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` implement steps 3 to 6 of section 3.5 and replace the interim line. Dispatch with exactly `gh workflow run <file> --repo <coder> --ref <ref> -f sha=<commit>` (no other input, never `allow_unreleased_tree`), capturing stdout and stderr; a non-zero exit or a timeout prints `TEMPLATE_BUILD not_started why=dispatch_refused: <clipped stderr>` and exits 1. Identify the run: when the dispatch stdout holds a line equal, in any letter case for the repo part, to `https://github.com/<coder>/actions/runs/<digits>`, that id is the run; otherwise poll list (b) every interval until exactly one id is outside the baseline of Task 4 (two or more: `uncertain why=run_ambiguous`; none within the find bound: `uncertain why=run_not_found`; a `gh` failure: `run_unreadable`). Print `TEMPLATE_BUILD dispatched run=<id> url=<url> commit=<40 hex>`. Wait by polling `gh run view <id> --repo <coder> --json status,conclusion,attempt,url,event,databaseId` every interval; the answer must name the same id, the event `workflow_dispatch` and a url equal, in any letter case, to `https://github.com/<coder>/actions/runs/<id>` (else `run_unreadable`); a run still not `completed` at the wait bound prints `TEMPLATE_BUILD timeout run=<id> url=<url> commit=<40 hex> waited=<seconds>` and exits 1 without cancelling anything. Judge: a conclusion other than `success` prints `TEMPLATE_BUILD failed run=<id> conclusion=<value> url=<url> commit=<40 hex>` and exits 1 (a `cancelled` conclusion is reported the same way); conclusion `success` reads the log and applies the version proof of Task 4 as the judge: exactly one valid line for the commit prints `TEMPLATE_BUILD done run=<id> version=<name> commit=<40 hex> url=<url>` and exits 0, no line prints `TEMPLATE_BUILD uncertain why=version_missing ...` and a line for another commit or more than one line prints `why=version_mismatch`, both exit 1.

Add to `tests/skills/test_release_testing_build_template.py` (design tests 2, 3 run half, 4, 5, 6, 7 and the rest of 8): a scratch repo whose merge commit `m` differs from the candidate `x` (`ScratchRepo.make_merge`), run with `--commit m`: the recorded dispatch is exactly `workflow run <file> --repo <coder> --ref <ref> -f sha=<m>`, no call mentions `x`, `sha=` appears once; the defaults are read from the parameter table of `SKILL.md` (Task 2) and the script is run with them, and every recorded `gh` call names them; an override of the repo and the workflow changes every recorded call (`run list`, `workflow run`, `run view`, the log read) and none names the default; correlation with an older scheduled run and an earlier dispatch run in the list, by the printed URL and by the baseline difference, with `run_ambiguous`, `run_not_found`, a printed URL of another repo and a lower-case repo against a differently cased URL; a 25-run fixture in which an old dispatch run lies outside the newest 20 of all events but inside the newest 20 dispatches; a run view sequence `queued`, `in_progress`, `completed success` giving `dispatched` then `done`; dispatch refused, a failing or non-JSON run view, conclusions `failure`, `cancelled`, `timed_out`, a wait bound that passes (small `RELEASE_TESTING_BUILD_BOUND`) and an unreadable log each giving exit 1 with no `version=` and no `done`; a decoy-only log gives `version_missing`, a wrong-commit line and two lines give `version_mismatch`, and escape bytes around the line do not break the match; a second call after a `done` resumes; a `cancelled` conclusion is `failed conclusion=cancelled` and a later call, with the newer run finished and its log proving the commit, gives `resumed`; a red earlier run does not block a new dispatch; two calls in a row with the first run still `in_progress` give `dispatch_in_flight` for the second. Before the whole-file acceptance, Task 5 rewrites in the same file the Task 4 test that pins the interim state (the case of a log with no line, a line for another commit, or two lines, which expects the interim line and no `workflow run` call yet) so that it expects the dispatch of step 3 and the one recorded `workflow run` call, or removes it where a test above covers the same case (MR-2).

Acceptance criteria:
- The new tests fail before the implementation (output in `./artifacts/t5-red.log`) and `uv run pytest tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
- The recorded `gh` calls of every case use only `workflow run`, `run list` and `run view`, all with `--repo`; exactly one `workflow run` call is recorded in a successful case and none in a resume or in-flight case.
- The dispatch carries the full 40-hex `--commit` value as `sha=`; no `source=`-style value ever reaches `gh`.
- The script ends within the sum of its bounds in every hang case run with the small test values, and the interim line of Task 3 is gone from the script.

AC ids (in source order):
T5.AC1: The new tests fail before the implementation (output in `./artifacts/t5-red.log`) and `uv run pytest tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
T5.AC2: The recorded `gh` calls of every case use only `workflow run`, `run list` and `run view`, all with `--repo`; exactly one `workflow run` call is recorded in a successful case and none in a resume or in-flight case.
T5.AC3: The dispatch carries the full 40-hex `--commit` value as `sha=`; no `source=`-style value ever reaches `gh`.
T5.AC4: The script ends within the sum of its bounds in every hang case run with the small test values, and the interim line of Task 3 is gone from the script.
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: 0c6383c63b00402895bc0b2ade585a67c858a1d9
Diff against the start snapshot: diff -- src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh (untracked file, compared with the start snapshot)
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
@@ -187,6 +187,117 @@
 }
 
 # ---------------------------------------------------------------------------
+# Steps 3 to 6: the dispatch (the one write), the run, the wait, the judgment
+# ---------------------------------------------------------------------------
+
+BASELINE_IDS="[]" # the ids of list (b) before the dispatch
+DISPATCH_OUT=""   # what the dispatch printed
+RUN_ID=""
+RUN_URL=""
+RUN_CONCLUSION=""
+RUN_ATTEMPT=1
+
+# reached <start seconds> <bound>: success when that many seconds have passed since the start.
+reached() {
+    awk -v a=$((SECONDS - $1)) -v b="$2" 'BEGIN { exit !(a >= b) }'
+}
+
+# dispatch_run: start the one run of the workflow for the commit. No input but sha is passed.
+dispatch_run() {
+    local out
+    BASELINE_IDS=$(jq -c '[.[].databaseId]' <<<"$LIST_DISPATCH")
+    out=$(gh_call workflow run "$CODER_WORKFLOW_ARG" --repo "$CODER_REPO_ARG" --ref "$CODER_REF_ARG" -f "sha=$COMMIT" 2>&1) || {
+        printf 'TEMPLATE_BUILD not_started why=dispatch_refused: %s\n' "$(clip "$out")"
+        exit 1
+    }
+    DISPATCH_OUT=$out
+}
+
+# identify_run: the run this dispatch created. A line of the dispatch output that is exactly the
+# url of a run of the configured repo (letter case aside) names it. Otherwise the list of dispatch
+# runs is read again until exactly one id is not in the baseline; the url of another repo is never
+# taken.
+identify_run() {
+    local line prefix id list new count began=$SECONDS
+    prefix="https://github.com/${CODER_REPO_ARG,,}/actions/runs/"
+    while IFS= read -r line; do
+        line=${line%$'\r'}
+        [[ "${line,,}" == "$prefix"* ]] || continue
+        id=${line##*/}
+        [[ "$id" =~ ^[0-9]+$ ]] || continue
+        RUN_ID=$id
+        RUN_URL=$line
+        return 0
+    done <<<"$DISPATCH_OUT"
+    while :; do
+        read_list "databaseId,status,url" --event workflow_dispatch
+        list=$LIST_RESULT
+        new=$(jq -c --argjson base "$BASELINE_IDS" '[.[] | select((.databaseId as $i | $base | index($i)) | not)]' <<<"$list")
+        count=$(jq 'length' <<<"$new")
+        if [ "$count" -gt 1 ]; then
+            uncertain run_ambiguous "more than one new dispatch run showed up"
+        fi
+        if [ "$count" -eq 1 ]; then
+            RUN_ID=$(jq -r '.[0].databaseId | tostring' <<<"$new")
+            RUN_URL=$(jq -r '.[0].url // ""' <<<"$new")
+            [[ "$RUN_ID" =~ ^[0-9]+$ ]] || uncertain run_unreadable "the new run has no usable id"
+            return 0
+        fi
+        if reached "$began" "$FIND_BOUND"; then
+            uncertain run_not_found "the dispatch was accepted but no new run showed up in time"
+        fi
+        sleep "$POLL_INTERVAL"
+    done
+}
+
+# wait_run: poll the run until it has finished. The answer must name this run, the event
+# workflow_dispatch and the url of this run in the configured repo (letter case aside).
+wait_run() {
+    local began=$SECONDS out row id status conclusion event attempt url
+    while :; do
+        out=$(gh_call run view "$RUN_ID" --repo "$CODER_REPO_ARG" --json status,conclusion,attempt,url,event,databaseId 2>/dev/null) ||
+            uncertain run_unreadable "a read of the run failed or timed out" "$RUN_ID" "$RUN_URL"
+        row=$(jq -r '[(.databaseId | tostring), (.status // ""), (.conclusion // ""), (.event // ""), ((.attempt // 1) | tostring), (.url // "")] | join("|")' <<<"$out" 2>/dev/null) ||
+            uncertain run_unreadable "the read of the run did not print a JSON object" "$RUN_ID" "$RUN_URL"
+        IFS='|' read -r id status conclusion event attempt url <<<"$row"
+        if [ "$id" != "$RUN_ID" ] || [ "$event" != workflow_dispatch ] ||
+            [ "${url,,}" != "https://github.com/${CODER_REPO_ARG,,}/actions/runs/$RUN_ID" ] ||
+            ! [[ "$attempt" =~ ^[0-9]+$ ]]; then
+            uncertain run_unreadable "the answer does not name this run, a dispatch event and its url" "$RUN_ID" "$RUN_URL"
+        fi
+        if [ "$status" = completed ]; then
+            RUN_CONCLUSION=$conclusion
+            RUN_ATTEMPT=$attempt
+            return 0
+        fi
+        if reached "$began" "$WAIT_BOUND"; then
+            printf 'TEMPLATE_BUILD timeout run=%s url=%s commit=%s waited=%s\n' "$RUN_ID" "$(clip "$RUN_URL")" "$COMMIT" "$((SECONDS - began))"
+            exit 1
+        fi
+        sleep "$POLL_INTERVAL"
+    done
+}
+
+# judge_run: any conclusion but success is failed. A success is proven by the log: exactly one
+# valid version line whose name is stg-<first 12 hex of the commit>-<run id>-<attempt>.
+judge_run() {
+    local out names expected
+    if [ "$RUN_CONCLUSION" != success ]; then
+        printf 'TEMPLATE_BUILD failed run=%s conclusion=%s url=%s commit=%s\n' "$RUN_ID" "$(clip "$RUN_CONCLUSION")" "$(clip "$RUN_URL")" "$COMMIT"
+        exit 1
+    fi
+    out=$(gh_call run view "$RUN_ID" --repo "$CODER_REPO_ARG" --log 2>&1) ||
+        uncertain run_unreadable "the log of the run could not be read" "$RUN_ID" "$RUN_URL"
+    names=$(version_names "$out")
+    expected="stg-${COMMIT:0:12}-${RUN_ID}-${RUN_ATTEMPT}"
+    [ -n "$names" ] || uncertain version_missing "the log has no version line of the version step" "$RUN_ID" "$RUN_URL"
+    [ "$names" = "$expected" ] ||
+        uncertain version_mismatch "the version line of the log is not the one of this commit and run" "$RUN_ID" "$RUN_URL"
+    printf 'TEMPLATE_BUILD done run=%s version=%s commit=%s url=%s\n' "$RUN_ID" "$names" "$COMMIT" "$(clip "$RUN_URL")"
+    exit 0
+}
+
+# ---------------------------------------------------------------------------
 # run
 # ---------------------------------------------------------------------------
 
@@ -203,10 +314,12 @@
     LIST_DISPATCH=$LIST_RESULT
     scan_runs
     check_in_flight
-    # Interim body: the dispatch, the wait and the judgment are installed by the next task of the
-    # plan. Until then the script says so and claims no build.
-    printf 'TEMPLATE_BUILD uncertain why=run_unreadable: %s\n' "$(clip "the build steps are not installed yet")"
-    exit 1
+    # Steps 3 to 6: the one write, then the run it made, then the wait and the judgment.
+    dispatch_run
+    identify_run
+    printf 'TEMPLATE_BUILD dispatched run=%s url=%s commit=%s\n' "$RUN_ID" "$(clip "$RUN_URL")" "$COMMIT"
+    wait_run
+    judge_run
 }
 
 # ---------------------------------------------------------------------------
diff -- tests/skills/test_release_testing_build_template.py (untracked file, compared with the start snapshot)
--- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -11,6 +11,7 @@
 
 from __future__ import annotations
 
+import json
 import re
 import shutil
 import stat
@@ -390,8 +391,7 @@
 REPO = "acme/tools"
 WORKFLOW = "build.yml"
 URL = f"https://github.com/{REPO}/actions/runs"
-NOTE = "the build steps are not installed yet"
-INTERIM = f"TEMPLATE_BUILD uncertain why=run_unreadable: {NOTE}"
+REFUSED = "TEMPLATE_BUILD not_started why=dispatch_refused"
 LIST_ALL = r"run list"
 LIST_DISPATCH = r"run list .*--event workflow_dispatch"
 
@@ -461,6 +461,14 @@
     return [" ".join(c[:2]) for c in repo.gh.calls()]
 
 
+def reached_dispatch(repo: ScratchRepo, res: Result) -> None:
+    """The scan found no proof and no run in flight, so the call went on to the dispatch step. The
+    fake gh has no answer for the dispatch, so it is refused: one workflow run call, then the line."""
+    assert res.code == 1 and res.stdout.startswith(REFUSED + ": "), (res.stdout, res.stderr)
+    assert [c[:2] for c in repo.gh.calls() if c[0] == "workflow"] == [["workflow", "run"]]
+    assert "version=" not in res.stdout
+
+
 def test_a_finished_run_whose_log_proves_the_commit_is_resumed_and_nothing_is_dispatched(
     repo: ScratchRepo,
 ) -> None:
@@ -502,11 +510,8 @@
     fake_runs(repo, [run_row(8001)])
     fake_log(repo, 8001, bad_log)
     res = scan(repo)
-    # the dispatch step is the interim line until the plan task that installs it
-    assert res.stdout == INTERIM + "\n" and res.code == 1, (res.stdout, res.stderr)
     assert ["run", "view", "8001"] in [c[:3] for c in repo.gh.calls()]  # the log was read
-    assert "workflow" not in [c[0] for c in repo.gh.calls()]
-    assert "version=" not in res.stdout
+    reached_dispatch(repo, res)
 
 
 def test_the_scan_goes_on_to_an_older_run_that_proves_the_commit(repo: ScratchRepo) -> None:
@@ -526,9 +531,9 @@
     fake_runs(repo, runs)
     fake_log(repo, 9103, log_text())
     res = scan(repo)
-    assert res.stdout == INTERIM + "\n"
     views = [c for c in repo.gh.calls() if c[:2] == ["run", "view"]]
     assert [c[2] for c in views] == ["9103"], views
+    reached_dispatch(repo, res)
 
 
 def test_a_dispatch_run_that_is_still_running_stops_the_call_with_no_dispatch(repo: ScratchRepo) -> None:
@@ -690,7 +695,7 @@
     fake_log(repo, 9951, text)
     res = scan(repo)
     assert ["run", "view", "9951"] in [c[:3] for c in repo.gh.calls()]  # the log was read
-    assert res.stdout == INTERIM + "\n"
+    reached_dispatch(repo, res)
 
 
 def test_the_script_still_gives_its_normal_lines_when_timeout_is_not_on_the_path(
@@ -710,14 +715,14 @@
     assert res.code == 0 and "TEMPLATE_BUILD resumed run=9961" in res.stdout, (res.stdout, res.stderr)
 
 
-def test_no_call_of_the_scan_leaves_out_the_repo_and_none_dispatches(repo: ScratchRepo) -> None:
+def test_every_call_of_the_scan_carries_the_repo_and_the_workflow_and_the_list_size(repo: ScratchRepo) -> None:
     fake_runs(repo, [run_row(9971), run_row(9972, event="schedule")])
     fake_log(repo, 9971, log_text())
     fake_log(repo, 9972, log_text())
     res = scan(repo)
-    assert res.stdout == INTERIM + "\n"
+    reached_dispatch(repo, res)
     calls = repo.gh.calls()
-    assert subcommands(repo) == ["run list", "run list", "run view", "run view"], calls
+    assert subcommands(repo) == ["run list", "run list", "run view", "run view", "workflow run"], calls
     for call in calls:
         assert call[call.index("--repo") + 1] == REPO, call
     lists = [c for c in calls if c[:2] == ["run", "list"]]
@@ -725,3 +730,450 @@
     assert all(c[c.index("--limit") + 1] == "20" for c in lists), lists
     assert any("--event" in c and c[c.index("--event") + 1] == "workflow_dispatch" for c in lists)
 
+
+
+# ---------------------------------------------------------------------------
+# Task 5: the dispatch, the run identification, the wait and the judgment
+# ---------------------------------------------------------------------------
+
+FAST = {"RELEASE_TESTING_BUILD_INTERVAL": "0.05", "RELEASE_TESTING_BUILD_BOUND": "6"}
+NEW_RUN = 5001
+
+
+def view(
+    run_id: int,
+    status: str,
+    conclusion: str = "",
+    *,
+    event: str = "workflow_dispatch",
+    attempt: int = 1,
+    url: str | None = None,
+) -> dict:
+    """One answer of ``gh run view <id> --json ...``, in the form ``FakeGh.on_seq`` takes."""
+    body = {
+        "databaseId": run_id,
+        "status": status,
+        "conclusion": conclusion,
+        "attempt": attempt,
+        "url": url or f"{URL}/{run_id}",
+        "event": event,
+    }
+    return {"stdout": json.dumps(body), "stderr": "", "code": 0, "run": []}
+
+
+def fake_view(repo: ScratchRepo, run_id: int, answers: list[dict]) -> None:
+    repo.gh.on_seq(rf"run view {run_id} .*--json", answers)
+
+
+def fake_dispatch(repo: ScratchRepo, run_id: int | None = NEW_RUN, url: str | None = None) -> None:
+    """The answer of ``gh workflow run``: the URL of the new run on its own line (or no URL)."""
+    out = "" if run_id is None else f"{url or f'{URL}/{run_id}'}\n"
+    repo.gh.on(r"^workflow run", stdout=out)
+
+
+def dispatch_calls(repo: ScratchRepo) -> list[list[str]]:
+    return [c for c in repo.gh.calls() if c[0] == "workflow"]
+
+
+def finished_build(repo: ScratchRepo, conclusion: str = "success", log: str | None = None) -> None:
+    """The simplest whole build: nothing to resume, the dispatch prints the URL, the run view
+    answers queued, in_progress, then completed, and the log answers ``log`` (a proof by default)."""
+    fake_runs(repo, [], dispatch=[])
+    fake_dispatch(repo)
+    fake_view(
+        repo,
+        NEW_RUN,
+        [view(NEW_RUN, "queued"), view(NEW_RUN, "in_progress"), view(NEW_RUN, "completed", conclusion)],
+    )
+    fake_log(repo, NEW_RUN, log if log is not None else proof_for(COMMIT, NEW_RUN))
+
+
+def test_the_dispatch_carries_the_promoted_commit_and_nothing_else(repo: ScratchRepo) -> None:
+    m = repo.make_merge()
+    assert m != repo.x and len(m) == 40
+    finished_build(repo, log=proof_for(m, NEW_RUN))
+    res = scan(repo, env=FAST, commit=m)
+    assert res.code == 0, (res.stdout, res.stderr)
+    (call,) = dispatch_calls(repo)
+    assert call == ["workflow", "run", WORKFLOW, "--repo", REPO, "--ref", "stage", "-f", f"sha={m}"]
+    assert all(repo.x not in " ".join(c) for c in repo.gh.calls())
+    assert " ".join(call).count("sha=") == 1
+    assert "allow_unreleased_tree" not in " ".join(call)
+
+
+def test_a_successful_build_prints_dispatched_then_done_with_the_proven_version(repo: ScratchRepo) -> None:
+    finished_build(repo)
+    res = scan(repo, env=FAST)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout.splitlines() == [
+        f"TEMPLATE_BUILD dispatched run={NEW_RUN} url={URL}/{NEW_RUN} commit={COMMIT}",
+        f"TEMPLATE_BUILD done run={NEW_RUN} version=stg-{COMMIT[:12]}-{NEW_RUN}-1 commit={COMMIT} url={URL}/{NEW_RUN}",
+    ]
+    assert len(dispatch_calls(repo)) == 1
+    views = [c for c in repo.gh.calls() if c[:2] == ["run", "view"]]
+    json_views = [c for c in views if "--json" in c]
+    assert len(json_views) == 3 and len(views) == 4  # queued, in_progress, completed, then the log
+    assert json_views[0][-1] == "status,conclusion,attempt,url,event,databaseId"
+
+
+def test_the_version_name_carries_the_attempt_of_the_finished_run(repo: ScratchRepo) -> None:
+    fake_runs(repo, [], dispatch=[])
+    fake_dispatch(repo)
+    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success", attempt=2)])
+    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN, attempt=2))
+    res = scan(repo, env=FAST)
+    assert res.code == 0 and f"version=stg-{COMMIT[:12]}-{NEW_RUN}-2 " in res.stdout, res.stdout
+
+
+def test_the_defaults_of_the_skill_table_name_every_call_and_the_dispatch_ref(repo: ScratchRepo) -> None:
+    rows = parameter_rows()
+    default_repo = rows["CODER_REPO"][1].strip("`")
+    default_wf = rows["CODER_WORKFLOW"][1].strip("`")
+    default_ref = rows["CODER_REF"][1].strip("`")
+    run_url = f"https://github.com/{default_repo}/actions/runs"
+    fake_runs(repo, [], dispatch=[])
+    fake_dispatch(repo, url=f"{run_url}/{NEW_RUN}")
+    repo.gh.on_seq(
+        rf"run view {NEW_RUN} .*--json",
+        [
+            {
+                "stdout": json.dumps(
+                    {
+                        "databaseId": NEW_RUN,
+                        "status": "completed",
+                        "conclusion": "success",
+                        "attempt": 1,
+                        "url": f"{run_url}/{NEW_RUN}",
+                        "event": "workflow_dispatch",
+                    }
+                ),
+                "stderr": "",
+                "code": 0,
+                "run": [],
+            }
+        ],
+    )
+    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
+    args = good_args(coder_repo=default_repo, coder_workflow=default_wf, coder_ref=default_ref, commit=COMMIT)
+    res = repo.run(SCRIPT, *args, env=FAST)
+    assert res.code == 0, (res.stdout, res.stderr)
+    for call in repo.gh.calls():
+        assert call[call.index("--repo") + 1] == default_repo, call
+    (call,) = dispatch_calls(repo)
+    assert call[:3] == ["workflow", "run", default_wf] and call[call.index("--ref") + 1] == default_ref
+    lists = [c for c in repo.gh.calls() if c[:2] == ["run", "list"]]
+    assert all(c[c.index("--workflow") + 1] == default_wf for c in lists)
+
+
+def test_an_override_of_the_repo_and_the_workflow_changes_every_call(repo: ScratchRepo) -> None:
+    other_repo, other_wf = "other-org/other.tools", "other-build.yaml"
+    run_url = f"https://github.com/{other_repo}/actions/runs"
+    fake_runs(repo, [], dispatch=[])
+    fake_dispatch(repo, url=f"{run_url}/{NEW_RUN}")
+    repo.gh.on_seq(
+        rf"run view {NEW_RUN} .*--json",
+        [view(NEW_RUN, "completed", "success", url=f"{run_url}/{NEW_RUN}")],
+    )
+    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
+    args = good_args(coder_repo=other_repo, coder_workflow=other_wf, commit=COMMIT)
+    res = repo.run(SCRIPT, *args, env=FAST)
+    assert res.code == 0, (res.stdout, res.stderr)
+    calls = repo.gh.calls()
+    assert {" ".join(c[:2]) for c in calls} == {"run list", "workflow run", "run view"}
+    for call in calls:
+        assert call[call.index("--repo") + 1] == other_repo, call
+        assert REPO not in call and WORKFLOW not in call, call
+    assert [c for c in calls if c[:2] == ["run", "view"] and "--log" in c], calls  # the log read too
+
+
+def test_an_older_scheduled_run_and_an_earlier_dispatch_run_are_never_taken_for_the_new_one(
+    repo: ScratchRepo,
+) -> None:
+    older = [
+        run_row(4001, event="schedule"),
+        run_row(4002),
+    ]
+    other = log_text(f"stg-{OTHER_COMMIT[:12]}-4001-1")
+    fake_runs(repo, older)
+    fake_log(repo, 4001, other)
+    fake_log(repo, 4002, log_text(f"stg-{OTHER_COMMIT[:12]}-4002-1"))
+    fake_dispatch(repo)
+    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
+    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
+    res = scan(repo, env=FAST)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert f"done run={NEW_RUN} version=stg-{COMMIT[:12]}-{NEW_RUN}-1" in res.stdout
+    assert "4001" not in res.stdout and "4002" not in res.stdout
+
+
+def test_the_run_is_found_by_the_baseline_difference_when_no_url_is_printed(repo: ScratchRepo) -> None:
+    fake_runs(repo, [run_row(4002)])
+    fake_log(repo, 4002, log_text())
+    base = [{"databaseId": 4002, "status": "completed", "url": f"{URL}/4002"}]
+    after = [*base, {"databaseId": NEW_RUN, "status": "queued", "url": f"{URL}/{NEW_RUN}"}]
+    repo.gh.on_seq(LIST_DISPATCH, [{"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []} for x in (base, after)])
+    fake_dispatch(repo, None)
+    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
+    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
+    res = scan(repo, env=FAST)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert f"dispatched run={NEW_RUN} url={URL}/{NEW_RUN}" in res.stdout
+    assert f"done run={NEW_RUN}" in res.stdout
+
+
+def test_two_new_dispatch_runs_are_ambiguous_and_no_new_run_is_not_found(repo: ScratchRepo) -> None:
+    fake_runs(repo, [], dispatch=[])
+    two = [
+        {"databaseId": 6001, "status": "queued", "url": f"{URL}/6001"},
+        {"databaseId": 6002, "status": "queued", "url": f"{URL}/6002"},
+    ]
+    repo.gh.on_seq(LIST_DISPATCH, [{"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []} for x in ([], two)])
+    fake_dispatch(repo, None)
+    res = scan(repo, env=FAST)
+    assert res.code == 1 and res.stdout.startswith("TEMPLATE_BUILD uncertain why=run_ambiguous"), res.stdout
+    assert "version=" not in res.stdout and len(dispatch_calls(repo)) == 1
+
+    repo.gh.on(LIST_DISPATCH, stdout=[])
+    res2 = scan(repo, env={**FAST, "RELEASE_TESTING_BUILD_FIND_BOUND": "1"})
+    assert res2.code == 1 and res2.stdout.startswith("TEMPLATE_BUILD uncertain why=run_not_found"), res2.stdout
+    assert "version=" not in res2.stdout
+
+
+def test_a_failed_read_while_looking_for_the_new_run_is_run_unreadable(repo: ScratchRepo) -> None:
+    fake_runs(repo, [], dispatch=[])
+    repo.gh.on_seq(
+        LIST_DISPATCH,
+        [
+            {"stdout": "[]", "stderr": "", "code": 0, "run": []},
+            {"stdout": "", "stderr": "HTTP 502", "code": 1, "run": []},
+        ],
+    )
+    fake_dispatch(repo, None)
+    res = scan(repo, env=FAST)
+    assert res.code == 1 and res.stdout.startswith("TEMPLATE_BUILD uncertain why=run_unreadable"), res.stdout
+    assert len(dispatch_calls(repo)) == 1  # the dispatch was made; its run could not be looked for
+    assert "dispatched" not in res.stdout
+
+
+def test_a_printed_url_of_another_repo_is_never_taken_as_the_run(repo: ScratchRepo) -> None:
+    fake_runs(repo, [], dispatch=[])
+    fake_dispatch(repo, url="https://github.com/someone-else/tools/actions/runs/777")
+    after = [{"databaseId": NEW_RUN, "status": "queued", "url": f"{URL}/{NEW_RUN}"}]
+    repo.gh.on_seq(LIST_DISPATCH, [{"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []} for x in ([], after)])
+    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
+    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
+    res = scan(repo, env=FAST)
+    assert res.code == 0 and f"dispatched run={NEW_RUN} " in res.stdout, (res.stdout, res.stderr)
+    assert all("777" not in " ".join(c) for c in repo.gh.calls())
+
+
+def test_the_repo_is_compared_without_regard_to_letter_case(repo: ScratchRepo) -> None:
+    cased = f"https://github.com/Acme/Tools/actions/runs/{NEW_RUN}"
+    fake_runs(repo, [], dispatch=[])
+    fake_dispatch(repo, url=cased)
+    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success", url=cased)])
+    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
+    res = scan(repo, env=FAST)
+    assert res.code == 0 and f"url={cased} " in res.stdout, (res.stdout, res.stderr)
+
+
+def test_the_baseline_is_the_newest_dispatch_runs_not_the_newest_of_all_events(repo: ScratchRepo) -> None:
+    old_dispatch = 3000
+    newest_20 = [run_row(3100 + i, event="schedule") for i in range(20)]  # fills the list of all events
+    repo.gh.on(LIST_ALL, stdout=newest_20)
+    for r in newest_20:
+        repo.gh.fail(rf"run view {r['databaseId']} .*--log", stderr="log not found")
+    base = [{"databaseId": old_dispatch, "status": "completed", "url": f"{URL}/{old_dispatch}"}]
+    after = [{"databaseId": NEW_RUN, "status": "queued", "url": f"{URL}/{NEW_RUN}"}, *base]
+    repo.gh.on_seq(LIST_DISPATCH, [{"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []} for x in (base, after)])
+    fake_dispatch(repo, None)
+    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
+    fake_log(repo, NEW_RUN, proof_for(COMMIT, NEW_RUN))
+    res = scan(repo, env=FAST)
+    assert res.code == 0 and f"dispatched run={NEW_RUN} " in res.stdout, (res.stdout, res.stderr)
+
+
+def test_a_dispatch_that_is_refused_is_not_started_and_prints_the_clipped_reason(repo: ScratchRepo) -> None:
+    fake_runs(repo, [], dispatch=[])
+    repo.gh.on(r"^workflow run", stderr="HTTP 403: no permission\x1b[31m to run workflows\r", code=1)
+    res = scan(repo, env=FAST)
+    assert res.code == 1, (res.stdout, res.stderr)
+    # control characters are cut out of the reason, so it can never forge a line of ours
+    assert res.stdout == f"{REFUSED}: HTTP 403: no permission[31m to run workflows\n", res.stdout
+    assert "\x1b" not in res.stdout and "version=" not in res.stdout and "done" not in res.stdout
+    assert len(dispatch_calls(repo)) == 1
+
+
+@pytest.mark.parametrize("conclusion", ["failure", "cancelled", "timed_out"])
+def test_any_conclusion_but_success_is_failed_with_that_conclusion(repo: ScratchRepo, conclusion: str) -> None:
+    finished_build(repo, conclusion=conclusion)
+    res = scan(repo, env=FAST)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout.splitlines()[-1] == (
+        f"TEMPLATE_BUILD failed run={NEW_RUN} conclusion={conclusion} url={URL}/{NEW_RUN} commit={COMMIT}"
+    )
+    assert "version=" not in res.stdout and " done " not in res.stdout
+    assert not any("--log" in c for c in repo.gh.calls())  # no log is read for a failed run
+
+
+def test_a_run_that_does_not_finish_in_the_wait_bound_is_timeout_and_nothing_is_cancelled(
+    repo: ScratchRepo,
+) -> None:
+    fake_runs(repo, [], dispatch=[])
+    fake_dispatch(repo)
+    fake_view(repo, NEW_RUN, [view(NEW_RUN, "in_progress")])
+    res = scan(repo, env={"RELEASE_TESTING_BUILD_INTERVAL": "0.1", "RELEASE_TESTING_BUILD_BOUND": "1"})
+    assert res.code == 1, (res.stdout, res.stderr)
+    last = res.stdout.splitlines()[-1]
+    assert re.fullmatch(
+        rf"TEMPLATE_BUILD timeout run={NEW_RUN} url={re.escape(URL)}/{NEW_RUN} commit={COMMIT} waited=[0-9]+", last
+    ), last
+    assert "version=" not in res.stdout
+    assert [c[:2] for c in repo.gh.calls() if c[0] not in ("run", "workflow")] == []
+    assert all(c[:2] != ["run", "cancel"] for c in repo.gh.calls())
+
+
+@pytest.mark.parametrize(
+    "answer",
+    [
+        {"stdout": "", "stderr": "HTTP 500", "code": 1, "run": []},
+        {"stdout": "not json at all", "stderr": "", "code": 0, "run": []},
+        view(NEW_RUN + 1, "completed", "success"),  # another run id
+        view(NEW_RUN, "completed", "success", event="schedule"),  # another event
+        view(NEW_RUN, "completed", "success", url=f"https://github.com/other/tools/actions/runs/{NEW_RUN}"),
+    ],
+    ids=["read-fails", "not-json", "other-id", "other-event", "other-url"],
+)
+def test_a_run_view_that_fails_or_names_something_else_is_run_unreadable(repo: ScratchRepo, answer: dict) -> None:
+    fake_runs(repo, [], dispatch=[])
+    fake_dispatch(repo)
+    fake_view(repo, NEW_RUN, [answer])
+    res = scan(repo, env=FAST)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout.splitlines()[-1].startswith("TEMPLATE_BUILD uncertain why=run_unreadable"), res.stdout
+    assert "version=" not in res.stdout and " done " not in res.stdout
+    assert len(dispatch_calls(repo)) == 1
+    assert ["run", "view", str(NEW_RUN)] in [c[:3] for c in repo.gh.calls()]  # the run was read
+
+
+def test_a_log_that_cannot_be_read_after_success_is_run_unreadable(repo: ScratchRepo) -> None:
+    fake_runs(repo, [], dispatch=[])
+    fake_dispatch(repo)
+    fake_view(repo, NEW_RUN, [view(NEW_RUN, "completed", "success")])
+    repo.gh.fail(rf"run view {NEW_RUN} .*--log", stderr="HTTP 500")
+    res = scan(repo, env=FAST)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout.splitlines()[-1].startswith(f"TEMPLATE_BUILD uncertain why=run_unreadable run={NEW_RUN}")
+    assert "version=" not in res.stdout and " done " not in res.stdout
+
+
+def test_a_log_with_the_decoys_only_is_version_missing(repo: ScratchRepo) -> None:
+    finished_build(repo, log=log_text())
+    res = scan(repo, env=FAST)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout.splitlines()[-1].startswith(f"TEMPLATE_BUILD uncertain why=version_missing run={NEW_RUN}")
+    assert "version=" not in res.stdout.splitlines()[-1] and " done " not in res.stdout
+
+
+@pytest.mark.parametrize(
+    "bad_log",
+    [
+        log_text(f"stg-{OTHER_COMMIT[:12]}-{NEW_RUN}-1"),  # another commit
+        log_text(f"stg-{COMMIT[:12]}-{NEW_RUN}-1", f"stg-{COMMIT[:12]}-{NEW_RUN}-1"),  # two lines
+        log_text(f"stg-{COMMIT[:12]}-{NEW_RUN + 1}-1"),  # the right commit, another run id
+        log_text(f"stg-{COMMIT[:12]}-{NEW_RUN}-9"),  # the right commit, another attempt
+    ],
+    ids=["other-commit", "two-lines", "other-run-id", "other-attempt"],
+)
+def test_a_wrong_or_repeated_version_line_is_version_mismatch(repo: ScratchRepo, bad_log: str) -> None:
+    finished_build(repo, log=bad_log)
+    res = scan(repo, env=FAST)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout.splitlines()[-1].startswith(f"TEMPLATE_BUILD uncertain why=version_mismatch run={NEW_RUN}")
+    assert "version=" not in res.stdout.splitlines()[-1] and " done " not in res.stdout
+
+
+def test_escape_bytes_around_the_version_line_do_not_break_the_match(repo: ScratchRepo) -> None:
+    name = f"stg-{COMMIT[:12]}-{NEW_RUN}-1"
+    noisy = proof_for(COMMIT, NEW_RUN).replace(
+        f"STAGING_VERSION={name}", f"\x1b[32;1mSTAGING_VERSION={name}\x1b[0m\r"
+    )
+    finished_build(repo, log=noisy)
+    res = scan(repo, env=FAST)
+    assert res.code == 0 and f"done run={NEW_RUN} version={name} " in res.stdout, (res.stdout, res.stderr)
+
+
+def test_a_second_call_after_a_done_resumes_and_dispatches_nothing(repo: ScratchRepo) -> None:
+    finished_build(repo)
+    first = scan(repo, env=FAST)
+    assert first.code == 0 and len(dispatch_calls(repo)) == 1
+    # the same world, one call later: the finished run is now in the list
+    fake_runs(repo, [run_row(NEW_RUN)])
+    second = scan(repo, env=FAST)
+    assert second.code == 0, (second.stdout, second.stderr)
+    assert second.stdout.startswith(f"TEMPLATE_BUILD resumed run={NEW_RUN} version=stg-{COMMIT[:12]}-{NEW_RUN}-1")
+    assert len(dispatch_calls(repo)) == 1  # still the one dispatch of the first call
+
+
+def test_a_cancelled_run_is_failed_and_a_later_call_finds_the_build_that_took_its_place(
+    repo: ScratchRepo,
+) -> None:
+    finished_build(repo, conclusion="cancelled")
+    first = scan(repo, env=FAST)
+    assert first.code == 1 and "failed run=5001 conclusion=cancelled" in first.stdout
+    # the newer run (a scheduled tick behind the same queue) finished and built this commit
+    later = 5002
+    fake_runs(repo, [run_row(later, event="schedule"), run_row(NEW_RUN, conclusion="cancelled")])
+    fake_log(repo, later, proof_for(COMMIT, later))
+    second = scan(repo, env=FAST)
+    assert second.code == 0 and f"resumed run={later} " in second.stdout, (second.stdout, second.stderr)
+
+
+def test_a_red_earlier_run_does_not_block_a_new_dispatch(repo: ScratchRepo) -> None:
+    finished_build(repo)
+    fake_runs(repo, [run_row(4500, conclusion="failure")], dispatch=[])
+    res = scan(repo, env=FAST)
+    assert res.code == 0 and len(dispatch_calls(repo)) == 1, (res.stdout, res.stderr)
+
+
+def test_a_second_call_while_the_first_run_still_runs_is_dispatch_in_flight(repo: ScratchRepo) -> None:
+    fake_runs(repo, [], dispatch=[])
+    first_after = [{"databaseId": NEW_RUN, "status": "in_progress", "url": f"{URL}/{NEW_RUN}"}]
+    repo.gh.on_seq(
+        LIST_DISPATCH,
+        [{"stdout": json.dumps(x), "stderr": "", "code": 0, "run": []} for x in ([], first_after)],
+    )
+    fake_dispatch(repo)
+    fake_view(repo, NEW_RUN, [view(NEW_RUN, "in_progress")])
+    first = scan(repo, env={"RELEASE_TESTING_BUILD_INTERVAL": "0.1", "RELEASE_TESTING_BUILD_BOUND": "1"})
+    assert first.stdout.splitlines()[-1].startswith("TEMPLATE_BUILD timeout"), first.stdout
+    second = scan(repo, env=FAST)
+    assert second.code == 1, (second.stdout, second.stderr)
+    assert second.stdout.startswith(f"TEMPLATE_BUILD uncertain why=dispatch_in_flight run={NEW_RUN}"), second.stdout
+    assert len(dispatch_calls(repo)) == 1  # the second call dispatched nothing
+
+
+def test_a_run_view_that_hangs_ends_the_script_within_its_bounds(repo: ScratchRepo) -> None:
+    fake_runs(repo, [], dispatch=[])
+    fake_dispatch(repo)
+    repo.gh.on(rf"run view {NEW_RUN} .*--json", stdout="{}", run=[["sleep", "5"]])
+    started = time.monotonic()
+    res = scan(repo, env={**FAST, "RELEASE_TESTING_BUILD_GH_TIMEOUT": "1"})
+    elapsed = time.monotonic() - started
+    assert 0.9 <= elapsed < 4.5, elapsed  # cut at its bound, not waited for
+    assert len(dispatch_calls(repo)) == 1
+    assert res.code == 1 and res.stdout.splitlines()[-1].startswith("TEMPLATE_BUILD uncertain why=run_unreadable")
+
+
+def test_stdout_of_every_case_that_is_not_resumed_or_done_holds_no_version(repo: ScratchRepo) -> None:
+    finished_build(repo, conclusion="failure")
+    res = scan(repo, env=FAST)
+    assert "TEMPLATE_BUILD failed" in res.stdout  # the build ran and failed
+    assert "version=" not in res.stdout
+    assert not re.search(r"\bdone\b", res.stdout)
+
+
+def test_the_interim_line_is_gone_from_the_script() -> None:
+    text = SCRIPT.read_text(encoding="utf-8")
+    assert "not installed yet" not in text
+    assert "Interim body" not in text


Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Dependents (Q2b, Grep on the floor: shell and test code; context only, not in the touched set):
- scripts/build-template.sh is called by no other script and by no skill text yet; it is not yet in SCRIPTS of tests/skills/test_release_testing_protocol.py (a later task adds it).
- The Task 4 tests that stopped at the interim line were rewritten in this task to expect the dispatch step (the plan, Task 5, last sentence of its test paragraph); they are in the diff of the test file.
- The related suites, lint and the check for forbidden gh words are in .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-140128/artifacts/t5-green.log; the failing run against the interim script is t5-red.log.
- The A6 scan (tests/skills/test_release_testing_baselines.py) and the worker-contract audit read the script text; both pass (t5-green.log).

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
