argv: git diff HEAD -- src/superclaude/hooks src/superclaude/cli/install_hooks.py tests
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=256 of=256 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-221517/t1-diff-20261227T224950Z-7de24ba0.log sha256=7de24ba069fdc5f837ba6e3eee39c6425d65565635127d61d8e45b874cb8d51a bytes=11885 lines=256 redactions=0
@@ raw 1-256 sha256=7de24ba069fdc5f837ba6e3eee39c6425d65565635127d61d8e45b874cb8d51a
diff --git a/src/superclaude/cli/install_hooks.py b/src/superclaude/cli/install_hooks.py
index 510865718e..bb5d7d1377 100644
--- a/src/superclaude/cli/install_hooks.py
+++ b/src/superclaude/cli/install_hooks.py
@@ -37,20 +37,11 @@ from .install_keep import _backup_target, backup_if_differs
 # `make verify-sync` requires every script under src/superclaude/hooks/scripts/
 # to be listed here. session-init.sh lives in src/superclaude/scripts/
 # (pre-existing single-script) and is copied from there.
-#
-# NOTE on freshness-file-changed.sh: this script is intentionally still copied
-# even though the `FileChanged` event is NOT registered in v1's hooks.json. The
-# T02.05 probe (2026-05-13) revealed Claude Code's FileChanged matcher accepts
-# only |-separated literal filenames, not regex — design's matcher ".*" never
-# matched anything. The script stays as a v1.5 starting point; CHANGELOG has
-# the redesign options. A future `--no-orphans` flag (CHANGELOG v1.5 work
-# items) will let strict deployments skip orphan scripts.
 _FRESHNESS_SCRIPTS = [
     "freshness-session-start.sh",
     "freshness-user-prompt.sh",
     "freshness-pre-edit.sh",
     "freshness-post-read.sh",
-    "freshness-file-changed.sh",  # v1: NOT registered. Kept on disk for v1.5.
     "freshness-subagent-start.sh",
     "freshness-subagent-stop.sh",
     # auggie-first PostToolUse hook (auggie-first-hook-proposal-v2.1.md).
diff --git a/src/superclaude/hooks/scripts/freshness-file-changed.sh b/src/superclaude/hooks/scripts/freshness-file-changed.sh
deleted file mode 100755
index bf6b3dd33e..0000000000
--- a/src/superclaude/hooks/scripts/freshness-file-changed.sh
+++ /dev/null
@@ -1,58 +0,0 @@
-#!/usr/bin/env bash
-# FileChanged tracker per design §3.5. async:true.
-# Records external modifications ONLY for paths some session has Read (last 24h).
-# Fail-open per NFR-3.
-#
-# ⚠️  NOT REGISTERED IN v1. The T05.01 probe revealed that Claude Code's
-# FileChanged matcher accepts only |-separated literal filenames (not regex,
-# not "watch all"), so the design's matcher ".*" never fired. The FileChanged
-# entry has been removed from src/superclaude/hooks/hooks.json. This script
-# remains on disk (and still gets copied to ~/.claude/hooks/) for v1.5
-# re-implementation. To reactivate, register it in settings.json with a
-# meaningful matcher (specific filenames) and verify the watch list is
-# populated either statically or via hookSpecificOutput.watchPaths from
-# another hook event.
-#
-# Confirmed stdin schema from the probe (when it eventually fires):
-#   file_path: absolute path to the changed file
-#   event:     "change" | "add" | "unlink"
-# The .path // .file_path fallback below handles either naming.
-
-set -u
-
-STATE_DIR="$HOME/.claude/state"
-mkdir -p "$STATE_DIR" 2>/dev/null || true
-READS_FILE="$STATE_DIR/reads.jsonl"
-CHANGES_FILE="$STATE_DIR/changes.jsonl"
-
-INPUT="$(cat 2>/dev/null || true)"
-CHANGED_PATH=$(printf '%s' "$INPUT" | jq -r '.path // .file_path // .filePath // empty' 2>/dev/null)
-[ -z "$CHANGED_PATH" ] && exit 0
-CHANGE_TYPE=$(printf '%s' "$INPUT" | jq -r '.change_type // .changeType // .event // "modified"' 2>/dev/null || echo "modified")
-
-# 2. Only care if some session Read this path (within 24h)
-[ -f "$READS_FILE" ] || exit 0
-NOW_UNIX=$(date +%s 2>/dev/null || echo 0)
-CUTOFF=$((NOW_UNIX - 86400))
-# Line-resilient lookup (see freshness-pre-edit.sh): one corrupt/torn line
-# must not abort the stream. grep -F prefilters; fromjson? drops bad lines.
-SEEN=$(grep -F "$CHANGED_PATH" "$READS_FILE" 2>/dev/null \
-    | jq -rR --arg p "$CHANGED_PATH" --argjson c "$CUTOFF" \
-        'fromjson? // empty | select(.path == $p and .ts_unix >= $c) | .path' 2>/dev/null | head -1)
-[ -z "$SEEN" ] && exit 0
-
-NOW_ISO=$(date -Iseconds 2>/dev/null || date "+%Y-%m-%dT%H:%M:%S")
-
-# 3. Append to changes.jsonl (flocked)
-(
-    if command -v flock >/dev/null 2>&1; then
-        exec 8>"$CHANGES_FILE.lock"
-        flock -w 1 8 2>/dev/null || true
-    fi
-    jq -nc --arg ts "$NOW_ISO" --argjson tu "$NOW_UNIX" --arg path "$CHANGED_PATH" \
-        --arg ct "$CHANGE_TYPE" \
-        '{ts:$ts, ts_unix:$tu, path:$path, change_type:$ct}' \
-        2>/dev/null >> "$CHANGES_FILE" || true
-) 2>/dev/null || true
-
-exit 0
diff --git a/src/superclaude/hooks/scripts/freshness-pre-edit.sh b/src/superclaude/hooks/scripts/freshness-pre-edit.sh
index ce4a08c064..dee446f847 100755
--- a/src/superclaude/hooks/scripts/freshness-pre-edit.sh
+++ b/src/superclaude/hooks/scripts/freshness-pre-edit.sh
@@ -10,7 +10,6 @@ LOG_DIR="$HOME/.claude/logs"
 mkdir -p "$STATE_DIR/tool-call-counter" "$LOG_DIR" 2>/dev/null || true
 
 READS_FILE="$STATE_DIR/reads.jsonl"
-CHANGES_FILE="$STATE_DIR/changes.jsonl"
 TELEMETRY="$LOG_DIR/freshness-hook.jsonl"
 FRESH_HORIZON=1800   # 30 min per DQ-3
 
@@ -100,29 +99,17 @@ else
     if [ "$DELTA" -gt "$FRESH_HORIZON" ]; then
         DECISION="block"
         REASON="read_too_old"
-    else
-        # 7. external_change check
-        if [ -f "$CHANGES_FILE" ]; then
-            CHANGED_AFTER=$(jq -r --arg p "$TARGET" --argjson t "$LAST_READ_TS_UNIX" \
-                'select(.path == $p and .ts_unix > $t) | .path' "$CHANGES_FILE" 2>/dev/null | head -1)
-            if [ -n "$CHANGED_AFTER" ]; then
-                DECISION="block"
-                REASON="external_change"
-            fi
-        fi
     fi
 fi
 
 # 9. Telemetry
-EXT_SEEN=false
-[ "$REASON" = "external_change" ] && EXT_SEEN=true
 {
     jq -nc \
         --arg ts "$NOW_ISO" --arg tool "$TOOL_NAME" --arg path "$TARGET" \
         --arg sid "$SESSION_ID" --argjson idx "$TC_IDX" \
-        --arg age "$READ_AGE" --argjson ext "$EXT_SEEN" \
+        --arg age "$READ_AGE" \
         --arg dec "$DECISION" --arg rsn "$REASON" \
-        '{ts:$ts, event:"PreToolUse", tool:$tool, path:$path, session_id:$sid, tool_call_idx:$idx, recent_read_age_sec:($age|if . == "null" then null else (tonumber? // null) end), external_change_seen:$ext, decision:$dec, reason:$rsn}' \
+        '{ts:$ts, event:"PreToolUse", tool:$tool, path:$path, session_id:$sid, tool_call_idx:$idx, recent_read_age_sec:($age|if . == "null" then null else (tonumber? // null) end), decision:$dec, reason:$rsn}' \
         2>/dev/null
 } >> "$TELEMETRY" 2>/dev/null || true
 
@@ -136,9 +123,6 @@ if [ "$DECISION" = "block" ]; then
         read_too_old)
             echo "FRESHNESS BLOCK: You last Read \`$TARGET\` ${READ_AGE}s ago, beyond the 30-minute freshness horizon. Required action: Re-Read the file (one tool call), then retry your Edit." >&2
             echo "$AVOIDANCE_WARN" >&2 ;;
