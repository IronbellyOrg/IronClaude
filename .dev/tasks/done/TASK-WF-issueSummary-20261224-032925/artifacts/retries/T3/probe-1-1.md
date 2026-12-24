cbc7d190ca6bf0a5f1f32c90701c3e51ce5f3832
family freeze-again-order: the old freeze file is moved before the new hashes exist
search: grep -n -E "path\.replace|hashes\(" .dev/issues/1731/research/jevrun.py tests/skills/test_issue_jev_forms_run.py
.dev/issues/1731/research/jevrun.py:93:def hashes(data: Path) -> dict[str, str]:
.dev/issues/1731/research/jevrun.py:118:            path.replace(research / f"freeze-{number}.json")
.dev/issues/1731/research/jevrun.py:121:    study.write_json(path, {"number": number, "files": hashes(args.data)})
.dev/issues/1731/research/jevrun.py:131:    frozen, now = study.read_json(path)["files"], hashes(data)
family screen-seconds: the clock starts before the requests are built
search: grep -n -E "started|monotonic" .dev/issues/1731/research/jevrun.py tests/skills/test_issue_jev_forms_run.py
.dev/issues/1731/research/jevrun.py:227:    started = time.monotonic()
.dev/issues/1731/research/jevrun.py:245:            "seconds": time.monotonic() - started,
family rerun-claim: the opening text claims more than one run can promise
search: grep -n -E "twice|retr" .dev/issues/1731/research/jevrun.py tests/skills/test_issue_jev_forms_run.py
.dev/issues/1731/research/jevrun.py:7:``send`` spends money, so only the coordinator runs it. No reply is asked for twice:
tests/skills/test_issue_jev_forms_run.py:98:def test_a_refusal_stops_after_one_wave_and_nothing_is_sent_twice(long_run, status):
coupled: cmd_freeze, send_check, the module docstring and its tests
after freeze-again-order:
.dev/issues/1731/research/jevrun.py:95:def hashes(data: Path) -> dict[str, str]:
.dev/issues/1731/research/jevrun.py:113:    files = hashes(args.data)  # before anything moves: a wrong folder changes nothing
.dev/issues/1731/research/jevrun.py:121:            path.replace(research / f"freeze-{number}.json")
.dev/issues/1731/research/jevrun.py:134:    frozen, now = study.read_json(path)["files"], hashes(data)
after screen-seconds:
.dev/issues/1731/research/jevrun.py:231:    started = time.monotonic()  # first request to last reply
.dev/issues/1731/research/jevrun.py:249:            "seconds": time.monotonic() - started,
after rerun-claim:
.dev/issues/1731/research/jevrun.py:7:``send`` spends money, so only the coordinator runs it. No request is retried within
tests/skills/test_issue_jev_forms_run.py:98:def test_a_refusal_stops_after_one_wave_and_nothing_is_sent_twice(long_run, status):
