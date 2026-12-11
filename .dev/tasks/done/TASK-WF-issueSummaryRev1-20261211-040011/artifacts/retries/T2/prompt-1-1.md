12dcfe897e87a1de9ba0e7ede575179b2371563d
Review one task for spec compliance.

Task brief: ## Task 2: Make `settle.sh check` read two item lines

Depends on: Task 1

Covers: REQ-1088002

In `cmd_check` of the same file, change the loop `for item in ISSUE ENTRY TASK` to `for item in ISSUE TASK`. Change the `known` pattern that reads the reason table of `refs/settle.md` from `^\| (issue|entry|task|all three|any) \| ...` to `^\| (issue|task|both|any) \| ...` (the table label `all three` becomes `both` in Task 3; until then the two disagree, which is harmless because no check runs between the tasks), and keep the `sed` that strips the label. Keep every other rule of `check` as it is: a missing line prints `CHECK_FAIL <item>` with exit 2, an unknown status or an `escalated` line with no known `why` token does the same, and a good input prints `CHECK ok`. Then copy the file to `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` with `cp -p`.

Acceptance criteria:
- Feeding `ISSUE settled n=12 links=closing how=closed_now note=posted` and `TASK none_found` to `settle.sh check` prints `CHECK ok`; dropping either line prints `CHECK_FAIL ISSUE` or `CHECK_FAIL TASK` with exit 2; an `ENTRY` line in the input is ignored.
- The `known` pattern and the table labels in `refs/settle.md` agree after Task 3 (the reason-token tests in Task 15 prove it).
- `cmp` of the `src` and `plugins` copies of `scripts/settle.sh` prints nothing, and the plugin copy is executable.

