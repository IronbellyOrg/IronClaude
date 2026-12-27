argv: git diff 6753fa5938c494a9f4e806d699fd966ab8b249a3 -- src/superclaude/hooks/scripts/require-orca-worktree-agent.sh
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=45 of=45 truncated=no
raw: .dev/evidence/TASK-WF-part01RemainderS-20261226-230048/t2-hook-diff-20261226T234743Z-7b24559d.log sha256=7b24559d06f1215d91143851f5b5a9062bfc358ebceb32730300081972b42c43 bytes=2916 lines=45 redactions=0
@@ raw 1-45 sha256=7b24559d06f1215d91143851f5b5a9062bfc358ebceb32730300081972b42c43
diff --git a/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh b/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh
index fe93c34f90..d46b6a9f96 100755
--- a/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh
+++ b/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh
@@ -1,8 +1,9 @@
 #!/usr/bin/env bash
 # PreToolUse(Bash) gate: every Orca worktree gets an agent.
 #
-# Blocks a Bash tool call whose command runs `orca worktree create` without
-# `--agent` (or `--agent=...`), and tells the agent the exact form to use.
+# Blocks a Bash tool call whose command runs `orca worktree create` or
+# `orca-ide worktree create` without `--agent` (or `--agent=...`), and tells the
+# agent the exact form to use.
 # Applies to subagent Bash calls too, because PreToolUse hooks fire inside
 # subagents. Only the --agent requirement is enforced here; "no worktree for
 # your own use" and "the creator owns the agent" are instruction text.
@@ -27,14 +28,15 @@
 # the words of each simple command, resets the collection at every separator
 # (; & && || | newline) and inside every substitution, and decides once the
 # command's words are complete. A command is blocked when its command word is
-# `orca` (or a path ending in /orca), its first two non-option arguments are
+# `orca` or `orca-ide` (or a path ending in either), its first two non-option arguments are
 # `worktree` and `create`, and none of its own words is `--agent`, starts with
 # `--agent=`, or is `--help` or `-h`. A flag in one command never satisfies
 # another command.
 #
 # Not blocked: `orca worktree list`, `orca worktree create --help`, other orca
 # subcommands, text that only mentions the phrase inside a quoted argument
-# (`echo "orca worktree create"`), and any create that carries `--agent`.
+# (`echo "orca worktree create"`), and any create that carries `--agent`. The
+# same examples hold when the program name is `orca-ide`.
 #
 # Known ceilings (creates that are NOT blocked):
 #   - string arguments to another interpreter: bash -c / sh -c "orca ...",
@@ -349,8 +351,8 @@ WORD="$(printf '%s' "$INPUT" \
 [ "$WORD" = "orca" ] || exit 0
 
 cat >&2 <<'MSG'
-ORCA WORKTREE BLOCK: every Orca worktree gets an agent, and this command runs `orca worktree create` without `--agent`.
-Use: orca worktree create --name <name> --agent claude --prompt "<task>"
+ORCA WORKTREE BLOCK: every Orca worktree gets an agent, and this command runs `orca worktree create` (or `orca-ide worktree create`) without `--agent`.
+Use: orca worktree create --name <name> --agent claude --prompt "<task>" (the same words after orca-ide where that is the program name)
 The eligible session that creates the worktree owns that agent.
 A supervised coordinator may be opened by a person or started by a script; workers cannot create worktrees or dispatch workers.
 Supervised workers use `orca orchestration worker-start`.
