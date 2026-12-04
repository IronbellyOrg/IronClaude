# Reflect report: pre-execution review of plan TASK-WF-design-20261204-055333 (UC-1)

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.81
citations_total: 120
citations_revalidated: 61
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

- Plan under review (cited as `plan:<line>`): `.dev/tasks/to-do/TASK-WF-design-20261204-055333/TASK-WF-design-20261204-055333.md`
- Design it was built from (cited as `spec:<line>`): `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md`
- Merged verdict with the full evidence of every finding: `.dev/reflect/pre-design-20261204055955/adversarial/merged-verdict.md` (and `.yaml`)

## Verdict

**FAIL for execution as written: 3 blocking findings, 4 medium, 7 notes.** The plan covers the design well (union coverage 0.878, 36 of 41 inferred requirements matched by the deterministic rule, the 5 unmatched rows read by hand as covered except the proposed final gate), but three of its own acceptance checks cannot pass as written. Fixing them changes only task text. The findings are advisory: this review changes no file of the plan.

Review path: Tier 2 (heterogeneous ensemble). Reason: the spec has no requirement ids, so the parse-density guard fired (`coverage_degraded: parsed-sparse`); the plan touches 3 domains (code, tests, docs); the calibrated confidence of the Tier 1 card was 0.73. Three read-only reviewers ran as sonnet, haiku and opus; each card was blind-calibrated (0.82, 0.79, 0.83); the cards were merged by `sc-adversarial-protocol` at depth quick (convergence 0.80).

## Blocking findings

### M-1 (Blocking, Decision): the plan forbids the word `Approved` in every `gh` argument list and also requires it in the approval read
- Location: `plan:52` (Task 2 projection), `plan:83`, `plan:104`, `plan:108` (the bans), `plan:115` (Task 6 requires the word in the projection).
- Spec: `spec:131` (the approval read), `spec:141` and `spec:238` (the bans).
- Evidence: `src/superclaude/cli/issue_watch/predicates.py:20` sets `APPROVAL_FIELD_NAME = "Approved"`; `src/superclaude/cli/issue_watch/github.py:82-87` builds the watcher's projection from it, so the copied projection contains the word.
- Consequence: the safety-scan test would fail on the helper's normal approval read, or the executor invents an exemption. Say whether the ban covers writes of `Approved` only or exempts the one read-only projection, and align Tasks 3, 5, 6 and spec test 14.

### M-2 (Blocking, Missing): Task 14 omits the reference-inventory tests that fail once `refs/prepare.md` exists
- Location: `plan:150` (Task 9 creates the file), `plan:205-208` (Task 14).
- Spec: `spec:85`, `spec:246`, `spec:250`.
- Evidence: `tests/skills/test_issue_protocol.py:227-236` lists exactly six reference files; `:253` and `:297` assert six; `:163-167` requires the spawn-rule sentence in every reference file.
- Consequence: Task 14 must add `prepare.md` to the inventory and set the counts to 7; Task 9 must write the spawn-rule sentence into the new file.

### M-3 (Blocking, Missing): Task 15 re-keys two registry rows, but at least three lines are reworded
- Location: `plan:184` (Task 12 rewords `refs/create.md` line 9), `plan:161` (Task 10 may reword `SKILL.md:120`), `plan:216` (Task 15 names only two `SKILL.md` rows), `plan:219-220`.
- Spec: `spec:217`.
- Evidence: `src/superclaude/skills/sc-issue-protocol/refs/create.md:9` holds `gh api` text and is a registry key at `tests/skills/test_worker_contract.py:4151-4158`; `SKILL.md:120` is keyed at `tests/skills/test_worker_contract.py:4135-4142`; the stale-entry test is at `:4299-4304`.
- Consequence: Task 15 must say "every row whose line Tasks 10 to 13 reword", naming `refs/create.md:9` and, if edited in place, `SKILL.md:120`, or its own acceptance tests fail.

## Medium findings

