9347f4ccdb5fe25fb092f423fd9ee5449e8431f4
Implementer claims (not evidence), attempt 2, task T20:
- Built the `answer` command in decision_commands.py (one closing event builder, `_closing_event`), the pins, the user-guide row, and the new "Exit tokens of the commands" section of docs/reference/decision-ledger.md, with the tests of checks B, G, K and L.
- The A1 review found the doc sentence "Two refusals also write one flagged line" false, because the ledger writer also records `flagged event_conflict`; the A2 fix reworded that sentence and the matching user-guide sentence to name three refusals.
- I believed the doc wording now matched the code; the A2 review found a second doc mismatch of the same family: a no-code record that names a closed ask (or when a different single entry is open) exits 2 `unmatched`, while the doc rows for `ambiguous` and `unmatched` say otherwise.
- The rest of the task (all five ACs) was met in both reviews; only the doc wording of the exit tokens was open.
