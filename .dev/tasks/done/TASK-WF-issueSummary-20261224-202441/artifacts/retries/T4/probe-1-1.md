db5abc35bb9030708ed587d444e326ee020d4a66
family docstring-limit-truth: a sentence of the two limit paragraphs is wider than the code
search: sed -n '/^The added check does not report/,/^"""/p' src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
before:
14:reports four or more characters with no space, comma or semicolon after a listed
19:The added check does not report: a value made only of names and commas or semicolons
26:digit after an unpaired quote mark of the same kind on its line.
31:has four or more characters; a list holding a digit-bearing name outside the short
coupled: the first paragraph on what the pattern reports, and the unnamed short list (note F1.2)
after:
20:The added check does not report: a value under four characters, a grouped number such
22:comma or semicolon and is made only of names (it reads as a list); an unquoted value
29:a letter or digit while a quotation opened before the name by the same mark is still
35:has four or more characters, is not one of the five words above and has no comma or
rerun: 45 made-up cases against the finished code, 0 mismatches
