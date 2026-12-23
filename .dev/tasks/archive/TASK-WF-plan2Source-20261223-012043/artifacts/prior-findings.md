review: 1 of 4

# Reflect report (UC-1, pre-execution): decide plan 2, refreshed on the issue 1623 base

verdict: FAIL
plan: .dev/tasks/to-do/TASK-WF-plan2Source-20261223-004010/TASK-WF-plan2Source-20261223-004010.md (sha256 dbc977d9dc1cea5892d06a88463adde2dfb2524de1ca778d361dfdab2cbce0e5)
spec: .dev/tasks/to-do/TASK-WF-plan2Source-20261223-004010/source.md (sha256 42e236687b5e5ff89000f6ff0367facf2a83d36c0bfd92782af86e3562adba02)
tier: 2 (rule 4: more than two domains; calibrated confidence 0.656; coverage_degraded parsed-sparse)
finding_counts: blocking 8, label_high 0, medium 6, note 5

## In plain words

Background: this is the first review of the refreshed plan 2 for the Decide feature (issue 917). Two independent reviewers and an adversarial debate checked every claim about existing code against the real files; an evidence check re-read 38 citations and dropped one (a wrong line cite inside the debate note of MF-07; the finding itself stands).
What each answer does: FAIL means the plan must be repaired before anyone runs `/sc:implement` on it. The repair is surgical, on a copy, under the owner's standing order of 2026-12-14. A PASS would have allowed approval.
Risks: the 8 blocking findings are wiring faults between the plan and the existing code (run totals read from the wrong keys, the eval cannot read or open the new run files, a run that ends after the person answered is lost, the closeout path contradicts its own command, two judge and calibration steps make paid calls with no owner start, two parallel builds collide on one folder). None changes an owner decision.

## Method and honest limits

