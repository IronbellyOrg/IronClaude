060747db66f3f6fcc347ef0869c81a090f54bf7a
Review one task for spec compliance.

Task brief: ## Task 4: Add a read-only audit subcommand to settle.sh and test it

Edit `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` and `tests/skills/test_closeout_protocol.py`. Item 2 of the source (closeout reports `already_closed` when GitHub closed the issue at merge) is already built: `cmd_issue` returns `already_final how=already_closed` at its early closed-state branch (the branch that sets `reason=` from `stateReason`, lines 791 to 797) and `test_issue_closed_is_already_final_and_never_closed_twice` (line 1269 of the test file) pins `links=closing how=already_closed reason=COMPLETED` with no write call; do not change that branch, `do_close` or that test. Add a subcommand `audit <PR> --issue <N> --dir <D> --verdict <file> --match <M>` to the dispatch at the end of the script (next to `issue`, `evidence`, `entry`, `task`, `check`) and to the usage text at the top of the script and in the dispatch error; read `parse_pr`, `resolve_repo`, `find_issue`, `read_issue`, `verdict_load` and the way `cmd_issue` sets its options first and reuse them. `--dir` is the evidence directory that `settle.sh evidence` made (it holds `evidence.md`), which `verdict_load` requires. `find_issue` and `read_issue` print through `issue_out`, whose line starts with the fixed word `ISSUE`: add a script variable `OUT_KIND`, default `ISSUE`, that `issue_out` uses as the first word of its line, and set it to `AUDIT` at the start of the audit subcommand only, so every `ISSUE` line stays byte-identical and lookup failures of the audit print `AUDIT escalated n=<N> ... why=<token>`. The audit line shape is `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, or with `why=<token>` when escalated, and `remaining=<k>` at the end of a flagged line. Branch order: (1) lookup (`find_issue`, `read_issue`), failure gives `why=issue_lookup_failed`; (2) when `links` is not `closing` the audit is `clear how=not_closing` and needs no verdict; (3) otherwise read the verdict with `verdict_load`: no usable verdict gives `escalated why=no_verdict`, `unclear_escalate` gives `escalated why=unclear`, `done` gives `clear how=done`, and `not_done` with `<k>` remaining criteria gives `flagged how=remaining remaining=<k>`. The issue state (open or closed) does not change the branch, so a merged `Fixes` pull request whose issue is still open or was reopened is flagged like a closed one. Exit 0 for `clear` and `flagged`, exit 1 for `escalated`. The audit calls no `gh` write verb (`gh issue comment`, `close`, `reopen`, `edit`) and no `gh api` write. (F1) The audit adds no new `gh pr` or `gh api` line: it gets the pull request JSON through the one existing `PRJ=$(gh pr view ...)` line of `cmd_issue`, moved byte for byte (same stripped text, including its trailing `||`) into a helper function that `cmd_issue` and `audit` both call, so the exact-text key of `test_every_write_verb_hit_is_classified` in `tests/skills/test_worker_contract.py` (path, verb, stripped line; line numbers are not part of it) still matches and needs no new or changed row. Add golden tests to `tests/skills/test_closeout_protocol.py` with the file's existing `make_world`, `run_*`, `get_evidence`, `write_verdict`, `issue_with_verdict` and `writes` helpers: `Fixes` and a `not_done` verdict with 2 remaining on a closed issue is flagged with `remaining=2`; the same on an open issue is flagged; `Refs` only is `clear how=not_closing`; `Fixes` with a `done` verdict is `clear how=done`; an unresolvable issue prints an `AUDIT escalated ... why=issue_lookup_failed` line; a missing verdict file gives `why=no_verdict`; and in every case `writes(scratch) == []`.

Acceptance criteria (ids as written here):
T4.AC1: `settle.sh audit` exists in the dispatch and the usage text, prints only the line shapes above, and `bash -n` on the script passes.
T4.AC2: Every `ISSUE` line the existing tests expect is byte-identical (the whole of `tests/skills/test_closeout_protocol.py` passes apart from the one result-template test that Task 5 updates).
T4.AC3: The seven golden cases above pass and each asserts no write call; the diff of `cmd_issue` (its already_closed branch) and `do_close` is empty.
T4.AC4: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py -q` passes after Task 5; in this task the same command passes except `test_result_template_holds_every_field_and_parses`, which this task does not touch.
T4.AC5: (F1) `uv run pytest tests/skills/test_worker_contract.py -q` passes after this task with no new classification row.
Global constraints: - Edit sources under `src/superclaude/` and `tests/` only, then refresh the dev copies with `make sync-dev`; `.claude/` mirrors are never staged and never listed in a task.
- Never hardcode a `src/superclaude/` path in an installed primitive (a skill, command, agent, core file or hook text); name the installed path (`~/.claude/skills/sc-closeout-protocol/...`) when one skill points at another.
- Python runs only through `uv run` (for example `uv run pytest tests/issue_pipeline/test_brief.py -q`).
- No task makes a commit, a push or a pull request; the owner opens the pull request after approving this plan. Nothing touches `SuperClaude-Org`, and no Orca link flag is used.
- Do not change `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` or the `launch` subcommand: they shipped in pull request 1017. The wording this plan reuses is read from them, never edited.
- The brief gets no issue text: every slot is filled from a validated integer, a closed stage word, a closed level word or a 32-hex nonce, and a refusal reason never repeats input. Tasks 1 to 3 widen the slot list on purpose (adding `{ROUND}` and `{PRS}`, both filled only from validated whole numbers) and update the template header and the module docstring of `brief.py` to say so.
- The audit and every closeout change only report: no new write to GitHub, no reopening, no edit of an issue; the words `Fixes`, `Closes` and `Refs` stay data that decide no item status.
- Do not change the `already_closed` branches of `cmd_issue` and `do_close` in `settle.sh`, and do not add rows to the `why` token table of `refs/settle.md` section 3 (a test counts its rows).
- Out of scope, deferred elsewhere: the `worker_done` gate field (issue 792), the unattended mode of `/sc:implement` (issue 733), the hand-back round loop, cap and launch side (issue 799), text hygiene and a secrets redactor (issue 802).
Start sha: 060747db66f3f6fcc347ef0869c81a090f54bf7a
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
index f62bc1497..bee536801 100755
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
@@ -13,6 +13,7 @@
 #           the read-backs.
 # Usage   : settle.sh issue    <PR> [--issue N] [--match M] [--verdict F --dir D] [--what TEXT]
 #           settle.sh evidence <PR> --issue N [--match M]     (prints dir=<path> on its line)
