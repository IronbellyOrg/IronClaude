fccd1c2bff4ec0ec9a4550be1fa1d69eb772d998
families=test-does-not-exercise-stop
defect form: a stop test also raises through a second check, so it passes with the named check deleted (found in the unknown-case and doubled-row tests)
search: grep -n -E '_change\(|_extra_row\(|pytest.raises' .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py
190:    with pytest.raises(robustness.NoVerdict):
198:    with pytest.raises(robustness.NoVerdict):
243:    with pytest.raises(robustness.ScoreError):
274:def _change(where, **values):
281:def _extra_row(**values):
293:        _change("row", study="s2"),
294:        _change("row", root_hash="h2"),
295:        _change("label", study="s2"),
296:        _change("label", root_hash="h2"),
297:        _extra_row(case="p9"),
298:        _extra_row(),
299:        _change("row", place_match=False),
300:        _change("row", blocked=False),
301:        _change("row", outcome="does not block", blocked=False),
302:        _change("b", outcome="blocks", blocked=True),
303:        _change("b", b_today={"blocked": False, "place_match": True}),
314:    with pytest.raises(robustness.ScoreError):
323:    with pytest.raises(robustness.ScoreError):
332:    with pytest.raises(robustness.NoVerdict):
coupled: .dev/eval-workspaces/exp-find-then-disprove/ftd/robustness.py
