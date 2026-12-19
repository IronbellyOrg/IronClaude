8a6958d1c94a1dfa4bf1e5c4468a97d863f91044
family: docstring-citation
defect form: a comment or docstring of the adapter cites a requirements section number or quotes a requirements rule that the cited section does not hold
command: grep -n -E "requirements [0-9]+\.[0-9]+|section [0-9]+\.[0-9]+" src/superclaude/cli/observe/decision_adapter.py tests/observe/test_decision_adapter.py
before-output (reviewed tree 7b5f0533b6f4e8f39b80e08f667a3fc591e837ee):
decision_adapter.py:1 (requirements 10.3), :6 (10.3), :9 (10.4 "shown as unavailable, not zero"), :14 (7.1), :20 (10.3 "applies nothing"), :27 (10.3 "only after an adapter proves its mapping"), :31 (10.3 "the exact question"), :52 (10.2 and 10.3), :98 (10.2 sources), :157 (10.3), :183 (5.2, the wrong one), :234 (10.3), :257 (10.3), :320 (6.4 oversized), :324 (10.3)
test_decision_adapter.py:2 (10.2, 10.3 and 7.1)
checked by the parent against merged-requirements.md: 10.3 holds "exact question" (line 640), "only after an adapter proves" (642) and "applies nothing" (646); 10.4 holds "shown as unavailable" (657); 6.4 (heading line 398) holds the oversized event limit (line 400); 7.1 (heading line 449); only the :183 citation was wrong
coupled sites: src/superclaude/cli/observe/decision_adapter.py:182-183, merged-requirements.md:260 (section 5.3)
