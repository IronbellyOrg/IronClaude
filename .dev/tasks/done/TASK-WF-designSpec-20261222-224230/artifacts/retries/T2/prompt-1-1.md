09da4eaa2b6ca1a666702ee419422b8c9ff04b64
Review one task for spec compliance.

Task brief: ## Task 2: Add `settle.sh precedent` with the eligibility checks and the first comment post

Covers: REQ-1456001, REQ-1456002

Depends on: Task 1

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` add `cmd_precedent` and the dispatcher case `precedent) cmd_precedent "$@" ;;` next to the cases at lines 1538 to 1543, and extend the header `Usage` and `Writes` lines (lines 14 to 49). Copy the argument loop of `cmd_audit` (lines 901 to 920: `once`, `need_value`, `is_number`, `set_match`): `settle.sh precedent <PR> --issue <N> [--verdict <F>] [--dir <D>] --match <M> [--kind <slug>] [--area <area>] [--what "<sentence>"]`. Use its own output function that prints `PRECEDENT <status> n=<N> pr=<P> how=<token>` or `... why=<token>` and always exits 0 (exit 2 `SETTLE_FAIL usage` only for bad arguments), because `issue_out` exits 1 on `escalated`. Implement `./source.md` section 3.1 steps 1 to 4: `--match differs` gives `merge_differs`; read the pull request with `load_pr` (line 807) plus one `--json files` read; empty `mergedAt` gives `not_merged`; the merge commit must be 40 hex characters, else `bad_merge_commit`; any read of the pull request, the issue, the files list, the permission lookup or a comment page (the Form M scan and the repeat scan of Task 3) that fails gives `read_failed` (R-11); the issue read with `read_issue` (line 411) must be `CLOSED` with `stateReason` `COMPLETED` (`not_closed`, `not_completed`) and be the `--issue` of this run (`no_issue`); proof of done by form V (`verdict_load` at line 597 with word `done` for this PR, and `<D>/evidence.md` newer than `mergedAt`, else `stale_evidence`) or form M (a counting done marker `<!-- sc:closeout pr=<PR> -->` under `scan_marker`, line 383), then the status-returning reopen check from Task 1 at the proof time (`reopened`, or `timeline_unavailable` when its status is a lookup failure); no proof gives `no_proof` and a current `not_done` or unclear verdict gives `not_done`. Build the entry (`./source.md` section 3.2): at most 100 safe paths from the files read with `files_truncated`; `deleted` is the list of paths whose per-file `changeType` in that same `--json files` read is `DELETED` (a real read of a pull request carries `changeType` per file), so the writer runs no `git` command and a deleted path is in neither `files` nor `tests`; `deleted` holds at most 100 paths and only those that pass the same safe-path rule as `files` (R-07); the `tests` subset rule; `mode` from the issue type, taken by a separate `gh issue view --json` read made only inside `cmd_precedent`, so `read_issue`, its `--json` field list and its callers stay unchanged (`bug` for type Bug, else `feature`, and `unknown` when the type is not read or that read fails; R-12, F1); `kind` default `uncategorized`; `area` default `other`; `summary` from `--what` through `text_refused` (line 179) with the fallback `<k> files changed.`, and teach `text_refused` to refuse the text `sc:precedent`. Create `src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md` (an `## In plain words` section, the marker `<!-- sc:precedent v1 pr=<PR> issue=<N> -->`, one fenced JSON block, the closing marker `<!-- /sc:precedent -->`), render it with `jq`, refuse a comment over 48 KiB or with secret-like text (`too_large`, `refused_text`), post it with `gh issue comment` and read the comments back to find the marker (`recorded how=posted`). Because the new template is a thirteenth file of the closeout skill folder, add its row to the Files table of `src/superclaude/skills/sc-closeout-protocol/SKILL.md` (rows at lines 27 to 42) and raise the file count in `test_every_named_path_exists_and_every_file_is_named` (`tests/skills/test_closeout_protocol.py:3904`) from 12 to 13 in this task, so the file-inventory test is not red between tasks (only that test; the plugin mirror test `tests/commands/test_closeout_command.py:159-175` is red from Task 1 and green again after Task 5; R-08).

