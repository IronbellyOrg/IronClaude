a4953a948db31cd28b5d04982f83eb11e5483f94
Implementer claims, not verified facts:
Built `changed_tests` with the standard `ast` module: tests are matched by class path and name, everything else is a helper (T5.AC1, AC3).
Comments and layout vanish in the parsed tree (AC2); a parse error names the side (AC4).
The fix pass opened every class, compared class lines only for classes in both versions, and stopped sorting helpers.
