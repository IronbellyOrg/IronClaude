review: 2 of 4

# Re-review of the regenerated plan for issue 1616 (condensed copy of the reviewer's report)

Candidate: .dev/tasks/to-do/TASK-WF-issue1616MoveThe-20261222-184439/TASK-WF-issue1616MoveThe-20261222-184439.md (sha256 starts 54797dd7f55cff3d)
Baseline: .dev/tasks/archive/TASK-WF-issue1616MoveThe-20261222-174322/TASK-WF-issue1616MoveThe-20261222-174322.md (sha256 starts 02cf17c77293a466)
Prior report: .dev/reflect/pre-issue1616MoveThe-20261222175310/REPORT.md
Reviewer: reflect-reviewer, model class opus (read-only). Copy note: the reviewer's Step 1 evidence block (every changed hunk with BEFORE and AFTER lines) is identical to `diff.txt` in this folder and is not repeated here.

## Prior blocking findings, judged on the AFTER text only

- M-01: resolved. Task 2 adds the "never pass the `model` parameter" sentence, the SKILL.md row and the three tests moved to eight refs; Tasks 3 and 4 add their own SKILL.md rows.
- M-02: resolved. `--proxy-log` defaults to the proxy's own rule; `--dry-run` prints the resolved path.
- M-03: open. The gold request goes through the tier id `claude-gw-tier1a`; the proxy treats it as a tier request (local-gateway-alias-proxy.py:689-695 and :719) and writes no `REQUEST alias=` line for it (that line is written only in the branch at :696-706), so the plan's rule can never grade a gold call served.
- M-04: resolved. The rule now needs at least one REQUEST line, at least one RESPONSE line and every RESPONSE naming the expected model.

Medium and Note items M-05 to M-12: addressed (the reviewer lists each; F4 and F9 below are side effects of M-06, M-08 and M-10).

## Findings