-        external_change)
-            echo "FRESHNESS BLOCK: \`$TARGET\` was modified after your last Read (mtime change detected). Required action: Re-Read the file (one tool call), then retry your Edit." >&2
-            echo "DO NOT pivot to mdformat / prettier / sed -i / a Python helper. The file changed on disk — anything other than Re-Read will edit stale content." >&2 ;;
         *)
             echo "FRESHNESS BLOCK on \`$TARGET\` (gate: $REASON). Required action: Re-Read, then retry your Edit. DO NOT pivot to bulk-reformat tools (mdformat / prettier / sed -i / scripts) to escape this hook." >&2 ;;
     esac
diff --git a/src/superclaude/hooks/scripts/freshness-user-prompt.sh b/src/superclaude/hooks/scripts/freshness-user-prompt.sh
index d560b69528..f1abc6a660 100755
--- a/src/superclaude/hooks/scripts/freshness-user-prompt.sh
+++ b/src/superclaude/hooks/scripts/freshness-user-prompt.sh
@@ -84,26 +84,6 @@ if (cd "$CWD" 2>/dev/null && git rev-parse --git-dir >/dev/null 2>&1); then
     fi
 fi
 
-# 5. Consume changes.jsonl: collect distinct paths, then truncate (flocked)
-CHANGES_FILE="$STATE_DIR/changes.jsonl"
-CHANGED_PATHS=""
-CHANGED_COUNT=0
-if [ -f "$CHANGES_FILE" ]; then
-    (
-        if command -v flock >/dev/null 2>&1; then
-            exec 8>"$CHANGES_FILE.lock"
-            flock 8 2>/dev/null || exit 0
-        fi
-        CHANGED_PATHS_LOCAL=$(jq -r '.path // empty' "$CHANGES_FILE" 2>/dev/null | awk 'NF && !seen[$0]++' | head -200)
-        printf '%s' "$CHANGED_PATHS_LOCAL" > "$CHANGES_FILE.tmp" 2>/dev/null
-        : > "$CHANGES_FILE" 2>/dev/null || true
-    ) 2>/dev/null || true
-    CHANGED_PATHS=$(cat "$CHANGES_FILE.tmp" 2>/dev/null || true)
-    rm -f "$CHANGES_FILE.tmp" 2>/dev/null || true
-    CHANGED_COUNT=$(printf '%s\n' "$CHANGED_PATHS" | grep -v '^$' | wc -l | tr -d ' ')
-    [ -z "$CHANGED_COUNT" ] && CHANGED_COUNT=0
-fi
-
 # 6. Conditional items
 ITEMS=""
 if [ -n "$DELTA_SEC" ] && [ "$DELTA_SEC" -ge 300 ] 2>/dev/null; then
