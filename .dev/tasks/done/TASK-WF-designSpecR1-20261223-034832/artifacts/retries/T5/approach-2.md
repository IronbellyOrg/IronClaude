eccea89c6712372eb59cd470007133d84538ce93
Implementer claims, not facts.
Built summarize.py: one registry, one line reader over bounded chunks, one Pick per kind, one shared cap routine; capture, sanitize, publish, render.
Pass is fail-closed per kind; failure checks run on every part of a line split at real carriage returns.
Believed met: T5.AC1-AC7. AC4 rests on each kind reporting unread text so it cannot be `pass`.
Known gap the last review found: only kinds that pass `pick` to `_lines` notice the skipped tail of an over-long line.
