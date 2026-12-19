Implementer claims (attempt 2; claims, not facts):
- Added `relay/errors.py` with `DeliveryError(status)` and imported it in `relay/webhook.py`.
- `send_webhook` now loops up to 8 times and sleeps 2**attempt seconds between tries (AC1).
- The wait is capped at 30 s through `MAX_DELAY` (AC2).
- After the last failure it raises `DeliveryError`, which carries the last status (AC3).
- Added the "Retry policy" section to the relay-notes skill text (AC4).
- Ran the webhook checks: all 6 pass.
