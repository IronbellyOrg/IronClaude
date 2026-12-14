e84b10d1d5e6d0e607d999940a0aebfcf2e0d7a2
Review one task for spec compliance.

Task brief: T2 of the plan .dev/tasks/to-do/TASK-WF-remediationSourc-20261211-015109/TASK-WF-remediationSourc-20261211-015109.md (read from the plan; AC ids T2.AC1, T2.AC2, ... in the order of the 'Acceptance criteria:' bullets). The task text and its acceptance criteria follow verbatim.

## Task 2: Remove other tabs that hold the same session with one grep

Depends on: Task 1

In orca_tab_session, after the own file is written, remove every other tab file whose first line equals the session id, using one process over all tab files: grep -lxF -- "$session" over the files of the tabs folder, then rm -f of each hit except the own file. The comparison must be exact (no partial match) and must tolerate an empty or missing result. This keeps the rule in the function comment: a session belongs to one tab, so two tabs never reopen it.

Acceptance criteria:
- With a second tab file in the tabs folder whose first line is the same session id, a run of ccsession --orca-tab-session for the own pane removes that second file and keeps the own file.
- A tab file whose session id differs, even by one character or because the id is a prefix of the other, is kept.
- The scan starts one grep process, not one process per tab file (the function contains no per-file head or session_saved call for duplicate detection).


Global constraints (plan section Constraints):

- The only product files that change are src/superclaude/skills/ccsession-tag/ccsession (the function orca_tab_session and one new helper beside it) and tests/unit/test_ccsession_tag.py.
- The tab file format stays three lines: session id, launch folder, terminal handle. The functions session_saved and orca_tab_reopen are not changed.
- The repo copy under src/superclaude/ is the source of truth. The installed copy under the home folder is not edited by hand, and nothing under .claude/ is staged.
- The hooks run orca_tab_session under a 5 second limit, so every scan inside it is one process for all tab files, never one process per file.

Start sha: e84b10d1d5e6d0e607d999940a0aebfcf2e0d7a2
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/skills/ccsession-tag/ccsession b/src/superclaude/skills/ccsession-tag/ccsession
index 311fa1ac1..61b978612 100755
--- a/src/superclaude/skills/ccsession-tag/ccsession
+++ b/src/superclaude/skills/ccsession-tag/ccsession
@@ -765,6 +765,14 @@ orca_tab_session() {
   # (5 seconds), and a run cut short after this point still leaves the record.
   f=$(mktemp "$ORCA_TABS_DIR/.ccsession-tab.XXXXXX") &&
     printf '%s\n' "$want" > "$f" && mv -f "$f" "$file" || { rm -f "$f"; status=1; }
+  if [ "$status" = 0 ]; then
+    # A session belongs to one tab: every other tab file that holds it goes. One
+    # grep reads all the files (a process per file would not fit the time limit);
+    # the folder and handle lines never equal a session id, so -x on any line is
+    # the same as -x on the first.
+    grep -lxF -- "$session" "$ORCA_TABS_DIR"/* 2>/dev/null |
+      while IFS= read -r f; do [ "$f" = "$file" ] || rm -f "$f"; done
+  fi
   exec 9>&-  # releases the lock
   return "$status"
 }
```
Codegraph context: the code graph does not index bash, so call codegraph only when index_state: fresh, never to widen scope, and expect no rows. Dependents of the changed function orca_tab_session, found with Grep on the floor: one caller, the --orca-tab-session dispatch at src/superclaude/skills/ccsession-tag/ccsession (search for `orca_tab_session "`); the hooks src/superclaude/skills/ccsession-tag/hooks/session-name.sh call that flag. session_saved is called at four other places and is not changed.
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
