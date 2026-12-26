# Output contract

The parts of the handoff document, in this order. Lines are non-blank lines, the heading included.

| Part | Lines | Written by |
|---|---|---|
| header block, no heading; first line `status: COMPLETE` or `status: PARTIAL` | 14 | code |
| `## Resume checks` | 6 | code |
| `## Goal and current status` | 8 | model |
| `## Next steps` | 8 | model |
| `## Pending question or permission prompt` | 5 | model |
| `## Standing instructions from the person` | 8 | model |
| `## Decisions made and why` | 12 | model |
| `## Ruled out: do not repeat` | 8 | model |
| `## Files and branches` | 12 | model |
| `## Commands and tests` | 12 | model |
| `## Open problems` | 8 | model |
| `## Gaps` | 10 | code |

- Caps: the model's draft at most 90 non-blank lines and 9,000 characters; the finished document at most 120 and 12,000.
- Every bullet of a model section ends with `(observed)`, `(reported)` or `(unknown)` and then `[L<a>]` or `[L<a>-<b>]`, the log's own line numbers.

The practices behind it:

- A fixed content contract: the parts above.
- Ruled-out approaches are kept with their reasons.
- Deterministic extraction beside the model summary: code extracts the critical facts.
- A structured fallback: when a model step fails, code builds the document from those facts.
- Verify against git first: the reader runs the resume checks before anything else.
- Point to the transcript: each claim cites log lines instead of copying them.
- A secrets check: no credential value; `[REDACTED]` markers stay.
- A length cap: the caps above.
