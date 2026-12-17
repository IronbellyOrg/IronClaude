# Evidence Validation Report (round 1; persisted by the parent from the evidence-validator return)

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/REPORT.md.draft
**Timestamp**: 2026-12-15T15:48:36Z
**Total citations**: 39
**Verified**: 39
**Dropped**: 0
**Passed through (command, no reexec)**: 0
**Suggested report status**: partial

Reason for partial: no citation failed, but two structural rules need repair (A6, A7) and A1 adds a partial. A8 did not fire, so blocked does not apply.

`RUN` = `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125`.

## Verified citations

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 1 | file:line | `/usr/local/bin/coordinator-ensure:155` (Evidence 1) | verified |
| 2 | file:line | `src/superclaude/skills/ccsession-tag/ccsession-orca:171` (Evidence 2) | verified; `*) plain=0 ;;` is inside the loop at 166-173, and `plain=1` calls the reopen at 175-176 |
| 3 | file:line | `src/superclaude/skills/ccsession-tag/ccsession:828` (Evidence 3) | verified |
| 4 | file:line | `/home/coder/.aidev/logs/coordinator-ensure.log:369` (Evidence 4) | verified |
| 5 | file:line | `/home/coder/.config/orca/logs/daemon.log:10578` (Evidence 5) | verified; 20:40:02.619Z, same second as item 4, session id matches |
| 6 | file:line | `RUN/tier1-observation.md:83` (Evidence 5) | verified; 2471fb62 first=20:40:43Z |
| 7 | file:line | `/home/coder/.config/orca/logs/daemon.log:10619` (Evidence 6) | verified; `Coordinator@@cff7dfc1` created at 2026-12-14T16:39:14.560Z |
| 8 | file:line | coordinator-ensure.log:369-373 and `RUN/observation-addendum-2.md` O16 (Evidence 6) | verified; O16 is a verbatim copy of log lines 366-373; a grep of the log found no "starting one" line on 12-14 or 12-15 and no "creating the Coordinator worktree" line; only `.log` was read, not `.log.1` |
| 9 | file:line | `/usr/local/bin/coordinator-ensure:65` (Evidence 7) | verified |
| 10 | file:line | `/usr/local/bin/coordinator-ensure:125` (Evidence 8) | verified |
| 11 | file:line | `/usr/local/bin/coordinator-ensure:140` (Evidence 9) | verified |
| 12 | file:line | `src/superclaude/skills/ccsession-tag/ccsession:780` (Evidence 10) | quote verified, but the gloss is overstated (see Notes) |
| 13 | file:line | `src/superclaude/cli/asks/net.py:44` (Evidence 11, Diagnosis) | verified |
| 14 | file:line | `RUN/tier1-observation.md:99` (Evidence 11) | verified; `enabled: false` |
| 15 | file:line | `src/superclaude/core/WORKER-CONTRACT.md:101` (Evidence 12, Documentation Context) | verified |
| 16 | file:line | `RUN/tier1-observation.md:100` (Evidence 12) | verified |
| 17 | file:line | `/usr/local/bin/aidev-startup:198` (Evidence 13) | verified |
| 18 | file:line | `/usr/local/bin/aidev-startup:191` (Evidence 13) | verified; the cron line and the boot line use the same `aidev_coord_lock` with `flock -n` |
| 19 | file:line | `/home/coder/.local/state/ccsession/orca-tabs/7b22267d-b54f-4f4f-8172-cd48cda2424d+ba84e4bd-d44f-4b8c-9e15-971352928292:1` (Evidence 14) | verified; line 1 `2471fb62-...`, line 2 the Coordinator folder, line 3 `term_ff7e6e87-...` |
| 20 | span | `RUN/observation-addendum.md` O14 | verified |
| 21 | file:line | `src/superclaude/core/WORKER-CONTRACT.md:463` | verified, the closure clause |
| 22 | file:line | `src/superclaude/core/WORKER-CONTRACT.md:330` | verified; holds the terminal-close rule |
| 23 | range | `/usr/local/bin/coordinator-ensure:117-157` | verified |
| 24 | file:line | `/usr/local/bin/coordinator-ensure:102` | verified; the `worktree create` call |
| 25 | file:line | `/usr/local/bin/coordinator-ensure:113` | verified; early `bad ...; return 0` when the branch was renamed (log line 362 shows the FAIL for `orchestrator-sandbox`) |
| 26 | range | `/usr/local/bin/coordinator-ensure:71-74` | verified; `contains($o) or contains($c)` is case-sensitive; the live title `COORD-Ironclaude-2` is at `RUN/tier1-observation.md:102` |
| 27 | range | `/usr/local/bin/aidev-startup:188-198` | verified |
| 28 | span | `RUN/tier1-observation.md` O3 | verified (line 19, hash prefix `4241e74fef30a926` on both copies) |
| 29 | span | `RUN/observation-addendum.md` O15 | verified (0 lines found, inconclusive) |
| 30 | file:line | `RUN/wave1_6-branch-B.md:19` ("13 terminals") | verified |
| 31 | span | `RUN/tier2-root-cause-analyst-calibration.md` Evidence grounding row (line 14) and Notes (line 65) | verified; the calibrator counted 17 and 5 + 17 = 22 |
| 32 | file:line | `src/superclaude/core/WORKER-CONTRACT.md:326` | verified (negative claim: it is the O5 chain-merge-order rule, not the terminal-close rule) |
| 33 | file:line | `RUN/wave1_6-branch-B.md:12` ("301 files") | verified; `RUN/tier1-observation.md` O10 does not contain 301 |
| 34 | path | `.dev/releases/backlog/issue-watcher-zero-setup/requirements.md` R38 | verified (line 64, a long line not read in full) |
| 35 | path | `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` | exists |
| 36 | path | `docs/user-guide/ccsession.md` | exists |
| 37 | file:line | `RUN/adversarial/self-review.md:5` | verified; FAIL, 5 BLOCKING and 5 MINOR |
| 38 | paths | Audit section files | all exist |
| 39 | paths | Pipeline Hardening Closure: 4 evidence cards | all exist; the closure fields match `RUN/hardening/hardening-verdict.md` lines 5-24 |

