77377978b8f347b0065cb21168a823bf80adc59c
family wordrank-judge-untested: a named stage is never reached by the test.
search: grep -n 'calls\b' tests/skills/test_issue_research_runner.py
before: 94:    calls: list[list[str]] = []
before: 97:        calls.append(args)
before: 120:    return calls
before: 133:    calls = fake_github(monkeypatch, distractors)
before: 135:    return snap, calls, runner.cmd_prepare(ctx, args)
before: 156:    snap, calls, code = prepare(ctx, tmp_path, monkeypatch)
before: 177:    for args in calls:
before: 216:# ----------------------------------------------------------------- model calls and probe
before: 249:    spec_path, log = tmp_path / "fake.json", tmp_path / "calls.log"
before: 470:    conf["settings"]["parallel_calls"] = 1  # the scripted replies are taken in order
before: 606:    script = SimpleNamespace(statuses={}, calls=[])
before: 610:        script.calls.append(key)
before: 633:    assert scripted.calls == []
before: 679:    assert scripted.calls == [20, 21, 20]
before: 683:    assert kept["status"] == "ok" and kept["parallel_calls"] == 8
before: 777:    assert record_["status"] == "ok" and record_["parallel_calls"] == 8
before: 784:    assert result["calls"] == 2 and result["retries"] == 0
before: 819:    assert result["retries"] == 1 and result["calls"] == 3
before: 915:    assert result["calls"] > 0 and result["tokens"]["input"] > 0
before: 926:    assert result["calls"] == 0 and model.asked == []
family wordrank-query-heading: fixed file text enters the query.
search: grep -n 'word_lists' .dev/issues/1104/research/run.py
before: 1208:def word_lists(
before: 1232:    lists = word_lists(ctx, run.conf, pool, case["description"])
after: 1179:_HEADING = re.compile(r"\A\s*#[ \t]+Description given to /sc:issue --create[ \t]*\n")
after: 1216:    query = words(_HEADING.sub("", description_text), settings["min_word_length"])
