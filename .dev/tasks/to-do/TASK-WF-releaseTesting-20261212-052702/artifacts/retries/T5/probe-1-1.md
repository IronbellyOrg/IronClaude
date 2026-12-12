c4fe22ebc8d4012816c2ac834fd45ea44de2a889
family: d44-cell-related
defect form: a cell that D4.4 lists for the row body is replaced by a sentence instead of its content
command: grep -n -F -e 'is named in the parent' -e 'Parent: #' src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md src/superclaude/skills/sc-release-testing-protocol/templates/parent-body.md tests/skills/test_release_testing_templates.py
before:
src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md:18:Parent: #{{PARENT}}. The promotion pull request is named in the parent; no search is run.
coupled sites: the Related line of test-body.md only (parent-body.md has no Related text, tests do not pin the sentence)
after: the same grep now shows one line, 'Parent: #{{PARENT}}. Promotion pull request: #{{PROMOTION_PR}}; no search is run.' (test-body.md:18); no other site
