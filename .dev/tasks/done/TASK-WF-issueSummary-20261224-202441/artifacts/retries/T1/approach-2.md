Implementer claims, not verified.
Built an added check beside the unchanged assignment pattern: find a listed name, a joiner, read a quoted or unquoted value, apply exemptions.
Chose a small function over a longer regular expression so each rule can be named and tested.
Quote marks before the name are counted per line to skip a mark that closes an earlier span.
AC1, AC2, AC4: tests in tests/skills/test_issue_post_guards.py. AC3: artifacts/t1-red.log. AC5, AC6: kinds_found and main unchanged in shape.
