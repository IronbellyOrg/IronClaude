# Evidence-validator result (Wave 5, agent evidence-validator, full re-read of 63 citations)

Result: 60 of 63 citations are verified, 3 are partial, and none are dropped. I read every cited range in full. I found no hallucinated line or quote, and none of the 8 pre-check items are wrong. A pass with zero drops is suspect, so I looked specifically for weak support. That is where the 3 partials and the claim problems in section 2 come from.

Path keys:
- P = `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/TASK-WF-designSpec-20261213-055531.md`
- S = `.dev/tasks/to-do/TASK-WF-designSpec-20261213-055531/source.md`
- REF = `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`
- REM = `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`
- MR = `.dev/brainstorms/20261213-regen-surgical-fix/merged-requirements.md`
- TFP = `tests/agents/test_agent_frontmatter_policy.py`
- TWR = `tests/skills/test_workflow_remediation.py`
- CMD = `src/superclaude/commands/workflow.md`

## (1) Citation table

| finding | citation (path:lines) | verdict | reason |
|---|---|---|---|
| F1 | P:91 | VERIFIED | Quote verbatim: "The revision log line gains `- route: <surgical\|medium>`." It applies to the default route too. |
| F1 | P:94 | VERIFIED | "byte-identical to what it writes today" is verbatim in the default-route acceptance. |
| F1 | S:185 | VERIFIED | "`--route surgical` output byte-equal to today's" is verbatim. |
| F1 | REM:750-757 | VERIFIED | `revision-log.md` is built from six fixed lines plus the optional fix map, with no route line. `source.md` lines 739-744 also have none. |
| F2 | P:189 | VERIFIED | "Depends on: Task 8, Task 9, Task 10, Task 11" is verbatim and does not list Task 14. |
| F2 | P:194 | VERIFIED | "passes after Tasks 3 to 11" is verbatim. The same sentence says the wording tests fail "before Tasks 11, 14 and 15", which backs the finding. |
| F2 | P:219 | VERIFIED | "S2 at line 319, the Medium bullet at line 323" is verbatim, and Task 14 is the only task that writes `pragmatic.md`. |
| F3 | P:210 | VERIFIED | "the existing reviser tests pass unedited" is verbatim. |
| F3 | P:267 | VERIFIED | Task 18 depends on Task 13. P:269 lists `agents/workflow-reviser.md` among the files it copies. |
| F3 | tests/agents/test_workflow_reviser_readonly.py:52-55 | VERIFIED | Line 54 is `plugin.read_bytes() == _AGENT.read_bytes()`. The plugin file exists. |
| F4 | P:105 | VERIFIED | "A Medium row is a line of the report's `findings-v1` block" is verbatim. |
| F4 | P:110 | VERIFIED | "A missing findings block or a missing `prior-findings.md` raises `unreadable`" is verbatim. |
| F4 | S:87 | VERIFIED | "the `medium` printed by `medium-ids` whenever B == 0" is verbatim. |
| F4 | src/superclaude/skills/sc-reflect-protocol/SKILL.md:356 | VERIFIED | Table row says "a findings-v2 block in every card" for the panel engine. It does not show the lines lack anchors; other evidence I read does. |
| F4 | .dev/reflect/pre-designSpecRev1-20261211172120/REPORT.md:186-188 | PARTIAL | The heading at 186 is verbatim and 188 is the `findings-v2` fence. The range stops before the first finding line (189), so it cannot show the lines have no anchor. |
| F4 | src/superclaude/skills/sc-workflow-protocol/SKILL.md:91 | VERIFIED | "so the review stays in Tier 1" is verbatim for `--depth quick`. "No block at all" is not on this line; it rests on absence elsewhere (see F4 re-check). |
| F5 | S:211 | VERIFIED | "Risks that the plan must carry:" is verbatim and lists the four risks the finding names. |
| F5 | P:17-25 | VERIFIED | These lines are the Constraints list and state none of the four risks. A grep for "risk" and "rollback" finds nothing in the plan. |
| F6 | S:213-214 | VERIFIED | OQ-1 and OQ-2 each end "Named in the pull request." |
| F6 | S:217 | PARTIAL | "Follow-up issue, filed from" is verbatim. The line does not say the plan or the executor must file it. |
| F6 | S:218 | VERIFIED | "the coordinator closes or narrows it after this merges" is verbatim. |
| F6 | P:261 | VERIFIED | "has a recorded disposition in the pull request description" is verbatim. It covers wording dispositions only. |
| F7 | TFP:307-313 | VERIFIED | The parametrized `test_agent_body_is_unchanged` asserts "the agent body changed; {_OWNER_YES}". The pins are at 290 (`workflow-reviser`), 282 (`rf-qa`), 281 (`rf-qa-qualitative`) and 277 (`reflect-reviewer`). |
| F7 | TFP:50 | VERIFIED | `_OWNER_YES` is verbatim: "the change needs the issue 769 owner's yes before the pin is refreshed". |
| F7 | P:206 | VERIFIED | "the existing four tests stay unedited" is verbatim; the plan never names TFP. |
| F7 | P:237 | VERIFIED | "No file outside the eleven is touched by this task" is verbatim. |
| F7 | S:207 | VERIFIED | The broad run `uv run pytest tests/skills tests/agents -q` is in the verification order. |
| F8 | P:105 | VERIFIED | "Ids print as `R<k>:<id>` with k the report order" is verbatim, with no map from k to a file. |
| F8 | P:108 | VERIFIED | "yields `medium: 5` with five ids" is verbatim; the ids come from the first review via `prior-findings.md`. |
| F8 | REF:64 | VERIFIED | "the reviser sees only the copy, the review report and this brief" is verbatim, in the singular. |
| F8 | MR:231 | VERIFIED | "the copy path, the review report and the finding ids" is verbatim in the reviser Triggers text. |
| F8 | P:137 | VERIFIED | "Add a new section 2a" is verbatim, and the section is described with no report path. |
| F9 | S:207 | VERIFIED | "Order: tests first (red)" is verbatim. |
| F9 | P:119 | VERIFIED | "Depends on: Task 4, Task 5, Task 6" is verbatim for Task 7. |
| F9 | P:124 | VERIFIED | "The scenario test fails on the code before Tasks 3 to 6" is verbatim, and no task schedules that run. |
| F10 | S:207 | VERIFIED | Eight named test files, the broad run and `make lint` are all listed. |
| F10 | P:272-274 | VERIFIED | Line 272 runs three test files, 273 runs `make verify-sync`, 274 runs a `git diff --stat`. The plan has no `make lint` and no broad run. |
| F11 | S:188 | VERIFIED | The all-ids-rejected sentence is verbatim. |
| F11 | P:121 | VERIFIED | "a malformed key refuses before any write" is verbatim, and the list has no all-rejected case. |
| F12 | REF:83 | VERIFIED | "so the counter is on the new package when `route` reads it" is verbatim. |
| F12 | REF:88 | VERIFIED | "on the regenerate route that call repeats the link flags unchanged" is verbatim. |
| F12 | TWR:1166-1168 | VERIFIED | Line 1166 pins the REF:83 phrase and 1168 pins "repeats the link flags unchanged". Task 12 (P:191) lists neither test. |
| F12 | P:151 | VERIFIED | "only when the final package is the regenerated package itself" is verbatim. |
| F13 | P:75 | VERIFIED | "Refusals exit 1 with the `E-REMEDIATE-*` code on stderr." is verbatim. |
| F13 | P:61 | VERIFIED | "`first_review` together with `fix_cycles > 0` or `medium_pass_used`" is verbatim, in the list of validations that raise `ValueError`. |
| F13 | REM:1417-1424 | VERIFIED | Only `RemediateError` (1419) and `OSError` (1422) are caught, so a `ValueError` escapes. |
| F14 | P:105 | VERIFIED | "Each report's stated Medium count is reconciled with its parsed rows" is verbatim. |
| F14 | src/superclaude/rules/prompts/document_review_loop_prompts.md:46 | VERIFIED | The only count in the re-review format is the held critical-or-major count. A grep of the prompts file and `reflect-reviewer.md` finds no Medium count. |
| F15 | P:105 | VERIFIED | "a placed ancestor without `prior-findings.md` adds to `unreadable`" is verbatim, and the plan does not say whether the stop package is read. |
| F15 | REF:81 | VERIFIED | "`place` is not used" is verbatim, in the regenerate route. |
| F15 | REM:748 | VERIFIED | `place` writes `artifacts/prior-findings.md`. A grep of `src` finds no other writer in the workflow protocol. |
| F16 | REF:51 | VERIFIED | "After the re-review, call `mark` exactly once" is verbatim. |
| F16 | P:157 | VERIFIED | "re-review, mark once) are unchanged" is verbatim. |
| F16 | P:47 | VERIFIED | "or one carrying `reviewed_plan_sha256`, which adds nothing" is verbatim. |
| F17 | CMD:100 | VERIFIED | "repair only blocking findings (surgical route, at most 2 fix cycles)" is verbatim. |
| F17 | CMD:44 | VERIFIED | "which is printed as forced and not stored in any contract field" is verbatim. R2 and R4 do print `forced` false. |
| F17 | P:178 | VERIFIED | "(lines 54 and 102)" is verbatim. |
| F18 | P:67 | VERIFIED | "the route tests of that file (lines 20-185)" is verbatim. |
| F18 | P:81 | VERIFIED | The Task 4 CLI-tests sentence with "(lines 132-185)" is verbatim, and TWR:132-185 are the CLI tests. |
| F18 | REM:125-136 | VERIFIED | `_cmd_route` makes the old seven-positional call, which fails against the new keyword-only `first_review`. |
| F19 | P:143 | VERIFIED | "finds no old flag in the routing text" is verbatim; the `rg` runs on the whole file. |
| F19 | REF:84 | VERIFIED | "Otherwise pass `--regenerated-already` to `route`." is verbatim. Line 88 also still holds `--regenerations <n>`. |
| F20 | P:78 | PARTIAL | The quote is verbatim. The plan says "the same counts", which reads as the finding counts, not as reusing `--fix-cycles 1`. The finding reads it the second way. |

