<!-- Provenance: produced by /sc:adversarial -->
<!-- Base: Variant 3 -->
<!-- Merge date: 2026-12-03 -->
persona: refactorer
model_class: claude-gw-tier1a (requested: opus)
verdict: FAIL
self_confidence: 0.72

## Verdict
FAIL. One Blocking finding (F1) stands after the debate. Debate result: all three advocates confirmed the defect exists (C-002, 85% for Variant 3); the Blocking grade follows the review's Decision/Safety rule (base-selection.md, Severity ruling). Variant 1 and Variant 2 cards said PASS; Variant 2 conceded the blocker and Variant 1 conceded the defect is real but argued Medium.

## Findings
<!-- Source: Variant 3 F1; debate C-002; base-selection.md severity ruling -->
- F1 Blocking (Decision). Affected action: the coordinator's escalation of a worker question that needs a decision or approval. Task 2 (plan:43, criteria :46-48) says a coordinator MUST escalate a worker's question to the person only after the four checks, and that a question one of them answers "is answered from that source and is not escalated". That covers every worker question, including scope and priority decisions and the WC-17 plan-approval ask (WORKER-CONTRACT.md:61, :417). WC-18 item 5 (WORKER-CONTRACT.md:369) sends a question to the person when "the answer needs a decision (scope, priority, a change, an outward action)". source.md:12 requires writing the rule "without weakening its read-only peer or human-approval limits". Correction: one sentence plus one acceptance bullet in Task 2: the four checks apply only to questions of fact; a decision or approval goes to the person as WC-18 item 5 says; add a RULE_PHRASES entry pinning it. Debate: all three advocates confirm the defect; Variant 1 argued Medium because Task 2's outcome rule already sends unanswered questions to the person (plan:29), but that does not cover a question that docs or issue text can "answer", which Task 2 says is then not escalated.
<!-- Source: Variant 3 F2; debate C-007; Variant 1 and Variant 2 advocate concessions -->
- F2 Medium. Task 3 (plan:56) says "the person's own chat go stays the only approval"; the contract already accepts non-chat approvals (WORKER-CONTRACT.md:300 Approved field, :417 stage-status). WC-18's wording is "MUST NOT replace the person's typed go" (:367); Task 3's own criterion says only "the person's own go" (plan:59). Correction: "the person's own go, as section 4 defines it". Debate: unanimous (90%); Variant 1 and Variant 2 advocates conceded they missed it; Variant 3 notes "chat go" is narrower, so safer rather than weaker, but still a mismatch with WC-18's "typed go" (:367).
<!-- Source: Variant 3 F3; downgraded to Note by Variant 3 in debate (C-008) -->
- F3 Note. WC-16's escalation list (WORKER-CONTRACT.md:344) is not updated and WC-21's opening sentence names WC-3, WC-13, WC-17, WC-18 but not WC-16; the plan forbids edits outside WC-21 (plan:60). Not a conflict (list not exhaustive). Correction: name WC-16 in WC-21's opening sentence.
<!-- Source: Variant 3 F4; debate C-003 (Note); Variant 1 F2 rejected as Medium -->
- F4 Note. Task 3 blurs the four-step order by putting the peer question "as part of the code and docs checks" (plan:56). Does not break WC-18 (:365). Debate: Variant 1 conceded Note; Variant 2 sees no defect.
<!-- Source: Variant 3 F5; Variant 1 F3 (hold clause); debate C-004 (unanimous Note) -->
- F5 Note. Task 1's hold clause is not in source.md but spells out "escalate before accepting"; "in chat" is as narrow as F2.
<!-- Source: Variant 3 F6; Variant 1 F1; Variant 2 [INFERRED] caveat; debate C-005 -->
- F6 Note. Task 5 order test may check the wrong span (clause 1 contains "issue text"; plain "code" can match inside other words). Limit the check to the question clause (the sentence that begins with the question-order phrase) and match whole words. The Variant 2 card predicts that swapping "code" and "docs" fails the planned position test when scoped to the question clause; that prediction is [INFERRED] and unrun, so Task 5's run is the check.
<!-- Source: Variant 3 F7; corroborated by Variant 1 F4 -->
- F7 Note. Tier 1 weakness C is wrong: "escalat" occurs only in string literals (test lines 245, 310, 3258, 3743, 4162, 4207).
<!-- Source: Variant 1 F5; debate A-002 qualification (Variant 2 and Variant 3) -->
- F8 Note. WC-21 must not repeat the WC-16 cap sentence: that sentence must occur once (test_worker_contract.py:1835-1846), and the existing contract-scanning tests do not break if the plan runs as written (:1648-1652 no "may", :1684-1691 WC-19 before WC-18, :1638-1645, :1701-1706; _check_rule :1201-1212 accepts None). Qualification (A-002): no reviewer card read the three other test files named in Task 5; Task 5's run is the check.
Clean: placement after WC-18 against the scans at :1648-1652, :1835-1838, :4318-4319, :4344-4347, :1684-1691, :1638-1645 (no "may", no duties heading, no cap sentence in WC-21); no owner-dropped item added; WC-3, WC-13, WC-17 untouched.

## Coverage
INF-001 yes, INF-002 yes, INF-003 yes, INF-004 yes, INF-005 yes
Not checked: whether the other three test files named in Task 5 read the WC-18 to duties span.
