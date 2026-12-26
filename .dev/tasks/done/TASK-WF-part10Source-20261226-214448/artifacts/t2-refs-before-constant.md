argv: git grep -n -w -F BASH_INSPECTION_POLICY -- '*.py'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=23 of=23 truncated=no
raw: .dev/evidence/TASK-WF-part10Source-20261226-212827/t2-refs-before-constant-20261226T220251Z-1180b993.log sha256=1180b993f935572cc4002b9a8ba5090d26f7327862ce12cfeb21813368d653a2 bytes=3305 lines=23 redactions=0
@@ raw 1-23 sha256=1180b993f935572cc4002b9a8ba5090d26f7327862ce12cfeb21813368d653a2
.dev/archive/worktree-reports-20261126/pilot-agent-type-hook/.dev/eval-workspaces/769-pilot-agent-type-hook/test_subagent_start_skip_policy.py:20:POLICY = REPO_ROOT / "src/superclaude/core/BASH_INSPECTION_POLICY.md"
.dev/archive/worktree-reports-20261126/pilot-agent-type-hook/.dev/eval-workspaces/769-pilot-agent-type-hook/test_subagent_start_skip_policy.py:21:IMPORT_LINE = "@BASH_INSPECTION_POLICY.md"
.dev/issues/757/worker-brainstorm/startup-trim/2-project-claude-md/union_savings.py:75:        elif p.endswith("BASH_INSPECTION_POLICY.md"):
.dev/issues/757/worker-brainstorm/startup-trim/4-user-claude-md/m1_dup.py:13:    p=[v for k,v in inf.items() if k.endswith('BASH_INSPECTION_POLICY.md')]
.dev/issues/757/worker-brainstorm/startup-trim/4-user-claude-md/m2_types.py:6:    inf=d.get('instr_files',{}); p=any(k.endswith('BASH_INSPECTION_POLICY.md') for k in inf)
.dev/issues/757/worker-brainstorm/startup-trim/scripts/s13_final.py:23:    ("BASH_INSPECTION_POLICY.md (CLAUDE.md import + SubagentStart hook copy)", lambda k: k in ("instr_file:~/.claude/BASH_INSPECTION_POLICY.md (user import)", "hook:SubagentStart:ctx:bash_policy")),
.dev/issues/757/worker-brainstorm/startup-trim/scripts/s14_verify.py:8:for p in [H / ".claude/CLAUDE.md", R / "src/superclaude/core/CLAUDE.md", H / ".claude/BASH_INSPECTION_POLICY.md", R / "src/superclaude/core/BASH_INSPECTION_POLICY.md",
.dev/issues/757/worker-brainstorm/startup-trim/scripts/s16_tables.py:29:    "BASH_INSPECTION_POLICY.md (CLAUDE.md import + SubagentStart hook copy)": ("BASH_INSPECTION_POLICY.md (twice in subagents)", "our repository files", True,
.dev/issues/757/worker-brainstorm/startup-trim/scripts/s16_tables.py:31:        "`src/superclaude/core/BASH_INSPECTION_POLICY.md` (4,835 characters) imported by `~/.claude/CLAUDE.md`; copied again into every subagent by `src/superclaude/hooks/scripts/freshness-subagent-start.sh`"),
src/superclaude/cli/install_core.py:17:        "BASH_INSPECTION_POLICY.md",
src/superclaude/cli/prompt_policy.py:5:_POLICY_NAME = "BASH_INSPECTION_POLICY.md"
src/superclaude/cli/prompt_policy.py:17:BASH_INSPECTION_POLICY = load_bash_inspection_policy()
tests/cli/test_bash_inspection_policy.py:9:    BASH_INSPECTION_POLICY,
tests/cli/test_bash_inspection_policy.py:20:    assert policy == BASH_INSPECTION_POLICY
tests/cli/test_bash_inspection_policy.py:33:    assert "@BASH_INSPECTION_POLICY.md" in claude_md
tests/cli/test_bash_inspection_policy.py:40:    installed = (target / "BASH_INSPECTION_POLICY.md").read_text(encoding="utf-8")
tests/cli/test_bash_inspection_policy.py:41:    assert installed.strip() == BASH_INSPECTION_POLICY
tests/cli/test_bash_inspection_policy.py:44:    assert "BASH_INSPECTION_POLICY.md" in install_core.list_installed_core_files()
tests/core/test_claude_md_routing_block.py:57:    assert imports == ["BASH_INSPECTION_POLICY.md"]
tests/hooks/test_freshness_subagent_start_policy.py:16:POLICY = REPO_ROOT / "src/superclaude/core/BASH_INSPECTION_POLICY.md"
tests/hooks/test_freshness_subagent_start_policy.py:123:_IMPORT = "@BASH_INSPECTION_POLICY.md\n"
tests/hooks/test_freshness_subagent_start_policy.py:186:        "see @BASH_INSPECTION_POLICY.md for details\n",
tests/unit/test_cli_install.py:107:BASH_INSPECTION_POLICY.md BUSINESS_PANEL_EXAMPLES.md BUSINESS_SYMBOLS.md CLAUDE.md
