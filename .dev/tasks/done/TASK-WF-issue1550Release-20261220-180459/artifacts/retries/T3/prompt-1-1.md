cb8c4a5355572acf46fe9c2283c81cb6f62016af
Review one task for spec compliance.

Task brief: ## Task 3: Give the verdict of record.sh build over the guarded selection

Depends on: Task 1

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`: in `compute_build`, after the candidate commit is read, call `tests_mode` on the parent (`.[0]` of `CAND`); in `build_rows`, call `select_rows` right after `expand_rows` (`read_subs` has run by then). The owner-extras path stays as it is: on a fast parent the guard has already refused any filed non-safety catalogue row, so only ids outside the catalogue (the existing owner extras) can still be appended, and `post` keeps the same selection because it runs the same `compute_build`. No new output line; the `BUILD` line is unchanged. Update the header's BUILD paragraph in plain words.

In `tests/skills/test_release_testing_record.py` add one small test with the existing `world`, `arm`, `parent_for`, `sub` and `rcomment` fixtures: a parent whose body holds the mode line, with only `C1` filed and passed on the head, builds `VERDICT PASS` (exit 0) with `ROW` lines for `C1` only; build runs a second time without any mode flag and gives the same verdict, so the excluded rows never become missing verdict requirements.

Acceptance criteria:
- T3.AC1: `record.sh build` and `record.sh post` on a fast parent count only the safety rows; a non-catalogue owner extra still counts (the existing extras tests pass); a filed non-safety catalogue row makes build refuse `mode_conflict` instead of being dropped.
- T3.AC2: On a parent without the mode line every existing build, post and check test passes unchanged.
- T3.AC3: The new test fails when `select_rows` is not called in `build_rows`.
- T3.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:827
Global constraints: ## Constraints

- Issue 1550 on IronbellyOrg/IronClaude, with its comments, is the requirement; `./source.md` quotes the parts the first review found the first plan missed. The coordinator note sets the route: this plan, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.
- Build small (Clay's order in the issue): reuse `catalogue_rows`, `expand_rows`, `find_candidates` and `read_subs` in `common.sh`; the safety rows come only from the catalogue's safety column; no second catalogue, no row id written in any script, no new script, no new test file, no option nobody asked for; one small test per script behaviour, in the existing test files; no test pins skill or command prose (existing prose tests the change breaks are updated, nothing more); no test per error code.
- Keep unchanged: the `PARENT <P> X=<X> state=new|open` line, the body a full `open` sends, the `BUILD` line, the full `rows` output of a full parent, `templates/parent-body.md`, `refs/record.md`, the safety waiver rule, the fix loop and its cap of 2 fix cycles (3 passes), and the rerun rule. A parent with no mode line is full. Cost for the owner to approve (F8): the mode line is an HTML comment a reader of the rendered issue cannot see, and the unchanged template still says one test issue per catalogue row and "Every row is PASS", so a person reading a fast parent cannot tell it is fast.
- Decision D1 for the owner (finding F4 of `./source.md`): this plan leaves the issue's allowed files for these files only, each to keep a stated fact true: `src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md` (the result block must say the mode), `CHANGELOG.md` (one `New:` entry), `src/superclaude/core/HOW-WE-WORK.md` with its byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `docs/testing/release/G01-routing-help.md`, `docs/testing/release/README.md`. Recommended answer: approve all. If the owner declines a file, the task that edits it drops that edit and the pull request names the file left stale.
- Decision D2 for the owner (finding F3): no pipeline script and no pipeline test file exist, so the pipeline's mode pick (patch means fast, `--tests` wins, a conflict stops) lives in `SKILL.md` prose and gets no test; the issue's "one small test per behaviour" is met for the two release-testing scripts only. Options: accept this (recommended: smallest, matches how sub-issue 10 built the pipeline); add a small pipeline script with its own test (a new script and test file, which the issue says to ask about first); a prose test (banned by the issue). There is no `uv run pytest` command for the pipeline to name.
- `/sc:implement` starts only after the coordinator answers D1 and D2; a declined D1 file or a different D2 answer changes only the tasks that name it.
- Plain English, no em or en dashes, in every changed text. Edit `src/superclaude/`, then `make sync-dev` and `make verify-sync`; never stage `.claude/` paths.
- `.dev/tasks/` is always staged (`git add .dev/tasks`), this package and its `artifacts/` included. Staging is not committing.
Start sha: cb8c4a5355572acf46fe9c2283c81cb6f62016af
Diff against the start snapshot: Command: git diff cb8c4a5355572acf46fe9c2283c81cb6f62016af -- src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh tests/skills/test_release_testing_record.py docs/testing/release/a6-baseline.md (the touched files; no untracked product file). Reviewed tree: 461fee25d4bc00edf3a911333b4123256a00c8c4.

diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index 94c1bb0f9..d6f1ade94 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -41,5 +41,5 @@ src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:231
 src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:232
 src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:373
 src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:376
-src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:436
+src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:442
 ```
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
index 40bd09fdd..6cf3d0340 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
@@ -46,6 +46,11 @@
 #   --parent <P> (optional) must be that parent; --commit <X> (optional) must be the start of
 #   the candidate commit X of its marker (the commit the step files are read at).
 #   The rows are the expansion of 'file-tests.sh rows' (the same function), plus owner extras.
