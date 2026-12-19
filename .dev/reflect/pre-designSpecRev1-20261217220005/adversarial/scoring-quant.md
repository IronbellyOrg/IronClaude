# Quantitative scoring (scoring-protocol.md A.1)

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| RC | 0.3 | 0.2692 | 0.6923 | 0.2692 |
| IC | 0.25 | 1.0000 | 1.0000 | 1.0000 |
| SR | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| DC | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| SC | 0.15 | 0.9000 | 1.0000 | 0.8000 |
| quant_score | 1.00 | 0.7658 | 0.9077 | 0.7508 |

Detail: A: tasks covered 7 of 26, claims 21, refs 67/67, concrete 242, vague 0, sections 9; B: tasks covered 18 of 26, claims 17, refs 70/70, concrete 141, vague 0, sections 10; C: tasks covered 7 of 26, claims 24, refs 52/52, concrete 230, vague 0, sections 8

Documented proxies, see the script docstring in `/tmp/ironclaude-989/reflect_quant2.py`: RC counts plan tasks the card names or cites; IC uses the intra-card contradictions found (A 0, B 0, C 0); the layer is deterministic.
