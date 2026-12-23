# Refactoring Plan: Merge into Base (variant-2-original)

## Overview
- Base: variant-2-original (reviewer-2 card, haiku:qa), copy at `adversarial/variant-2-original.md`
- Incorporating strengths from: variant-1-original (reviewer-1 card, sonnet:analyzer), copy at `adversarial/variant-1-original.md`
- Planned changes: 10
- Risk level: Medium overall (findings are re-graded and merged; no new finding and no new citation may be added)
- Merged output path: `/home/coder/workspaces/worktrees/IronClaude/issue-1443/.dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/artifacts/reflect-pre-1/adversarial/merged-review-card.yaml`
- Evidence for every change: `debate-transcript.md` (scoring matrix), `invariant-probe.md`, `base-selection.md`.

## Hard rules for the merge executor
1. Keep the input format: four header lines (`persona:`, `model_class:`, `model:`, `model_observed:`), a short verdict line, a DONE/NEXT table, `## In plain words`, the findings in prose, the supporting sections, then the exact heading line `## Findings block`, one fenced block labelled `findings-v2` with one JSON object per line, and a last line starting `reviewer_model_self_report:`.
2. Every finding in prose carries a "from" note naming its original card id(s), for example `(from reviewer-1:F1)`.
3. Never invent a finding or a citation. The JSON lines below are final; copy them exactly. Prose may mention fix refinements from the debate, attributed to the debate.
4. Each JSON `claim` is at most 300 characters (the lines below were checked).
5. Provenance comments are HTML comments placed after the four header lines, so the header stays first.

## Planned Changes

### Change 1: Header, provenance and verdict (restructure)
- **Source**: base header lines; protocol Section 6 provenance format
- **Target**: top of the merged card (replace)
- **Rationale**: the merged card has two parents; the verdict changes from three blockers to two (debate C-004, C-005: both advocates agreed BLOCKING does not survive).
- **Integration point**: replace the base header with:
  ```
  persona: merged (reviewer-1 analyzer, reviewer-2 qa)
  model_class: merged (sonnet, haiku)
  model: n/a (adversarial merge of two review cards)
  model_observed: n/a
  ```
  then `<!-- Provenance: This document was produced by /sc:adversarial -->`, `<!-- Base: variant-2-original (reviewer-2 card, haiku:qa) -->`, `<!-- Merge date: 2026-12-22 -->`, then the H1 `# Merged reflect-pre review card (plan audit)` and the verdict line `**Verdict: FAIL.** Two blocking findings (F1, F2), two non-blocking MAJOR findings (F3, F4) and three minor notes (F5, F6, F7).`
- **Risk**: Low.

### Change 2: DONE/NEXT table and In plain words (from variant-1-original)
- **Source**: variant-1-original, DONE/NEXT table and `## In plain words`
- **Target**: after the verdict line (insert)
- **Rationale**: debate S-002, both advocates: V1's plain-words opening is the house format; the base lacks it.
- **Integration point**: DONE row: "Merged two independent review cards of the plan after a two-round debate and an invariant probe; every contested claim was checked against the cited lines." NEXT row: "The planner fixes F1 and F2, then the plan is reviewed again." In plain words: Background (the plan for issue 1443 stage 2, reading Git state of a worktree whose Git output is over 8 MiB, with full path of the plan and the spec), What each answer does ("No answer needed. The planner fixes F1 and F2, then the plan is reviewed again."), Risks (the production design of Tasks 1 and 2 is sound for its stated choice; one test-helper instruction breaks test collection; one real-Git safety test cannot pass as written; one test claims to prove batching but would pass on the old code; the 64 MiB bound caps accepted output, not peak memory).
- **Risk**: Low.

### Change 3: F1 blocking, GitFake default (from reviewer-2:F1; base)
- **Source**: variant-2-original F1
- **Target**: `## Blocking findings`, first entry
- **Rationale**: debate C-003 and X-003, 98%; the V1 advocate conceded that its "Adding limit to it is enough" was wrong. Fix refinement from invariant probe INV-004: prefer the module-level import; a None default must be mapped to OUTPUT_LIMIT before the call record is built, because Task 3 asserts the config call record holds the default limit.
- **Integration point**: keep the base prose (conftest.py:78-79, plan 34-42), add "(from reviewer-2:F1)", add the fix refinement attributed to the debate.
- **Risk**: Low.

### Change 4: F2 blocking, Task 4 positive control (from reviewer-1:F1, narrowed)
- **Source**: variant-1-original Findings 1
- **Target**: `## Blocking findings`, second entry (insert)
- **Rationale**: debate C-001, 95%; the V2 advocate conceded it missed this. Narrowed: the clause "the plan also gives no way to add the extra tracked zz-last.dat, because make_wide_repo takes only a count" is withdrawn (debate C-001: the helper signature does not stop extra setup). Fix refinements from INV-001 and INV-002: track `zz-last.dat` before the filter config is set (or delete the marker right before the control), and make it stat-dirty both before the control and again before `sweep_read`, as the existing filter tests do.
- **Integration point**: prose cites plan lines 89-91, `tests/sweep/test_git_config_hole.py:92-96`, `:73-76`, `:176-183`; "(from reviewer-1:F1)".
- **Risk**: Medium (narrowing must not drop the blocking reason).