@@ -203,7 +183,7 @@ if [ -n "$DELTA_SEC" ] && [ "$DELTA_SEC" -ge 3600 ] 2>/dev/null; then
 fi
 
 # 8. Build envelope with truncation cascade
-# Reads globals: CHANGED_FIELD, RESUMED_LINE, AUGGIE_FLAG, AUGGIE_WARN, NOW_ISO, TURN, ITEMS.
+# Reads globals: RESUMED_LINE, AUGGIE_FLAG, AUGGIE_WARN, NOW_ISO, TURN, ITEMS.
 build_envelope() {
     {
         echo "<session-context>"
@@ -218,9 +198,6 @@ build_envelope() {
         elif [ -n "$AUGGIE_WARN" ]; then
             echo "  $AUGGIE_WARN"
         fi
-        if [ -n "$CHANGED_FIELD" ]; then
-            echo "  changed_since_last_turn=$CHANGED_FIELD"
-        fi
         if [ -n "$RESUMED_LINE" ]; then
             echo "  $RESUMED_LINE"
         fi
@@ -228,25 +205,11 @@ build_envelope() {
     }
 }
 
-CHANGED_FIELD=""
-if [ "$CHANGED_COUNT" -gt 0 ]; then
-    CHANGED_FIELD=$(printf '%s\n' "$CHANGED_PATHS" | grep -v '^$' | paste -sd ',' -)
-fi
 RESUMED_LINE="$RESUMED_FLAG"
 ENVELOPE=$(build_envelope)
 TRUNCATED=false
-FIRST_THREE=""
-DROPPED=0
 
-# Truncate changed_since_last_turn first
-if [ ${#ENVELOPE} -gt 9000 ] && [ "$CHANGED_COUNT" -gt 3 ]; then
-    FIRST_THREE=$(printf '%s\n' "$CHANGED_PATHS" | grep -v '^$' | head -3 | paste -sd ',' -)
-    DROPPED=$((CHANGED_COUNT - 3))
-    CHANGED_FIELD="${FIRST_THREE},...(${DROPPED} more)"
-    ENVELOPE=$(build_envelope)
-    TRUNCATED=true
-fi
-# Drop RESUMED if still over
+# Drop RESUMED if over
 if [ ${#ENVELOPE} -gt 9000 ] && [ -n "$RESUMED_LINE" ]; then
     RESUMED_LINE=""
     ENVELOPE=$(build_envelope)
@@ -255,8 +218,8 @@ fi
 
 # 9. Truncation telemetry
 if [ "$TRUNCATED" = true ]; then
-    printf '{"ts":"%s","event":"UserPromptSubmit","session_id":"%s","turn":%d,"truncated":true,"changed_count":%d}\n' \
-        "$NOW_ISO" "$SESSION_ID" "$TURN" "$CHANGED_COUNT" \
+    printf '{"ts":"%s","event":"UserPromptSubmit","session_id":"%s","turn":%d,"truncated":true}\n' \
+        "$NOW_ISO" "$SESSION_ID" "$TURN" \
         >> "$LOG_DIR/freshness-hook.jsonl" 2>/dev/null || true
 fi
 
diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index 0adee76d1a..4e1fe8f714 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -90,7 +90,6 @@ def fake_source_hooks(tmp_path, monkeypatch):
         "freshness-user-prompt.sh",
         "freshness-pre-edit.sh",
         "freshness-post-read.sh",
-        "freshness-file-changed.sh",
         "freshness-subagent-start.sh",
         "freshness-subagent-stop.sh",
         "auggie-flag-clear.sh",
diff --git a/tests/unit/test_cli_install.py b/tests/unit/test_cli_install.py
index 5c5b9cdb6b..2b829cb4b3 100644
--- a/tests/unit/test_cli_install.py
+++ b/tests/unit/test_cli_install.py
@@ -123,7 +123,7 @@ __init__.py deep_research_workflows.md release-spec-template.md tdd_template.md
         """
 README.md __init__.py auggie-projects.txt.example hooks.json
 scripts/auggie-flag-clear.sh scripts/block-bare-python.sh
-scripts/codegraph-session-start.sh scripts/freshness-file-changed.sh
+scripts/codegraph-session-start.sh
 scripts/freshness-post-read.sh scripts/freshness-pre-edit.sh
 scripts/freshness-session-start.sh scripts/freshness-subagent-start.sh
 scripts/freshness-subagent-stop.sh scripts/freshness-user-prompt.sh
