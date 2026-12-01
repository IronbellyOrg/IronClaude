ab47cd6fcbb2bfaf3d603508ecc0f2b409daf2df
family mask-gaps
defect form: a label or hours figure that the closed mask list should catch is written in a variant the patterns do not match (backticks or quotes around the label, a qualifier before hours).
command: grep -nE '_LEAD|_HOURS|_COMPLEXITY_WORD|MASK_PATTERNS' src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py
before-output:
34:Rules (the pattern list is ``MASK_PATTERNS``):
40:      a line that matches one pattern of ``MASK_PATTERNS`` is replaced whole by
114:_LEAD = r"^[\s>|*_#+\-\d.)(]*"
120:_COMPLEXITY_WORD = r"(?:simple|medium|complex)"
129:MASK_PATTERNS = (
131:    re.compile(_LEAD + r"effort\s+estimate\s*\(hours\)", re.IGNORECASE),
133:    re.compile(_LEAD + r"complexity\b", re.IGNORECASE),
136:        _LEAD
165:        r"\b" + _COMPLEXITY_WORD + r"\s*/\s*" + _TSHIRT + r"\b", re.IGNORECASE
177:        r"[^\n]{0,40}?\b" + _COMPLEXITY_WORD + r"\b",
189:        r"\b(?:is|as|be|was)\s+(?:an?\s+)?" + _COMPLEXITY_WORD
208:    """True when one pattern of ``MASK_PATTERNS`` matches the line."""
209:    return any(pattern.search(line) for pattern in MASK_PATTERNS)
coupled sites: the MASK fixture list and the precision test in tests/skills/test_issue_estimate_filter.py (every added pattern needs a pinned fixture line); the docstring list of patterns.
after:
34:Rules (the pattern list is ``MASK_PATTERNS``):
40:      a line that matches one pattern of ``MASK_PATTERNS`` is replaced whole by
121:_LEAD = r"^[\s>|*_#+\-\d.)(" + _QUOTES + r"]*"
123:_HOURS_QUALIFIER = r"(?:(?:man|person|working|staff)[ -])?"
129:_COMPLEXITY_WORD = r"(?:simple|medium|complex)"
138:MASK_PATTERNS = (
140:    re.compile(_LEAD + r"effort\s+estimate\s*\(hours\)", re.IGNORECASE),
142:    re.compile(_LEAD + r"complexity\b", re.IGNORECASE),
145:        _LEAD
157:        _LEAD
173:        r"\b\d+(?:[.,]\d+)?\s*" + _HOURS_QUALIFIER + r"(?:hours?|hrs?|h)\b",
189:    re.compile(r"\b" + _COMPLEXITY_WORD + r"\s*/\s*" + _TSHIRT + r"\b", re.IGNORECASE),
200:        r"[^\n]{0,40}?\b" + _COMPLEXITY_WORD + r"\b",
213:        + _COMPLEXITY_WORD
232:    """True when one pattern of ``MASK_PATTERNS`` matches the line."""
233:    return any(pattern.search(line) for pattern in MASK_PATTERNS)
