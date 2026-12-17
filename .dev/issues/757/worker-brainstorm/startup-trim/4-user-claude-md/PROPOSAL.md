# Rank 4: user-level CLAUDE.md and the doubled Bash policy

Folder: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/4-user-claude-md/`. Method: brainstorm run inline by one agent (no agents were spawned, owner-authorized; the scoring in `nested/adversarial-1/debate-transcript.md` is one agent's, and the `sonnet,haiku` model rotation did not happen). Percentages use the lead's rule: 1,000 tokens saved in every session is about 0.36 percent of the bill.

## 1. The part, its size, who pays

- `~/.claude/CLAUDE.md`: 10,591 bytes installed, about 3,900 Claude tokens; median 5,258 tokens where present; 1.61 percent of the bill (0.55 main, 1.05 subagent). The source `src/superclaude/core/CLAUDE.md` is 13,513 bytes: the next install adds about 1,070 tokens per session (about 0.39 percent) unless trimmed first.
- `BASH_INSPECTION_POLICY.md`: 4,835 bytes, about 1,780 Claude tokens per copy; 0.90 percent. Main sessions pay one copy (import). Subagents pay two: the import and the SubagentStart hook copy. Measured in the stored first requests: of 10,577 subagent sessions, 9,379 carry both copies, 195 only the hook copy, none only the import (`enrichment/m1-dup-result.txt`).
- The hook copy is not always a duplicate: built-in Explore (35 of 35 sessions) and Plan (11 of 11) subagents get no CLAUDE.md, so for them the hook is the only source (`enrichment/m2-types-result.txt`). General-purpose: 3,845 of 3,870 have the import (99.4 percent).
- Official docs (code.claude.com/docs/en/memory, /hooks): CLAUDE.md files loaded at launch arrive whole; `claudeMdExcludes` skips files by path and cannot scope by session type; some subagents start without project instructions; SubagentStart hooks cannot block, add `additionalContext` before the first prompt, and receive `agent_type`.

| Section (installed / source, characters) | Size | Class |
|---|---|---|
| Title + `@import` | 63 | must stay |
| Python Environment (UV) | 322 | must stay; duplicated in the project CLAUDE.md in IronClaude checkouts |
| MCP Servers: table | ~1,140 | must stay |
| MCP Servers: codegraph paragraph | 1,264 | most is duplicated in `CODEGRAPH.md` item 7 and the codegraph MCP instructions; the init and "never run status while init runs" warnings must stay in one line |
| Core Rules | 1,938 / 1,927 | must stay (rule 4 and the `/sc:` rule duplicate the project file, harmless) |
| Orca session launches | 1,173 / 1,205 | must stay (applies to all projects; partly repeats the project worktree rules) |
| Key Docs | 327 | must stay (pointers) |
| How to choose a workflow | 2,004 / 4,905 | level table is a test-pinned byte copy of HOW-WE-WORK.md: duplicated; rows 2 and 3 and the closing text add 2,900 bytes of elaboration |
| Context freshness discipline (5 triggers) | 2,331 | must stay (safety guard) |
| Policy: header 305, Mandatory trigger 858, Eligibility 821, Never batch 1,078, Freshness 446 | 3,508 | must stay |
| Policy: Batch contract | 1,323 | could be on demand, not recommended: it constrains generated scripts and tests pin its numbers |
| Policy second copy (hook) | 4,835 per subagent | duplicate in about 89 percent of subagents; stale: none found |

## 2. Options

| # | Option | Saving per session (low / mid / high tokens) | Share of bill |
|---|---|---|---|
| 1 | Do nothing | 0; install adds +1,070 | 0 (cost +0.39) |
| 2 | Conservative: SubagentStart hook skips its copy when the subagent type is known to receive CLAUDE.md | subagents: 1,070 / 1,365 / 1,780 | 0.3 (0.25 to 0.4) |
| 3 | Option 2 plus shrink the codegraph paragraph (about 700 bytes) | adds 155 / 210 / 260 to every session | 0.4 |
| 4 | Option 3 plus compact the elaboration cells of level-table rows 2 and 3 in HOW-WE-WORK.md and its copy (about 1,000 bytes) | adds 230 / 300 / 370 more | 0.5 |
| 5 | Remove the import; deliver the policy by SessionStart and SubagentStart hooks; move the workflow table and freshness text to on-demand files | 2,500 per session plus the duplicate | 1.0 to 1.3 |
| 6 | Option 2 plus Batch contract on demand | adds 300 / 370 / 490 | +0.13 |

Risk register (likelihood / severity / detection):

- Option 1: none new; the growth is certain and measured.
- Option 2: (a) a listed type does not really get CLAUDE.md and loses the policy: unlikely (list holds only types measured at 98 to 100 percent), severity low (the policy says it is not a security boundary), detected by the after-rollout script below. (b) `agent_type` missing for general-purpose: possible (not run here), result is no saving, never a loss, detected by the saving check. (c) SDK or settings-excluded subagents lose the policy: unlikely, low, same script. (d) Hook timeout is 1 second: a jq call adds milliseconds; the existing lock-bound test stays.
- Option 3 and 4: (a) a warning is cut by mistake: unlikely, medium; detected by tests that pin the warning and by diff review. (b) Level-table bytes drift between the two copies: certain if edited by hand, caught at once by `test_level_table_copy_matches_guide`.
- Option 5: a silent hook failure removes the guard in every main session; the tests that prove the guard today are the ones to rewrite; routing and freshness text then depends on the model choosing to read a pointer. Likelihood medium, severity high. Rejected: breaks the owner's rule.
- Option 6: an agent batches without reading the contract: medium, medium; detected only by behavior, not by a test. Rejected.

Rollback: options 2 to 4 are one script plus two markdown files in `src/superclaude`; revert the commit, run `make sync-dev`, and ship through the Coder template (the only way IronClaude changes reach workspaces). Installed copies are replaced by the next `superclaude install`.

## 3. Recommendation: option 2 now, option 3 next, option 4 only on the owner's word

Why it wins: option 2 touches no rule text, defaults to today's behavior on every doubt, and is provable by tests. Options 5 and 6 save more but fail the risk-first rule. Option 2 alone beats doing nothing by about 0.3 percent with near-zero risk; option 4 is gated because the routing table is the owner's and test-pinned.

Exact change for option 2 (`src/superclaude/hooks/scripts/freshness-subagent-start.sh`):
1. Read `agent_type` from the hook input with the existing `jq` call (empty on any failure).
2. Skip printing the policy only when all hold: `agent_type` is `general-purpose` or names a file in `~/.claude/agents/`, is not Explore or Plan, and `~/.claude/CLAUDE.md` contains the exact line `@BASH_INSPECTION_POLICY.md` and `~/.claude/BASH_INSPECTION_POLICY.md` is readable. Otherwise print the full policy as today. The counter still increments.
3. Keep the file name, registration and `timeout: 1`.

Option 3: replace the 1,264-byte codegraph paragraph (line 29 of the source) with about 560 bytes: the six tool names, the `codegraph init --yes` fallback, the one-line warning "never run `codegraph status`, `index` or `sync` while an init or index may be running (`pgrep -f 'codegraph\.js (init|index)'`)", and the pointer to `~/.claude/CODEGRAPH.md`. No test pins this paragraph (checked: `tests/commands/test_graph_command.py` and `tests/cli/test_codegraph_session_start_hook.py` do not read core CLAUDE.md).

Option 4 (owner-gated): in `HOW-WE-WORK.md` first, shorten the third column of rows 2 and 3 (the macOS archive note, the `LIGHT`/`STANDARD` evidence sentence); keep every phrase `test_always_loaded_policy_keeps_workflow_default_and_has_no_level_four` pins (`Ordinary implementation`, `--depth standard --handoff none`, `it must go through a written plan (level 3)`, `Managed workflow packages use /sc:implement`); then re-copy the block byte for byte.

Rollout order: (1) write the tests; (2) option 2 change; (3) `make sync-dev` and `make verify-sync`; (4) measure on the Coder template release; (5) option 3; (6) the owner decides on option 4 before the source is installed, since the +1,070 growth happens at the next install.

Tests to add, in `tests/hooks/test_freshness_subagent_start_policy.py`: input with `agent_type` general-purpose and the import present gives no `additionalContext` and counter 1; same with the import line missing gives the full policy; `Explore`, `Plan`, an unknown type, a missing field and malformed JSON each give the full policy; the existing exact-output test, fail-open, lock-bound and registration tests stay unchanged and must pass. Add a test that the skip decision reads only the exact import line. Keep `test_global_claude_imports_policy` untouched. For option 3, add a test that core CLAUDE.md still contains the `pgrep` warning text and `~/.claude/CODEGRAPH.md`.

Measure afterwards with the breakdown method: re-run `scripts/s5_measure.py` and `s8_detail.py` on sessions after the release, then `m1_dup.py` and `m2_types.py` (sizes only). Expected: subagent policy copies fall from about 2 to 1 for the listed types; mean subagent start-up falls by about 1,365 tokens. No regression: the count of subagent sessions with zero policy copies must stay at today's level, and Explore and Plan sessions must still show the hook copy.

## 4. Interactions

- Rank 1 (Artifact tools): none; separate files. If a deny rule is added to `settings.json`, the same template release can carry both.
- Rank 2 (project CLAUDE.md): UV rules, the `/sc:` invoke-skill rule, `.dev/tasks` and worktree rules appear in both files in an IronClaude checkout (about 1,300 bytes). The user file must keep them for other projects, so any removal belongs in the project file; coordinate so neither side deletes the last copy.
- Rank 3 (skills listing): the workflow table and the listing both route to commands; no edit conflict, but a shortened table must still point to `/sc:recommend`.
- Rank 5 (agent bodies): option 2 keys on agent file names. The hook reads the installed agents folder, so renames need no list edit; unknown types keep the full copy. Also `pragmatic-subagent.js` is the second SubagentStart hook with the same pattern: change them in one release.

## 5. Owner decisions

1. Accept option 2 (hook skips its copy for types that receive CLAUDE.md).
2. Accept option 3 (shrink the codegraph paragraph).
3. Allow option 4 (edit the routing table cells in the guide and its copy) or install the source as is (+1,070 tokens).
4. Confirm the Batch contract stays always loaded (recommended).
5. Release timing through the Coder template.

## 6. UNVERIFIED

- That the hook input names `general-purpose` as `agent_type` (documented, not run here; hooks must not run in this task).
- Which other built-in types omit CLAUDE.md besides Explore and Plan; no setting that makes a custom agent omit it was found in docs.
- Import depth limit and exact import expansion rules (eager expansion is measured, not read in docs).
- The cost weights behind the bill shares; token counts per model (2.72 characters per token on Claude, about 4.5 elsewhere); the 89 percent applicability figure comes from stored sessions of all ages.
- That the installed hook copy under `~/.claude/hooks/` equals the source (not diffed).
