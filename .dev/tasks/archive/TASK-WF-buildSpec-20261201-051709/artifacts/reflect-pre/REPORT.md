# Reflect report (UC-1, pre-execution): TASK-WF-buildSpec-20261201-051709

Mode pre. Tier 2 (rule 4 plus the parsed-sparse pre-filter). Three reviewers on three model classes (opus, sonnet, haiku aliases), run in parallel; merge done by the orchestrator by hand (no adversarial-protocol run). Evidence-validator agent not run: the three blocking findings below were re-checked by the orchestrator against the files (plan line 61 and 103, source line 35 and 63, the template byte-equality test, `cmp` of the two template files). This is a reduced run; it is advisory under workflow Wave 4.

## Coverage

Pass 1 found 5 IDs (all incidental example tokens: R-6, T-1000, R-1, REQ-899001, REQ-899003). Pass 2 found 35 quote-pinned inferred rows; 31 match a task at containment 0.6 or more, 4 do not (INF-005, 016, 023, 024), all four covered by Constraints or acceptance text elsewhere. `coverage_degraded: parsed-sparse`, `coverage_pct_union` 0.8857, `S_dev_density` 0.1143. Detail: `coverage.json`, `coverage-check.py`.

## Findings (merged, de-duplicated)

### Blocking

- **B-1 Blocking (Decision):** Task 3 says a criteria section starts at a heading that "starts with `done when`"; the spec says "equals `done when`" (source.md:35). Evidence: plan line 61, source.md:35, decision.md:120. A line like "Done when the build passes" would open a section under the plan and not under the spec. Raised by all three reviewers. Fix: restore "equals", add a near-miss fixture to Task 4.
- **B-2 Blocking (Missing):** Task 8 edits two copies of the plan template, but a third copy `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` exists and `tests/commands/test_workflow_command.py:84` requires it to equal the skill ref byte for byte (`test_template_00_authoring_contract` reads the third copy). Task 8's own acceptance (that test still passes) fails as written. Raised by reviewer 1; verified (`cmp` shows the two files identical today). Fix: Task 8 edits all three copies.
- **B-3 Blocking (Decision):** Task 6 states "the planning step after it reads the design file" only for the two default rows; spec 5.4 (source.md:63) requires it for every `/sc:design` step of the final chain, and Task 7's assertion does not check it. Raised by reviewer 2. Fix: add the clause to the Task 6 carry rule and claim Wave 5 sentence and to Task 7's assertion.

### Medium (follow-up candidates, never repaired by Wave 4R; the build applies them where the spec already says so)

- M-1 `body_sha256` wording drops "or newline change"; read the body as bytes (reviewer 1).
- M-2 Task 10 says every case spec carries a block, but `pre-no-block-invariance` must be the existing input unchanged (reviewer 3).
- M-3 Task 10 acceptance counts "two spec blocks" for five block cases; no check of expected values; no dependency on Task 9 for the id-in-constraints case (reviewers 1 and 2).
- M-4 Spec "Citation rate" bullet (source.md:165) has no task; section 10 is not in the build spec (reviewers 2 and 3).
- M-5 INV-002 (`extract` removes a stale `--out` on failure) and the no-ID-token marker line (INV-015) have no named test (reviewer 2).
- M-6 The three reflect contract tests are not in Task 2's acceptance (reviewer 2).
- M-7 CHANGELOG entry is not named in the spec (reviewer 2); kept: repository convention, recorded as a deliberate addition.
- M-8 Task 3's acceptance command omits `--repo`; say `--body-file` replaces `--repo` (reviewer 1).

### Notes

- N-1 Task 11 Depends line omits Task 2 and Task 10. N-2 "patterns of quality-gates.md" are prose; use `_LIST_LINE` of `tests/cli/reflect/test_remediation_source_template.py:22-23`. N-3 `tests/skills/test_codegraph_adoption.py:130` also reads coverage-mapping.md (unaffected).

## Checked clean (reviewer 1)

`ID_REGEX` at coverage-mapping.md:211 and Step 1B.2b at SKILL.md:284 exist as the plan says; the inventory, chain-flag and six-row tests are satisfied by the planned edits; `REQ-899001` parses as one token and `REQ-899-1` yields `REQ-899` only; U+2011 stops incidental tokens; 3-digit ordinals never collide; exit codes 0, 2, 3, 4 are reachable; the plan keeps clear of issue 898's call, reflect's `SKILL.md`, the contract and `src/superclaude/` paths in installed text.

## Counts

blocking 3, label_high 0, medium 8, note 3. Route by rule: surgical.
