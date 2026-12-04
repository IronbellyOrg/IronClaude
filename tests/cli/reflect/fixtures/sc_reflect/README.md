# Reflect test inputs

These test-owned inputs replace reads from the development evaluation workspace.
They are not live review results, and do not prove parity between model runs.

Provenance at base commit `042fb564503c851f3e4b803881fad2de91afbbf6`:

- `grader.py` retains only `check_yaml_list_len_eq` from lines 191-216 of
  `.dev/eval-workspaces/sc-reflect/grader.py`, plus its pathlib and YAML imports.
  It tests the YAML-root rejection contract, not shipped scoring behavior.
- Each case's `expected.yaml` and `input/diff.patch` are unchanged copies from
  `.dev/eval-workspaces/sc-reflect/cases/<case-name>/`. The two cases are the
  dynamic registry dispatch sample and its clean reachable control.
- No run logs, model outputs, release records or planning documents are required.

`test_reviewer_finding_parity.py` uses only the two expected/diff pairs.
`test_grader_yaml_root.py` loads only the small grader fixture.
