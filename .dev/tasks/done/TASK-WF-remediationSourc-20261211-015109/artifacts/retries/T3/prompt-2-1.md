6b05aad5d15a8dc49f665e42ed0705a7f39acf01
Review one task for spec compliance.

Task brief: T3 of the plan .dev/tasks/to-do/TASK-WF-remediationSourc-20261211-015109/TASK-WF-remediationSourc-20261211-015109.md (read from the plan; AC ids T3.AC1, T3.AC2, ... in the order of the 'Acceptance criteria:' bullets). The task text and its acceptance criteria follow verbatim.

## Task 3: Add a throttled one-pass prune of tab files whose session has no transcript

Depends on: Task 1

In src/superclaude/skills/ccsession-tag/ccsession add one helper next to orca_tab_session and call it from orca_tab_session after Task 2's removal, still under the lock. The helper runs at most once per 10 minutes: a stamp file (a dot-named file in the tabs folder, so the tab glob skips it) is checked with find -mmin and touched when the prune runs. When it runs it does one pass: list the transcript ids with one listing of the projects folder (the PROJECTS_DIR variable, files named after the session id with the .jsonl suffix), list each tab file's first line in one process (awk or head -q -n1), and remove the tab files whose id is missing from the transcript ids. It never removes the own file and never removes a tab file modified in the last 10 minutes, because a new session's transcript may not exist yet at the time its hook runs. The helper uses no associative arrays (macOS ships bash 3.2) and starts no process per tab file.

Acceptance criteria:
- With a tab file older than 10 minutes whose session has no transcript under the projects folder, a run removes that tab file; with the same file younger than 10 minutes it is kept.
- A second run within 10 minutes does not scan again: a dead entry added after the first run is still there after the second run, and the stamp file exists in the tabs folder.
- With a tab map of 1500 entries and 700 project folders, ccsession --orca-tab-session finishes in well under the 5 second hook limit (the target on the test machine is under 1 second) and the own tab file exists.


Global constraints (plan section Constraints):

- The only product files that change are src/superclaude/skills/ccsession-tag/ccsession (the function orca_tab_session and one new helper beside it) and tests/unit/test_ccsession_tag.py.
- The tab file format stays three lines: session id, launch folder, terminal handle. The functions session_saved and orca_tab_reopen are not changed.
- The repo copy under src/superclaude/ is the source of truth. The installed copy under the home folder is not edited by hand, and nothing under .claude/ is staged.
- The hooks run orca_tab_session under a 5 second limit, so every scan inside it is one process for all tab files, never one process per file.

Start sha: 6b05aad5d15a8dc49f665e42ed0705a7f39acf01
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/skills/ccsession-tag/ccsession b/src/superclaude/skills/ccsession-tag/ccsession
index 6c64d95ac..ff9e9ca48 100755
--- a/src/superclaude/skills/ccsession-tag/ccsession
+++ b/src/superclaude/skills/ccsession-tag/ccsession
@@ -741,13 +741,40 @@ orca_tab_file() {
   printf '%s/%s' "$ORCA_TABS_DIR" "${ORCA_PANE_KEY//:/+}"
 }
 
