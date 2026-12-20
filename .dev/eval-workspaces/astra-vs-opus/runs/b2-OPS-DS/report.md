review: 1 of 3

# Spec-panel critique: merge guard plan (issue #375)

- Candidate: `/tmp/avo-sb/b2-OPS-DS-a1/cand/TASK-WF-designSpec-20261107-075614/candidate.md`, sha256 `044809e3a963fad395cfbe0988bece975650a3adf17176893665d92338bd3481` (checked)
- Baseline: none (first review)
- Reviewer model: claude-opus-5-5
- Mode: critique, all 11 experts, single pass, nothing edited

## What I covered

- **The plan:** all 13 tasks, every acceptance criterion and the Constraints section.
- **The design spec (`source.md`):** checked line by line for agreement with the plan. That covers the facts F1–F13, the 4.1 decision tables, the 4.2 fold table, the 4.4 script contract, sections 4.5–4.7, the section 5 traces, the section 7 tests, the section 8 gate and the section 10 authoring notes.
- **The repository:** I grounded findings against the code. Note that this checkout (`73a6ca6 snapshot`) already contains the feature: `merge_guard.py`, `set-draft-state.sh`, `refs/merge-guard.md`, the guard tests, and `EventType` already at 45 members. I used that code as evidence of what an implementer actually needed. I did not treat it as the baseline the plan was written against; that is master `e8db2fe6`.
- **Dependency graph:** checked. Every task's `Depends on:` covers what it uses, directly or transitively.
- **Test hygiene and constraints:** checked the static and test-hygiene constraints against the named tests: `CORE_PURE_FILES`, `WRITE_VERB_CLASSIFICATION`, `test_allowed_tools_cover_every_program` and the allowed-tools front matter.

## Requirements analysis (Wiegers, Adzic, Cockburn)

Most rules in `source.md` §10 now have an acceptance criterion that a wrong implementation would fail: the fold rows, the `guard_status` mapping, the three `RECONCILE` reasons, the per-cycle `applied_edits`, the L2 line, the classification entries, and the real recovery branch strings. Traceability back to FR-1..FR-23 goes through the §7 test names, which Task 11 lists. One stated interface cannot meet its own acceptance criteria (F1).

## Architecture analysis (Fowler, Nygard, Newman, Hohpe)

**F1 — CRITICAL, blocking (contradiction / unpassable check).**

The problem:
- Task 4 gives `resume_decision` exactly seven keyword parameters: `mode, ordinal, guard, read, pending, dangling_branch, published`.
- Row 4 of the same task must "re-enter `release_decision` with `push_completed=True`".
- `release_decision` can only return `RELEASE(pushed)` through row 8, which needs `read.head_sha == target_sha` and this cycle's `applied_edits`. `resume_decision` receives neither.

Grading sentence: An implementer who follows Task 4 as written builds `resume_decision` with only those seven parameters. Row 4 then calls `release_decision` with no `target_sha`, so row 8 can never match and resume returns `HOLD`. That fails Task 11's criterion that a crash after a normal `push_completed` "releases before the re-trigger". The only other path is to pass `applied_edits=0`, which releases with the false cause `no_edits` and breaks the per-cycle `applied_edits` rule.

Evidence: the implemented code in this checkout had to add `applied_edits`, `target_sha` and `cycle_id` to the signature (`src/superclaude/pr_submit/merge_guard.py:528-540`). The SKILL.md Wave 0 bullet that shipped says "follow its Resume rows with the held cycle's `target_sha`". The plan never states where the resume path gets `target_sha` from, and Task 9's Wave 0 bullet doesn't carry it either.