Acceptance criteria:
- `settle.sh precedent` on a merged pull request whose issue is closed as completed, with a done verdict from this run, posts exactly one comment holding the marker and a JSON block with every field of `./source.md` section 3.2 (issue number, kind, changed files, tests, pull request number, one-line summary) and prints `PRECEDENT recorded ... how=posted`; the entry represents only a closed issue with a merged pull request.
- It also records after the issue step printed `ISSUE already_final how=already_closed` when the audit step produced a done verdict, which is the case of an issue closed by its own merge; the test uses a fake `gh` whose issue is already CLOSED.
- Each failing check prints its own `PRECEDENT not_written why=<token>` line with exit 0 and posts nothing: `merge_differs`, `not_merged`, `not_closed`, `not_completed`, `no_issue`, `no_proof`, `not_done`, `stale_evidence`, `reopened`, `too_large`, `refused_text`; the three tokens `bad_merge_commit`, `read_failed` and `timeline_unavailable` print `PRECEDENT failed ... why=<token>` instead (R-01); a fixture for each of them (for `read_failed` a failing pull request read, issue read, files read, permission read and comment-page read) proves its token and its status word `failed`, and the `ISSUE` line and the exit code 0 are unchanged in each.
- A fake `gh` whose files read holds one `DELETED` file, one `ADDED` file and one added test shows the deleted path in `deleted` and in neither `files` nor `tests`, and the writer's recorded `gh` calls hold no `git` command. A fake `gh` whose `changedFiles` is above the number of listed files writes `files_truncated` true, and a complete list writes false (R-14).
- A `--what` sentence that names a model falls back to `<k> files changed.` and the entry is still written; a missing `--kind` or `--area` never skips the entry; an issue whose type is not read gives `mode` `unknown` (R-12); a current unclear verdict together with an old Form M marker gives `not_done`; a Form M-only run (a done marker, no `--verdict`, no `--dir`) records the entry (R-10).
- Nothing in the checkout changes: a test compares `git status --porcelain` of a temporary repository before and after a full fake run, and the existing test that forbids label, method-setting and `git` write words in `settle.sh` still passes.
- The `ISSUE`, `TASK`, `AUDIT` and `CHECK` outputs and the `gh issue close` argv are identical with and without the new step.
- Callers kept working: `load_pr` (callers at lines 854 and 928), `verdict_load` (881, 939), `text_refused` (606, 772) and `scan_marker` (727, 788, 870) behave as before.
- The closeout file-inventory test passes with the new template and its Files-table row.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1538
Global constraints: - Closeout never commits, stages, pushes or writes a repository file; the new step only posts a GitHub comment through `gh issue comment` and edits or deletes no comment. Create keeps screening and judging every flagged issue at every depth: Waves 1, 1a and 1b of `src/superclaude/skills/sc-issue-protocol/refs/create.md` and the pins at `tests/skills/test_issue_protocol.py:2163-2201` stay unchanged.
- The issue's create criterion as written (one worker instead of six, skipping the related-issue judge) is not delivered, because it cannot hold with the rule above. The plan delivers the amended form from `./source.md` section 9 (a matching precedent removes the missing-flag chooser and puts the precedent's file and test lists into the body). The pull request for this plan therefore says `Refs`, not `Fixes`, until the owner amends that criterion and the acceptance pair of `./source.md` section 7 has been run by the coordinator (it posts to GitHub and is not part of this plan; Task 14 hands it over). Owner decision 2 of `./source.md` section 9 (a second structured marked comment on a solved issue) does not block the plan: Task 4 names the new comment kind in the closeout Will Do bullet.
- Phase 0 of `./source.md` section 7 (read-only checks of the open items) is folded into the tasks that use each item, because a task that only reads is not allowed: Task 7 records O2, O8 and O12 in `./artifacts/t7-open-items.md`, Task 8 records O4, Task 11 records O10, and Task 13 confirms O5; O3 and O7 keep the fallbacks the source declares (`files_truncated` and the warning path), and O1 is quoted as reported.
- No label, no data file in the repository, no cache, no change to any `src/superclaude/agents/` file, no new `/sc:issue` flag, and no change to `src/superclaude/commands/issue.md`.
- `src/superclaude/commands/closeout.md` must stay exactly 100 lines and free of the string `src/superclaude/`; its Will Do and Will Not Do bullets must equal those of `src/superclaude/skills/sc-closeout-protocol/SKILL.md`.
- Installed primitives never name a `src/superclaude/` path: the new reader is called as `"<skill base>/scripts/precedent_lookup.py"` in `refs/create.md` and `refs/claim.md`.
- Python runs only through `uv run`. After edits under `src/superclaude/`, run `make sync-dev` and `make verify-sync`; the synced copies are generated output that is never edited or staged by hand.
- A summary sentence in an entry never names a model: `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` refuses model names and `settle.sh` falls back to `<k> files changed.`.
- One rule for dropped paths in every file and every output (Tasks 9, 11, 12): a dropped path with the reason `missing` or `not_regular` is listed as `path (reason)`; a dropped path with the reason `unsafe` is counted only (`unsafe <n>`), including in `<D>/issue-body.md`.
Start sha: 09da4eaa2b6ca1a666702ee419422b8c9ff04b64
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-closeout-protocol/SKILL.md b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
index 850b084b0..672a42e94 100644
--- a/src/superclaude/skills/sc-closeout-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
@@ -36,9 +36,10 @@ Every status comes from a table in a script, from the verdict word and the read-
 | `templates/closing-note.md` | rendered by `scripts/settle.sh issue` for a `done` verdict (the note on the issue) |
 | `templates/done-verdict.md` | wave 2 (b): the stub the model copies and fills in |
 | `templates/not-done-note.md` | rendered by `scripts/settle.sh issue` for a `not_done` verdict |
+| `templates/precedent-note.md` | rendered by `scripts/settle.sh precedent`: the marked precedent comment on a solved issue |
 | `templates/result.md` | wave 3: the fixed shape of the printed result block |
 | `scripts/branch-landed.sh` | wave 1: the truth check (adopted from Jay Wedgeworth) |
-| `scripts/settle.sh` | wave 2 and wave 3: the issue, audit, evidence, task, terminal and check steps |
+| `scripts/settle.sh` | wave 2 and wave 3: the issue, audit, precedent, evidence, task, terminal and check steps |
 | `scripts/deny-names.txt` | data read by `scripts/settle.sh`: the names no output may contain |
 
 Every output file starts as a copy of its template (stub first) and is filled in place.
diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
index 9c2481b6d..7e8eba2e1 100755
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
@@ -14,6 +14,8 @@
 # Usage   : settle.sh issue    <PR> [--issue N] [--match M] [--verdict F --dir D] [--what TEXT]
 #           settle.sh evidence <PR> --issue N [--match M]     (prints dir=<path> on its line)
 #           settle.sh audit    <PR> [--issue N] [--match M] [--verdict F --dir D]   (reads only)