## (2) Findings whose claim goes beyond their evidence

None of these is a drop. Each is a claim that overreaches.

- **F8:** "so the reviser is not given their text" is stronger than the evidence. REF:64 and MR:231 only show singular "the review report". The plan never says the Medium brief is limited to one report, and the Medium brief text in MR 4.2 names no report at all. The part the sources do support is "no map from k to a file, and one-report wording". The card's own "Changes not made" row says only that part is carried.
- **F4:** The core claim holds, but two points need correcting.
  - P:105 itself says "on the panel path, severity MAJOR with `blocking` false". So "reads only a findings-v1 block" is the literal fence name, not the whole parse. The strongest part is that dedupe and `stale` key on `anchor`, and panel lines carry `citations` instead.
  - "M >= 10 never regenerates" is true only for a first review with B == 0. With B > 0, S:87 takes `--medium` from the card count, so R8 still works.
- **F6:** The pull-request-notes half is supported by S:213-214 and P:261. The OQ-5 half is an inference, because S:217 does not say the plan files the issue. Blocking grade for the whole finding rests mostly on the first half.
- **F20:** Rests on reading "the same counts" as including `--fix-cycles 1`. It is a Note, so the grade is fine, but the claim is an interpretation.
- **Uncited assertions:**
  - F6's "`/sc:implement` opens no pull request": my grep of `sc-implement-protocol/SKILL.md` finds no PR-opening step, which fits but does not prove it.
  - F10's "the executor's extras and the launch gate run tests and lint": no source and I did not check it.

