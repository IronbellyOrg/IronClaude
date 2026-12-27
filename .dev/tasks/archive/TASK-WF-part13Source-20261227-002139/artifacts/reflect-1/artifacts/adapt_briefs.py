"""Adapt build_briefs.py of the first part 13 review to the amended plan. Run from the checkout root: uv run --no-project python <this file> <old script> <new script>"""
import sys

text = open(sys.argv[1], encoding="utf-8").read()
old_note = text[text.index('    "One thing the plan decides on purpose'):text.index('matrix = open(')]
new_note = (
    '    "Decided by the coordinator and written into the source (section Coordinator amendment): the pinned catalog entry of the plugin stays in the defaults file, '
    "the function _write_catalog and the block that calls it are not changed, and only code that has no effect once the default is gone is removed. "
    "Do not report these decisions as defects. One thing the plan decides itself and marks for its approver: Step C of Task 1 changes how the list `wanted` is built. "
    'Do not report the existence of that change as a defect; do report anything in it that is wrong, unsafe or cannot be tested as written.\\n"\n)\n\n'
)
text = text.replace(old_note, new_note)
text = text.replace("checked_at=2026-12-26T23:06:30Z", "checked_at=2026-12-27T00:21Z")
text = text.replace("    hunk(INST, 40, 85, \"python\"),\n", "    hunk(INST, 14, 60, \"python\"),\n")
text = text.replace("    hunk(INST, 405, 600, \"python\"),\n", "    hunk(INST, 405, 600, \"python\"),\n    hunk(INST, 700, 720, \"python\"),\n")
assert "Coordinator amendment" in text and "One thing the plan decides on purpose" not in text
open(sys.argv[2], "w", encoding="utf-8").write(text)
print("ok")
