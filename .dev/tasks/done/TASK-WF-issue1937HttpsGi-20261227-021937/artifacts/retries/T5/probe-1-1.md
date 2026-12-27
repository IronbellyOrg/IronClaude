dd104b1e2880cd329e99636826ccb6abee1c5781
family: same-finding-definition
defect form: a text states what makes two findings the same, differently from the key _medium_rows builds (anchor, else citation quote, else path:line).
search: grep -rn "first plan citation\|same finding" src/superclaude/skills/sc-workflow-protocol tests/skills/test_workflow_remediation.py
before:
src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1303:    the same finding when key, category and claim are equal
src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1815:                continue  # the same finding: the id of the first source stays
src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:41: Two rows are the same finding when they have the same first plan citation, the same category and the same claim (runs of spaces in th
src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:41:e claim do not count): the same finding is listed once, under the id of the first source that holds
tests/skills/test_workflow_remediation.py:2472:    # the older row is the same finding as F1: same anchor, category and claim (issue 1937)
tests/skills/test_workflow_remediation.py:2583:            # the same finding again: whitespace runs in the claim do not matter
tests/skills/test_workflow_remediation.py:3380:            "the same first plan citation, the same category and the same claim" in sec1
coupled sites: the twin of refs/remediation.md under plugins/; the pinned phrase in the wording test.
after:
src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:41:same key, the same category and the same claim
tests/skills/test_workflow_remediation.py:3379:same key, the same category and the same claim
plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md:41:same key, the same category and the same claim
