fa6c13a833519ac1eb068228d2988a574efc609a
Review one task for spec compliance.

Task brief: ## Task 2: Record the mode with open and select the rows in rows

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`:
- `cmd_open` allows `tests`. `create_parent` writes the line `<!-- sc:release-testing tests=fast -->` directly above the candidate marker line only when `--tests fast` was given; a full parent's body stays exactly the filled template (no template change).
- On an open parent, `cmd_open` reads its mode with `tests_mode`; when `--tests` was given and differs, it prints `REFUSE mode_conflict P=<P> tests=<parent mode>` and exits 1 before any write, as it already does for a mismatched `--commit` (file-tests.sh:332-341). Without `--tests` the parent's mode is kept (a resume).
- `cmd_rows` calls `tests_mode "$CANDP"`, then `select_rows` after `read_subs` and before the dry run, so a fast parent files and sets only the safety rows. It then sets `total` again from the selected `ROWS_JSON` (F1: `file-tests.sh:501` sets it before the selection and the loops run `i < total`), so no loop reads past the selected rows.
- Update the header and `USAGE_LINES` for `open [--tests fast|full]`, the mode line, the fast selection and the `mode_conflict` refusal, in plain words.

In `tests/skills/test_release_testing_file_tests.py`, using the existing fixtures (`arm`, `existing`, `rows_parent`, `setup_rows`, `DEFAULT_CATALOGUE`, where `C1` is the only safety row), add two small tests:
- `open --tests fast` creates the parent with the mode line directly above the candidate marker, and `rows` on that parent, run with no mode flag (a resume), files exactly `C1` and nothing else.
- a mode mismatch refuses with `mode_conflict` and writes nothing: `open --tests full` on an open fast parent, and `rows` on a fast parent that already has a non-safety row issue. Kept on purpose: the guard is new behaviour that the issue's one combined test does not cover, and the comparison note before approval says so (F6).

Acceptance criteria:
- T2.AC1: A fast `open` writes the mode line; a full `open` sends the same body as today and prints the same `PARENT` line (the existing exact-body test passes unchanged).
- T2.AC2: `file-tests.sh rows` on a fast parent prints `FILED` or `EXISTS` lines only for the catalogue's safety rows, and its `ROWS` line counts only them; on a full parent its output is unchanged.
- T2.AC3: `file-tests.sh open --tests full` on an open fast parent, and `file-tests.sh rows` on a fast parent holding a non-safety row, each print `REFUSE mode_conflict` and write nothing (F3).
- T2.AC4: The two new tests fail when the mode line, the selection or the guard is removed.
- T2.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:314
Global constraints: ## Constraints

- Issue 1550 on IronbellyOrg/IronClaude, with its comments, is the requirement; `./source.md` quotes the parts the first review found the first plan missed. The coordinator note sets the route: this plan, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.
- Build small (Clay's order in the issue): reuse `catalogue_rows`, `expand_rows`, `find_candidates` and `read_subs` in `common.sh`; the safety rows come only from the catalogue's safety column; no second catalogue, no row id written in any script, no new script, no new test file, no option nobody asked for; one small test per script behaviour, in the existing test files; no test pins skill or command prose (existing prose tests the change breaks are updated, nothing more); no test per error code.
- Keep unchanged: the `PARENT <P> X=<X> state=new|open` line, the body a full `open` sends, the `BUILD` line, the full `rows` output of a full parent, `templates/parent-body.md`, `refs/record.md`, the safety waiver rule, the fix loop and its cap of 2 fix cycles (3 passes), and the rerun rule. A parent with no mode line is full. Cost for the owner to approve (F8): the mode line is an HTML comment a reader of the rendered issue cannot see, and the unchanged template still says one test issue per catalogue row and "Every row is PASS", so a person reading a fast parent cannot tell it is fast.
- Decision D1 for the owner (finding F4 of `./source.md`): this plan leaves the issue's allowed files for these files only, each to keep a stated fact true: `src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md` (the result block must say the mode), `CHANGELOG.md` (one `New:` entry), `src/superclaude/core/HOW-WE-WORK.md` with its byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `docs/testing/release/G01-routing-help.md`, `docs/testing/release/README.md`. Recommended answer: approve all. If the owner declines a file, the task that edits it drops that edit and the pull request names the file left stale.
- Decision D2 for the owner (finding F3): no pipeline script and no pipeline test file exist, so the pipeline's mode pick (patch means fast, `--tests` wins, a conflict stops) lives in `SKILL.md` prose and gets no test; the issue's "one small test per behaviour" is met for the two release-testing scripts only. Options: accept this (recommended: smallest, matches how sub-issue 10 built the pipeline); add a small pipeline script with its own test (a new script and test file, which the issue says to ask about first); a prose test (banned by the issue). There is no `uv run pytest` command for the pipeline to name.
- `/sc:implement` starts only after the coordinator answers D1 and D2; a declined D1 file or a different D2 answer changes only the tasks that name it.
- Plain English, no em or en dashes, in every changed text. Edit `src/superclaude/`, then `make sync-dev` and `make verify-sync`; never stage `.claude/` paths.
- `.dev/tasks/` is always staged (`git add .dev/tasks`), this package and its `artifacts/` included. Staging is not committing.
Start sha: fa6c13a833519ac1eb068228d2988a574efc609a
Diff against the start snapshot: Command: git diff fa6c13a833519ac1eb068228d2988a574efc609a -- src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh tests/skills/test_release_testing_file_tests.py docs/testing/release/a6-baseline.md (the touched files; no untracked product file). Reviewed tree: 1ba974feffc703de1c95393669b6ba5b88b57b9f.

diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index c44a8eba3..94c1bb0f9 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -27,13 +27,13 @@ src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:289
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:293
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:299
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:118
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:199
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:275
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:307
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:310
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:465
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:468
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:130
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:211
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:287
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:324
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:327
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:488
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:491
 src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh:41
 src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:215
 src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:216
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
index 3a001c69e..34b01bf4c 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
@@ -1,8 +1,8 @@
 #!/bin/bash
 # file-tests.sh: the parent issue and one issue per test of a release candidate.
 #
-# Usage   : file-tests.sh open [--commit <X>] --development <role value> --staging <role value>
-#                              --release <role value>
+# Usage   : file-tests.sh open [--commit <X>] [--tests fast|full] --development <role value>
+#                              --staging <role value> --release <role value>
 #           file-tests.sh rows --parent <P> --commit <X> --development <role value>
 #                              --staging <role value> --release <role value>
 # Roles  : the three role arguments have no default and no file path; a missing one is a
@@ -27,10 +27,17 @@
 #       gh issue create --repo <R> --type Task --label enhancement --title
 #           "[RELEASE TEST] candidate <sha7>" --body-file <templates/parent-body.md filled>
 #     the settings pass, the read-backs and PARENT <P> X=<X> state=new.
+#   The test mode: --tests fast puts the mode line '<!-- sc:release-testing tests=fast -->'
+#   directly above the candidate marker of a new parent; without it (or with --tests full) the
+#   body is the filled template as it is, and a parent with no mode line is full. rows and
+#   record.sh build read the mode back from the parent (tests_mode in common.sh). On an open
+#   parent the mode is kept: a --tests that differs from it prints
+#   REFUSE mode_conflict P=<P> tests=<the parent's mode>, exit 1, before anything is written.
 # Output  : open prints, one stdout line each, in this order:
 #   UNSET parent <item>: <reason>             a setting or read-back that failed (zero or more)
 #   PARENT <P> X=<X> state=new|open           always the last line once the parent is known
-#   REFUSE <token>: <what to do>              exit 1 (candidate_open prints the form above)
+#   REFUSE <token>: <what to do>              exit 1 (candidate_open and mode_conflict print the
+#                                             forms above)
 #   usage text on stderr only                 exit 2
 #   Exit 0 only with no UNSET line. UNSET items: type, label (also the watcher's trigger label
 #   being present), body (the candidate marker, the closing marker, a heading), the helper's
@@ -60,6 +67,10 @@
 #   catalogue is malformed (bad_catalogue) or expands to more than 100 rows (too_many_rows),
 #   when the parent is not an open candidate parent of the login (no_parent), and when the
 #   issue type Test, the label enhancement or the helper is missing.
+#   Fast parent (the mode line of open): only the catalogue rows whose safety is yes are filed,
+#   set and counted (select_rows in common.sh), so a rerun or a resume files the same rows. A
+#   sub-issue of the login that already holds the row marker of a row whose safety is not yes
+#   refuses mode_conflict before anything is created; a full parent files every row.
 #   Expansion: a group row Gnn becomes Gnn (the Tier A and B entries of its step file, run by an
 #   agent) and, when the step file at X has a '#### ' entry under '### Tier C', GnnC (the Tier C
 #   entries, run in a live session, Complexity Complex). Every other row is taken as it is, with
@@ -99,7 +110,8 @@
 #
 # Helpers shared with the other scripts (usage_error, refuse, origin_repo, need_set, parse_flags,
 # clip, make_work, catalogue_rows, find_candidates, read_subs, found_number, expand_rows and what
-# expand_rows calls) are in common.sh next to this file and are sourced from there.
+# expand_rows calls, tests_mode, select_rows) are in common.sh next to this file and are sourced
+# from there.
 
 set -u -o pipefail
 
@@ -107,7 +119,7 @@ SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
 # shellcheck source=common.sh
 . "$SELF_DIR/common.sh"
 USAGE_LINES=(
-    'usage: file-tests.sh open [--commit <X>] --development <role value> --staging <role value> --release <role value>'
+    'usage: file-tests.sh open [--commit <X>] [--tests fast|full] --development <role value> --staging <role value> --release <role value>'
     '       file-tests.sh rows --parent <P> --commit <X> --development <role value> --staging <role value> --release <role value>'
 )
 
@@ -292,7 +304,7 @@ issue_from_url() {
 
 # create_parent: fills the template and creates the issue; P = its number.
 create_parent() {
-    local body url
+    local body url marker
     read_template
     shopt -u patsub_replacement 2>/dev/null
     body=${TEMPLATE//'{{COMMIT}}'/"$X"}
@@ -300,6 +312,11 @@ create_parent() {
     case "$body" in
         *'{{'*) refuse gh_failed "the parent body template has a slot this script does not fill" ;;
     esac
+    # A fast parent carries the mode line directly above its candidate marker.
+    if [ "$TESTS_ARG" = fast ]; then
+        marker="<!-- sc:release-testing candidate X=$X -->"
+        body=${body//"$marker"/"$MODE_LINE"$'\n'"$marker"}
+    fi
     printf '%s' "$body" >"$WORK/parent-body.md"
     url=$(gh issue create --repo "$R" --type "$PARENT_TYPE" --label "$PARENT_LABEL" \
         --title "[RELEASE TEST] candidate ${X:0:7}" --body-file "$WORK/parent-body.md" \
@@ -313,7 +330,7 @@ create_parent() {
 
 cmd_open() {
     local n XP lc out rc line
-    parse_flags "commit development staging release" "$@"
+    parse_flags "commit development staging release tests" "$@"
     need_set development staging release
     origin_repo
     make_work
@@ -339,6 +356,12 @@ cmd_open() {
                     ;;
             esac
         fi
+        # The mode of an open parent is kept; a --tests that differs from it is refused.
+        tests_mode "$(jq -c '.[0]' <<<"$CAND")"
+        if [ -n "$TESTS_ARG" ] && [ "$TESTS_ARG" != "$TESTS_MODE" ]; then
+            printf 'REFUSE mode_conflict P=%s tests=%s\n' "$P" "$TESTS_MODE"
+            exit 1
+        fi
         find_prepare_script
         settings_pass "$P" high complex
         readback_parent "$P" "$XP"
@@ -494,6 +517,7 @@ cmd_rows() {
             ;;
     esac
     X=$XP
+    tests_mode "$CANDP"
 
     # Everything that can refuse is done before the first create.
     read_row_template
@@ -506,6 +530,9 @@ cmd_rows() {
     find_prepare_script
     find_promotion_pr
     read_subs
+    # A fast parent files and sets only the safety rows; the loops below count the selection.
+    select_rows
+    total=$(jq 'length' <<<"$ROWS_JSON")
 
     # Dry run: every row body is filled and checked for a left slot before the first create.
     for ((i = 0; i < total; i++)); do
diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index 9ee7628f2..7736ca6ae 100644
--- a/tests/skills/test_release_testing_file_tests.py
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -1309,6 +1309,57 @@ def test_rows_a_partial_rerun_files_only_the_missing_rows(
     assert len(creates(repo)) == 3
 
 
+# -- the fast path: only the safety rows -----------------------------------------------
+
+FAST_LINE = "<!-- sc:release-testing tests=fast -->"
+
+
+def test_a_fast_open_writes_the_mode_line_and_rows_files_only_the_safety_rows(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    arm(repo)
+    assert run_open(repo, "--tests", "fast").code == 0
+    (sent,) = repo.gh.bodies()
+    marker = f"<!-- sc:release-testing candidate X={repo.x} -->"
+    assert sent["body"] == created_body(repo, repo.x).replace(
+        marker, f"{FAST_LINE}\n{marker}"
+    )
+    # rows on that parent, run with no mode flag (a resume), files only C1 (safety yes)
+    x = make_world(repo, skill)
+    list_issues(repo, existing(repo, PARENT_N, x, body=sent["body"].replace(repo.x, x)))
+    nums = arm_rows(repo, ["C1"])
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.lines == [
+        f"FILED C1 #{nums['C1']}",
+        f"SET C1 #{nums['C1']} ok",
+        "ROWS filed=1 exists=0 orphan=0 unset=0",
+    ]
+
+
+def test_a_mode_mismatch_refuses_mode_conflict_and_writes_nothing(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    fast_body = created_body(repo, repo.x).replace(
+        "<!-- sc:release-testing candidate",
+        f"{FAST_LINE}\n<!-- sc:release-testing candidate",
+    )
+    list_issues(repo, existing(repo, 41, repo.x, body=fast_body))
+    res = run_open(repo, "--tests", "full")
+    assert res.code == 1
+    assert res.stdout == "REFUSE mode_conflict P=41 tests=fast\n"
+    # rows on a fast parent that already holds a non-safety row issue
+    x = make_world(repo, skill)
+    parent = rows_parent(x)
+    list_issues(repo, {**parent, "body": f"{FAST_LINE}\n{parent['body']}"})
+    arm_rows(repo, existing={"G02": 201})
+    res = run_rows(repo, skill, x)
+    assert res.code == 1
+    assert res.lines[-1].startswith("REFUSE mode_conflict: the fast parent #41 ")
+    assert "(G02)" in res.lines[-1]
+    assert creates(repo) == [] and prep.calls() == []
+
+
 def test_rows_ignores_a_lookalike_of_another_author_or_another_parent(
     repo: ScratchRepo, prep: FakePrepare, skill: Path
 ) -> None:

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:11:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1550
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1550
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (the bash scripts are not in the graph: graph:empty). Changed behaviour: cmd_open (allows --tests, reads the mode of an open parent with tests_mode and refuses mode_conflict), create_parent (writes the mode line for --tests fast) and cmd_rows (tests_mode on the parent, select_rows after read_subs, total set again). Dependents not in the diff: tests_mode and select_rows are defined in src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh (Task 1); the SKILL.md error-table row for `REFUSE mode_conflict` (src/superclaude/skills/sc-release-testing-protocol/SKILL.md:134, moved into Task 1 by a coordinator ruling) names the open refusal; SKILL.md Wave 1 step (a) calls file-tests.sh open and Task 4 adds --tests fast there; record.sh build reads the same mode line (Task 3). docs/testing/release/a6-baseline.md lists the unscoped gh lines of the scripts by line number (tests/skills/test_release_testing_baselines.py); a coordinator decision allows moving those line numbers only.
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
