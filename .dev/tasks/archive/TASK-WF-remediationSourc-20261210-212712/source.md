# Remediation: The ironclaude-ask-net Orca automation's precheck never exits 1

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/REPORT.md

## Summary

The precheck (`superclaude asks relay --check`) returns 0 on every run because the sweep never reports ask coverage as complete. The job's own relay sessions are the main reason: each one writes an ~800 KB transcript whose only person-like record (the job prompt) sits before the 256 KiB part the sweep reads, so every relay session is counted as "might hide an unanswered question", which starts the next relay session. Old finished sessions add to it. A stuck question with no Run (issue 1263's area) also held the gate, but it is no longer detected and would close on the first complete scan. A simulation of the fix left only live sessions without a recent human reply holding the gate (by design); exit 1 itself was not demonstrated while such sessions were running. The fix narrows what counts as "coverage unknown": skip the job's own sessions (exact command match) and unjoined transcripts idle past the 6 h sweep window, and close an excluded session's unseen question as `coverage_excluded`, never as answered.

The full merged design, with the reasons for each choice and the rejected alternatives, is in /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md. The plan must follow it.

Constraints carried from the report: the precheck exit rule (WORKER-CONTRACT.md:157, fail open) stays; `TRANSCRIPT_TAIL` (256 KiB) is not changed (issue 1142 hold); Run discovery for unbound relay sessions stays with issue 1263; Orca-joined rows stay strict (never excluded as stale). The installed Orca job's prompt text must stay byte-identical so the job needs no recreation.

## Files

- `src/superclaude/cli/sweep/asks.py`: add the constant `RELAY_SEND = "superclaude asks relay --send"` and `is_relay_job(parsed)`, true only when an assistant Bash tool_use command, trimmed, equals `RELAY_SEND`.
- `src/superclaude/cli/asks/net.py`: build `PROMPT` from `RELAY_SEND`, text unchanged.
- `src/superclaude/cli/sweep/probes.py`: in `_tail_from_bytes` (line 947 today) add `and not is_relay_job(parsed)` to the `ask_coverage_unknown` expression, and mark the tail excluded.
- `src/superclaude/cli/sweep/classify.py`: in `classify_all` (line 1090 today) add `and not stale` for unjoined rows only (Orca-joined rows handled at line 1057 stay strict); mark such a row excluded.
- `src/superclaude/cli/sweep/report.py`: `_ask_coverage` emits `ask_coverage.excluded_rows` (sorted, sanitized like `unknown_rows`); fix the "no assistant record" wording (lines 412 and 902 today) to say "no human reply", keeping the `Ask coverage unknown` prefix that `relay.COVERAGE_MARK` matches.
- `src/superclaude/cli/sweep/models.py`: a defaulted "excluded" field on `TranscriptTail` and `SessionRow`; fix the comment at line 242.
- `src/superclaude/cli/asks/store.py`: `observe(..., excluded=frozenset())`; an unseen pending row of an excluded session closes with resolution `coverage_excluded` (never `reply_observed`); other rows unchanged; docstrings updated; existing positional callers keep working.
- `src/superclaude/cli/asks/relay.py`: read `ask_coverage.excluded_rows` defensively (missing or malformed gives an empty set, never an exception) and pass it to `observe` from `_scan`.
- `src/superclaude/core/WORKER-CONTRACT.md` (lines 150 and 157): one qualifying sentence naming excluded sessions and the `coverage_excluded` resolution. This line needs the owner's go before it is committed; the plan must keep it as a separate task that stops for that go.
- Tests in `tests/sweep/` and `tests/asks/` as listed under Acceptance.

## Acceptance

- A transcript whose tail holds the exact relay command as an assistant Bash tool_use is not coverage-unknown.
- A transcript whose command is `uv run --project … superclaude asks relay --send --run R` (not the exact form) stays coverage-unknown.
- A stale unjoined row is excluded; a fresh unjoined row stays unknown; a stale Orca-joined row stays unknown.
- An excluded session's unseen pending ask closes as `coverage_excluded`; a non-excluded unseen ask on a complete scan still closes as `reply_observed`.
- `check()` returns 1 when only excluded rows exist and nothing is pending.
- A no-Run pending row absent from a complete scan is closed and `check()` returns 1 in the same call.
- A malformed `ask_coverage` (missing key, wrong type) never raises in `relay.py`.
- `net.PROMPT` equals today's prompt text byte for byte.
- `tests/sweep/test_cli_contract.py` is updated for the new `excluded_rows` key; `tests/sweep/test_probes_allowlist.py` still passes unchanged; existing `observe` positional callers in `tests/asks/test_asks.py` keep working.
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/audit.log
- Hypothesis card (chosen diagnosis, calibrated 0.80): /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/tier2-root-cause-analyst-hypothesis.md
- Merged fix design: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/impact/impact.md

## Pipeline Hardening
pipeline_hardening_verdict: not_applicable
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261210-203244 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261210-203244/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/pre-TASK-WF-remediationSourc-20261210-203244-20261210203553/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
