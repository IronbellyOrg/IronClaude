# Producer inventory and requirement coverage (Task 18, 2026-12-23)

## Inventory

"Bulky" means more than 1000 lines or 200,000 bytes. Counts are of files in this checkout; "refused" is what the real `vcs_evidence.decide` would reject if the file were added today. No producer was changed.
Short paths: `S/` = `src/superclaude/skills/`, `C/` = `src/superclaude/`.

| Item | Verdict | Tracked | Bulky | Who reads it | Lines read |
|---|---|---|---|---|---|
| Debate transcripts | excluded: a decision record that later debate steps read whole; a summary would remove their input | yes, 540 `debate-transcript.md`, median 114 lines | rarely: 13 over the limit, 5 refused | scoring step and refactor-plan step of the same run | S/sc-adversarial-protocol/SKILL.md:206,211,276 |
| Brainstorm outputs | already safe: planning documents | yes, 3790 files under `.dev/brainstorms/` | 63 over, 0 refused | brainstorm's merge step; the person on a partial or failed merge | S/sc-brainstorm-protocol/SKILL.md:297-317; vcs_evidence.py:26,89-92 |
| Eval design transcripts | already safe: nothing bulky found | no transcript is tracked; `.dev/eval-workspaces/cli-eval/design/` holds one tracked file, the merged design | the merged design is 76 lines (3 test input files elsewhere under `cli-eval/` are over the limit; they are not transcripts) | the merged design feeds the authoring step; no step there reads the transcript by name | S/sc-cli-eval-protocol/SKILL.md:95; refs/create-pipeline.md:34 |
| Swarm event writer | already safe: one line per event | default `.dev/swarm-state/` is not ignored, 0 tracked; 146 event logs tracked elsewhere, median 8 lines | no, 0 over | the swarm logs command and terminal view | C/cli/swarm/logging_.py:151-158; config.py:47; commands.py:1909-1911,3329-3330 |
| Issue-folder copy | excluded: copies claim files into the worktree, makes no new content, skips tracked ones | 266 tracked summary and next-steps files | no, largest 126 lines | the worker started in that worktree | S/sc-issue-protocol/scripts/orca_worktree.py:463-530,657-663; C/core/WORKER-CONTRACT.md:469 |
| Restart handoff text | already safe: a distilled document, not the session log | default `.dev/handoffs/` is not ignored, 5 tracked | no, largest 204 lines | the replacement agent and the coordinator | C/core/WORKER-CONTRACT.md:480; C/commands/handoff.md:21,25 |
| Pull-request conflict evidence | already safe: ignored folder, each file cut at a byte limit | no: `.dev/pr-monitor/` ignored, 0 tracked | per-file byte cap | the session resolving the conflict | S/sc-pr-submit-protocol/refs/conflict-intent.md:20-25; C/commands/pr-submit.md:61; .gitignore:259 |
| Eval run layout | already safe: ignored folder | no: `.dev/eval-runs/` ignored, 0 tracked | not tracked | the eval run reporter agent | C/cli/eval/artifact_layout.py:76-87; .gitignore:248; C/agents/eval-run-reporter.md:17 |
| This plan's brainstorm folder | excluded: planning documents | not yet staged (47 files on disk) | 1 file over (`scoring-record.json`, 1171 lines), 0 refused | the design spec and this plan | source.md:3; vcs_evidence.py:26,89-92 |

Remaining risk on the first row: a transcript over the limit written outside `.dev/brainstorms/`, `.dev/design/` or `.dev/research/` is refused at commit and has to be captured by hand.
`.dev/issues/` does hold 10 tracked files the guard would refuse (largest 46 MB of `.jsonl`); the issue-folder copy did not create them.

## What tasks 1 to 17 delivered

FR (functional), NFR (non-functional), AC (acceptance check), P (producer row) and section numbers refer to `merged-requirements.md`. The owner's later rule ("no files longer than 1000 lines kept out but only log files ir evidence, not code or planning docs. just generated artifacts") replaced its measured, per-kind limits.

