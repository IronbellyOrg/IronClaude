# Refactoring Plan (merge of the three reviewer cards)

## Overview
- Base: variant-3-original.md (refactorer)
- Incorporated: variant-1 (span-risk, WC-16 cap sentence), variant-2 (tagging of unverified predictions)
- Changes: 4 planned, 3 rejected
- Risk: Low (additive, review text only)
- Output: merged-verdict.md in this folder; its findings list is the final list for REPORT.md

## Planned Changes
- Change #1 (grade): Keep F1 as the single Blocking finding; add the debate result (all three advocates confirm the defect; Blocking grade per the review's Decision/Safety rule). Source: V3 F1, C-002.
- Change #2 (grade): Keep F2 ("chat go") as Medium; add the contract lines :300, :367, :417 and the V1 and V2 advocate concessions. Source: V3 F2, C-007.
- Change #3 (grade): Merge V1 F1 (order-test span), V3 F6 and V2's caveat into one Note: name the question clause as the slice and match whole words. Source: V1 F1, V3 F6, C-005.
- Change #4 (add): Add V1 F5's check as a Note: WC-21 must not repeat the WC-16 cap sentence (test_worker_contract.py:1835-1846), and V2/V3's A-002 qualification: the three other test files are not read by any reviewer; Task 5's run is the check. Source: V1 F5, A-002.

## Changes NOT Being Made
- V1 F2 (peer placement as Medium): rejected; V1 conceded Note, V2 sees no defect (C-003, X-003).
- V1 F3 and V3 F5 (hold clause): kept as a Note only (C-004, X-002).
- V3 F3 (WC-16 pointer) as Medium: downgraded to a Note by V3 itself (C-008); recommend naming WC-16 in WC-21's opening sentence.

## Risk Summary
Review text only; no repository file changes.

## Review Status
Auto-approved.
