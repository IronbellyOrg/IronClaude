```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.68
citations_total: 73
citations_revalidated: 73
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

> **Why `status: partial`:** no citation was dropped (73 of 73 re-read and verified). The status is partial because the debate's invariant gate blocked a clean convergence status at standard depth: three HIGH-severity probe rows (INV-005, INV-012, INV-016) were unaddressed when the debate ended. They are carried inside findings M1 and M3, so nothing is hidden. Convergence itself was 0.929. `confidence_calibrated` is the blind calibration of the first-pass card (0.68); the two reviewer cards were calibrated at 0.84 and 0.68. Citation policy: the count exceeded 20, but every citation was re-read, so the policy recorded is `full_reread`.

# Reflect report: pre-execution review of the issue 1105 plan

- Mode: pre (UC-1). Tier reached: 2 (the parse-density guard forced it: 32 inferred requirement rows against 8 parsed ones).
- Plan reviewed: .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md
- Spec snapshot: .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md
- Output folder: .dev/reflect/pre-designSpec-20261211190002

## Verdict

FAIL. The plan covers all eight acceptance criteria and every task is grounded in real code, but three blocking defects (M1, M2, M3) make it unfollowable to a correct first-run result as written. Two medium findings (M4, M5) and three notes (M6, M7, M8) are recorded. Convergence of the two reviewers' debate was 0.929, but the invariant gate blocked a clean convergence status (three HIGH probe rows, INV-005, INV-012 and INV-016, carried inside M1 and M3).

## Coverage

- Parsed requirements: 8 (REQ-1105001 to REQ-1105008), all mapped to at least one task. coverage_pct 1.0.
- Inferred requirement rows: 32 kept, 1 dropped before review (INF-014, quote not verbatim). Union coverage 0.85, S_dev_density 0.15, coverage_degraded parsed-sparse.
- Unmapped inferred rows: INF-001, INF-002, INF-007, INF-017, INF-025, INF-033. The reviewers checked each: all are boundary or constraint statements carried by the plan's Constraints lines or a named acceptance criterion; none is a missing requirement.
- Gap found after extraction: the spec's validation instruction (before the pull request: the full `uv run pytest`, `make lint`, `make verify-sync`) is not among the parsed or inferred rows. It is reported as finding M3. The coverage numbers above were computed before the debate and are not changed by it.

## Tier 2 panel and debate

| Seat | Persona | Model | Calibrated confidence |
|---|---|---|---|
| t5a-1 | analyzer | claude-sonnet-5-5 | 0.84 |
| t5b-1 | qa | claude-haiku-5-5 | 0.68 |

- The first-pass card was calibrated blind at 0.68. A third panel seat had no model available in the anthropic-only environment and was skipped, so the panel ran at the floor of two reviewers.
- Debate (sc:adversarial, standard depth): agreement 0.857 after round 1 and 0.929 after round 2; one point without advocate agreement (C-002), ruled MEDIUM by the judge. Base card: reviewer 1. Taxonomy gate passed.
- Invariant probe: 16 rows, 8 unaddressed (3 HIGH). The three HIGH rows are carried inside M1 and M3, not hidden. Status of the merge: BLOCKED_BY_INVARIANTS.
- Identity: the pinned models are as resolved by the panel; the reviewers' self-reports do not match the pins (sonnet seat named a gateway alias, haiku seat named another vendor), so no claim of verified independence is made.

## Findings

### Finding M1: Task 2's pending-retry tests cannot reach the code they test

- **Mapped plan item:** Task 2 (and Task 1)
- **Spec section:** single audit read, status report (source.md section on the shared tail)
- **Grade:** BLOCKING (Decision)
- **Class:** unpassable-check
- **Claim:** Task 2's pending-retry cases cannot reach retry_state pending as written: the shipped retry gate is closed and the unknown entry needs an Orca-format id, prompt, directory and recent pending time. The counting row then passes untested; the spy, parity and list/dict tests get gate_closed and fail.
- **Evidence (re-Read by the evidence validator):**
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:52-60 "shows 1 call with a pending retry"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:64-68
  - src/superclaude/cli/issue_watch/launch.py:124 "AUTO_RETRY_ALLOWED = False"
  - src/superclaude/cli/issue_watch/cycle.py:2417-2427 "elif not launch.AUTO_RETRY_ALLOWED:"
  - src/superclaude/cli/issue_watch/cycle.py:2453-2458 "if pending_items:"
  - src/superclaude/cli/issue_watch/record.py:714-739 "return "retry_id_unusable""
  - tests/issue_watch/test_cycle.py:7413-7415 "monkeypatch.setattr(cycle.launch, "AUTO_RETRY_ALLOWED", True)"
  - tests/issue_watch/test_cycle.py:7427-7448 "An ``unknown`` entry written ten minutes ago that the pass may replay."
- **Grade rationale:** Correcting it changes the setup the Task 2 tests require and the acceptance checks that rest on them (the first-tail, parity and reason-guard checks).
- **Default remediation:** Task 2's body must say, in prose, that every case with a pending retry opens the retry gate for that test only through the existing `gate_open` fixture in `tests/issue_watch/test_cycle.py`, which uses monkeypatch so the shipped false value (pinned by `tests/issue_watch/test_auto_retry_gate.py`) is restored after the test. It must say that the pending entry is seeded with the existing helper `_seed_unknown(tmp_state, world, n)`, which writes an `unknown` entry with an Orca-format operation id, a launch prompt, a launch directory and a pending time of `_PENDING_AT`, and which needs a `world` from the `gh_world` fixture factory; `_status_store` may still stamp the last completed cycle, but it creates no entry. It must say that the `now` passed to `status_report` is less than 24 hours after `_PENDING_AT` (the `FIXED_NOW` plus 120 seconds that the existing status tests use qualifies), and that the decision lines in the tail use the seeded issue number. It must say that each such test first asserts that the issue's `retry_state` is `pending`, so a closed gate or an incomplete entry turns the test red instead of letting the counting row pass without exercising `_last_skip_reasons`. A test that loops over the four counting cases resets its counter between cases.
- **Source:** V1.F1, INV-003, INV-014, INV-001, INV-016

### Finding M2: Task 2's acceptance criterion contradicts its own test text

- **Mapped plan item:** Task 2 (acceptance criteria)
- **Spec section:** single audit read (the audit=None and store-error paths)
- **Grade:** BLOCKING (Decision)
- **Class:** unpassable-check
- **Claim:** Task 2's acceptance criterion requires exactly one read_tail call in each of the four counting cases, while the Task 2 body and Task 1's acceptance require 1, 1, 0 and 0, so correct code fails the stated check.
- **Evidence (re-Read by the evidence validator):**
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:65 "shows exactly one `read_tail` call in each of the four cases"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:54 "0 with `audit=None` and 0 when the store raises"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:43 "not at all when `audit` is None or when the store read raises `StoreError`"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:18 "(unchanged, first; StoreError raises here)"
- **Grade rationale:** The wrong text is itself the acceptance criterion, so correcting it changes the check the task is graded on.
- **Default remediation:** The acceptance sentence must say that the counting test shows one call with a pending retry, one call without, no call with `audit=None` and no call when the store read raises, and that it fails if a second read is added.
- **Source:** V2.F1, INV-007

### Finding M3: The final full-suite and lint run is missing and the sync check is red at baseline

- **Mapped plan item:** Task 13 (last task) and Task 12
- **Spec section:** validation after each commit and before the pull request
- **Grade:** BLOCKING (Missing)
- **Class:** missing-requirement
- **Claim:** The spec's pre-PR run of the full uv run pytest and make lint is absent from the plan, and the one final check it names, make verify-sync in Task 12, fails in a fresh worktree before any edit because the gitignored .claude/ mirror is not written until make sync-dev, which the same bullet forbids.
- **Evidence (re-Read by the evidence validator):**
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:176 "before the pull request the full `uv run pytest`, `make lint`, `make verify-sync`"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:24 "Run `uv run pytest tests/issue_watch -v` after each phase"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:224 "`make verify-sync` still passes and no file under `.claude/` is changed"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:234-237
  - Makefile:48 "lint: lint-architecture"
  - Makefile:166-174 "verify-sync:"
  - .gitignore:127 ".claude/*"
  - src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md:22 "Final verification belongs to the executor: no status field, no checkbox, no verification-only task."
- **Grade rationale:** A step the spec names (the full test suite and lint before the pull request) is absent in substance, and the one final check the plan names cannot pass in a fresh worktree.
- **Default remediation:** Add one sentence to the acceptance criteria of Task 13, the last task, and nowhere else as a new task or a fifth phase: before the pull request, run `make sync-dev` (its output under `.claude/` is gitignored and is never staged), then the full `uv run pytest`, `make lint` and `make verify-sync`, and all three pass. Reword the Task 12 bullet so it no longer asks for a passing `make verify-sync` with an unchanged `.claude/`: it should say that no tracked file under `.claude/` changes, and leave the sync check to the Task 13 sentence. The new sentence is plain prose: no numbered or checkbox line, no requirement id outside the `Covers:` lines, no absolute path. The full suite also runs `tests/docs/` checks that pin runbook and design wording edited by Tasks 12 and 13, which is part of why the step is needed.
- **Source:** V2.F3, INV-012, INV-005, INV-016

### Finding M4: Task 9 asks for a test that includes the never-printed token `complete`

- **Mapped plan item:** Task 9 (body)
- **Spec section:** text output of the new status lines
- **Grade:** MEDIUM
- **Class:** unpassable-check
- **Claim:** Task 9 asks for a test that every evidence token appears on both lines, which includes complete, a token the contract never prints, so that test cannot pass beside correct output. The acceptance criteria and spec already pin the untagged output, so no named check or behaviour changes.
- **Evidence (re-Read by the evidence validator):**
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:174 "that every evidence token appears on both lines"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:160 "returning an empty string for `complete`"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:166 "with no tag when the evidence is `complete`"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:178-182
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:138 "`T` is printed only when the evidence is not `complete`"
- **Grade rationale:** A real defect in substance, but the acceptance criteria and the spec already pin the correct untagged output, so no named check or number changes (judge ruling on point C-002).
- **Default remediation:** The sentence should say that the test covers the four printed tokens `error`, `missing`, `partial` and `limited` on both lines, and checks that evidence `complete` prints no tag on either line. Keep this text-line token set separate from the five JSON tokens that Task 12 documents and from the cycle streak's own `short` token; do not merge the sets.
- **Source:** V2.F2, INV-008

### Finding M5: Task 10's exactly-at-the-limit fixture is underspecified

- **Mapped plan item:** Task 10
- **Spec section:** evidence rules of the reader tail
- **Grade:** MEDIUM
- **Class:** other
- **Claim:** Task 10's exactly-STATUS_TAIL_BYTES case gives limited only if the file is valid newline-terminated JSON lines with a string kind; a filler without a final newline is torn and gives partial, which comes before limited in the evidence order. Only the fixture is underspecified.
- **Evidence (re-Read by the evidence validator):**
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:188 "an `audit.jsonl` of exactly `STATUS_TAIL_BYTES` with no `.1` gives `limited`"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:108 "`partial` when `tail.torn` or `ignored_lines > 0`; `limited` when `tail.exhausted`"
  - src/superclaude/cli/issue_watch/audit.py:215-216 "pieces.pop()  # empty after a final newline, else a torn last line"
  - src/superclaude/cli/issue_watch/audit.py:230-232 "not isinstance(value.get("kind"), str)"
  - src/superclaude/cli/issue_watch/audit.py:351-352 "exhausted = True"
- **Grade rationale:** The expected value is right; only the fixture can produce a different result if it is built carelessly.
- **Default remediation:** The case should say that the file is made of complete JSON object lines, each with a string `kind` and each ending in a newline, totalling exactly `STATUS_TAIL_BYTES`, so that `torn` is false, `ignored_lines` is 0 and the evidence is `limited`.
- **Source:** INV-011

### Finding M6: Task 3 breaks one test until Task 4 updates it

- **Mapped plan item:** Tasks 3 and 4
- **Spec section:** reader field `torn`
- **Grade:** NOTE
- **Class:** ordering
- **Claim:** Adding torn in Task 3 makes test_audit_tail_has_exactly_the_designed_fields fail until Task 4 updates it; the per-phase test run and revert unit hide this, so no committed state is red.
- **Evidence (re-Read by the evidence validator):**
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:79 "Append `torn: bool = False` as the last field of the frozen dataclass `AuditTail`"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:93 "so the expected field set includes `torn`"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:24 "Work in four revertible steps"
  - tests/issue_watch/test_audit_reader.py:706-713 "test_audit_tail_has_exactly_the_designed_fields"
- **Grade rationale:** No committed state is red because the plan's revert unit is the phase.
- **Default remediation:** Optional: Task 3 may say that this one test is expected to fail until Task 4 and that Phase 2 is committed as one unit. No change is required.
- **Source:** V1.F2, INV-015

### Finding M7: Task 5's wording for an invalid discovery count is ambiguous

- **Mapped plan item:** Task 5
- **Spec section:** discovery count validation rule
- **Grade:** NOTE
- **Class:** wording
- **Claim:** Task 5's rule for a present invalid discovery_count is ambiguous ('not an int ... of 0 or more'); the spec's rule c4 and Task 6's test values pin the intended rule.
- **Evidence (re-Read by the evidence validator):**
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:110 "a present value that is not an int (a bool is not an int) of 0 or more adds 1 to rejected"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:88 "present, and not (`type(v) is int` and `v >= 0`)"
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:130 "a newer line whose count is `true`, `"85"`, `-1` or a list"
- **Grade rationale:** The spec rule and Task 6's test values already pin the intended behaviour.
- **Default remediation:** Reword to match spec rule c4: a present value counts as invalid unless its type is exactly int and it is 0 or more.
- **Source:** V1.F3

### Finding M8: Task 12 cites line numbers that move while the task edits the same file

- **Mapped plan item:** Task 12
- **Spec section:** runbook edits
- **Grade:** NOTE
- **Class:** wording
- **Claim:** Task 12 cites runbook lines 679, 695 and 862 that move while the same task inserts rows into section 10.4, so the later citations go stale mid-task; the quoted sentences are what an implementer can follow.
- **Evidence (re-Read by the evidence validator):**
  - .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md:216 "beside the bullet at line 862"
  - docs/designs/issue-watcher-setup.md:679 "### 10.4 The status command"
  - docs/designs/issue-watcher-setup.md:695 "The text form prints the same facts, one per line"
  - docs/designs/issue-watcher-setup.md:862 "Only `audit.jsonl` and `audit.jsonl.1` are read, and at most 256 KiB of them."
- **Grade rationale:** The quoted sentences let an implementer find each place without the line numbers.
- **Default remediation:** Task 12 may say to find each place by its heading or quoted sentence rather than by line number.
- **Source:** INV-009

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | No new module, class, dependency or configuration is added. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:11 | unmapped |
| INF-002 | Read-only boundary: the data flow touches no lock, writes no file and calls no `gh` or Orca. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:33 | unmapped |
| INF-003 | Append `torn: bool = False` after `read_error` | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:41 | matched Task 3 (containment, 1.0) |
| INF-004 | Append `torn: bool = False` as the last field | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:42 | matched Task 3 (containment, 1.0) |
| INF-005 | Compute `torn` from the bytes as read | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:43 | matched Task 3 (containment, 1.0) |
| INF-006 | Keep a local `torn = False`; after `seen.add(identity)` (`audit.py:345`) do `torn = torn or sl.torn` | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:44 | matched Task 3 (containment, 0.875) |
| INF-007 | Not changed: `read_tail`, `read_history`, `STATUS_TAIL_BYTES` (`audit.py:143`) | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:46 | unmapped |
| INF-008 | All are module-level (REQ-M-005): none has a parameter named `audit` | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:54 | matched Task 1 (containment, 0.8) |
| INF-009 | One call, never retried (REQ-M-001, 002). | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:58 | matched Task 1 (containment, 0.625) |
| INF-010 | First match wins: `error` if `tail.read_error`; `missing` if `tail.files_read == ()` | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:59 | matched Task 5 (containment, 1.0) |
| INF-011 | One pass over `tail.lines`, oldest first, physical order. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:60 | matched Task 5 (containment, 1.0) |
| INF-012 | Returns `(counts, rejected_decision_lines)`. One pass. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:61 | matched Task 5 (containment, 1.0) |
| INF-013 | Never passes `torn` | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:68 | matched Task 3 (containment, 1.0) |
| INF-015 | Insert `tail = _status_tail(audit)` after `kept = read_prompts(...)` | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:71 | matched Task 1 (containment, 1.0) |
| INF-016 | Signature and parameter name `audit` unchanged | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:71 | matched Task 1 (containment, 1.0) |
| INF-017 | `status_command` (`cli.py:215-234`) does not change | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:75 | unmapped |
| INF-018 | `classify_cycle(line)` is None | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:85 | matched Task 5 (containment, 1.0) |
| INF-019 | `warning = count >= DISCOVERY_WARN` (`cycle.py:47`) or None when `count` is None. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:91 | matched Task 5 (containment, 1.0) |
| INF-020 | Printing uses the constant, never the literal 80. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:91 | matched Task 8 (containment, 0.667) |
| INF-021 | When files were read, `by_reason` is an object (possibly `{}`) even if no sample exists. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:93 | matched Task 5 (containment, 0.857) |
| INF-022 | `dry_run` is not exactly a bool: `rejected += 1`. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:100 | matched Task 5 (containment, 1.0) |
| INF-023 | `predicates.valid_issue_number(line.get("issue"))` is false: `rejected += 1`. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:102 | matched Task 5 (containment, 1.0) |
| INF-024 | (string equality, so `skip/warning` does not match): `counts[reason] += 1`. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:104 | matched Task 5 (containment, 1.0) |
| INF-025 | The skip set is never listed in code or tests: it is whatever the table says at call time (REQ-M-021). | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:106 | unmapped |
| INF-026 | (a torn fragment is not a record and is not counted). | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:112 | matched Task 3 (containment, 1.0) |
| INF-027 | The report has 12 keys. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:116 | matched Task 1 (containment, 0.75) |
| INF-028 | `T` is printed only when the evidence is not `complete` | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:138 | matched Task 8 (containment, 0.75) |
| INF-029 | line 9143: `cycle._roles_warning(log)` becomes `cycle._roles_warning(log.read_tail())` (commit 1). | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:162 | matched Task 1 (containment, 0.75) |
| INF-030 | Must pass unedited: `test_slo_helper.py`, `test_security_invariants.py`, `test_audit.py` | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:167 | matched Task 3 (containment, 0.667) |
| INF-031 | Share the read: `_status_tail`, helpers take the tail, reason guard, test edit at `test_cycle.py:9143`, single-read and parity tests. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:171 | matched Task 1 (containment, 0.765) |
| INF-032 | Reader field and reducers: `torn` in `audit.py`, `_tail_evidence`, `_discovery_sample`, `_skip_counts`, `_tail_facts`, with unit tests. | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:172 | matched Task 5 (containment, 0.75) |
| INF-033 | Commit 4 does not touch those lines until the owner rules | .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/source.md:193 | unmapped |

Postscript: INF-014 was dropped before review (quote not verbatim on the cited line) and is not counted above.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 73` = 0.00

