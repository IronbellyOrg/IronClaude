# Evidence Validation Report

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-1078/.dev/troubleshoot/bug-coordinator-relay-owner-own-words-20261212012541/REPORT.md.draft
**Timestamp**: 2026-12-12T01:41:40Z
**Total citations**: 14 (12 file:line locations, 2 commands)
**Verified**: 12
**Dropped**: 0
**Passed through (command, no reexec)**: 2
**Suggested report status**: partial

Status is partial because rule A5 fired. No citation was dropped. The draft already carried `partial`, so the suggestion matches it.

Citations are counted per cited location. Evidence 7 holds two lines (349 and 354). Evidence 8 holds one command and one `file:line` (the test regex at line 56).

## Verified citations

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line | `src/superclaude/core/WORKER-CONTRACT.md:60` (evidence 1) | verified. Clause (c) text matches, including "the time". |
| 2 | file:line | `src/superclaude/core/WORKER-CONTRACT.md:64` (evidence 2) | verified. The "Recording" bullet matches, including "and the date". |
| 3 | file:line | `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:68` (evidence 3) | verified. The `<what>` provenance sentence matches. |
| 4 | file:line | `src/superclaude/skills/sc-implement-protocol/refs/qa.md:256` (evidence 4) | verified. The "quoting ... naming the relaying coordinator, in `<what>`" phrase matches. |
| 5 | file:line | `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:208` (evidence 5) | verified. The only relay example has no date. |
| 6 | file:line | `src/superclaude/core/WORKER-CONTRACT.md:393` (evidence 6) | verified. The sentence is inside the peer-coordinator rule (WC-18, lines 387-396). |
| 7a | file:line | `src/superclaude/core/WORKER-CONTRACT.md:349` (evidence 7) | verified. Item 2, "Lifting the freeze", matches. |
| 7b | file:line | `src/superclaude/core/WORKER-CONTRACT.md:354` (evidence 7) | verified. Item 3, the pre-resume check, matches. Lines 356-357 support the "Ruling line must already be in the ledger" reading. |
| 8b | file:line | `tests/skills/test_confirmation_channels.py:56` (evidence 8) | verified. The `RELAY` regex matches exactly. A grep of the file found no date or owner-limit pin, so "pins no date and no owner limit" holds. |
| 9 | file:line | `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:720` (evidence 9) | verified. "Nothing checks who wrote the line." is in item 8. |
| 10 | file:line | `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:888` (evidence 10) | verified. "Only the person gives a Ruling (D2)" is in the Table E decision row. |
| 11 | file:line | `src/superclaude/skills/sc-implement-protocol/refs/retry.md:504` (evidence 11) | verified. The "Ruling eligibility rule" text matches. |

## Dropped citations

| # | Type | Location | Reason | Recommended action |
|---|------|----------|--------|--------------------|
| none | | | | |

## Passed-through citations (command, allow_command_reexec=false)

| # | Command | Note |
|---|---------|------|
| 1 | `timeout 120 uv run pytest tests/skills/test_confirmation_channels.py -q` → `11 passed in 0.07s` (evidence 8) | Not re-executed by policy. It matches tier1-observation.md obs. 1, which gives `collected 11 items` and `11 passed in 0.07s`. |
| 2 | `cmp` of the `~/.claude/` installed copies against `src/superclaude/` (evidence 12) | Not re-executed by policy. It matches tier1-observation.md obs. 3. |

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | no | — | — | The draft has no definite enum or producer-enum headline token. The highest calibrated confidence is 0.58 (tier1-calibration.md:36-37), not below 0.50. The observation-corpus clause has no token to test. |
| A2 | skipped | — | — | input absent: diff_path is null, and no instrumentation or fix diff exists. |
| A3 | no | — | — | The draft's Date is 2026-12-12T01:40:47Z against a draft mtime of 01:41:35Z; not later than mtime plus 5 minutes and not T00:00:00Z. REPORT.md.draft:13 |
| A4 | no | — | — | Prose says "Pipeline hardening not applicable". hc0-boundary-scan.md:3 gives `pipeline_hardening_applicable = false` and every boundary row is `not_applicable`. REPORT.md.draft:120 |
| A5 | yes | `consensus_on_unobserved` | partial | candidate-fixes.md:7 says "consensus on the diagnosis" and :12 says Wave 4 was skipped, so adversarial_invoked is false. All four calibrations declare `evidence_class: source_static` (tier1-calibration.md:10; tier2-root-cause-analyst-calibration.md:10). Two cards make dynamic claims that source reading cannot settle. The root-cause-analyst's "through the live workflow" claim is flagged at tier2-root-cause-analyst-calibration.md:13 and :71. The system-architect's claim (3), on Orca inbound-delivery behaviour, is flagged at tier2-system-architect-calibration.md:68. The draft hedges both and lists them under Grounding Gaps. |
| A6 | no | — | — | The draft has no discriminator form and no Reference-context value. first_instrumented_run is unknown. |
| A7 | no | — | — | producers.md has 0 producer rows (producers.md:2). RUN-SITE is `unknown`, not `pending-producers` (execution-locus.md:4). |
| A8 | no | — | — | OBSERVE-VIA is artifact-file (execution-locus.md:6), but the failing arm is a worker Claude session, not a CI job (execution-locus.md:3-4). |
| A9 | no | — | — | No literal Reference-context value exists to compare with a reference-arm observation. |
| A10 | no | — | — | No capability-verdict of `blocked` appears in the draft. |

## Notes

- **No drops.** Every quote matched on a fresh Read at the cited line, and none sat inside a comment or docstring.
- **Other citations in the draft body** (not counted, but checked): `WORKER-CONTRACT.md:67` (WC-17) names only the reply to the worker's own `ask`; `WORKER-CONTRACT.md:341-362` is the full "After an `/sc:implement` stop" section; architecture reference lines 719 and 725 carry the old "only the person gives a Ruling (D2)" wording and the three-channel text respectively; `WORKER-CONTRACT.md:469` (cited in candidate-fixes.md, not in the draft) does say the coordinator "records the Ruling line"; the plugin tree has mirrors only for `ledger.md` and `qa.md`.
- **A claim to keep an eye on.** The Summary names "PR 1227 (commit ecea0ba3a)" and `integration` with no `file:line` or captured command. The draft's own Grounding Gaps already admit that the pre-PR text was not read. The validator could not verify this from the files it was given. (Parent action: the commit subject is added as evidence 13 from a captured `git log` result, appended to tier1-observation.md as obs. 5.)
- **Interpretation, not a citation defect.** The Diagnosis says "the contract states no owning-coordinator limit". Line 60 says "from the coordinator's own chat session", which is arguably a weak limit. The draft hedges this with "best-supported reading, not a proven one" and with the F1 fork. Nothing was dropped for it.
- **A5 and status.** A5 contributes partial. The draft already reports `partial` with `low_confidence` and lists the unobserved live run.
- **Skipped inputs.** `assertion_skipped: A2 (diff_path)`. A6 and A9 were not evaluated because the draft has no Reference-context form. `tasklist_path` is null. **Input gaps.** None.
