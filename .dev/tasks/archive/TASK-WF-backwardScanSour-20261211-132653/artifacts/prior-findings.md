# Reflect report (UC-1, pre-execution): regenerated backward chunked transcript scan plan

```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.80
citations_total: 27
citations_revalidated: 27
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

Plan: `.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-125852/TASK-WF-backwardScanSour-20261211-125852.md` (cited as plan:N). Spec: `.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-125852/source.md` (source:N). Code paths are under `src/superclaude/cli/sweep/`. This plan replaced `.dev/tasks/archive/TASK-WF-backwardScanSour-20261211-122106/`, whose review (`.dev/reflect/pre-backwardScanSour-20261211122450/REPORT.md`) failed with 2 blocking findings.

**Verdict: FAIL.** Two blocking findings are open (N1, N2). Six findings are Medium and four are Notes: `finding_counts: {blocking: 2, label_high: 2, medium: 6, note: 4}`. Both blockers of the first review (the two Task 2 fixtures) are resolved.

How it was reached: the parse-density guard forced Tier 2 again (0 ids parsed, 8 inferred). Two fresh reviewers (haiku class, opus class; the executor class sonnet left out) audited the new plan, the cards were calibrated at 0.75 and 0.85 by a sonnet-class calibrator, and the cards were merged through an adversarial debate (13 of 13 points agreed, counting ties; the advocates saw each other's Round 1 text, so it is not fully independent; the invariant probe found 0 HIGH). The merged card is `.dev/reflect/pre-backwardScanSour-20261211130057/adversarial/merged-card.yaml`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|--------|----------------|----------|--------------|
| INF-001 | "**Free regression fixtures first (no model call).**" | source:19 | none by rule (0.55); Tasks 2 to 5 by judgment |
| INF-002 | "**Backward chunked read in `_transcript`" | source:21 | containment, Task 3 (0.74) |
| INF-003 | "**Bounded, and a bound is a named outcome, never a silent one.**" | source:23 | containment, Task 4 (0.87) |
| INF-004 | "**Cost measured before and after (read-only, no model call).**" | source:25 | containment, Task 1 (0.69) |
| INF-005 | "**Optional per-file cache: decide, do not build by default.**" | source:27 | none by rule; a constraint by design |
| INF-006 | "**Docs and pins.**" | source:29 | containment, Task 3 (0.80) |
| INF-007 | "**No paid run.**" | source:31 | containment, Task 7 (0.71) |
| INF-008 | "**Delivery.**" | source:33 | none by rule; a constraint by design |

`coverage_pct` = null (parsed total 0). `coverage_pct_union` = 0.625 (5 of 8 by the deterministic rule); by judgment all eight map to a task or a constraint.

## Blocking findings

### Finding N1: Task 3's parse-count check cannot be met by a correct implementation

- **Location:** plan:63, plan:20; probes.py:918-921
- **Evidence:** plan:63 "at most the number of lines in the file plus the number of chunks"; plan:20 "`_tail_from_bytes` and its `ask_coverage_unknown` formula stay as they are"; probes.py:921 "record = _json_or_none(line)".
- **Consequence:** the loop parses each new chunk once for the stop test and `_tail_from_bytes` then parses the joined bytes again, so a file read to byte 0 costs about twice its lines against a limit of lines plus chunks. The limit has to change (at most 2 x lines read + chunks) or the check must count only the loop's parses; a loop that uses `json.loads` directly would pass vacuously.
- **Classification:** Blocking (Decision). Found by both reviewers independently.

### Finding N2: a cap hit with no readable record gives no cap row and a complete scan

- **Location:** plan:72-76; probes.py:933-949; report.py:907-916; source:23
- **Evidence:** plan:72 "adds, for such a tail"; probes.py:949 "ask_coverage_unknown=readable and not complete and not saw_reply"; source:23 "Byte cap reached with no person's reply".
- **Consequence:** a file whose last record is larger than the cap leaves no complete record after the partial-line drop, so `readable` is False, `ask_coverage_unknown` is False, Task 4 adds no cap row, and the scan can report complete. The relay then closes a pending ask that was never checked (asks/store.py:135-145). The fix needs no new field: also add the cap row in `_read_transcripts` when `reason` is None, the tail is not readable and not complete, for a file above `TRANSCRIPT_TAIL`, with one test.
- **Classification:** Blocking (Missing). Found by reviewer 1; both advocates confirmed it. The same blind spot exists today under the 4 MiB window, but the plan newly promises a named cap outcome it cannot deliver for this shape.

## Medium findings (warnings; never repaired by the review loop)

- **N5:** a budget stop mid-read carries a doubled "unscanned: " prefix (probes.py:283, 2296, 2304).
- **N6:** Task 2's filler size ("about 100 filler records of 1 KB times several") is not tied to the patched cap (plan:44).
- **INV-001:** a file that changes on every read costs up to 3 x cap in re-reads, not one (probes.py:705-712, 987-992).
- **INV-002:** the loop's line split differs from `_tail_from_bytes` (`splitlines()`), so a reply holding U+2028 or U+0085 can make the stop test and the final parse disagree and give a false "scan cap" row (probes.py:918).
- **INV-003:** the stop test over "records read so far" re-evaluates earlier chunks after every chunk, about 528 chunk-equivalents at the cap (asks.py:329-335).
- **INV-010:** the time-budget skip goes in file-name order, so live sessions can be skipped (probes.py:2273).

## Notes

N7 (the coverage matrix under-reports what the plan traces), INV-004 (the one-chunk edge fixture never reaches the loop with the example limits), INV-005 (the clip branch is not reached when the cap is a multiple of the chunk), INV-006 (the moved test_asks tests size data from an imported constant that a patch does not change).

## Grounding Gaps

None. `grounding-gaps.yaml` is empty.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: 0 / 27 = 0.00
- The evidence validator re-read all 27 distinct file:line citations and dropped none (a zero-drop pass is recorded as `zero-drop-flag: true` in the audit log). It found the header count was 14 (it matched the quoted evidence of the two blocking findings plus the 8 table quotes) and corrected it to the 27 cites in the body.

## Recommendations

### Recommendation R-001: Fix Task 3's parse-count check

- **File:** `.dev/tasks/to-do/TASK-WF-backwardScanSour-20261211-125852/TASK-WF-backwardScanSour-20261211-125852.md` (Task 3 acceptance criteria)
- **Change:** replace the limit by at most 2 x the lines read plus the chunks, and say the counter must count the loop's calls and the final parse with the same helper.
- **Verifier:** re-read Task 3; the limit equals what the described design produces.
- **Linked deviation(s):** N1
- **Priority:** P0

### Recommendation R-002: Cover the unreadable cap hit in Task 4

- **File:** same plan file, Task 4 (and Task 3's wording "an unknown tail can only mean the cap was hit", `source.md` R3)
- **Change:** add the second trigger (reason None, tail not readable and not complete, file above `TRANSCRIPT_TAIL`) and one test: a file ending in one record larger than the patched cap gives a cap row and `complete` False.
- **Verifier:** re-read Task 4; the acceptance criteria name that test.
- **Linked deviation(s):** N2
- **Priority:** P0

### Recommendation R-003: Hand the Medium findings to the owner

- **File:** n/a (follow-up list)
- **Change:** take N5, N6, INV-001, INV-002, INV-003 and INV-010 as follow-up candidates.
- **Verifier:** the owner's answer, recorded in chat.
- **Linked deviation(s):** N5, N6, INV-001, INV-002, INV-003, INV-010
- **Priority:** P1
