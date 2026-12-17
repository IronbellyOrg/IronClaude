# Tier 1 observation

Finding A (tests/skills/test_worker_contract.py): `_check_standing_orders` (lines 4497-4506) asserts per bullet only `bullet.startswith(f"- {date} ({oid}):")` and `phrase in bullet`, plus eight bullets and the closing-sentence rule names. The contract bullets O4, O7, O8 (src/superclaude/core/WORKER-CONTRACT.md, `### Owner standing orders`) carry limits after the key phrase that no assertion reads.

Finding B (tests/skills/test_coordinator_protocol.py): `check_refs_agree_with_orders` (lines 401-415) rejects two legacy phrases in SKILL.md and asserts no positive wording for the wave 3 and wave 6 rows (SKILL.md lines 62 and 65).

Both claims were confirmed against live text by an independent evidence-validator read before this dispatch.

No reproducer is needed: a missing assertion is shown by reading the helper. Execution of a mutation experiment is available via same-shell (delete a limit sentence from a copy of the contract text; the checker stays green) but is not required for diagnosis.
