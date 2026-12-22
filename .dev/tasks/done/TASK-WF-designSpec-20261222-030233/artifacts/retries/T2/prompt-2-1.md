28b3b36164c984f29a670ba67758d05cbb03ac6b
Review one task for spec compliance.

Task brief: ## Task 2: Add `name_holder` and the `ccsession --name-holder <name>` fast path

Depends on: Task 1

Covers: REQ-925002

In `src/superclaude/skills/ccsession-tag/ccsession`, add a function `name_holder <name>` and a `--name-holder <name>` fast-path arm beside the `--repo-name` arm of Task 1, plus one usage-comment line. Behavior (`./source.md` section 4.2): exit 0 and print the holder's process id when a live process of the current user holds the name; exit 1 with no output when none does and the process list was read and is complete; exit 2 with no output for "cannot tell" (empty name argument, `ps` missing or failing, empty listing, or a listing with no row for the helper's own process id).
- Source of truth is one listing, `ps -U "$(id -u)" -ww -o pid= -o command=`, captured into a variable before the matcher starts so the matcher's own arguments are never in it. Use the keyword `command`, not `args` (portable to macOS).
- Match on whole whitespace-separated words, never a regex or substring: the word `--name` followed by a word equal to the name, or the single word `--name=<name>`. When a label file for the name exists (`$PROJECTS_DIR/$(name_key)/topics/$(name_to_file "<name>").txt`, read after `ensure_names_migrated`, as the `--auto-name` arm at line 903 does), also match `--resume` or `-r` followed by a word equal to line 1 of that file, or the single word `--resume=<id>`.
- Skip the rows of the helper's own process (`$$`) and its parent (`$PPID`); record whether the helper's own row was seen and return exit 2 when it was not.
- Keep the whole check to one `ps` call.

Acceptance criteria:
- With a dummy process whose command text holds the words `--name COORD-Repo`, `ccsession --name-holder COORD-Repo` prints that process id and exits 0; the same for the single word `--name=COORD-Repo`; and, when the label file for `COORD-Repo` holds a session id on line 1, for `--resume <id>`, `-r <id>` and `--resume=<id>`.
- With dummy processes named `COORD-Repo-2`, `COORD-Other` and `--name=COORD-Repo-2` only, the helper exits 1 with no output, so a name that is a prefix of another is never a holder and `.` or `+` in a repo name are plain characters.
- A fake `ps` that exits non-zero, one that prints nothing, and one that prints rows without the helper's own process id each give exit 2 with no output; an empty name argument gives exit 2.
- A process that exited before the call is not reported (nothing is stored between calls), and the call finishes in under 2 seconds on the test host.
- Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession:895

AC ids (source order):
T2.AC1: With a dummy process whose command text holds the words `--name COORD-Repo`, `ccsession --name-holder COORD-Repo` prints that process id and exits 0; the same for the single word `--name=COORD-Repo`; and, when the label file for `COORD-Repo` holds a session id on line 1, for `--resume <id>`, `-r <id>` and `--resume=<id>`.
T2.AC2: With dummy processes named `COORD-Repo-2`, `COORD-Other` and `--name=COORD-Repo-2` only, the helper exits 1 with no output, so a name that is a prefix of another is never a holder and `.` or `+` in a repo name are plain characters.
T2.AC3: A fake `ps` that exits non-zero, one that prints nothing, and one that prints rows without the helper's own process id each give exit 2 with no output; an empty name argument gives exit 2.
T2.AC4: A process that exited before the call is not reported (nothing is stored between calls), and the call finishes in under 2 seconds on the test host.
T2.AC5: Start state: none, reads no runtime id at start: src/superclaude/skills/ccsession-tag/ccsession:895
Global constraints: - Owner decision (2026-12-22, chat, quoted in `./source.md` section 1): "925 - yes resume, refuse 2nd copy". Resume the saved conversation; refuse a second live copy; never fall back to an automatic name when a holder is found.
- Edit only `src/superclaude/skills/ccsession-tag/ccsession`, `src/superclaude/skills/ccsession-tag/ccsession-orca`, `src/superclaude/skills/ccsession-tag/README.md` and `tests/unit/test_ccsession_tag.py`. `src/superclaude/` is the source of truth: run `make sync-dev` afterwards and never stage a `.claude/` path.
- No lock, no new state file, no change to ccsession's own resume code (`ccsession` lines 2502-2568), no guard inside `ccsession --name`, and no change to which sessions the ordinary list shows (the session stays agent-named, so `ccsession --here --agents` shows it). The issue words Coder's check as `ccsession --here`, which hides an agent-named session, so this plan checks `ccsession --here --agents` instead; showing Coordinator launches in the ordinary list is the owner's decision, not this plan's (MF5).
- The new wrapper block must never prompt or wait: Orca fails a supervised worker whose Claude is not ready within 60 seconds (`ccsession-orca` header, lines 38-40).
- Explicit names and resume choices keep their behavior: `CCSESSION_NAME`, Claude `--name` / `-n` / `--name=`, resume options, `--session-id`, print mode, `CCSESSION_AUTOSTART=0`, no-session launches and the plain-tab reopen all stay ahead of the new default.
- Run Python through `uv run`; never `python -m` or bare `pip`.
Start sha: 28b3b36164c984f29a670ba67758d05cbb03ac6b
Diff against the start snapshot: diff --git a/src/superclaude/skills/ccsession-tag/ccsession b/src/superclaude/skills/ccsession-tag/ccsession
index c36a3d506..c48199b98 100755
--- a/src/superclaude/skills/ccsession-tag/ccsession
+++ b/src/superclaude/skills/ccsession-tag/ccsession
@@ -104,6 +104,11 @@
 #   ccsession --repo-name     Print the repo's name (the last part of its network
 #                             origin) and exit 0; print nothing and exit 1 when the
 #                             repo has no network origin or is not a git repo
