295152f72f716dc01e77e998c39be2e86d51ee59
family: band-empty-ledger-floor
defect form: the band allowance reserves one ledger row on both layouts, but a view with no ledger rows prints a notice of two lines, so a band changes the layout path or makes the page taller than without it.
command: PYTHONDONTWRITEBYTECODE=1 uv run --no-sync python -I /tmp/ic-1099-probe15.py
before:
F1.1 empty-fixture mismatches: 123 [(80, 11, 0, False, False, 11, 12), (80, 11, 1, False, False, 11, 12), (80, 11, 3, False, False, 11, 12)]
coupled sites: src/superclaude/cli/observe/render.py (_framed_ledger floor and the plain-path allowance in _compose); tests/observe/test_progress_screen.py (the grid used the base fixture only).
after:
F1.1 empty-fixture mismatches: 0 []

family: band-project-row-cut
defect form: at the short width class the project row has no piece that can drop, so a partial project with hidden worktrees is cut inside the 76 cell pane and `+k more` is lost.
command: PYTHONDONTWRITEBYTECODE=1 uv run --no-sync python -I /tmp/ic-1099-probe15.py
before:
F1.2 80-column project row: 'PROJECT 3 active +?  [#####-----]  5/10 known tasks  open 5  blocked 1  +3 >' ends with +k more: False 76
coupled sites: src/superclaude/cli/observe/render.py band_project_line (the drop list); tests/observe/test_progress_render.py (the 116 column test of the drop rule).
after:
F1.2 80-column project row: 'PROJECT 3 active +?  [#####-----]  5/10 known tasks  open 5  +3 more' ends with +k more: True 68