+#           settle.sh audit    <PR> [--issue N] [--match M] [--verdict F --dir D]   (reads only)
 #           settle.sh entry    --key <key> [--issue-open] [--match M]
 #           settle.sh task     <PR> [--issue N] [--issue-done] [--dispatch ID | --title T] [--match M]
 #           settle.sh check                                    (reads three lines on stdin)
@@ -25,6 +26,10 @@
 # Output  : exactly one stdout line per step, "<ITEM> <status> <key>=<value> ... how=<token>"
 #           or "... why=<token>"; details go to stderr. The status words, the tokens and
 #           the fixed sentences are in refs/settle.md next to this folder's scripts.
+#           audit prints "AUDIT <status> n=<N> links=<...> how=<token> note=none" (status
+#           clear or flagged; "remaining=<k>" ends a flagged line) or "AUDIT escalated ...
+#           why=<token>". It writes nothing; the link word decides no status of the issue
+#           item, and a flagged line only reports.
 # Exit    : 0 for settled, already_final and none_found; 1 for escalated; 2 for bad
 #           arguments ("SETTLE_FAIL <reason>") and for a failed check ("CHECK_FAIL <item>").
 # Contract: no stdin read except in check, no prompt, never prints an environment value.
@@ -210,9 +215,11 @@ render() {
 
 ISSUE_N=""
 LINKS=""
+OUT_KIND=ISSUE
 issue_out() {
     # issue_out <status> <how=... or why=...> <note> [extra]
-    local line="ISSUE $1"
+    # OUT_KIND is the first word of the line: ISSUE, or AUDIT inside the audit step.
+    local line="$OUT_KIND $1"
     [ -n "$ISSUE_N" ] && line="$line n=$ISSUE_N"
     [ -n "$LINKS" ] && line="$line links=$LINKS"
     line="$line $2 note=$3"
@@ -747,6 +754,18 @@ write_not_done() {
 # issue
 # ---------------------------------------------------------------------------
 
+load_pr() {
+    # load_pr: sets PRJ, PR_TITLE and PR_FILES; a failed read is issue_lookup_failed.
+    # Shared by the issue step and the audit step, so the one read of the pull request
+    # stays a single line of this script.
+    PRJ=$(gh pr view "$PR" --repo "$GH_REPO" --json number,title,body,closingIssuesReferences,mergedAt,mergedBy,mergeCommit,changedFiles </dev/null 2>/dev/null) ||
+        issue_out escalated why=issue_lookup_failed none
+    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$PRJ" || issue_out escalated why=issue_lookup_failed none
+    PR_TITLE=$(jq -r '.title // ""' <<<"$PRJ" | head -n 1)
+    PR_FILES=$(jq -r '.changedFiles // ((.files // []) | length) // 0' <<<"$PRJ" 2>/dev/null)
+    [ -n "$PR_FILES" ] || PR_FILES=0
+}
+
 cmd_issue() {
     [ $# -ge 1 ] || setfail usage "issue needs <PR>"
     parse_pr "$1"
@@ -777,12 +796,7 @@ cmd_issue() {
     DONE_MARK="<!-- sc:closeout pr=$PR -->"
     ND_MARK="<!-- sc:closeout pr=$PR verdict=not_done -->"
 
-    PRJ=$(gh pr view "$PR" --repo "$GH_REPO" --json number,title,body,closingIssuesReferences,mergedAt,mergedBy,mergeCommit,changedFiles </dev/null 2>/dev/null) ||
-        issue_out escalated why=issue_lookup_failed none
-    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$PRJ" || issue_out escalated why=issue_lookup_failed none
-    PR_TITLE=$(jq -r '.title // ""' <<<"$PRJ" | head -n 1)
-    PR_FILES=$(jq -r '.changedFiles // ((.files // []) | length) // 0' <<<"$PRJ" 2>/dev/null)
-    [ -n "$PR_FILES" ] || PR_FILES=0
+    load_pr
 
     find_issue
     read_issue
@@ -824,6 +838,64 @@ cmd_issue() {
     issue_out escalated why=no_verdict none
 }
 
+# ---------------------------------------------------------------------------
+# audit: a merged pull request that names its issue with a closing word, while the
+# done-check verdict still lists criteria that are not delivered. It only reports.
+# ---------------------------------------------------------------------------
+
+cmd_audit() {
+    [ $# -ge 1 ] || setfail usage "audit needs <PR>"
+    parse_pr "$1"
+    shift
+    OPT_ISSUE="" OPT_MATCH="" OPT_VERDICT="" OPT_DIR="" OPT_WHAT=""
+    while [ $# -gt 0 ]; do
+        once "$1"
+        case "$1" in
+            --issue)
+                need_value "$1" $#
+                is_number "$2" || setfail usage "--issue needs a number"
+                OPT_ISSUE=$((10#$2))
+                shift 2
+                ;;
+            --match) need_value "$1" $#; set_match "$2"; shift 2 ;;
+            --verdict) need_value "$1" $#; OPT_VERDICT=$2; shift 2 ;;
+            --dir) need_value "$1" $#; OPT_DIR=$2; shift 2 ;;
+            *) setfail usage "unknown argument $1" ;;
+        esac
+    done
+    OUT_KIND=AUDIT
+    if [ "$OPT_MATCH" = differs ]; then
+        ISSUE_N=$OPT_ISSUE
+        issue_out escalated why=merge_differs none
+    fi
+    resolve_repo
+    make_work
+    load_pr
+
+    # Branch order: the lookup, then the link, then the verdict. The state of the issue
+    # (open or closed) does not change the branch, so a reopened or still open issue is
+    # audited like a closed one.
+    find_issue
+    read_issue
+    if [ "$LINKS" != closing ]; then
+        issue_out clear how=not_closing none
+    fi
+    [ -n "$OPT_VERDICT" ] || issue_out escalated why=no_verdict none
+    if ! verdict_load; then
+        issue_out escalated why=no_verdict none
+    fi
+    case "$V_WORD" in
+        done) issue_out clear how=done none ;;
+        not_done) issue_out flagged how=remaining none "remaining=$V_UNMET" ;;
+        unclear_escalate)
+            printf 'settle: unsettled: %s\n' "$V_UNSETTLED" >&2
+            printf 'settle: question: %s\n' "$V_QUESTION" >&2
+            issue_out escalated why=unclear none
+            ;;
+    esac
+    issue_out escalated why=no_verdict none
+}
+
 # ---------------------------------------------------------------------------
 # evidence (section 5.2 step 4, "The evidence, read by a script")
 # ---------------------------------------------------------------------------
@@ -1182,11 +1254,12 @@ cmd_task() {
 # main
 # ---------------------------------------------------------------------------
 
-[ $# -ge 1 ] || setfail usage "usage: settle.sh issue|evidence|entry|task|check (see the header of this file)"
+[ $# -ge 1 ] || setfail usage "usage: settle.sh issue|audit|evidence|entry|task|check (see the header of this file)"
 sub=$1
 shift
 case "$sub" in
     issue) cmd_issue "$@" ;;
+    audit) cmd_audit "$@" ;;
     evidence) cmd_evidence "$@" ;;
     entry) cmd_entry "$@" ;;
     task) cmd_task "$@" ;;

diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index 2ce291fc4..a57893dd3 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -3656,3 +3656,155 @@ def test_the_task_rule_and_the_check_results_are_written_in_the_skill_text() ->
     assert "40 check results" in skill and "40 check results" in done_check
     assert "its check results" in done_check
     assert "--issue-done" in SETTLE.read_text(encoding="utf-8")
+
+
+# ---------------------------------------------------------------------------
+# The post-merge audit (issue 790 follow-up): `settle.sh audit` only reports
+# ---------------------------------------------------------------------------
+
+TWO_REMAINING = [
+    "- [done_when] The widget works | delivered | PR #34: a.py",
+    "- [acceptance] The widget is documented | partly | PR #34: b.py",
+    "- [acceptance] The widget is released | not_delivered | none",
+]
+
+
+def run_audit(
+    s: Scratch,
+    *args: str,
+    verdict: Path | None = None,
+    directory: Path | None = None,
+) -> Result:
+    argv = [str(PR_N), *args]
+    if verdict is not None:
+        argv += ["--verdict", str(verdict)]
+    if directory is not None:
+        argv += ["--dir", str(directory)]
+    return s.run(SETTLE, "audit", *argv)
+
+
+def audit_with_verdict(s: Scratch, text: str, *args: str) -> Result:
+    directory = get_evidence(s)
+    path = write_verdict(directory, text)
+    return run_audit(s, *args, verdict=path, directory=directory)
+
+
+@pytest.mark.parametrize("state", ["CLOSED", "OPEN"])
+def test_audit_flags_a_closing_pull_request_whose_issue_has_items_left(
+    scratch: Scratch, state: str
+) -> None:
+    make_world(scratch, state=state)
+    scratch.clear_calls()
+    res = audit_with_verdict(
+        scratch, verdict_text("not_done", criteria=TWO_REMAINING), "--issue", "12"
+    )
+    got = _expect_line(
+        res,
+        "AUDIT",
+        0,
+        n="12",
+        links="closing",
+        how="remaining",
+        note="none",
+        remaining="2",
+    )
+    assert res.line.split()[1] == "flagged" and "ISSUE" not in res.stdout
+    assert res.line.endswith("remaining=2") and got["how"] == "remaining"
+    assert writes(scratch) == []
+    _check_gh_calls_name_the_origin_repo(scratch.gh_calls())
+
+
+def test_audit_is_clear_for_a_refs_only_pull_request_without_a_verdict(
+    scratch: Scratch,
+) -> None:
+    make_world(scratch, body="Refs #12", closing=False, state="CLOSED")
+    scratch.clear_calls()
+    res = run_audit(scratch)
+    _expect_line(res, "AUDIT", 0, n="12", links="refs", how="not_closing", note="none")
+    assert res.line.split()[1] == "clear"
+    assert writes(scratch) == []
+
+
+def test_audit_is_clear_for_a_closing_pull_request_with_nothing_left(
+    scratch: Scratch,
+) -> None:
+    make_world(scratch, state="CLOSED")
+    res = audit_with_verdict(scratch, verdict_text())
+    _expect_line(res, "AUDIT", 0, links="closing", how="done", note="none")
+    assert res.line.split()[1] == "clear" and "remaining" not in res.line
+    assert writes(scratch) == []
+
+
+def test_audit_never_changes_the_issue_line_of_the_issue_step(
+    scratch: Scratch,
+) -> None:
+    make_world(scratch, state="CLOSED")
+    before = run_issue(scratch)
+    audit = audit_with_verdict(
+        scratch, verdict_text("not_done", criteria=TWO_REMAINING)
+    )
+    after = run_issue(scratch)
+    assert before.line == after.line
+    assert before.line.startswith("ISSUE already_final ")
+    assert audit.line.startswith("AUDIT flagged ")
+
+
+def test_audit_lookup_failures_print_audit_lines_not_issue_lines(
+    scratch: Scratch,
+) -> None:
+    make_world(scratch, body="", closing=False)
+    res = run_audit(scratch)
+    _expect_line(res, "AUDIT", 1, why="no_issue_named", note="none")
+    assert "ISSUE" not in res.stdout
+    make_world(scratch)
+    state = scratch.load_state()
+    state["rules"] = [{"match": "api repos/acme/widgets/issues/12", "exit": 1}]
+    scratch.save_state()
+    res = run_audit(scratch)
+    _expect_line(res, "AUDIT", 1, why="issue_lookup_failed", note="none")
+    assert res.stdout.count("\n") == 1 and writes(scratch) == []
+
+
+def test_audit_without_a_usable_verdict_escalates_and_writes_nothing(
+    scratch: Scratch,
+) -> None:
+    make_world(scratch)
+    res = run_audit(scratch)
+    _expect_line(res, "AUDIT", 1, n="12", links="closing", why="no_verdict")
+    unclear = audit_with_verdict(scratch, UNCLEAR_TEXT)
+    _expect_line(unclear, "AUDIT", 1, why="unclear", note="none")
+    assert writes(scratch) == []
+
+
+def test_audit_match_differs_wins_and_makes_no_call(scratch: Scratch) -> None:
+    make_world(scratch)
+    scratch.clear_calls()
+    res = run_audit(scratch, "--issue", "12", "--match", "differs")
+    _expect_line(res, "AUDIT", 1, why="merge_differs", n="12")
+    assert scratch.gh_calls() == []
+
+
+@pytest.mark.parametrize(
+    "argv",
+    [
+        ["audit"],
+        ["audit", "abc"],
+        ["audit", "34", "--bogus", "1"],
+        ["audit", "34", "--dir"],
+    ],
+)
+def test_audit_bad_arguments_print_settle_fail(
+    scratch: Scratch, argv: list[str]
+) -> None:
+    res = scratch.run(SETTLE, *argv)
+    assert res.code == 2 and res.line.startswith("SETTLE_FAIL "), res.stdout
+
+
+def test_the_audit_adds_no_pull_request_read_line_to_the_script() -> None:
+    text = SETTLE.read_text(encoding="utf-8")
+    view = 'PRJ=$(gh pr view "$PR" --repo "$GH_REPO" --json '
+    assert sum(view in line for line in text.splitlines()) == 1
+    assert "cmd_audit()" in text and "audit) cmd_audit" in text
+    audit_body = text.split("cmd_audit() {", 1)[1].split("\n}\n", 1)[0]
+    for word in ("gh ", "orca", "git "):
+        assert word not in audit_body, word