+#           settle.sh precedent <PR> --issue N --match M [--verdict F --dir D] [--kind K] [--area A]
+#                                [--what TEXT]   (posts one marked precedent comment on the solved issue)
 #           settle.sh task     <PR> [--issue N] [--issue-done] [--dispatch ID | --title T] [--match M]
 #           settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]   (reads the
 #                                ISSUE, TASK and AUDIT lines on stdin; ends the worker's terminal)
@@ -36,6 +38,11 @@
 #           clear or flagged; "remaining=<k>" ends a flagged line) or "AUDIT escalated ...
 #           why=<token>". It writes nothing; the link word decides no status of the issue
 #           item, and a flagged line only reports.
+#           precedent prints "PRECEDENT <status> n=<N> pr=<P> how=<token>" or "... why=<token>";
+#           the status is recorded, already_present, conflict, not_written or failed, and the exit
+#           code is 0 for every status: a registry failure never changes the ISSUE, TASK or
+#           TERMINAL result. It writes one comment with a marker and a JSON block, and nothing
+#           in the checkout.
 #           terminal prints "TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none>
 #           how=<token>" or "... why=<token>", with " state=<terminalState>" at the end once the
 #           row was read; the status is released, already_gone, not_applicable, kept or failed.
@@ -46,7 +53,8 @@
 # Contract: no stdin read except in check and terminal, no prompt, never prints an
 #           environment value.
 # Writes  : gh issue comment and gh issue close for the issue, the Orca task update and the
-#           Orca terminal release. Nothing else is written to GitHub, and nothing in the checkout.
+#           Orca terminal release. The comments are the closing note, the not-done note and
+#           the precedent comment. Nothing else is written to GitHub, and nothing in the checkout.
 
 set -u -o pipefail
 
@@ -219,6 +227,10 @@ TOKEN_PATTERNS
         printf 'settle: the text holds a closeout marker\n' >&2
         return 0
     fi
+    if grep -qF -e 'sc:precedent' -- "$file"; then
+        printf 'settle: the text holds a precedent marker\n' >&2
+        return 0
+    fi
     if [ -n "$title" ] && grep -qiF -- "$title" "$file"; then
         printf 'settle: the text quotes the pull request title\n' >&2
         return 0
@@ -961,6 +973,181 @@ cmd_audit() {
     issue_out escalated why=no_verdict none
 }
 
