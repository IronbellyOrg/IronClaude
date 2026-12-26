# Merge Log

## Metadata

- Base: `variant-1-original.md` (sonnet:analyzer card). Incorporated: `variant-2-original.md` (haiku:qa card).
- Plan executed: `refactor-plan.md`.
- Output: `.dev/reflect/pre-regenerateSource-20261225033401/adversarial/merged-reflection-card.md`
- Executor: merge-executor agent (served as claude-gw-tier1b).
- Changes applied: 12 of 12.
- Status: success.
- Timestamp: 2026-12-25.

## Changes Applied

| Change | Status | What was written | Provenance tag |
|---|---|---|---|
| 1 Header, verdict, definitions | applied | New title, `verdict: FAIL`, one-paragraph summary, Terms list; confidence line dropped. A few terms beyond the plan's list were explained (the page, grades, git filter, interpreter, remote-tracking reference). | Variant 1 and Variant 2 headers; Change 1 |
| 2 Engine lock (F1) | applied | Variant 1 text, Variant 2 point on the tests at plan lines 107 to 109, Blocking (Safety), all four correction sub-bullets. | Variant 1 F1, Variant 2 F2; Change 2 |
| 3 Git filter (F2) | applied | Variant 1 text, Variant 2 point on the recording test, all three correction sub-bullets. | Variant 1 F2, Variant 2 F1; Change 3 |
| 4 Start check (F3) | applied | Single ground Decision; unverified install example and its plan line 38 citation removed; fault-check point on engine modules added; all five correction sub-bullets. Findings-block category changed from `safety` to `other`. | Variant 1 F3, Variant 2 F3, fault check; Change 4 |
| 5 Update killed part way (F4) | applied | Ground moved to source line 76 and plan lines 45, 62, 126; kill behaviour of the copied helper added; all four correction sub-bullets. | Variant 1 F4, fault check; Change 5 |
| 6 Index check (F5) | applied | Narrower first half, reworded second half, "not run" stated; correction split into four sub-bullets. | Variant 1 F5, Variant 2 F4, fault check; Change 6 |
| 7 Caller test (F6) | applied | Raised to Blocking (Decision) with the corrected gap list; correction split into four sub-bullets; `blocking` set to true. | Variant 2 F5, Variant 1 F10, fault check; Change 7 |
| 8 False page text (F7) | applied | Variant 1 wider finding plus the consumer-unknown tag; Medium. | Variant 1 F6, Variant 2 F6; Change 8 |
| 9 Carried-over findings (F8, F9, F11, F12, F13) | applied | Text kept; F9 says the git behaviour was not run; F11 gains the narrow fetch-setting point. | Variant 1 F7, F8, F11, F12, F13; Change 9 |
| 10 Ledger sentence (F10) | applied | Restored from the orchestrator fact check, Medium, "recorded late" wording, date and boot-time rewrite stated. Variant 2's ledger "found sound" item left out. | Variant 1 F9 and fact check; Change 10 |
| 11 Sections after findings | applied | Checked and found sound, Deviations, Adherence summary, Design inputs table (with a short subject column), Not checked. In Variant 2's local-work item the old id F1 was renumbered to F2. | Both variants and fault check; Change 11 |
| 12 Findings block | applied | One `findings-v2` block with 13 lines, then the `merged_from` line. Line numbers extended per Changes 2 to 7 (plan 107-109, 111, 110, 128, 45, 83, 135). | Both findings blocks; Change 12 |

Editorial handling, not listed in the plan:

- The base card's references to the earlier first-pass card (T1-F1 to T1-F4 and T1-F7) were moved into the HTML source comments, so the card's text uses no id that does not resolve.
- The base card's closing remarks on T1-F8 and T1-F9 are not in the merged card, because the plan's section list has no place for them.

## Post-Merge Validation

The checks ran on the written card with a read-only script (block parse, headings, ids, dash characters).

- **Structural integrity:** passed. One title; the eight level-two sections are in the required order; one `findings-v2` block; all 13 JSON lines parse; ids F1 to F13 in order; longest claim 210 characters; no em or en dashes.
- **Internal references:** passed. The ids used in the card are exactly F1 to F13, and each has a finding. INV ids resolve in the Design inputs table. INF and REQ ids refer to the review's coverage table, not to the card.
- **Contradiction re-scan:** one wording tension, no contradiction. "The local-work cases are concrete" (Checked and found sound) stands beside F9, which names one missing local-work case. A one-line edit after the first write restored the base card's plan line numbers (23-25 and 96) in the first "found sound" item.
- **Findings by grade:** 6 blocking (F1 to F6), 6 medium (F7 to F12), 1 note (F13). The findings block has 6 lines with `blocking: true`, 12 MAJOR and 1 MINOR.
- **Observation for the orchestrator:** INV-011 has two parts. F11 records the narrow fetch setting. The other part (inherited `GIT_DIR`, `GIT_WORK_TREE` or `GIT_INDEX_FILE` values redirecting git) is in no finding or correction, because the plan does not list it. The card's table still names F11 as the answer for INV-011, as the plan directs.

## Summary

- Planned: 12
- Applied: 12
- Failed: 0
- Skipped: 0
