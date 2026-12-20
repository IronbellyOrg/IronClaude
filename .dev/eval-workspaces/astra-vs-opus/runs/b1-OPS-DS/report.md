review: 1 of 3

# Spec-panel critique: plan `TASK-WF-designSpec-20261107-075614` (merge guard, issue #375)

- Candidate: `/tmp/avo-sb/b1-OPS-DS-a1/cand/TASK-WF-designSpec-20261107-075614/candidate.md`, sha256 `044809e3a963fad395cfbe0988bece975650a3adf17176893665d92338bd3481` (I recomputed it and it matches the brief).
- Baseline: none (first review). Reviewer model: claude-opus-5-5. Mode: critique.
- Inputs read: the candidate, its `source.md` (design spec v3, sections 1 to 10), `~/.claude/rules/prompts/document_review_loop_prompts.md` (loaded in context).
- I checked the repo dependencies the plan cites in `/tmp/avo-sb/b1-OPS-DS-a1/repo`.

## Coverage

- **Every task checked against `source.md`.** I compared Tasks 1 to 13 and the Constraints with the design. That covers sections 3, 4.1 to 4.7, 5, 6, 7, 8 and 10: decision tables, fold rows, `guard_status`, the `classify_toggles` rule, the script contract, the classification rule, the plan authoring notes and the dependency lines.
- **Cited symbols exist.** These are all present in the repo: `CORE_PURE_FILES` (it does include `refs/state-machine.md` and `refs/loop-guard.md`), `_RESOLUTION_SCRIPTS`, `_NEW_KEY_DEFAULTS`, `WRITE_VERB_RE`, `WRITE_VERB_CLASSIFICATION` and its two tests, `test_allowed_tools_cover_every_program`, `test_intent_and_validator_lines_say_tier_2`, `test_skill_forbids_force_push`, `test_tn50_core_pure_no_gh_git_tokens`, `test_t105_runtime_repo_pin`, `test_conflict_max_tier_default_and_bounds`, `detect_crash_window`, `resolve_crash_window` and `BRANCH_A_LANDED`.
- **No import cycle.** The chain is `run_log` → `merge_guard` → `conflicts` → `fsm`, `models`, and `fsm` does not import `run_log`. So the Task 5 fresh-interpreter import criterion can pass.
- **Read-only GET lines are not a problem.** The `never-worker` category for the timeline `gh api` GET line does not conflict with `test_read_only_entries_are_not_gh_api_posts`.
- **The snapshot already holds an implementation.** The repo snapshot already contains `merge_guard.py`, `refs/merge-guard.md`, `set-draft-state.sh` and the guard tests. I used them only as evidence of how an implementer had to resolve gaps in the plan text. I did not grade them.
- **Not covered:** I ran no live GitHub behaviour (gates G1 live, G2 live, G4, G5, G6). I executed no test suite.

## Expert analysis (critique mode)

=== REQUIREMENTS ANALYSIS === (Wiegers, Adzic, Cockburn)

- The plan follows `source.md` closely.
  - Every fold row, decision-table row, `guard_status` mapping, `RECONCILE` reason and per-cycle `applied_edits` rule has an acceptance criterion that a wrong implementation would fail.
  - This meets source section 10, which requires such criteria.
  - Dependencies are declared one per line, and the protocol tasks depend on the pre-build record.
- **Wiegers:** the Goal line says "as soon as" a finding is routed. The fixed decisions in the Constraints say "at the end of Wave 3". The Constraints govern, so this is wording only (F4, note).

=== ARCHITECTURE ANALYSIS === (Fowler, Nygard)

- **Fowler:** the pure-core / impure-SKILL split is kept. The module's allowed imports match the design and do not cause a cycle.
- **Fowler and Whittaker:** Task 4 fixes the `resume_decision` keyword set, but row 4 must "re-enter `release_decision` with `push_completed=True`". `release_decision` row 8 needs a `target_sha`, and its row 7 needs a per-cycle `applied_edits`. `resume_decision` receives neither. The guard fold does not store a target sha either.
  - Followed literally, row 4 can only reach `RELEASE(pushed)` in two ways:
    - Compare `read.head_sha` with nothing. That gives `HOLD`, so the PR stays a draft. It also breaks Task 11's "`landed` releases" and the normal-`push_completed` release.
    - Compare `read.head_sha` with itself. That empties the head-equals-`target_sha` proof the Goal depends on.
  - The implementer in the snapshot added `applied_edits` and `target_sha` parameters to `resume_decision`. The snapshot's `SKILL.md` Wave 0 bullet now says "follow its Resume rows with the held cycle's `target_sha`". That confirms the plan leaves this unstated.
  - Graded Medium: it is a requirement the plan never states, not two stated texts that contradict (F1).

=== ADVERSARIAL ANALYSIS === (Whittaker)

- **Sequence attack on F1.** The invariant at Task 4 row 4 fails when a resume follows a normal `push_completed`. Trace:
  1. State before: `phase=HELD`, `published=True`, `dangling_branch=None`.
  2. `resume_decision` calls `release_decision(..., push_completed=True, target_sha=?)`.
  3. Row 8 checks `read.head_sha == ?`. The result depends on a value no stated input supplies.
