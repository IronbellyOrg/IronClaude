f956b3ae21096ba1b3eaa67f6c741e3054bc4876
Implementer claims (not evidence), attempt 2 of T3:
- Built: a new _relay_gate in decision_commands.py replaces the whole-ledger gate; it calls _relays_before and dm.relay_target, keeps the sole-open path R1 and the damage rule, and raises _Stop(2, "ambiguous", detail, extra) with candidates, window_start_uuid, owner_record and dropped.
- Built: the owner-record refusals (summary, sidechain) right after _owner_record, token not_owner_record; _Stop.extra merged only in answer_command; the docstring token list.
- Built: 26 command-level tests (both live layouts at 5 and 255 unrelated asks, every refusal detail, retry, withdraw, corrects, damage, summary and sidechain, refused-then-clarified) written failing first; the replay harness /tmp copy t3-replay.py and its log.
- Chose the in-process CliRunner replay over copies because the real command, the real owner-record check and the real fold run unchanged, and the live files are only read.
- Believed met: AC1 to AC9. The attempt-2 review marks AC7 unmet: the replay log prints the copy-time prefix sizes of the forward copy only and one "size now" line, not the size at copy time of each copy, and not the per-copy before and after hash of the reverted copy.
