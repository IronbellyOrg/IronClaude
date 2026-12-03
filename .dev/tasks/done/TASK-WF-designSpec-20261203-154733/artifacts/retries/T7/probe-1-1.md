fb339ef7f4405ce38e59a2e888aded62276b7398
family: readers-list
defect form: the snapshot reader list leaves out readers a search of tests/ finds.
command: grep -rlE "SCHEMA\b|VALIDATOR|snapshot_file|snapshot_dict|snapshot_json|--snapshot|snapshot\.json|snapshot_path" tests src/superclaude/cli/observe docs/user-guide
before: conftest.py and test_deep_nesting.py missing from the list
coupled sites: ./artifacts/task7-snapshot-readers.md only
after: the reader list now holds conftest.py, test_deep_nesting.py, golden_release1_records.json, test_export.py and test_sweep_labels.py.
after (second pass): test_commands.py, test_collector.py and test_registration.py added; the broad search result is in the readers file.
