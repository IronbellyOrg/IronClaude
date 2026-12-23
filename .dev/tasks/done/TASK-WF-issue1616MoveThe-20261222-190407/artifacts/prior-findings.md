review: 3 of 4

# Re-review 3 of the revised plan for issue 1616 (condensed copy of the reviewer's report)

Candidate: .dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-185823/TASK-WF-issue1616MoveThe-20261222-185823.md (sha256 starts 9e289e87daca4b8a)
Baseline: .dev/tasks/archive/TASK-WF-issue1616MoveThe-20261222-184439/TASK-WF-issue1616MoveThe-20261222-184439.md (sha256 starts 54797dd7f55cff3d)
Prior report: .dev/reflect/pre-issue1616MoveThe-20261222175310/re-review-1/REPORT.md
Reviewer: reflect-reviewer, model class opus (read-only). Copy note: the reviewer's Step 1 evidence block (every changed hunk with BEFORE and AFTER lines) is identical to `diff.txt` in this folder and is not repeated here.

## What the gateway proxy writes for a `claude-gw-tier1a` call (reviewer read local-gateway-alias-proxy.py)

- Lines 689-695: a `claude-gw-tier<N>` id is routed as a tier request and goes to `_forward_tier` (line 719); the `REQUEST alias=` line (line 706) is written only in the branch for named models (lines 696-706), so a tier request gets none.
- Lines 901-909: `_forward_tier` writes `TIER tier1a: <slot> -> <model>; answered status=<status>` after a reply below status 400; MODEL-TIERS.md line 109 puts `claude-opus-5-5` first in Tier 1a, so the expected native model appears in that line and the plan's pattern matches the real text.
- Lines 1069-1071: `RESPONSE backend served model=<served>` is written when a model field shows in the first 8 KB of the reply. The plan requires no line order.

## Prior blocking findings, judged on the AFTER text only

- F1: resolved. The tier clause at plan line 26 and in Task 5 matches what the proxy writes; Task 5's acceptance requires a tier-id window test; Tasks 6 and 8 use the clause.
- F2: resolved. `--probe` takes `--expect <native id>`, skips verify and reads no models.json, cases.json or manifest.json; the Task 6 commands pass `--expect`; the native id is on a command line, not in a Python constant.
- F3: resolved. build-gold requires status `served` and `check` `ok` and parses without a root; no checkout-root argument remains for it.

## New findings

- G1 (note, origin=changed, plan:140): Task 8's parenthetical requires "no `REQUEST` line" in a gold window, which the Constraints rule and Task 5 never state; wording only.
- G2 (note, origin=changed, plan:83 and :96): Task 4 says `run` always verifies first while Task 5 exempts `--probe`; the specific Task 5 text and its test settle it; wording only.

Nothing is blocking. Items F4 to F9 of the prior report are not made worse by any changed hunk.

## Findings block

```findings-v1
{"id": "G1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a `TIER ... answered` line and `RESPONSE` lines, no `REQUEST` line", "anchor2": "a tier picker id such as `claude-gw-tier1a` gets no such line", "refs": ["plan:26", "plan:96", "plan:140", "src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:706"], "claim": "Task 8's acceptance parenthetical requires no REQUEST line in a gold window, a condition the Constraints rule and Task 5 never state, so a code-graded served row with a stray foreign REQUEST line would disagree with the acceptance wording."}
{"id": "G2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "and `run`, `score`, `report` and `select` call it first", "anchor2": "it skips `verify` and reads no `models.json`, `cases.json` or `manifest.json`", "refs": ["plan:83", "plan:96", "plan:99"], "claim": "Task 4 says run always verifies first while Task 5 exempts --probe; the specific Task 5 text and its test settle it, so this is wording only."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
```

## Coverage

Covered: every hunk of diff.txt; the whole candidate plan for restatements of the rule and for any remaining checkout-root mention; the prior report's three blockers; local-gateway-alias-proxy.py lines 630-729 and 760-1072 and `TIER_PREFIX` at line 148; docs/reference/model-aliases.md lines 165-209; tests/skills/test_model_alias_policy.py lines 1-330; the tier1a row of MODEL-TIERS.md and ccsession-models.json. Not checked: whether a headless `claude -p` call sends background requests through the proxy (unverified; settled by the Task 6 probe); the "Revision 1" section of source.md beyond what the diff reflects.

verdict: PASS
scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn
