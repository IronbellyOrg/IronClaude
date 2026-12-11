# Troubleshoot Report

**Target**: The ironclaude-ask-net Orca automation's precheck (`superclaude asks relay --check`) never exits 1, so it starts a fresh Claude session every 5 minutes (job paused; host OOM confirmed by the owner for the earlier crashes)
**Type**: bug
**Tier reached**: 2
**Confidence**: 0.75
**Status**: success
**Escalation reason**: forced_by_depth_deep
**Test is wrong**: false
**Behavior is documented**: false
**Doc context card**: .dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/doc-context.md
**Duration**: 2277
**Date**: 2026-12-10T20:17:18Z

---

## Summary

The precheck returns 0 on every run because the sweep never reports ask coverage as complete. The job's own relay sessions are the main reason: each one writes an ~800 KB transcript whose only person-like record (the job prompt) sits before the 256 KiB part the sweep reads, so every relay session is counted as "might hide an unanswered question", which starts the next relay session. Old finished sessions add to it. A stuck question with no Run (issue 1263's area) also held the gate, but it is no longer detected and would close on the first complete scan. A simulation of the fix left only live sessions without a recent human reply holding the gate (by design); exit 1 itself was not demonstrated while such sessions were running. The fix narrows what counts as "coverage unknown": skip the job's own sessions (exact command match) and unjoined transcripts idle past the 6 h sweep window, and close an excluded session's unseen question as `coverage_excluded`, never as answered.

## Documentation Context

