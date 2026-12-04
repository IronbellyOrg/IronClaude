bda2319f834dc1822a80d7326768f2b4d73194ab
Review one task for spec compliance.

Task brief: 
## Task 1: Teach the SubagentStart hook to skip the duplicate policy copy

In `src/superclaude/hooks/scripts/freshness-subagent-start.sh` (36 lines today: it counts, then prints the policy file as `hookSpecificOutput` JSON when `jq` and the policy file are available) read `agent_type` from the hook input with `jq` and decide `SKIP` before the print block. `SKIP` is set only when all of these hold. First, `agent_type` is a JSON string that matches `^[A-Za-z0-9][A-Za-z0-9_-]*$` (anything else, including a missing key, null, number, list, empty string, `../CLAUDE`, `a/b`, `.hidden`, `plug:rev` and `a b`, means no skip). Second, it is not `Explore` and not `Plan`. Third, it is `general-purpose`, or `$HOME/.claude/agents/<agent_type>.md` exists as a regular file whose first line is exactly `---`, whose frontmatter closes with a later line that is exactly `---`, and whose frontmatter has no `omitClaudeMd:` line or has one whose value is exactly `false` (any other value, such as `true`, `yes` or an empty value, means no skip; an `omitClaudeMd` text in the body is ignored; no frontmatter or an unclosed one means no skip). Fourth, `$HOME/.claude/CLAUDE.md` is a readable file holding a line that is exactly `@BASH_INSPECTION_POLICY.md` (`grep -qxF`; the word inside a sentence does not count). Fifth, the policy file is readable (the existing check). When `SKIP` is set the script prints nothing for the policy; otherwise the print block is unchanged. Malformed or non-object input (`not json`, empty, `[]`, `null`, a bare string) means no skip and the counter still lands under `unknown`. Update the header comment to name the rule in one line.

Acceptance criteria:
- T1.AC1: The existing five tests of `tests/hooks/test_freshness_subagent_start_policy.py` pass unchanged (`uv run pytest tests/hooks/test_freshness_subagent_start_policy.py -q`).
- T1.AC2: With a throwaway `HOME` holding the policy, a `~/.claude/CLAUDE.md` with the import line and no agent file, an input of `{"session_id":"s","agent_type":"general-purpose"}` prints nothing and the counter file reads 1; the same input with `agent_type` `Explore` or `Plan` prints the full policy JSON.
- T1.AC3: `bash -n src/superclaude/hooks/scripts/freshness-subagent-start.sh` passes and the script contains no `set -e`, so a failing `jq` or `grep` never makes it exit non-zero.
Global constraints: 
- Edit only `src/superclaude/hooks/scripts/freshness-subagent-start.sh`, `tests/hooks/test_freshness_subagent_start_policy.py`, `src/superclaude/core/CLAUDE.md`, `tests/core/test_codegraph_guide.py` and `docs/user-guide/freshness-hooks.md`. Do not touch `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh` (an older counter-only variant), `hooks.json` (the 1-second timeout stays; raising it is an open owner decision), the routing level table or any `.claude/` path.
- The hook stays fail-open and synchronous: it always exits 0, never blocks on a lock for more than the existing 0.2 seconds, and keeps counting every start in `~/.claude/state/bg-agents/<session>.txt` whatever it prints.
- Run Python only through `uv run`; no live model run. Do not stage anything under `.claude/` (edit `src/`, then `make sync-dev`).
- Work on branch `ironbelly/issue-769-hk3`, based on origin/integration.
Start sha: bda2319f834dc1822a80d7326768f2b4d73194ab
Diff against the start snapshot: 
Codegraph context: index_state=fresh checked_at=2026-12-03T10:18:54Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-769-trim
Call codegraph only when index_state: fresh, never to widen scope.
Dependents not in the diff: the script is run by hooks.json (registration unchanged) and by tests/hooks/test_freshness_subagent_start_policy.py, which passes; no function with other callers is changed (Q2b on codegraph: the shell script has no indexed symbols).

