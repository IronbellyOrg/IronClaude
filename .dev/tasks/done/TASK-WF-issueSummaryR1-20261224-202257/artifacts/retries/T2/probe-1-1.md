04f3eaff65ee1377050d20abfe077ee99c5a1ea7

family: reserve-recheck
form: an Orca call for a spare ledger Run that starts without its own reserve check
search: grep -n -E 'held[(]|budget[.]reserved|_call[(]' src/superclaude/cli/sweep/probes.py
coupled: probes.py _orca_reads ready and full task-list calls; docs/developer-guide/sweep-engine.md:66
before:
291:    def begin_call(self) -> tuple[float, bool, bool] | None:
591:def _call(budget: Budget, *args: str) -> OrcaResult:
593:    call = budget.begin_call()
621:        result = _call(budget, "orchestration", "run-current")
2117:                result = _call(
2231:        def held(spare: bool = spare) -> bool:
2232:            return spare and budget.reserved()
2242:        if held():
2258:        listing = _call(budget, "orchestration", "worker-list", "--run", run, "--json")
2316:        if held():
2323:            ready = _call(
2336:            every = _call(budget, "orchestration", "task-list", "--run", run, "--json")
2465:def _show_call(
2472:    if not running and budget.reserved():
2475:    result = _call(
2549:        return _show_call(key[1], budget, state, key in running)
2674:        ps_result = _call(budget, "worktree", "ps", "--json")

family: silent-skip
form: a reserve skip whose unscanned row is thrown away with the untied Run's buffer
search: grep -n -E 'sub[.]truncated|extend[(]buf|generic_' src/superclaude/cli/sweep/probes.py
coupled: probes.py the untied ledger Run branch
before:
2194:    generic_failed = False
2195:    generic_held = False
2212:    def generic_row() -> None:
2213:        nonlocal generic_failed
2214:        if not generic_failed:
2215:            generic_failed = True
2236:                generic_row()  # tie unknown: nothing that names the Run is committed
2245:            if not generic_held:
2246:                generic_held = True
2273:                generic_row()
2276:                state.truncated = state.truncated or sub.truncated  # a cut page
2280:        state.truncated = state.truncated or sub.truncated
2281:        sources.extend(buf)

after (both families):
291:    def begin_call(self) -> tuple[float, bool, bool] | None:
591:def _call(budget: Budget, *args: str) -> OrcaResult:
593:    call = budget.begin_call()
621:        result = _call(budget, "orchestration", "run-current")
2117:                result = _call(
2194:    generic_failed = False
2195:    generic_held = False
2212:    def generic_row() -> None:
2213:        nonlocal generic_failed
2214:        if not generic_failed:
2215:            generic_failed = True
2227:    def held_row() -> None:
2229:        nonlocal generic_held
2231:        if not generic_held:
2232:            generic_held = True
2245:        def held(spare: bool = spare) -> bool:
2246:            return spare and budget.reserved()
2250:                generic_row()  # tie unknown: nothing that names the Run is committed
2256:        if held():
2257:            held_row()  # not read, so its tie to the project is unknown
2261:        listing = _call(budget, "orchestration", "worker-list", "--run", run, "--json")
2276:                generic_row()
2279:                state.truncated = state.truncated or sub.truncated  # a cut page
2281:                held_row()
2285:        state.truncated = state.truncated or sub.truncated
2286:        sources.extend(buf)
2323:        elif held():
2326:            ready = _call(
2338:        elif held():
2341:            every = _call(budget, "orchestration", "task-list", "--run", run, "--json")
2468:def _show_call(
2475:    if not running and budget.reserved():
2478:    result = _call(
2552:        return _show_call(key[1], budget, state, key in running)
2677:        ps_result = _call(budget, "worktree", "ps", "--json")
