observation-kind: string
producer-count=0 (grep hits: 0 producers of the refusal wording at HEAD; the pre-PR-1227 producers are gone)

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|

Grep for the refusal token set `reply or relay|relay of a message|relay is never the provenance|never relayed|not relayed` over `src/ plugins/ docs/ tests/` returned 3 hits, none a producer of the refusal: `ledger.md:68` (new qualified sentence, with its plugin mirror; not a refusal of a specific relay), `tests/paid/test_harness.py:2246` (unrelated), `tests/skills/test_confirmation_channels.py:56` (the pin test's own regex). Row count 0 = producer rows 0.

## Mechanism rows