### M-4 (Medium): nothing says a failed Pipeline write withholds the Status write
- Location: `plan:73`, `plan:82`, `plan:104`. Spec: `spec:135` (Pipeline first so a failure "leaves the issue inert at Backlog"), `spec:193` (other items still tried), `spec:235`.
- Consequence: Tasks 3 and 5 must state the rule and make the failure checks agree with it.

### M-5 (Medium): the design defines `failed` as "wrote nothing", but the Project read comes after the assignee and label writes
- Location: `plan:35` (the plan says `failed` when "nothing could be read", closer to the right rule than the design), `plan:69`, `plan:71`. Spec: `spec:99`, `spec:132-137`, `spec:187`, `spec:196`.
- Consequence: say whether a failed Project query gives `prepare: failed` or `partial` and narrow "wrote nothing" to the exit-1 case.

### M-6 (Medium): Task 12 names a sentence that is not there and misses the one that is
- Location: `plan:184`, `plan:188`. Spec: `spec:88`, `spec:172`.
- Evidence: `src/superclaude/skills/sc-issue-protocol/refs/create.md:107` reads only "Load `refs/labels.md`."; `refs/create.md:118` contains "No self-assignment."
- Consequence: Task 12 should name line 118 and cover it in its acceptance.

### M-7 (Medium): the fork-safety scan applies to the new reference file and the plan does not say so
- Location: `plan:150`, `plan:161`. Spec: `spec:85`, `spec:246`.
- Evidence: `tests/skills/test_issue_protocol.py:1104-1106` runs `gh_lines_missing_repo` (`tests/skills/test_issue_worker_agents.py:45-62`) on `SKILL.md` and every reference file; every `gh issue`, `gh pr` or `gh label` mention, prohibitions included, needs `--repo`.
- Consequence: Tasks 9 and 10 should state the rule.

## Notes

- M-8: Task 6 edits the file Task 4 creates but depends only on Task 3 (`plan:91`, `plan:102`, `plan:113`). The executor's default is sequential in source order, and tasks that touch the same file stay sequential (the "Parallel" rule in the installed `sc-implement-protocol` skill; the line number cited in the merged verdict was dropped, see Grounding Gaps), so nothing breaks; `Depends on: Task 5` would make the graph match.
- M-9: Tasks 7, 10 and 14 say "five new STOP codes" (`plan:131`, `plan:167`, `plan:205`); the design's table has four codes and one usage row (`spec:71-75`), although `spec:86` itself says "five STOP codes", so the wording slip starts in the design.
- M-10: Task 17 edits `docs/user-guide/commands.md`, which the design's files table lacks (`plan:236-245`, `spec:205-217`); `spec:203` allows `docs/`, and the plan discloses it.
- M-11: the 41 inferred rows are partial and lexical, so the 0.878 union coverage is not whole-spec coverage.
- M-12: the design's proposed final gate (full `uv run pytest`, `make lint`) is not carried (`spec:250`; `plan:25`).
- M-13: Task 6's "minus Implement" corrects design test 15 (`plan:115`, `spec:239`) and `src/superclaude/cli/issue_watch/launch.py:55-61` lists Implement; the correction is right but unmarked.
- M-14: Task 3 is large for one review (`plan:63-83`).

## Recommendations