- Reviewers: reviewer-1 (opus class, analyzer) and reviewer-2 (haiku class, qa); executor class is sonnet and is excluded from the reviewers. The blind calibrator also ran on the sonnet class, which collides with the executor class, so `calibrator_diversity` is degraded and independence is not claimed.
- Engine: `legacy` rotation (`panel_fallback_reason`: same as earlier runs on this plan lineage, the executor class sonnet left the panel's anchor slot empty; not re-resolved in this pass).
- Input tree hashed: the plan and its spec snapshot only (the plan names hundreds of repo paths; the reviewers read them live).
- The author's own T1 card suspicions G2, G3 and G5 were confirmed; G1 was judged a design choice; G4 was not examined further.
- Reviewer cards were returned as text in several messages and persisted by the orchestrator; two harness truncations were re-requested. The merge is in `adversarial/merged-findings.yaml`.
- No live model call was made for the plan under review. The review itself used model sessions as the protocol prescribes.

## Findings (merged; grades by the review severity rule)

Blocking:
- MF-01 (Decision) `_models_totals` reads `tokens_in`, `tokens_out` and `seconds`; the pipeline's rows carry `wall_s` and four counters. Evidence: src/superclaude/cli/asks/decide_commands.py:174-180. Fix: Task 22 reads both shapes; Tasks 25 and 26 say ledger seconds excludes `timings.panel_s`.
- MF-02 (Missing) the eval's call reader rejects `decide-models/1` rows and the supervisor appends its own rows to the same file. Evidence: src/superclaude/cli/review/decide/eval/calls.py:111, score.py:406, evidence.py:378. Fix: Task 9 maps or accepts the rows; Tasks 14 and 31 sum only the pipeline's rows.
- MF-03 (Decision) the eval runner reads `resolved/<arm>.json` for every arm and plans seat-plus-chair units for every non-`v0` arm. Evidence: src/superclaude/cli/review/decide/eval/runner.py:483, :508-515, :803. Fix: Task 9 may edit `Run.__init__` and `keys_of`.
- MF-04 (Decision) `route` and `build` refuse an answered ask, so a run that finishes after the person answers never reaches the ledger. Evidence: src/superclaude/cli/asks/decide_commands.py:354-355, decision_decide.py:160-161. Fix: Task 22 records a draft for a non-open ask; Task 28 waits for every pair member or an explicit give-up.
- MF-05 (Decision) the `decided` line keeps only succeeded or failed; no path writes timed out. Evidence: src/superclaude/cli/asks/decide_commands.py:405-407, decision_record.py:61. Fix: Task 22 records the result state; the timeout source is stated or the acceptance word dropped.
- MF-06 (Decision) Task 27's `--no-pr` contradicts `closeout.md` (`Will Not: commit`, `<PR>` required, stop on an unknown flag, only MERGED) and its acceptance check tests only the new reference. Evidence: src/superclaude/commands/closeout.md:35, :42, :60, :70. Fix: name those lines, the SKILL.md boundary and the plugin mirror; test the command's intake.
- MF-07 (Decision) Tasks 12 and 29 (calibrate) and Tasks 14 and 31 (judge) make live paid calls with no owner start, against the plan's own rule. Evidence: src/superclaude/cli/review/decide/eval/runner.py:883, :923. Fix: the owner-started runs include judging, and the calibrate branch ends with a DECISION NEEDED line. (Support that LR-5 includes judging is .dev/issues/917/tracks/track-a/adversarial/adversarial/refactor-plan.md:423, not design-spec.md:274.)
- MF-08 (Decision) the run folder name has no depth, so two parallel builds of a pair in one second collide, and `watch.md:12` says to stop on a refusal. Evidence: src/superclaude/cli/asks/decision_decide.py:181, decide_commands.py:268-270. Fix: Task 22 puts the depth in the run id and tests a fixed clock.

Medium:
- MF-09 a crashed run is recorded as `standard`/`v0` (decide_commands.py:364-369): take pipeline and config from `request.json`; give a tie rule.
- MF-10 Task 25 has no acceptance bullets for `shadow-map`.
- MF-11 Task 9 has no Start state bullet.
- MF-12 `watch.md:18` ("Never run Decide twice for one ask id") contradicts the rerun and the pair.
- MF-13 `human_option` needs `_ID_PARTS` in decision_record.py:84-93, which no task owns.
- MF-14 Task 27's new git and gh text trips tests/skills/test_worker_contract.py:3261-3333 (write-verb classification); name and classify it.

Notes: MF-15 single-writer sentence incomplete; MF-16 `ClaudeProcess` also removes two nesting variables; MF-17 other "eight rules" texts in the cleanup script; MF-18 `owner-only` default depth undefined; MF-19 `--no-pr` does not cover an issue whose pull request merged before its results file (follow-up candidate for the owner).

Probe warnings folded into fixes or listed: INV-002 (ledger seconds excludes `panel_s`), INV-008, INV-011 (asks with `runs: []` for other build refusals must not count toward the 30 answered asks).

## Coverage

Parsed requirements REQ-917001 to REQ-917007: 7 of 7 on `Covers:` lines (reviewer-2 re-derived this). Inferred rows INF-001 to INF-018: five were wrongly or incompletely mapped (INF-003, INF-004, INF-010, INF-011, INF-013); each is addressed by MF-07, MF-06, MF-10, MF-01 and MF-05, MF-06. Union coverage after the repairs is not claimed.

## Findings block

```findings-v1
{"id": "MF-01", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "also writes the picked option id as `pick_option_id` on the `decided` line", "refs": ["Task 22", "Task 25", "Task 26"], "claim": "route sums only tokens_in and tokens_out and reads seconds, so time and cache tokens of the new pipeline are never recorded."}
{"id": "MF-02", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "reads only `result.json` and the file named by `models_path`", "refs": ["Task 9", "Task 14", "Task 31"], "claim": "eval score stops on every decide arm because calls.py rejects decide-models/1 rows and no task maps them."}
{"id": "MF-03", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "this is the only edit to that file", "refs": ["Task 9", "Task 13", "Task 30"], "claim": "eval run cannot open a study with a direct arm and plans wrong call units, so Tasks 13 and 30 fail."}
{"id": "MF-04", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "the person's answer goes to the worker at once and is never delayed", "refs": ["Task 22", "Task 28"], "claim": "route refuses an answered ask, so a run that ends after the answer never reaches the ledger."}
{"id": "MF-05", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "`state` (READY, PARTIAL, EMPTY, BLOCKED, timeout or failed, from the line's status and route)", "refs": ["Task 25", "Task 26"], "claim": "the decided line keeps only succeeded or failed, so the required distinct states cannot be derived."}
{"id": "MF-06", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "commits only the results files of that issue's worktree on the issue branch", "refs": ["Task 27"], "claim": "the new --no-pr path contradicts closeout.md and its acceptance checks never test the command."}
{"id": "MF-07", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "else run `eval calibrate` after `eval freeze`", "anchor2": "Run `eval judge`, `eval score` and `eval report` for study 2", "refs": ["Task 12", "Task 14", "Task 29", "Task 31"], "claim": "calibration and judging are live paid calls that the plan leaves to ungated tasks, against its own rule that only the three named runs are the owner's."}
{"id": "MF-08", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "in parallel (one `build --depth <d>` and one one-shot subagent each", "refs": ["Task 22", "Task 28"], "claim": "two builds of a pair in the same second share a run folder name and one is refused."}
{"id": "MF-09", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The refusal `already_decided` fires only when a `decided` line of the same pipeline already exists", "refs": ["Task 22", "Task 25"], "claim": "a crashed quick or deep run is recorded as standard and v0, mislabelling the pair member."}
{"id": "MF-10", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "`shadow-map <ask id> --option <option id|other>` records the coordinator's mapping", "refs": ["Task 25"], "claim": "no acceptance bullet tests registration, persistence, repeat or conflict of shadow-map."}
{"id": "MF-11", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The code of this launch profile (the launcher) is outside the freeze for now", "refs": ["Task 9"], "claim": "Task 9 changes session startup and has no Start state bullet."}
{"id": "MF-12", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "starts the two decision runs of the pair printed by `shadow-pair` in parallel", "refs": ["Task 23", "Task 28"], "claim": "watch.md line 18 still says never run Decide twice for one ask id."}
{"id": "MF-13", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "`human_option` annotation (an open-set event, no version bump) with the event id `human_option:<ask id>`", "refs": ["Task 25"], "claim": "decision_record.py must list the new event in its id table and no task owns that file."}
{"id": "MF-14", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Add `tests/skills/test_closeout_shadow_results.py` and `tests/unit/test_shadow_results_rules.py`.", "refs": ["Task 27"], "claim": "the new closeout text trips the write-verb classification test in tests/skills/test_worker_contract.py."}
{"id": "MF-15", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`src/superclaude/cli/asks/decide_commands.py` and `docs/reference/decision-ledger.md` by Tasks 22 and 25 in that order", "refs": ["Constraints"], "claim": "the single-writer sentence omits Task 28 and decision_shadow.py."}
{"id": "MF-16", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`ClaudeProcess` copies the parent environment and only updates it", "refs": ["Task 9"], "claim": "ClaudeProcess also removes two nesting variables."}
{"id": "MF-17", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "its rule count and the rule list in the description", "refs": ["Task 27"], "claim": "other eight-rules texts in the cleanup script are not named."}
{"id": "MF-18", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and a `fact` ask with two or more options gives `standard`", "refs": ["Task 22"], "claim": "the default depth of an owner-only ask is not stated."}
{"id": "MF-19", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "(only for a closed issue that has no pull request)", "refs": ["Task 27"], "claim": "an issue whose pull request merged before its results file has no path to GitHub."}
```
