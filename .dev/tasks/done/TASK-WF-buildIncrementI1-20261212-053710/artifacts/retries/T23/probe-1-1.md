1023209bfa3564a41497be7be3e3da600fa94fad
## review r1-1 (A1): blocking family wave9-stop-message (F1.1)
defect form: the wave 9 stop reason lives in a helper no resume decision calls, so a resumed run never prints it
command: grep -rn -E 'next_wave|wave_9_stop|STOP_REASON|plan_stale' src/superclaude/skills/sc-iteration-plan-protocol tests/skills/iteration_plan
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1040:        reason = qa.plan_stale(run)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:53:def plan_stale(run: state.Run) -> str | None:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:73:def wave_9_stop(run: state.Run) -> str | None:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:75:    return plan_stale(run)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:430:def next_wave(run: Run) -> tuple[int | None, str]:
tests/skills/iteration_plan/test_rulings.py:162:    assert state.next_wave(run)[0] is None
tests/skills/iteration_plan/test_rulings.py:164:    assert state.next_wave(run)[0] == 7
tests/skills/iteration_plan/test_review_loop.py:283:    assert qa.wave_9_stop(run) == message                                                  # a run stopped at wave 9 prints the same text
tests/skills/iteration_plan/test_review_loop.py:288:    assert code == 4 and "E-ITER-LIVE-STALE" in line and qa.wave_9_stop(run) == message
tests/skills/iteration_plan/test_review_loop.py:290:    assert qa.wave_9_stop(run) == message                                                  # a new live read is stale too until plan-writes runs
tests/skills/iteration_plan/test_review_loop.py:291:    assert plan_box.drive(capsys, "plan-writes")[0] == 0 and qa.wave_9_stop(run) is None
tests/skills/iteration_plan/test_state.py:161:    wave, reason = state.next_wave(run)
tests/skills/iteration_plan/test_state.py:185:    assert state.next_wave(run)[0] == 7  # a feature or task-merge ruling resumes at wave 7
tests/skills/iteration_plan/test_state.py:187:    assert state.next_wave(run)[0] == 7
tests/skills/iteration_plan/test_state.py:192:    assert state.next_wave(run) == (0, "unfinished")
tests/skills/iteration_plan/test_state.py:196:    assert state.next_wave(run) == (5, "unfinished")  # waves 0 to 4 ended, nothing stale
tests/skills/iteration_plan/test_state.py:198:    wave, reason = state.next_wave(run)
tests/skills/iteration_plan/test_state.py:202:    assert state.next_wave(run)[0] == 3
tests/skills/iteration_plan/test_state.py:204:    assert state.next_wave(run2) == (None, "none")  # everything ended and nothing recorded as stale
coupled sites: state.next_wave (the resume decision), qa.wave_9_stop, the test of the stale cases
after:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1040:        reason = qa.plan_stale(run)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:53:def plan_stale(run: state.Run) -> str | None:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:73:state.STOP_REASON[9] = plan_stale  # a resumed run that stops at wave 9 for this reason: `NEXT wave=9 reason=<the same 
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:430:def next_wave(run: Run) -> tuple[int | None, str]:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:437:            return w, (STOP_REASON.get(w, lambda _run: None)(run) or "unfinished")
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:654:STOP_REASON: dict = {}  # wave -> f(run) giving the text `NEXT wave=<n> reason=<...>` prints when that wave is unfi
