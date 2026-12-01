3eea352b0f600e7445d8cc0331c50f412d672aa8
family T8-message: defect form: the new test asserts a bare list so a failure does not name every offending file
search: grep -n -F -e 'assert missing == []' -- tests/skills/test_model_alias_policy.py
before: 192:    assert missing == [] 
coupled sites: none (only this test builds the missing list)
family T8-comment: defect form: the D3 reference is in a docstring, not a one-line comment
search: grep -n -F -e 'D3' -- tests/skills/test_model_alias_policy.py
before: 181:    """Every agent file states one ``model:`` value (owner decision D3, issue #915). 
coupled sites: none
after: 193:    assert missing == [], f"agent files with no model line: {missing}" 
after: 180:# D3 (issue 915): the owner requires one explicit model outcome per agent file. 182:    """Every agent file states one ``model:`` value (owner decision D3, issue #915). 