## Recommendations

### Recommendation R-001: Make Task 2's tests reach the code they test and fix its acceptance count

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md
- **Change:** In Task 2, say that every pending-retry case opens the retry gate through the existing `gate_open` fixture, seeds the entry with the existing helper `_seed_unknown` and a `gh_world`, asserts `retry_state` is `pending` first, and change the acceptance sentence to one call with a pending retry, one without, none with `audit=None` and none when the store read raises.
- **Verifier:** Re-read Task 2: the body names the fixture, the helper and the first assertion, and the acceptance sentence says 1, 1, 0, 0; after implementation `uv run pytest tests/issue_watch/test_cycle.py -v` passes.
- **Linked finding(s):** M1, M2
- **Priority:** P0

### Recommendation R-002: Add the final full-suite, lint and sync run as an acceptance sentence of the last task

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md
- **Change:** Add one prose sentence to Task 13's acceptance criteria (not a new task or phase): before the pull request run `make sync-dev` (gitignored output, never staged), then the full `uv run pytest`, `make lint` and `make verify-sync`; and reword the Task 12 bullet to say no tracked file under `.claude/` changes.
- **Verifier:** Re-read Tasks 12 and 13; the plan still passes the workflow quality gate (no numbered or checkbox lines, no requirement id outside `Covers:` lines, 4 phases).
- **Linked finding(s):** M3
- **Priority:** P0

