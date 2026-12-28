29dd250d37344dd5cd88d17896ae795e41d35d86
Review one task for spec compliance.

Task brief: ## Task 1: Bound the release wait and ignore pull requests from forks

In `src/superclaude/skills/sc-release-protocol/scripts/release.sh`. C-0835: end `cmd_wait` with `why=wait_timeout` after `RELEASE_WAIT_MAX_SECONDS` seconds (default 86400), and with `why=wait_unreadable reason=no_answer` after 30 unreadable reads in a row (an empty or unknown first word of `branch-landed.sh`, an `UNKNOWN` answer with a reason that can change, or a failed review read); a readable answer resets the count; a setting that is not a number ends with `why=wait_unreadable reason=bad_setting`. C-0836: request `isCrossRepository` in the `gh pr list` calls of `cmd_state` (open pull requests), `cmd_open` and `cmd_back` and count only entries where it is `false`; in `cmd_back` also require the head commit of the pull request to equal the tip of the fetched `origin/<release>`. The merge step (`cmd_merge`) keeps its behaviour; that a forked pull request beside the real one still stops it with `not_exactly_one` is a known note. C-0864 for this script: the header says it works only in this repository, and when it stops on the origin check it says the same on standard error and leaves standard output as it is. Keep the header's list of settings and the wait text and the `pr_closed, wait_unreadable` row of `sc-release-protocol/SKILL.md` true.

Acceptance criteria:
- T1.AC1: New tests in `tests/skills/test_release_protocol.py` fail on the old script for: a wait that never gets a readable answer (also when only the review read fails), a wait past its time bound, a setting that is not a number, and a back step offered a cross-repository pull request whose head is the real release tip; a back step whose pull request head differs from the release tip stops with no merge.
- T1.AC2: Further tests show that a readable answer resets the unreadable count (29 unreadable, one readable, more unreadable does not stop at 30 in total) and that the state and open steps do not count a cross-repository pull request.
- T1.AC3: The other tests of that file pass: their fake lists return `isCrossRepository`, and the merge-back fixtures use the real release tip as the pull request head, with the matching check answers and merge arguments.
- T1.AC4: The pinned `gh pr list` line of the open step is updated in `tests/skills/test_worker_contract.py` and `tests/skills/test_decide_pipeline_suite.py`, and both files pass.
- T1.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-protocol/scripts/release.sh:37
- T1.AC6: `./artifacts/outcomes-part3.md` has a line for C-0835 and C-0836.
Global constraints: - One pull request against `integration` on `IronbellyOrg/IronClaude`; its body says `Refs IronbellyOrg/IronClaude#1782`.
- Each task records one line per statement it handles in `./artifacts/outcomes-part3.md`: the C-number, then `fixed` (naming the changed file and test), `not a defect` (naming the line that shows it) or `known note` (what is left and why). No follow-up issues are filed. These lines go into the pull request body, where each `fixed` line also names its commit id. A security statement left open is marked `SECURITY OPEN`.
- Read the real code first. Find lines by their text, not their number.
- Do not change the release procedure (the order and gates of release steps). Do not fix findings of other work areas.
- Edit under `src/superclaude/` only, then run `make sync-dev`; never stage anything under `.claude/`.
- Do not run `make test`; run the named test files, `make lint`, `uv run ruff format --check src/ tests/` and `make sync-dev && make verify-sync`.
- When a change moves a line listed in `docs/testing/release/a6-baseline.md`, update that row from the failure of `tests/skills/test_release_testing_baselines.py`.
Start sha: 29dd250d37344dd5cd88d17896ae795e41d35d86
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md b/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
new file mode 100644
index 0000000000..da5e253421
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-releaseP3-20261227-200907/artifacts/outcomes-part3.md
@@ -0,0 +1,6 @@
+# Outcomes, Part 3
+
+- C-0835: fixed. `sc-release-protocol/scripts/release.sh wait` ends `wait_timeout` after `RELEASE_WAIT_MAX_SECONDS` and `wait_unreadable` after 30 unreadable reads in a row; the pause still takes any form `sleep` takes; tests in `tests/skills/test_release_protocol.py`.
+- C-0836: fixed. The state, open and merge-back steps count only pull requests of this repository, and the merge-back step requires the head to be the release tip; same test file, with the pinned line updated in `test_worker_contract.py` and `test_decide_pipeline_suite.py`. Known note: in the merge step a forked pull request beside the real one still stops it with `not_exactly_one`, and a lone forked one now stops as `no_open_pr`.
+- C-0835 known notes: the time limit is checked between reads, so it can overrun by one pause and does not cut off a hanging call; the release pipeline skill starts a new wait, and so a new limit, each time it repeats the wait.
+- C-0836 known note: forks are removed after the list is cut to 20 (50 in the state step), so very many fork pull requests with the same branch name would hide the real one, and the step would stop.
diff --git a/src/superclaude/skills/sc-release-protocol/SKILL.md b/src/superclaude/skills/sc-release-protocol/SKILL.md
index 468502312f..916be11608 100644
--- a/src/superclaude/skills/sc-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-protocol/SKILL.md
@@ -34,7 +34,7 @@ A rerun always starts at wave 1; the word of `state` says what is left. Every `r
 
 ## Waits
 
-A wait is `release.sh wait X.Y.Z --pr <n>` started in the background (Bash `run_in_background`); the session carries on when it ends. It reads the pull request with `branch-landed.sh` and ends with one `CHECK wait` line: merged, or open and approved (it merges nothing itself). The session never merges by hand either: the rerun of `merge` or `back` makes the pinned merge. A closed or missing pull request, or a branch-landed reason that cannot change, stops the stage; say which pull request. Closing the session leaves nothing half written: the next run starts at `state`.
+A wait is `release.sh wait X.Y.Z --pr <n>` started in the background (Bash `run_in_background`); the session carries on when it ends. It reads the pull request with `branch-landed.sh` and ends with one `CHECK wait` line: merged, or open and approved (it merges nothing itself). The session never merges by hand either: the rerun of `merge` or `back` makes the pinned merge. A closed or missing pull request, or a branch-landed reason that cannot change, stops the stage, and so do 30 unreadable reads in a row, a pause or time limit setting that is not valid, and `RELEASE_WAIT_MAX_SECONDS` (default 86400); say which pull request. Closing the session leaves nothing half written: the next run starts at `state`.
 
 ## Stop codes
 
@@ -46,7 +46,7 @@ A wait is `release.sh wait X.Y.Z --pr <n>` started in the background (Bash `run_
 | `PREP` | the tag exists, no release tag is listed, `[Unreleased]` holds entries, the retire list lacks the newest tag, or the notes file is missing, holds a template token or has no title line (`notes_title`) | the release data is not ready: the prep stage (`/sc:release-prep`) must finish first; the tag list and retire data live in the installed-data module `install_retired_data` |
 | `REVIEW` | `reviewDecision` is not `APPROVED` | the pull request waits: start the wait of wave 3 or 5 |
 | `CHECKS` | CI script missing, failed, pending, empty or for another head | `why=` token; the session reruns when green |
