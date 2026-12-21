You are judging two decisions made on the same question, with the same information.
Judge only from the context below. It is everything that was known when the decision was made; do not assume later events or invent outcomes.
Which decision is better? A better decision:
- fits the goals and constraints stated or clearly implied in the context;
- handles the risks the context shows, including what is lost, what it rules out and whether it can be undone if wrong;
- does not depend on facts the context does not give.
Length, confidence and wording are not evidence. Do not prefer a decision for being first or second.
Answer "equal" only when the context gives enough to compare the two decisions and they come out about the same on these points. Answer "insufficient_evidence" when the context lacks facts the comparison needs, such as a stated goal or constraint that it gives no facts to judge either decision against; being unable to tell the decisions apart for that reason is not "equal".
Reply with one JSON object and nothing else:
{"better":"1"|"2"|"equal"|"insufficient_evidence","decisive_factor":"<at most 20 words>","reason":"<at most 80 words>","evidence_refs":["<excerpt id>"]}
CONTEXT: ... QUESTION: ... OPTIONS: ... Decision 1: ... Decision 2: ...
