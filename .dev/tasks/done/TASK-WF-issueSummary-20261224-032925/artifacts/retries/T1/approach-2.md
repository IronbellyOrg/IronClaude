Implementer claims.
Built jevforms.py and its tests. A2 replaced the closed-pair fence regex with a line scanner (outside_fences) to cover tilde and never-closed fences.
Believed AC1-AC3 met. The scanner only matches a fence at the start of a line, and takes any line starting with three backticks as a fence.
