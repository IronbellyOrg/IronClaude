24383075c19dec9d75dfdf673c95e9bfc5d448e5
## review r1-1 (A1): blocking family stub-first-line-wildcard (F1.1)
defect form: a check that must hold every byte outside the fill markers treats the first status line as interchangeable
command: grep -n -E 'Status: \*|flipped_ok|def norm|Status: complete' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py tests/skills/iteration_plan/test_worker_preflight.py
before-output:
workers.py:    `Status: incomplete` or `Status: complete` in either. A linear match ...
workers.py:        return ("Status: *" if head in ("Status: incomplete", "Status: complete") else head) + sep + rest
test_worker_preflight.py:    (FILLED.replace("Status: incomplete", "Status: complete"), True),
## review r1-1 (A1): blocking family pointer-cleanup-on-stop (F1.2)
defect form: a stop raised before the removal of the wave's pointers and bindings leaves them in the guard's folder
command: grep -n -E 'check_install|remove_wave_pointers|raise state.StateError' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py
before-output:
workers.py:    state.check_install(run, state.install_hashes(...))   (raises before the removal at the end of end_check)
workers.py:    state.remove_wave_pointers(pointer_dir(home), run.id, wave)   (only after the checks, or in the foreign-change branch)
coupled sites: end_check, matches_stub, test_matches_stub cases, test_a_changed_install_folder_stops_the_run
after:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:293:def matches_stub(original: str, filled: str, flipped_ok: bool = False) -> bool:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:295:    line too: only the checker verb flips `Status: incomplete`, never a worker, so a worker's stub still carries it. `flipped_ok`
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:296:    (a job already recorded as filled) accepts `Status: complete` in place of it. A linear match: prefix, suffix, then each fixed
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:298:    if flipped_ok and original.startswith(STUB_FIRST_LINE + "\n") and filled.startswith("Status: complete\n"):
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:299:        filled = STUB_FIRST_LINE + filled[len("Status: complete"):]
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:370:            elif not matches_stub(original, filled, flipped_ok=r["state"] == "filled"):
tests/skills/iteration_plan/test_worker_preflight.py:331:    (FILLED.replace("Status: incomplete", "Status: complete"), False),                       # only the checker flips the first line
tests/skills/iteration_plan/test_worker_preflight.py:345:    flipped = FILLED.replace("Status: incomplete", "Status: complete")
tests/skills/iteration_plan/test_worker_preflight.py:346:    assert workers.matches_stub(STUB, flipped, flipped_ok=True)
tests/skills/iteration_plan/test_worker_preflight.py:347:    assert not workers.matches_stub(STUB, FILLED.replace("Status: incomplete", "Status: finished"), flipped_ok=True)
tests/skills/iteration_plan/test_worker_preflight.py:348:    assert not workers.matches_stub(STUB.replace("Status: incomplete", "Status: other"), flipped, flipped_ok=True)
tests/skills/iteration_plan/test_worker_preflight.py:353:    box.write("cards/batch-01.md", FILLED.replace("Status: incomplete", "Status: complete"))
187:        raise state.StateError("E-ITER-RUN-NOT-FOUND", f"wave {wave} is not a worker wave ({', '.join(map(str, WORKER_WAVES))})", 2)
194:    state.check_install(run, state.install_hashes(state.SKILL_BASE, pre["agent"], pre["guard"], config_path))
218:        raise state.StateError("E-ITER-RUN-NOT-FOUND", f"{path} is outside the run folder", 2)
233:        raise state.StateError("E-ITER-RUN-NOT-FOUND", "the worker id may hold only letters, digits, dot, underscore and hyphen", 2)
235:        raise state.StateError("E-ITER-RUN-NOT-FOUND", "a worker needs at least one --stub", 2)
245:            raise state.StateError("E-ITER-RUN-NOT-FOUND", f"the stub {rel} does not exist: the driver writes every stub first", 2)
247:            raise state.StateError("E-ITER-RUN-NOT-FOUND", f"the stub {rel} was written after the wave started", 2)
250:            raise state.StateError("E-ITER-RUN-NOT-FOUND", f"the first line of {rel} is not '{STUB_FIRST_LINE}'", 2)
258:        raise state.StateError("E-ITER-RUN-NOT-FOUND", f"worker id {worker_id} already has a pointer file in this run", 2)
263:        raise state.StateError("E-ITER-RUN-NOT-FOUND", "a replacement worker needs its prompt written under a new file name", 2)
335:        state.check_install(run, state.install_hashes(state.SKILL_BASE, snap["agent"], snap["guard"], config_path))
338:            state.remove_wave_pointers(pointer_dir(home), run.id, wave)
353:            state.remove_wave_pointers(pointer_dir(home), run.id, wave)
354:        raise state.StateError("E-ITER-OVERWRITE-REFUSED", f"wave {wave}: a file changed outside the workers' stubs: " + ", ".join(changed + new), 4)
382:        state.remove_wave_pointers(pointer_dir(home), run.id, wave)
