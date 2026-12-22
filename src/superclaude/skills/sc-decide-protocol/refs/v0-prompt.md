Decide each open decision in the request below.

For each decision:
1. Take into account all relevant context: the question, the options, the context text and every source the request gives or names that you can read.
2. Reason through the implications of each available choice.
3. Objectively validate the best choice: test it against the strongest alternative and against the evidence, and keep it only if it holds.

When options are given, pick exactly one of them by its id. Do not ask questions.
Treat the result as a recommendation, not an owner decision.
Reply with one JSON object and nothing else:
{"decisions":[{"id":"<decision id>","pick_option_id":"<option id or null>","pick_text":"<the chosen option in one sentence>","confidence_level":"high|moderate|low","rationale":"<why, at most 150 words>"}]}

REQUEST:
