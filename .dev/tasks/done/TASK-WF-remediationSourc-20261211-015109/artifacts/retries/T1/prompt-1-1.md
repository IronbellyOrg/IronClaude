b53cc605c9cb5619f37d54ef1e30d0966a0fa778
Review one task for spec compliance.

Task brief: T1 of the plan .dev/tasks/to-do/TASK-WF-remediationSourc-20261211-015109/TASK-WF-remediationSourc-20261211-015109.md (read from the plan; AC ids T1.AC1, T1.AC2, ... in the order of the 'Acceptance criteria:' bullets). The task text and its acceptance criteria follow verbatim.

## Task 1: Write the own tab file first in orca_tab_session

In src/superclaude/skills/ccsession-tag/ccsession, function orca_tab_session (lines 744 to 775): after lock_list succeeds, write the own tab file (the mktemp, printf and mv step now at lines 771 and 772) before any scan of the other tab files, and keep the "already so" early return at line 761 and the lock release at line 773. Remove the per-file loop at lines 764 to 770 from this position; Tasks 2 and 3 replace its two jobs (duplicate removal and dead-entry pruning). The exit status stays 1 when the write fails and 0 otherwise.

Acceptance criteria:
- In orca_tab_session the write of the own file appears before any code that reads another tab file, and the file at the path given by orca_tab_file holds the three lines session id, launch folder and terminal handle exactly as before.
- Running the hook-side command with the shell stopped right after lock_list returns (for example by a test that makes the next command in the function fail or by a timeout of a scan added in later tasks) still leaves the own tab file on disk.
- session_saved (lines 411 to 414) and orca_tab_reopen (lines 777 to 803) are byte-identical to before.


Global constraints (plan section Constraints):

- The only product files that change are src/superclaude/skills/ccsession-tag/ccsession (the function orca_tab_session and one new helper beside it) and tests/unit/test_ccsession_tag.py.
- The tab file format stays three lines: session id, launch folder, terminal handle. The functions session_saved and orca_tab_reopen are not changed.
- The repo copy under src/superclaude/ is the source of truth. The installed copy under the home folder is not edited by hand, and nothing under .claude/ is staged.
- The hooks run orca_tab_session under a 5 second limit, so every scan inside it is one process for all tab files, never one process per file.

Start sha: b53cc605c9cb5619f37d54ef1e30d0966a0fa778
Diff against the start snapshot:
```diff
diff --git a/src/superclaude/skills/ccsession-tag/ccsession b/src/superclaude/skills/ccsession-tag/ccsession
index 4d1f691f1..311fa1ac1 100755
--- a/src/superclaude/skills/ccsession-tag/ccsession
+++ b/src/superclaude/skills/ccsession-tag/ccsession
@@ -761,13 +761,8 @@ orca_tab_session() {
   [ "$(cat "$file" 2>/dev/null)" != "$want" ] || return 0  # already so
   mkdir -p "$ORCA_TABS_DIR" || return 1
   lock_list "$ORCA_TABS_DIR" || return 1
-  for f in "$ORCA_TABS_DIR"/*; do
-    [ -f "$f" ] && [ "$f" != "$file" ] || continue
-    other=$(head -n 1 "$f" 2>/dev/null) || other=""
-    if [ "$other" = "$session" ] || ! session_saved "$other"; then
-      rm -f "$f"
-    fi
-  done
+  # This tab's own record comes first: the hooks that run this have a time limit
+  # (5 seconds), and a run cut short after this point still leaves the record.
   f=$(mktemp "$ORCA_TABS_DIR/.ccsession-tab.XXXXXX") &&
     printf '%s\n' "$want" > "$f" && mv -f "$f" "$file" || { rm -f "$f"; status=1; }
   exec 9>&-  # releases the lock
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