### Change 5: F3 MAJOR non-blocking, Task 5 batching claim (merge of reviewer-1:F2 and reviewer-2:F4)
- **Source**: variant-1-original Findings 2 (mechanism) and variant-2-original F4 (grade)
- **Target**: `## Non-blocking findings`, first entry (replace base F4)
- **Rationale**: debate C-002 and X-002, 90-95%; both advocates agreed on MAJOR, blocking false: Task 3 asserts batch sizes and joined stdin and Task 4 uses real Git (INV-015 confirms they pin batching). Reviewer 1 graded it blocking; re-graded because no acceptance check fails and no requirement rests only on the false sentence.
- **Integration point**: use V1's mechanism (old code sends all 90,000 paths, the stand-in answers 90,000 triples, no driver, read row) and V2's fix options; "(from reviewer-1:F2, reviewer-2:F4)".
- **Risk**: Low.

### Change 6: F4 MAJOR non-blocking, bounded reading (from reviewer-2:F2, re-graded)
- **Source**: variant-2-original F2
- **Target**: `## Non-blocking findings`, second entry (move from blocking)
- **Rationale**: debate C-004 and X-001; the V2 advocate withdrew BLOCKING in Round 2. The mechanism is real (probes.py:438-448 buffers and checks after exit); not blocking because the plan states the choice (plan line 23) following the buffer-then-check rule the code itself records for `_orca` and `_git`, and the spec asks for "bounded reader or equivalent" and "bounded reading or a reliable alternative". INV-016 adds that parsed status state is also retained. Fix: plan line 32 should say the limit caps accepted output, not peak memory.
- **Integration point**: "(from reviewer-2:F2; re-graded from blocking)".
- **Risk**: Low.

### Change 7: Minor notes F5, F6, F7
- **Source**: variant-1-original Findings 3 (F5); variant-2-original F3 (F6) and F5 (F7)
- **Target**: new `## Minor notes` section after Non-blocking findings (insert)
- **Rationale**: F5: debate C-006, both advocates. F6: debate C-005, V2 withdrew BLOCKING (source.md:27 sits in the "Effort breakdown (worker estimate, not measured)" block; `make verify-sync` covers skills, agents, commands, hooks, templates and output styles, none of which the plan edits). F7: debate C-008, V2 conceded MAJOR overstates it; the gap is in the Tier 1 matrix, no plan item was shown to be missing.
- **Integration point**: each with its "from" note and re-grade reason.
- **Risk**: Low.

### Change 8: Dropped findings section
- **Source**: variant-1-original Findings 4
- **Target**: new `## Dropped findings` section (insert)
- **Rationale**: debate C-007, both advocates DROP: the plan's new helper is not bound to the file's `git()` wrapper and the file already calls `subprocess.run` directly in `plain_status`; nothing rests on it.
- **Integration point**: one line: "reviewer-1:F4 (the file's git() helper has no stdin parameter) dropped: ..."
- **Risk**: Low.

### Change 9: What I checked (from variant-1-original) and the corrected requirement table (base)
- **Source**: variant-1-original `## What I checked, and what held up`; variant-2-original assessment table and acceptance-check audit
- **Target**: sections after Dropped findings
- **Rationale**: debate S-003: keep V2's table shape and V1's line-cited positives. Corrections: remove V1's sentence "Adding limit to it is enough" (replace with "Adding limit to it is the only stand-in change needed, but see F1 for how the default must be written"); INF-001 and INF-007 become "Covered, with the F4 caveat"; INF-008 becomes "Partly covered: the second Task 4 test cannot pass as written (F2)"; INF-010 becomes "Covered for tests, lint and scope; sync verification not scheduled (F6, minor)". Audit Task 1 line points to F1; Task 4 line points to F2 and F5 instead of "positive-control setup remain unverified"; Task 5 line points to F3; keep the Task 3 "well under a second" remark as an audit note.
- **Risk**: Medium (must not alter verified line citations).

