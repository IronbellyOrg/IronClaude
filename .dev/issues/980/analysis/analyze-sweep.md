# Analyze (deep): paths touched by issue 980

Scope: `src/superclaude/cli/sweep/`, `src/superclaude/core/WORKER-CONTRACT.md`, the issue launch prompt and script, the worker-stop hook. Source: `origin/integration` at 347d0049d, read with `git show`/`git grep`. Method: Grep and Read only (the codegraph and auggie tools were not used; no live run). Date 2026-12-02.

## Findings

1. **No ask detector exists for sessions without a Dispatch.** `probes.py` allows only `worker-list`, `worker-show`, `task-list` and similar read verbs (probes.py:56-73). There is no `terminal_ask`, no `AskUserQuestion` and no transcript rule for a pending question. A session with no Dispatch is not a row in `worker-list`, so the sweep never sees it. (Evidence: `git grep` for `terminal_ask|AskUserQuestion` in probes.py returned nothing.)
2. **S4 covers only Orca's `agentWait`.** WORKER-CONTRACT.md:141 and classify.py:229-232 treat a person prompt only when `agentWait` is non-null. A Claude Code selection prompt ("Push merge?") is not reported by that field in the cases the issue lists; the contract itself marks the attention-category question UNVERIFIED (:233).
3. **S3 idle treats a terminal-only ask as a stall.** The S3 row requires "no pending ask" and then nudges L1 to L3 (:140). A last turn that ended in a question with no Dispatch reaches no row that sends it to the owner. This is the #949 failure.
4. **The marker `DECISION NEEDED:` is absent everywhere.** No match in `src` or `tests`. The launch prompt tells agents to print `Waiting for approval` and wait (launch-prompt.md:31, :64), which is a fixed phrase for plan approval only.
5. **The sweep depends on a coordinator wake.** It runs "after every wake or timeout, at most once every 5 minutes" (:129). The coordinator must re-arm waits (:324), but no cron, external runner or dashboard row exists on integration; #757 (external sweep) and #409/#716 (dashboard) are open. That is the single-session-memory weakness of decision 4.
6. **Claimed sessions can now be Dispatch-bound.** PR #968 (WORKER-CONTRACT.md:23, :332-347) lets the coordinator start the governed work agent with `worker-start`, an adoption row and a handoff record. Decision 3 should build on that path, not on `orca agent launch` (orca_worktree.py:47-60). The terminal-reuse `start_unknown` case is handled by an `uncertain` adoption row (:332) but not yet by a Dispatch bind.
7. **The Stop hook is log-only.** worker-stop-guard.sh:1-9 never blocks and never sends. Its design source `.dev/issues/950/worker-design/` is not on integration, so the hook's design cannot be reviewed from the repo. S13 (:150) already reads a `cap_reached` row as a hint.
8. **Report shape changed in PR #1036.** report.py:42-45 adds the "Settled workers with no contract read" group; a new ask group would sit beside it. probes.py line numbers moved because of that PR.
9. **Test tooling.** `real.yaml` and `tests/skills/test_api_error_recovery_run.py` exist on integration; no paid-run module, flag or marker exists. The brainstorm's `IRONCLAUDE_PAID_RUN`, `--paid-run` and `paid_real` names are new.

## Risk notes

- Contract edits need the owner's go. The sweep must stay read-only; a forbidden-verb scan covers probes.py.
- A marker-only detector misses an ask that a worker forgot to mark; the brainstorm must decide whether transcript-based detection stays as a second net.
- A repeat relay of the same ask over two channels needs one ask id (decision 1); the dedupe key is not defined anywhere yet.
- Live paid runs need the owner's plan-level approval (a run in an approved plan needs no extra cost go).

## Gaps

- Transcript record shape for a pending AskUserQuestion is UNVERIFIED.
- Whether grey suggestions appear in the `draft` field of `orca terminal read` is UNVERIFIED.
- Current Orca `start_unknown` behaviour was not tested.
