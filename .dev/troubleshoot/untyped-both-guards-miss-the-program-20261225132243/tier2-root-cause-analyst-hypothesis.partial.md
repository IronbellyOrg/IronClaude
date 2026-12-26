<!-- Parent note: first root-cause-analyst return, received cut off by the transport inside "## Proposed Fix". Messaging the agent is refused by the launch guard, so the lens was dispatched again; the complete card is tier2-root-cause-analyst-hypothesis.md. Kept as received. -->

# Hypothesis: three literal name tests know only `orca`; the two-flag fix is the right shape for the launch guard, but the worktree guard edit must not reset a command that is already flagged

**Agent**: root-cause-analyst
**Tier**: 2
**Timestamp**: 2026-12-25T13:35:02Z
**Cause class**: Security (a guard is bypassed by a program name it does not list)
**Claim class**: `static_defect`
**Evidence class**: `runtime_repro`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned
runs-in=src/superclaude/hooks/scripts/launch-level-guard.sh:600 and :645, src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145 @ local bash subprocess on this workspace host

## Claim

Both guards decide "this is an Orca call" by comparing the word's base name with the one literal `orca` (producer rows P1 and P3), so `orca-ide` calls are never classified. The launch guard's check of the raw command also demands that the command start with `orca` (P2), which is the only reason the quoted-message send under `orca-ide` is refused today. The fix that keeps every refusal is a second flag for `orca-ide` in the launch guard, plus a worktree guard edit that flags `orca-ide` only when the command is not already flagged. Tier 1's plain `|| b == "orca-ide"` at P3 is not safe: line 145 also wipes the words collected so far, so one refused command becomes allowed.

## Evidence

- P1: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/launch-level-guard.sh:600` `orca)`; `:628` `'orchestration send' | 'orchestration ask') LL_SA=1 ;;`.
- P2: same file `:645` `LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send|ask)(( +${LL_RE_TOK})*) *\$"`; `:650` reads `BASH_REMATCH[3]`; `:678` adds `ESCAPE`.
- P3: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145` `if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; nargs[o] = 0; a1[o] = ""; a2[o] = ""; hasagent[o] = 0; hashelp[o] = 0 }`. Line `:234` (an empty `()` after a word) sets `need[o] = !noc[o]` without calling `fin`, so the next word is read as a new command word while `isorca[o]` is still 1.
- Captured output, tier1-observation.md run 1: `rc=0 ALLOW | orca-ide agent launch` against `rc=2 REFUSE | orca agent launch`; `rc=2 REFUSE | orca-ide orchestration send --body "orca orchestration send"`; `rc=0 ALLOW | orca-ide worktree create --name x`.

## Proposed Fix

Shapes compared. R is refused, A is allowed. "Today" is from tier1-observation.md where a row exists, otherwise worked by hand from lines 587-678.

| Command | today | (A) two flags | (B) check every flagged name | (C) label only | (D) `orca(-ide)?` |
|---|---|---|---|---|---|
| 1. `orca-ide orchestration send --body "orca orchestration send"` | R | R | R | R | A (forbidden flip) |
| 2. `orca orchestration send --body "use orca-ide orchestration send"` | A | A | R (new) | A | A |
| 3. `orca-ide orchestration send --body "use orca-ide orchestration send"` | A | A | A | R (new) | A |
| 4. `orca orchestration send --body "x"; orca-ide orchestration send --body "y"` | R | R | R | R | R |
| 5. `orca-ide orchestration send --to dispatch:x` | A | R (wanted) | R | R | R |
| plain `orca-ide orchestration send` | A | A | A | R (breaks the brief) | A |

- **(A) two flags:** provable. The flag for `orca` is set in exactly today's cases, and whenever it is set the pattern is today's text, so the raw check adds `ESCAPE` in exactly today's cases. Everything else only adds classes. Row 4 fails every pattern because `;` after a quoted string is not in the token set at `:644`.
- **(B) check every flagged name:** also provable, with a proof one step shorter (today's check runs untouched). It newly refuses row 2, which the owner's limit permits, but it buys no safety: the passing pattern has already proved the whole command is one send whose quoted text holds no `$` or backtick. It needs the block run twice, so the diff is larger.
- **(C) label only:** smalle

[cut off here by the transport]