| # | Class | Location | What diverged | Severity |
|---|---|---|---|---|
| F1 | repeat of M-03 | plan:26, :124, :111, :140 | Blocking (Decision): a tier-id gold request never gets a REQUEST alias= line, so every gold probe and gold row is unknown; the Task 6 and Task 8 acceptance checks cannot pass. Fix: give tier requests their own clause (a `TIER tier1a: ... -> claude-opus-5-5; answered` line plus a matching RESPONSE line, model-aliases.md:202). | HIGH |
| F2 | drift | plan:83, :96, :111, :115, :124 | Blocking (Decision): the Task 6 probe runs before Task 7 creates models.json and the manifest, while `run` verifies first and reads the expected native id from models.json (the Opus id cannot be a Python constant, test_model_alias_policy.py:116 and :290-312). Fix: give `--probe` an explicit `--expect <native id>` and skip verify for it, or create models.json in Task 6. | HIGH |
| F3 | drift | plan:83, :96, :137, :140 | Blocking (Decision): build-gold parses each gold reply with the case checkout as root, but Task 5 removes that folder after each call, so copy, byte-copy-pin and wording-pin rows are refused as missing-path and no gold.json is written. Fix: build-gold parses without a root and requires `check` `ok` (already recorded at run time), or re-extracts the snapshot. | HIGH |
| F4 | drift | plan:193 | Medium: rewording SKILL.md line 85 breaks the word-for-word pin `_SPAWN_PROMPT_LINE` (tests/skills/test_issue_worker_agents.py:256-262, :332-343), which Task 12's acceptance does not run. | MEDIUM |
| F5 | drift, origin unchanged | plan:193 | Medium: a fifth Wave 4 line with `--root` and `uv run` breaks `test_the_four_command_sites_pass_the_root_quoted` (tests/skills/test_issue_estimate_claim_wiring.py:182-186), which Task 12 runs but does not say to update. | MEDIUM |
| F6 | drift | plan:26 | Medium: any RESPONSE line from another session in the shared proxy log marks a candidate row substituted and uses up the two reruns. | MEDIUM |
| F7 | note | plan:96 | Note: a source-tree path copied into a script comment breaks `test_no_source_tree_path_in_skill_files` (tests/skills/test_issue_protocol.py:1235-1246). | LOW |
| F8 | note | plan:19, :180 | Note: the scope sentence allows only src, tests and the pyproject entry, while Task 11 edits docs/reference/model-aliases.md. | LOW |
| F9 | drift | plan:111, :137, :152 | Medium: the coordinator commands mix a repository-relative script path with a package-relative work folder and name no working folder. | MEDIUM |

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "holds at least one `REQUEST alias=<picker id>` line", "anchor2": "the gold entry with picker id `claude-gw-tier1a` and expected native id `claude-opus-5-5`", "refs": ["src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:694-695", "src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:706", "src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py:907-909", "docs/reference/model-aliases.md:202", "plan:111", "plan:115", "plan:140"], "claim": "A claude-gw-tier1a request goes through _forward_tier and never gets a REQUEST alias= line, so under the plan's attribution rule every gold probe and gold row is unknown and the Task 6 and Task 8 acceptance checks cannot pass.", "repeat_of": "1:M-03"}
{"id": "F2", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "expected native id (from `models.json`)", "anchor2": "Create in `./artifacts/allowed-files-eval/` the four input files.", "refs": ["plan:83", "plan:96", "plan:111", "plan:115", "plan:124", "tests/skills/test_model_alias_policy.py:116", "tests/skills/test_model_alias_policy.py:290-312"], "claim": "The Task 6 probe runs before Task 7 creates models.json and the manifest, while run verifies first and reads the expected native id from models.json (the Opus id cannot be a Python constant), so neither probe row can be graded served."}
{"id": "F3", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "runs `parse_list` on its reply with the case's checkout as root", "anchor2": "and the folder is removed after each call", "refs": ["plan:83", "plan:96", "plan:137", "plan:140"], "claim": "build-gold checks each gold reply against a per-case snapshot that Task 5 deletes after each call, so every copy, byte-copy-pin and wording-pin row is refused as missing-path and Task 8 never writes gold.json."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "\"a text return is no output\" (lines 83 to 85)", "refs": ["tests/skills/test_issue_worker_agents.py:256-262", "tests/skills/test_issue_worker_agents.py:332-343", "src/superclaude/skills/sc-issue-protocol/SKILL.md:85"], "claim": "Rewording SKILL.md line 85 as Task 12 directs breaks the word-for-word pin in test_issue_worker_agents.py, which Task 12's acceptance does not run."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "runs `issue_allowed_files.py check --list \"<D>/allowed-files.md\" --root \"<repository root>\"`", "refs": ["tests/skills/test_issue_estimate_claim_wiring.py:182-186"], "claim": "A house-style uv run check line with --root in claim Wave 4 makes five root sites and fails test_the_four_command_sites_pass_the_root_quoted, which Task 12 names but does not say to update (origin unchanged)."}
{"id": "F6", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "and every such `RESPONSE` line names the expected native model", "refs": ["docs/reference/model-aliases.md:82", "docs/reference/model-aliases.md:192", "docs/reference/model-aliases.md:13"], "claim": "Any RESPONSE line from another session in the shared log, or from the client's own background requests (unverified), marks a candidate row substituted and uses up the two reruns, which puts the six-model acceptance of Task 9 at risk."}
{"id": "F7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "(`src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` lines 90 to 94)", "refs": ["tests/skills/test_issue_protocol.py:1235-1246"], "claim": "If the cited source path is copied into a script comment, test_no_source_tree_path_in_skill_files fails only after the freeze, because Tasks 5 and 6 do not run test_issue_protocol.py."}
{"id": "F8", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "(plus the one `pyproject.toml` exclude entry of Task 7) only", "anchor2": "Add one sentence to the Allow-list bullet at `docs/reference/model-aliases.md` line 43", "refs": ["plan:19", "plan:180"], "claim": "The scope constraint allows edits only under src, tests and pyproject.toml, while Task 11 edits docs/reference/model-aliases.md."}
{"id": "F9", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "eval_allowed_files.py run --role candidate --probe --model claude-gw-gpt-6.1-terra --work-dir ./artifacts/allowed-files-eval", "refs": ["plan:83", "plan:111", "plan:137", "plan:152"], "claim": "The coordinator commands mix a repository-relative script path with a package-relative work folder and give no working folder, so they write to the never-staged project-root artifacts folder or fail to find the script from the coordinator's own worktree."}
{"prior": "M-01", "status": "resolved"}
{"prior": "M-02", "status": "resolved"}
{"prior": "M-03", "status": "open"}
{"prior": "M-04", "status": "resolved"}
```

## Coverage

Covered: the diff hunk by hunk, the whole candidate plan, the spec's Revision 1 list and the prior merged verdict; tests/skills/test_issue_protocol.py (lines 20-310, 515-540, 1185-1285), SKILL.md in full, the proxy source (lines 80-104, 443-466, 640-750, 835-1072), pyproject.toml 165-201, tests/skills/test_model_alias_policy.py, docs/reference/model-aliases.md, MODEL-TIERS.md, tests/skills/test_turn_end_marker.py, tests/skills/test_issue_worker_agents.py, tests/skills/test_issue_estimate_claim_wiring.py. Not checked: whether `claude -p` sends background small-model requests through the proxy (UNVERIFIED; matters for F6 and the Task 6 line counts).

verdict: FAIL
