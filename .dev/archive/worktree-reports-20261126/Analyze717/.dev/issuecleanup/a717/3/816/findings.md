# Findings: issue #816 (W8, alert after three bad cycles, FU-4)

Checked 2026-11-24 on branch `ironbelly/Analyze717` at `f2894fc44`. Code path read: `src/superclaude/cli/issue_watch/`.

## Relevancy

Half real. The reader of the audit log is missing, the alert sink is undecided, but the three-bad-cycles condition is already caught by the existing staleness rule in most cases.

- Not built: `status_report` says "`audit` is accepted for the fixed signature and not read" (`src/superclaude/cli/issue_watch/cycle.py:1400-1422`); `audit.py` has no reader (its functions are `AuditLog.append`, `rotate_if_needed` and the line builders, `audit.py:125-143`, `audit.py:263-383`). The runbook says the same: `docs/designs/issue-watcher-setup.md:557` ("`status` does not read the audit log, so that rule is not built"; "The alert sink is follow-up FU-4 and has not been chosen"); FU-4 row at `:671` and `docs/designs/issue-watcher.md:863`.
- Already on master (what covers most of the need): `status` exits 1 when `last_completed_cycle_age_seconds` is above `HEALTH_AGE_S = 900` or null (`cycle.py:45`, `cycle.py:1465`; `cli.py:182-197`). The runbook states 900 s is "three missed 5-minute cycles" (`docs/designs/issue-watcher-setup.md:547`). The last-completed time is set only when the cycle's exit is 0 and no stop reason (`cycle.py:1233-1234`). So three bad cycles in a row (exits 3 to 7 all differ from 0) push the age past 900 s and `status` already exits 1 after about 15 minutes. The case that the age rule misses: a cycle that writes an entry as `failed`/`unknown`/`abandoned` ends exit 7; UNVERIFIED whether such a cycle also skips step 14 (the code line says it needs `_exit() == 0`, so it most likely does).
- Not covered by the age rule: telling "bad cycles" from "no cycles at all", and the alert delivery. Delivery is missing entirely: the watcher sends no alerts (`docs/designs/issue-watcher-setup.md:545`).
- Live relevance: the #717 backlog review of 2026-11-24 states #450 is closed as completed and reports live operation (I did not check the host). If live, the unattended alert path is a current gap. The same review keeps W8 as a "bounded candidate" and asks that the alert destination be chosen with the failure-streak behaviour.
- No open or merged PR builds it (`git log` of `issue_watch/`: #447, #448, #591, #707, #759).

## Value

- Gives: a single non-zero exit that names the cause class (a run of exits 3-7) instead of only "stale", and, once a sink is chosen, a message the owner actually sees.
- Depends on it: the unattended live operation (the live-test items #813, #814 are related evidence, not hard gates after #450's closure), and the observer or `/sc:sweep` that reads `status --json` (`SPEC.md:160`, `SPEC.md:255` FR-44).
- Without it: the age rule still raises exit 1 after about 15 minutes; the owner has to run the check by hand or wire `status || echo` into something (`docs/designs/issue-watcher-setup.md:550-551`). A stopped workspace stays silent (same section, line 555-556), which no in-workspace code can fix.

## Contradictions

- Against stated contracts that W8 would have to amend (not against a decision): `status_report` is documented as reading "`dispatch.json` and the `DISABLED` mtime and nothing else" (`cycle.py:1405-1408`) and the runbook says `status` "reads only the local store" (`docs/designs/issue-watcher-setup.md:553`). Reading `audit.jsonl` changes both statements and the tests that pin them.
- `SPEC.md:217` NFR-04 extends `status --json` with new keys and `SPEC.md:496` S12 pins the status schema in the plan. These are plan references, not build gates: the #717 backlog review of 2026-11-24 says S11/S12/S17 are "not verified current build gates after PR #729" (owner baseline: the merged watcher #707 is the design). The rule kept is only: land the new status key together with any other status change (#814, #820, #811) so the schema changes once. Decision text that expects held issues to be readable from `status` or the audit log: `DECISIONS.md:396`, `debates/D09/VERDICT.md:70`; this supports reading the audit log in `status`, it does not forbid it.
- The one-writer rule (`SPEC.md:215` NFR-02: poll writes store, audit, wakes) is not broken by a read-only reader.
- `~/.claude/WORKER-CONTRACT.md`: no conflict found (the watcher is not a worker).

## Conflicts with other open issues

- #814 (W6, shadow-run check: every cycle exit 0 or a named reason): overlap. Both need one reducer over `audit.jsonl` cycle lines; build the reader once.
- #820 (W12, 7-day SLO review): overlap. `slo_numbers` (`cycle.py:1497`) also reads audit lines and has no caller; the "reader first (maybe a status field)" note there is the same reader.
- #811 (W3, configurable poll interval): conflicts. `HEALTH_AGE_S = 900` equals three 5-minute cycles; a changed interval breaks the age rule unless it scales.
- #823 (W15) and #774 (docs refresh): overlap in `docs/designs/issue-watcher-setup.md` section 12.
- #777 (map manual pieces and decide what to automate): overlap in intent; the alert sink is one of the manual pieces it will list.
- #813 (W5 live firing tests): related; the restart test expects `status` not to exit 6, so a new status exit must not reuse 6.

## Recommended priority

P2: the watcher may be live with no alert path, but the age rule already gives a basic signal, so it is not urgent.

## Recommended complexity and size

medium, M: a new audit reader, a new status field and exit rule, tests for three failing cycles and the clearing cycle; the sink is an owner decision that is not code.

## Suggested action

keep open with changes: (1) add that the owner picks the alert sink in chat first (the issue says "choose where the alert goes"); (2) build one audit-log reducer shared with #814 and #820; (3) say the new exit must differ from 1 (stale) and 6 (store); (4) land the status key together with any other status change (#814, #820, #811) so the schema changes once (the S12 stage number is an unconfirmed plan reference, not a gate); (5) answer the open question in the #717 review about also showing skipped issues and the 100-issue stop; (6) say that the age rule already covers the stale case.
