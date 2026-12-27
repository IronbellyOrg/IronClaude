argv: git diff -- src/superclaude/cli/install_user_setup.py
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=32 of=32 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t1-installer-diff-20261227T010911Z-264e4dce.log sha256=264e4dce3f6cde06bdf8b6c70b8f3989790f86b8fdead075909fcd6abc5f1048 bytes=1713 lines=32 redactions=0
@@ raw 1-32 sha256=264e4dce3f6cde06bdf8b6c70b8f3989790f86b8fdead075909fcd6abc5f1048
diff --git a/src/superclaude/cli/install_user_setup.py b/src/superclaude/cli/install_user_setup.py
index b1d15112bd..5b3eac9760 100644
--- a/src/superclaude/cli/install_user_setup.py
+++ b/src/superclaude/cli/install_user_setup.py
@@ -441,7 +441,8 @@ def _is_our_catalog(entry: object, home: Path) -> bool:
 def install_plugins(
     home: Path | None = None, deadline: float | None = None
 ) -> Tuple[bool, str]:
-    """Download the default plugins the user has not disabled; never fatal.
+    """Download the default plugins the user has not disabled and the catalog
+    plugins the user switched on; never fatal.
 
     Plugins from the IronClaude catalog are installed at their pinned commit,
     and one installed at another commit is updated to the pin.
@@ -457,7 +458,6 @@ def install_plugins(
     settings = _read_json(home / ".claude" / "settings.json")
     enabled = settings.get("enabledPlugins", {})
     enabled = enabled if isinstance(enabled, dict) else {}
-    wanted = [p for p in defaults.get("enabledPlugins", {}) if enabled.get(p) is True]
     plugins_dir = home / ".claude" / "plugins"
     known = _read_json(plugins_dir / "known_marketplaces.json")
     records = _read_json(plugins_dir / "installed_plugins.json").get("plugins", {})
@@ -475,6 +475,9 @@ def install_plugins(
         f"{entry['name']}@{catalog['name']}": entry["source"].get("sha")
         for entry in catalog.get("plugins", [])
     }
+    # A catalog plugin that is not a default is installed once the user turns it on.
+    listed = list(dict.fromkeys([*defaults.get("enabledPlugins", {}), *pinned]))
+    wanted = [p for p in listed if enabled.get(p) is True]
     stale = [
         p
         for p in wanted
