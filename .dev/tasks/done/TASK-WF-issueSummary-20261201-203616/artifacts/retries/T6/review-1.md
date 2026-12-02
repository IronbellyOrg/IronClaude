bd86e99709e057ccc8432bb1d02df17f8e76bbd4 tree=624f70e34071fe76ab9f65d8cf284e234f346eae
T6.AC1 met install_core.py (ISSUE-STANDARD.md listed between ISSUE-HANDOFF.md and PRINCIPLES.md); tests/cli/test_how_we_work_install.py:44-45
T6.AC2 unmet tests/cli/test_issue_body_templates.py:168 and src/superclaude/core/ISSUE-STANDARD.md:87 (F1.1)
T6.AC3 met tests/cli/test_issue_body_templates.py:104-106
T6.AC4 met ./artifacts/t6-blind-fill-standard.md:3-93
F1.1 sev=blocking trigger=B1 ac=T6.AC2 at=src/superclaude/core/ISSUE-STANDARD.md:87 anchor="it contains \"a test that fails without the change\"" chk=y,n,n,n family=ac2-literal-phrase fix=reword the Done-when placeholder so the lowercase string appears, and change the assertion at tests/cli/test_issue_body_templates.py:168 to the lowercase string covers="it contains \"a test that fails without the change\"" first=A1 origin=new: The file carries only the capitalised "A test that fails without the change", and the test asserts that capitalised form. The AC literal lowercase string is neither in the file nor in the test. The miss is only in case.
