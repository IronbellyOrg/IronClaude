<!-- Parent note: first quality-engineer return, received cut off by the transport inside "## Proposed Fix". Messaging the agent is refused by the launch guard, so the lens was dispatched again; the complete card is tier2-quality-engineer-hypothesis.md. Kept as received. -->

# Hypothesis: the three literal `orca` name tests are the cause, and no test in the four gate files ever spells `orca-ide`, so neither the gap nor the accidental refusal of the quoted-message send is pinned

**Agent**: quality-engineer
**Tier**: 2
**Timestamp**: 2026-12-25T13:35:02Z
**Cause class**: Security (a guard is bypassed by a program name it does not list), kept alive by a missing test
**Claim class**: `static_defect`
**Evidence class**: `runtime_repro`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned
runs-in=src/superclaude/hooks/scripts/launch-level-guard.sh:600 and :645, src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145 @ local bash subprocess on this workspace host

## Claim

I agree with Tier 1. Both guards compare the command word's base name with the one literal `orca` (producer rows P1 and P3, both surviving=yes), so an `orca-ide` call is never classified. The launch guard's raw send/ask pattern also demands `orca` first (P2, surviving=yes), which is the only reason `orca-ide orchestration send --body "orca orchestration send"` is refused today. The test surface explains why this lasted: `orca-ide` occurs zero times in the hook tests, the claim-check tests and the trial lists, so nothing fails on the gap and nothing protects the refusal the owner wants kept.

## Evidence

| # | Kind | Source | Content |
|---|------|--------|---------|
| E1 | `source_citation` | `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/launch-level-guard.sh:600`, `:628`, `:645`, `:678` | `orca)`; `'orchestration send' \| 'orchestration ask') LL_SA=1 ;;`; `LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send\|ask)(( +${LL_RE_TOK})*) *\$"`; `[ "$LL_SBAD" = 1 ] && LL_CLASSES+='ESCAPE '` (P1, P2) |
| E2 | `source_citation` | `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145`, `:349` | `if (b == "orca" \|\| b ~ /^\$/) { isorca[o] = 1; ...`; `[ "$WORD" = "orca" ] \|\| exit 0` (P3) |
| E3 | `executed_reproducer` | parent-captured, tier1-observation.md run 1 | `rc=0 ALLOW \| orca-ide agent launch` against `rc=2 REFUSE \| orca agent launch`; `rc=2 REFUSE \| orca-ide orchestration send --body "orca orchestration send"`; `rc=0 ALLOW \| orca-ide worktree create --name x` |
| E4 | `source_citation` | Grep for `orca-ide` over `tests/hooks/**`, `tests/skills/test_issue_orca_worktree.py`, `tests/ci_support/trials/**`: 0 matches. Draft patch `/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/issues/1853/task1-1816-tests.patch:438-449` | `test_a_send_whose_quoted_text_holds_the_first_names_send_words` asserts `_allowed(...)` for `orca-ide orchestration send --body "orca orchestration send"` |

## Proposed Fix

One fix: Tier 1's two-flag change, delivered with the test plan below.

- **Launch guard**: a second flag for `orca-ide` words, so the raw check keeps today's `orca` pattern whenever a word `orca` set the message flag; the label at `:600` becomes `orca | orca-ide)`.
- **Worktree guard**: add `|| b == "orca-ide"` at `:145`. The printed word at `:102`, the test at `:349` and the refusal text at `:351-357` stay unchanged.
- **Version**: 6 becomes 7.

### Pins the fix trips (all read unless marked)

Version 6, which must change together:
- `launch-level-guard.sh:10`, in the source and the plugins copy.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022` (`GUARD_VERSION_LINE`; no plugins copy exists).
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_launch_level_guard.py:267` and `:4930`; add `"6"` to the old-version list at `:4931`.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/skills/test_issue_orca_worktree.py:1491` (the "good install" fixture; left at 6, every `launch_scene` test fails), `:2314-2338` (five expected texts) and `:2496`.
- `:2486-2491` of that file copies th

[cut off here by the transport]