### Recommendation R-001: Resolve the `Approved` ban against the approval read
- **File:** `.dev/tasks/to-do/TASK-WF-design-20261204-055333/TASK-WF-design-20261204-055333.md` (Tasks 2, 3, 5, 6; the design's test 14 at `spec:238`)
- **Change:** state that the ban covers writes of `Approved`, or exempt the one read-only approval projection, and align the four acceptance checks.
- **Verifier:** re-Read Tasks 2, 3, 5 and 6; no acceptance bullet both requires and forbids the word.
- **Linked deviation(s):** M-1
- **Priority:** P0

### Recommendation R-002: Add the reference-inventory updates to Tasks 9 and 14
- **File:** same plan file (Tasks 9 and 14)
- **Change:** Task 14 adds `prepare.md` to the list at `tests/skills/test_issue_protocol.py:229-236` and sets the counts at `:253` and `:297` to 7; Task 9 writes the spawn-rule sentence into `refs/prepare.md`.
- **Verifier:** `uv run pytest tests/skills/test_issue_protocol.py -v` passes after the tasks run.
- **Linked deviation(s):** M-2
- **Priority:** P0

### Recommendation R-003: Widen Task 15 to every reworded registry row
- **File:** same plan file (Task 15)
- **Change:** replace "the two `SKILL.md` rows" with "every registry row whose line Tasks 10 to 13 reword", naming `refs/create.md:9` and `SKILL.md:120`.
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py -k "classified or stale" -v` passes.
- **Linked deviation(s):** M-3
- **Priority:** P0

### Recommendation R-004: State the failure rules for the Project steps
- **File:** same plan file (Tasks 1, 3, 5)
- **Change:** say whether a failed Pipeline write withholds Status, and whether a failed Project query is `failed` or `partial`.
- **Verifier:** each of the two rules has one acceptance bullet and one test case in Task 5.
- **Linked deviation(s):** M-4, M-5
- **Priority:** P1

### Recommendation R-005: Fix the create reference and add the fork-safety rule
- **File:** same plan file (Tasks 9, 10, 12)
- **Change:** Task 12 names `refs/create.md:118`; Tasks 9 and 10 require `--repo <R>` on every `gh issue`, `gh pr` and `gh label` mention.
- **Verifier:** `uv run pytest tests/skills/test_issue_protocol.py -k "carries_repo" -v` passes.
- **Linked deviation(s):** M-6, M-7
- **Priority:** P1

### Recommendation R-006: Tidy the notes
- **File:** same plan file (Tasks 6, 7, 10, 14, 16, 17)
- **Change:** `Depends on: Task 5` for Task 6; "four codes and the usage rule"; one sentence marking the "minus Implement" correction; add the user guide to the design's files table or drop Task 17.
- **Verifier:** re-Read the named tasks.
- **Linked deviation(s):** M-8, M-9, M-10, M-13
- **Priority:** P2

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | The helper does only the four setup writes the owner accepted on 2 December: assign the issue to the running login, apply the watcher's trigger label to the issue, set the Project Status, set the Project Pipeline. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:12` | Task 2 (containment 0.682) |
| INF-002 | It never writes the `Approved` issue field, never records a per-issue grant row, never records any approval. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:16` | Task 9 (containment 0.778) |
| INF-003 | It never creates a label, a Project item, a Project field or a field option. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:17` | Task 3 (containment 0.857) |
| INF-004 | It never runs for a watcher claim. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:18` | Task 11 (containment 1.0) |
| INF-005 | `--prepare` (switch), `--prepare-status <backlog\|research\|spec\|plan\|debug\|ready>`, `--prepare-level <none\|worktree\|full\|full-submit>`. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:26` | Task 1 (containment 0.929) |
| INF-006 | Helper home: a stdlib-only skill script, not a new `superclaude issue-pipeline` verb. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:28` | Task 9 (containment 0.636) |
| INF-007 | No config on this host: skip the cross-check and print `watcher config: not found`. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:34` | Task 3 (containment 0.625) |
| INF-008 | The helper therefore refuses to touch Status or Pipeline when the issue has no live item on the resolved Project (`not set: Status <value>: issue is not in the Project`). | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:39` | Task 3 (containment 0.769) |
| INF-009 | A fresh `--create` issue may not be added yet when the helper looks, so create mode reads up to 3 times, 3 seconds apart, before it reports. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:39` | none by rule; read by hand: covered by Tasks 1, 3 and 12 |
| INF-010 | Not settable: Implement, In progress, In review, Done. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:42` | Task 1 (containment 0.8) |
| INF-011 | Level words map to the option names in `launch.py:82-88`: `none` to None, `worktree` to Worktree, `full` to Full, `full-submit` to Full Submit. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:43` | Task 3 (containment 0.692) |
| INF-012 | Status is written only when the current Status is empty or Backlog (or already the requested value). | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:44` | Task 3 (containment 0.889) |
| INF-013 | Neither Status nor level is written when the issue is already approved, or when the approval cannot be read (fail closed). | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:45` | Task 2 (containment 0.615) |
| INF-014 | `ready` with `--prepare-level none` is a STOP, because a Ready claim without a Pipeline never starts (`launch.py:202-206`). | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:46` | Task 3 (containment 0.667) |
| INF-015 | The final output prints `Pipeline set to Full Submit: with Approved this is the push go for this issue`. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:47` | Task 9 (containment 0.909) |
| INF-016 | The final output prints `Prepare: requested by the typed flag; no grant row and no approval was recorded.` | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:50` | Task 9 (containment 0.909) |
| INF-017 | So `--claim --prepare` with no `--pipeline` runs at level `none` (the line `Level: none (default: --prepare)` is printed) and `--claim --prepare` with an explicit `--pipeline worktree` or `--pipeline full` is STOP `E-PREPARE-PIPELINE-CLASH`. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:53` | Task 7 (containment 0.8) |
| INF-018 | Claim: a new Wave 3b right after Wave 3 (assignment), before the accuracy check, so a later STOP (`E-WORKER-NO-OUTPUT`, `E-ROUTE-FLOOR`) does not undo or skip it; a repeat is safe. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:56` | none by rule; read by hand: covered by Task 11 |
| INF-019 | The helper reports a denied write as `not set: ...: write denied (<first line of the gh error>)` and, for that scope error, adds `fix: gh auth refresh -s project`. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:59` | Task 3 (containment 0.812) |
| INF-020 | `argument-hint` and the Usage block gain `[--prepare [--prepare-status <backlog\|research\|spec\|plan\|debug\|ready>] [--prepare-level <none\|worktree\|full\|full-submit>]]` on both modes. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:65` | Task 7 (containment 0.95) |
| INF-021 | The Outputs table gains `prepare.json` (the helper's JSON, both modes, written only with `--prepare`). | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:81` | none by rule; read by hand: covered by Task 7 |
| INF-022 | New `refs/prepare.md` holds the whole rule set (helper call, output lines, repeat and partial-failure rules, the consent line). | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:85` | Task 9 (containment 0.944) |
| INF-023 | `refs/create.md:9` and `SKILL.md:18` say create makes no self-assignment (B6); both gain "except with `--prepare`". | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:88` | Task 10 (containment 0.733) |
| INF-024 | A `partial` or `failed` result never changes `status: success` and never stops the run: the issue and its comments exist and cannot be undone, as for the worktree warnings. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:99` | none by rule; read by hand: covered by Tasks 9 and 10 |
| INF-025 | Exit codes: 0 the helper ran (any `prepare` value), 2 bad arguments (nothing ran, nothing written), 1 the issue could not be read at all (nothing written). | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:125` | Task 1 (containment 0.875) |
| INF-026 | A failed or unparseable read means `approval unreadable`: no Status or Pipeline write. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:131` | Task 2 (containment 0.778) |
| INF-027 | Each write is skipped when the current value already equals the wanted one (`already`), when a precondition of decision 5 fails (its `not set` reason), or when the option name is not in the field's options. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:135` | Task 3 (containment 0.778) |
| INF-028 | Any `gh` call whose argument list contains the word `Approved`, `label create`, `addProjectV2ItemById`, `deleteProjectV2Item`, `createProjectV2Field` or a `PUT`, `PATCH` or `DELETE` method. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:141` | Task 3 (containment 0.938) |
| INF-029 | The helper reads first and writes only the difference, so a second run on a prepared issue makes zero writes and prints four `already:` lines. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:148` | Task 2 (containment 0.812) |
| INF-030 | A helper exit of 1 or 2 is one warning line (`prepare unchecked: <reason>`, like `criteria handoff unchecked` at `claim.md:86`) and never a STOP, because the Wave 3 assignment already happened. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:170` | Task 11 (containment 0.783) |
| INF-031 | It never runs for the Duplicate stop or the comment-instead branch of step 0, because no issue exists then. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:172` | Task 12 (containment 0.917) |
| INF-032 | With no `--pipeline`, `<L>` is `none` and the printed line is `Level: none (default: --prepare)`. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:174` | Task 11 (containment 0.875) |
| INF-033 | The block never says the issue is "ready to run": it says what was set and that the owner's `Approved` is still needed. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:176` | Task 3 (containment 0.75) |
| INF-034 | Write no literal `gh api` or `gh pr` text in it (use argument lists such as `["gh", "api", ...]`) | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:207` | Task 3 (containment 0.8) |
| INF-035 | add a short "`--prepare` (issue 773)" section | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:214` | Task 16 (containment 0.833) |
| INF-036 | Every new line that names `gh api` (in `refs/prepare.md`, `refs/claim.md`, `refs/create.md`, `SKILL.md`) needs a `never-worker` entry | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:217` | Task 9 (containment 0.812) |
| INF-037 | Safety scan over every argument list the fake saw in every case above | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:238` | Task 5 (containment 0.8) |
| INF-038 | the focused files above, then `uv run pytest`, `make lint`, `make sync-dev`, `make verify-sync`. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:250` | none: the proposed final gate is named in no task (finding M-12) |
| INF-039 | needs the owner's separate go; this document is not that go | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:254` | Task 16 (containment 0.833) |
| INF-040 | The helper does not add an issue to the Project, and the four accepted writes stay four. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:277` | Task 10 (containment 0.75) |
| INF-041 | `--prepare-level full-submit` is allowed. | `.dev/tasks/to-do/TASK-WF-design-20261204-055333/source.md:286` | Task 3 (containment 1.0) |

Pass 1 found 0 parsed requirement ids (no R-, REQ-, SPEC- or T- tokens), so `coverage_pct` is null and `coverage_pct_union` is the only coverage number: 36 of 41 rows matched = 0.8780. Every quote above was checked by `artifacts/coverage.py` to occur on its cited spec line. POSTSCRIPT (evidence-validator drops): none of the 11 sampled rows (INF-001, 005, 009, 013, 017, 021, 025, 029, 033, 037, 041) was dropped, and the validator's spot-checks of other rows matched, so `coverage_pct_union`, `unmapped_requirements_union` and `S_dev_density` (0.122) stand unchanged.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 120` = 0.00

## Run notes (degraded components and deviations of this run)

- `calibrator_diversity: degraded` (all three Anthropic classes were reviewers; opus calibrated every card); `t2_vendor_diversity: single`; `executor_class_resolved: false` (no flag, no environment value).
- Aliases resolved to three distinct classes (`claude-gw-tier1a[1m]`, `claude-gw-tier1b[1m]`, `claude-gw-tier2[1m]`), so Tier 2 ran with three reviewers.
- The adversarial merge ran at depth quick: one debate round, no rebuttal round, no invariant probe; scoring was condensed (dimension counts, not a 30-criterion table per variant); the merge executor was the `merge-executor` agent.
- Reviewer briefs carry grounding hunks as file ranges the reviewer Reads, not as pasted code blocks (the qa brief points at the whole spec body); the Tier 1 card was written by the orchestrator.
- The verification run of §6.1 does not apply to UC-1; no repository file was changed by this review. The only commands run were hashing, one `uv run python` coverage script under the output folder, and read-only greps.
- Input snapshot: the tasklist and the spec; `input_tree_sha256` 015141f064f059cb5490ea190227555fed317fdf97889042cea13e52a24df1d8 was identical at the start and at Wave 5 (`input_drift_detected: false`).
