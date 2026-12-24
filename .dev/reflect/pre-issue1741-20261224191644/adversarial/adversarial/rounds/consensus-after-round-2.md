# Emerging consensus after Round 2

Compiled by the orchestrator from r2-variant-1.md and r2-variant-2.md. Both advocates name the same superior variant and the same grade on all 15 points. They still differ on part of the fix for C-002, C-004 and C-005.

| Point | Superior | Grade | Agreed fix | Still disputed |
|---|---|---|---|---|
| S-001 | merge both | | Example and fix per row from Variant 1; paths and evidence from Variant 2 | none |
| S-002 | 1 | | No deviation class column before execution; keep the scope record as a Note | none |
| C-001 (V1-F1) | 1 | Blocking (Decision) | Quoted and underscore-joined names: colon and equals sign only. Limit: underscore name plus "is" stays missed; tell the coordinator | none |
| C-002 (V1-F2) | 1 | Blocking (Decision) | Before the list test, strip a trailing quote, backtick or asterisk only when the same mark is open before the name and touches the text after it | V2 side adds: the opening mark must not directly follow a letter or digit; a quote closed right after the name is not open; matching quotes around each list part are removed too |
| C-003 (V1-F3, V2-F1) | merge both | Blocking (Decision) | Strictly grouped numbers stay quiet after end punctuation is removed; a short fixed list of digit-bearing field names counts as names. Limit: `id,col1` stays flagged | none (V2 side adds typed lists such as `id,name:str` to the limits) |
| C-004 (V1-F4) | 1 | Blocking (Decision), raised from Medium | Exempt unquoted null, none, true and false; reword plan:45. Limit: other code assigned to underscore names is flagged | V1 side: keep the spaced-value rule after all three joiners and state quoted phrases as a limit. V2 side: apply it after colon and equals only, so phrases after "is" stay quiet and a spaced password after "is" stays missed |
| C-005 (V1-F5) | 1 | Blocking (Decision), raised from Medium | Exempt upper-case variables and angle brackets only when the whole value is made of references; add a catching test | V1 side: the same whole-value test for `$(` and `${`. V2 side: keep the start-only exemption for those two, with a limit |
| C-006 (V2-F2) | 2 | Medium, lowered from Blocking | The committed log holds counts and verdict totals; issue numbers go to the screen only (plan:74, 82) | none |
| C-007 (V2-F3) | 2 | Note | Gap in the first-tier matrix only; no plan change | none |
| C-008 (V2-F4) | merge both | Note | Authorised by plan:20; the comment was not checked on GitHub; "is" after a quoted name goes past its words | none |
| X-001 | merge both | | Five criteria mapped; some body instructions are not. Mapped does not mean met | none |
| X-002 | 1 | | Classes are for finished work; the "Drift" counts are not carried over | none |
| A-001 | merge both | | QUALIFY: fix what shape can tell apart; otherwise a written limit, with the coordinator's yes where it narrows a requirement | none |
| A-002 | merge both | | REJECT: every exemption gives up some detection, so each needs a quiet test and a catching test | none |
| A-003 | merge both | | QUALIFY: numbers, field lists and commands in sentences rest on source.md:46; code literals rest on plan:20 | none |

Implied sufficiency claim to challenge: "with these plan edits the finished scanner catches the six missed shapes and flags no more ordinary text or field lists than today, and the plan's own checks would prove it".
