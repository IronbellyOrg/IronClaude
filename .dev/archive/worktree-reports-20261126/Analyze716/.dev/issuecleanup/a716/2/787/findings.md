# Findings: issue #787 (C6) Each step names the Orca verbs it may call, checked against the refusal list

Checked against master `f2894fc44` (worktree HEAD, 2026-11-24). Read-only. Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`.

## Relevancy

The need depends on two things that do not exist on master yet, so it cannot be built or tested today.

- The skill it would scan does not exist: no `sc-coordinator-protocol` and no `/sc:coordinator` in `src/`, `plugins/` or `tests/` (search of the checkout, excluding `.dev/`). SPEC.md:62 lists the coordinator command and skill as "NOT BUILT anywhere".
- The refusal list it must be checked against does not exist either: `refuse(argv)` is part of the planned `superclaude coordinator` verb group, FR-26 (SPEC.md:228, "closed `refuse(argv)` list with a failing test per pattern"), built in stage S13 (SPEC.md:497, `tests/coordinator/test_refuse_argv.py`). The only hits for `refuse(argv` in the repo are unrelated test-local helpers in `tests/worktree_cleanup/test_verbs.py:428` and `test_removal.py:449`. SPEC.md:62 also lists `refuse(argv)` as NOT BUILT.
- What exists today that is nearby: three separate lists of Orca verbs, each for another purpose: `src/superclaude/hooks/scripts/launch-level-guard.sh:495-506` (verbs a level-limited launched session may run), `src/superclaude/cli/observe/adapter.py:34-50` (`FORBIDDEN_PREFIXES` for the observer) and `src/superclaude/cli/sweep/probes.py:50,304` (fixed read-only call templates for the sweep). None is a per-step list for the coordinator skill.
- The plan already holds a close check: S14 lists a "skill-text scan" (SPEC.md:498). C6's own research line says it is "the closest existing check". C6 would define what that scan extracts (verbs per step) and what it compares against.
- No PR delivers it (umbrella review of 2026-11-24 found none).

## Value

- Gives: a coordinator step cannot quietly grow a new Orca verb, for example after Orca changes its guide (see C4, #785), because a test fails when a step names a verb that is unlisted or that `refuse(argv)` blocks. It also gives reviewers one short list per step.
- Depends on it: the `refuse(argv)` tests are told to cover the same surface; the item's watch-out says the list "is also the surface the `refuse(argv)` tests must cover". Nothing else hard depends on it.
- Without it: verb drift is caught only by `refuse(argv)` at run time (when built) and by review. The plan's design uses about 30 verb forms (techref `OBSERVER-SWEEP-DASHBOARD-TECHNICAL-REFERENCE.md:971-980` as cited in the item), so manual review alone is weak.
- It is a regression guard, not a capability: it adds no user-visible behaviour.

## Contradictions

- Dependency order: the umbrella (#716) lists C6 in Phase 1, but its check needs `refuse(argv)` (S13) and the skill (S14), both unbuilt (SPEC.md:497-498). The review's own rule 6 ("No item starts before its stage has landed") makes C6 not startable in Phase 1 as described. Cite: SPEC.md:497, 498, 62.
- Wording: the item's own watch-out says the plan has stages S0-S17, not waves 0-9, so "each step" has to be defined by the stage/ref structure C1 (#782) creates. Until C1 fixes the layout the "per step" extraction has no unit.
- Third list: FR-26 wants one closed `refuse(argv)` list; adding a per-step "may call" list means the skill text names verbs that are then checked against FR-26's list. SPEC.md:459 (D8 "closed may-do list, `refuse(argv)`", ADOPT+CHANGE) shows the plan wanted one closed list with a failing test per pattern. C6's per-step lists must be subsets of it, not an independent set. That is consistent if written that way; it would contradict D8 if the per-step lists became a second authority. State it in the item.
- FR-26 also says "no lease, no interrupt"; C6's tests must not allow an interrupt or lease verb in any step (FR-40, SPEC.md:242). No clash found.
- None otherwise found after reading SPEC.md:62, 228, 242, 459, 497-499 and DECISIONS.md D8/N6 lines (DECISIONS.md:847).

## Conflicts with other open issues

- #782 (C1, skill layout and file-table test): blocked by. It defines the steps and the table the extraction reads.
- #787's neighbours that parse skill text: #783 (C2, STOP codes two-way test) and #806 (C25, template tests). Overlap: three tests that parse the same skill files; they should share one parser. Not a duplicate.
- #786 (C5, Run lifecycle): related (the item lists C5). `run-use` and `run-create` are in C6's list for the coordinator step only, and are forbidden for the observer and sweep (`observe/adapter.py:43-44`).
- #785 (C4, load Orca's skill): related. C6 is the guard against the loaded guide widening verbs.
- #788 (C7), #793 (C12), #800 (C19): each adds verbs to steps that C6 must list. They block "final" lists but not the mechanism.
- No open issue builds `refuse(argv)` or the S13 substrate: not found in `gh issue list --state open`. The S13 stage is tracked only in the local plan: UNVERIFIED whether the owner has an issue for it elsewhere.
- #716: parent.

## Recommended priority

P3. It is a guard that only has meaning after C1 and `refuse(argv)` (S13) exist, and it adds no capability.

## Recommended complexity and size

medium, M. The test must parse a skill's steps, extract verb forms with flags (about 30 forms) and compare them against a closed list that does not exist yet.

## Suggested action

keep open with changes: (1) say it is blocked by C1 (#782) and by the unbuilt `refuse(argv)` (FR-26, S13); (2) state that the per-step lists are subsets of the one closed list and that the test is the "skill-text scan" of S14 (SPEC.md:498), not a second scan; (3) replace "wave" with the stage/ref unit C1 defines; (4) make it share one skill-text parser with C2 (#783) and C25 (#806).
