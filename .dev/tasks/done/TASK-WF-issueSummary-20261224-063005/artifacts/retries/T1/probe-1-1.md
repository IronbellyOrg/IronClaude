857eb591cbf6fd3b0a528c4bf4fa7fdc3cbb7e6c

## family float-total
defect form: a test's three phase seconds are added with sum(), which on Python 3.12+ differs from a + b + c
command: grep -n -E -e 'sum\(phases|sum\(times' scripts/ci_selection.py
before:
525:                if nodeid not in times or sum(phases) > sum(times[nodeid]):
539:        total = sum(phases)
coupled sites: the slow-item threshold compares the same total (build_timings)
after: no hit

## family entry-validation
defect form: a phase value that is not a real number, or too large for float, is accepted or escapes as a traceback
command: grep -n -E -e 'float\(entry|except \(OSError, ValueError, KeyError' scripts/ci_selection.py
before:
522:                phases = tuple(float(entry[k]) for k in PHASES)
527:        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
coupled sites: the parametrized malformed cases in tests/ci_support/test_selection_partition.py
after: 367:        path: float(entry["seconds"])            (file_seconds reads the saved record, not a timing file)
after: 1028:        except (OSError, ValueError, KeyError) as exc:   (compare phase, unrelated)