+#   ccsession --name-holder <name>
+#                             Exit 0 and print the process id when a live process
+#                             of this user holds <name> (its command text holds
+#                             the words --name <name>, or --resume <saved id>);
+#                             exit 1 when none does; exit 2 when it cannot tell
 #   ccsession-orca [<claude args>]
 #                             Orca's Claude command: asks for a session name only
 #                             when Claude starts with no task, no name and no
@@ -416,6 +421,48 @@ session_saved() {
   compgen -G "$PROJECTS_DIR/*/$1.jsonl" >/dev/null
 }
 
+name_holder() {
+  # <name>: is a live process of this user holding that session name? Reads one
+  # process listing, then matches whole words only (never a regex or substring):
+  # `--name <name>`, `--name=<name>`, and, when this repo's list holds a saved
+  # session id for the name, `--resume <id>`, `-r <id>` or `--resume=<id>`. The
+  # rows of this process and its parent are skipped. Prints the holder's process
+  # id and returns 0 when held; returns 1 (nothing printed) when the list was
+  # read and holds no match; returns 2 (nothing printed) when it cannot tell: no
+  # name, no ps, ps failed, an empty listing, or a listing with no row for this
+  # process (a stub or a broken ps). Nothing is stored between calls.
+  local name="$1" list file="" id="" verdict
+  [ -n "$name" ] || return 2
+  command -v ps >/dev/null 2>&1 || return 2
+  list=$(ps -U "$(id -u)" -ww -o pid= -o command= 2>/dev/null) || return 2
+  [ -n "$list" ] || return 2
+  ensure_names_migrated >/dev/null 2>&1 || true
+  if file="$PROJECTS_DIR/$(name_key 2>/dev/null)/topics/$(name_to_file "$name").txt" && [ -f "$file" ]; then
+    IFS= read -r id < "$file" 2>/dev/null || true
+  fi
+  verdict=$(printf '%s\n' "$list" | NH_NAME="$name" NH_ID="$id" NH_SELF="$$" NH_PARENT="$PPID" awk '
+    BEGIN { name = ENVIRON["NH_NAME"]; id = ENVIRON["NH_ID"]; self = ENVIRON["NH_SELF"]
+            parent = ENVIRON["NH_PARENT"]; seen = 0; hit = "" }
+    {
+      pid = $1
+      if (pid == self) { seen = 1; next }
+      if (pid == parent || hit != "") next
+      for (i = 2; i <= NF; i++) {
+        w = $i
+        if ((w == "--name" && $(i + 1) == name) || w == "--name=" name ||
+            (id != "" && (w == "--resume" || w == "-r") && $(i + 1) == id) ||
+            (id != "" && w == "--resume=" id)) { hit = pid; break }
+      }
+    }
+    END { if (!seen) print "NOSELF"; else if (hit != "") print "HOLD " hit; else print "FREE" }
+  ') || return 2
+  case "$verdict" in
+    "HOLD "*) printf '%s' "${verdict#HOLD }"; return 0 ;;
+    FREE) return 1 ;;
+    *) return 2 ;;
+  esac
+}
+
 # Who chose a session's name: <list>/.origin/<session id> holds one line, "human"
 # or "agent". Only the hook's --sync-name (new session at startup, or a rename)
 # and --mark and --classify write one; a session with no file is unmarked and
