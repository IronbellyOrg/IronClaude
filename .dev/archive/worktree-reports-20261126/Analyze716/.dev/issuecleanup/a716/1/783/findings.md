# Findings for issue 783 (C2): Named STOP codes table with a two-way test

Checked on master f2894fc44 (branch ironbelly/Analyze716, clean), 2026-11-24. Method: `/sc:analyze src/superclaude/skills --focus architecture --depth quick` (report: `.dev/issuecleanup/a716/1/analyze/analyze-report.md`), plus reads of issues 783, 716, the open-issue list and the plan files under `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`.

## Relevancy

Real, but only once the coordinator skill exists, and half of the test cannot run yet.

- Not built: no coordinator skill, no `superclaude coordinator` verbs, no `E-NO-GRANT` (0 hits in `src/`, `tests/` and `WORKER-CONTRACT.md`); the plan lists these as NOT BUILT (`spec/SPEC.md:62`, verbs FR-26 at `:228`, stage S13 at `:497`).
- The pattern exists and is tested: `sc-closeout-protocol` keeps its codes in an Error handling table (`src/superclaude/skills/sc-closeout-protocol/SKILL.md:73-83`) and `tests/skills/test_closeout_protocol.py:3213` (`test_every_stop_code_and_why_token_is_in_the_error_table_and_the_reverse`) checks both directions, including `refs/settle.md`. The claim skill has an Error handling table too (`src/superclaude/skills/sc-issue-protocol/SKILL.md:152`) and `tests/skills/test_issue_protocol.py:446` checks that every warning code has a remedy line. The issue's own citation of "13 prose STOP codes" and line 1708 comes from the technical reference; the tests above are what I read on master.
- The "verbs" half of the done-when ("every `E-...` token in the skill files and the verbs") has no verbs to scan on master (FR-26 is NOT BUILT). The skill half can be built as soon as C1's skeleton exists.
- The row asks for three columns (code, when it fires, what the model does next). The closeout table has two (scenario, behavior), so the "what the model does next" column is a small addition, not a copy.

## Value

- What it gives: one place where every stop of the coordinator is named, so a run that stops can be reported by code (the return contract of #784 prints the stop code) and a new stop cannot be added without a test noticing.
- What depends on it: C3 (#784) prints the stop code; C6 (#787) and C20 (#801) add refusal and limit rows; C12 and C13 add escalation rows. Without a table each of them would invent its own wording.
- Without it: stops stay as prose inside WORKER-CONTRACT.md rules; nothing breaks, but a later rename of a stop is not caught.

## Contradictions

- None with a decision. Checked `DECISIONS.md`, `spec/SPEC.md` (FR-26, SEC-07 at `:296`), the D15 VERDICT.md and `WORKER-CONTRACT.md`: no text bars a skill-level STOP table.
- Wording conflict with current practice: the issue says names "must not clash with the codes of `sc-issue-protocol`". On master the claim and closeout skills already share codes with the same meaning (`E-NO-ORIGIN`, `E-FOREIGN-REPO`, `E-GH-AUTH` appear in both `SKILL.md` files, for example `sc-closeout-protocol/SKILL.md:61,78-80`). The workable rule is "same code means the same thing in every skill"; a rule that forbids reuse would force renames of codes the coordinator, which runs the claim, has to repeat.
- `E-NO-GRANT` is named in the issue as an existing neighbour; it does not exist on master (see above), so the "do not clash" check has nothing to check against yet.

## Conflicts with other open issues

Checked `gh issue list --state open` (140 open).
- #782 (C1): blocked by. The table lives in the skeleton C1 creates.
- #784 (C3): related. C3 prints the stop code; both should agree on the code list and the "stopped" status word.
- #787 (C6, refusal list), #801 (C20, limits and escalation rules), #793 (C12), #794 (C13): each adds rows; they depend on the table existing, so they are blocked by this one for their code names.
- #806 (C25): overlap in method only (a test over skill files); share helper functions.
- #716: parent. No duplicate found.

## Recommended priority

P2. A small, well-understood guard that later items lean on, but it has no value before the skeleton exists, and nothing is broken without it.

## Recommended complexity and size

simple, S. Copy of an existing test and table; the only new part is the third column and agreeing on the code list.

## Suggested action

keep open with changes: (1) limit the test to the skill's own files (`SKILL.md` and `refs/`) as `tests/skills/test_closeout_protocol.py:3213` does, and add the verbs only when S13 verbs exist; (2) replace the "must not clash" line with "a code shared with another skill means the same thing"; (3) drop the `E-NO-GRANT` mention until it exists; (4) do it with or right after C1.