AC ids (source order):
T2.AC1: Feeding `ISSUE settled n=12 links=closing how=closed_now note=posted` and `TASK none_found` to `settle.sh check` prints `CHECK ok`; dropping either line prints `CHECK_FAIL ISSUE` or `CHECK_FAIL TASK` with exit 2; an `ENTRY` line in the input is ignored.
T2.AC2: The `known` pattern and the table labels in `refs/settle.md` agree after Task 3 (the reason-token tests in Task 15 prove it).
T2.AC3: `cmp` of the `src` and `plugins` copies of `scripts/settle.sh` prints nothing, and the plugin copy is executable.
Global constraints: 
- Scope is the removal of the entry step that the owner dropped on 2026-12-02. Do not add a replacement report surface, a new flag or a new item.
- Edit only `src/superclaude/`, `plugins/superclaude/`, `docs/`, `CHANGELOG.md` and `tests/`. The dev mirror folder that `make sync-dev` produces is never edited by hand and never staged.
- Every file under `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md` and `src/superclaude/core/HOW-WE-WORK.md` has a byte copy under `plugins/superclaude/`. After each edit, copy the file to its twin with `cp -p` (this keeps the executable bit of the scripts) and confirm with `cmp`. The twin paths are `plugins/superclaude/skills/sc-closeout-protocol/<same relative path>`, `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Line numbers in this plan were read at HEAD 8ba750f63 of the planning checkout, which is behind `origin/integration` (where the accuracy check was made). Search for the quoted text before each edit; the numbers are only a guide.
- Open issue 1053 edits the same design document (section 5.4, the `--match` paragraph) and the sentence "before any other read or write of the step" in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and the design document. Leave that sentence and section 5.4 as they are. Change only entry-related text, so the two changes merge without a conflict.
- Keep numbered section ids of `docs/designs/sc-closeout.md` stable (leave section 5.3 as a short removal note rather than renumbering), because other documents cite sections 5.4 and 5.6.
- The coordinator's own `superclaude coordinator report-entry` text (in `src/superclaude/skills/sc-coordinator-protocol/`) is a different verb and stays untouched. A `report-entry` hit under a coordinator protocol copy is not a leftover of this change.
- Plain English, no em dashes or en dashes in any text the closeout scripts or tests scan (`tests/skills/test_closeout_protocol.py` checks the skill files for them).
- The word `entry` also has unrelated uses that stay: "escalations entry" in `refs/result.md` (lines near 27 and 29), "the never-as-worker entry" on the scope line of `PROVENANCE.md` (line near 84, both copies), and, in `tests/skills/test_closeout_protocol.py`, the permission fake (lines near 293 to 308), a scanner docstring (line near 2223) and `test_root_notice_has_entry_2` (lines near 4096 to 4102). Acceptance checks below name these as allowed.
- An acceptance check that runs tests names test files or exact test names. It never uses a bare `entry` selector, because `-k` also matches parametrize ids.
Start sha: 12dcfe897e87a1de9ba0e7ede575179b2371563d
Diff against the start snapshot: diff --git a/plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
index 2e22cff1e..d41b966e0 100755
--- a/plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
+++ b/plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
@@ -3,8 +3,8 @@
 # settle.sh: the mechanical parts of /sc:closeout, for a pull request that merged.
 # It works with the adopted branch-landed.sh (the truth check) and is new code.
 #
-# Purpose : Settle the three items of a merged pull request (the issue, the work report
-#           entry, the worker's Orca task), read the evidence the done-check needs, and
+# Purpose : Settle the two items of a merged pull request (the issue and the worker's
+#           Orca task), read the evidence the done-check needs, and
 #           check that no item was left without a final status. Each settle step reads
 #           the current state first and writes only if the state is not already final.
 #           A model is used for two things only, and never inside this script: it writes
@@ -14,9 +14,8 @@
 # Usage   : settle.sh issue    <PR> [--issue N] [--match M] [--verdict F --dir D] [--what TEXT]
 #           settle.sh evidence <PR> --issue N [--match M]     (prints dir=<path> on its line)
 #           settle.sh audit    <PR> [--issue N] [--match M] [--verdict F --dir D]   (reads only)
-#           settle.sh entry    --key <key> [--issue-open] --pr <PR> [--match M]
 #           settle.sh task     <PR> [--issue N] [--issue-done] [--dispatch ID | --title T] [--match M]
-#           settle.sh check                                    (reads three lines on stdin)
+#           settle.sh check                                    (reads two lines on stdin)
 #           <PR> is a number or #<number>. --match carries the match= value of the
 #           branch-landed.sh line; with "differs" every step prints
 #           "escalated why=merge_differs" and writes nothing. Next, every step reads the
@@ -131,9 +130,9 @@ cmd_check() {
     [ -r "$SETTLE_REF" ] || setfail ref_unreadable "cannot read refs/settle.md"
     local input line item second why known
     input=$(cat)
-    known=$(grep -E '^\| (issue|entry|task|all three|any) \| `[a-z_]+` \|' "$SETTLE_REF" |
+    known=$(grep -E '^\| (issue|task|both|any) \| `[a-z_]+` \|' "$SETTLE_REF" |
         sed -E 's/^\| [a-z ]+ \| `([a-z_]+)` \|.*/\1/')
-    for item in ISSUE ENTRY TASK; do
+    for item in ISSUE TASK; do
         line=$(grep -E "^$item " <<<"$input" | sed -n 1p)
         if [ -z "$line" ]; then
             printf 'CHECK_FAIL %s\n' "$item"
@@ -1126,79 +1125,6 @@ cmd_evidence() {
     exit 0
 }
 
-# ---------------------------------------------------------------------------
-# entry (section 5.3)
-# ---------------------------------------------------------------------------
-
-cmd_entry() {
-    local key="" issue_open=0 match="" has_pr=0
-    while [ $# -gt 0 ]; do
-        once "$1"
-        case "$1" in
-            --key)
-                need_value "$1" $#
-                key=$2
-                shift 2
-                ;;
-            --pr) need_value "$1" $#; parse_pr "$2"; has_pr=1; shift 2 ;;
-            --issue-open) issue_open=1; shift ;;
-            --match) need_value "$1" $#; set_match "$2"; match=$OPT_MATCH; shift 2 ;;
-            *) setfail usage "unknown argument $1" ;;
-        esac
-    done
-    [ -n "$key" ] || setfail usage "entry needs --key"
-    case "$key" in
-        *[!A-Za-z0-9_.-]*) setfail usage "the key holds a character that is not a letter, a digit, an underscore, a dot or a hyphen" ;;
-    esac
-    if [ "$match" = differs ]; then
-        printf 'ENTRY escalated key=%s why=merge_differs\n' "$key"
-        exit 1
-    fi
-    [ "$has_pr" -eq 1 ] || setfail usage "entry needs --pr"
-    resolve_repo
-    # A pull request that has not merged (empty mergedAt) is refused, also with --issue-open.
-    local epj
-    epj=$(gh pr view "$PR" --repo "$GH_REPO" --json mergedAt </dev/null 2>/dev/null) || epj=""
-    if ! jq -e 'type == "object"' >/dev/null 2>&1 <<<"$epj"; then
-        printf 'ENTRY escalated key=%s why=entry_command_failed\n' "$key"
-        exit 1
-    fi
-    if ! jq -e '(.mergedAt // "") != ""' >/dev/null 2>&1 <<<"$epj"; then
-        printf 'ENTRY escalated key=%s why=not_merged\n' "$key"
-        exit 1
-    fi
-    if [ "$issue_open" -eq 1 ]; then
-        printf 'ENTRY already_final key=%s how=issue_open\n' "$key"
-        exit 0
-    fi
-    if ! superclaude orchestrator report-entry --help </dev/null >/dev/null 2>&1; then
-        printf 'ENTRY escalated key=%s why=surface_absent\n' "$key"
-        exit 1
-    fi
-    local out rc word
-    out=$(superclaude orchestrator report-entry --key "$key" --closed </dev/null 2>/dev/null)
-    rc=$?
-    word=$(sed -n 1p <<<"$out" | awk '{print $1}')
-    if [ "$rc" -eq 0 ]; then
-        case "$word" in
-            moved)
-                printf 'ENTRY settled key=%s how=moved\n' "$key"
-                exit 0
-                ;;
-            already_closed)
-                printf 'ENTRY already_final key=%s how=already_closed\n' "$key"
-                exit 0
-                ;;
-            no_entry)
-                printf 'ENTRY none_found key=%s\n' "$key"
-                exit 0
-                ;;
-        esac
-    fi
-    printf 'ENTRY escalated key=%s why=entry_command_failed\n' "$key"
-    exit 1
-}
-
 # ---------------------------------------------------------------------------
 # task (section 5.4). The title uses the issue number <N>; the result text uses the
 # pull request number <PR>. orca is called here and nowhere else.
@@ -1324,14 +1250,13 @@ cmd_task() {
 # main
 # ---------------------------------------------------------------------------
 
-[ $# -ge 1 ] || setfail usage "usage: settle.sh issue|audit|evidence|entry|task|check (see the header of this file)"
+[ $# -ge 1 ] || setfail usage "usage: settle.sh issue|audit|evidence|task|check (see the header of this file)"
 sub=$1
 shift
 case "$sub" in
     issue) cmd_issue "$@" ;;
     audit) cmd_audit "$@" ;;
     evidence) cmd_evidence "$@" ;;
-    entry) cmd_entry "$@" ;;
     task) cmd_task "$@" ;;
     check) cmd_check "$@" ;;
     *) setfail usage "unknown step $sub" ;;
diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
index e6d421797..d41b966e0 100755
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
@@ -130,9 +130,9 @@ cmd_check() {
     [ -r "$SETTLE_REF" ] || setfail ref_unreadable "cannot read refs/settle.md"
     local input line item second why known
     input=$(cat)
-    known=$(grep -E '^\| (issue|entry|task|all three|any) \| `[a-z_]+` \|' "$SETTLE_REF" |
+    known=$(grep -E '^\| (issue|task|both|any) \| `[a-z_]+` \|' "$SETTLE_REF" |
         sed -E 's/^\| [a-z ]+ \| `([a-z_]+)` \|.*/\1/')
-    for item in ISSUE ENTRY TASK; do
+    for item in ISSUE TASK; do
         line=$(grep -E "^$item " <<<"$input" | sed -n 1p)
         if [ -z "$line" ]; then
             printf 'CHECK_FAIL %s\n' "$item"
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
