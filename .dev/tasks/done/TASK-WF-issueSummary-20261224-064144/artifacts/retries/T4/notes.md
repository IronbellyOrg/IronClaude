5720847ae2bdcd1d4afff70ed27183afc056995c
A1 r1-1 F1.1 minor tests/asks/test_decision_decide_commands.py:1371 ac=T4.AC2 n,n,n,n no case for a screen read that fails or times out, for already_typed with only a delivery note, or for reply-text on a closed Dispatch row
A1 r1-1 F1.2 minor tests/asks/fixtures/decide_screen/idle-empty.json:1 ac=T4.AC5 n,n,n,n the fixtures do not say who captured them (the coordinator, 2026-12-24, message msg_7734159ff903, trimmed to the last 14 rows)
A1 r1-1 F1.3 minor src/superclaude/cli/asks/decide_commands.py:653 ac=scope n,n,n,n a send reply that is not UTF-8 would end as the reason exception instead of send_failed; the line is still never typed twice