- **Relevant refs**: src/superclaude/core/WORKER-CONTRACT.md, docs/designs/orchestrator-mode.md, docs/user-guide/commands.md, .dev/brainstorms/20261204-issue-757-sweep-outside-session/design-spec.md, .dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md, .dev/issues/1263/description.md
- **Documented behavior**: the precheck exits 0 when coverage is unknown (WORKER-CONTRACT.md:157); S14 covers every open worker terminal (:145); only a later human record settles an ask (:150); the 256 KiB window is a proposed value (docs/designs/orchestrator-mode.md:1016).
- **Restrictions honored**: exit rule unchanged; TRANSCRIPT_TAIL unchanged (issue 1142 hold); Run discovery left to issue 1263; Orca-joined rows stay strict.
- **Restrictions overridden**: WORKER-CONTRACT.md:150 and :157 need one qualifying sentence (owner's go): excluded sessions and the `coverage_excluded` resolution.
- **Card path**: .dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/doc-context.md

## Diagnosability Context

**Verdict**: sufficient
**Complexity classification**: non-trivial
**Captured-bytes (failing run)**: n/a (production keeps only the exit code)

The sweep JSON and ask ledger answer when and where; this run's probes answered why.
Gap: production never records which branch of the check passed or why a session is "coverage unknown", and the report text misdescribes the rule.
The diagnosis rests on direct observation this run.

(Full card: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/diagnosability-context.md)

## Diagnosis

**Root cause**: `relay.check()` returns 0 through `return 0 if (pending or not complete) else 1` because ask coverage is never complete: every transcript over 256 KiB with no human reply in its tail is coverage-unknown, which includes each relay session the job starts (self-feeding) and finished sessions of any age.

**Cause class**: Performance / resource (a coverage rule wider than the S14 scope)

**Detailed explanation**: The check runs the sweep and exits 1 only when coverage is complete and nothing is pending (Evidence 1). Coverage is incomplete whenever any row is coverage-unknown (Evidence 2), and a row is coverage-unknown when its transcript is cut at the 256 KiB tail and holds no human reply (Evidence 3); every .jsonl in the project folder is read with no age limit (Evidence 4). Relay-session transcripts are ~800 KB with the prompt near byte 25 KB, outside the tail (Evidence 6, 7), so no human record is seen in the tail and every relay session the job starts becomes a new unknown row; all 76 unknown rows active in the last 6 h were the job's own sessions in the prior run (Evidence 8). The `pending` arm was also true (one no-Run ask, Evidence 9), but that ask is no longer detected, so by store.py's rule it would close on the first complete scan (Evidence 10, 11; deduced, not observed). Excluding relay sessions by the exact command and dropping stale unjoined rows leaves only live sessions without a recent human reply (Evidence 12, 13, 14).

## Evidence

1. `src/superclaude/cli/asks/relay.py:214` — `return 0 if (pending or not complete) else 1`
2. `src/superclaude/cli/sweep/report.py:916` — `"complete": not unknown and not unscanned,`
3. `src/superclaude/cli/sweep/probes.py:947` — `ask_coverage_unknown=readable and not complete and not saw_reply,` with `src/superclaude/cli/sweep/probes.py:114` — `TRANSCRIPT_TAIL = 256 * 1024  # proposed (DESIGN 17 open item 19)`
4. `src/superclaude/cli/sweep/classify.py:1075` — `stale = last < ctx.window_start` (computed) while `src/superclaude/cli/sweep/classify.py:1090` — `ask_coverage_unknown=tail.ask_coverage_unknown,` (stale ignored)
5. Command: in-process sweep with TRANSCRIPT_TAIL patched → 256 KiB: `complete=false unknown_rows=310`; 4 MiB: `unknown_rows=2`, both 6.6-14 days old (tier1-observation.md N4, N5).
6. Command: `grep -b -o 'Run: superclaude asks relay --send'` on relay transcripts → prompt at byte 25341-25358 in files of 810561-7035638 B (N2).
7. Command: jq record types on an 810561 B relay transcript → attachments 522424 B, api-request blobs 269683 B, user 2123 B (N1).
8. Prior run: `fresh6h=76 fresh6h_relay=76 fresh6h_nonrelay=0` (/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/untyped-orca-stability-was-severely-degraded-20261210135819/tier1-observation.md O16).
9. Command: in-process `relay.run_sweep/coverage_unknown/single_run/pending_relays` → `coverage_unknown True unknown_rows 311`, `single_run None`, `pending 1` (N6).
10. `src/superclaude/cli/asks/store.py:143` — `row["resolution"] = "reply_observed"` on a complete scan for an unseen in-scope pending row.
11. Command: in-process `own_project_asks` → `detected False` for the 5aea13b8 ask (N11).
12. Command: relay transcripts 256 KiB-2 MB, trimmed Bash command in last 262144 B → `exact-command matches=147` of 147 (N9, N12).
13. Command: simulated exact relay exclusion → `unknown_rows=76, stale 75, fresh 1` (N10, N14).
14. Command: `ls`/`find` on ccsession/orca-tabs → `files=1128`, oldest 2026-11-03, `stale rows with a tab-map file naming them: 30 of 75` (N14).
15. `src/superclaude/cli/asks/net.py:23` — `"Run: superclaude asks relay --send. Report its output. Change nothing else: never "`

## Proposed Fix

Merged proposal (adversarial debate, base Fix 2 with Fix 1 merged, plus the parent amendment after self-review): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md

**Files to change**:
- `src/superclaude/cli/sweep/asks.py` — constant `RELAY_SEND = "superclaude asks relay --send"`; `is_relay_job(parsed)` true only when an assistant Bash tool_use command, trimmed, equals it.
- `src/superclaude/cli/asks/net.py` — build `PROMPT` from `RELAY_SEND`, text unchanged (installed job needs no recreation).
- `src/superclaude/cli/sweep/probes.py:947` — add `and not is_relay_job(parsed)`.
- `src/superclaude/cli/sweep/classify.py:1090` — `and not stale` for unjoined rows (Orca-joined rows at :1057 stay strict); mark the row excluded.
- `src/superclaude/cli/sweep/report.py` — emit `ask_coverage.excluded_rows`; fix the "no assistant record" wording (keep the `Ask coverage unknown` prefix).
- `src/superclaude/cli/sweep/models.py` — defaulted "excluded" field on TranscriptTail and SessionRow; fix the comment at :242.
- `src/superclaude/cli/asks/store.py` — `observe(..., excluded=frozenset())`: an unseen pending row of an excluded session closes as `coverage_excluded` (never `reply_observed`); others unchanged; docstrings updated.
- `src/superclaude/cli/asks/relay.py` — read `excluded_rows` defensively (missing or malformed → empty set) and pass it to `observe`.
- `src/superclaude/core/WORKER-CONTRACT.md:150, :157` — one qualifying sentence (owner's go).

**Test to verify**:
- add new tests: exact relay tail known; `uv run --project … --send --run R` tail unknown; stale unjoined row known, fresh unknown, stale Orca-joined unknown; excluded unseen row → `coverage_excluded`, non-excluded → `reply_observed`; check() returns 1 when only excluded rows exist and nothing pending; a no-Run row absent from a complete scan → 1 in the same call; malformed `ask_coverage` never raises; `net.PROMPT` equals today's text.
- update: `tests/sweep/test_cli_contract.py` (new key), `tests/sweep/test_probes_allowlist.py:1983` unchanged and passing, existing `observe` positional callers keep working.

**Apply with**: `/sc:troubleshoot --fix` plan route (sc:workflow → user-run /sc:implement), offered below.

## Alternative Fixes Considered

- **Fix 1 — substring relay match, keep today's `reply_observed` closing** (root-cause-analyst, system-architect)
  - Rejected because: the substring also matched this troubleshooting session's own command (Evidence 12), and closing an excluded session's unseen question as `reply_observed` records an answer nobody gave (WORKER-CONTRACT.md:150).
- **Fix 2 as first written — keep excluded rows' questions pending** (quality-engineer)
  - Rejected because: a no-Run question on an excluded row can never be delivered while `single_run` is None, so the gate would stay at 0 again (its advocate conceded).
- **Merged Change 3 — exclude stale rows only when they have no tab-map entry**
  - Rejected after measurement: tab-map files are never removed and 30 of 75 stale rows have one (Evidence 14).
- **Issue 1142's 4 MiB window alone**
  - Rejected because: old large rows remain (Evidence 5) and the change is on owner hold.

## Risk + Rollback

- **Likelihood of regression**: medium in ask coverage — an open, idle worker whose unanswered question scrolled more than 256 KiB before it went idle is no longer covered after 6 h (stated risk; normally the question is the last turn and stays detected).
- **Test coverage of the changed code**: partial today (no test for relay-job or stale exclusion); the plan adds them.
- **Rollback**: `git revert` the change; ledger rows marked `coverage_excluded` stay inert; re-enable the job only after the fix ships through a Coder template update.

## Follow-up tasks

- Record why `relay --check` passed (it discards the reason at src/superclaude/cli/asks/relay.py:208). Suggested type: observability.
- Make "open terminal" reliable for the sweep (tab-map files are never cleaned, Evidence 14) — belongs to issue 1210's sweep engine. Suggested type: refactor.
- While a live worker runs without a human reply for >256 KiB, the job still starts a session every 5 minutes (S14 by design); consider the window change of issue 1142 once its hold lifts. Suggested type: refactor.

## Grounding Gaps

- Augment search returned nothing relevant for documentation branches A and C (Grep/Read fallback; one worker's Grep failed with EACCES).
- The fix was simulated by patching `has_human_reply` in process, not by running the real patched code; the stale half was measured by transcript age, not by `ctx.window_start`.
- Wave 4 debate did not converge (57%, depth quick); the merged proposal was force-selected by score and amended by the parent after self-review (Evidence 14).
- Exit 1 under the fix was not demonstrated end to end: the simulations (N10, N14) still left one fresh live session without a recent human reply, which keeps coverage unknown by S14 design. N10 and N14 counts differ slightly (75 vs 76 rows; different matcher and time), and this troubleshooting session (N13) should be a further fresh row.
- The exact-match sample covers relay transcripts of 256 KiB-2 MB; relay transcripts of 2 MB or more that no person took over were not sampled.
- Pipeline Hardening Closure (Wave 4.5) HC0 not run.
- Side effects of this run: in-process sweeps (publish `.dev/sweeps/latest.json`); no ledger writes.

## Next Steps

- No discriminator tasklist was emitted (diagnosability verdict sufficient).
- Tier 2 with `--fix`, awaiting user accept: reply **yes** to proceed to the remediation chain (`sc:workflow` plan route), or apply the fix manually.

## Audit

- **Hypothesis cards**: tier1-hypothesis.md, tier2-quality-engineer-hypothesis.md, tier2-system-architect-hypothesis.md, tier2-root-cause-analyst-hypothesis.md
- **Adversarial artifacts**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/
- **Self-review**: PASS (OK), 8 revision findings; parent amendment after measurement N14 (self-review.md)
- **Audit log**: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/audit.log

## Pipeline Hardening Closure

HC0 not run — applicability unassessed