@@ -910,6 +957,16 @@ case "${1:-}" in
     fi
     exit 1
     ;;
+  --name-holder)
+    # Exit 0 and print the process id when a live process of this user holds the
+    # session name; exit 1 and print nothing when none does; exit 2 and print
+    # nothing when it cannot tell (see name_holder). ccsession-orca refuses a
+    # second copy of a Coordinator session with it.
+    nh_rc=0
+    nh_pid=$(name_holder "${2:-}") || nh_rc=$?
+    [ "$nh_rc" = 0 ] && printf '%s\n' "$nh_pid"
+    exit "$nh_rc"
+    ;;
   --auto-name)
     # Before the argument loop below: task text such as --model or --tier=x is
     # text here, never an option of ccsession.

Codegraph context:
index_state: fresh
checked_at: 2026-12-22T03:48:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-925
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-925
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: the bash files are not indexed (graph:empty). Grep floor: the new function `name_holder` and the new flag `--name-holder` have no reader yet (the wrapper that calls them is Task 3); the helpers it reuses (`ensure_names_migrated`, `name_key`, `name_to_file`) are unchanged.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/ccsession-tag/ccsession b/src/superclaude/skills/ccsession-tag/ccsession
index 4c76d5a74..c48199b98 100755
--- a/src/superclaude/skills/ccsession-tag/ccsession
+++ b/src/superclaude/skills/ccsession-tag/ccsession
@@ -438,7 +438,7 @@ name_holder() {
   [ -n "$list" ] || return 2
   ensure_names_migrated >/dev/null 2>&1 || true
   if file="$PROJECTS_DIR/$(name_key 2>/dev/null)/topics/$(name_to_file "$name").txt" && [ -f "$file" ]; then
-    IFS= read -r id < "$file" 2>/dev/null || id=""
+    IFS= read -r id < "$file" 2>/dev/null || true
   fi
   verdict=$(printf '%s\n' "$list" | NH_NAME="$name" NH_ID="$id" NH_SELF="$$" NH_PARENT="$PPID" awk '
     BEGIN { name = ENVIRON["NH_NAME"]; id = ENVIRON["NH_ID"]; self = ENVIRON["NH_SELF"]
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=src/superclaude/skills/ccsession-tag/ccsession:441 anchor=when the label file for `COORD-Repo` holds a session id on line 1 chk=y,n,n,n family=label-read-no-newline fix=read the first line so an unterminated last line keeps its text (`|| true`, as the other label readers do) first=A1 origin=new: `IFS= read -r id < "$file" 2>/dev/null || id=""` sets id to the text of a label file that has no final newline, then returns 1, so `|| id=""` wipes it; the resume matches are skipped and a live resume holder is reported free.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/ccsession-tag/ccsession:294
src/superclaude/skills/ccsession-tag/ccsession:441
src/superclaude/skills/ccsession-tag/ccsession:476
src/superclaude/skills/ccsession-tag/ccsession:506
src/superclaude/skills/ccsession-tag/ccsession:530
src/superclaude/skills/ccsession-tag/ccsession:809
src/superclaude/skills/ccsession-tag/ccsession:854
src/superclaude/skills/ccsession-tag/ccsession:874
src/superclaude/skills/ccsession-tag/ccsession:1690
src/superclaude/skills/ccsession-tag/ccsession:1729
src/superclaude/skills/ccsession-tag/ccsession:1771
src/superclaude/skills/ccsession-tag/ccsession:1907
src/superclaude/skills/ccsession-tag/ccsession:1974
src/superclaude/skills/ccsession-tag/ccsession:1983
src/superclaude/skills/ccsession-tag/ccsession:2261
src/superclaude/skills/ccsession-tag/ccsession:2348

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
