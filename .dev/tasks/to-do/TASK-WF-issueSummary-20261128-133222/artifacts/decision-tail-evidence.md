# Decision A: tail-only transcript evidence (issue 766)

Ruled by: the owner, in chat, 2026-11-28.

Question: should an incomplete transcript tail be allowed to override a worker that independent evidence (settled Orca status plus a parsed, settled contract) already proves finished? Yes: that worker keeps its finished class and gains an informational note. No: the override stays.

Owner's answer: "Yes".

Effect: the tail-completeness reason (`NOTE_TAIL_ONLY`) is downgraded to a note for independently proven finished rows. Rows with conflicting, unreadable or ambiguous evidence, an ambiguous join, or no independent proof stay unknown. The owner was asked only about tail completeness, so the other cause of `NOTE_WINDOW_NOT_OBSERVABLE` (a complete tail but an unobservable dispatch window) is not covered and stays unknown.