diff --git a/src/superclaude/hooks/scripts/freshness-subagent-start.sh b/src/superclaude/hooks/scripts/freshness-subagent-start.sh
index c255782b0..cb639c683 100755
--- a/src/superclaude/hooks/scripts/freshness-subagent-start.sh
+++ b/src/superclaude/hooks/scripts/freshness-subagent-start.sh
@@ -1,10 +1,14 @@
 #!/usr/bin/env bash
 # SubagentStart counter + Bash inspection policy injection. Synchronous, fail-open.
+# The policy copy is skipped only when the subagent already gets it through CLAUDE.md
+# (see skip_policy); any doubt prints the full copy.
 
 set -u
 
 STATE_DIR="$HOME/.claude/state"
 POLICY_FILE="$HOME/.claude/BASH_INSPECTION_POLICY.md"
+CLAUDE_MD="$HOME/.claude/CLAUDE.md"
+AGENTS_DIR="$HOME/.claude/agents"
 mkdir -p "$STATE_DIR/bg-agents" 2>/dev/null || true
 
 INPUT="$(cat 2>/dev/null || true)"
@@ -26,8 +30,42 @@ BG_FILE="$STATE_DIR/bg-agents/$SESSION_ID.txt"
     echo $((cur + 1)) > "$BG_FILE" 2>/dev/null || true
 ) 2>/dev/null || true
 
+# Returns 0 only when this subagent already receives the policy through CLAUDE.md:
+# a plain-name agent_type that is general-purpose or an installed agent without
+# omitClaudeMd (not Explore or Plan), and a CLAUDE.md that imports the policy.
+skip_policy() {
+    command -v jq >/dev/null 2>&1 || return 1
+    local agent_type
+    agent_type=$(printf '%s' "$INPUT" | jq -r \
+        'if type == "object" and (.agent_type | type) == "string" then .agent_type else "" end' \
+        2>/dev/null) || return 1
+    case "$agent_type" in
+        ""|Explore|Plan) return 1 ;;
+    esac
+    [[ "$agent_type" =~ ^[A-Za-z0-9][A-Za-z0-9_-]*$ ]] || return 1
+    [ -r "$CLAUDE_MD" ] && grep -qxF '@BASH_INSPECTION_POLICY.md' "$CLAUDE_MD" 2>/dev/null || return 1
+    local agent_file="$AGENTS_DIR/$agent_type.md"
+    if [ -e "$agent_file" ]; then
+        [ -f "$agent_file" ] && [ -r "$agent_file" ] || return 1
+        # Closed frontmatter; omitClaudeMd absent or exactly false.
+        awk '
+            NR == 1 { if ($0 != "---") exit 2; next }
+            $0 == "---" { closed = 1; exit }
+            /^omitClaudeMd:/ {
+                v = $0
+                sub(/^omitClaudeMd:[ \t]*/, "", v)
+                sub(/[ \t\r]+$/, "", v)
+                if (v != "false") bad = 1
+            }
+            END { if (!closed) exit 2; exit bad ? 1 : 0 }
+        ' "$agent_file" 2>/dev/null || return 1
+        return 0
+    fi
+    [ "$agent_type" = "general-purpose" ]
+}
+
 # additionalContext must be valid hook JSON. Missing dependencies fail open.
-if command -v jq >/dev/null 2>&1 && [ -r "$POLICY_FILE" ]; then
+if command -v jq >/dev/null 2>&1 && [ -r "$POLICY_FILE" ] && ! skip_policy; then
     jq -nc --rawfile policy "$POLICY_FILE" \
         '{hookSpecificOutput:{hookEventName:"SubagentStart",additionalContext:$policy}}' \
         2>/dev/null || true

Task-owned evidence file (full contents on disk): .dev/tasks/to-do/TASK-WF-slice3OfIssue769-20261203-101741/artifacts/t1-checks.log (bash -n, set -e count, the five existing tests, and the three manual cases general-purpose, Explore and Plan against a throwaway HOME).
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
