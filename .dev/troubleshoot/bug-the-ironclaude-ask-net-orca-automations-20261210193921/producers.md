observation-kind: categorical
producer-count: 3 (grep `return 0` inside relay.check, src/superclaude/cli/asks/relay.py:200-216)

## Producers

| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| P1 | src/superclaude/cli/asks/relay.py:210 | `return 0` (payload is None) | not taken: N6 `payload_none False` | after sweep | yes | yes (N6) | no |
| P2 | src/superclaude/cli/asks/relay.py:214 | `return 0 if (pending or not complete) else 1` | taken: N6 both arms true | after sweep | yes | yes (N6) | yes |
| P3 | src/superclaude/cli/asks/relay.py:216 | `return 0` (caught exception) | not taken: N6 calls completed without exception | any | yes | yes (N6) | no |

Audit: grep hits 3, rows 3.

## Mechanism rows

| id | line | mechanism | observed |
|---|---|---|---|
| M1 | src/superclaude/cli/asks/relay.py:214 | `not complete`: relay-session transcripts larger than the 256 KiB tail with no human reply in it are coverage-unknown (probes.py:947) | N4, N6 (311 rows) |
| M2 | src/superclaude/cli/asks/relay.py:214 | `pending`: an ask with run_id null that send() can never deliver ("no single Run", relay.py:238-240) | N6, N7 |
