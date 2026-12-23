702c5a885c6c5aedec2d830a15edad2d3d738ed4
family s1k-distractors-untested: a set is built but not asserted.
search: grep -n s1k tests/skills/test_issue_research_runner.py
before: 127:        "s1k": len(snap) + 5,
before: 158:    for set_name in ("s0", "s1k", "s10k"):
coupled: write_cases and cmd_prepare of run.py build all three sets.
family case-file-form: a required file is stored as a field.
search: grep -n description .dev/issues/1104/research/run.py
before: 200:def description(record: dict, clean) -> str:
before: 201:    """The description rule of the issue 963 measurement."""
before: 208:    """One case file per pair: its description and the candidates without the new issue."""
before: 223:                "description": description(by_number[new], clean),
before: 269:    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
coupled: later tasks read the case form; the prepare test reads case files.
family winner-rule-incomplete: a recorded rule drops a clause.
search: grep -n winner_rule .dev/issues/1104/research/manifest.json
before: 118:  "winner_rule": "a candidate passes a set only if it finds every target the baseline of the same freeze finds there and has no failed, missing or unavailable record; it passes overall only if it passes s0, holdout and s1k; order by input tokens over those sets, then time; s10k never decides"
coupled: source.md section Revision 1, Winner rule.
after s1k: 127:        "s1k": len(snap) + 5,
after s1k: 156:    for set_name, added in (("s0", 0), ("s1k", 5), ("s10k", 30)):
after description.md: 209:    """One folder per pair: description.md and case.json (candidates without the new issue)."""
after description.md: 220:        (case / "description.md").write_text(
after winner_rule clause count: 1