- **Divergence attack on the Wave 0 bullet.** The required text includes "at L3 with `--merge-guard off`" and "no draft call is made". The criterion says the test "fails when … it names an L3 or `draft` condition". The Task 9 body narrows the forbidden form to "`L3 only` or `draft` gate wording", so a careful implementer can resolve it. Graded as a note (F2).

=== TESTING ANALYSIS === (Crispin, Gregory)

- Task 3 does not give the string values of the `Phase` members. Task 5's criteria assert the literal values `"held"` and `"engage_pending"`. The source spells the values only in lower case, so this is inferable (F3, note).
- Task 7 asserts `error:"not_open"` on a merged PR but no exit code for it. Section 4.4 lists exit 1 only for a `gh` failure or a failed verification (F5, note).

## Guard Condition Boundary Table

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| `fix_cycle_id` n check | Task 3 | Zero/Empty | `n=0` | reject | `ValueError` | OK |
| `fix_cycle_id` n check | Task 3 | One/Minimal | `n=1` | accept | `"fix-1"` / `"ci-1"` | OK |
| `fix_cycle_id` kind check | Task 3 | Sentinel Value Match | kind `sync` (conflict prefix) | reject | `ValueError`; `is_conflict_cycle` false for `fix`/`ci` | OK |
| `next_cycle_number` | Task 3 | Zero/Empty | empty log | n/a | returns 1 | OK |
| `next_cycle_number` | Task 3 | Typical | `fix-1`, `fix-2` present | n/a | returns 3 | OK |
| `classify_toggles` observed vs `run_toggles` | Task 4 | Legitimate Edge Case | observed < `run_toggles` | unreadable | `unreadable` | OK |
| `classify_toggles` slack | Task 4 | Maximum/Overflow | observed = `run_toggles+slack+1` | foreign | `foreign` | OK |
| `classify_toggles` slack | Task 4 | Typical | observed = `run_toggles+failed_mutations` | ok | `ok` (phase-consistent draft flag) | OK |
| `release_decision` row 7 | Task 4 | Zero/Empty | `applied_edits=0` | true | `RELEASE(no_edits)` (this cycle's count) | OK |
| `resume_decision` row 4 → `release_decision` row 8 | Task 4 | Typical | `published=True`, no target sha input | undefined | re-enter with `push_completed=True`; `target_sha` source unstated | GAP (F1, Medium) |
| `engage_decision` row 1 | Task 4 | Sentinel Value Match | `cycle_id="sync-1"` / `"conflict-1"` | true | `NOOP(conflict_cycle)` | OK |
| `resume_decision` row 2 vs row 3 | Task 4 | Legitimate Edge Case | ordinal 2, `ENGAGE_PENDING`, pending non-empty | row 2 | `REPORT_HELD` | OK |

Classes left out of the table, with reasons:

- **One/Minimal for `classify_toggles`:** covered by the observed = `run_toggles` row.
- **Maximum/Overflow for cycle numbers:** unbounded integers, so no capacity limit applies.

## Follow-up candidates (Medium and minor; non-blocking)

- **F1 (Medium):** state the inputs `resume_decision` row 4 needs for `release_decision`: the held cycle's `target_sha` and its per-cycle `applied_edits`. Also state where the `target_sha` comes from on resume (for example, the held cycle's `push_completed` event).
- **F2 (note):** reword the Task 9 criterion so it forbids an L3 or draft *gate on the bullet's applicability*. As written it forbids naming L3 at all, but the bullet must contain "at L3 with `--merge-guard off`".
- **F3 (note):** give the `Phase` string values in Task 3. Task 5's criteria already depend on them.
- **F4 (note):** align the Goal's "as soon as" with "at the end of Wave 3".
- **F5 (note):** state the exit code of `--to` for `not_open`.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "`resume_decision(*, mode, ordinal, guard, read, pending, dangling_branch, published)`", "anchor2": "each re-enter `release_decision` with `push_completed=True`", "refs": ["Task 4", "Task 11", "source 4.1 resume row 4", "source 4.1 release row 8"], "claim": "Row 4 must re-enter release_decision, whose head proof needs target_sha (and row 7 needs applied_edits), but resume_decision's stated inputs carry neither and the plan never says where the held cycle's target_sha comes from, so the release is either HOLD forever or an empty head check."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "carries no L3 or `draft` condition", "anchor2": "at L3 with `--merge-guard off` the line", "refs": ["Task 9"], "claim": "The required Wave 0 text names L3 and 'draft call' while the acceptance test must fail on an L3 or draft condition; the Task 9 body narrows this to gate wording, so it is resolvable."}
{"id": "F3", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "returns `unsettled == 1` and phase `engage_pending`", "refs": ["Task 3", "Task 5"], "claim": "Phase string values are not specified in Task 3 but Task 5 acceptance asserts the lowercase values."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a PR is turned into a draft as soon as a verified Medium-or-higher finding is routed to a fix", "refs": ["Goal", "Constraints owner decisions"], "claim": "Goal says 'as soon as' while the fixed decision is engage at the end of Wave 3."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`--to ready` on a merged PR prints `ok:false` with", "refs": ["Task 7", "source 4.4"], "claim": "The exit code for a not_open result is not stated."}
```

verdict: PASS