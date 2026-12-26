e2ce13663cec4f721562faa26a0973cf178df4be
family: duplicate-label-line
defect form: the lines of labels.jsonl are held in a mapping by issue number, so of two lines for one claim only the last is checked and used
command: grep -n -E -e '_labels\(out\)|line\.get\("issue"\)' -- .dev/eval-workspaces/exp-claim-preflight/collect.py
before:
1596:    marks = {line.get("issue"): line for line in _read_jsonl(out / "cases.jsonl")}
1974:def _labels(out):
1976:    return {line.get("issue"): line for line in _read_jsonl(Path(out) / LABELS_FILE)}
2013:    labels = _labels(out)
2056:    labels = _labels(out)
coupled sites: .dev/eval-workspaces/exp-claim-preflight/collect.py _labels (the only reader of labels.jsonl); .dev/eval-workspaces/exp-claim-preflight/collect.py check_labels and draw (its two callers, which then stop through the error of _labels; draw has cleared the marks before it); .dev/eval-workspaces/exp-claim-preflight/collect.py derive (reads the marks of cases.jsonl by issue the same way, written by the collector itself, not touched); .dev/eval-workspaces/exp-claim-preflight/test_collect.py Task 9 tests.
after:
1596:    marks = {line.get("issue"): line for line in _read_jsonl(out / "cases.jsonl")}
1974:def _labels(out):
1982:        if line.get("issue") in labels:
1983:            twice.add(line.get("issue"))
1984:        labels[line.get("issue")] = line
2026:    labels = _labels(out)
2069:    labels = _labels(out)
