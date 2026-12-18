e870f8659026cdb092a28ca6040d391c42e7f3bf
Review one task for spec compliance.

Task brief: ## Task 4: Implement the look-first scan with the version proof and the gh-call tests

Depends on: Task 3

In `src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh` implement step 2 of section 3.5 and the version proof of section 3.6. Two reads, both `gh run list --repo <coder> --workflow <file> --limit 20`: list (a) over all events with `--json databaseId,status,conclusion,event,url,attempt,createdAt`; list (b) with `--event workflow_dispatch` and `--json databaseId,status,url`. A failure, a timeout or a non-array answer of either prints `TEMPLATE_BUILD uncertain why=run_unreadable: ...` and exits 1 with no dispatch. From list (a), newest first, for each `completed` run with conclusion `success`, read its log with `gh run view <id> --repo <coder> --log` and apply the version proof: keep only lines whose second tab-separated field is exactly `D-07 Check the result` and whose third field, after its timestamp and one space, is exactly `STAGING_VERSION=<name>` with `<name>` matching `^stg-[0-9a-f]{12}-[0-9]+-[0-9]+$`, after stripping terminal escape bytes. A log is a proof for the commit only when exactly one such line exists and its name equals `stg-<first 12 hex of the commit>-<run id>-<that run's attempt>`. At the first proof print `TEMPLATE_BUILD resumed run=<id> version=<name> commit=<40 hex> url=<url>` and exit 0. A log that is not a proof (no line, a line for another commit, more than one line) means skip to the next run; the outcomes `version_missing` and `version_mismatch` belong to the judge of Task 5 and are not printed here. A log that cannot be read ends the call with `uncertain why=run_unreadable run=<id>` and no dispatch, except that a run whose event is not `workflow_dispatch` and whose read failed with an answer holding `log not found` or `HTTP 410` is skipped with one `note:` line on stderr (a timeout, any other failed read, and any dispatch run are never skipped). The scan as a whole stops at the scan bound with `uncertain why=run_unreadable`. From list (b), any run whose status is not `completed` prints `uncertain why=dispatch_in_flight run=<id> url=<url>` and exits 1. Keep the ids of list (b) as the baseline for Task 5. When the scan ends with no proof and no in-flight run, `cmd_run` goes on to the dispatch step; until Task 5 that step is the interim line of Task 3 (replaced there). `version=` is printed only by `resumed` and `done`.

Add to `tests/skills/test_release_testing_build_template.py` (design tests 8 and 8b, and the gh-call halves of test 1 that Task 3 could not hold): a log fixture in the real form (fields separated by tabs, a timestamp, the two echoed `$VERSION_NAME` decoy lines of run 49969847578, then the D-07 line `STAGING_VERSION=stg-35c13f457b94-49969847578-1`); a finished success run whose log proves the commit gives `resumed` and no `workflow run` call; a log with no line, a line for another commit, or two lines is skipped and the scan goes to the next run and then reaches the dispatch step (the interim line, and no `workflow run` call yet); an in-flight dispatch run gives `dispatch_in_flight` with no dispatch; a list read failure, a non-JSON list and a log read failure for a dispatch run give `run_unreadable` with no dispatch; an old scheduled run whose log answers `log not found`, and one answering `HTTP 410`, are skipped with a note while a timeout or another failure for a scheduled run is not skipped; the scan stops at `RELEASE_TESTING_BUILD_SCAN_BOUND`; a fake `gh` that sleeps past `RELEASE_TESTING_BUILD_GH_TIMEOUT` (use the `run` list of `FakeGh.on` to run `sleep`, which needs no harness change) makes that call a failed read; and with `timeout` hidden the script still gives its normal lines, where the test builds its own `PATH` folder of links to the tools the script needs (`bash`, `jq`, `sed`, `awk`, `tr`, `cut`, `dirname`, `date`, `sleep` and the fake `gh` of the bin folder that `ScratchRepo.env()` puts first on `PATH`; R1:MR-4) without `timeout`, because `ScratchRepo.env()` always puts `/usr/bin` and `/bin` on `PATH`.

