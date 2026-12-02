```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.73
citations_total: 129
citations_revalidated: 129
citations_dropped: 0
citations_inferred: 3
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflect pre-review: Decide first-slice plan (issue 917)

Plan: `.dev/tasks/to-do/TASK-WF-planTheDecideFir-20261201-200523/TASK-WF-planTheDecideFir-20261201-200523.md` (26 tasks, 11 phases). Advisory review; the plan was not edited by this run.

## Verdict: FAIL

The plan has 13 blocking findings, 18 Medium and 7 Note (38 merged findings, from 3 independent reviewer cards, a 2-round adversarial debate and an invariant probe). Every citation of the merged list was re-read by the evidence validator: 129 of 129 checked, 0 dropped, 4 reworded or trimmed because the validator rated them weak. Full list with evidence: `adversarial/adversarial/merged-verdict.md`.

Why `status: partial` and not `success`: the adversarial convergence gate was blocked by two HIGH invariants that no advocate debated (M-12, M-13), the debate scoring was abbreviated, the calibrator class equals a reviewer class (`calibrator_diversity: degraded`), and the executor class could not be resolved. None of this changes the verdict, which rests on findings that three advocates verified against live files.

## Blocking findings (merged ids, tasks affected)

| Id | Grade | Tasks | One-line statement |
|---|---|---|---|
| M-01 | Decision | 21, 25 | Stage-one eval baseline is the production tier baseline; the spec (l.375) fixes every non-judge role on Claude Sonnet 5.5 |
| M-02 | Decision | 21, 22, 25 | Tier-id requests get no REQUEST proxy-log line, so Task 22 attribution is unknown or INVALID for every baseline role |
| M-03 | Decision | 21, 22 | "Served model differs from requested" is undefined when the request is a tier id |
| M-04 | Safety | 23, 25 | Eval launches via `ClaudeProcess` default to permission bypass and all tools; reader and judge boundaries are unenforced |
| M-05 | Decision | 22 to 25 | Two judges run in parallel but attribution needs exactly one REQUEST line per window; a shared log cannot attribute concurrent calls |
| M-06 | Missing | 1, 2, 4 | The two engine pull requests must precede any Decide code; Task 4 has no stop point |
| M-07 | Missing | 20, 26 | Adding `commands/decide.md` breaks `tests/recommend/test_routing_refresh.py`; no task adds `decide` to `_POST_REFRESH_ADDITIONS` |
| M-08 | Missing | 22, 12 | The digest of the exact bytes given to the reader is not recorded in `models.jsonl` (spec l.78) |
| M-09 | Missing | 13, 14 | The pack has no top-of-pack notice when no owner-origin source was supplied (spec l.174) |
| M-10 | Decision | 25 | The "different vendor" tie-break check reads the tier file `classes` map, which separates Opus, Sonnet and Haiku |
| M-11 | Missing | 15, 25 | The "one real five-card pack" that Task 25 needs is never produced |
| M-12 | Decision | 19, 22 | (probe-only) No production writer for `models.jsonl`: Task 22 is a module with no subcommand and the skill reaches package code only through the CLI |
| M-13 | Decision | 21 | (probe-only) Once M-01 is fixed the Sonnet configuration varies zero roles, so Task 21's "exactly one varied role each" check fails |

## Medium findings (M-14 to M-31) and Notes (M-32 to M-38)

Medium: agent lookup order (M-14); quote check normalises whitespace while spec l.201 says verbatim, with spec l.401 pulling the other way (M-15); how a no-tools agent is declared is unverified (M-16); hand-typed picker ids (M-17); Task 13 too large and cap logic split with Task 23 (M-18); effort mechanism for `claude -p` unspecified, inferred (M-19); Task 24 needs card fields the schema lacks (M-20); no copy register for Decide-owned copies (M-21); ten probe-only items on evidence snapshots, panel briefs, rendered-card quoting, legend states, frozen record, `checks.json` writes, call-cap defaults, the version-guard stored file, refused efforts on tier ids and `make lint-architecture` failing between the skill task and Task 20 (M-22 to M-31).
Notes: missing `Depends on:` lines are latent because `/sc:implement` runs tasks in document order and ignores them (M-32); Task 20 install rationale is wrong (M-33); Task 22 needs no `claude-gw-` literal, a negative finding (M-34); four wording notes (M-35 to M-38).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | Plan the Decide first slice | source.md:1 | containment 0.75, Task 19 |
| INF-002 | the model-team eval layer | source.md:1 | containment 0.5, none |
| INF-003 | applying the corrections in .dev/issues/917/accuracy-check.md | source.md:1 | containment 0.375, none |

`coverage_pct` is null (no parsed ids); `coverage_pct_union` is 0.3333 and `S_dev_density` is 0.6667. Both misses are artifacts of a mechanical matcher on a one-sentence source (no stemming: "team" against "teams"; the corrections sit in the plan's Constraints section, not inside one task). The substantive coverage question was answered by the reviewers against the spec: the plan covers spec sections 1 to 15 except the findings above. The parse-density guard fired (`coverage_degraded: parsed-sparse`), which forbade a Tier 1 stop.

## Tier decision and run quality

- Tier 2: rule 4 fired (4 domains); rules 5 and 6 would also fire (S_dev_density 0.6667, calibrated C of the Tier 1 card 0.51). Details: `artifacts/tier_decision.yaml`.
- Reviewers: three read-only `reflect-reviewer` agents on the sonnet, haiku and opus aliases (analyzer, qa and refactorer lenses). Calibrated confidence: 0.72, 0.80, 0.67 (self-reported 0.78, 0.93, 0.80). The calibrator ran on the opus alias, the same class as reviewer 3: `calibrator_diversity: degraded`.
- Executor class unresolved (`executor_class_resolved: false`); vendor diversity `single` by alias-name heuristic (all aliases are gateway tiers): the anti-self-confirmation guarantee is weakened.
- Debate: 3 advocates, Round 1 and Round 2 (sequential), Round 2.5 probe; 30 diff points, 24 unanimous and 6 by majority; the advocates verified and downgraded several of their own cards' findings and corrected one card's wrong "found true" claim, so convergence was not sycophantic. Scoring was abbreviated: the dual-pass position-bias run was not performed (variant 3 led by 15.5 points).
- Tier 1 card was written inline by the orchestrator (no `root-cause-analyst` spawn) because the guard already forced Tier 2.
- No Wave 6 (no `--remediate`) and no Wave 7 (mode is `pre`).

## Inferred-claim audit

- `citations_inferred: 3`
- Inferred-fraction: `3 / 129` = 0.02

## Recommendations

Each recommendation names the plan task text to change; every verifier is a check the executor can run after the plan is revised.

### Recommendation R-001: Add a frozen stage-one baseline and fix the configuration check
- **File:** plan Tasks 21 and 25 (`.dev/tasks/to-do/TASK-WF-planTheDecideFir-20261201-200523/TASK-WF-planTheDecideFir-20261201-200523.md`)
- **Change:** keep `baseline` as the production configuration and add a separate stage-one configuration with all five roles on `claude-sonnet-5-5` resolved through the tier file; change the "eleven configurations ... exactly one varied role each" check so the Sonnet configuration is the baseline itself and the other seven single-judge configurations vary only the judge.
- **Verifier:** the revised Task 21 acceptance names a test that resolves every role of every configuration and compares it with the stage-one baseline.
- **Linked findings:** M-01, M-13
- **Priority:** P0

### Recommendation R-002: Define attribution for tier-id requests and the expected native identity
- **File:** plan Tasks 21 and 22
- **Change:** state how a call whose requested model is a tier id is attributed (for example VALID-WEAK from the TIER line) and how the expected native model is derived; keep INVALID for named requests only.
- **Verifier:** the revised Task 22 acceptance includes a canned proxy-log case for a tier request that yields a defined state.
- **Linked findings:** M-02, M-03
- **Priority:** P0

### Recommendation R-003: Name the tool restriction for eval launches
- **File:** plan Task 23 (and the reader and judge lines of Task 18)
- **Change:** specify per-role tool restrictions in the `ClaudeProcess` launch (restricted reviewer profile plus an explicit tool list, or the proven agent-file route) and test the constructed command.
- **Verifier:** the Task 23 test asserts the reader command contains no default-tools flag and no permission bypass.
- **Linked findings:** M-04
- **Priority:** P0

### Recommendation R-004: Decide the rule for parallel attribution
- **File:** plan Tasks 22 to 25
- **Change:** add an owner-approved Decided rule: either run every live-eval call that needs attribution one at a time, or keep the seats parallel and mark their rows served-unknown and out of the ranking.
- **Verifier:** an acceptance case with two overlapping calls yields the outcome the rule names.
- **Linked findings:** M-05
- **Priority:** P0

### Recommendation R-005: Add the engine-PR prerequisite before Task 4
- **File:** plan Tasks 1 to 4
- **Change:** insert a coordinator handoff after Task 3 that stops until the two engine pull requests are merged for owner review, and make Task 4 depend on it.
- **Verifier:** Task 4 carries a `Depends on:` line naming the handoff task.
- **Linked findings:** M-06
- **Priority:** P1

### Recommendation R-006: Cover the command-inventory test
- **File:** `tests/recommend/test_routing_refresh.py` (via plan Task 20)
- **Change:** add `"decide"` to `_POST_REFRESH_ADDITIONS` and run that test in Task 20 and Task 26.
- **Verifier:** `uv run pytest tests/recommend/test_routing_refresh.py -q` passes after `commands/decide.md` exists.
- **Linked findings:** M-07
- **Priority:** P0

### Recommendation R-007: Record the reader input digest and give the skill a way to write `models.jsonl`
- **File:** plan Tasks 22, 12 and 19
- **Change:** add the input-bytes digest to the row schema and add a subcommand (for example `models-append`) that the skill calls, because it reaches package code only through the CLI.
- **Verifier:** a test runs the subcommand and reads back a row with the digest field.
- **Linked findings:** M-08, M-12
- **Priority:** P1

### Recommendation R-008: Add the no-owner-source pack notice
- **File:** plan Tasks 13 and 14
- **Change:** require the rendered pack to carry the top-of-pack line when no owner-origin source was supplied.
- **Verifier:** a render test with no owner source finds the line.
- **Linked findings:** M-09
- **Priority:** P1

### Recommendation R-009: Use a vendor field for the tie-break check
- **File:** plan Task 25
- **Change:** take vendor from an explicit field (not the `classes` map) so Sonnet and Opus count as one vendor.
- **Verifier:** the refusal test rejects a Sonnet tie-break judge for the Opus configuration.
- **Linked findings:** M-10
- **Priority:** P1

### Recommendation R-010: Produce the five-card pack or change Task 25's test set
- **File:** plan Tasks 15 and 25
- **Change:** add the five-card pack (and its recorded replay data) to Task 15, or remove it from Task 25's list with a reason.
- **Verifier:** Task 25's acceptance run reads every input its list names.
- **Linked findings:** M-11
- **Priority:** P1

Medium and Note findings carry their own fix lines in `adversarial/adversarial/merged-verdict.md`; they do not block and no repair is started for them.

## Not verified

Whether `claude -p` accepts an effort flag; how a Claude Code agent file declares no tools; the Claude Code documentation (no context7 tool reached the reviewers); the ten probe-only Medium findings were not debated; the plan's task acceptance commands were not executed.
