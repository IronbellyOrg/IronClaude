review: 2 of 4
verdict: FAIL

Saved by the coordinator from the reflect-reviewer's reply. The evidence block (BEFORE and AFTER lines of the five changed hunks) is left out because it repeats `./artifacts/rereview-diff-w.txt` line for line. Roles: CANDIDATE = the amended plan of this package (sha256 e4619ec6095ef1a3e4033158e5d19301eabcfb09db2f087d6b6c44c92d158935); BASELINE = the archived plan `.dev/tasks/archive/TASK-WF-designSpecR1-20261222-214147/TASK-WF-designSpecR1-20261222-214147.md` (sha256 c0e9d12cca868260767038502526c4f7188e214ce0b940e0ac5a56fe69d8afab); PRIOR = the owner's amendment `.dev/issues/1591/owner-amendment-99pct.md` (items A-1 to A-4). The reviewer could not run commands.

## Prior items

- A-1 resolved: the raw-role rule now names `.diff`, `.tsv`, `.zip`, `.html`, `prompt-` and `review-input-`, and the not-reclassified parenthetical is gone.
- A-2 resolved: every listed limit is the 99th percentile of the non-raw past files plus 10 percent headroom, never the largest file; the script prints the 99th percentile; the Constraints bullet matches.
- A-3 resolved: too few samples is recorded and uses the generic limit; a legitimate past file above a limit is no longer a stop; the expected-outcome sentence is removed; the run-ending sentence names only the two remaining stops.
- A-4 resolved: the too-few-samples acceptance line now shows the record, the generic limit and exit 0; the raw-fixture owner-report line is kept; a new test pins the 99th percentile rule.

## New findings

F1 Blocking(Decision), origin=unchanged, depends on the changed Task 1 limit line. Task 2's acceptance check "a 418-line `old-plan.md`, a 688-line `prior-findings.md` and a 40-line `commit-refused-1.log` are allowed" cannot pass: Task 2's limits are "filled with every number Task 1 printed", and with the limit at the 99th percentile plus 10 percent the prior-findings limit is about 554 lines (245 files; top values 688, 573, 504, 504, 496, 490; 99th percentile about 504), so the 688-line file, the largest of its kind, is refused. The 418-line `old-plan.md` still passes (limit about 459, a thin margin) and the 40-line log passes under the generic limit. The refusal examples still hold: the 5,241-line `review-input-T3-A2.md` and the 2,000-line `t3-lc1.md` are refused by the generic limit of about 425 lines. Fix: change the allowed examples to sizes the derived limits cover, or say the 688-line file is refused and must be captured as a summary.

F2 Medium, origin=changed. The minimum sample count and the percentile method (nearest rank or interpolation) are never stated, so an executor must invent them; with a small sample the 99th percentile is effectively the largest file; the summary-cap kinds are affected most (no summary-shaped past files exist today, so all read `too few samples` and take the generic limit).

F3 Medium, origin=changed. Every `prompt-*` and `review-input-*` file is now raw-role and excluded, so the `saved-prompt` kind and "the margin of the saved-prompt rule" have no samples and no stated derivation (the margin is also missing from the parenthetical list of 99th-percentile limits); the margin silently becomes the generic limit of about 425 lines, and Task 2's rule E2 depends on it.

F4 Medium, origin=changed text on inherited wording. "The median size of the excluded raw files of its kind" has no mapping from a raw file to a kind (raw files are excluded before kind classification); most `.log` files are 1 to 60 lines, so read against the generic limit the stop could fire on today's tree and end the run at Task 1. The owner ordered this stop kept; the plan should say which raw files count for which kind.

F5 Medium, origin=changed. Task 1 says a legitimate past file above a limit "is written through `superclaude evidence capture` and committed as a summary", but Task 1 is a read-only measurement task that runs before the capture command exists (Tasks 4 to 6) and the same paragraph says the script writes nothing but `--out`; a literal executor could try to rewrite about 109 past files. The sentence should say it applies to future files only.

F6 Note, origin=changed. The kinds `plan-diff` and `retry-diff` can no longer receive samples, because `.diff` is now raw-role.

F7 Note, origin=unchanged. `source.md` line 160 and the requirements section 13 (S0) still say "explicit insufficient-samples stop"; the owner's amendment overrides both, so this is not a plan defect.

Checks (c) and (e): Task 5's "Caps come from the table of Task 2", Task 6's `--limits` text and the Constraints bullet agree with Task 1 (the summary-cap defaults are the generic limit, see F2); the changed lines add no checkbox or numbered lines, no requirement ids outside `Covers:` lines and no absolute paths.

## Follow-up candidates

F2, F3, F4, F5, F6 and F7.

## Coverage

Not a scoped PASS: one blocking finding is open. Covered: the 25-line diff and its five changed hunks; A-1 to A-4; the Task 1 body and acceptance lines; the Constraints bullet; Tasks 2, 5 and 6 as dependants; the Wave 3 gate rules on the new text; the coordinator's limits check; `source.md` line 160; requirements section 13; real line counts of `prior-findings.md`, `old-plan.md` and `.log` files under `.dev/tasks`.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "a 418-line `old-plan.md`, a 688-line `prior-findings.md` and a 40-line `commit-refused-1.log` are allowed", "anchor2": "is the 99th percentile of the non-raw past files of that kind plus a 10 percent headroom, never the largest file", "refs": ["Task 1", "Task 2"], "claim": "With the limit set at the 99th percentile plus 10 percent, the prior-findings limit is about 554 lines, so the 688-line prior-findings.md that Task 2 requires to be allowed is refused and the acceptance line cannot pass as written."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "where a kind has fewer than the minimum samples", "refs": ["Task 1"], "claim": "The minimum sample count and the percentile method are never stated, so an executor must invent them and a small kind can end up with its largest file as the limit."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "the margin of the saved-prompt rule", "anchor2": "starts with `gate-`, `prompt-` or `review-input-`", "refs": ["Task 1", "Task 2"], "claim": "Excluding every prompt-* and review-input-* file as raw leaves the saved-prompt kind and its margin with no samples and no stated derivation, so the margin silently becomes the generic limit."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "or that is not below the median size of the excluded raw files of its kind", "refs": ["Task 1", "Constraints"], "claim": "Raw files are excluded before kind classification, so the median of the excluded raw files of a kind is undefined, and read against small raw logs it could stop the run at Task 1 on today's tree."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "A legitimate past file above a limit is not a stop: it is written through `superclaude evidence capture` and committed as a summary.", "refs": ["Task 1"], "claim": "A read-only measurement task that runs before the capture command exists tells the executor to write and commit past files as summaries, which could make it rewrite about 109 files."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`plan-diff`, `retry-diff` and `unknown`", "refs": ["Task 1"], "claim": "The kinds plan-diff and retry-diff can never receive samples now that .diff files are raw-role."}
{"id": "F7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "or as `too few samples` where a kind has fewer than the minimum samples", "refs": ["source.md section 160", "merged-requirements S0"], "claim": "The driving documents still describe an insufficient-samples stop that the owner's amendment replaced; this is not a plan defect."}
{"prior": "A-1", "status": "resolved"}
{"prior": "A-2", "status": "resolved"}
{"prior": "A-3", "status": "resolved"}
{"prior": "A-4", "status": "resolved"}
```

finding_counts: {blocking: 1, label_high: 0, medium: 4, note: 2}