-| `PR_SELECT` | not exactly one open, non-draft pull request whose head is the record commit, or no matching merged one | name the pull requests found |
+| `PR_SELECT` | not exactly one open, non-draft pull request whose head is the record commit (in the merge-back: the release branch tip), or no matching merged one | name the pull requests found |
 | `MERGE_SHAPE` | the merge is not a two-parent merge of the tested head, or a tag peels elsewhere or is not annotated | repair by a revert pull request; never tag |
 
 ## Return contract
@@ -97,7 +97,7 @@ A `fail` line of `release.sh` (`CHECK <name> fail why=<token>`) is not a stop co
 | `tag_appeared` | a tag appeared while this run read; the session reruns, `state` then reads `TAGGED` |
 | `tag_message_unreadable` | the tag message cannot be read or holds no parent issue number or title; give the tag name and stop |
 | `wrong_state` | a subcommand was run in a state it does not serve; the session runs `state` and follows its word |
-| `pr_closed`, `wait_unreadable` | the wait ended without a merge: the pull request is closed or missing, or `branch-landed.sh` cannot answer (the `reason=` says why); name the pull request and stop |
+| `pr_closed`, `wait_unreadable`, `wait_timeout` | the wait ended without a merge: the pull request is closed or missing; or it cannot be read (the `reason=` says why: a lasting `branch-landed.sh` reason, `bad_setting`, or `no_answer` after 30 unreadable reads in a row); or `RELEASE_WAIT_MAX_SECONDS` (default 86400) passed. Name the pull request and stop |
 | `release_failed`, `notes_unreadable` | the release page was not made, or the release notes of the tag's commit could not be read; the tag is pushed; report it; `partial`, the session reruns |
 | `post_failed`, `evidence_not_read_back` | the evidence comment was not posted, or its marker is not on the parent issue after the post; nothing was closed; report it; `partial`, the session reruns |
 | `close_failed` | an issue was not closed (`issue=` says which); report it; `partial`, the session reruns |
