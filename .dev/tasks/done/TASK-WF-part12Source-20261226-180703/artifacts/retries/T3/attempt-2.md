argv: git -C /home/coder/workspaces/worktrees/IronClaude/issue-1766 diff --no-renames --patch-with-stat dad3572f0d7d0df68a7fba42a07197ee19940e98 3d5396dffdf081132c34ee875f876af47cfd5dfc -- ':(literal)CHANGELOG.md' ':(literal)src/superclaude/cli/install_mcp.py'
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=36 of=36 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261226-180703/attempt-2-20261226T184300Z-e4576b9f.log sha256=e4576b9fa3ac664a382aee1942e988c984da3b6f32fb88763a1821fed19c967a bytes=3819 lines=36 redactions=0
@@ raw 1-36 sha256=e4576b9fa3ac664a382aee1942e988c984da3b6f32fb88763a1821fed19c967a
 CHANGELOG.md                       | 5 +++++
 src/superclaude/cli/install_mcp.py | 5 +++--
 2 files changed, 8 insertions(+), 2 deletions(-)

diff --git a/CHANGELOG.md b/CHANGELOG.md
index ffa0776015..a74b717b8b 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -13,6 +13,11 @@ All notable changes to IronClaude are documented in this file.
 - When the variable is not set, a server that is not already registered and up to date is not registered, an older registration of it is kept, and the command ends with exit code 1; a dry run only reports this. So "Install all" without the keys ends with exit code 1 when a server that needs a key is not already registered and up to date; the other servers are still installed.
 - Keep the variable exported wherever Claude Code starts: Claude Code reads it when it starts the server.
 - An up-to-date registration that still holds a typed key is left alone until you export the variable, run `claude mcp remove <name>` and install the server again.
+- On Windows the hint for a variable that is not set names the `cmd.exe` form (`set NAME=...`) and the PowerShell form (`$env:NAME = "..."`), not `export`.
+- A server name with any character outside letters, digits, `_`, `.` and `-`, or one that does not start with a letter or digit, is never put into a command and counts as not registered.
+- A dry run with the variable not set reports only what a real run would do; it no longer also says that it would re-register or run anything.
+- (part 12) When an older registration is replaced, the line that names it ("Re-registering ...", and "Would re-register ..." in a dry run) no longer repeats that registration as it was typed. Anything the installer does not recognise in the older registration is shown as three stars (`***`). What stays readable: the program, when it is the installer's own or a short plain name; a word that the installer's own registration also holds; the installer's own package with `latest` or a plain version; a `${NAME}` reference; and, for an http server, the address when it is the installer's own (otherwise only its scheme, host and port), every header name, and a header value that is the installer's own or a `${NAME}` reference. A package under another name is therefore shown as `***`. Known limit: a key of at most 20 characters is still shown when it is typed in place of the program name and is made only of letters, digits, `_`, `.` and `-`, or when it is typed in place of the version of a package the installer knows and starts with a digit.
+- (part 12) A program name with any character outside letters, digits, `_`, `.` and `-`, or one that does not start with a letter or digit, is not run and counts as not available.
 
 ### Changed: `init-lite --scaffold` refuses links into `.claude/`, the codegraph step reuses its own download, and kept agents and templates that differ are named (issue 1766, part 07)
 
diff --git a/src/superclaude/cli/install_mcp.py b/src/superclaude/cli/install_mcp.py
index 46e3d664b6..a20492f4ef 100644
--- a/src/superclaude/cli/install_mcp.py
+++ b/src/superclaude/cli/install_mcp.py
@@ -736,8 +736,9 @@ def _older_registration_text(
       own or a ``${NAME}`` reference, alone or after ``Bearer ``.
 
     A package under another name is therefore shown as ``***``. Known limit: a key of at
-    most 20 characters typed in place of the program name, or in place of the version of
-    a package the installer knows, is still shown.
+    most 20 characters is still shown when it is typed in place of the program name and
+    is made only of letters, digits, ``_``, ``.`` and ``-``, or when it is typed in place
+    of the version of a package the installer knows and starts with a digit.
     """
     if server_info["transport"] == "http":
         url = _parse_mcp_get_url(registered_output)
