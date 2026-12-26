# Wave 1.6 branch B (configuration that governs the guards' output), as returned by the worker, condensed by line

degraded: false.

```json
{"branch": "B", "query_target": "logging, debug and stderr routing for launch-level-guard.sh and require-orca-worktree-agent.sh", "hits": [
 {"config_path": "src/superclaude/hooks/hooks.json", "config_type": "pipeline_config", "framework": "bash", "effective_level": "n/a", "snippet": "matcher Bash; command ~/.claude/hooks/require-orca-worktree-agent.sh; timeout 3", "location": "src/superclaude/hooks/hooks.json:106-111"},
 {"config_path": "src/superclaude/hooks/hooks.json", "config_type": "pipeline_config", "framework": "bash", "effective_level": "n/a", "snippet": "PreToolUse matcher for Bash, Skill, Agent, Task, Edit, Write, Monitor and others; command ~/.claude/hooks/launch-level-guard.sh; timeout 5", "location": "src/superclaude/hooks/hooks.json:146-151"},
 {"config_path": "src/superclaude/hooks/hooks.json", "config_type": "pipeline_config", "framework": "bash", "effective_level": "n/a", "snippet": "UserPromptSubmit entry, no matcher; command ~/.claude/hooks/launch-level-guard.sh; timeout 5", "location": "src/superclaude/hooks/hooks.json:63-70"},
 {"config_path": "src/superclaude/hooks/scripts/launch-level-guard.sh", "config_type": "env_var", "framework": "bash", "effective_level": "n/a", "snippet": "export LC_ALL=C; set -u -o pipefail; set -f; umask 077", "location": "src/superclaude/hooks/scripts/launch-level-guard.sh:13-16"},
 {"config_path": "src/superclaude/hooks/scripts/launch-level-guard.sh", "config_type": "env_var", "framework": "bash", "effective_level": "n/a", "snippet": "LL_STORE=\"${HOME:-}/$LL_S1/$LL_S2/$LL_S3\"", "location": "src/superclaude/hooks/scripts/launch-level-guard.sh:23"},
 {"config_path": "src/superclaude/hooks/scripts/require-orca-worktree-agent.sh", "config_type": "file", "framework": "bash", "effective_level": "n/a", "snippet": "jq ... 2>/dev/null | LC_ALL=C awk \"$SCANNER\" 2>/dev/null)\" || WORD=\"\"", "location": "src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:346-347"},
 {"config_path": "tests/hooks/test_launch_level_guard.py", "config_type": "pipeline_config", "framework": "bash", "effective_level": "n/a", "snippet": "subprocess.run([BASH, str(script)], input=stdin, capture_output=True, env=_env(home, bindir), timeout=10)", "location": "tests/hooks/test_launch_level_guard.py:127-147"},
 {"config_path": "tests/hooks/test_require_orca_worktree_agent.py", "config_type": "pipeline_config", "framework": "bash", "effective_level": "n/a", "snippet": "subprocess.run([BASH, str(HOOK)], input=stdin, capture_output=True, env=env, timeout=10)", "location": "tests/hooks/test_require_orca_worktree_agent.py:41-48"}
], "reachability_verdicts": [
 {"file_path": "src/superclaude/hooks/scripts/launch-level-guard.sh", "line": 148, "verdict": "reaches_sink"},
 {"file_path": "src/superclaude/hooks/scripts/require-orca-worktree-agent.sh", "line": 351, "verdict": "reaches_sink"}
], "degraded": false}
```

Worker notes:

- Both scripts print a refusal straight to stderr and exit 2; both test helpers capture the exit code and the full stderr. That Claude Code shows the stderr of an exit-2 hook to the model comes from the scripts' own header comments, not from a test here.
- No debug switch exists; the only environment inputs are `HOME` (launch guard, for its record folder) and `LC_ALL`, which both scripts set themselves.
- The launch-guard test PATH holds only cat, sed, tr, mkdir, mv, ln, rm and jq (`tests/hooks/test_launch_level_guard.py:117-119`), so the guard cannot start any other program in tests.
- Nothing filters a refusal. The silent side is "allow": a name the scanner does not recognise gives exit 0 with empty stderr.
- Registration timeouts are 3 seconds (worktree guard) and 5 seconds (launch guard), no `onFailure` key. Whether a hook that times out lets the call through is unverified by the worker.
