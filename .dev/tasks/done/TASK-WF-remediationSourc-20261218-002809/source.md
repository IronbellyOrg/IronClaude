# Remediation: Troubleshoot Report (issue 1443: coord_watch never seeds)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/troubleshoot/bug-coord_watch-never-seeds-removed-worker-20261217222904/REPORT.md

## Summary

The coordinator's change watcher reports `not_seeded` on every tick because its first scan is never complete. On the live sweep of 2026-12-17T22:34:02Z, 13 of 411 rows are counted unread in `src/superclaude/cli/coord_watch/observation.py`, and all 13 are settled Orca rows: 11 whose worktree was removed (contract gap text exactly `worktree removed: contract gone`) and 2 that carry only the note `Orca: exited; fenced evidence not readable`, which the sweep puts on every exited row because it never fills in `fenced_evidence`. The issue's second claim, that a large worktree blocks seeding, is not supported: unscanned large worktrees do not mark any row unread (Runs D and F of the report's observation file), so the change leaves REQ-1443003 (reading the large worktree's Git state) out and records that deferral.
The fix narrows the watcher's read rule for settled rows only, using exact text equality and an exact lifecycle value, and adds a guard so that a worker the watcher tracked as finished and later cleaned up does not send a false class change wake.
Part A (the seeding fix) reads `detail.dimensions.lifecycle` for each row in `_parse_row` (outside the row validity clause, not in `Row.fields()` or `FINGERPRINT_FIELDS`), defines a local constant `WORKTREE_GONE_REASON = "worktree removed: contract gone"`, builds in `_unread_rows` the set of unscanned texts per `contract <dispatch>` source, and for a row whose lifecycle is exactly `"settled"` ignores the exit note and, when the dispatch's set is exactly the gone reason, the contract note and the contract gap branch. Every other note, a cut worker-show, the transcript rule and the worker-list or ask-source gap rule stay unchanged.
Part B (the guard) adds `Row.cleaned` with default False, set only when the removed-worktree exemption applied and nothing else blocks the row, and makes `diff_fields` return an empty list when the row is cleaned and the stored baseline class is `finished`; it stays inside `observation.py`, so `changes.py` is not edited.
All edits stay inside the issue's allowed files. No edit is made to `probes.py`, `classify.py`, `contract.py`, `models.py`, `changes.py`, `pending.py` or `module.py` in this change.

## Files

- `src/superclaude/cli/coord_watch/observation.py` for Part A, Part B and a docstring line that records the narrowed rule
- `tests/coord_watch/test_observation.py` for the `row()` helper change and the full test matrix
- `tests/coord_watch/test_module.py` for the tick level cases (the `scan()` helper gains lifecycle and sources)
- `tests/sweep/test_watch_contract.py` for a local pin that every payload row carries `rows[].detail.dimensions.lifecycle` as `settled`, `running` or `unknown`
- `tests/sweep/test_classify.py` for an optional pin of the lifecycle values
- `tests/sweep/test_probes_allowlist.py` only if the constant equality pin lives there (choose one home)

## Acceptance

- A settled row whose only unread signals are the exit note and a `contract <dispatch>` source reading exactly `worktree removed: contract gone` is read, and a payload made of such rows is complete and seeds (REQ-1443001 and REQ-1443002, including both paths on one row)
- A large worktree whose git status source is unscanned with `worktree not readable` does not make the scan incomplete (REQ-1443003 as far as seeding is concerned; reading the large worktree itself is deferred and recorded)
- A row stays unread when its lifecycle is `running`, `unknown`, absent, not a string or `Settled`, or when its reason is `outside root`, `kept copy refused: ...`, a mixed set of reasons, a look-alike source name, a cut worker-show, or when it carries another unread note such as `NOTE_INCONSISTENT`, `NOTE_ORCA_NOT_OBSERVED`, `NOTE_ORIGIN_*`, `NOTE_TRANSCRIPT_UNREADABLE` or the plain `contract not readable` reason (REQ-1443004)
- An unscanned `transcript` or `claude project` source and an unscanned worker-list source still make the scan incomplete, and ask coverage output is unchanged (REQ-1443005)
- A seeded `finished` row that is later cleaned up (removed worktree, no kept copy) produces no `class_changed` or `result_changed`, adds no `unread_ticks` and never causes `stuck_partial`, while a row seeded as `working` that is then cleaned still produces its change, and a cleaned row that gains a `waiting_kind` still produces `new_decision`
- Replaying a reduced copy of the live payload through the production `observe()` and `pending.tick()` prints `complete = True` and `tick outcome = None`, and the unfixed code printed `not_seeded` (HC1 witnesses); a copy with one settled `outside root` row still replays to `not_seeded`
- A real producer pin: a settled Orca row run through the sweep's `to_json` carries `lifecycle == "settled"`, and the local constant equals `probes.WORKTREE_GONE_REASON`
- The existing suites listed in the report's Test to verify section pass, and `make lint` passes
- The change is limited to the files listed under Files
- No new lint or type errors introduced

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/troubleshoot/bug-coord_watch-never-seeds-removed-worker-20261217222904/REPORT.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/troubleshoot/bug-coord_watch-never-seeds-removed-worker-20261217222904/audit.log
- Hypothesis card (chosen, Tier 1): /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/troubleshoot/bug-coord_watch-never-seeds-removed-worker-20261217222904/tier1-hypothesis.md
- Adjudicated fix proposal: /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/troubleshoot/bug-coord_watch-never-seeds-removed-worker-20261217222904/adversarial/merged-output.md
- Self-review: /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/troubleshoot/bug-coord_watch-never-seeds-removed-worker-20261217222904/self-review.md
- Observation file (captured Runs A to M): /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/troubleshoot/bug-coord_watch-never-seeds-removed-worker-20261217222904/tier1-observation.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/troubleshoot/bug-coord_watch-never-seeds-removed-worker-20261217222904/impact/impact.md
- Hardening cards: hc0-boundary-scan.md, hc1-runtime-entrypoint.md, hc2-contract-ledger.md, hc3-unmask-sweep.md, hc4-effective-input.md and hc5-offpath-review.md in the same folder as REPORT.md
- Scope guard (issue 1443 Fix approach): allowed files are observation.py, probes.py, classify.py and five test files; stop and ask first if the change needs other files, a GitHub write, or breaks a test that pins existing wording

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked or advisory closure: spec section 5.4. The verdict is blocked because HC1, HC3 and HC5 are open until the implementation supplies the positive replay witness, the full set of fixtures for the thirteen sibling members, and the off-path review.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261217-232437 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261217-232437/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/archive/TASK-WF-remediationSourc-20261217-232437/artifacts/reflect-pre-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
