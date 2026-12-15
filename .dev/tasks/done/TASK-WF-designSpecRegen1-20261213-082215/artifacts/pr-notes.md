# Pull-request notes for issue 1319

The pull-request step copies these notes. The executor files no issue and posts nothing.

## Disposition of every old copy of the "never triggers a fix pass" wording

- `src/superclaude/output-styles/pragmatic.md` S2 (line 319) and the Medium bullet (line 323): changed in task 16 (the `/sc:workflow` plan review repairs Medium findings in one separate Medium pass after no blocking finding is open).
- The eleven verbatim copies of S2 (`agents/rf-qa.md`, `agents/rf-qa-qualitative.md`, `agents/reflect-reviewer.md`, `templates/documents/agent_template_qa.md`, `templates/documents/skill_template.md`, `templates/workflow/01_mdtm_template_generic_task.md`, `templates/workflow/02_mdtm_template_complex_task.md`, `rules/prompts/automated_qa_workflow_qa_prompt.md`, `rules/prompts/doc_code_analyst_qa_prompt.md`, `rules/prompts/documentation_expert_qa_prompt.md`, `rules/prompts/recruiting_expert_qa_prompt.md`): changed in task 17, so `test_review_severity_rule.py` passes unedited. The body-hash pins of the three agents among them, and of `workflow-reviser`, were refreshed in task 20.
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `SKILL.md`, `refs/return-contract.md`, `src/superclaude/commands/workflow.md` and `docs/user-guide/commands.md`: changed in tasks 11 to 14 (the lines that said Medium findings are counted and never repaired, or that a plan regenerates once per run).
- `src/superclaude/core/WORKER-CONTRACT.md` rule O8: changed in task 18.
- `docs/designs/surgical-remediation.md` and `docs/developer-guide/review-severity-rule.md`: a dated note and one paragraph added in task 19; the old table rows and the v6.0.0 snapshot stay as the record. The design record's routing table (line 45) still says Medium findings never start a fix pass, on purpose: it is a proposal dated 2026-11-17, and the note under the table points to the live rule.
- Left alone, with the reason:
  - `src/superclaude/rules/prompts/document_review_loop_prompts.md` line 54 ("Leave minor and Medium findings alone"): it serves `/sc:spec-panel` and the workflow blocking pass; the Medium pass and the final review use local briefs in `refs/remediation.md` section 3 and section 4, and the file is on the do-not-change list of the plan.
  - `src/superclaude/output-styles/pragmatic-helper.md`: carries neither sentence, so there is nothing to change.
  - `tests/skills/fixtures/review_severity_sweep_edits.yaml`: no row's `new` text holds S2 or the Medium bullet.
  - `tests/skills/test_implement_severity_static.py` (its pins on "never starts a fix pass"): unedited; S2 still contains those words, followed by the named exception.
  - `CHANGELOG.md` line 463 (the 5.0.0 release note), the docstring at `tests/skills/test_review_severity_rule.py` line 5 and the header comment at `tests/skills/fixtures/review_severity_sweep_edits.yaml` line 6: history or comment text that no check reads as a rule; changing them would falsify the record.

## Open points and how this change settles them

- OQ-1: a first review with zero blockers and six or more HIGH labels gets no new trigger. Row R7 gives `none`, because today's HIGH trigger needs a blocker and the owner added only the Medium count of ten for zero blockers.
- OQ-2: the Medium pass runs once per package history in this design (the placed package carries `medium_pass: used`). The alternative is once per run.
- OQ-3: `--revise` of an already repaired package never regenerates, starts a new loop at 0 fix cycles when the package is finished (its contract carries `reviewed_plan_sha256`), and gets no second Medium pass.
- OQ-6: the block-less report rule of `medium-ids` (a report with no findings block counts its Medium findings from `finding_counts.medium` of the `return-contract.yaml` next to it; a positive count gives unreadable ids and the pass is skipped with an `unresolved` line), the several-reports rule (ids print as `R<k>:<id>`; the Medium brief names every report that holds a listed id), and the refresh of four agent body-hash pins (issue 769 rule). The owner's words of 2026-12-14, as quoted in the instruction that resumed this session, cover the pin refresh: "1319 - yes , once validated, and always validate, surgical remediation is always approved there's no need to ever ask me unless the remediation has serious downstream consequences".

## Follow-up issue draft (filed by the coordinator, not by the executor)

- Title: A placed repair package that was never re-reviewed passes the plan gate
- Body (from `~/.claude/ISSUE-BACKLOG.md`):
  - TL;DR: `remediate.py gate` prints `ok` for a placed repair package that has neither a `review_verdict` nor a `reviewed_plan_sha256`, so an interrupted final review (or re-review) leaves an unreviewed package that can be pushed. Someone needs to decide the rule and change `gate`. (VERIFIED, see "What was tried".)
  - Priority: Medium: a planned fix with a workaround (read the `unreviewed` list `gate` prints). (INFERRED from the gate code and case A22.)
  - What was tried: VERIFIED by reading `remediate.py` (`gate` classes a package with neither key as `unreviewed` and still prints `ok`) and `tests/skills/test_plan_gate.py` case A22, which pins that pass. Issue 1319 did not change `gate` because its acceptance criteria keep the blocker process unchanged.
  - Relevant files: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` (gate), `tests/skills/test_plan_gate.py` (A22), `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` section 4, the bullet "An incomplete final review" (the `partial` stop). Re-check: `grep -n "unreviewed" src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` and `grep -n "A22" tests/skills/test_plan_gate.py`.
  - Done when: a placed package without a review verdict or digest makes `gate` refuse, and case A22 is rewritten to say so. Proof: `uv run pytest tests/skills/test_plan_gate.py -q` passes with the new A22.
  - Pick-up note: do not push a plan to fix this before the owner's go; this changes a gate that other primitives read.

## For the coordinator

- Issue 905 (opt-in Medium repair) overlaps with this change; the coordinator closes or narrows it after the merge. It is not plan work.
