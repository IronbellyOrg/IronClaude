review: 2 of 3 (owner revision R2-1 and R2-2; reviewed plan TASK-WF-designSpecR1-20261129-033303)

Reviewer: reflect-reviewer, opus class, read-only, changed lines plus prior blockers. Kept as returned.

**Evidence block** (candidate line numbers)
- L6: slug changed to `...033303`.
- L19: the P1 to P3 replan now takes "the owner revision of 29 Nov 2026 ... as additional input".
- L24: the FR-71 key list now reads "`cwd`, `gitBranch` and `type` values".
- L26: the allowance now has "its one `reason` is the one just named".
- L30: new Constraint records R2-1, R2-2 and A-4 to A-6: "./source.md does not contain this revision".
- L123: "overhead components" is fixed at three buckets, the overlap limit is stated, and `event_span_hours` is added with the identity on it.
- L130-131: the tests now check "`event_span_hours` equals active hours plus the four bucket fields".
- L178: the findings caveat now includes the overlap limit.
- L185: the identity is checked "from `dataset.jsonl`"; a null `event_span_hours` "is not checked".
- L193: the draft stores A-5 with "`illustration: null`" and A-4 with "illustration of 7200 seconds".
- L205: A-4 to A-6 are "named in the owner revision bullet"; the citation of source "section 13" is gone.

**Prior findings**

| id | status | reason |
|---|---|---|
| Q-1 | resolved | L205 points to L30. The only "section 13" left is in merged-requirements.md, where it exists (O-1 to O-21 at its L623-649). |
| Q-2 | resolved | L123 stores `event_span_hours` in each record, and L185 checks it from `dataset.jsonl`. |
| Q-3 | resolved | The overlap limit is stated at L123 and L178. |
| Q-4 | resolved | L24 now lists `type`, matching L110. |

**Answers**
- (a) Both requirements are delivered. R2-1: L149, L184, L205 (A-6). R2-2: L25, L123, L129-131, L149, L185, L205. The new acceptance lines L130-131 use files their own task creates, and L185 uses the snapshot of the earlier Task 11.
- (b) The definitions agree. Three overhead components plus other idle time: L123, L149, L193, L199. Four bucket fields: L129-131, L185. B = 7200 seconds as A-4: L36, L41, L193. A-5 with null illustration: L26, L36, L41, L193. A-1 to A-6: L205, L208. No spec section 13 is cited.
- (c) The identity holds by construction: each gap g equals min(g,T) + max(g-T,0), so over the same stream (L121, L123) the sum is last minus first event. The overlap limit is correct; it also understates interruptions, which the plan does not say (not graded).
- (d) Yes. Non-public per-record data stays local (L23, L60, L163, L171), and L24 includes `type`.
- (e) All earlier repairs are intact: L66; L44 and L100-101; L26 and L41; L110 and L113; L212; L50, L121, L128 and L163; L23; L85 and L163; L163 and L171.
- (f) P0 only: L19, L20, L212. Task 9 only reads under `src/`.

**New findings**
- **S-1, Medium, L130 and L185.** An implementer who follows the text as written builds an exact equality check on hour values that are rounded field by field. That is wrong because correct data can fail it: with Decimal precision 28, 300/3600 + 700/3600 does not equal 1000/3600 in the last digit, so the findings would report false identity failures. It is Medium because it assumes hours rather than seconds are compared. Fix: check the identity in whole seconds, or state a tolerance.
- **S-2, Note, L205.** It says "the three added decisions of section 10", but source section 10 (source L227) adds two. The text also no longer says which decision is A-1, A-2 or A-3.
- **S-3, Note, L30 against L123.** The owner's words are "from session timestamps only", but L123 also uses `sessionId` and `type`. The plan should say that metadata without message content counts as timestamps only. Also, the record list in L30 leaves out Tasks 1 and 11.

**Verdict: PASS**
counts: blocking=0 label_high=0 medium=1 note=2

Not checked: the older Medium findings that this revision did not change, and the clipping of intervals at the start and end of the window.

## Findings block
```findings-v1
{"id":"S-1","severity":"MEDIUM","blocking":false,"category":"Medium","anchor":"L130,L185","claim":"Exact identity on separately rounded Decimal hours can fail on correct data; check in seconds or state a tolerance"}
{"id":"S-2","severity":"LOW","blocking":false,"category":"Note","anchor":"L205","claim":"Section 10 adds two decisions, not three; A-1 to A-3 order unstated"}
{"id":"S-3","severity":"LOW","blocking":false,"category":"Note","anchor":"L30,L123","claim":"'timestamps only' versus use of sessionId and type not reconciled; L30 omits Tasks 1 and 11"}
{"prior":"Q-1","status":"resolved"}
{"prior":"Q-2","status":"resolved"}
```