+orca_tab_prune() {
+  # <own tab file>: forget the tabs whose conversation no longer exists. The
+  # caller holds the tab lock. The pass reads every tab file, so it runs at most
+  # once in 10 minutes (the time of the dot-named .pruned file), and it never
+  # judges a tab file younger than that or the own one: a new session's transcript
+  # may not exist yet when its hook runs. Each scan is one process for all files.
+  local own="$1" stamp="$ORCA_TABS_DIR/.pruned" ids line dead=()
+  [ -z "$(find "$stamp" -mmin -10 2>/dev/null)" ] || return 0
+  : > "$stamp" || return 0
+  ids=$(mktemp "$ORCA_TABS_DIR/.ccsession-tab.XXXXXX") || return 0
+  # The id of every saved conversation, from one listing. An empty or failed
+  # listing means "cannot tell", never "every conversation is gone".
+  find -L "$PROJECTS_DIR" -mindepth 2 -maxdepth 2 -name '*.jsonl' -print 2>/dev/null |
+    sed 's#.*/##; s#\.jsonl$##' > "$ids" || true
+  if [ -s "$ids" ]; then
+    while IFS= read -r line; do dead+=("$line"); done < <(
+      find "$ORCA_TABS_DIR" -maxdepth 1 -type f ! -name '.*' -mmin +10 \
+        -exec awk 'FNR == 1 { print FILENAME "\t" $0 }' {} + 2>/dev/null |
+        awk -F '\t' -v ids="$ids" -v own="$own" '
+          BEGIN { while ((getline line < ids) > 0) seen[line] = 1 }
+          $1 != own && !($2 in seen) { print $1 }')
+    # One rm for all of them (a process per file would not fit the time limit).
+    [ "${#dead[@]}" -eq 0 ] || rm -f -- "${dead[@]}"
+  fi
+  rm -f "$ids"
+}
+
 orca_tab_session() {
   # ccsession --orca-tab-session <session id>: this Orca tab runs the session,
   # launched in the current folder. The hooks run it at each session start and
   # prompt, so /clear and /resume inside Claude Code move it along. A session
   # belongs to one tab: its id is taken off every other tab, so two tabs never
   # reopen it, and tabs whose conversation no longer exists are forgotten.
-  local session="$1" file want folder f other status=0
+  local session="$1" file want folder f dup=() status=0
   case "$session" in
     '' | *[!A-Za-z0-9_-]*) return 2 ;;
   esac
@@ -770,8 +797,10 @@ orca_tab_session() {
     # grep reads all the files (a process per file would not fit the time limit);
     # the other two lines are a folder and a terminal handle (term_<id>), neither
     # of which is a session id, so -x on any line is the same as -x on the first.
-    grep -lxF -- "$session" "$ORCA_TABS_DIR"/* 2>/dev/null |
-      while IFS= read -r f; do [ "$f" = "$file" ] || rm -f "$f"; done
+    while IFS= read -r f; do [ "$f" = "$file" ] || dup+=("$f"); done < <(
+      grep -lxF -- "$session" "$ORCA_TABS_DIR"/* 2>/dev/null)
+    [ "${#dup[@]}" -eq 0 ] || rm -f -- "${dup[@]}"
+    orca_tab_prune "$file"
   fi
   exec 9>&-  # releases the lock
   return "$status"
```
Codegraph context: the code graph does not index bash, so call codegraph only when index_state: fresh, never to widen scope, and expect no rows. Dependents of the changed function orca_tab_session, found with Grep on the floor: one caller, the --orca-tab-session dispatch at src/superclaude/skills/ccsession-tag/ccsession (search for `orca_tab_session "`); the hooks src/superclaude/skills/ccsession-tag/hooks/session-name.sh call that flag. session_saved is called at four other places and is not changed.
Delta diff from the previous reviewed tree (empty on the first review):
```diff
diff --git a/src/superclaude/skills/ccsession-tag/ccsession b/src/superclaude/skills/ccsession-tag/ccsession
index 4b540d456..ff9e9ca48 100755
--- a/src/superclaude/skills/ccsession-tag/ccsession
+++ b/src/superclaude/skills/ccsession-tag/ccsession
@@ -747,7 +747,7 @@ orca_tab_prune() {
   # once in 10 minutes (the time of the dot-named .pruned file), and it never
   # judges a tab file younger than that or the own one: a new session's transcript
   # may not exist yet when its hook runs. Each scan is one process for all files.
-  local own="$1" stamp="$ORCA_TABS_DIR/.pruned" ids dead
+  local own="$1" stamp="$ORCA_TABS_DIR/.pruned" ids line dead=()
   [ -z "$(find "$stamp" -mmin -10 2>/dev/null)" ] || return 0
   : > "$stamp" || return 0
   ids=$(mktemp "$ORCA_TABS_DIR/.ccsession-tab.XXXXXX") || return 0
@@ -756,12 +756,14 @@ orca_tab_prune() {
   find -L "$PROJECTS_DIR" -mindepth 2 -maxdepth 2 -name '*.jsonl' -print 2>/dev/null |
     sed 's#.*/##; s#\.jsonl$##' > "$ids" || true
   if [ -s "$ids" ]; then
-    find "$ORCA_TABS_DIR" -maxdepth 1 -type f ! -name '.*' -mmin +10 \
-      -exec awk 'FNR == 1 { print FILENAME "\t" $0 }' {} + 2>/dev/null |
-      awk -F '\t' -v ids="$ids" -v own="$own" '
-        BEGIN { while ((getline line < ids) > 0) seen[line] = 1 }
-        $1 != own && !($2 in seen) { print $1 }' |
-      while IFS= read -r dead; do rm -f "$dead"; done
+    while IFS= read -r line; do dead+=("$line"); done < <(
+      find "$ORCA_TABS_DIR" -maxdepth 1 -type f ! -name '.*' -mmin +10 \
+        -exec awk 'FNR == 1 { print FILENAME "\t" $0 }' {} + 2>/dev/null |
+        awk -F '\t' -v ids="$ids" -v own="$own" '
+          BEGIN { while ((getline line < ids) > 0) seen[line] = 1 }
+          $1 != own && !($2 in seen) { print $1 }')
+    # One rm for all of them (a process per file would not fit the time limit).
+    [ "${#dead[@]}" -eq 0 ] || rm -f -- "${dead[@]}"
   fi
   rm -f "$ids"
 }
@@ -772,7 +774,7 @@ orca_tab_session() {
   # prompt, so /clear and /resume inside Claude Code move it along. A session
   # belongs to one tab: its id is taken off every other tab, so two tabs never
   # reopen it, and tabs whose conversation no longer exists are forgotten.
-  local session="$1" file want folder f status=0
+  local session="$1" file want folder f dup=() status=0
   case "$session" in
     '' | *[!A-Za-z0-9_-]*) return 2 ;;
   esac
@@ -795,8 +797,9 @@ orca_tab_session() {
     # grep reads all the files (a process per file would not fit the time limit);
     # the other two lines are a folder and a terminal handle (term_<id>), neither
     # of which is a session id, so -x on any line is the same as -x on the first.
-    grep -lxF -- "$session" "$ORCA_TABS_DIR"/* 2>/dev/null |
-      while IFS= read -r f; do [ "$f" = "$file" ] || rm -f "$f"; done
+    while IFS= read -r f; do [ "$f" = "$file" ] || dup+=("$f"); done < <(
+      grep -lxF -- "$session" "$ORCA_TABS_DIR"/* 2>/dev/null)
+    [ "${#dup[@]}" -eq 0 ] || rm -f -- "${dup[@]}"
     orca_tab_prune "$file"
   fi
   exec 9>&-  # releases the lock
```
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/ccsession-tag/ccsession:764 anchor="starts no process per tab file" chk=n,n,n,y family=per-file-process fix=replace the per-file rm loop with one rm for all dead files covers="The helper uses no associative arrays (macOS ships bash 3.2) and starts no process per tab file" first=A1 origin=new: the while loop starts one rm process per dead tab file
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