Acceptance criteria:
- The new tests fail before the implementation (output in `./artifacts/t4-red.log`) and `uv run pytest tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
- No path of step 2 calls `gh workflow run`: the recorded `gh` calls of the resume and in-flight cases contain only `run list` and `run view` calls, each with `--repo` and the configured repo.
- Stdout of every case that is not `resumed` holds no `version=` text.
- The log fixture is a copy of the line shape of fact F5 of the source with no secret in it.

AC ids (in source order):
T4.AC1: The new tests fail before the implementation (output in `./artifacts/t4-red.log`) and `uv run pytest tests/skills/test_release_testing_build_template.py -q` passes after it, in full.
T4.AC2: No path of step 2 calls `gh workflow run`: the recorded `gh` calls of the resume and in-flight cases contain only `run list` and `run view` calls, each with `--repo` and the configured repo.
T4.AC3: Stdout of every case that is not `resumed` holds no `version=` text.
T4.AC4: The log fixture is a copy of the line shape of fact F5 of the source with no secret in it.
Global constraints: ## Constraints
- Section numbers below ("section 3.5", "section 7") mean the headings of `./source.md`. Section 10 of the source is the list of findings of the first plan review; every item in it is carried out in the task named for it below.
- Tests come first: for every behavior, write the test, run it, save the failing run output to the `./artifacts/` file the task names, then make it pass. An acceptance bullet names the test file and the tests it needs; it never requires a test that a later task writes.
- Python is run with `uv run` only. No task dispatches a live workflow: every test uses the fake `gh` of `tests/skills/release_testing_fakes.py` (`FakeGh`, `ScratchRepo`) and reads only tracked files.
- `src/superclaude/` is the source of truth. After the edits run `make sync-dev` so the ignored development copies match; the generated development copies under the ignored `.claude/` folder are never staged or committed.
- Plain English in every text file this plan edits, with no em dash and no en dash (the skill tests check this). The skill and the command never print a command for a person to run.
- `scripts/promote.sh`, `scripts/file-tests.sh`, `scripts/record.sh`, `templates/` and `refs/result.md` of the release-testing skill, `src/superclaude/cli/install_skill.py` and `docs/developer-guide/release-pipeline.md` are not edited. No file of the Coder repository is touched. `.dev/issues/` is never committed.
- Skill folder in this plan: `src/superclaude/skills/sc-release-testing-protocol/` (written "skill folder"; script paths are `scripts/...` inside it). The protocol test is `tests/skills/test_release_testing_protocol.py`; the command test is `tests/commands/test_release_testing_command.py`; the new test file is `tests/skills/test_release_testing_build_template.py`.
Start sha: e870f8659026cdb092a28ca6040d391c42e7f3bf
Diff against the start snapshot: diff -- src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh (untracked file, compared with the start snapshot)
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
@@ -90,6 +90,103 @@
 }
 
 # ---------------------------------------------------------------------------
+# The line that ends a call without a build
+# ---------------------------------------------------------------------------
+
+# uncertain <why> <text> [run id] [url]: print the one uncertain line and end the call (exit 1).
+# Nothing is guessed: no version is printed. The run id and the url, when given, are read back
+# from gh, so both are cleaned before they are printed.
+uncertain() {
+    local why=$1 text=$2 run=${3:-} url=${4:-} extra=""
+    [[ "$run" =~ ^[0-9]+$ ]] || run=""
+    [[ "$url" =~ ^[^[:space:]]+$ ]] || url=""
+    [ -z "$run" ] || extra=" run=$run"
+    [ -z "$url" ] || extra="$extra url=$(clip "$url")"
+    printf 'TEMPLATE_BUILD uncertain why=%s%s: %s\n' "$why" "$extra" "$(clip "$text")"
+    exit 1
+}
+
+# ---------------------------------------------------------------------------
+# Step 2, look first (read only): the two lists, the version proof, the scan
+# ---------------------------------------------------------------------------
+
+LIST_RESULT=""    # the JSON array that the last read_list call got
+LIST_ALL="[]"     # list (a): all events, with the fields the scan needs
+LIST_DISPATCH="[]" # list (b): the workflow_dispatch events; its ids are the baseline of step 4
+
+# read_list <json fields> [more gh run list arguments]: one bounded read of the newest runs of
+# the workflow. A failed or timed out read, or an answer that is not a JSON array, ends the call.
+read_list() {
+    local fields=$1 out
+    shift
+    out=$(gh_call run list --repo "$CODER_REPO_ARG" --workflow "$CODER_WORKFLOW_ARG" "$@" --limit "$LIST_SIZE" --json "$fields" 2>/dev/null) ||
+        uncertain run_unreadable "a read of the list of runs failed or timed out"
+    jq -e 'type == "array"' <<<"$out" >/dev/null 2>&1 ||
+        uncertain run_unreadable "a read of the list of runs did not print a JSON array"
+    LIST_RESULT=$out
+}
+
+# version_names <log text>: the version names the D-07 step printed, one per line. A line counts
+# only when its second tab field is exactly the D-07 step name and its third field, after the
+# timestamp and one space, is exactly STAGING_VERSION=<name> with a name of the shape the
+# workflow builds. Terminal escape bytes and carriage returns are stripped first. The echoed
+# script text of the step (its name part is not hex) never matches.
+version_names() {
+    local field
+    printf '%s\n' "$1" | tr -d '\r' | sed $'s/\x1b\\[[0-9;?]*[A-Za-z]//g' |
+        awk -F'\t' '$2 == "D-07 Check the result" { f = $3; sub(/^[^ ]+ /, "", f); print f }' |
+        while IFS= read -r field; do
+            if [[ "$field" =~ ^STAGING_VERSION=(stg-[0-9a-f]{12}-[0-9]+-[0-9]+)$ ]]; then
+                printf '%s\n' "${BASH_REMATCH[1]}"
+            fi
+        done
+}
+
+# scan_runs: from list (a), newest first, read the log of each finished successful run and stop
+# at the first run whose log proves the version of this commit: exactly one valid D-07 line
+# whose name is stg-<first 12 hex of the commit>-<run id>-<attempt of that run>. Any other log
+# (no line, another commit, more than one line) is not proof: the scan goes to the next run.
+scan_runs() {
+    local count i row id status conclusion event attempt url out rc names expected began=$SECONDS
+    count=$(jq 'length' <<<"$LIST_ALL")
+    for ((i = 0; i < count; i++)); do
+        if awk -v a=$((SECONDS - began)) -v b="$SCAN_BOUND" 'BEGIN { exit !(a >= b) }'; then
+            uncertain run_unreadable "the look-first scan passed its time bound"
+        fi
+        row=$(jq -r ".[$i] | [(.databaseId | tostring), (.status // \"\"), (.conclusion // \"\"), (.event // \"\"), ((.attempt // 1) | tostring), (.url // \"\")] | join(\"|\")" <<<"$LIST_ALL")
+        IFS='|' read -r id status conclusion event attempt url <<<"$row"
+        [[ "$id" =~ ^[0-9]+$ && "$attempt" =~ ^[0-9]+$ ]] ||
+            uncertain run_unreadable "a run of the list has no usable id"
+        [ "$status" = completed ] && [ "$conclusion" = success ] || continue
+        out=$(gh_call run view "$id" --repo "$CODER_REPO_ARG" --log 2>&1) && rc=0 || rc=$?
+        if [ "$rc" -ne 0 ]; then
+            # Only the log of an old run that is not a dispatch run may be gone (GitHub keeps logs
+            # for a limited time); a timeout, any other failure and any dispatch run is a failed read.
+            if [ "$rc" -ne 124 ] && [ "$event" != workflow_dispatch ] && { [[ "$out" == *"log not found"* ]] || [[ "$out" == *"HTTP 410"* ]]; }; then
+                printf 'note: %s\n' "$(clip "the log of run $id is gone; that run is skipped")" >&2
+                continue
+            fi
+            uncertain run_unreadable "the log of a run could not be read" "$id" "$url"
+        fi
+        names=$(version_names "$out")
+        expected="stg-${COMMIT:0:12}-${id}-${attempt}"
+        if [ "$names" = "$expected" ]; then
+            printf 'TEMPLATE_BUILD resumed run=%s version=%s commit=%s url=%s\n' "$id" "$names" "$COMMIT" "$(clip "$url")"
+            exit 0
+        fi
+    done
+}
+
+# check_in_flight: a dispatch run that has not finished may be a build of this commit that cannot
+# be read until it ends, so a new dispatch could repeat it: end the call with no dispatch.
+check_in_flight() {
+    local open
+    open=$(jq -r '[.[] | select(.status != "completed")][0] | if . == null then "" else "\(.databaseId)|\(.url // "")" end' <<<"$LIST_DISPATCH")
+    [ -z "$open" ] && return 0
+    uncertain dispatch_in_flight "an earlier dispatch run has not finished" "${open%%|*}" "${open#*|}"
+}
+
+# ---------------------------------------------------------------------------
 # run
 # ---------------------------------------------------------------------------
 
@@ -99,8 +196,15 @@
     need_set commit coder-repo coder-workflow coder-ref
     [[ "$COMMIT" =~ ^[0-9a-f]{40}$ ]] || usage_error "--commit needs a full 40-digit lowercase hex commit sha"
     apply_settings
-    # Interim body: the look-first scan, the dispatch and the wait are installed by the next
-    # tasks of the plan. Until then the script says so and claims no build.
+    # Step 2: look first. Both lists are read before anything is decided.
+    read_list "databaseId,status,conclusion,event,url,attempt,createdAt"
+    LIST_ALL=$LIST_RESULT
+    read_list "databaseId,status,url" --event workflow_dispatch
+    LIST_DISPATCH=$LIST_RESULT
+    scan_runs
+    check_in_flight
+    # Interim body: the dispatch, the wait and the judgment are installed by the next task of the
+    # plan. Until then the script says so and claims no build.
     printf 'TEMPLATE_BUILD uncertain why=run_unreadable: %s\n' "$(clip "the build steps are not installed yet")"
     exit 1
 }
diff -- tests/skills/test_release_testing_build_template.py (untracked file, compared with the start snapshot)
--- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -12,8 +12,10 @@
 from __future__ import annotations
 
 import re
+import shutil
 import stat
 import subprocess
+import time
 from pathlib import Path
 
 import pytest
@@ -376,3 +378,350 @@
     header = "\n".join(COMMON.read_text(encoding="utf-8").splitlines()[:12])
     assert not stale.search(header), header
 
+
+# ---------------------------------------------------------------------------
+# Task 4: the look-first scan, the version proof and the gh-call rules
+# ---------------------------------------------------------------------------
+
+# A commit whose first 12 hex digits are the version of the finished run 49969847578 that fact F5
+# of the design read: stg-35c13f457b94-49969847578-1.
+COMMIT = "35c13f457b94" + "0" * 28
+OTHER_COMMIT = "aaaaaaaaaaaa" + "1" * 28
+REPO = "acme/tools"
+WORKFLOW = "build.yml"
+URL = f"https://github.com/{REPO}/actions/runs"
+NOTE = "the build steps are not installed yet"
+INTERIM = f"TEMPLATE_BUILD uncertain why=run_unreadable: {NOTE}"
+LIST_ALL = r"run list"
+LIST_DISPATCH = r"run list .*--event workflow_dispatch"
+
+
+def run_row(
+    run_id: int,
+    *,
+    status: str = "completed",
+    conclusion: str | None = "success",
+    event: str = "workflow_dispatch",
+    attempt: int = 1,
+) -> dict:
+    return {
+        "databaseId": run_id,
+        "status": status,
+        "conclusion": conclusion,
+        "event": event,
+        "url": f"{URL}/{run_id}",
+        "attempt": attempt,
+        "createdAt": "2026-12-18T12:00:00Z",
+    }
+
+
+def log_text(*names: str, decoys: bool = True) -> str:
+    """A run log in the real shape of fact F5: tab-separated fields, a timestamp in front of
+    the text, the two echoed decoy lines of the script, then one D-07 line per name."""
+    rows = []
+    if decoys:
+        rows += [
+            'echo "STAGING_VERSION=$VERSION_NAME"',
+            "STAGING_VERSION=$VERSION_NAME",
+        ]
+    rows += [f"STAGING_VERSION={name}" for name in names]
+    out = ["stage\tD-06 Push the version\t2026-12-18T12:00:00.0000000Z pushed"]
+    for i, row in enumerate(rows):
+        out.append(f"stage\tD-07 Check the result\t2026-12-18T12:00:0{i}.0000000Z {row}")
+    out.append("stage\tD-08 Done\t2026-12-18T12:00:09.0000000Z finished")
+    return "\n".join(out) + "\n"
+
+
+def proof_for(commit: str, run_id: int, attempt: int = 1) -> str:
+    return log_text(f"stg-{commit[:12]}-{run_id}-{attempt}")
+
+
+def fake_runs(repo: ScratchRepo, runs: list[dict], dispatch: list[dict] | None = None) -> None:
+    """The two lists the scan reads: all events, then the workflow_dispatch events."""
+    repo.gh.on(LIST_ALL, stdout=runs)
+    if dispatch is None:
+        dispatch = [
+            {"databaseId": r["databaseId"], "status": r["status"], "url": r["url"]}
+            for r in runs
+            if r["event"] == "workflow_dispatch"
+        ]
+    repo.gh.on(LIST_DISPATCH, stdout=dispatch)
+
+
+def fake_log(repo: ScratchRepo, run_id: int, text: str, **kw: object) -> None:
+    repo.gh.on(rf"run view {run_id} .*--log", stdout=text, **kw)  # type: ignore[arg-type]
+
+
+def scan(repo: ScratchRepo, *, env: dict[str, str] | None = None, commit: str = COMMIT) -> Result:
+    args = good_args(commit=commit, coder_repo=REPO, coder_workflow=WORKFLOW)
+    return repo.run(SCRIPT, *args, env=env)
+
+
+def subcommands(repo: ScratchRepo) -> list[str]:
+    return [" ".join(c[:2]) for c in repo.gh.calls()]
+
+
+def test_a_finished_run_whose_log_proves_the_commit_is_resumed_and_nothing_is_dispatched(
+    repo: ScratchRepo,
+) -> None:
+    fake_runs(repo, [run_row(49969847578)])
+    fake_log(repo, 49969847578, proof_for(COMMIT, 49969847578))
+    res = scan(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout == (
+        f"TEMPLATE_BUILD resumed run=49969847578 version=stg-35c13f457b94-49969847578-1 "
+        f"commit={COMMIT} url={URL}/49969847578\n"
+    )
+    calls = repo.gh.calls()
+    assert subcommands(repo) == ["run list", "run list", "run view"], calls
+    for call in calls:
+        assert call[call.index("--repo") + 1] == REPO, call
+        assert call[0] != "workflow", call
+
+
+def test_the_scan_takes_the_attempt_of_that_run_into_the_version_name(repo: ScratchRepo) -> None:
+    fake_runs(repo, [run_row(7001, attempt=3)])
+    fake_log(repo, 7001, proof_for(COMMIT, 7001, attempt=3))
+    res = scan(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert f"version=stg-{COMMIT[:12]}-7001-3 " in res.stdout
+
+
+@pytest.mark.parametrize(
+    "bad_log",
+    [
+        log_text(),  # the decoy lines only, no D-07 answer
+        log_text(f"stg-{OTHER_COMMIT[:12]}-8001-1"),  # a version of another commit
+        log_text(f"stg-{COMMIT[:12]}-8001-1", f"stg-{COMMIT[:12]}-8001-1"),  # two lines
+    ],
+    ids=["no-line", "other-commit", "two-lines"],
+)
+def test_a_log_that_is_not_proof_is_skipped_and_the_scan_reaches_the_dispatch_step(
+    repo: ScratchRepo, bad_log: str
+) -> None:
+    fake_runs(repo, [run_row(8001)])
+    fake_log(repo, 8001, bad_log)
+    res = scan(repo)
+    # the dispatch step is the interim line until the plan task that installs it
+    assert res.stdout == INTERIM + "\n" and res.code == 1, (res.stdout, res.stderr)
+    assert ["run", "view", "8001"] in [c[:3] for c in repo.gh.calls()]  # the log was read
+    assert "workflow" not in [c[0] for c in repo.gh.calls()]
+    assert "version=" not in res.stdout
+
+
+def test_the_scan_goes_on_to_an_older_run_that_proves_the_commit(repo: ScratchRepo) -> None:
+    fake_runs(repo, [run_row(9002), run_row(9001)])
+    fake_log(repo, 9002, log_text())
+    fake_log(repo, 9001, proof_for(COMMIT, 9001))
+    res = scan(repo)
+    assert res.code == 0 and f"resumed run=9001 version=stg-{COMMIT[:12]}-9001-1" in res.stdout
+
+
+def test_only_finished_successful_runs_are_read(repo: ScratchRepo) -> None:
+    runs = [
+        run_row(9101, status="completed", conclusion="failure"),
+        run_row(9102, status="completed", conclusion="cancelled"),
+        run_row(9103, status="completed", conclusion="success"),
+    ]
+    fake_runs(repo, runs)
+    fake_log(repo, 9103, log_text())
+    res = scan(repo)
+    assert res.stdout == INTERIM + "\n"
+    views = [c for c in repo.gh.calls() if c[:2] == ["run", "view"]]
+    assert [c[2] for c in views] == ["9103"], views
+
+
+def test_a_dispatch_run_that_is_still_running_stops_the_call_with_no_dispatch(repo: ScratchRepo) -> None:
+    runs = [run_row(9201, status="in_progress", conclusion=None)]
+    fake_runs(repo, runs)
+    res = scan(repo)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout == (
+        f"TEMPLATE_BUILD uncertain why=dispatch_in_flight run=9201 url={URL}/9201: "
+        "an earlier dispatch run has not finished\n"
+    )
+    assert subcommands(repo) == ["run list", "run list"]
+    for call in repo.gh.calls():
+        assert call[call.index("--repo") + 1] == REPO, call
+
+
+def test_a_queued_dispatch_run_counts_as_in_flight_too(repo: ScratchRepo) -> None:
+    fake_runs(repo, [run_row(9301, status="queued", conclusion=None)])
+    res = scan(repo)
+    assert res.code == 1 and "why=dispatch_in_flight run=9301" in res.stdout
+
+
+def test_a_finished_proof_wins_over_an_in_flight_run_of_another_commit(repo: ScratchRepo) -> None:
+    fake_runs(
+        repo,
+        [run_row(9402, status="in_progress", conclusion=None), run_row(9401)],
+    )
+    fake_log(repo, 9401, proof_for(COMMIT, 9401))
+    res = scan(repo)
+    assert res.code == 0 and "TEMPLATE_BUILD resumed run=9401" in res.stdout
+
+
+def test_a_failed_or_non_json_list_read_is_run_unreadable_with_no_dispatch(repo: ScratchRepo) -> None:
+    repo.gh.fail(LIST_ALL, stderr="HTTP 502 bad gateway")
+    res = scan(repo)
+    assert res.code == 1 and res.stdout.startswith("TEMPLATE_BUILD uncertain why=run_unreadable"), res.stdout
+    assert subcommands(repo) == ["run list"]
+
+
+def test_a_non_array_answer_of_either_list_is_run_unreadable(repo: ScratchRepo) -> None:
+    repo.gh.on(LIST_ALL, stdout="this is not json")
+    res = scan(repo)
+    assert res.code == 1 and "why=run_unreadable" in res.stdout and "version=" not in res.stdout
+    assert subcommands(repo) == ["run list"]  # the first list was read and was not an array
+    repo.gh.on(LIST_ALL, stdout=[run_row(1)])
+    repo.gh.on(LIST_DISPATCH, stdout={"not": "an array"})
+    res2 = scan(repo)
+    assert res2.code == 1 and "why=run_unreadable" in res2.stdout
+    assert subcommands(repo)[1:] == ["run list", "run list"]  # the second answer was not an array
+    assert all(c[0] != "workflow" for c in repo.gh.calls())
+
+
+def test_a_failed_second_list_read_is_run_unreadable(repo: ScratchRepo) -> None:
+    repo.gh.on(LIST_ALL, stdout=[])
+    repo.gh.fail(LIST_DISPATCH, stderr="HTTP 500")
+    res = scan(repo)
+    assert res.code == 1 and "why=run_unreadable" in res.stdout
+    assert subcommands(repo) == ["run list", "run list"]  # both lists were read
+    assert all(c[0] != "workflow" for c in repo.gh.calls())
+
+
+def test_a_log_that_cannot_be_read_for_a_dispatch_run_is_run_unreadable_with_no_dispatch(
+    repo: ScratchRepo,
+) -> None:
+    fake_runs(repo, [run_row(9501)])
+    repo.gh.fail(r"run view 9501 .*--log", stderr="log not found")
+    res = scan(repo)
+    # a dispatch run is never skipped, whatever the answer says
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout.startswith("TEMPLATE_BUILD uncertain why=run_unreadable run=9501"), res.stdout
+    assert all(c[0] != "workflow" for c in repo.gh.calls())
+
+
+@pytest.mark.parametrize("answer", ["log not found", "HTTP 410: Gone"])
+def test_the_log_of_an_old_scheduled_run_that_is_gone_is_skipped_with_a_note(
+    repo: ScratchRepo, answer: str
+) -> None:
+    runs = [run_row(9602, event="schedule"), run_row(9601)]
+    fake_runs(repo, runs)
+    repo.gh.fail(r"run view 9602 .*--log", stderr=answer)
+    fake_log(repo, 9601, proof_for(COMMIT, 9601))
+    res = scan(repo)
+    assert res.code == 0 and "TEMPLATE_BUILD resumed run=9601" in res.stdout, (res.stdout, res.stderr)
+    assert res.stderr.startswith("note: ") and "9602" in res.stderr, res.stderr
+
+
+@pytest.mark.parametrize("answer", ["HTTP 502 bad gateway", "connection reset"])
+def test_another_failure_for_a_scheduled_run_is_not_skipped(repo: ScratchRepo, answer: str) -> None:
+    fake_runs(repo, [run_row(9701, event="schedule")])
+    repo.gh.fail(r"run view 9701 .*--log", stderr=answer)
+    res = scan(repo)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout.startswith("TEMPLATE_BUILD uncertain why=run_unreadable run=9701"), res.stdout
+
+
+def test_a_timed_out_read_of_a_scheduled_run_is_not_skipped_even_with_the_gone_text(
+    repo: ScratchRepo, tmp_path: Path
+) -> None:
+    fake_runs(repo, [run_row(9801, event="schedule")])
+    # a timeout that gives up on the log read after printing the words of a gone log (exit 124)
+    folder = tmp_path / "fake-timeout"
+    folder.mkdir()
+    fake = folder / "timeout"
+    fake.write_text(
+        '#!/bin/bash\nshift\nif [ "${3:-}" = view ]; then echo "log not found"; exit 124; fi\nexec "$@"\n',
+        encoding="utf-8",
+    )
+    fake.chmod(0o755)
+    res = scan(repo, env={"PATH": f"{folder}:{repo.env()['PATH']}"})
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout.startswith("TEMPLATE_BUILD uncertain why=run_unreadable run=9801"), res.stdout
+    assert "note:" not in res.stderr, res.stderr
+
+
+def test_a_gh_call_that_hangs_past_its_bound_is_a_failed_read(repo: ScratchRepo) -> None:
+    repo.gh.on(LIST_ALL, stdout=[], run=[["sleep", "5"]])
+    started = time.monotonic()
+    res = scan(repo, env={"RELEASE_TESTING_BUILD_GH_TIMEOUT": "1"})
+    elapsed = time.monotonic() - started
+    assert 0.9 <= elapsed < 4.5, elapsed  # the call was cut at its bound, not waited for
+    assert res.code == 1 and "why=run_unreadable" in res.stdout, (res.stdout, res.stderr)
+    assert subcommands(repo) == ["run list"]
+    assert all(c[0] != "workflow" for c in repo.gh.calls())
+
+
+def test_the_scan_stops_at_its_bound(repo: ScratchRepo) -> None:
+    runs = [run_row(9800 + i) for i in range(4)]
+    fake_runs(repo, runs)
+    for r in runs:
+        fake_log(repo, r["databaseId"], log_text(), run=[["sleep", "2"]])
+    started = time.monotonic()
+    res = scan(repo, env={"RELEASE_TESTING_BUILD_SCAN_BOUND": "1"})
+    assert time.monotonic() - started < 7
+    assert res.code == 1 and "why=run_unreadable" in res.stdout, (res.stdout, res.stderr)
+    views = [c for c in repo.gh.calls() if c[:2] == ["run", "view"]]
+    assert len(views) == 1, views  # the second read never started
+    assert all(c[0] != "workflow" for c in repo.gh.calls())
+
+
+def test_the_version_name_is_matched_through_escape_bytes_and_carriage_returns(repo: ScratchRepo) -> None:
+    fake_runs(repo, [run_row(9901)])
+    name = f"stg-{COMMIT[:12]}-9901-1"
+    noisy = log_text(name).replace(
+        f"STAGING_VERSION={name}", f"\x1b[32;1mSTAGING_VERSION={name}\x1b[0m\r"
+    )
+    fake_log(repo, 9901, noisy)
+    res = scan(repo)
+    assert res.code == 0 and f"version={name} " in res.stdout, (res.stdout, res.stderr)
+
+
+def test_a_decoy_that_only_looks_like_the_answer_is_never_taken_for_it(repo: ScratchRepo) -> None:
+    fake_runs(repo, [run_row(9951)])
+    # the word D-07 in the wrong field, and the right field with the wrong shape
+    text = (
+        f"other\tD-07 Check the result\t2026-12-18T12:00:00Z see STAGING_VERSION=stg-{COMMIT[:12]}-9951-1\n"
+        f"stage\tD-06 Push the version\t2026-12-18T12:00:00Z STAGING_VERSION=stg-{COMMIT[:12]}-9951-1\n"
+        f"stage\tD-07 Check the result\t2026-12-18T12:00:00Z STAGING_VERSION=stg-{COMMIT[:12]}-9951\n"
+    )
+    fake_log(repo, 9951, text)
+    res = scan(repo)
+    assert ["run", "view", "9951"] in [c[:3] for c in repo.gh.calls()]  # the log was read
+    assert res.stdout == INTERIM + "\n"
+
+
+def test_the_script_still_gives_its_normal_lines_when_timeout_is_not_on_the_path(
+    repo: ScratchRepo, tmp_path: Path
+) -> None:
+    fake_runs(repo, [run_row(9961)])
+    fake_log(repo, 9961, proof_for(COMMIT, 9961))
+    only = tmp_path / "only-these-tools"
+    only.mkdir()
+    for tool in ("bash", "jq", "sed", "awk", "tr", "cut", "dirname", "date", "sleep"):
+        found = shutil.which(tool)
+        assert found, tool
+        (only / tool).symlink_to(found)
+    (only / "gh").symlink_to(repo.bin_dir / "gh")
+    assert shutil.which("timeout", path=str(only)) is None
+    res = scan(repo, env={"PATH": str(only)})
+    assert res.code == 0 and "TEMPLATE_BUILD resumed run=9961" in res.stdout, (res.stdout, res.stderr)
+
+
+def test_no_call_of_the_scan_leaves_out_the_repo_and_none_dispatches(repo: ScratchRepo) -> None:
+    fake_runs(repo, [run_row(9971), run_row(9972, event="schedule")])
+    fake_log(repo, 9971, log_text())
+    fake_log(repo, 9972, log_text())
+    res = scan(repo)
+    assert res.stdout == INTERIM + "\n"
+    calls = repo.gh.calls()
+    assert subcommands(repo) == ["run list", "run list", "run view", "run view"], calls
+    for call in calls:
+        assert call[call.index("--repo") + 1] == REPO, call
+    lists = [c for c in calls if c[:2] == ["run", "list"]]
+    assert all(c[c.index("--workflow") + 1] == WORKFLOW for c in lists), lists
+    assert all(c[c.index("--limit") + 1] == "20" for c in lists), lists
+    assert any("--event" in c and c[c.index("--event") + 1] == "workflow_dispatch" for c in lists)
+


Codegraph context
index_state: fresh
checked_at: 2026-12-18T14:07:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1432-rt-starts-coder-build
call codegraph only when index_state: fresh, never to widen scope
Dependents (Q2b, Grep on the floor: shell and test code; context only, not in the touched set):
- scripts/build-template.sh is called by no other script yet; tests/skills/test_release_testing_protocol.py does not list it in SCRIPTS yet (a later task adds it).
- clip, usage_error, parse_flags and need_set come from scripts/common.sh (unchanged by this task).
- tests/skills/test_release_testing_baselines.py (A6 scan) reads every gh string of the script; the related suites and lint are in .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-140128/artifacts/t4-green.log; the failing run is t4-red.log.
- The interim line at the end of cmd_run is replaced by the next task (dispatch); the tests of this task that reach it pin that line and are rewritten there (plan, Task 5).

Delta diff from the previous reviewed tree (empty on the first review): --- a/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh
@@ -162,7 +162,7 @@
         if [ "$rc" -ne 0 ]; then
             # Only the log of an old run that is not a dispatch run may be gone (GitHub keeps logs
             # for a limited time); a timeout, any other failure and any dispatch run is a failed read.
-            if [ "$event" != workflow_dispatch ] && { [[ "$out" == *"log not found"* ]] || [[ "$out" == *"HTTP 410"* ]]; }; then
+            if [ "$rc" -ne 124 ] && [ "$event" != workflow_dispatch ] && { [[ "$out" == *"log not found"* ]] || [[ "$out" == *"HTTP 410"* ]]; }; then
                 printf 'note: %s\n' "$(clip "the log of run $id is gone; that run is skipped")" >&2
                 continue
             fi
--- a/tests/skills/test_release_testing_build_template.py
+++ b/tests/skills/test_release_testing_build_template.py
@@ -624,6 +624,25 @@
     assert res.stdout.startswith("TEMPLATE_BUILD uncertain why=run_unreadable run=9701"), res.stdout
 
 
+def test_a_timed_out_read_of_a_scheduled_run_is_not_skipped_even_with_the_gone_text(
+    repo: ScratchRepo, tmp_path: Path
+) -> None:
+    fake_runs(repo, [run_row(9801, event="schedule")])
+    # a timeout that gives up on the log read after printing the words of a gone log (exit 124)
+    folder = tmp_path / "fake-timeout"
+    folder.mkdir()
+    fake = folder / "timeout"
+    fake.write_text(
+        '#!/bin/bash\nshift\nif [ "${3:-}" = view ]; then echo "log not found"; exit 124; fi\nexec "$@"\n',
+        encoding="utf-8",
+    )
+    fake.chmod(0o755)
+    res = scan(repo, env={"PATH": f"{folder}:{repo.env()['PATH']}"})
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.stdout.startswith("TEMPLATE_BUILD uncertain why=run_unreadable run=9801"), res.stdout
+    assert "note:" not in res.stderr, res.stderr
+
+
 def test_a_gh_call_that_hangs_past_its_bound_is_a_failed_read(repo: ScratchRepo) -> None:
     repo.gh.on(LIST_ALL, stdout=[], run=[["sleep", "5"]])
     started = time.monotonic()

Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/build-template.sh:165 anchor="a timeout or another failure for a scheduled run is not skipped" chk=n,n,n,y family=timeout-not-skipped fix=add `[ "$rc" -ne 124 ]` to the skip condition at line 165, and add a test where an old scheduled run's `run view` sleeps past `RELEASE_TESTING_BUILD_GH_TIMEOUT` (its partial output may hold `log not found`) and the call ends with `run_unreadable run=<id>` covers="a timeout or another failure for a scheduled run is not skipped": The brief lists a timeout for a scheduled run as a case the tests must show is not skipped, and the test only tries `HTTP 502 bad gateway` and `connection reset`. The skip decision reads only the text in the combined output and never the exit code 124, so a timed-out read whose partial output holds `log not found` or `HTTP 410` would be skipped.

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