diff --git a/src/superclaude/skills/sc-release-protocol/scripts/release.sh b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
index 4820837606..2855a9d4c2 100755
--- a/src/superclaude/skills/sc-release-protocol/scripts/release.sh
+++ b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
@@ -7,8 +7,11 @@
 #           and exits 0. The script writes no file in the checkout. A bad subcommand, version or
 #           flag prints the usage line only and exits 2.
 # Wait    : `wait <X.Y.Z> --pr <n>` reads the pull request with branch-landed.sh until it is merged
-#           or approved, and merges nothing. RELEASE_WAIT_SECONDS (default 60) is the one knob: the
-#           pause between reads, so a test can run the loop at once.
+#           or approved, and merges nothing. RELEASE_WAIT_SECONDS (default 60) is the pause between
+#           reads, so a test can run the loop at once. The wait ends why=wait_timeout after
+#           RELEASE_WAIT_MAX_SECONDS (default 86400), and why=wait_unreadable after 30 unreadable
+#           reads in a row.
+# Site    : this script works only in a checkout of the IronbellyOrg/IronClaude repository.
 # Roles   : the three branch roles (development, staging, release) are read from
 #           .github/branch-roles.conf; no branch name is typed here. The remote is the typed
 #           word origin, and it must be the fork (stop ORIGIN, the first check of every run).