| Task | Delivered |
|---|---|
| 1 size limit and generated-file list | section 7 limits and section 13 calibration, both replaced by the owner's one flat limit |
| 2 guard rules | section 7 and FR-012 in part; refusal line; AC-02 failing test first; AC-10 with new numbers |
| 3 summary header parser | section 5 header and consistency rules, FR-006, FR-009; AC-12 in part |
| 4 spool writer and secret removal | section 4; FR-001 self-ignore, FR-002, FR-005, FR-011, FR-021 in part |
| 5 summarizers | section 5 bodies, FR-007, FR-008 and FR-010 with one cap, NFR-002, NFR-003 |
| 6 `evidence capture` and `check` | section 2 commands, FR-003, FR-004, FR-013 (no range budget), FR-023, NFR-001, NFR-004 |
| 7 archive keeps the spool | P14, FR-019, AC-07, spool files listed in `saved-paths.txt` (test_save_limit.py:624) |
| 8 backup state reporting | FR-027 (worker and coordinator wording, `cleanup.backup` in handoff.py:223-231,478) |
| 9 pytest without `-v` | section 8, FR-020, AC-11 |
| 10 plan template | P1 |
| 11 implement protocol | P2, FR-022, AC-04, AC-09 first half |
| 12 retry and review prompts | P3 to P7, FR-025 in part, FR-026, AC-05, AC-09 second half |
| 13 stage planner check | FR-016 and section 7 byte source, AC-02 |
| 14 repairable refusal | P8, FR-024 |
| 15 ignore line and pre-commit hook | FR-001 ignore line, FR-014, AC-06 (hook not installed in this checkout) |
| 16 pull-request check and CI job | FR-015, FR-017; release pull requests skip the CI check (task-16-change.md) |
| 17 other producers | P9 to P12 |

P13 (plan revision files) needs no change: they are planning documents, never limited. Rows P15 to P23 are the table above. Section 9 (always staged) holds.

## Partly delivered

- Guard rules (FR-012): only "no spool file", "generated file over the flat limit" and the fixture exception. Summary header facts and kinds are not inputs (vcs_evidence.py:138-156).
- Header consistency (section 5, AC-12): the parser and the raw-status function are tested, but no shipped code calls them, so the commit guard never checks a summary header. "Unavailable, never pass" is protocol wording only.
- Repeat capture (FR-021): reuse works only with `--attempt`; no skill passes it, so each call is a new identity (cli.py:334).
- Saved prompts (FR-025): no prompt-shape rule; an unelided prompt is refused only over the flat limit.
- Architecture (section 2, NFR-007): the code is in `src/superclaude/cli/evidence/`, not `src/superclaude/evidence/`; summarizers read the raw file themselves; test coverage was not measured.
- Open minor findings in the retry notes: a summary block declaring more lines than the file has is accepted (Task 3); a hard kill leaves unredacted bytes in ignored staging that nothing removes (4); an unproven delegate raw file stays in `artifacts/` (11); a long skipped-path list can hide the refusal reason (13).
- Secret removal (NFR-008): a token right after an escaped line break or colour code is now removed (fixed during Task 17); a signed login token over 64 KiB on a very long line can still be written out (documented in secrets.py).
- Why these are partial: no task of the approved plan asked for the missing part (Task 3 asked for the parser and the status function only); the retry-note items are open minor review findings.

## Left out

| Requirement | Reason |
|---|---|
| "every file under `artifacts/` is a summary or a known kind" rule; saved-prompt shape rule; size rule for every `.dev/` file; range size budget (section 7, FR-013) | owner's later rule: one flat limit, generated files only, no planning docs |
| per-kind calibration and per-kind caps (section 13 first slice, question 1) | same |
| one commit per rollout slice (section 13) | plan: one commit at the end unless the person asks for more |
| a real full `make test` run captured as a summary (AC-01); `make test` in AC-08 | full suite runs in CI (coordinator, 2026-12-23); the capture was tested on generated fixtures only |
| CI job as a required check (question 2) | owner's repository setting; until then it only advises |
| live access trial of the evidence repository (question 8) | not run |
| grader output of eval workspaces (question 5, second half) | not measured or routed; not one of this task's inventory items |
| archive at pull-request open, spool retention, origin of old hand-made bulk files (questions 3, 9, 6) | no change made |
