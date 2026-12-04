41f7bdbb8ae27cfc365f8957cb411c4143da6806
family column-order: defect form = optional-group columns placed before an older column in the reviewer_runs column list
command: grep -n -e output_by_severity -e OPTIONAL_REVIEWER_GROUPS -- src/superclaude/cli/review/telemetry.py
before:
123:OPTIONAL_REVIEWER_GROUPS: dict[str, tuple[str, ...]] = {
247:    for group, keys in OPTIONAL_REVIEWER_GROUPS.items():
321:            set(required) | {"supersedes", "stratum"} | set(OPTIONAL_REVIEWER_GROUPS)
440:                    row[f"output_by_severity_{sev}"] = val.get(sev)
449:    for group, keys in OPTIONAL_REVIEWER_GROUPS.items():
462:                    template.setdefault(f"output_by_severity_{sev}", None)
coupled sites: _flatten_reviewer, _reviewer_columns, load rcols (CREATE TABLE and INSERT use rcols)
after:
123:OPTIONAL_REVIEWER_GROUPS: dict[str, tuple[str, ...]] = {
247:    for group, keys in OPTIONAL_REVIEWER_GROUPS.items():
321:            set(required) | {"supersedes", "stratum"} | set(OPTIONAL_REVIEWER_GROUPS)
440:                    row[f"output_by_severity_{sev}"] = val.get(sev)
457:        for group, keys in OPTIONAL_REVIEWER_GROUPS.items()
469:                    template.setdefault(f"output_by_severity_{sev}", None)
