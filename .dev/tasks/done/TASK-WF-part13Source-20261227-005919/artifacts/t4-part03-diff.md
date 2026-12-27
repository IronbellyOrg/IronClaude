argv: git diff origin/integration -- src/superclaude/cli/install_user_setup.py
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=61 of=61 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-005919/t4-part03-diff-20261227T012157Z-2a1dcadb.log sha256=2a1dcadb5037a346e7ee602358b5ab9b34cbaef90501fb1e7c98fe38df495a6b bytes=3381 lines=61 redactions=0
@@ raw 1-61 sha256=2a1dcadb5037a346e7ee602358b5ab9b34cbaef90501fb1e7c98fe38df495a6b
diff --git a/src/superclaude/cli/install_user_setup.py b/src/superclaude/cli/install_user_setup.py
index b1d15112bd..f5b180def2 100644
--- a/src/superclaude/cli/install_user_setup.py
+++ b/src/superclaude/cli/install_user_setup.py
@@ -14,8 +14,9 @@ defaults, and Orca's bundled skills.
   requested from Orca when it is installed rather than shipped here.
 - Plugins listed in the defaults are installed with the `claude` CLI, since
   enabling a plugin in settings.json does not download it.
-- Third-party plugins IronClaude enables by default come from its own
-  marketplace: the defaults' ``ironclaudeMarketplace`` catalog is written to
+- Third-party plugins IronClaude pins come from its own marketplace, whether
+  they are on by default or switched on by the user: the defaults'
+  ``ironclaudeMarketplace`` catalog is written to
   ~/.claude/ironclaude-marketplace/ on every run, and each entry pins a commit,
   so a plugin changes only when a release changes the pin.
 - The Playwright plugin is off by default (its server costs memory in every
@@ -50,7 +51,6 @@ _NESTED_KEYS = ("env", "enabledPlugins", "extraKnownMarketplaces", "modelSetting
 # over to the new one, so an opt-out survives the rename.
 _RENAMED_PLUGINS = {
     "ponytail@ironclaude": "ponytail@ponytail",
-    "understand-anything@ironclaude": "understand-anything@understand-anything",
 }
 # The pinned catalog is read by install_plugins and never copied into settings.
 _CATALOG_KEY = "ironclaudeMarketplace"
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
@@ -487,7 +490,7 @@ def install_plugins(
     # never acts on it. The advice is given only once the pinned copy is installed
     # at its pin: the removal also uninstalls the unpinned copy.
     pinned_ua = "understand-anything@ironclaude"
-    old_ua = _RENAMED_PLUGINS[pinned_ua]
+    old_ua = "understand-anything@understand-anything"
     both_on = ""
     if (
         enabled.get(pinned_ua) is True
