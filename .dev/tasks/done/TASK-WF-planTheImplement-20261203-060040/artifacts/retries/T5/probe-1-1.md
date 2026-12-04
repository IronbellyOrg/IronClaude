28d679f42fcb3d28968a5928c643d67cc19f5239
F1.1 family=reference-row: the reference row is the root's row if one exists, else the main checkout's row; a root row with neither id is 'no reference row' and must not fall through to the main row.
command: grep -n -E 'scope\.(root|main)|reference' src/superclaude/cli/sweep/probes.py
before-output:
1568:    admitted when no reference row exists or its repo id or repo name matches the
1569:    reference row's (the row of the root, else of the main checkout).
1582:    reference: tuple[str | None, str | None] = (None, None)
1583:    for target in (scope.root, scope.main):
1588:            reference = found
1590:    has_reference = bool(reference[0] or reference[1])
1598:            not has_reference
1599:            or (repo_id is not None and repo_id == reference[0])
1600:            or (repo is not None and repo == reference[1])
1616:    if admitted_other and not has_reference:
coupled sites: the has_reference line and the admission condition in _worktree_paths (same function), and the 'repo check not run' row condition.
after:
1568:    admitted when no reference row exists or its repo id or repo name matches the
1569:    reference row's (the row of the root, else of the main checkout).
1582:    reference: tuple[str | None, str | None] = (None, None)
1583:    for target in (scope.root, scope.main):
1588:            # The first target that has a row decides; a row with neither id is "no reference".
1589:            reference = found
1591:    has_reference = bool(reference[0] or reference[1])
1599:            not has_reference
1600:            or (repo_id is not None and repo_id == reference[0])
1601:            or (repo is not None and repo == reference[1])
1617:    if admitted_other and not has_reference:
