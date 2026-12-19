# Enrichment: codebase and documentation facts (quality_tier: fallback_1 = native Read/Grep/Bash; research was `none`, web checks were requested by the lead and are generic)

## Measured here (sizes only; scripts `m1_dup.py`, `m2_types.py`, results `m1-dup-result.txt`, `m2-types-result.txt`)
- Subagent sessions in the stored transcripts: 10,577. With the policy import: 9,379. With the SubagentStart hook copy: 9,574. Hook copy without the import: 195. Import without the hook copy: 0.
- Main sessions: 2,180; policy import in 2,085; 52 have neither CLAUDE.md nor the import.
- Agent types with the hook copy and no import: Explore 35 of 35, Plan 11 of 11, self-review 2 of 2, plus about 90 one-off named agents (older or other-project sessions). General-purpose: import in 3,845 of 3,870 hook copies (99.4 percent). Custom agents: 91 to 99 percent.
- The 156 subagent sessions with a user CLAUDE.md but no import are from before the import existed.
- User CLAUDE.md in stored requests: median 14,339 characters (older, larger versions); today's installed file is 10,591 bytes (10,558 characters).

## Section sizes (characters, by heading split; `uv run python` one-off)
Installed `~/.claude/CLAUDE.md` (10,558): title 63; Python Environment 322; MCP Servers 2,400 (of which the codegraph paragraph, source line 29, is 1,264); Core Rules 1,938; Orca session launches 1,173; Key Docs 327; How to choose a workflow 2,004; Context freshness 411 + 576 + 328 + 694 + 322 = 2,331.
Source `src/superclaude/core/CLAUDE.md` (13,480): same, except Core Rules 1,927, Orca 1,205 and How to choose a workflow 4,905 (level-table rows 2 and 3 = 789 + 1,436 characters, hard-limit paragraph 602, closing paragraph 552).
Policy (4,831): header 305; Mandatory trigger 858; Eligibility 821; Never batch 1,078; Batch contract 1,323; Freshness and enforcement 446.

## Code facts
- `src/superclaude/hooks/scripts/freshness-subagent-start.sh`: counts the subagent, then prints `{hookSpecificOutput:{hookEventName:"SubagentStart",additionalContext:<whole policy>}}`; fail-open; registered with `timeout: 1` in `src/superclaude/hooks/hooks.json` and `~/.claude/settings.json`. It ignores `agent_type`.
- Pinning tests: `tests/hooks/test_freshness_subagent_start_policy.py` (output equals the whole policy file; fail-open; counter; lock bound; registration synchronous), `tests/cli/test_bash_inspection_policy.py` (policy phrases, `@BASH_INSPECTION_POLICY.md` in core CLAUDE.md, install lists it), `tests/core/test_claude_md_routing_block.py` (level table byte-equal to HOW-WE-WORK.md; routing rule and `warn the user` text; the only import is the policy; removed sections stay removed; `| Flag (advisory) |`; row 3 phrases; "it must go through a written plan (level 3)"; "Managed workflow packages use `/sc:implement`"), `tests/core/test_orca_session_launch_guidance.py` (Orca paragraph in both copies), `tests/core/test_how_we_work_routing_table.py`, `tests/unit/test_cli_install.py`.
- Guard text for codegraph (never run status/index/sync while init runs) already exists in `src/superclaude/core/CODEGRAPH.md` item 7.

## Documentation (generic queries; code.claude.com)
- CLAUDE.md files that load at launch are delivered whole (up to 4 MiB); subdirectory CLAUDE.md files load on demand. Source: https://code.claude.com/docs/en/memory
- `claudeMdExcludes` skips named CLAUDE.md files by path; it cannot scope by session type. Same page.
- Same page says some subagents "start without project instructions". Matches the Explore and Plan finding.
- SubagentStart hooks cannot block creation; `additionalContext` is added to the subagent's context before its first prompt; hook input carries `agent_id` and `agent_type` (matcher filters on `agent_type`). Source: https://code.claude.com/docs/en/hooks
- Imports: eager expansion confirmed by measurement (the import text is in the first request of 9,379 subagents); the documented import depth limit was not fetched (UNVERIFIED).
