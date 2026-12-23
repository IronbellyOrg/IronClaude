3c48f310cc8d33e779f475a007a0641f2a71504f
family marker-forms: a written form of the reference is not matched.
search: grep -n _MARKER .dev/issues/1104/research/run.py
before: 592:_MARKER = re.compile(
before: 615:        for match in _MARKER.finditer(record["body"]):
coupled: mine_pairs, cmd_mine, cmd_label.
family known-pairs-test: a test covers part of a required set.
search: grep -n 'known pair\|dropped pair' tests/skills/test_issue_research_runner.py
before: 435:    rows += [record(444, "Overlaps #339"), record(339)]  # a known pair
before: 436:    rows += [record(774, "duplicate of #717"), record(717)]  # a dropped pair
after: 592:_MARKER = re.compile(
after: 616:        listed = " ".join(m[1] for m in _MARKER.finditer(record["body"]))
after: 435:    # every known and dropped pair, mentioned by its higher number (921 is a lower new one)
