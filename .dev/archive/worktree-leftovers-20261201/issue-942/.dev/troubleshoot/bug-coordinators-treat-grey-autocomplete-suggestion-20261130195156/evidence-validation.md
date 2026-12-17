# Evidence Validation Report

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-942/.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/REPORT.md.draft
**Timestamp**: 2026-11-30T20:08:27Z
**Total citations**: 18
**Verified**: 18
**Dropped**: 0
**Passed through (command, no reexec)**: 0
**Suggested report status**: partial

The draft already says `partial`, and I found no structural rule that moves it to `blocked` or `FAIL`. Nothing was dropped. `partial` rests on the draft's own low-confidence escalation and its stated grounding gaps, not on a validator finding.

## Verified citations

I re-read every cited range. A grep-equivalent check of citation 14 stands in for re-execution.

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line | `src/superclaude/core/WORKER-CONTRACT.md:124` | verified (S3 row: "the screen shows an empty prompt with no tool running") |
| 2 | file:line | `WORKER-CONTRACT.md:132` | verified (S11 row, quote exact) |
| 3 | file:line | `WORKER-CONTRACT.md:139` | verified (A3 bullet, quote exact) |
| 4 | file:line | `WORKER-CONTRACT.md:141` | verified (input veto, sentence present) |
| 5 | file:line | `WORKER-CONTRACT.md:173` | verified (sentence inside the "Presentation and evidence limits" bullet) |
| 6 | file:line | `WORKER-CONTRACT.md:174` | verified ("an empty prompt, no running tool and no pending ask") |
| 7 | file:line | `WORKER-CONTRACT.md:200` | verified ("Never on silence" line, quote exact) |
| 8 | file:line | `WORKER-CONTRACT.md:323` | verified (phrase present in executable contract prose) |
| 9 | file:line | `tests/skills/test_worker_contract.py:4007` | verified (assert exact) |
| 10 | file:line | `test_worker_contract.py:3916` | verified (assert exact) |
| 11 | file:line | `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130130400/artifacts/captures/D2real-891-grey-suggestion.raw.json:82` | verified (`"❯ Close issue 891",`). The "suggestion" label is attributed to meta.json, and `D2real-891-grey-suggestion.meta.json` does say "Claude Code prompt suggestion, shown grey on screen". |
| 12 | file:line | `captures/D4-typed-draft.raw.json:19` | verified (`"❯ MARKER-942-DRAFT",`). The row shape matches item 11. |
| 13 | file:line | `captures/D7-busy-tool-running.raw.json:17` and `:21` | verified (line 17 `"✢ Tinkering… (0s)",`, line 21 `"❯",` between the rule lines, line 23 `esc to interrupt`) |
| 14 | command | `grep -c '"draft"'` over the eight `*.raw.json` files | verified by Grep equivalent, not re-executed. Grep for `"draft"` over `captures/*.raw.json` found no matches. A Glob confirmed exactly eight raw files: D1, D2, D2real-766, D2real-891, D4, D7, D7b and D8. |
| 15 | file:line | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1611` and `:1617` | verified (the argv and the `tail = terminal.get("tail")` line match exactly). `draft` is not read in the window I read (:1606-1621). The report's "only reader" claim is a repo-wide negative that I did not search. |
| 16 | file:line | `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/tier1-observation.md:28` | verified: the quote is present at line 28. This is a generated card quoting `orca help terminal read`, not an independent capture. |
| 17 | file:line | `.dev/troubleshoot/bug-coordinators-treat-grey-autocomplete-suggestion-20261130195156/behaviour-definitions.md:11` | verified: the "Pressing **Enter** before you accept the suggestion doesn't send it." quote is present. This is also a generated card, so it is documentation evidence, not an observation. |
| 18 | file:line | `src/superclaude/cli/install_core.py:28` and `:59` | verified (`"WORKER-CONTRACT.md",` and `core_files = sorted(core_source.glob("*.md"))`) |

## Dropped citations

| # | Type | Location | Reason | Recommended action |
|---|------|----------|--------|--------------------|
| none | | | | |

## Passed-through citations (command, allow_command_reexec=false)

| # | Command | Note |
|---|---------|------|
| none | | Citation 14 was confirmed with Grep over the cited files, not by running the command. |

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | no | — | — | The max calibrated value is 0.67 (the four cards give 0.58, 0.50, 0.67, 0.67), not below 0.50. The Diagnosis states no definite enum token as an observed output. The cause class "Other" is a classification, and the incident-match inference is already in Grounding Gaps (REPORT.md.draft:124). `observation_paths` supplied; the observed datum is a decision, not an output token. |
| A2 | skipped | — | — | input absent: diff_path (null) |
| A3 | no | — | — | The report Date 2026-11-30T20:07:26Z is earlier than the draft mtime 2026-11-30T20:08:21Z. It is not T00:00:00Z. |
| A4 | no | — | — | Closure verdict `blocked` is in the contract set (REPORT.md.draft:151). |
| A5 | no (judged) | — | — | The system-architect card declares `source_static` plus consumed `log_evidence` (tier2-system-architect-hypothesis.md:8, :86). Its one dynamic sentence, that suggestion and draft read as the same text, cites E7 (captures D2real-891 and D4). I verified those captures: `D2real-891-grey-suggestion.raw.json:82`, `D4-typed-draft.raw.json:19`, and no `"draft"` key in any capture. The other three cards declare `runtime_trace` (candidate-fixes.md:5-10, :36). The architect calibration (tier2-system-architect-calibration.md:72) does not say the class is none or static. It treats the runtime sub-claim as evidenced by captures. See Notes. |
| A6 | skipped | — | — | The draft contains no Reference-context value. `first_instrumented_run={}`, and the tasklist's Discriminator table has no such column (diagnosability-tasklist.md:19-28). Nothing to evaluate. |
| A7 | no | — | — | RUN-SITE is concrete (execution-locus.md:4), not pending-producers. producers.md lists 6 rows. |
| A8 | no | — | — | OBSERVE-VIA is artifact-file (execution-locus.md:6), but the failing arm is a coordinator session, not a CI job (locus :3-4). No CI log or result marker applies. |
| A9 | skipped | — | — | No literal Reference-context expectation exists, and no reference-arm observation is compared. D5 is a cross-session comparison and is explicitly not a control (diagnosability-tasklist.md:25). |
| A10 | no | — | — | capability-verdict is n/a (diagnosability-tasklist.md:4), not blocked. |

## Notes

- **Drop count is zero, and I tried to break citations 11 to 17.** Every quote matched at the cited line, and the items I could check against raw files came out the same. The upstream agents were careful with line numbers. The draft's own Grounding Gaps already list the weak spots: the "grey suggestion" label comes from the coordinator's meta.json, and D6 was not tested. The meta.json I read does carry that label, so the attribution is accurate.
- **Cards used as evidence.** Citations 16 and 17 point at generated artifacts of this run (`tier1-observation.md`, `behaviour-definitions.md`). The quotes are there at the cited lines, so they pass as citations. They are quoting secondary sources: the `orca help` text and fetched Claude Code docs. They do not count as failing-run observations. The draft treats them as documentation, not as observations, so I found nothing to correct.
- **A5 judgement.** The literal trigger could be read as firing, because one card's declared class is `source_static` and it makes a dynamic claim. I judged it not fired because the card also declares consumed `log_evidence` and the dynamic sentence cites the captures I verified. The consensus is not built on an unobserved variable. If the orchestrator reads A5 literally, the consequence is partial, which matches the suggested status, so the outcome is the same either way.
- **Citation 15 scope.** The report calls this "the repository's only reader". I verified only that the cited lines keep `tail` and do not read `draft`. I did not search the repository for other readers. The wording in the draft is a repo-wide negative that this pass did not establish.
- **Claim in Proposed Fix not in the Evidence list.** The pins at `test_worker_contract.py:241` are mentioned only in the fix text. The system-architect calibration reports that it matched (tier2-system-architect-calibration.md:12), but I did not re-Read it. It is not an Evidence citation, so it is not counted above.
- **Minor draft observation.** The draft's Proposed Fix puts the new paragraph before the S-state table header at :119, which corrects the architect card's placement. That anchor is unverified by editing, as candidate-fixes.md:24 says. This is not an evidence defect.
- **Repo rules.** I saw no staging of `.claude/` contents, no `gh pr create` and no upstream interaction in the draft, and no installed primitive was told to read a `src/superclaude/...` path.
- **Inputs.** All inputs were supplied. No assertion was skipped for a missing input except A2, A6 and A9, as shown in the table.
- **Draft input pathologies.** None. The Evidence section exists and is non-empty.

<!-- persisted by the orchestrator on receipt, 2026-11-30T20:10Z; returned by evidence-validator -->
