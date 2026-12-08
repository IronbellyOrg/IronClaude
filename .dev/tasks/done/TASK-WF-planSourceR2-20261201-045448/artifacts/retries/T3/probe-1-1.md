472f6ce4aaafd5e98e6968634539d2361100b930
## Family swap-kind (from review r1-1, finding F1.1)
defect form: a swap note that names a replacement of a different kind than the swapped item.
command: grep -n -F -e '723' -e '354' -- artifacts/facts-notes.md
before:
3:Facts were gathered with `uv run python scripts/complexity_facts.py <36 numbers>` (read-only `gh issue view` and `gh pr view`), saved in `./facts.json` in this order (the order decides `holdout` in 
17:- 723 "Protect master and integration with GitHub rules (parked ...)": by the rule it asks for new behaviour (a feature), and it was closed NOT_PLANNED ("shelved it for later"). A bug, feature or t
51:| 28 | 354 | decision | COMPLETED | done | - | 79 | v5.0.0 impact runbook: review, approve or change, then delegate the te |
coupled sites: artifacts/facts-notes.md swap section, table row 28, counts, answered-no list; artifacts/facts.json position 28.
after:
14:- 723 "Protect master and integration with GitHub rules (parked ...)": titled `[FEATURE]`, but its body say
18:No swap. No item is open, missing, in another repository or a DUPLICATE; every bug, feature and task is clo
51:| 28 | 723 | decision | NOT_PLANNED | answered-no | - | 2 | [FEATURE] Protect master and integration with G
69:Items with outcome answered-no (closed NOT_PLANNED decisions and questions): 580, 551, 723, 444, 463, 320, 
