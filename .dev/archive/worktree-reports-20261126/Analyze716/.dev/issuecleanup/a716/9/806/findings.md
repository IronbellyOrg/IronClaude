# Findings: issue #806 (C25) Template tests: one test per template and a test that every writing step names a template

Read on 2026-11-24 against master `f2894fc44` (origin/master equals HEAD). Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` (call it `<W>`). Revised after review cycle 1 (see qa.md).

## Relevancy

The need is real. The coordinator skill's own templates do not exist yet, but a coordinator-side template and its test already exist on master, and the owner-side backlog review puts C25 in the first build step.
- No coordinator skill or command exists on master: `ls src/superclaude/skills | grep -i coord` and `ls src/superclaude/commands | grep -i coord` print nothing. `<W>/spec/SPEC.md:62` says "NOT BUILT anywhere | Coordinator command and skill"; the skill is stage S14 (`SPEC.md:498`), `report-entry` and `escalate` are S15c (`SPEC.md:499`).
- Existing coordinator-side template on master (missed in the first draft): `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, built by `src/superclaude/cli/issue_pipeline/brief.py` and tested by `tests/issue_pipeline/test_brief.py` (its header says "the worker brief is built from fixed templates, one row per Status"; it reads `TEMPLATE` at line 14). So one coordinator template with a render test already exists; C25 extends that practice to the skill's other templates.
- The #716 backlog review comment of 2026-11-24 (step 2) says: "Start with the retained coordinator skill skeleton and its file/template tests (C1-C2, C4, C6 and C25), reusing the existing brief, approval and completion helpers." So C25 is in the first step, not behind C9 and C10. The older #716 body (Phase 2 cluster) says otherwise; the later review is the current word. The same review parks C14 and the report-entry line of C8 (owner note 2026-11-22), so the report-entry template is not one of the templates to test now.
- The test pattern exists for another skill: `tests/skills/test_issue_protocol.py:146-158` (`test_every_named_path_exists_and_every_file_is_named`, a two-way inventory of refs, templates and scripts), the templates row check near line 290 (`test_st5_launch_prompt_template_is_in_the_files_table_and_exists`), and the `ISSUE_TEMPLATES` marker table (lines 97-108). `tests/cli/test_issue_body_templates.py` pins exact headings of the two issue-body files. So C25 is "copy a known pattern", not new design.
- The second half (a test that every step that writes or sends names a template) has no master precedent. `grep -rli 'file table\|file_table' tests` finds only swarm tests.
- The sources the item cites (S03-F24, S04-F20: `debates/QG2/VERDICT.md:17` and `:34`) are about the offline names-check scan of every template, fixture and end-to-end body (naming rule, OD-3, scope B). They do not ask for per-template render tests; the item's wording goes beyond its sources. The naming rule itself is deferred (`SPEC.md:463`, "D19 naming rule (DEFER)"; QG2 says run measurement U54 first).
- The count "four template files" has no sentence in the plan (UNVERIFIED: `grep -i 'four template'` in SPEC, DECISIONS, FOLLOW-UPS finds nothing). Candidates: handoff (#790, C9), check-in (#791, C10), escalation (S15c), report entry (parked).

## Value

- Gives: a failing test when a template is deleted, left with unfilled `<...>` placeholders, or when a sending step stops naming a template. Cheap insurance for text that reaches workers and people.
- Depends on it: nothing downstream; it is a guard, not a feature.
- Without it: templates can drift or vanish unnoticed. C9 and C10 each already require their own template tests, so the unique value is the cross-cutting scan "every writing step names a template" and the missing-template failure case.

## Contradictions

- None with a decision. It agrees with QG2 (names scan stays) and the pattern of `tests/skills/test_issue_protocol.py`.
- Scope tension, not a conflict: "rejects unfilled placeholders" should reuse the plan's existing rule that a `<...>`-only section counts as empty (FR-05, `SPEC.md:195`) rather than a second rule. UNVERIFIED which placeholder syntax the coordinator templates will use.
- Ordering tension: the #716 body puts C25 in the Phase 2 cluster, the 2026-11-24 backlog review puts it in the first step with C1. The review is later and should win; the issue text should be updated.
- WORKER-CONTRACT.md: no conflict.

## Conflicts with other open issues

(checked with `gh issue list --repo IronbellyOrg/IronClaude --state open --limit 300`, 140 open)
- #782 (C1): overlap. C1's S04-F12 is "a test fails when a file in `sc-coordinator-protocol/` is missing from the skill's file table or a listed file does not exist", and its done-when has a wave-table test that finds a template (or "none") per wave. C25's "file table test checks every template is used by a step" is the same test plus one assertion. Blocked by #782 for the skill layout (the test needs the skill to exist).
- #790 (C9) and #791 (C10): overlap. Each already requires a template test (C9 golden and section-order tests; C10 template-fill test). C25's per-template modules duplicate them; C25 adds only the cross-cutting scan. They add the template files C25 tests, so C25 finishes after them even if it starts with C1.
- #795 (C14) and the report-entry line of C8 (#789): parked, so their templates are not tested now.
- Others: no conflict.

## Recommended priority

P2: it is in the first build step per the 2026-11-24 backlog review beside C1, C2, C4 and C6, and it guards the files the later items add. Not P1, because it adds no behaviour on its own.

## Recommended complexity and size

simple, S: one parametrized test module plus one scan test, copying `tests/skills/test_issue_protocol.py` and `tests/issue_pipeline/test_brief.py`. The calendar cost is waiting for C1 and the template items.

## Suggested action

merge into #782 (C1). Reason: C1 already owns the skill's file-table test and sits in the same first step; add "every template file is named by a wave or step, and every writing step names a template" to its done-when, and let C9 and C10 keep their own per-template tests. If the owner prefers separate tracking, the fallback is keep open with changes: mark it blocked by #782, say it starts with C1, and replace "one test module per template" with one parametrized test.
