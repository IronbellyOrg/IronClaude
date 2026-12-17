# Evidence Validation Report

(Persisted by the parent from the evidence-validator's returned result.)

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/REPORT.md.draft
**Timestamp**: 2026-11-30T13:13:04Z
**Total citations**: 18 (Evidence items 1-14 and 16, the test-gate citation at `tests/skills/test_worker_contract.py:918-933` in Proposed Fix, and item 15 split into 15a counts and 15b first/last-prompt timestamps)
**Verified**: 16
**Dropped**: 1 (a sub-claim of item 15)
**Passed through (command, no reexec)**: 1 (15a)
**Suggested report status**: partial

## Verified citations

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line | `src/superclaude/core/WORKER-CONTRACT.md:104` | verified |
| 2 | file:line | `WORKER-CONTRACT.md:106`, `:107` | verified |
| 3 | file:line | `WORKER-CONTRACT.md:108`, `:111` | verified |
| 4 | absence claim | `WORKER-CONTRACT.md:102-111` | verified over the range; line 110 is the `worker-list` rule after three empty waits |
| 5 | file:line | `WORKER-CONTRACT.md:115`, `:117` | verified |
| 6 | file:line | `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:64`, `:69`, `:72-74` | verified |
| 7 | file:line | `.../mailbox-pointer-eligibility.ts:43-51` | verified |
| 8 | file:line | `.../mailbox-notification-coordinator.ts:33-38`; `.../structured-session-mail-target.ts:33`, `:36`; `.../terminal-pane-mail-routing.ts:262` | verified |
| 9 | file:line | `.../formatter.ts:124`, `:122` | verified |
| 10 | file:line | `.../messaging/send-point-to-point.ts:132-133`; `.../lifecycle-reconciliation.ts:161` | verified; "left unread" holds over lines 144-162 (only the inactive-dispatch branch at 147 calls `markAsReadAndDelivered`), not on line 161 itself |
| 11 | file:line | `.../src/shared/orchestration-heartbeat.ts:10-12` | verified |
| 12 | file:line | `src/superclaude/output-styles/pragmatic.md:22`, `:25` | verified |
| 13 | file:line | `tests/skills/test_worker_contract.py:206-209` | verified |
| 14 | file:line | `.dev/codegraph-migration/orchestration/wait-actionable.sh:8`, `:14`, `:17-18` | verified |
| 16 | file:line | `.../db/schema/create-core-tables-sql.ts:23-49` | verified |
| 17 | file:line | `tests/skills/test_worker_contract.py:918-933` (Proposed Fix) | verified |

## Dropped citations

| # | Type | Location | Reason | Recommended action |
|---|------|----------|--------|--------------------|
| 1 | captured-output sub-claim | Evidence 15b: "first prompt 2026-11-23T22:45Z and last 2026-11-25T01:01Z", and the Summary's "about 26 hours" built on it | snippet-mismatch: the captured section of `tier1-observation.md` records the session window as 2026-11-23T21:40Z to 2026-11-26T15:52Z with the 139 prompts and the busiest hours; it has no first-prompt or last-prompt timestamps; only the parent-written tasklist repeats them | remove the two timestamps and the "about 26 hours" figure, or record a captured first/last-prompt span with provenance; keep the 139 count, the 77 held-form count and the hourly peak |

## Passed-through citations (command, allow_command_reexec=false)

| # | Command | Note |
|---|---------|------|
| 15a | read-only `jq` counts over the saved coordinator transcripts, plus counts over a private copy of Orca's store | not re-executed by policy; figures checked against the captured sections of `tier1-observation.md` and match the draft (139 prompts, 77 held form, peak 44 in 2026-11-23T23; 249, 110 and 1 armed waits = 360 with 0 prompts; 7,498 messages, 4,664 heartbeat (62%), 3,348 of 5,748 in run mailboxes (58%), 65 runs, 0 with the structured-lane facts); the draft's Grounding Gaps already say the commands were not recorded verbatim |

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | none | none | the Diagnosis is a mechanism statement ("SUPPORTED, NOT ESTABLISHED"), no definite enum token; best calibration 0.58; the unobserved variable (heartbeat arrival) is hedged; the observed part is backed by captured counts with run and arm provenance |
| A2 | skipped | none | none | input absent: diff_path (null); tasklist rows M1 and M2 carry preregistered outcomes and pending reasons |
| A3 | no | none | none | draft Date 2026-11-30T13:12:00Z is earlier than the draft mtime 13:12:47Z + 5 min and not T00:00:00Z |
| A4 | no | none | none | hardening verdict reads as `not_applicable` (in the contract set) |
| A5 | yes | consensus_on_unobserved | partial | candidate-fixes.md records "consensus on the edit set" for F1 and Wave 4 skipped; the quality-engineer calibration declares `evidence_class: source_static` with a runtime_behavior component; the unobserved variable is heartbeat arrival during the armed waits; the draft hedges: conditional fix, "not offered", status partial; suggested status unchanged |
| A6 | skipped | none | none | no Reference-context cell in tasklist rows M1 and M2; the only Reference-context line is in the root-cause card (a card, not a tasklist probe row); first_instrumented_run unknown, so no n/a exemption applies |
| A7 | no | none | none | RUN-SITE is pending-producers but producers.md has zero producer rows |
| A8 | no | none | none | OBSERVE-VIA is artifact-file; the failing arm is a local coordinator session, not a CI job |
| A9 | skipped | none | none | no literal Reference-context value on a tasklist probe row to compare; the reference-run observation (handle present, session absent) is consistent with the card's "should read false" and does not certify a control |
| A10 | no | none | none | capability-verdict n/a; usable-capture-routes 2 |

## Notes

- Wording discrepancy (not a drop): the draft said "Orca's store ends 2026-11-26T18:38"; the messages table ends at 2026-11-26T18:30:35 and the last `runs` row is 18:38:33 (tasklist uses 18:30). Corrected in the report.
- Item 4 is an absence claim verified over lines 102-111 only; the wider file was not scanned for a re-arm rule elsewhere.
- The draft's hedging of the unobserved variable is consistent across the Summary, Falsifiers, Grounding Gaps and Next Steps; no overclaim found.
- No Repo Rules violations found: nothing under `.claude/` staged, no `gh pr create`, no upstream repository touched, no installed primitive cited through a `src/superclaude/...` path.
- The Wave 5 status merge takes partial: A5 fired and one citation sub-claim was dropped; no A6/A7 FAIL and no A8 block.
