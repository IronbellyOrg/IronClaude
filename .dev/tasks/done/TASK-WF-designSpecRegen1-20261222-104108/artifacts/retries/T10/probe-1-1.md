3bb9c25153876f9602cc1c3629cfa78e65035f54
family: ac1-plan-no-lane-restore
defect form: a plan-phase problem that no ledger row can lift
command: grep -n -F -e "in no lane" -- scripts/ci_selection.py tests/ci_support/test_selection_check.py
before:
scripts/ci_selection.py:483:            problems.append(f"{path}: the test file is in no lane")
tests/ci_support/test_selection_check.py:84:    assert problems == ["tests/swarm/test_s.py: the test file is in no lane"]
coupled sites: scripts/ci_selection.py:484 (the two-lane branch that already consults row_covers_file), tests/ci_support/test_selection_check.py:79-84 (the test of the case), the CLI help text CHECK_EPILOG.
after:
scripts/ci_selection.py:484:                problems.append(f"{path}: the test file is in no lane and no ledger row accounts for its removal")
tests/ci_support/test_selection_check.py:84:    assert problems == ["tests/swarm/test_s.py: the test file is in no lane and no ledger row accounts for its removal"]

family: job-k-attributed-to-marker
defect form: the marker expression accounts for ids that -k removed
command: grep -n -F -e "option_removed" -e "by_marker" -- scripts/ci_selection.py
before:
526:    option_removed = list(args.get("deselect") or [])
530:        by_marker = (
532:            and not any(nodeid.startswith(prefix) for prefix in option_removed)
535:        if not by_marker and not any(row.get("action") != "keep" and row_covers(row, nodeid) for row in rows):
coupled sites: scripts/ci_selection.py CHECK_EPILOG (the limit text that admits the gap), tests/ci_support/test_selection_check.py (the swarm-leg tests that pass keyword and markexpr).
after:
527:    option_removed = list(args.get("deselect") or [])
534:        by_marker = (
537:            and not any(nodeid.startswith(prefix) for prefix in option_removed)
540:        if not by_marker and not any(row.get("action") != "keep" and row_covers(row, nodeid) for row in rows):

family: compare-keep-explains
defect form: a keep row explaining a removed or changed test
command: grep -n -F -e "row_covers(row" -e "row_covers_file(row" -- scripts/ci_selection.py
before:
scripts/ci_selection.py:484:        elif len(owners) > 1 and not any(row_covers_file(row, path) for row in rows):
scripts/ci_selection.py:535:        if not by_marker and not any(row.get("action") != "keep" and row_covers(row, nodeid) for row in rows):
scripts/ci_selection.py:599:    duplicated = sorted(nodeid for nodeid, names in owners.items() if len(names) > 1 and not any(row_covers(row, nodeid) for row in rows))
scripts/ci_selection.py:649:        unexplained = [d for d in differences if not any(row_covers(row, d.split(": ", 1)[0]) for row in rows)]
coupled sites: scripts/ci_selection.py:599 (the duplicate check, where a keep row is the right explanation), scripts/ci_selection.py:535 (already skips keep rows).
after:
scripts/ci_selection.py:655:        unexplained = [d for d in differences if not any(row.get("action") != "keep" and row_covers(row, d.split(": ", 1)[0]) for row in rows)]
