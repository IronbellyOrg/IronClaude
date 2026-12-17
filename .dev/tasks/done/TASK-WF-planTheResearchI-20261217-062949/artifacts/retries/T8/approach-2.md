7b987ab9cdd1a272195756fbcf6630b2228bdaf3
Implementer claims (labelled as claims; the reviewer does not trust them):
- Built the twelve renderings with one generator script: each variant template text is filled from per-sample data written from the fact sheets, prompt comments are replaced by filled content, a checklist line is ticked only when the sheet supports it.
- Chose a script so that all twelve renderings carry the same facts and differ only in structure, and so the acceptance checks (header, Closes only for the finished sample, every not run and not known item present) can be run mechanically.
- Believed AC1 met by the headers, AC2 by the Closes check and the item-presence check, AC3 by the body version in the header of the PR 951 renderings.
- Each fix pass found another kind of text taken from the raw body instead of the fact sheet (numbers, then names, then clauses); the checks I ran each time covered only the kind found before.