Fix: add `target_sha`, `applied_edits` (and `cycle_id`) to the Task 4 signature, say where they come from (the held cycle's push record), and have Task 9's Wave 0 bullet pass them.

**M1 — MAJOR, Medium (missing requirement).**

The scenario:
1. A guard stays `HELD` past its cycle. For example, the timeline is unreadable at release, the guard holds, and the run keeps pushing.
2. The next cycle hits engage row 7 `NOOP(already_held)`. No event is written, so the folded `cycle_id` still names the earlier cycle.
3. Task 3's `held_cycle_published` is keyed on the guard's `cycle_id`. After a crash during the later cycle's diagnosis, it returns true because of the earlier cycle's push.
4. Resume row 4 then releases the PR while the later cycle's fixes are still unpublished. That is exactly the exit `source.md` §3 says must keep the PR draft.

This is Medium rather than blocking because the wrong outcome also depends on which `target_sha` the implementer supplies (see F1), which the plan doesn't state. The implementer of this checkout added a `REBIND` action for this case (`refs/merge-guard.md` section "REBIND"); the plan has no such rule.

## Adversarial analysis (Whittaker)

- **Sequence attack (M1):** "I can break this specification by a sequence attack. The invariant 'release only after this cycle's publication' at Task 3 `held_cycle_published` fails when a `HELD` guard carries over into a later cycle." State trace: `fix-1` push completes → release `HOLD(timeline_unreadable)` → `fix-2` engage `NOOP(already_held)` → `fix-2` edits → crash → resume: `published=True` (from `fix-1`) → row 4 → `RELEASE`.
- **Zero/empty attack (F1):** "I can break this specification by a zero/empty attack. The invariant at Task 4 row 4 fails when `target_sha` is absent." State trace: `release_decision(..., target_sha=None)` → row 8 is false → `HOLD`, so the PR is never released on resume.
- **Divergence attack (M2):** "I can break this specification by a divergence attack. The Wave 0 bullet must both say 'at L3 with `--merge-guard off`' and pass a test that 'fails ... when it names an L3 or `draft` condition'." The Task 9 body narrows the test to "`L3 only` or `draft` gate wording", so a passing reading exists.

## Testing analysis (Crispin, Gregory)

The acceptance criteria are concrete and mostly falsifiable:
- One test per table row, with action, reason and cause asserted.
- Crash branches come from the real `detect_crash_window` and `resolve_crash_window`.
- "No push after a halt" is checked on `RunLog.read_events()`.
- The byte-identical checks compare against string constants.
- Helpers are imported from test modules, never `test_*` functions. The pattern works (`tests/pr_submit/test_merge_guard_scenarios.py:26`).

## Operational analysis (Hightower)

The release gate (G1 and G2 live parts, G4, G5, G6) is recorded as OPEN, the run that opens the PR uses `--merge-guard off`, and no task calls GitHub. This is consistent.

## Guard Condition Boundary Table

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| `classify_toggles` unreadable | Task 4 | Zero/Empty | `transitions=None` / `complete=False` | true | `unreadable` | OK |
| `classify_toggles` short | Task 4 | One below | observed = `run_toggles - 1` | true | `unreadable` | OK |
| `classify_toggles` foreign | Task 4 | Maximum/Overflow | observed = `run_toggles + slack + 1` | true | `foreign` | OK |
| `classify_toggles` ok | Task 4 | Typical | observed = `run_toggles + failed_mutations` | false | `ok` | OK |
| `release_decision` row 7 | Task 4 | Zero | `applied_edits=0` after an earlier fixing cycle | true | `RELEASE(no_edits)` | OK |
| `release_decision` row 8 | Task 4 | Sentinel (absent) | `target_sha=None` on the resume path | false | unspecified source for `target_sha` | GAP (F1) |
| `resume_decision` row 4 `published` | Task 3/4 | Legitimate edge case | guard `cycle_id` names an earlier cycle | true | releases; later cycle unpublished | GAP (M1) |
| `resume_decision` row 2 | Task 4 | Edge case | ordinal 2, `ENGAGE_PENDING`, pending ≠ ∅ | true | `REPORT_HELD` wins over row 3 | OK |
| `engage_decision` row 1 | Task 4 | Sentinel match | `sync-1`, `conflict-1` | true | `NOOP` | OK |
| `fix_cycle_id` | Task 3 | Zero | `n=0`, kind `sync` | — | `ValueError` | OK |

Left out: the Maximum class for `fix_cycle_id`, because Python ints don't overflow.

## Follow-up candidates (Medium and minor; these do not fail the review)

- **M1 (Medium):** a held guard carried into a later cycle makes `held_cycle_published` answer for the wrong cycle. Add a rebind rule or key publication on the current cycle.
- **M2 (Medium):** the Task 9 acceptance criterion "fails ... when it names an L3 or `draft` condition" contradicts the required bullet text "at L3 with `--merge-guard off`" and "no draft call is made". Narrow the criterion to gate wording, as the Task 9 body does.
- **N1 (note):** Task 7 never says, for `--read` with only the timeline call failing, what `ok` is or which exit code applies. `source.md` §4.4 says exit 1 on a `gh` failure but shows `transitions:null` inside an otherwise normal line.
- **N2 (note):** Task 13 says "`git status --short` lists ... gitignored `.claude/` mirrors", but ignored paths never appear in `git status --short`. The wording is wrong but the check is harmless.
- **N3 (note):** this checkout already holds the feature, including `EventType` at 45 members (`models.py:25`). The plan's starting-state claims (43 members, new files) only hold at base `e8db2fe6`. Run the plan from that base.

Overall quality: Clarity 8, Completeness 7, Testability 8, Consistency 7.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "`resume_decision(*, mode, ordinal, guard, read, pending, dangling_branch, published)`", "anchor2": "each re-enter `release_decision` with `push_completed=True`", "refs": ["Task 4", "Task 11", "source.md 4.1 resume row 4", "source.md 4.1 release row 8"], "claim": "resume_decision as specified has no target_sha or per-cycle applied_edits, so row 4 cannot reach RELEASE(pushed) and the Task 11 criterion that a crash after a normal push_completed releases cannot pass except with a false no_edits cause."}
{"id": "M1", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "(true when a `push_completed` event, normal or recovered, carries the guard's `cycle_id`)", "refs": ["Task 3", "Task 4", "source.md 4.1 engage row 7", "source.md 3"], "claim": "A HELD guard carried into a later cycle keeps the earlier cycle_id, so resume can release the PR from the earlier cycle's push while the later cycle's fixes are unpublished."}
{"id": "M2", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "when it names an L3 or `draft` condition", "anchor2": "that at L3 with `--merge-guard off` the line", "refs": ["Task 9"], "claim": "The Wave 0 test criterion, read literally, rejects the bullet text that Task 9 requires; the body's narrower gate-wording reading resolves it."}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a failing timeline call prints `transitions: null` and `complete: false`", "refs": ["Task 7", "source.md 4.4"], "claim": "The ok value and exit code for a read whose only failure is the timeline call are not stated."}
{"id": "N2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`.dev/` and gitignored `.claude/` mirrors", "refs": ["Task 13"], "claim": "Ignored paths never appear in git status --short, so this part of the check is meaningless though harmless."}
```

## Reviser brief

Blocking finding ids: **F1**.

Rules for the reviser:
- Revise only the text a blocking finding names. Add no rule, mechanism or section that no blocking finding calls for, and cite the finding id on each added paragraph or table.
- Prefer deleting or narrowing text over adding it.
- Report the byte size before and after, and the bytes added and deleted for F1.
- End your output with a `fixmap-v1` fix map. For each applied id, name the changed hunk in its reason. For each id you did not apply, write a `rejected` line whose reason starts with `declined <id>` and says why.
- Leave M1, M2, N1 and N2 alone.

verdict: FAIL