## High-stakes re-checks from primary files

- **F7 holds.**
  - TFP:290, 282, 281 and 277 pin the body hash of `workflow-reviser`, `rf-qa`, `rf-qa-qualitative` and `reflect-reviewer`.
  - The hash covers only the text after the frontmatter (TFP:294-295).
  - Task 13's edits at lines 15, 19, 30 and 35 of `workflow-reviser.md` are body lines (frontmatter ends at line 8).
  - Task 15's S2 lines are `rf-qa.md:109`, `rf-qa-qualitative.md:109` and `reflect-reviewer.md:120`, also body.
  - So four `test_agent_body_is_unchanged` cases go red.
  - The gate is the issue 769 owner's yes (TFP:4 and 50).
  - The plan and `source.md` never name TFP or issue 769. A grep of both finds only a SHA hash line in `source.md`. OQ-4 (S:216) covers "wording pins", not agent body pins.
- **F4 holds, with the two corrections above.**
  - `--depth quick` stays in Tier 1 (workflow `SKILL.md:91`).
  - In `sc-reflect-protocol`, the findings-block text appears only for shadow and panel Tier 2 cards (`SKILL.md:340-345`, `356`). `reviewer-spec.md:39` says a legacy run's briefs do not carry it. No reflect text mentions `findings-v1`.
  - The panel instruction lists `citations` and no `anchor`.
  - `findings.py:35-37` accepts a finding with citations and no anchor. This is the "findings.py 35-36" pre-check item, but the merged card does not cite it.
  - `SKILL.md:851` verifies the `finding_counts.medium` fallback the fix suggests.
  - Task 6 takes a first-review report with no `findings-v1` block as `unreadable` (P:110). At B == 0 that makes `medium >= 1`, so a clean plan routes `medium`.
