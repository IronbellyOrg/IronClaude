# Evidence Validation Report (revalidation after A6 repair), persisted by the orchestrator on receipt

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130204422/REPORT.md.draft
**Timestamp**: 2026-11-30T21:10:10Z (now_iso supplied by the orchestrator)
**Total citations**: 14 Evidence items (9 file:line, 5 command), plus the body-only citations carried from the first validation
**Verified**: 9 of 9 Evidence file:line items. Items 7 and 8 spot-confirmed again; items 1-6 and 13 carried forward from the first validation and not re-read.
**Dropped**: 0
**Passed through (command, no reexec)**: 5 (items 9, 10, 11, 12, 14); item 14 also re-checked by reading the transcript.
**Suggested report status**: partial. A5 still fires, so partial is the floor. The A6 FAIL from the first validation has cleared. A8 did not fire, so not blocked. Never `success`.

## Verified citations

Items 1-6 and 13 carried forward from evidence-validation.md; item 7 (transcript :2762 and :2758, timestamps 20:02:42.361Z and 20:02:40.454Z) and item 8 (Monitor labels at :2021 and :2424) confirmed again.

## Dropped citations

None.

## Passed-through citations

| # | Note |
|---|------|
| 9 | Not re-run; consistent with wait-log.jsonl in the first validation. |
| 10 | Not re-run. Wording now "about 1 to 18 s"; from the transcript and wait-log times the gaps are about 3 s (20:03:10.003 vs 20:03:13), 18 s (20:04:07.7 vs 20:03:49), 3.5 s (20:13:41.5 vs 20:13:45), 1.5 s (20:42:47.5 vs 20:42:46) and 5 s (20:43:41.1 vs 20:43:36); the range holds. |
| 11 | Not re-run; rates arithmetically consistent; tables not recounted. |
| 12 | Not re-run; the new caveat is present (the count of 16 was not independently cross-checked; the queue-operation echo at line 1671 was not classified). |
| 14 | Re-checked by reading and it holds. Window bounded by timestamps (line 2791 at 20:02:59Z and line 3588 at 20:43:41Z inside; line 3620 after 20:44:08Z outside); no string entries between 2710 and 2791 or between 3588 and 3620. Task notifications (11): lines 2791, 2906, 3064, 3084, 3142, 3236, 3354, 3368, 3389, 3402, 3437; eight are Monitor events (task ids buyr2k0va and b8bfl33qg), three are agent notifications with a tool-use-id (3084, 3236, 3437). Other string entries (17): owner turns at 2797, 2818, 2855, 2930, 3114, 3168, 3187, 3226, 3312, 3322, 3464, 3502, 3507, 3542 and 3588 (15), plus two skill re-invocation entries at 2989 and 3007. Both counts match the report. Nuance: notification 3389 is a Monitor expiry notice ("Monitor expired after 30m with 9 events delivered"), not a message-bearing event; "Monitor events" is still the label Claude Code uses. |

## Structural assertions

| id | fired | flag | consequence applied | evidence |
|---|---|---|---|---|
| A1 | no | none | none | headline UNDETERMINED with no enum token; max calibrated 0.58; QE and SA 0.30 |
| A2 | skipped | none | none | input absent: diff_path (null) |
| A3 | no | none | none | report Date 21:04:22Z earlier than the draft mtime 21:09:30Z and not T00:00:00Z; the SA card Timestamp 21:10:00Z is 81 s after its current mtime 21:08:39Z (inside the 5-minute tolerance); the other three cards carry a date only |
| A4 | no | none | none | "Pipeline hardening not applicable" is `not_applicable`, in the contract set |
| A5 | yes | `consensus_on_unobserved` | partial | candidate-fixes.md says "consensus on an unobserved variable (assertion A5)"; Wave 4 not invoked; the SA card is `source_static` and makes a dynamic claim; the A6 repair did not change this; the draft is already `partial` and carries the variable as pending measurements |
| A6 | no | none | none (first validation's FAIL cleared) | tier1-hypothesis.md:74, tier2-quality-engineer-hypothesis.md:76 and tier2-system-architect-hypothesis.md:92 are each exactly `n/a`; tier2-root-cause-analyst-hypothesis.md:77 is exactly `false`; prose now on separate Reference note lines; first_instrumented_run=true for all four probes (Grep over .dev found the probe names only in 6 files of this run; audit.log records it); limit: the search covered .dev only |
| A7 | no | none | none | producers.md empty by construction; execution-locus.md names a concrete RUN-SITE |
| A8 | no | none | none | execution-locus.md is artifact-file and names no CI arm |
| A9 | no | none | none | the only comparable literal is the RCA `false`, which matches its reference arm (window 2, 0 of 10 clean); the three `n/a` cells are exempt and certify no control; no outcome table for these probes in the report |
| A10 | no | none | none | verdict is partial, not blocked; usable-capture-routes: 2 |

## Notes

- Repairs verified: A6 literals; owner-turn gap about 1 to 18 s in the Summary, Evidence 10 and Diagnosis M3; the "8 human turns, 8 Monitor events and 3 agent notifications" claim replaced by the jq count and Evidence 14 (the old 8 Monitor and 3 agent split matches the validator's own count; the old "8 human turns" does not, 15 owner turns plus 2 re-invocations); the Summary no longer says every table sits next to an owner turn; Evidence 12 caveat and Evidence 13 note present.
- Still uncited in Evidence: "10 of 10 heartbeat-only deliveries with a following reply were followed by a table" (Diagnosis M3), the "16 prompts" and "0 of 10 readable" counts (partly covered by Evidence 12), and the table counts in Evidence 11 rest on tier1-observation.md and were not recounted. Not a citation failure; the report labels them approximate and calls M3 inconclusive.
- Minor: the Grounding Gap says the SA card Timestamp is later than the clock at receipt (about 20:56Z); against the card's current mtime it is only 81 s later, so A3 would not fire on it; not load-bearing.
- Transcript growth: the transcript now runs past line 3993 (first validation saw 3886 lines); lines 2758 to 3588 are unaffected and the cited line numbers still resolve.
- Input gaps: only `assertion_skipped: A2 (diff_path)`.
