7bf689b21db6ccf2ee653e093fe3e98972bcd84b
Review one task for spec compliance.

Task brief: ## Task 1: Add the mode flag, the mode reader and the guarded selection to common.sh

Edit `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh` and leave `expand_rows` unchanged:
- `parse_flags`: add the flag `--tests` (value `fast` or `full`, any other value a usage error) stored in a new state variable `TESTS_ARG`; add `TESTS_MODE=full` to the State block.
- New helper `tests_mode <parent issue JSON>`: sets `TESTS_MODE=fast` when a line of the parent body (a trailing carriage return ignored) is exactly `<!-- sc:release-testing tests=fast -->`, else `full`.
- New helper `select_rows`, called after `expand_rows` and `read_subs`: in full mode it does nothing. In fast mode it (a) refuses `mode_conflict` when a sub-issue of the running login under the parent (`SUBS`) carries a row marker for an expanded row whose safety is not yes, because a fast parent never files one, so the mode line was edited after filing or an older copy filed it (finding F6, and F1's older-install case); (b) keeps in `ROWS_JSON` only the rows whose safety is yes, which removes each `Gnn` with its `GnnC` row; (c) refuses `bad_catalogue` when no row is left ("the catalogue has no safety rows"), so no verdict is ever computed over zero rows. It reads `SUBS` from a file in `$WORK`, as `build_rows` does, because the list can exceed one argument.
- Name the two helpers and the new token in the header's reuse and token lists.

Acceptance criteria:
- T1.AC1: `parse_flags` accepts `--tests fast` and `--tests full` only for a subcommand that lists `tests`, and any other value exits 2 with a usage error.
- T1.AC2: In full mode `select_rows` leaves `ROWS_JSON` byte for byte as `expand_rows` made it, so every existing test of `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_record.py` passes unchanged.
- T1.AC3: The selection reads only the safety column (no row id in the code) and the guard refuses before any write.
- T1.AC4: Dependents keep working: every script that sources `common.sh` (`file-tests.sh`, `record.sh`, `promote.sh`, `run-test.sh`, `preflight.sh`, `build-template.sh`) and `tests/skills/test_release_testing_protocol.py` pass.
- T1.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:86
Global constraints: ## Constraints

- Issue 1550 on IronbellyOrg/IronClaude, with its comments, is the requirement; `./source.md` quotes the parts the first review found the first plan missed. The coordinator note sets the route: this plan, then `/sc:implement`, then `/sc:pr-submit --monitor 3`.
- Build small (Clay's order in the issue): reuse `catalogue_rows`, `expand_rows`, `find_candidates` and `read_subs` in `common.sh`; the safety rows come only from the catalogue's safety column; no second catalogue, no row id written in any script, no new script, no new test file, no option nobody asked for; one small test per script behaviour, in the existing test files; no test pins skill or command prose (existing prose tests the change breaks are updated, nothing more); no test per error code.
- Keep unchanged: the `PARENT <P> X=<X> state=new|open` line, the body a full `open` sends, the `BUILD` line, the full `rows` output of a full parent, `templates/parent-body.md`, `refs/record.md`, the safety waiver rule, the fix loop and its cap of 2 fix cycles (3 passes), and the rerun rule. A parent with no mode line is full. Cost for the owner to approve (F8): the mode line is an HTML comment a reader of the rendered issue cannot see, and the unchanged template still says one test issue per catalogue row and "Every row is PASS", so a person reading a fast parent cannot tell it is fast.
- Decision D1 for the owner (finding F4 of `./source.md`): this plan leaves the issue's allowed files for these files only, each to keep a stated fact true: `src/superclaude/skills/sc-release-pipeline-protocol/templates/result.md` (the result block must say the mode), `CHANGELOG.md` (one `New:` entry), `src/superclaude/core/HOW-WE-WORK.md` with its byte copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `docs/testing/release/G01-routing-help.md`, `docs/testing/release/README.md`. Recommended answer: approve all. If the owner declines a file, the task that edits it drops that edit and the pull request names the file left stale.
- Decision D2 for the owner (finding F3): no pipeline script and no pipeline test file exist, so the pipeline's mode pick (patch means fast, `--tests` wins, a conflict stops) lives in `SKILL.md` prose and gets no test; the issue's "one small test per behaviour" is met for the two release-testing scripts only. Options: accept this (recommended: smallest, matches how sub-issue 10 built the pipeline); add a small pipeline script with its own test (a new script and test file, which the issue says to ask about first); a prose test (banned by the issue). There is no `uv run pytest` command for the pipeline to name.
- `/sc:implement` starts only after the coordinator answers D1 and D2; a declined D1 file or a different D2 answer changes only the tasks that name it.
- Plain English, no em or en dashes, in every changed text. Edit `src/superclaude/`, then `make sync-dev` and `make verify-sync`; never stage `.claude/` paths.
- `.dev/tasks/` is always staged (`git add .dev/tasks`), this package and its `artifacts/` included. Staging is not committing.
Start sha: 7bf689b21db6ccf2ee653e093fe3e98972bcd84b
Diff against the start snapshot: Command: git diff 7bf689b21db6ccf2ee653e093fe3e98972bcd84b -- src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh docs/testing/release/a6-baseline.md src/superclaude/skills/sc-release-testing-protocol/SKILL.md (the touched files; no untracked product file). Reviewed tree: 82b074a65bc2fb635b3aabba9a7450e61243c09f.

diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index 2d36bbb3a..c44a8eba3 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -24,9 +24,9 @@ src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
 src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:669
 src/superclaude/skills/sc-issue-protocol/refs/prepare.md:48
 src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:278
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:282
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:288
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:289
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:293
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:299
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:118
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:199
 src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:275
diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index fe282eb67..0ba996376 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -131,6 +131,7 @@ A refusal is not a STOP code: it has a token, and the token has its own row belo
 | `REFUSE no_parent`: the issue is not the open candidate parent | Run `open` first (Wave 1 (a)) and take `P` only from its last `PARENT` line | Yes |
 | `REFUSE no_steps`: the step file of a row is missing at the candidate commit | Nothing was created; the owner fetches the commit or adds the step file | Yes |
 | `REFUSE bad_catalogue`: the catalogue names a file that is not a step file, or a row has no valid safety or complexity | Nothing was created; a person fixes the catalogue | Yes |
+| `REFUSE mode_conflict`: the parent's test mode differs from the one asked for, or a fast parent holds an issue for a row whose safety is not yes | Nothing was written. Mode differs: the owner runs again with the matching option or with none. A fast parent holds a non-safety row: running again and closing the stray issue do not clear it, so the owner drops the candidate (`refs/promote.md`) or detaches the stray sub-issue; `record.sh post --decision NO-GO` is refused the same way | Yes |
 | `REFUSE too_many_rows`: the catalogue expands to more rows than one parent can hold | Nothing was created; a person shortens the catalogue (the limit is the one GitHub sets for sub-issues of a parent) | Yes |
 | `REFUSE bad_form`: the result file is not in the required form | Correct the file to the form of `refs/run.md` and post again | No: correct and post again |
 | `REFUSE safety_floor`: a failed safety row has a finding that is not Blocking | Grade every finding of that row Blocking, then post again | No: correct and post again |
diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 8f65e811c..4dcd3fc85 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -11,11 +11,12 @@
 # in no script; the dispatch and cmd_* functions belong to their script.
 #
 # Tokens refused here: no_origin upstream_origin (origin_repo), gh_failed (the reads below),
-#   bad_catalogue no_steps (the row expansion).
+#   bad_catalogue no_steps (the row expansion), mode_conflict bad_catalogue (select_rows).
 # upstream_origin: origin is the public upstream project. The skill never reads or writes there,
 #   so origin_repo refuses it as the release prep script does (lower-cased owner and repo).
 # Reuse: record.sh uses clip, make_work, catalogue_rows, find_candidates, read_subs,
-#   found_number and expand_rows (with the helpers and the state expand_rows needs) from here.
+#   found_number and expand_rows (with the helpers and the state expand_rows needs) from here,
+#   and file-tests.sh and record.sh both use tests_mode and select_rows (the fast selection).
 
 # ---------------------------------------------------------------------------
 # State
@@ -39,6 +40,7 @@ HEAD_ARG=""
 CODER_REPO_ARG=""
 CODER_WORKFLOW_ARG=""
 CODER_REF_ARG=""
+TESTS_ARG=""    # --tests fast|full
 NO_REPEAT=""    # a script sets 1 to make parse_flags refuse a flag given twice (default: last value wins)
 SEEN_FLAGS=""   # the flag names parse_flags has seen in the current call
 USAGE_LINES=()
@@ -52,6 +54,11 @@ WORK=""     # private temporary folder (removed on exit)
 CAND=""     # JSON array of the open candidate parents of the running login
 SUBS='[]'   # the sub-issues of the parent written by the running login
 
+# The test mode of the parent (set by tests_mode, read by select_rows). A parent whose body has
+# the mode line is fast: only the catalogue rows whose safety is yes are filed and counted.
+TESTS_MODE=full
+MODE_LINE='<!-- sc:release-testing tests=fast -->'
+
 # The owner and repo of the public upstream project, lower case.
 UPSTREAM='superclaude-org/superclaude_framework'
 
@@ -89,7 +96,7 @@ parse_flags() {
     SEEN_FLAGS=" "
     while [ $# -gt 0 ]; do
         case "$1" in
-            --development | --staging | --release | --baseline | --commit | --parent | --pr | --row | --file | --decision | --repo | --head | --follow-up | --coder-repo | --coder-workflow | --coder-ref) ;;
+            --development | --staging | --release | --baseline | --commit | --parent | --pr | --row | --file | --decision | --repo | --head | --follow-up | --coder-repo | --coder-workflow | --coder-ref | --tests) ;;
             *) usage_error "unknown argument: $1" ;;
         esac
         name=${1#--}
@@ -145,6 +152,9 @@ parse_flags() {
             head)
                 [[ "$value" =~ ^[0-9a-f]{40}$ ]] || usage_error "--head needs a 40-digit lowercase hex commit sha"
                 ;;
+            tests)
+                [[ "$value" == fast || "$value" == full ]] || usage_error "--tests needs fast or full"
+                ;;
         esac
         case "$name" in
             development) DEV=$value ;;