+# ---------------------------------------------------------------------------
+# precedent: one marked comment on a solved issue, which /sc:issue reads later
+# (issue 1456). It checks, posts at most one comment and always exits 0, so a
+# registry failure never changes the ISSUE, TASK or TERMINAL result.
+# ---------------------------------------------------------------------------
+
+PREC_AREAS=" cicd command skill agent hook cli core docs tests install other "
+
+precedent_out() {
+    # precedent_out <status> <how=... or why=...>: the one PRECEDENT line; always exit 0.
+    printf 'PRECEDENT %s n=%s pr=%s %s\n' "$1" "${OPT_ISSUE:-none}" "$PR" "$2"
+    exit 0
+}
+
+prec_issue_out() {
+    # The stand-in for issue_out while this step runs: load_pr and read_issue end
+    # through issue_out, which exits 1 on escalated.
+    case "$2" in
+        why=not_merged) precedent_out not_written why=not_merged ;;
+        *) precedent_out failed why=read_failed ;;
+    esac
+}
+
+prec_entry() {
+    # prec_entry <files json> <merge commit> <base> <kind> <mode> <area> <summary> <closed_at>:
+    # prints the entry as sorted JSON (section 3.2 of the design). The files come from one
+    # read of the pull request; a deleted path is listed in deleted and nowhere else.
+    jq -S --arg repo "$GH_REPO" --argjson issue "$OPT_ISSUE" --argjson pr "$PR" \
+        --arg mc "$2" --arg base "$3" --arg kind "$4" --arg mode "$5" --arg area "$6" \
+        --arg summary "$7" --arg closed "$8" --argjson total "$PR_FILES" '
+        def safe: type == "string"
+            and test("^[A-Za-z0-9_][A-Za-z0-9._/-]{0,299}$")
+            and ((split("/") | index("..")) == null)
+            and (test("//") | not)
+            and (startswith(".git/") | not);
+        def istest: test("(^|/)(tests?|__tests__)/") or test("(^|/)test_[^/]*$")
+            or test("_test\\.[a-z]+$") or test("\\.(test|spec)\\.[a-z]+$");
+        (.files // [])[0:100] as $listed
+        | [$listed[] | select((.changeType // "") != "DELETED") | .path | select(safe)] as $files
+        | [$listed[] | select((.changeType // "") == "DELETED") | .path | select(safe)] as $deleted
+        | {v: 1, repo: $repo, issue: $issue, pr: $pr, merge_commit: $mc, base: $base,
+           kind: $kind, mode: $mode, area: $area, files: $files,
+           tests: [$files[] | select(istest)],
+           files_truncated: ($total > ($listed | length)),
+           deleted: $deleted, summary: $summary, closed_at: $closed,
+           other_merged_prs: []}' <<<"$1"
+}
+
+cmd_precedent() {
+    [ $# -ge 1 ] || setfail usage "precedent needs <PR>"
+    parse_pr "$1"
+    shift
+    OPT_ISSUE="" OPT_MATCH="" OPT_VERDICT="" OPT_DIR="" OPT_WHAT="" OPT_KIND="" OPT_AREA=""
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
+            --what) need_value "$1" $#; OPT_WHAT=$2; shift 2 ;;
+            --kind) need_value "$1" $#; OPT_KIND=$2; shift 2 ;;
+            --area) need_value "$1" $#; OPT_AREA=$2; shift 2 ;;
+            *) setfail usage "unknown argument $1" ;;
+        esac
+    done
+    [ -n "$OPT_MATCH" ] || setfail usage "precedent needs --match"
+    ISSUE_N=$OPT_ISSUE
+    # Step 1: the merge. A match that differs, or a pull request that has not merged, ends here.
+    if [ "$OPT_MATCH" = differs ]; then
+        precedent_out not_written why=merge_differs
+    fi
+    [ -n "$OPT_ISSUE" ] && [ "$OPT_ISSUE" -ne "$PR" ] || precedent_out not_written why=no_issue
+    resolve_repo
+    make_work
+    issue_out() { prec_issue_out "$@"; }
+    DONE_MARK="<!-- sc:closeout pr=$PR -->"
+    PREC_MARK="<!-- sc:precedent v1 pr=$PR issue=$OPT_ISSUE -->"
+    load_pr
+    local mc fj
+    mc=$(jq -r '.mergeCommit.oid // ""' <<<"$PRJ")
+    [[ "$mc" =~ ^[0-9a-f]{40}$ ]] || precedent_out failed why=bad_merge_commit
+    fj=$(gh pr view "$PR" --repo "$GH_REPO" --json files,baseRefName </dev/null 2>/dev/null) ||
+        precedent_out failed why=read_failed
+    jq -e 'type == "object"' >/dev/null 2>&1 <<<"$fj" || precedent_out failed why=read_failed
+
+    # Step 2: the issue is closed as completed, and it is the issue of this run.
+    read_issue
+    local state sr
+    state=$(jq -r '.state // ""' <<<"$IV")
+    sr=$(jq -r '.stateReason // ""' <<<"$IV")
+    [ "$state" = CLOSED ] || precedent_out not_written why=not_closed
+    [ "$sr" = COMPLETED ] || precedent_out not_written why=not_completed
+
+    # Step 3: proof that the issue is done, then the reopen check at the proof time.
+    local proof="" proof_at="" ev mt mat
+    if [ -n "$OPT_VERDICT" ] && verdict_load; then
+        case "$V_WORD" in
+            done) proof=V ;;
+            *) precedent_out not_written why=not_done ;;
+        esac
+    fi
+    if [ "$proof" = V ]; then
+        ev="$OPT_DIR/evidence.md"
+        mt=$(stat -c %Y "$ev" 2>/dev/null || stat -f %m "$ev" 2>/dev/null) || mt=""
+        mat=$(jq -rn --arg t "$(jq -r '.mergedAt // ""' <<<"$PRJ")" '$t | fromdateiso8601' 2>/dev/null) || mat=""
+        if ! is_number "$mt" || ! is_number "$mat"; then
+            precedent_out failed why=read_failed
+        fi
+        [ "$mt" -gt "$mat" ] || precedent_out not_written why=stale_evidence
+        proof_at=$(jq -rn --argjson e "$mt" '$e | todate')
+    else
+        scan_marker "$DONE_MARK" "$IV" 1
+        [ "$MARK_STOP" -eq 0 ] || precedent_out failed why=read_failed
+        [ "$MARK_FOUND" -eq 1 ] || precedent_out not_written why=no_proof
+        proof_at=$MARK_AT
+    fi
+    reopen_status "$proof_at"
+    case "$REOPEN_RES" in
+        reopened) precedent_out not_written why=reopened ;;
+        failed) precedent_out failed why=timeline_unavailable ;;
+    esac
+
+    # Step 4: the entry. Missing metadata never skips it.
+    local tj tname mode kind area what summary closed base entry body
+    tj=$(gh issue view "$OPT_ISSUE" --repo "$GH_REPO" --json issueType </dev/null 2>/dev/null) || tj=""
+    tname=$(jq -r '.issueType.name // ""' <<<"$tj" 2>/dev/null) || tname=""
+    case "$tname" in
+        '') mode=unknown ;;
+        [Bb]ug) mode=bug ;;
+        *) mode=feature ;;
+    esac
+    kind=$OPT_KIND
+    [[ "$kind" =~ ^[a-z][a-z0-9-]{1,39}$ ]] || kind=uncategorized
+    area=$OPT_AREA
+    case "$PREC_AREAS" in
+        *" $area "*) [ -n "$area" ] || area=other ;;
+        *) area=other ;;
+    esac
+    what=$(printf '%s' "$OPT_WHAT" | tr '\r\n' '  ')
+    printf '%s\n' "$what" >"$WORK/what.txt"
+    if [ -z "$what" ] || text_refused "$WORK/what.txt" "$PR_TITLE"; then
+        what="$PR_FILES files changed."
+    fi
+    summary=$(printf '%s' "$what" | awk '{n = (NF > 25) ? 25 : NF; out = $1; for (i = 2; i <= n; i++) out = out " " $i; print out}')
+    closed=${proof_at%%T*}
+    [[ "$closed" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || closed=$(jq -r '(.mergedAt // "") | split("T")[0]' <<<"$PRJ")
+    base=$(jq -r '.baseRefName // ""' <<<"$fj")
+    [[ "$base" =~ ^[A-Za-z0-9._/-]{1,100}$ ]] || base=unknown
+    entry=$(prec_entry "$fj" "$mc" "$base" "$kind" "$mode" "$area" "$summary" "$closed") ||
+        precedent_out failed why=read_failed
+    body=$(render "$TEMPLATES_DIR/precedent-note.md" "PR=$PR" "ISSUE=$OPT_ISSUE" "PAYLOAD=$entry") ||
+        precedent_out failed why=note_failed
+    [ "$(printf '%s' "$body" | wc -c)" -le 49152 ] || precedent_out not_written why=too_large
+    printf '%s\n' "$body" | grep -vF -e 'sc:precedent' >"$WORK/note.txt" || true
+    if text_refused "$WORK/note.txt" ""; then
+        precedent_out not_written why=refused_text
+    fi
+
+    # Step 5: post it once and read it back.
+    if ! gh issue comment "$OPT_ISSUE" --repo "$GH_REPO" --body "$body" </dev/null >/dev/null 2>"$WORK/post.err"; then
+        precedent_out failed why=note_failed
+    fi
+    IV=$(gh issue view "$OPT_ISSUE" --repo "$GH_REPO" --json state,stateReason,comments </dev/null 2>/dev/null) ||
+        precedent_out failed why=note_failed
+    scan_marker "$PREC_MARK" "$IV" 0
+    [ "$MARK_FOUND" -eq 1 ] || precedent_out failed why=note_failed
+    precedent_out recorded how=posted
+}
+
 # ---------------------------------------------------------------------------
 # evidence (section 5.2 step 4, "The evidence, read by a script")
 # ---------------------------------------------------------------------------
@@ -1547,6 +1734,7 @@ shift
 case "$sub" in
     issue) cmd_issue "$@" ;;
     audit) cmd_audit "$@" ;;