Codegraph context
index_state: fresh
checked_at: 2026-12-01T13:39:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: shell functions changed in src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh: `issue_out` (first word now `$OUT_KIND`, default `ISSUE`, so every ISSUE line is unchanged; its callers are `find_issue`, `read_issue`, `reopen_guard`, `post_note`, `do_close`, `cmd_issue`, and the new `cmd_audit`), `cmd_issue` (its pull request read moved unchanged into the new helper `load_pr`; the already_closed branch and `do_close` are not edited), the dispatch and usage text. New: `load_pr`, `cmd_audit`. The index does not parse shell, so these were located by Grep and Read.
Dependents outside the touched files: tests/skills/test_worker_contract.py pins every `gh pr` / `gh api` line of settle.sh by its stripped text (`test_every_write_verb_hit_is_classified`; closeout script path constant at line 2349); the moved `PRJ=$(gh pr view ...)` line keeps its exact text, so no classification row changed. tests/commands/test_closeout_command.py reads the closeout command and skill files, not the script.
Task-owned evidence (read it yourself; a task artifact, not a retry file): ./artifacts/t4-checks.log holds `bash -n` (rc=0), the 13 audit tests, the whole closeout test files (266 passed), the worker contract tests (829 passed), ruff results and the dispatch and usage lines.
To verify the claims, read: settle.sh `cmd_issue`, `load_pr`, `cmd_audit`, `issue_out`, `verdict_load`, and the audit tests at the end of tests/skills/test_closeout_protocol.py (starting at `TWO_REMAINING`); the unchanged test `test_issue_closed_is_already_final_and_never_closed_twice`.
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