@@ -163,6 +173,7 @@ parse_flags() {
             coder-repo) CODER_REPO_ARG=$value ;;
             coder-workflow) CODER_WORKFLOW_ARG=$value ;;
             coder-ref) CODER_REF_ARG=$value ;;
+            tests) TESTS_ARG=$value ;;
         esac
         shift 2
     done
@@ -450,3 +461,39 @@ expand_rows() {
         fi
     done < <(jq -r '.[] | [.id, .name, .covers, .steps, .paths, .safety, .complexity] | join("\u001f")' <<<"$cat")
 }
+
+# tests_mode <parent issue JSON>: TESTS_MODE = fast when a line of the parent body is exactly the
+# mode line (a trailing carriage return ignored), else full. A parent with no mode line is full.
+tests_mode() {
+    TESTS_MODE=full
+    if jq -e --arg m "$MODE_LINE" '(.body // "") | split("\n") | any(rtrimstr("\r") == $m)' \
+        <<<"$1" >/dev/null 2>&1; then
+        TESTS_MODE=fast
+    fi
+}
+
+# select_rows: run after expand_rows and read_subs. Full mode changes nothing. Fast mode keeps in
+# ROWS_JSON only the rows whose safety is yes (a Gnn goes with its GnnC row). Before that it
+# refuses mode_conflict when a sub-issue of the running login under the parent carries the row
+# marker of an expanded row whose safety is not yes: a fast parent never files one, so its mode
+# line was edited after filing or an older copy filed it. It refuses bad_catalogue when no row is
+# left, so no verdict is ever computed over zero rows. Reads only; nothing is written.
+select_rows() {
+    local stray
+    [ "$TESTS_MODE" = fast ] || return 0
+    # SUBS can be larger than one command-line argument can carry, so jq reads it from a file.
+    printf '%s' "$SUBS" >"$WORK/select-subs.json"
+    stray=$(jq -r --slurpfile subs "$WORK/select-subs.json" --arg p "$P" '
+        [ .[] | select(.safety != "yes") | .id ] as $out
+        | [ $subs[0][] | .body | split("\n")[] | rtrimstr("\r")
+            | capture("^<!-- sc:release-testing row=(?<id>[A-Z][0-9A-Za-z]*) parent=(?<pp>[0-9]+) -->$")?
+            | select(.pp == $p) | .id | select(. as $i | $out | index($i) != null) ]
+        | unique | join(" ")' <<<"$ROWS_JSON") ||
+        refuse gh_failed "jq failed while checking the filed rows of #$P"
+    [ -z "$stray" ] ||
+        refuse mode_conflict "the fast parent #$P holds issues for rows outside the safety rows ($stray): its mode line was changed after filing or an older copy filed them; drop the candidate or detach those issues; nothing was written"
+    ROWS_JSON=$(jq -c '[ .[] | select(.safety == "yes") ]' <<<"$ROWS_JSON") ||
+        refuse gh_failed "jq failed while selecting the safety rows"
+    [ "$(jq 'length' <<<"$ROWS_JSON")" -gt 0 ] ||
+        refuse bad_catalogue "the catalogue has no safety rows, so a fast run has nothing to file or count; nothing was created"
+}

Codegraph context
index_state: fresh
checked_at: 2026-12-20T18:11:31Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1550
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1550
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor (the bash scripts are not in the graph: graph:empty). Dependents not in the diff: `parse_flags` is called by build-template.sh:329, file-tests.sh:316 and 474, preflight.sh:35, promote.sh:200, 505 and 544, record.sh:445, 829, 882 and 970, run-test.sh:132 and 163 (all under src/superclaude/skills/sc-release-testing-protocol/scripts/); none of them lists `tests` in its allowed names yet. `tests_mode`, `select_rows`, `TESTS_ARG`, `TESTS_MODE` and `MODE_LINE` have no caller or reader outside common.sh yet. The row marker format matched by select_rows is the one file-tests.sh:555 writes and record.sh:663 and common.sh:319 read; read_subs (common.sh:312) makes every sub-issue body a string. docs/testing/release/a6-baseline.md lists the unscoped `gh` lines of the scripts by line number and is read by tests/skills/test_release_testing_baselines.py. The SKILL.md error table is read by tests/skills/test_release_testing_protocol.py (text_files() and the refusal-token test at lines 818-829).
Delta diff from the previous reviewed tree (empty on the first review): Command: git diff 4d697bc18c7ddce75c3e0b92e4f92d3ab74cec42 82b074a65bc2fb635b3aabba9a7450e61243c09f -- src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh docs/testing/release/a6-baseline.md src/superclaude/skills/sc-release-testing-protocol/SKILL.md

diff --git a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
index fe282eb67..0ba996376 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/SKILL.md
@@ -131,6 +131,7 @@ A refusal is not a STOP code: it has a token, and the token has its own row belo
 | `REFUSE no_parent`: the issue is not the open candidate parent | Run `open` first (Wave 1 (a)) and take `P` only from its last `PARENT` line | Yes |
 | `REFUSE no_steps`: the step file of a row is missing at the candidate commit | Nothing was created; the owner fetches the commit or adds the step file | Yes |
 | `REFUSE bad_catalogue`: the catalogue names a file that is not a step file, or a row has no valid safety or complexity | Nothing was created; a person fixes the catalogue | Yes |
+| `REFUSE mode_conflict`: the parent's test mode differs from the one asked for, or a fast parent holds an issue for a row whose safety is not yes | Nothing was written. Mode differs: the owner runs again with the matching option or with none. A fast parent holds a non-safety row: running again and closing the stray issue do not clear it, so the owner drops the candidate (`refs/promote.md`) or detaches the stray sub-issue; `record.sh post --decision NO-GO` is refused the same way | Yes |
 | `REFUSE too_many_rows`: the catalogue expands to more rows than one parent can hold | Nothing was created; a person shortens the catalogue (the limit is the one GitHub sets for sub-issues of a parent) | Yes |
 | `REFUSE bad_form`: the result file is not in the required form | Correct the file to the form of `refs/run.md` and post again | No: correct and post again |
 | `REFUSE safety_floor`: a failed safety row has a finding that is not Blocking | Grade every finding of that row Blocking, then post again | No: correct and post again |
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC4 at=src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:494 anchor="tests/skills/test_release_testing_protocol.py pass" chk=y,n,n,n family=refusal-token-unnamed fix=name `mode_conflict` in a backtick span of a file that text_files() reads (pull Task 4's SKILL.md error-table row forward now), or have the orchestrator dispute AC4's sequencing, because the plan puts that row in Task 4 and repeats this test as a Task 4 criterion covers="tests/skills/test_release_testing_protocol.py pass" first=A1 origin=new: still open at r2-1: `uv run pytest tests/skills/test_release_testing_protocol.py` fails 1 of 89 tests (test_every_refusal_token_of_the_scripts_is_named_in_the_text, tests/skills/test_release_testing_protocol.py:829, `['mode_conflict']`); a search of src/superclaude finds `mode_conflict` only in common.sh at lines 14, 477 and 494.
F1.2 sev=blocking trigger=B1 ac=T1.AC4 at=docs/testing/release/a6-baseline.md:27 anchor="Dependents keep working" chk=y,n,n,n family=line-keyed-baseline-drift fix=in docs/testing/release/a6-baseline.md replace common.sh:278, :282, :288 with :289, :293, :299, as that file's line 11 says to do when a line moves; the file is not in D1's list, so name it to the owner, and recheck after Tasks 2 and 3 shift file-tests.sh and record.sh lines covers="Dependents keep working" first=start origin=inherited: test_every_gh_line_is_repo_scoped_or_in_the_baseline (tests/skills/test_release_testing_baselines.py) fails because the diff moves the three listed `gh` message lines of common.sh down by 11 lines. This test is not in AC4's list after the colon, but it reads common.sh by line number and the diff breaks it.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:14, src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:477, src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:494, src/superclaude/skills/sc-release-testing-protocol/SKILL.md:134, docs/testing/release/a6-baseline.md:27, docs/testing/release/a6-baseline.md:28, docs/testing/release/a6-baseline.md:29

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