- **F1 holds.**
  - Task 5 (P:91) adds the route line for every `place` call. P:94 and S:185 require unchanged bytes for the default route.
  - `place` today writes no route line in `revision-log.md` (REM:750-757) or in the `source.md` revision block (REM:739-744).
  - MR:184 has the same two sentences side by side, so the contradiction comes from the requirements and is not the plan's wording.

## (3) Counts

| Measure | Count |
|---|---|
| Citations total | 63 |
| Verified | 60 |
| Dropped | 0 |
| Partial | 3 (F4 `REPORT.md:186-188`, F6 `S:217`, F20 `P:78`) |

Per finding: F1 4, F2 3, F3 3, F4 6, F5 2, F6 4, F7 5, F8 5, F9 3, F10 2, F11 2, F12 4, F13 3, F14 2, F15 3, F16 3, F17 3, F18 3, F19 2, F20 1.

The verdict-line counts agree with the block: 8 blocking (F1-F8), 9 Medium (F9-F17), 3 Notes (F18-F20). F10's prose also cites `refs/quality-gates.md:22`, which I verified ("no verification-only task").

## (4) Out of scope

I did not check the inferred requirement rows, meaning the `refs` REQ-id lists and the "What holds" INV items. I also did not check the line numbers of the "What was checked" and "What holds" sections that no finding relies on, such as Task 4's subparser ranges.

## Status

| DONE | NEXT |
|---|---|
| All 63 citations re-read at their lines; F7, F4 and F1 re-checked from the primary files | Orchestrator decides the status; I suggest partial because of the 3 partials |

My recommendation: ship the report with F8's "not given their text" reworded to "one-report wording, no k-to-path map", F4's "M >= 10" limited to B == 0, and F6's OQ-5 half marked as an inference. Those edits cost little and remove the only overreaching claims.

Not checked: Task 11 and Task 14 line numbers beyond those cited, and whether the launch gate runs `make lint`.
