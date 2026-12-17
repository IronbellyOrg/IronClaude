persona: refactorer
model_class: claude-gw-tier1a (requested: opus)
verdict: FAIL
self_confidence: 0.72

## Findings
- F1 Blocking (Decision). Affected action: the coordinator's escalation of a worker question that needs a decision or approval. Task 2 (plan:43, criteria :46-48) says a coordinator MUST escalate a worker's question to the person only after the four checks, and that a question one of them answers "is answered from that source and is not escalated". That covers every worker question, including scope and priority decisions and the WC-17 plan-approval ask (WORKER-CONTRACT.md:61, :417). WC-18 item 5 (WORKER-CONTRACT.md:369) sends a question to the person when "the answer needs a decision (scope, priority, a change, an outward action)". source.md:12 requires writing the rule "without weakening its read-only peer or human-approval limits". Correction: one sentence plus one acceptance bullet in Task 2: the four checks apply only to questions of fact; a decision or approval goes to the person as WC-18 item 5 says; add a RULE_PHRASES entry pinning it.
- F2 Medium. Task 3 (plan:56) says "the person's own chat go stays the only approval"; the contract already accepts non-chat approvals (WORKER-CONTRACT.md:300 Approved field, :417 stage-status). WC-18's wording is "MUST NOT replace the person's typed go" (:367); Task 3's own criterion says only "the person's own go" (plan:59). Correction: "the person's own go, as section 4 defines it".
- F3 Medium. WC-16's escalation list (WORKER-CONTRACT.md:344) is not updated and WC-21's opening sentence names WC-3, WC-13, WC-17, WC-18 but not WC-16; the plan forbids edits outside WC-21 (plan:60). Not a conflict (list not exhaustive). Correction: name WC-16 in WC-21's opening sentence.
- F4 Note. Task 3 blurs the four-step order by putting the peer question "as part of the code and docs checks" (plan:56). Does not break WC-18 (:365).
- F5 Note. Task 1's hold clause is not in source.md but spells out "escalate before accepting"; "in chat" is as narrow as F2.
- F6 Note. Task 5 order test may check the wrong span (clause 1 contains "issue text"; plain "code" can match inside other words). Limit to the question clause and match whole words.
- F7 Note. Tier 1 weakness C is wrong: "escalat" occurs only in string literals (test lines 245, 310, 3258, 3743, 4162, 4207).
Clean: placement after WC-18 against the scans at :1648-1652, :1835-1838, :4318-4319, :4344-4347, :1684-1691, :1638-1645 (no "may", no duties heading, no cap sentence in WC-21); no owner-dropped item added; WC-3, WC-13, WC-17 untouched.

## Coverage
INF-001 yes, INF-002 yes, INF-003 yes, INF-004 yes, INF-005 yes
Not checked: whether the other three test files named in Task 5 read the WC-18 to duties span.