@@ -115,6 +118,7 @@ stop() { # stop <name> [key=value ...]: prints the code of the name and exits 1
     printf 'CHECK %s stop code=%s' "$name" "$(code_of "$name")"
     [ $# -eq 0 ] || printf ' %s' "$@"
     printf '\n'
+    [ "$name" != origin ] || printf 'release.sh works only in a checkout of the %s repository\n' "$REPO" >&2
     exit 1
 }
 
@@ -298,7 +302,8 @@ cmd_state() {
     fi
     # shortcut: the newest 50 open pull requests of the pair are read; the first decides PR_OPEN.
     prs=$(gh pr list --repo "$REPO" --state open --base "$REL" --head "$STG" --limit 50 \
-        --json number,headRefOid 2>/dev/null) || fail state why=gh_failed
+        --json number,headRefOid,isCrossRepository 2>/dev/null) || fail state why=gh_failed
+    prs=$(own_repo_only <<<"$prs")
     n=$(jq -r 'if type == "array" then length else -1 end' <<<"$prs" 2>/dev/null) || fail state why=gh_unreadable
     [ "$n" -ge 0 ] || fail state why=gh_unreadable
     if [ "$n" -ge 1 ]; then
@@ -601,8 +606,9 @@ cmd_open() {
     fi
     # shortcut: the newest 20 open pull requests of one head and base are read; a pair holds one,
     # so 20 is far beyond need; upgrade if that ever changes.
-    list=$(gh pr list --repo "$REPO" --state open --base "$base" --head "$head" --json number --limit 20 2>/dev/null) ||
+    list=$(gh pr list --repo "$REPO" --state open --base "$base" --head "$head" --json number,isCrossRepository --limit 20 2>/dev/null) ||
         fail open why=gh_failed
+    list=$(own_repo_only <<<"$list")
     n=$(jq -r 'if type == "array" then length else -1 end' <<<"$list" 2>/dev/null) || fail open why=gh_unreadable
     [ "$n" -ge 0 ] || fail open why=gh_unreadable
     if [ "$n" -ge 1 ]; then
@@ -667,13 +673,27 @@ skill_script() {
 # poll_script: the pr-submit CI poller.
 poll_script() { skill_script sc-pr-submit-protocol poll-ci-checks.sh; }
 
+# own_repo_only: a pull request list on standard input without the pull requests of other
+# repositories; anything that is not a list passes through, so the caller's own check refuses it.
+own_repo_only() {
+    local raw
+    raw=$(cat)
+    jq -c 'if type == "array" then map(select(.isCrossRepository == false)) else . end' <<<"$raw" 2>/dev/null ||
+        printf '%s\n' "$raw"
+}
+
 # wait <version> --pr <n>: reads the pull request with branch-landed.sh until it is merged, or is
 # open and approved (the caller then reruns `merge` or `back`, which make the pinned merge; this
 # merges nothing and writes nothing). It prints one CHECK line when it ends. A closed or missing
 # pull request, or a lasting branch-landed.sh reason, ends it with a fail line; any other reason is
-# read again. RELEASE_WAIT_SECONDS (default 60) is the pause between reads.
+# read again, 30 in a row at most. RELEASE_WAIT_SECONDS (default 60, any form sleep takes) is the
+# pause between reads; RELEASE_WAIT_MAX_SECONDS (default 86400) bounds the whole wait.
 cmd_wait() {
-    local script out review reason
+    local script out view review reason bad=0 began=$SECONDS
+    local max=${RELEASE_WAIT_MAX_SECONDS:-86400} pause=${RELEASE_WAIT_SECONDS:-60}
+    [[ "$max" =~ ^[0-9]+$ && "$pause" =~ ^([0-9]+([.][0-9]*)?|[.][0-9]+)[smhd]?$ ]] ||
+        fail wait why=wait_unreadable "pr=$PR_ARG" reason=bad_setting
+    max=$((10#$max)) # a leading zero is not octal
     script=$(skill_script sc-closeout-protocol branch-landed.sh) ||
         fail wait why=wait_unreadable "pr=$PR_ARG" reason=missing_script
     while :; do
@@ -684,11 +704,15 @@ cmd_wait() {
                 return 0
                 ;;
             OPEN*)
-                review=$(gh pr view "$PR_ARG" --repo "$REPO" --json reviewDecision 2>/dev/null |
-                    jq -r '.reviewDecision // ""' 2>/dev/null)
-                if [ "$review" = APPROVED ]; then
-                    pass wait "pr=$PR_ARG" ended=approved
-                    return 0
+                if view=$(gh pr view "$PR_ARG" --repo "$REPO" --json reviewDecision 2>/dev/null) &&
+                    review=$(jq -r '.reviewDecision // ""' <<<"$view" 2>/dev/null) && [ -n "$view" ]; then
+                    bad=0
+                    if [ "$review" = APPROVED ]; then
+                        pass wait "pr=$PR_ARG" ended=approved
+                        return 0
+                    fi
+                else
+                    bad=$((bad + 1))
                 fi
                 ;;
             CLOSED* | NONE*) fail wait why=pr_closed "pr=$PR_ARG" ;;
@@ -699,9 +723,13 @@ cmd_wait() {
                         fail wait why=wait_unreadable "pr=$PR_ARG" "reason=$reason"
                         ;;
                 esac
+                bad=$((bad + 1))
                 ;;
+            *) bad=$((bad + 1)) ;;
         esac
-        sleep "${RELEASE_WAIT_SECONDS:-60}"
+        [ "$bad" -lt 30 ] || fail wait why=wait_unreadable "pr=$PR_ARG" reason=no_answer
+        ((SECONDS - began < max)) || fail wait why=wait_timeout "pr=$PR_ARG"
+        sleep "$pause"
     done
 }
 
@@ -941,7 +969,8 @@ cmd_back() {
     esac
     # shortcut: the newest 20 open pull requests of one head and base are read; a pair holds one.
     list=$(gh pr list --repo "$REPO" --state open --base "$DEV" --head "$REL" --limit 20 \
-        --json number,headRefOid,isDraft,reviewDecision 2>/dev/null) || fail back why=gh_failed
+        --json number,headRefOid,isDraft,isCrossRepository,reviewDecision 2>/dev/null) || fail back why=gh_failed
+    list=$(own_repo_only <<<"$list")
     n=$(jq -r 'if type == "array" then length else -1 end' <<<"$list" 2>/dev/null) || fail back why=gh_unreadable
     [ "$n" -ge 0 ] || fail back why=gh_unreadable
     [ "$n" -eq 1 ] || stop select why=not_exactly_one "open_prs=$n"
@@ -950,6 +979,8 @@ cmd_back() {
     draft=$(jq -r '.[0].isDraft' <<<"$list")
     review=$(jq -r '.[0].reviewDecision // ""' <<<"$list")
     [ "$draft" = false ] || stop select why=draft "pr=$pr"
+    [ "$head" = "$(git rev-parse --verify -q "origin/$REL^{commit}")" ] ||
+        stop select why=head_not_release_tip "pr=$pr" "head=${head:0:8}"
     if [ "$review" != APPROVED ]; then
         stop review why="${review:-none}" "pr=$pr" "head=${head:0:8}" \
             "msg=the pull request waits for an approval or for a merge in GitHub"
diff --git a/tests/skills/test_decide_pipeline_suite.py b/tests/skills/test_decide_pipeline_suite.py
index 30fe3026b4..208ea65979 100644
--- a/tests/skills/test_decide_pipeline_suite.py
+++ b/tests/skills/test_decide_pipeline_suite.py
@@ -670,7 +670,7 @@ LISTED_USES = (
     ),
     (
         "skills/sc-release-protocol/scripts/release.sh",
-        '--head "$head" --json number --limit 20',
+        '--head "$head" --json number,isCrossRepository --limit 20',
         "pull requests listed",
     ),
     (
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index a4d5dd9dca..fa17efbc0c 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -477,9 +477,11 @@ class Scratch:
     def set_prs(
         self, open_prs: list[dict] | None = None, merged_prs: list[dict] | None = None
     ) -> None:
-        """What ``gh pr list`` prints: open pull requests and merged pull requests."""
+        """What ``gh pr list`` prints: open pull requests and merged pull requests.
+        An open row is from this repository unless it says otherwise."""
+        open_prs = [{"isCrossRepository": False, **row} for row in open_prs or []]
         self.state["answers"] = [
-            {"match": "--state open", "out": json.dumps(open_prs or [])},
+            {"match": "--state open", "out": json.dumps(open_prs)},
             {"match": "--state merged", "out": json.dumps(merged_prs or [])},
         ]
         self.save_state()
@@ -1983,12 +1985,21 @@ def test_open_with_an_open_pull_request_reports_it_and_removes_its_checkout(
 def test_open_back_with_an_open_pull_request_reports_it(scratch: Scratch) -> None:
     tagged_state(scratch)
     scratch.state["answers"] = [
-        {"match": "--state open", "out": json.dumps([{"number": 9}])},
+        {
+            "match": "--state open",
+            "out": json.dumps([{"number": 9, "isCrossRepository": False}]),
+        },
         {"match": "--state merged", "out": scratch.state["answers"][1]["out"]},
     ]
     scratch.save_state()
     res = run_open(scratch, "back")
     assert res.code == 0 and res.lines[-1] == "CHECK open pass pr=9"
+    scratch.state["answers"][0]["out"] = json.dumps(
+        [{"number": 9, "isCrossRepository": True}]
+    )
+    scratch.save_state()
+    res = run_open(scratch, "back")
+    assert res.lines[-1] != "CHECK open pass pr=9", res.stdout
 
 
 @pytest.mark.parametrize(
@@ -2367,6 +2378,36 @@ def test_merge_pr_select_stops(scratch: Scratch, case: str) -> None:
     assert merge_calls(scratch) == []
 
 
+def test_merge_refuses_a_pull_request_of_another_repository_by_name(
+    scratch: Scratch,
+) -> None:
+    # `state` does not count forks, so this refusal is reached only when the list the
+    # merge step reads differs from the one `state` read.
+    c = merge_ready(scratch)
+    scratch.state["answers"].insert(
+        0,
+        {
+            "match": "isDraft,isCrossRepository",
+            "out": json.dumps([pr_row(c, isCrossRepository=True)]),
+        },
+    )
+    scratch.save_state()
+    res = run_merge(scratch, c)
+    assert res.lines[-1] == "CHECK select stop code=PR_SELECT why=other_repository pr=5"
+    assert merge_calls(scratch) == []
+
+
+def test_merge_with_only_a_forked_pull_request_finds_none_open(
+    scratch: Scratch,
+) -> None:
+    c = merge_ready(scratch)
+    scratch.state["answers"][0]["out"] = json.dumps([pr_row(c, isCrossRepository=True)])
+    scratch.save_state()
+    res = run_merge(scratch, c)
+    assert "why=no_open_pr" in res.lines[-1], res.stdout
+    assert merge_calls(scratch) == []
+
+
 def test_merge_record_stops_with_no_merge_call(scratch: Scratch) -> None:
     c = merge_ready(scratch)
     res = run_merge(scratch, c, record="RECORD refuse why=not_go")
@@ -3061,7 +3102,7 @@ def test_state_the_open_list_of_open_is_read_through_a_window_of_twenty(
     windows = [
         call[call.index("--limit") + 1]
         for call in scratch.gh_calls()
-        if "number" in call and "--limit" in call and "--head" in call
+        if "number,isCrossRepository" in call and "--limit" in call and "--head" in call
     ]
     assert windows == ["20"]
 
@@ -3208,6 +3249,57 @@ def test_wait_ends_on_a_merge_an_approval_or_a_closed_pull_request(
     assert not any(call[:2] == ["pr", "merge"] for call in scratch.gh_calls())
 
 
+def run_wait_with(
+    scratch: Scratch, reads: list[str], view: dict, **env: str
+) -> Result:
+    stub = scratch.home / ".claude/skills/sc-closeout-protocol/scripts/branch-landed.sh"
+    scratch._exec(stub, LANDED_STUB)
+    landed = scratch.root / "landed.txt"
+    landed.write_text("\n".join(reads) + "\n", encoding="utf-8")
+    scratch.state["answers"] = [{"match": "pr view", **view}]
+    scratch.save_state()
+    full = scratch.env(
+        FAKE_LANDED=str(landed), **{"RELEASE_WAIT_SECONDS": "0", **env}
+    )
+    return scratch.release("wait", VERSION, "--pr", "5", env=full)
+
+
+NOT_APPROVED = {"out": json.dumps({"reviewDecision": None})}
+
+
+@pytest.mark.parametrize(
+    "reads,view,env,want",
+    [
+        (["something else"], NOT_APPROVED, {}, "why=wait_unreadable pr=5 reason=no_answer"),
+        (["UNKNOWN reason=gh_failed"], NOT_APPROVED, {}, "why=wait_unreadable pr=5 reason=no_answer"),
+        (["OPEN pr=5 url=u"], {"out": "", "code": 1}, {}, "why=wait_unreadable pr=5 reason=no_answer"),
+        (["OPEN pr=5 url=u"], NOT_APPROVED, {"RELEASE_WAIT_MAX_SECONDS": "0"}, "why=wait_timeout pr=5"),
+        (["OPEN pr=5 url=u"], NOT_APPROVED, {"RELEASE_WAIT_MAX_SECONDS": "1h"}, "why=wait_unreadable pr=5 reason=bad_setting"),
+        (["OPEN pr=5 url=u"], NOT_APPROVED, {"RELEASE_WAIT_SECONDS": "soon"}, "why=wait_unreadable pr=5 reason=bad_setting"),
+    ],
+)  # fmt: skip
+def test_wait_ends_when_it_cannot_go_on(
+    scratch: Scratch, reads: list[str], view: dict, env: dict, want: str
+) -> None:
+    res = run_wait_with(scratch, reads, view, **env)
+    assert res.code == 1 and res.lines[-1] == f"CHECK wait fail {want}", res.stdout
+
+
+def test_wait_counts_only_unreadable_answers_in_a_row_and_takes_a_unit_pause(
+    scratch: Scratch,
+) -> None:
+    bad = ["something else"] * 29
+    reads = [*bad, "OPEN pr=5 url=u", *bad, "MERGED pr=5 by=x"]
+    res = run_wait_with(
+        scratch,
+        reads,
+        NOT_APPROVED,
+        RELEASE_WAIT_SECONDS="0m",
+        RELEASE_WAIT_MAX_SECONDS="090",  # ninety, not a bad octal number
+    )
+    assert res.lines[-1] == "CHECK wait pass pr=5 ended=merged", res.stdout
+
+
 # -- publish -------------------------------------------------------------------------
 
 
@@ -3273,35 +3365,63 @@ def test_tag_publish_rerun_after_a_refused_create_finishes_and_never_creates_twi
 
 # -- back ----------------------------------------------------------------------------
 
-BACK_HEAD = "b" * 40
-
-
-def back_ready(scratch: Scratch, decision: str = "APPROVED") -> None:
-    """A tagged release whose merge-back pull request (9, head b...) is open."""
+def back_ready(scratch: Scratch, decision: str = "APPROVED", **kw: object) -> str:
+    """A tagged release whose merge-back pull request (9) is open; returns its head,
+    the tip of the release branch."""
     c, m = tag_ready(scratch)
-    assert run_tag(scratch, c).code == 0
+    tagged = run_tag(scratch, c)
+    assert tagged.code == 0, tagged.stdout
     row = {
         "number": 9,
-        "headRefOid": BACK_HEAD,
+        "headRefOid": m,
         "isDraft": False,
+        "isCrossRepository": False,
         "reviewDecision": decision,
     }
+    row.update(kw)
     scratch.set_prs(open_prs=[row], merged_prs=[scratch.merged_pr(5, c, m)])
     scratch.state["answers"].append({"match": "pr merge", "out": ""})
     scratch.save_state()
+    return str(row["headRefOid"])
 
 
 def run_back(scratch: Scratch) -> Result:
-    env = scratch.env(FAKE_POLL_OUT=poll_line(BACK_HEAD))
+    rows = json.loads(scratch.state["answers"][0]["out"]) if scratch.state["answers"] else []
+    head = rows[0]["headRefOid"] if rows else "b" * 40
+    env = scratch.env(FAKE_POLL_OUT=poll_line(head))
     return scratch.release("back", VERSION, env=env)
 
 
+@pytest.mark.parametrize(
+    "row,why",
+    [
+        ({"isCrossRepository": True}, "why=not_exactly_one open_prs=0"),
+        ({"headRefOid": "b" * 40}, "why=head_not_release_tip pr=9"),
+    ],
+    ids=["fork", "other_head"],
+)
+def test_tag_back_refuses_a_fork_and_a_head_that_is_not_the_release_tip(
+    scratch: Scratch, row: dict, why: str
+) -> None:
+    back_ready(scratch, **row)
+    res = run_back(scratch)
+    assert res.code == 1 and why in res.lines[-1], res.stdout
+    assert not any(c[:2] == ["pr", "merge"] for c in scratch.gh_calls())
+
+
+def test_a_refused_origin_says_where_the_script_works(scratch: Scratch) -> None:
+    env = scratch.env(FAKE_ORIGIN_URL="https://github.com/someone/else.git")
+    res = scratch.release("state", VERSION, env=env)
+    assert res.lines[-1].startswith("CHECK origin stop code=ORIGIN"), res.stdout
+    assert "works only in a checkout" in res.stderr
+
+
 def test_tag_back_merges_an_approved_clean_merge_back_once_pinned_to_its_head(
     scratch: Scratch,
 ) -> None:
-    back_ready(scratch)
+    head = back_ready(scratch)
     res = run_back(scratch)
-    assert res.lines[-1] == f"CHECK back pass pr=9 head={BACK_HEAD[:8]}", res.stdout
+    assert res.lines[-1] == f"CHECK back pass pr=9 head={head[:8]}", res.stdout
     merges = [c for c in scratch.gh_calls() if c[:2] == ["pr", "merge"]]
     assert merges == [
         [
@@ -3312,7 +3432,7 @@ def test_tag_back_merges_an_approved_clean_merge_back_once_pinned_to_its_head(
             FORK,
             "--merge",
             "--match-head-commit",
-            BACK_HEAD,
+            head,
         ]
     ]
 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index b5079e5ae5..6d9c922dd2 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -5237,7 +5237,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-release-protocol/scripts/release.sh",
         "gh pr",
-        'list=$(gh pr list --repo "$REPO" --state open --base "$base" --head "$head" --json number --limit 20 2>/dev/null) ||',
+        'list=$(gh pr list --repo "$REPO" --state open --base "$base" --head "$head" --json number,isCrossRepository --limit 20 2>/dev/null) ||',
     ): ("read-only", _RELEASE_READ_REASON),
     (
         "src/superclaude/skills/sc-release-protocol/scripts/release.sh",
@@ -5277,7 +5277,7 @@ WRITE_VERB_CLASSIFICATION = {
     (
         "src/superclaude/skills/sc-release-protocol/scripts/release.sh",
         "gh pr",
-        'review=$(gh pr view "$PR_ARG" --repo "$REPO" --json reviewDecision 2>/dev/null |',
+        'if view=$(gh pr view "$PR_ARG" --repo "$REPO" --json reviewDecision 2>/dev/null) &&',
     ): ("read-only", _RELEASE_READ_REASON),
     (
         "src/superclaude/skills/sc-release-protocol/scripts/release.sh",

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
