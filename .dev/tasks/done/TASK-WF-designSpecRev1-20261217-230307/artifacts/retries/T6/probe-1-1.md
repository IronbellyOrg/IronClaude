b1dfea6bc64af6ad4be95785e1a3ac7a7055c054
family: empty-span-shared-group
defect form: codes are joined into a shared group by the connector-only test of the span alone, without asking whether the earlier code was followed by its own delimiter
command: grep -n -E "_CONNECTORS|shared|_DELIMITER" src/superclaude/cli/asks/decision_match.py
before-output (reviewed tree 5c215a0bf718547dc2cde45672501c2c7af500cc):
50:_DELIMITER = re.compile(r"[ \t]*(?:[:=]|-)")
53:# Words that may join codes listed together before one shared span.
54:_CONNECTORS = re.compile(r"(?:[\s,&+/]|and\b|plus\b)*", re.IGNORECASE)
72:    shared_span: bool = False
141:    before one span (only connectors between them) each get that span with ``shared_span``. A
153:        delimiter = _DELIMITER.match(record_text, end)
161:        if i < len(tokens) - 1 and _CONNECTORS.fullmatch(span):
163:        shared = len(group) > 1
170:                    Binding(member, None, AMBIGUOUS_CODE, span, shared, tuple(ids))
174:            out.append(Binding(member, ids[0], result, span, shared))
coupled sites: decision_match.py:153-162 (span and delimiter computation, the grouping test), tests/asks/test_decision_matching.py:115-117 (codes listed together with no span), the docstring of bind_codes at decision_match.py:138-143
after:
50:_DELIMITER = re.compile(r"[ \t]*(?:[:=]|-)")
53:# Words that may join codes listed together before one shared span.
54:_CONNECTORS = re.compile(r"(?:[\s,&+/]|and\b|plus\b)*", re.IGNORECASE)
72:    shared_span: bool = False
141:    before one span (only connectors between them) each get that span with ``shared_span``. A
151:    delimited: list[
156:        delimiter = _DELIMITER.match(record_text, end)
159:        delimited.append(delimiter is not None)
165:        if i < len(tokens) - 1 and not delimited[i] and _CONNECTORS.fullmatch(span):
167:        shared = len(group) > 1
174:                    Binding(member, None, AMBIGUOUS_CODE, span, shared, tuple(ids))
178:            out.append(Binding(member, ids[0], result, span, shared))