+#   On a fast parent (the mode line '<!-- sc:release-testing tests=fast -->' that file-tests.sh
+#   open writes) the catalogue rows are only those whose safety is yes, read the same way as
+#   rows reads them (tests_mode and select_rows), so a row the fast run never filed is not
+#   MISSING; a sub-issue that holds a non-safety catalogue row refuses mode_conflict. post runs
+#   the same computation, so it counts the same rows.
 #   Which result counts for a row (CURRENT or RERUN), the waiver rule, the verdict and the
 #   condition for ESCALATE instead of FAIL are in refs/record.md; the code is compute_build.
 # Output  : build prints, one stdout line each, in this order:
@@ -126,8 +131,9 @@
 # Reuse   : common.sh (next to this script) is sourced: this script takes from it usage_error,
 #           refuse, origin_repo, need_set, parse_flags, clip, make_work, catalogue_rows,
 #           find_candidates (the open candidate parent of the running login, author-filtered),
-#           read_subs and found_number (the row marker lookup) and expand_rows (the row
-#           expansion that 'rows' files, with the helpers it calls). It sources no other
+#           read_subs and found_number (the row marker lookup), expand_rows (the row
+#           expansion that 'rows' files, with the helpers it calls) and tests_mode and
+#           select_rows (the fast selection that 'rows' files too). It sources no other
 #           script. Its own usage lines are the USAGE_LINES array below.
 
 set -u -o pipefail
@@ -655,6 +661,7 @@ read_waivers() {
 # the number of the issue found by the row marker (null: never filed), then the owner extras.
 build_rows() {
     expand_rows
+    select_rows
     # SUBS grows with the catalogue (about 150 KB for 47 rows), more than one command-line
     # argument can carry (131072 bytes on Linux), so jq reads it from a file.
     printf '%s' "$SUBS" >"$WORK/subs.json"
@@ -805,6 +812,8 @@ compute_build() {
             *) refuse candidate_open "the open candidate parent #$P is for ${X:0:7}, not ${COMMIT:0:7}; nothing was posted." ;;
         esac
     fi
+    # The test mode of the parent: a fast parent counts only the safety rows (build_rows).
+    tests_mode "$(jq -c '.[0]' <<<"$CAND")"
     read_live_head
     fetch_origin
     read_version
diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index 44ff57eb6..f28ebcd3d 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -1878,6 +1878,21 @@ def test_an_owner_extra_is_counted_on_top_of_the_catalogue_rows(
     assert statuses(res)["Z2"] == "MISSING"
 
 
+def test_a_fast_parent_builds_its_verdict_over_the_safety_rows_only(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, {"C1": [rcomment("C1", head)]}, rows=["C1"])
+    fast = parent_for(world.x)
+    fast["body"] = "<!-- sc:release-testing tests=fast -->\n" + fast["body"]
+    repo.gh.on(r"^issue list ", stdout=[fast])
+    for _ in range(2):  # a second build, with no mode flag, counts the same rows
+        res = run_build(repo, world)
+        assert res.code == 0, res.stdout
+        assert list(row_lines(res)) == ["C1"]
+        assert "VERDICT PASS" in res.lines
+
+
 def test_a_marker_of_another_parent_is_not_a_row_of_this_one(
     repo: ScratchRepo, world: World
 ) -> None:

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:11:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1550
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1550
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (the bash scripts are not in the graph: graph:empty). Changed behaviour: compute_build (calls tests_mode on the parent .[0] of CAND after the commit check) and build_rows (calls select_rows right after expand_rows; read_subs runs before build_rows in compute_build). Dependents not in the diff: cmd_build and cmd_post both call compute_build (record.sh); tests_mode and select_rows are defined in src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh (Task 1); file-tests.sh open writes the mode line and file-tests.sh rows makes the same selection (Task 2); the SKILL.md error-table row for `REFUSE mode_conflict` (src/superclaude/skills/sc-release-testing-protocol/SKILL.md:134, moved into Task 1 by a coordinator ruling) says record.sh post --decision NO-GO is refused the same way. docs/testing/release/a6-baseline.md lists the unscoped gh lines of the scripts by line number (tests/skills/test_release_testing_baselines.py); a coordinator decision allows moving those line numbers only.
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
