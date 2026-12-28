argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/_red-copy/tests/test_proof_note.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=8 of=9 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Freeze-20261227-195952/t3-red-proof-20261227T234836Z-edf2ca67.log sha256=edf2ca673e9eda02c5836d71d95b5cb94bb4b4d59fea2935a6fe9f7de89e850d bytes=1053 lines=9 redactions=0
@@ raw 2-9 sha256=8a654fc7a9a96290cc4d3a4344fbc6d0f27d3429d31b983cd2e107ed01043ea5
=================================== FAILURES ===================================
_____ test_the_note_holds_the_command_lines_the_sections_and_the_table_row _____
.dev/eval-workspaces/_red-copy/tests/test_proof_note.py:18: in test_the_note_holds_the_command_lines_the_sections_and_the_table_row
    assert f"`{PROOF_RUN}`" in text and f"`{REPAIR_RUN}`" in text
E   AssertionError: assert ('`uv run python .dev/eval-workspaces/exp-autonomy-suite/run.py job --job J1 --live --cap-usd 30`' in '# Proof runs of the job runner (issue 1667, part 01)\n\n## In plain words\n\nBackground: the runner (`run.py`) sends ...d plan a closer probe (2 canaries among real claims, more replies) in a new folder before any proposal for the seat.\n')
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/_red-copy/tests/test_proof_note.py::test_the_note_holds_the_command_lines_the_sections_and_the_table_row
1 failed, 2 passed in 1.11s