### Change 10: Review limits and Findings block
- **Source**: variant-2-original `## Review limits`; final JSON below
- **Target**: end of the card
- **Rationale**: keep the honest limits; add that the debate ran no tests or Git commands, real-Git timing under the 10 s per-call timeout is unmeasured (debate A-002, note only), and that the debate's fault-finder raised new observations that are not added as findings (listed in `adversarial/invariant-probe.md`).
- **Integration point**: then `## Findings block` with this exact fenced block:

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 1 gives GitFake.__call__ the default limit=probes.OUTPUT_LIMIT but keeps the probes import inside the method; the default is evaluated at class definition, so loading conftest raises NameError and Task 1's pytest acceptance commands cannot collect.","refs":["REQ-1443003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":34,"line_end":42},{"role":"plan","path":"tests/sweep/conftest.py","line_start":78,"line_end":79}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 4's second real-Git test needs assert_plant_works to run the clean filter on zz-last.dat, but no step puts that file on disk (the helper makes index-only entries that status reports as deleted), so a plain status runs no filter and the control fails.","refs":["REQ-1443003","REQ-1443004"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":89,"line_end":91,"quote":"so no file exists on disk and status reports them as deleted"},{"role":"plan","path":"tests/sweep/test_git_config_hole.py","line_start":73,"line_end":96,"quote":"assert marker.exists(), \"control failed: the plant did not run on a plain status\""},{"role":"plan","path":"tests/sweep/test_git_config_hole.py","line_start":176,"line_end":183}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 5 says its first case can only pass when production batches, but its stand-in has no size bound and answers any stdin, so the old one-call code also passes. Tasks 3 and 4 pin batching, so the false sentence blocks no check.","refs":["REQ-1443003","REQ-1443004","INF-005","INF-009"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":106,"line_end":109,"quote":"so it can only pass when the production code sends the paths in batches"},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":1389,"line_end":1399},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":71,"line_end":72}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 1 keeps buffering all child output and checks 64 MiB only after exit, so the bound caps accepted replies, not bytes held while reading. The plan states this choice (line 23) and the spec allows an equivalent, so it is a design risk, not a blocker.","refs":["INF-001","INF-007"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md","line_start":18,"line_end":19},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":23,"line_end":32},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":438,"line_end":448}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 acceptance says the old code fails because the check-attr reply is over 8 MiB, but the ls-files reply (about 10 MB) fails first; the outcome worktree not readable is unchanged.","refs":["REQ-1443003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":95,"line_end":95,"quote":"(the reply of `check-attr` is over 8 MiB)"},{"role":"plan","path":"src/superclaude/cli/sweep/probes.py","line_start":1389,"line_end":1389}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task runs sync verification, which a spec effort-estimate line names. The line is an estimate, not an acceptance criterion, and make verify-sync covers none of the five files the plan edits, so adding it is optional.","refs":["INF-010"],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md","line_start":27,"line_end":27},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/TASK-WF-issue1443Stage2T-20261222-174121.md","line_start":108,"line_end":111}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"The Tier 1 coverage matrix has no explicit rows for the spec's compatibility items (binary paths, safe arguments, time limits, history-cleanup protection, consumer compatibility). This is an accounting gap; no item was shown to be missing from the plan.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/source.md","line_start":43,"line_end":51},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1443Stage2T-20261222-174121/artifacts/reflect-pre-1/t1-card.md","line_start":11,"line_end":32}]}
```

  followed by the last line:
  `reviewer_model_self_report: merged card; judge and merge by the sc:adversarial debate-orchestrator (opus class); parents reviewer-1 (self-report claude-gw-tier1b) and reviewer-2 (self-report OpenAI ChatGPT, unverified)`
- **Risk**: Low.

Citation provenance (no new citation): F1 adds `tests/sweep/conftest.py:78-79`, cited in reviewer-2's F1 prose. F2 adds `tests/sweep/test_git_config_hole.py:176-183`, cited in reviewer-1's F1 prose ("lines 73-76, 176-183"). F4 adds `src/superclaude/cli/sweep/probes.py:438-448`, cited in reviewer-2's F2 prose. All others are copied from the input findings blocks; duplicates (plan 106-109 in both F3 parents) were merged.

## Changes NOT Being Made

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| X-002 / C-002 | Reviewer 1 graded the Task 5 batching claim blocking | Both advocates agreed MAJOR non-blocking: Task 3 and Task 4 pin batching (INV-015); no acceptance check fails |
| C-007 | Reviewer 1 F4 (git() helper lacks stdin) as a minor finding | Dropped by both advocates: the new helper is not bound to git() |
| A-002 | Carry real-Git per-call timing as a finding | Both advocates: note only (unmeasured, neither card raised it); goes in Review limits |
| INV-006, INV-011, INV-012, INV-013, INV-017 | Fault-finder's new observations | Neither input card raised them; the merge rule forbids inventing findings; reported to the caller instead |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1-2 | Low | Header or opening malformed | Restore base header and V1 opening text |
| 3-6 | Low/Medium | A finding mis-graded or loses its reason | Re-apply from this plan's JSON lines and the debate matrix |
| 7-8 | Low | Minor notes or dropped list incomplete | Re-add from the parents |
| 9 | Medium | A verified citation altered | Recopy from the parent sections |
| 10 | Low | Findings block not machine-readable | Recopy the fenced block above exactly |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-22T18:40:00Z
