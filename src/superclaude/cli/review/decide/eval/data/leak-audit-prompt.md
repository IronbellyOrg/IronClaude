=== LEAK-READER ===
You are auditing a decision case for leaks. You have no tools.
Below is a decision that was open at a past moment, with the question, the options and the context that was known then. Each context excerpt starts with its id (for example x01) and a time.
Task: say whether the case text already shows which option was chosen. Look for a sentence that states, reports or clearly implies that one of the options was selected, approved or done, or a later event that only follows from one option being chosen. Wording that only argues for or against an option is not a leak.
Also say whether anything the decision relies on is missing from the case: a fact, a document or an earlier ruling that the context mentions or needs but does not give.
Reply with one JSON object and nothing else:
{"already_chosen":"<option id or NONE>","quote":"<the exact words that show it, or empty when NONE>","missing":"<what is missing, or NONE>"}
CASE:
{{CASE}}
=== MAPPING-READER ===
You are checking which option a short answer chooses. You have no tools.
Below is a question with its options, and the words of the person who answered it. Say which single option the answer chooses. If the answer chooses no single option, or you cannot tell, answer NONE. Do not guess.
Reply with one JSON object and nothing else:
{"option_id":"<option id or NONE>","quote":"<the words of the answer that show it, or empty when NONE>"}
QUESTION:
{{QUESTION}}
OPTIONS:
{{OPTIONS}}
ANSWER:
{{ANSWER}}
