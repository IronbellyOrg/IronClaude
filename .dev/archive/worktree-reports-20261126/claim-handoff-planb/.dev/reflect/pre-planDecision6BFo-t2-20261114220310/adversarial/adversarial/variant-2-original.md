persona: qa
model_class: haiku
model: haiku
(card text as returned by the reviewer; the orchestrator added only these three header lines)

verdict: FAIL. The plan omits the Status condition for label approval, does not establish that duplicate approvals cannot start work twice, and requires a GET-only test that conflicts with its chosen edit-history reader.

coverage: R1 worker with ask/reply: T7,T9,T10. R2 B1b: T9,T11,T12. R3 G1 test issue and guard-loss acceptance: T8,T17. R4 G2: T13,T14. R5 approval label with Status move: T4,T6,T16 partially; Status predicate and negative tests UNCOVERED. R6 exact comment forms and authorized author: T2,T4,T5,T6. R7 latest-plan binding, unedited items: T1,T2,T4,T6,T10. R8 shared approval key and no duplicate stage start: T3,T9,T10 partially; stage-start exclusion and recovery tests UNCOVERED. R9 same-login ambiguity: T4. R10 latency: T9,T16,T18. R11 startable pieces: T1-T6. R12 gated changes: T7-T15. R13 docs: T8-T17. R14 merged-spec change list: T18. R15 FU-1 a-j: T8, T17. R16 order, dependencies, tests: T1-T18. R17 owner decisions from Q35: T18.

findings:
- F1 | blocking | Tasks 4-6 | plan lines 90-100,127. The label predicate checks label timing, presence and actor but never requires the accompanying Status move; the acceptance table permits "label only" without saying a missing Status must refuse approval. This drops a source condition (source.md:1). Fix: define the required Status state or move evidence and its ordering; add tests refusing a label with absent, wrong or stale Status evidence, keeping the comment channel as the alternative input.
- F2 | blocking | Tasks 3, 9 | plan lines 69-77,168-175. Task 9 takes the per-issue lock by creating the approval row before worker-start, but that row requires the hash of a plan the worker has not written yet; and row uniqueness is not stage-start uniqueness (tests count rows, not starts). The reused lock releases on context exit (record.py:415-419). Fix: separate issue adoption/start reservation from versioned approval records; define durable start and instruction ownership and recovery after an uncertain launch; test duplicate approvals and crashes around worker-start and reply, asserting at most one start or continuation.
- F3 | blocking | Tasks 5, 6 | plan lines 108,128. Task 5 reuses argv_edits but Task 6 forbids every HTTP method except GET. The real reader builds a GraphQL request with -f/-F and no GET override (github.py:228-244), and github.py:106-108 documents GraphQL calls as POST. Fix: test semantic read-only behaviour (allow the fixed GraphQL queries; forbid mutations and write endpoints; keep the no-Orca and no-store-write assertions); exercise the real argv builders.

confidence: 0.96
