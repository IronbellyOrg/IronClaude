5183a4024720f65bf05deea8da578dbc76defb1e
# family probe for review r1-1

## family check-order (F1.1)
defect form: a verb reads files of the run folder that a worker could have changed before it runs the end call and the foreign-change comparison, so a deleted or corrupt file stops with the wrong code and the end mode never runs.
command: grep -n -E '_run_file\(|_texts_desired\(|_prepared_record\(|_read_text\(|worker_step\(|_changed\(|_snapshot\(' src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py
before-output:
  1058:def _run_file(run_dir, name):
  1184:    facts = _run_file(run_dir, "facts.json")
  1185:    plan = _run_file(run_dir, "inputs/plan-projection.json")
  1623:    plan = _run_file(run_dir, "inputs/plan-projection.json")
  1624:    previous = _run_file(run_dir, "inputs/previous-projection.json")
  1702:    github = _run_file(run_dir, f"live/github-{number}.json")
  1703:    clickup = _run_file(run_dir, f"live/clickup-{number}.json")
  2158:    facts = _run_file(run_dir, "facts.json")
  2159:    plan = _run_file(run_dir, "inputs/plan-projection.json")
  2160:    previous = _run_file(run_dir, "inputs/previous-projection.json")
  2281:def _read_text(path):
  2288:def _texts_desired(run_dir):
  2289:    desired = _run_file(run_dir, "desired.json")
  2339:def _snapshot(run_dir, state_root, key):
  2360:def _changed(before, after):
  2386:def _prepared_record(run_dir):
  2388:    text = _read_text(run_dir / _PREPARED)
  2414:    facts = _run_file(run_dir, "facts.json")
  2415:    desired = _texts_desired(run_dir)
  2422:        before = _prepared_record(run_dir)
  2429:            or _read_text(run_dir / _STUB_COPY) != stub
  2440:            filled = _restore(_read_text(run_dir / _STUB), stub, keys)
  2474:    done = texts.worker_step(
  2505:            "snapshot": _snapshot(run_dir, state_root, key),
  2513:    text = _read_text(path)
  2564:    prepared = _prepared_record(run_dir)
  2565:    desired = _texts_desired(run_dir)
  2566:    plan = _run_file(run_dir, "inputs/plan-projection.json")
  2567:    stub = _read_text(run_dir / _STUB_COPY)
  2577:    ended = texts.worker_step(
  2593:    changed = _changed(prepared["snapshot"], _snapshot(run_dir, state_root, key))
  2606:    filled = _read_text(stub_path)
coupled sites: _texts_check (the reads before the end call), _texts_prepare (reads before the driver call: a refusal must leave no half-written files), _give_back, _block_run, refuse_if_blocked.
after-output:
after: 1058:def _run_file(run_dir, name):
after: 1184:    facts = _run_file(run_dir, "facts.json")
after: 1185:    plan = _run_file(run_dir, "inputs/plan-projection.json")
after: 1623:    plan = _run_file(run_dir, "inputs/plan-projection.json")
after: 1624:    previous = _run_file(run_dir, "inputs/previous-projection.json")
after: 1702:    github = _run_file(run_dir, f"live/github-{number}.json")
after: 1703:    clickup = _run_file(run_dir, f"live/clickup-{number}.json")
after: 2158:    facts = _run_file(run_dir, "facts.json")
after: 2159:    plan = _run_file(run_dir, "inputs/plan-projection.json")
after: 2160:    previous = _run_file(run_dir, "inputs/previous-projection.json")
after: 2281:def _read_text(path):
after: 2288:def _texts_desired(run_dir):
after: 2289:    desired = _run_file(run_dir, "desired.json")
after: 2339:def _snapshot(run_dir, state_root, key):
after: 2360:def _changed(before, after):
after: 2386:def _prepared_record(run_dir):
after: 2388:    text = _read_text(run_dir / _PREPARED)
after: 2414:    facts = _run_file(run_dir, "facts.json")
after: 2415:    desired = _texts_desired(run_dir)
after: 2422:        before = _prepared_record(run_dir)
after: 2429:            or _read_text(run_dir / _STUB_COPY) != stub
after: 2440:            filled = _restore(_read_text(run_dir / _STUB), stub, keys)
after: 2474:    done = texts.worker_step(
after: 2508:            "snapshot": _snapshot(run_dir, state_root, key),
after: 2516:    text = _read_text(path)
after: 2581:    prepared = _prepared_record(run_dir)
after: 2585:    if prepared.get("complete_sha256") == _digest(stub_path) and not _changed(
after: 2586:        prepared["snapshot"], _snapshot(run_dir, state_root, key)
after: 2593:        ended = texts.worker_step(
after: 2607:    changed = _changed(prepared["snapshot"], _snapshot(run_dir, state_root, key))
after: 2621:    desired = _texts_desired(run_dir)
after: 2622:    plan = _run_file(run_dir, "inputs/plan-projection.json")
after: 2623:    stub = _read_text(run_dir / _STUB_COPY)
after: 2627:    filled = _read_text(stub_path)