### Recommendation R-003: Narrow Task 9's evidence-token test to the four printed tokens

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md
- **Change:** In Task 9 say the test covers `error`, `missing`, `partial` and `limited` on both lines and checks that `complete` prints no tag on either line.
- **Verifier:** Re-read the Task 9 body; after implementation `uv run pytest tests/issue_watch/test_cli.py -v` passes.
- **Linked finding(s):** M4
- **Priority:** P1

### Recommendation R-004: Specify Task 10's exactly-at-the-limit fixture

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md
- **Change:** In Task 10 say the file is made of complete JSON object lines, each with a string `kind` and ending in a newline, totalling exactly `STATUS_TAIL_BYTES`.
- **Verifier:** Re-read Task 10; after implementation `uv run pytest tests/issue_watch/test_cycle.py -v` shows the `limited` case green.
- **Linked finding(s):** M5
- **Priority:** P1

### Recommendation R-005: Tidy the three wording and ordering notes

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261211-185353/TASK-WF-designSpec-20261211-185353.md
- **Change:** Optionally say in Task 3 that one test is expected red until Task 4 and that Phase 2 commits as one unit; reword Task 5's invalid-count rule to the spec's rule; in Task 12 find places by heading or quoted sentence, not by line number.
- **Verifier:** Re-read Tasks 3, 5 and 12 for the three edits.
- **Linked finding(s):** M6, M7, M8
- **Priority:** P2
