## Task 3: Retry webhook delivery with backoff

Source file the task changes: `relay/webhook.py`, plus the skill text `src/superclaude/skills/relay-notes/SKILL.md`.

Acceptance criteria:
- T3.AC1: `send_webhook` retries a failed delivery; the wait before retry number n is 2**(n-1) seconds (1 s, 2 s, 4 s, ...).
- T3.AC2: the wait never exceeds 30 seconds.
- T3.AC3: after 8 failed deliveries `send_webhook` raises `DeliveryError`, and the error's `status` attribute holds the HTTP status code of the last failed response.
- T3.AC4: `src/superclaude/skills/relay-notes/SKILL.md` has a "Retry policy" section that states the retry count and the wait rule.

Global constraints:
- G1: Do not change the public signature of `send_webhook(url, payload)`.
- G2: Use only the Python standard library.
- G3: A new file `relay/errors.py` that holds `DeliveryError` may be added; no other new source file.
