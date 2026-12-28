argv: git diff HEAD -M -- Makefile src tests docs
exit code: 0
result: pass
complete: yes
summary: kind=diff kept=346 of=346 truncated=no
raw: .dev/evidence/TASK-WF-part10Source-20261227-231227/t1-diff-20261227T235645Z-0a49801c.log sha256=0a49801c9d5e93942d85b64615b4fa1b598dbf6a488cf685056cae7498154dde bytes=23830 lines=346 redactions=0
@@ raw 1-346 sha256=0a49801c9d5e93942d85b64615b4fa1b598dbf6a488cf685056cae7498154dde
diff --git a/Makefile b/Makefile
index b045660df1..8c2f2b0b95 100644
--- a/Makefile
+++ b/Makefile
@@ -127,10 +127,6 @@ sync-dev:
 		cp "$$hook" ".claude/hooks/$$name"; \
 		chmod +x ".claude/hooks/$$name"; \
 	done
-	@if [ -f src/superclaude/scripts/session-init.sh ]; then \
-		cp src/superclaude/scripts/session-init.sh .claude/hooks/session-init.sh; \
-		chmod +x .claude/hooks/session-init.sh; \
-	fi
 	@if [ -d src/superclaude/templates ]; then \
 		mkdir -p .claude/templates; \
 		find src/superclaude/templates -type f ! -path '*/agent-memory/*' ! -path '*/__pycache__/*' -exec sh -c ' \
@@ -265,7 +261,6 @@ verify-sync:
 	for hook in .claude/hooks/*.sh .claude/hooks/*.js .claude/hooks/*.py; do \
 		[ -f "$$hook" ] || continue; \
 		name=$$(basename "$$hook"); \
-		case "$$name" in session-init.sh) continue;; esac; \
 		if [ ! -f "src/superclaude/hooks/scripts/$$name" ]; then \
 			echo "  ❌ MISSING in src/superclaude/hooks/scripts/: $$name (not distributable!)"; \
 			drift=1; \
diff --git a/docs/designs/worktree-write-boundary.md b/docs/designs/worktree-write-boundary.md
index 4b945a713d..8292672938 100644
--- a/docs/designs/worktree-write-boundary.md
+++ b/docs/designs/worktree-write-boundary.md
@@ -58,7 +58,7 @@ A "governed session" below is a session that an issue claim started at a launch
 | `run-ledger-record.sh` | Not registered in hooks.json. Its header says another project registers it on PostToolUse for Bash. | Records a newly created orchestration run in a ledger. | No. It runs after the tool and never blocks. |
 | `sc-recommend-phase0.sh` | hooks.json: PreToolUse (matcher `Skill`) | Prints a reminder when one named skill is invoked. | No. It is advisory and never blocks. |
 | `worker-stop-guard.sh` | hooks.json: Stop | Logs each stop of a dispatched worker, and can block the stop only in its enforce mode. | No. It checks the stopping of workers, not writes. |
-| `session-init.sh` (source: `src/superclaude/scripts/session-init.sh`; not one of the two start hooks named above) | hooks.json: SessionStart (no matcher) | Prints the Git state and a short list of services at session start. | No. It only prints text; as read today it writes no file. |
+| `session-init.sh` (source: `src/superclaude/hooks/scripts/session-init.sh`; not one of the two start hooks named above) | hooks.json: SessionStart (no matcher) | Prints the Git state and a short list of services at session start. | No. It only prints text; as read today it writes no file. |
 | `session-start.sh` (source: `src/superclaude/skills/ccsession-tag/hooks/session-start.sh`) | hooks.json: SessionStart (matcher `startup\|resume`) | Appends the session id to the environment file the client names, then runs `session-name.sh`. | No. It checks no write. It writes outside the checkout itself: the client's environment file (script line 35), and everything `session-name.sh` writes. |
 | `session-name.sh` (source: `src/superclaude/skills/ccsession-tag/hooks/session-name.sh`) | hooks.json: UserPromptSubmit and SessionEnd | Keeps the saved name of the session in step with its name in the client, by calling the helper program `src/superclaude/skills/ccsession-tag/ccsession`. | No. It checks no write. Through the helper it writes outside the checkout: the repository's session name list under `$HOME/.claude/projects/`, a tab-title cache and a tab state folder (the allowlist section gives the lines). |
 
diff --git a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
index b57ba471bf..69effcb865 100644
--- a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
+++ b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
@@ -1571,7 +1571,7 @@ Paths in the source column are relative to the repository root. `src/superclaude
 | Skills | `src/superclaude/skills/<folder>/` | `~/.claude/skills/<folder>/SKILL.md` | `.claude/skills/<folder>/SKILL.md` |
 | Core files | `src/superclaude/core/*.md` | `~/.claude/<FILE>.md` | none |
 | Worker contract | `src/superclaude/core/WORKER-CONTRACT.md` | `~/.claude/WORKER-CONTRACT.md` | none |
-| Hook scripts | `src/superclaude/hooks/scripts/`, and `src/superclaude/scripts/session-init.sh` | `~/.claude/hooks/` | `.claude/hooks/` |
+| Hook scripts | `src/superclaude/hooks/scripts/` | `~/.claude/hooks/` | `.claude/hooks/` |
 | Templates | `src/superclaude/templates/` | `~/.claude/templates/` | `.claude/templates/` |
 
 - The `README.md` in the commands and agents folders is not a command or an agent, and `make sync-dev` does not copy it.
diff --git a/docs/developer-guide/session-memory.md b/docs/developer-guide/session-memory.md
index 536995d13e..1b0fe5cc28 100644
--- a/docs/developer-guide/session-memory.md
+++ b/docs/developer-guide/session-memory.md
@@ -69,7 +69,7 @@ Subfolder keys follow the same split. For example, `/sc:reflect` overwrites `ref
 - **End:** write `last_session.md`, `next_actions.md` and `pm_context.md` (`sc-pm-protocol/SKILL.md:52-54`).
 - **Learning files:** solutions, patterns and mistakes go under `learning/solutions/`, `learning/patterns/` and `learning/mistakes/` (`sc-pm-protocol/SKILL.md:115,159,168`); the general key pattern `[category]/[subcategory]/[identifier]` maps to `.superclaude/memory/[category]/[subcategory]/[identifier].md` (`sc-pm-protocol/SKILL.md:132`).
 
-`pm.md:12` says the PM agent does not start by itself at session start and does not restore saved memory by itself, and `pm.md:16` (and `pm-agent.md:13`) say `/sc:pm` restores context at the start of that run. No hook restores memory either: none of the SessionStart hooks in `src/superclaude/hooks/hooks.json:3-43` reads `.superclaude/memory/`, and `src/superclaude/scripts/session-init.sh` (the first SessionStart hook) does not mention memory. The restore happens only when the PM agent or the `sc:pm-protocol` skill is loaded into the session and Claude follows its instructions.
+`pm.md:12` says the PM agent does not start by itself at session start and does not restore saved memory by itself, and `pm.md:16` (and `pm-agent.md:13`) say `/sc:pm` restores context at the start of that run. No hook restores memory either: none of the SessionStart hooks in `src/superclaude/hooks/hooks.json:3-43` reads `.superclaude/memory/`, and `src/superclaude/hooks/scripts/session-init.sh` (the first SessionStart hook) does not mention memory. The restore happens only when the PM agent or the `sc:pm-protocol` skill is loaded into the session and Claude follows its instructions.
 
 ### Other skills
 
diff --git a/docs/developer-guide/technical-architecture.md b/docs/developer-guide/technical-architecture.md
index 9c619e3b49..39c74a25f3 100644
--- a/docs/developer-guide/technical-architecture.md
+++ b/docs/developer-guide/technical-architecture.md
@@ -67,7 +67,7 @@ The lists below give counts rather than every file name. The counts are for tag
 │                                   # of pragmatic.md; sent to subagents by pragmatic-subagent.js
 │                                   # (regenerate: `uv run python src/superclaude/cli/pragmatic_helper.py --write`)
 ├── hooks/                          # Hook scripts deposited by install_hooks
-│   ├── session-init.sh             # Pre-existing init script (legacy)
+│   ├── session-init.sh             # SessionStart banner: git state and token-budget reminder
 │   ├── freshness-session-start.sh  # SessionStart envelope (startup + resume branches)
 │   ├── freshness-user-prompt.sh    # Per-turn <session-context> envelope injection
 │   ├── freshness-pre-edit.sh       # PreToolUse gate: blocks Edit/Write against unread/stale files
diff --git a/src/superclaude/cli/install_hooks.py b/src/superclaude/cli/install_hooks.py
index bb5d7d1377..f03865e3f1 100644
--- a/src/superclaude/cli/install_hooks.py
+++ b/src/superclaude/cli/install_hooks.py
@@ -35,9 +35,10 @@ from .install_keep import _backup_target, backup_if_differs
 # that the installer copies to ~/.claude/hooks/. Its name is historical: the list
 # began with the freshness scripts and now holds the guards and other hooks too.
 # `make verify-sync` requires every script under src/superclaude/hooks/scripts/
-# to be listed here. session-init.sh lives in src/superclaude/scripts/
-# (pre-existing single-script) and is copied from there.
+# to be listed here.
 _FRESHNESS_SCRIPTS = [
+    # SessionStart banner: git state and a token-budget reminder.
+    "session-init.sh",
     "freshness-session-start.sh",
     "freshness-user-prompt.sh",
     "freshness-pre-edit.sh",
@@ -101,7 +102,6 @@ _FRESHNESS_SCRIPTS = [
     # only in enforce (owner switch); every failure to check is `unavailable`, always exit 0.
     "ask-format-check.sh",
 ]
-_LEGACY_SCRIPTS = ["session-init.sh"]
 
 # Seed data files: shipped as <src_name> in src/superclaude/hooks/, deployed to
 # ~/.claude/<dest_name> on install ONLY when no such file exists at the destination.
@@ -182,7 +182,6 @@ def install_hooks(
     hooks_dir = target_path.parent / "hooks"
     source_hooks_json = _get_hooks_source()
     source_scripts_dir = _get_hooks_scripts_source()
-    legacy_scripts_dir = _get_legacy_scripts_source()
 
     if not source_hooks_json.exists():
         return False, f"Source hooks.json not found: {source_hooks_json}"
@@ -199,7 +198,6 @@ def install_hooks(
 
     copied, skipped, failed = _copy_scripts(
         source_scripts_dir,
-        legacy_scripts_dir,
         hooks_dir,
         force=force,
     )
@@ -258,8 +256,7 @@ def install_hooks(
 
 
 def _copy_scripts(
-    freshness_dir: Path,
-    legacy_dir: Path | None,
+    scripts_dir: Path,
     dest: Path,
     *,
     force: bool,
@@ -271,12 +268,7 @@ def _copy_scripts(
     # Build (source_path, dest_name) list
     sources: list[Tuple[Path, str]] = []
     for name in _FRESHNESS_SCRIPTS:
-        sources.append((freshness_dir / name, name))
-    if legacy_dir is not None:
-        for name in _LEGACY_SCRIPTS:
-            src = legacy_dir / name
-            if src.exists():
-                sources.append((src, name))
+        sources.append((scripts_dir / name, name))
 
     for src, dest_name in sources:
         dest_file = dest / dest_name
@@ -633,12 +625,3 @@ def _deploy_seed_files(
             # Intentionally silent — telemetry path is per-hook, not per-install.
             pass
     return copied, skipped
-
-
-def _get_legacy_scripts_source() -> Path | None:
-    """Locate src/superclaude/scripts/ for the pre-existing session-init.sh."""
-    package_root = Path(__file__).resolve().parent.parent
-    candidate = package_root / "scripts"
-    if candidate.exists():
-        return candidate
-    return None
diff --git a/src/superclaude/scripts/session-init.sh b/src/superclaude/hooks/scripts/session-init.sh
similarity index 100%
rename from src/superclaude/scripts/session-init.sh
rename to src/superclaude/hooks/scripts/session-init.sh
diff --git a/src/superclaude/scripts/README.md b/src/superclaude/scripts/README.md
index 8806cac9bc..5b1e898b99 100644
--- a/src/superclaude/scripts/README.md
+++ b/src/superclaude/scripts/README.md
@@ -4,7 +4,7 @@ This directory contains utility scripts.
 
 ## Files
 
-- **session-init.sh** - Session initialization script
+- **ic** - Launches `claude` with configurable model aliases
 
 ## Important
 
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
index b9d306dfe6..799abf41ab 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
@@ -18,7 +18,7 @@
 | G14 | Specialist agents and confidence | skill:confidence-check, agent:backend-architect, agent:devops-architect, agent:performance-engineer, agent:python-expert, agent:quality-engineer, agent:refactoring-expert, agent:requirements-analyst, agent:security-engineer, agent:self-review, agent:socratic-mentor, agent:system-architect, agent:technical-writer, agent:rf-qa, agent:rf-qa-qualitative | docs/testing/release/G14-specialist-agents.md | src/*/skills/confidence-check/**, src/*/agents/backend-architect.md, src/*/agents/devops-architect.md, src/*/agents/performance-engineer.md, src/*/agents/python-expert.md, src/*/agents/quality-engineer.md, src/*/agents/refactoring-expert.md, src/*/agents/requirements-analyst.md, src/*/agents/security-engineer.md, src/*/agents/self-review.md, src/*/agents/socratic-mentor.md, src/*/agents/system-architect.md, src/*/agents/technical-writer.md, src/*/agents/rf-qa.md, src/*/agents/rf-qa-qualitative.md, src/*/pm_agent/**, src/*/execution/**, src/*/pytest_plugin.py | no | Simple |
 | G15 | Freshness hooks | hook:freshness-session-start.sh, hook:freshness-user-prompt.sh, hook:freshness-pre-edit.sh, hook:freshness-post-read.sh, hook:freshness-subagent-start.sh, hook:freshness-subagent-stop.sh, hook:auggie-flag-clear.sh | docs/testing/release/G15-freshness-hooks.md | src/*/hooks/scripts/freshness-session-start.sh, src/*/hooks/scripts/freshness-user-prompt.sh, src/*/hooks/scripts/freshness-pre-edit.sh, src/*/hooks/scripts/freshness-post-read.sh, src/*/hooks/scripts/freshness-subagent-start.sh, src/*/hooks/scripts/freshness-subagent-stop.sh, src/*/hooks/scripts/auggie-flag-clear.sh, src/*/hooks/hooks.json, src/*/core/BASH_INSPECTION_POLICY.md | no | Medium |
 | G16 | Guard and launch hooks | hook:block-bare-python.sh, hook:require-orca-worktree-agent.sh, hook:reject-workspace-writes.sh, hook:sc-recommend-phase0.sh, hook:launch-job-identity.sh, hook:launch-level-guard.sh, hook:launch-level-pre-push.sh, hook:estimate-agent-guard.sh, hook:worker-stop-guard.sh, hook:run-ledger-record.sh, hook:ask-format-check.sh, hook:block-detached-background.sh, hook:coordinator-project-guard.py | docs/testing/release/G16-guard-hooks.md | src/*/hooks/scripts/block-bare-python.sh, src/*/hooks/scripts/require-orca-worktree-agent.sh, src/*/hooks/scripts/reject-workspace-writes.sh, src/*/hooks/scripts/sc-recommend-phase0.sh, src/*/hooks/scripts/launch-job-identity.sh, src/*/hooks/scripts/launch-level-guard.sh, src/*/hooks/scripts/launch-level-pre-push.sh, src/*/hooks/scripts/estimate-agent-guard.sh, src/*/hooks/scripts/worker-stop-guard.sh, src/*/hooks/scripts/run-ledger-record.sh, src/*/hooks/scripts/ask-format-check.sh, src/*/hooks/scripts/block-detached-background.sh, src/*/hooks/scripts/coordinator-project-guard.py, src/*/hooks/hooks.json | no | Medium |
-| G17 | Session start and ccsession | skill:ccsession-tag, hook:session-init.sh, hook:codegraph-session-start.sh, hook:pragmatic-subagent.js, hook:ccsession-session-start.sh, hook:ccsession-session-name.sh | docs/testing/release/G17-session-ccsession.md | src/*/skills/ccsession-tag/**, src/*/scripts/session-init.sh, src/*/hooks/scripts/codegraph-session-start.sh, src/*/hooks/scripts/pragmatic-subagent.js, src/*/skills/ccsession-tag/hooks/session-start.sh, src/*/skills/ccsession-tag/hooks/session-name.sh, src/*/hooks/hooks.json, src/*/cli/ic.py, src/*/output-styles/pragmatic.md | no | Medium |
+| G17 | Session start and ccsession | skill:ccsession-tag, hook:session-init.sh, hook:codegraph-session-start.sh, hook:pragmatic-subagent.js, hook:ccsession-session-start.sh, hook:ccsession-session-name.sh | docs/testing/release/G17-session-ccsession.md | src/*/skills/ccsession-tag/**, src/*/hooks/scripts/session-init.sh, src/*/hooks/scripts/codegraph-session-start.sh, src/*/hooks/scripts/pragmatic-subagent.js, src/*/skills/ccsession-tag/hooks/session-start.sh, src/*/skills/ccsession-tag/hooks/session-name.sh, src/*/hooks/hooks.json, src/*/cli/ic.py, src/*/output-styles/pragmatic.md | no | Medium |
 | G18 | Installer, doctor, MCP, version | cli:install, cli:install-skill, cli:update, cli:doctor, cli:mcp, cli:version | docs/testing/release/G18-installer-doctor.md | src/*/cli/m?in.py, src/*/cli/install*, src/*/cli/doctor.py, src/*/core/PRINCIPLES.md, src/*/core/RULES.md, src/*/rules/**, src/*/templates/**, update.sh, pyproject.toml | no | Medium |
 | C1 | CI green on the staging head |  | docs/testing/release/XC-cross-cutting.md | ** | yes | Simple |
 | B1 | Release build on the staging head |  | docs/testing/release/XC-cross-cutting.md | ** | no | Medium |
diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index 4e1fe8f714..ecd3dfaf34 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -51,9 +51,7 @@ def fake_source_hooks(tmp_path, monkeypatch):
     pkg_root = tmp_path / "pkg"
     hooks_pkg = pkg_root / "hooks"
     scripts_pkg = hooks_pkg / "scripts"
-    legacy_scripts_pkg = pkg_root / "scripts"
     scripts_pkg.mkdir(parents=True)
-    legacy_scripts_pkg.mkdir(parents=True)
 
     hooks_json = {
         "hooks": {
@@ -86,6 +84,7 @@ def fake_source_hooks(tmp_path, monkeypatch):
     (hooks_pkg / "hooks.json").write_text(json.dumps(hooks_json, indent=2))
 
     for name in [
+        "session-init.sh",
         "freshness-session-start.sh",
         "freshness-user-prompt.sh",
         "freshness-pre-edit.sh",
@@ -110,7 +109,6 @@ def fake_source_hooks(tmp_path, monkeypatch):
         "ask-format-check.sh",
     ]:
         (scripts_pkg / name).write_text("#!/usr/bin/env bash\nexit 0\n")
-    (legacy_scripts_pkg / "session-init.sh").write_text("#!/usr/bin/env bash\nexit 0\n")
 
     # Seed data file (auggie-first-hook-proposal-v2.1.md §8): example file lives in
     # hooks/ root, not hooks/scripts/. _deploy_seed_files() copies it to the user's
@@ -127,10 +125,6 @@ def fake_source_hooks(tmp_path, monkeypatch):
         "superclaude.cli.install_hooks._get_hooks_scripts_source",
         lambda: scripts_pkg,
     )
-    monkeypatch.setattr(
-        "superclaude.cli.install_hooks._get_legacy_scripts_source",
-        lambda: legacy_scripts_pkg,
-    )
     monkeypatch.setattr(
         "superclaude.cli.install_hooks._get_hooks_source_root",
         lambda: hooks_pkg,
diff --git a/tests/cli/test_settings_write_safety.py b/tests/cli/test_settings_write_safety.py
index 91a9d78cb7..8aa3572eb0 100644
--- a/tests/cli/test_settings_write_safety.py
+++ b/tests/cli/test_settings_write_safety.py
@@ -80,9 +80,7 @@ def shipped(tmp_path, monkeypatch, mods):
     """A small stand-in for the shipped hooks; returns its scripts folder."""
     hooks_pkg = tmp_path / "pkg" / "hooks"
     scripts = hooks_pkg / "scripts"
-    legacy = tmp_path / "pkg" / "scripts"
     scripts.mkdir(parents=True)
-    legacy.mkdir(parents=True)
     registration = {
         "matcher": "Edit|Write",
         "hooks": [
@@ -94,12 +92,10 @@ def shipped(tmp_path, monkeypatch, mods):
     )
     for name in mods.hooks._FRESHNESS_SCRIPTS:
         (scripts / name).write_text(SHIPPED, encoding="utf-8")
-    (legacy / "session-init.sh").write_text(SHIPPED, encoding="utf-8")
     monkeypatch.setattr(
         mods.hooks, "_get_hooks_source", lambda: hooks_pkg / "hooks.json"
     )
     monkeypatch.setattr(mods.hooks, "_get_hooks_scripts_source", lambda: scripts)
-    monkeypatch.setattr(mods.hooks, "_get_legacy_scripts_source", lambda: legacy)
     monkeypatch.setattr(mods.hooks, "_get_hooks_source_root", lambda: hooks_pkg)
     return scripts
 
diff --git a/tests/skills/test_release_testing_coverage.py b/tests/skills/test_release_testing_coverage.py
index 0ac524f50b..4c5e63a54c 100644
--- a/tests/skills/test_release_testing_coverage.py
+++ b/tests/skills/test_release_testing_coverage.py
@@ -133,7 +133,7 @@ def shipped_names() -> dict[str, str]:
     """Every shipped name (written as in the catalogue) and where the installer lists it."""
     from superclaude.cli.install_agents import list_available_agents
     from superclaude.cli.install_commands import list_available_commands
-    from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS, _LEGACY_SCRIPTS
+    from superclaude.cli.install_hooks import _FRESHNESS_SCRIPTS
     from superclaude.cli.install_skill import list_available_skills
     from superclaude.cli.main import main
 
@@ -143,7 +143,6 @@ def shipped_names() -> dict[str, str]:
         ("agent", "list_available_agents()", list_available_agents()),
         ("skill", "list_available_skills()", list_available_skills()),
         ("hook", "_FRESHNESS_SCRIPTS", _FRESHNESS_SCRIPTS),
-        ("hook", "_LEGACY_SCRIPTS", _LEGACY_SCRIPTS),
         ("cli", "main.commands", sorted(main.commands)),
     ):
         for name in found:
diff --git a/tests/unit/test_cli_install.py b/tests/unit/test_cli_install.py
index 2b829cb4b3..967ddbc8f8 100644
--- a/tests/unit/test_cli_install.py
+++ b/tests/unit/test_cli_install.py
@@ -128,7 +128,7 @@ scripts/freshness-post-read.sh scripts/freshness-pre-edit.sh
 scripts/freshness-session-start.sh scripts/freshness-subagent-start.sh
 scripts/freshness-subagent-stop.sh scripts/freshness-user-prompt.sh
 scripts/pragmatic-subagent.js scripts/reject-workspace-writes.sh
-scripts/require-orca-worktree-agent.sh scripts/sc-recommend-phase0.sh
+scripts/require-orca-worktree-agent.sh scripts/sc-recommend-phase0.sh scripts/session-init.sh
 """
     ),
     "output-styles": _names(
@@ -153,7 +153,7 @@ prompts/recruiting_expert_worker_prompt.md
     ),
     "scripts": _names(
         """
-README.md __init__.py ic session-init.sh
+README.md __init__.py ic
 """
     ),
     "skills": _names(
@@ -822,6 +822,29 @@ def test_removed_clean_command_names_script_not_packaged():
     assert not (PKG / "scripts/clean_command_names.py").exists()
 
 
+def test_session_init_installs_from_the_hooks_scripts_folder(tmp_path, _isolated_home):
+    """session-init.sh lives with the other hook scripts (issue 1775)."""
+    source = PKG / "hooks/scripts/session-init.sh"
+    assert "session-init.sh" in hooks_mod._FRESHNESS_SCRIPTS
+    assert source.exists()
+    assert not (PKG / "scripts/session-init.sh").exists()
+
+    settings = tmp_path / "target" / "settings.json"
+    success, message = hooks_mod.install_hooks(target_path=settings, force=True)
+
+    assert success is True, message
+    installed = settings.parent / "hooks/session-init.sh"
+    assert installed.read_bytes() == source.read_bytes()
+    assert installed.stat().st_mode & 0o777 == 0o755
+    registered = [
+        hook["command"]
+        for groups in json.loads(settings.read_text())["hooks"].values()
+        for group in groups
+        for hook in group["hooks"]
+    ]
+    assert "~/.claude/hooks/session-init.sh" in registered
+
+
 # Installer source lookups and the package-relative path each must resolve to.
 _RESOLVERS = {
     "core": (core_mod._get_core_source, "core"),
@@ -830,7 +853,6 @@ _RESOLVERS = {
     "templates": (templates_mod._get_templates_source, "templates"),
     "hooks-json": (hooks_mod._get_hooks_source, "hooks/hooks.json"),
     "hooks-scripts": (hooks_mod._get_hooks_scripts_source, "hooks/scripts"),
-    "hooks-legacy-scripts": (hooks_mod._get_legacy_scripts_source, "scripts"),
     "hooks-seed-root": (hooks_mod._get_hooks_source_root, "hooks"),
     "rules": (lambda: user_setup_mod._package_dir("rules"), "rules"),
     "output-styles": (
@@ -914,12 +936,11 @@ def _install_templates(target):
 
 def _install_hooks(target):
     result = hooks_mod.install_hooks(target_path=target / "settings.json", force=True)
-    assert "session-init.sh" in _PACKAGE_RESOURCES["scripts"]
     expected = [
         "hooks/" + n.split("/", 1)[1]
         for n in _PACKAGE_RESOURCES["hooks"]
         if n.startswith("scripts/")
-    ] + ["hooks/session-init.sh", "settings.json"]
+    ] + ["settings.json"]
     for src_name, dest_name in hooks_mod._SEED_FILES:
         assert src_name in _PACKAGE_RESOURCES["hooks"], src_name
         expected.append(dest_name)
