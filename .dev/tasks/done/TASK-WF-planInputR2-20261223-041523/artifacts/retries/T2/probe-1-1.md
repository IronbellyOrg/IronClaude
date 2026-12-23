f516b5987d7104e95032f5dfbf8a24067575147d
family duration-source: a value the reply reports is measured locally instead.
search: grep -n seconds .dev/issues/1104/research/run.py
before: 298:    seconds: float = 0.0
before: 323:    code: int, stream: str, expected: str | None, seconds: float
before: 333:    call = Call("ok", tokens=tokens, seconds=seconds, served=served)
before: 386:        timeout_seconds=conf["settings"]["call_timeout_seconds"],
before: 409:    seconds = time.monotonic() - started
before: 411:    return claude_outcome(code, stream, expected, seconds)
before: 440:        raw = http_post(url, headers, body.encode(), settings["jev_timeout_seconds"])
before: 443:        return Call("infra", f"HTTP {error.code}", seconds=time.monotonic() - started)
before: 445:        return Call("infra", type(error).__name__, seconds=time.monotonic() - started)
before: 446:    call = Call("ok", seconds=time.monotonic() - started)
before: 448:        return Call("invalid", "the reply is not an object", seconds=call.seconds)
coupled: parse_stream, claude_outcome, call_claude, the fake program.
family exit-status: a required returned field is absent.
search: grep -n exit .dev/issues/1104/research/run.py
before: 338:        call.reason = f"call failed (exit {code})"
before: 607:    sys.exit(main())
coupled: class Call.
family shared-seat-test: a rule no test depends on.
search: grep -n 'share a served' .dev/issues/1104/research/run.py tests/skills/test_issue_research_runner.py
before: .dev/issues/1104/research/run.py:550:        seat_problems.append("two seats share a served model")
after duration: .dev/issues/1104/research/run.py:332:    duration = (result or {}).get("duration_ms")
after duration: tests/skills/test_issue_research_runner.py:239:    "result": reply, "usage": usage, "duration_ms": 1234}}))
after exit: .dev/issues/1104/research/run.py:301:    exit_status: int | None = None  # of the claude process
after exit: .dev/issues/1104/research/run.py:333:    call = Call("ok", tokens=tokens, served=served, exit_status=code)
after exit: tests/skills/test_issue_research_runner.py:292:    assert call.seconds == 1.234 and call.reply == "None" and call.exit_status == 0
after share: 365:    assert panel == {"status": "fail", "reason": "two seats share a served model"}