+    precedent) cmd_precedent "$@" ;;
     evidence) cmd_evidence "$@" ;;
     task) cmd_task "$@" ;;
     terminal) cmd_terminal "$@" ;;
diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index bb7f8fcb0..d71c947a9 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -84,7 +84,7 @@ PR_FIELDS = {
     "headRefName", "headRefOid", "commits", "url", "body", "title", "files",
     "changedFiles", "closingIssuesReferences", "statusCheckRollup",
 }
-ISSUE_FIELDS = {"state", "stateReason", "comments", "title", "body"}
+ISSUE_FIELDS = {"state", "stateReason", "comments", "title", "body", "issueType"}
 
 
 def save():
@@ -3975,7 +3975,7 @@ def test_every_named_path_exists_and_every_file_is_named() -> None:
         for pattern in ("refs/*.md", "templates/*.md", "scripts/*.sh", "scripts/*.txt")
         for p in SKILL_DIR.glob(pattern)
     } | {"LICENSE", "PROVENANCE.md"}
-    assert len(on_disk) == 12
+    assert len(on_disk) == 13
     assert sorted(n for n in named if not (SKILL_DIR / n).is_file()) == []
     assert sorted(on_disk - named) == []
     # Nothing else lives in the folder, so the globs miss no file.
@@ -6117,3 +6117,402 @@ def test_the_scheduled_tasks_lock_is_never_whitelisted_by_name(
     script.accept_generated_claude_state(str(tmp_path), state)  # the real /proc: alive
     assert state.ignored_unknown == [".claude/scheduled_tasks.lock"]
     assert state.ignored_generated == []
+
+
+# ---------------------------------------------------------------------------
+# settle.sh precedent: the marked comment on a solved issue (issue 1456, Task 2)
+# ---------------------------------------------------------------------------
+
+PREC_MARKER = f"<!-- sc:precedent v1 pr={PR_N} issue={ISSUE_N} -->"
+EPOCH_OLD = 1793491200  # 2026-11-01T00:00:00Z, before the merge of the shared world
+
+
+def prec_world(s: Scratch, **kwargs: object) -> None:
+    kwargs.setdefault("state", "CLOSED")
+    make_world(s, **kwargs)  # type: ignore[arg-type]
+
+
+def run_precedent(
+    s: Scratch,
+    *args: str,
+    verdict: Path | None = None,
+    directory: Path | None = None,
+    what: str | None = None,
+    match: str = "same",
+    issue: bool = True,
+) -> Result:
+    argv = [str(PR_N)]
+    if issue:
+        argv += ["--issue", str(ISSUE_N)]
+    argv += ["--match", match, *args]
+    if verdict is not None:
+        argv += ["--verdict", str(verdict)]
+    if directory is not None:
+        argv += ["--dir", str(directory)]
+    if what is not None:
+        argv += ["--what", what]
+    return s.run(SETTLE, "precedent", *argv)
+
+
+def prec_done(
+    s: Scratch,
+    *args: str,
+    what: str | None = None,
+    text: str | None = None,
+    cite: str = "a.py",
+    rules: list[dict] | None = None,
+) -> Result:
+    """The real evidence step, a verdict file, then the precedent step."""
+    directory = get_evidence(s)
+    criteria = [f"- [done_when] The widget works | delivered | PR #34: {cite}"]
+    path = write_verdict(directory, text or verdict_text(criteria=criteria))
+    if rules is not None:
+        s.load_state()["rules"] = rules
+        s.save_state()
+    return run_precedent(s, *args, verdict=path, directory=directory, what=what)
+
+
+def prec_entries(s: Scratch) -> list[dict]:
+    found = []
+    for item in comments_of(s):
+        if PREC_MARKER in item["body"]:
+            block = re.search(r"```json\n(.*?)\n```", item["body"], re.S)
+            assert block, item["body"]
+            found.append(json.loads(block.group(1)))
+    return found
+
+
+def expect_prec(
+    s: Scratch, res: Result, status: str, key: str, token: str, *, posted: int = 0
+) -> None:
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.line.split()[:2] == ["PRECEDENT", status], (res.line, res.stderr)
+    assert fields(res.line)[key] == token, res.line
+    assert fields(res.line)["pr"] == str(PR_N)
+    assert len(prec_entries(s)) == posted
+    assert [tuple(c[:2]) for c in writes(s)] == [("issue", "comment")] * posted
+
+
+def test_precedent_posts_one_comment_with_the_marker_and_every_field(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch, files=("src/a.py", "tests/test_a.py"))
+    scratch.state["issues"]["12"]["issueType"] = {"name": "Bug"}
+    scratch.save_state()
+    res = prec_done(
+        scratch,
+        "--kind",
+        "model-swap",
+        "--area",
+        "skill",
+        what="Moved the widget to the new engine.",
+        cite="src/a.py",
+    )
+    expect_prec(scratch, res, "recorded", "how", "posted", posted=1)
+    assert fields(res.line)["n"] == str(ISSUE_N)
+    (entry,) = prec_entries(scratch)
+    closed = entry.pop("closed_at")
+    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", closed)
+    assert entry == {
+        "v": 1,
+        "repo": REPO_SLUG,
+        "issue": ISSUE_N,
+        "pr": PR_N,
+        "merge_commit": MERGE_SHA,
+        "base": "main",
+        "kind": "model-swap",
+        "mode": "bug",
+        "area": "skill",
+        "files": ["src/a.py", "tests/test_a.py"],
+        "tests": ["tests/test_a.py"],
+        "files_truncated": False,
+        "deleted": [],
+        "summary": "Moved the widget to the new engine.",
+        "other_merged_prs": [],
+    }
+    body = comments_of(scratch)[-1]["body"]
+    assert body.startswith("## In plain words")
+    assert body.rstrip().endswith("<!-- /sc:precedent -->")
+
+
+def test_precedent_records_after_the_issue_step_found_the_issue_already_closed(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch)
+    directory = get_evidence(scratch)
+    path = write_verdict(directory, verdict_text())
+    issue = run_issue(scratch, verdict=path, directory=directory)
+    _expect_line(issue, "ISSUE", 0, how="already_closed")
+    assert issue.line.split()[1] == "already_final"
+    res = run_precedent(scratch, verdict=path, directory=directory)
+    expect_prec(scratch, res, "recorded", "how", "posted", posted=1)
+    assert [c for c in writes(scratch) if c[1] == "close"] == []
+
+
+def test_precedent_with_only_a_done_marker_records_the_entry(scratch: Scratch) -> None:
+    prec_world(scratch, comments=[comment(DONE)])
+    res = run_precedent(scratch)
+    expect_prec(scratch, res, "recorded", "how", "posted", posted=1)
+
+
+def test_precedent_gives_way_to_a_current_unclear_verdict_over_an_old_marker(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch, comments=[comment(DONE)])
+    res = prec_done(scratch, text=UNCLEAR_TEXT)
+    expect_prec(scratch, res, "not_written", "why", "not_done")
+    scratch.clear_calls()
+    res = prec_done(scratch, text=NOT_DONE_TEXT)
+    expect_prec(scratch, res, "not_written", "why", "not_done")
+
+
+def test_precedent_merge_differs_reads_nothing(scratch: Scratch) -> None:
+    prec_world(scratch)
+    res = run_precedent(scratch, match="differs")
+    expect_prec(scratch, res, "not_written", "why", "merge_differs")
+    assert scratch.gh_calls() == []
+
+
+def test_precedent_refuses_a_pull_request_that_has_not_merged(scratch: Scratch) -> None:
+    prec_world(scratch)
+    scratch.state["prs"]["34"]["mergedAt"] = None
+    scratch.save_state()
+    res = run_precedent(scratch)
+    expect_prec(scratch, res, "not_written", "why", "not_merged")
+
+
+@pytest.mark.parametrize(
+    ("mutate", "token"),
+    [
+        (lambda s: s.state["issues"]["12"].update(state="OPEN"), "not_closed"),
+        (
+            lambda s: s.state["issues"]["12"].update(stateReason="NOT_PLANNED"),
+            "not_completed",
+        ),
+    ],
+    ids=["not_closed", "not_completed"],
+)
+def test_precedent_refuses_an_issue_that_is_not_closed_as_completed(
+    scratch: Scratch, mutate: object, token: str
+) -> None:
+    prec_world(scratch, comments=[comment(DONE)])
+    mutate(scratch)  # type: ignore[operator]
+    scratch.save_state()
+    expect_prec(scratch, run_precedent(scratch), "not_written", "why", token)
+
+
+def test_precedent_needs_the_issue_of_this_run(scratch: Scratch) -> None:
+    prec_world(scratch, comments=[comment(DONE)])
+    res = run_precedent(scratch, issue=False)
+    expect_prec(scratch, res, "not_written", "why", "no_issue")
+    assert res.line.split()[2] == "n=none"
+    res = scratch.run(
+        SETTLE, "precedent", str(PR_N), "--issue", str(PR_N), "--match", "same"
+    )
+    expect_prec(scratch, res, "not_written", "why", "no_issue")
+
+
+def test_precedent_without_a_verdict_or_a_marker_has_no_proof(scratch: Scratch) -> None:
+    prec_world(scratch)
+    expect_prec(scratch, run_precedent(scratch), "not_written", "why", "no_proof")
+
+
+def test_precedent_refuses_evidence_older_than_the_merge(scratch: Scratch) -> None:
+    prec_world(scratch)
+    directory = get_evidence(scratch)
+    path = write_verdict(directory, verdict_text())
+    os.utime(directory / "evidence.md", (EPOCH_OLD, EPOCH_OLD))
+    res = run_precedent(scratch, verdict=path, directory=directory)
+    expect_prec(scratch, res, "not_written", "why", "stale_evidence")
+
+
+@pytest.mark.parametrize("form", ["verdict", "marker"])
+def test_precedent_refuses_an_issue_reopened_after_the_proof(
+    scratch: Scratch, form: str
+) -> None:
+    late = {"event": "reopened", "created_at": "2099-01-01T00:00:00Z"}
+    if form == "verdict":
+        prec_world(scratch, timeline=[CLOSED_EVENT, late])
+        res = prec_done(scratch)
+    else:
+        prec_world(
+            scratch, comments=[comment(DONE)], timeline=[CLOSED_EVENT, REOPENED_EVENT]
+        )
+        res = run_precedent(scratch)
+    expect_prec(scratch, res, "not_written", "why", "reopened")
+
+
+def test_precedent_reports_an_unreadable_timeline_as_failed(scratch: Scratch) -> None:
+    prec_world(scratch)
+    rule = {"match": "--paginate", "exit": 1, "stderr": "HTTP 502"}
+    res = prec_done(scratch, rules=[rule])
+    expect_prec(scratch, res, "failed", "why", "timeline_unavailable")
+
+
+@pytest.mark.parametrize("oid", [None, "abc", "g" * 40, "A" * 40])
+def test_precedent_refuses_a_merge_commit_that_is_not_40_hex(
+    scratch: Scratch, oid: str | None
+) -> None:
+    prec_world(scratch, comments=[comment(DONE)])
+    scratch.state["prs"]["34"]["mergeCommit"] = {"oid": oid} if oid else None
+    scratch.save_state()
+    expect_prec(scratch, run_precedent(scratch), "failed", "why", "bad_merge_commit")
+
+
+@pytest.mark.parametrize(
+    "rule",
+    [
+        {"match": "closingIssuesReferences", "exit": 1, "stderr": "HTTP 502"},
+        {"match": "--json files,baseRefName", "exit": 1, "stderr": "HTTP 502"},
+        {"match": "--json files,baseRefName", "exit": 0, "stdout": "not json\n"},
+        {"match": "state,stateReason,comments", "exit": 1, "stderr": "HTTP 502"},
+        {"match": "collaborators/maint/permission", "exit": 1, "stderr": "HTTP 502"},
+    ],
+    ids=["pull-request", "files", "files-not-json", "issue", "permission"],
+)
+def test_precedent_reports_a_failed_read_as_failed(
+    scratch: Scratch, rule: dict
+) -> None:
+    prec_world(scratch, comments=[comment(DONE)])
+    scratch.state["rules"] = [rule]
+    scratch.save_state()
+    expect_prec(scratch, run_precedent(scratch), "failed", "why", "read_failed")
+
+
+def test_precedent_lists_deleted_added_and_test_paths_without_a_git_command(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch)
+    scratch.state["prs"]["34"]["files"] = [
+        {"path": "src/keep.py", "changeType": "MODIFIED"},
+        {"path": "src/gone.py", "changeType": "DELETED"},
+        {"path": "tests/test_new.py", "changeType": "ADDED"},
+        {"path": "../escape.py", "changeType": "ADDED"},
+        {"path": "src/gone2.py", "changeType": "DELETED"},
+    ]
+    scratch.state["prs"]["34"]["changedFiles"] = 5
+    scratch.save_state()
+    res = prec_done(scratch, cite="src/keep.py")
+    expect_prec(scratch, res, "recorded", "how", "posted", posted=1)
+    (entry,) = prec_entries(scratch)
+    assert entry["files"] == ["src/keep.py", "tests/test_new.py"]
+    assert entry["tests"] == ["tests/test_new.py"]
+    assert entry["deleted"] == ["src/gone.py", "src/gone2.py"]
+    assert entry["files_truncated"] is False
+    assert {c[0] for c in scratch.git_calls()} <= {"remote"}
+    assert not [c for c in scratch.gh_calls() if c[0] == "git"]
+
+
+def test_precedent_marks_a_files_list_shorter_than_the_pull_request(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch)
+    scratch.state["prs"]["34"]["changedFiles"] = 150
+    scratch.save_state()
+    expect_prec(scratch, prec_done(scratch), "recorded", "how", "posted", posted=1)
+    assert prec_entries(scratch)[0]["files_truncated"] is True
+
+
+def test_precedent_defaults_missing_metadata_and_never_names_a_model(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch)
+    res = prec_done(scratch, what="Swapped the opus model for the new one.")
+    expect_prec(scratch, res, "recorded", "how", "posted", posted=1)
+    (entry,) = prec_entries(scratch)
+    assert entry["summary"] == "2 files changed."
+    assert (entry["kind"], entry["area"], entry["mode"]) == (
+        "uncategorized",
+        "other",
+        "unknown",
+    )
+
+
+@pytest.mark.parametrize(
+    ("kind", "area", "typed", "want"),
+    [
+        ("Bad Kind", "weird", {"name": "Task"}, ("uncategorized", "other", "feature")),
+        ("a", "docs", None, ("uncategorized", "docs", "unknown")),
+        ("model-swap", "cicd", {"name": "Bug"}, ("model-swap", "cicd", "bug")),
+    ],
+)
+def test_precedent_normalises_kind_area_and_mode(
+    scratch: Scratch,
+    kind: str,
+    area: str,
+    typed: dict | None,
+    want: tuple[str, str, str],
+) -> None:
+    prec_world(scratch)
+    scratch.state["issues"]["12"]["issueType"] = typed
+    scratch.save_state()
+    res = prec_done(scratch, "--kind", kind, "--area", area)
+    expect_prec(scratch, res, "recorded", "how", "posted", posted=1)
+    (entry,) = prec_entries(scratch)
+    assert (entry["kind"], entry["area"], entry["mode"]) == want
+
+
+def test_precedent_cuts_a_long_sentence_and_refuses_the_marker_text(
+    scratch: Scratch,
+) -> None:
+    prec_world(scratch)
+    words = " ".join(f"w{i}" for i in range(40))
+    expect_prec(
+        scratch,
+        prec_done(scratch, what=words),
+        "recorded",
+        "how",
+        "posted",
+        posted=1,
+    )
+    assert prec_entries(scratch)[0]["summary"] == " ".join(f"w{i}" for i in range(25))
+
+
+def test_precedent_sentence_with_the_marker_text_falls_back(scratch: Scratch) -> None:
+    prec_world(scratch)
+    res = prec_done(scratch, what="see sc:precedent for details")
+    expect_prec(scratch, res, "recorded", "how", "posted", posted=1)
+    assert prec_entries(scratch)[0]["summary"] == "2 files changed."
+
+
+def test_precedent_refuses_a_comment_over_48_kib(scratch: Scratch) -> None:
+    names = tuple(f"tests/{'x' * 280}{i:03d}.py" for i in range(100))
+    prec_world(scratch, files=names)
+    res = prec_done(scratch, cite=names[0])
+    expect_prec(scratch, res, "not_written", "why", "too_large")
+
+
+def test_precedent_refuses_a_comment_with_secret_like_text(scratch: Scratch) -> None:
+    token = "gh" + "p_" + "A" * 36
+    prec_world(scratch, files=("a.py", f"docs/{token}.md"))
+    res = prec_done(scratch)
+    expect_prec(scratch, res, "not_written", "why", "refused_text")
+
+
+def test_precedent_leaves_the_checkout_and_the_issue_result_unchanged(
+    scratch: Scratch,
+) -> None:
+    scratch.ensure_repos()
+    prec_world(scratch, state="OPEN")
+    before = scratch.git(scratch.work, "status", "--porcelain")
+    directory = get_evidence(scratch)
+    path = write_verdict(directory, verdict_text())
+    issue = run_issue(scratch, verdict=path, directory=directory)
+    _expect_line(issue, "ISSUE", 0, how="closed_now")
+    assert issue.line.split()[1] == "settled"
+    res = run_precedent(scratch, verdict=path, directory=directory)
+    assert res.code == 0 and res.line.split()[:2] == ["PRECEDENT", "recorded"]
+    assert len(prec_entries(scratch)) == 1
+    assert scratch.git(scratch.work, "status", "--porcelain") == before
+    # The closing note, the close and the precedent comment: nothing else is written.
+    assert [tuple(c[:2]) for c in writes(scratch)] == [
+        ("issue", "comment"),
+        ("issue", "close"),
+        ("issue", "comment"),
+    ]
+
+
+def test_precedent_script_holds_no_label_or_git_write_word() -> None:
+    body = _fn_body(SETTLE.read_text(encoding="utf-8"), "cmd_precedent")
+    for word in ("label", "--method", "git push", "git commit", "gh issue reopen"):
+        assert word not in body, word

--- new untracked file src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md (full contents) ---
<!-- slots: {{PR}} {{ISSUE}} {{PAYLOAD}} -->
## In plain words

Background: Pull request {{PR}} was merged and this issue was closed as completed. This comment records which files and tests the fix touched, so a later request of the same kind can start from them.
What each answer does: No answer needed.
Risks: The record is only a starting point and can be out of date; a reader checks every path against the current tree before using it.

<!-- sc:precedent v1 pr={{PR}} issue={{ISSUE}} -->
```json
{{PAYLOAD}}
```
<!-- /sc:precedent -->


Codegraph context
index_state: fresh
checked_at: 2026-12-22T22:46:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1456
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1456
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep, word-boundary, then Read of each site): text_refused is called by verdict_load, write_done and the new cmd_precedent; its signature is unchanged and it gains one refusal (text holding sc:precedent), so the closing-note and verdict flows differ only for text that holds that string. load_pr and read_issue are unchanged and are reached from cmd_precedent through a stand-in issue_out defined inside cmd_precedent; their other callers (cmd_issue, cmd_audit) never run it. scan_marker, verdict_load, perm_lookup and reopen_status keep their signatures. The dispatcher gains one case. The plugin copy under plugins/superclaude/skills/sc-closeout-protocol/ is generated by a later task and is not part of this diff.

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
