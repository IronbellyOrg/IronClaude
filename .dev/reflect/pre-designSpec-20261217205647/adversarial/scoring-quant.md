# Quantitative scoring (scoring-protocol.md A.1)

| Metric | Weight | A | B | C |
|---|---|---|---|---|
| RC | 0.3 | 0.6154 | 0.2692 | 0.6154 |
| IC | 0.25 | 1.0000 | 0.9655 | 1.0000 |
| SR | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| DC | 0.15 | 1.0000 | 1.0000 | 1.0000 |
| SC | 0.15 | 0.8000 | 1.0000 | 0.8000 |
| quant_score | 1.00 | 0.8546 | 0.7721 | 0.8546 |

Detail: A: tasks covered 16 of 26, claims 12, refs 91/91, concrete 131, vague 0, sections 8; B: tasks covered 7 of 26, claims 29, refs 41/41, concrete 71, vague 0, sections 10; C: tasks covered 16 of 26, claims 24, refs 80/80, concrete 201, vague 0, sections 8

Documented proxies, see the script docstring in `/tmp/ironclaude-989/reflect_quant.py`: RC counts plan tasks the card names or cites; IC uses the intra-card contradictions found (A 0, B 1, C 0); the layer is deterministic.
