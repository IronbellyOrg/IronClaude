Implementer claims (attempts 1 and 2 of Task 3), not verified by a reviewer:
- Attempt 1: paths are found by splitting title and body at spaces and markup characters, dropping the last punctuation mark and one `:line` ending, then applying the four ignore rules. Closing numbers and mentions come from two regular expressions. Edit marks are three small functions.
- Attempt 2 (the one fix pass): added removal of wrapping bold and italic marks (function _bare), more line-number forms, the `www.` rule, a closing-word gap of spaces and tabs only, and the long form of this repository as a mention; 12 new tests.
- I believed the path rule was met because every case of review 1 has a passing test.
