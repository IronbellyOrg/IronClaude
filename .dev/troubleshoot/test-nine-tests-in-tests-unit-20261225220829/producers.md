observation-kind: string
producer-count: 1

## Producers
| id | line | statement | exit statement | before/after started marker | wall-time compatible | cheap observable | surviving |
|---|---|---|---|---|---|---|---|
| P1 | src/superclaude/skills/ccsession-tag/models.py:243 | `return _MINIMAL, "built-in minimum"` | n/a | n/a | yes | `sys.modules["models"].__file__` (observed: a temporary copy) | yes |

grep hits for the producer of the fallback value: 1; rows: 1.