## Dropped citations

none

## Passed-through citations

None. The draft cites no executed command with output.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | yes (borderline) | `deduced_headline` | partial (draft already partial) | The headline cause class "Race / concurrency" is definite while its replay half is "unobserved" in the draft's Grounding Gaps; the token appears in no captured failing-run span. Calibrated confidence max is 0.50, so the "below 0.50" clause alone does not fire; it fires on the second clause only |
| A2 | skipped | none | none | input absent: diff_path (null); `assertion_skipped: A2 (diff_path)` |
| A3 | no | none | none | The draft Date `2026-12-15T15:47:12Z` is within 5 minutes of the newest input artifact and is not T00:00:00Z |
| A4 | no | none | none | `RUN/hardening/hardening-verdict.md:24`: `pipeline_hardening_verdict = blocked` |
| A5 | no | none | none | Debate artifacts exist; `RUN/candidate-fixes.md:12` says Wave 4 debates; the calibrations state `source_static` plus `log_evidence`; `tier1-calibration.md` states no evidence class, so that card was not checked for this clause |
| A6 | yes | `reference_value_not_literal` | structural FAIL: the orchestrator must repair and revalidate; suggested status partial | `RUN/tier2-devops-architect-hypothesis.md:86` reads `Reference-context value: n/a (first instrumented run).` `first_instrumented_run={}` is unknown and earns no exemption; the value is also not exact `n/a` because it carries a parenthetical |
| A7 | yes | `run_site_unresolved` | structural FAIL: the orchestrator must repair and revalidate; suggested status partial | `RUN/execution-locus.md:5` reads `RUN-SITE: pending-producers (resolved in producers.md: ...)`, and `RUN/producers.md` has 3 producer rows; the field still starts with the token `pending-producers`; the locus file is dated 15:03:21Z, before `producers.md` (15:26:47Z) |
| A8 | no | none | none | `RUN/execution-locus.md:7` and `:16`: arm 1 is this host's cron, arm 2 is "nobody"; neither is a CI job |
| A9 | no | none | none | No reference-arm observation was captured (P1-ref and P3-ref pending); the CONTROL row's literal `1` matches the observed count 1 at 21:25 |
| A10 | no | none | none | `RUN/diagnosability-tasklist.md:3`: `capability-verdict: n/a`; one usable capture route (R1) |

## Notes

- Item 12 (Evidence 10, `ccsession:780`): the quoted comment is there, but the gloss "tab records are dropped only when the conversation is gone" is too strong. Line 779 says a session's id is "taken off every other tab", lines 804-806 delete other tab files that hold the same session, and `orca_tab_prune` (lines 744-769) only judges files older than 10 minutes and runs at most once every 10 minutes. The conclusion "records are history" holds; the word "only" does not. The report-writer should drop "only" or re-cite 744-769.
- Uncited counts left unchecked: the Diagnosis says tabs came back "at 22:41, 00:32, 01:53 and 16:39"; in `RUN/tier1-observation.md` O10 line 85, `ebb78f4f` (00:33:20Z) is marked "new", not "resumed", and the 00:32:41 time comes from the M1-TRIGGER row. "17 + 5 = 22" and the tab-id date range (2026-11-30 to 2026-12-13) were not recounted by the validator (it relied on the calibrator's re-read).
- Out-of-repo and not-checked items: the Coder-repo file `templates/VSCode-AIDev02/image/bin/coordinator-ensure` and Coder issues 516, 531 and 552 are outside this checkout; only the hash match in O3 supports the first. Only the current `coordinator-ensure.log` was grepped for the P2 line, not `.log.1`.
- All citation errors are in interpretation (item 12), not in file or line numbers.
- Skipped inputs: `assertion_skipped: A2 (diff_path)`. For A6, the draft has no Reference-context field; the finding comes from a hypothesis card, and the orchestrator decides whether that value is repaired or a probe-level `first_instrumented_run` is supplied.
