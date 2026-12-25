2f84f29fafb7873e43b9ef0fa8d17af32c28e5f2

## F24.1 judge-validation-order

Defect form: the two judges are checked on the 40 paraphrases inside `eval score`, after the scored model calls are spent, not before any scored call.

Command: `grep -n -E "judges|agreement\(|MIN_AGREE|def require" src/superclaude/cli/review/handoff/eval/cli.py src/superclaude/cli/review/handoff/eval/probes.py tests/review/test_review_handoff_eval_stages.py`

before:
```
src/superclaude/cli/review/handoff/eval/cli.py:407:def _judges(
src/superclaude/cli/review/handoff/eval/cli.py:415:    raise judge.JudgeError("no two judges of two classes are left for an arm")
src/superclaude/cli/review/handoff/eval/cli.py:420:    """Score every unscored run: the scorer, then the two judges on the why clauses.
src/superclaude/cli/review/handoff/eval/cli.py:442:                pair = _judges(barred, models, classes)
src/superclaude/cli/review/handoff/eval/cli.py:450:                checked = probes.read(study.folder).get("judges", {})
src/superclaude/cli/review/handoff/eval/cli.py:453:                    agreed = probes.agreement(
src/superclaude/cli/review/handoff/eval/cli.py:459:                        probes.read(study.folder) | {"judges": checked},
src/superclaude/cli/review/handoff/eval/cli.py:461:                if checked[name] < probes.MIN_AGREE:
src/superclaude/cli/review/handoff/eval/cli.py:464:                        f"judges {name} agreed on {checked[name]} of 40 probes",
src/superclaude/cli/review/handoff/eval/probes.py:30:MIN_AGREE = 38  # of the 40 paraphrase probes
src/superclaude/cli/review/handoff/eval/probes.py:53:def require(study_dir: Path) -> dict[str, Any]:
src/superclaude/cli/review/handoff/eval/probes.py:149:def agreement(
src/superclaude/cli/review/handoff/eval/probes.py:150:    judges: Sequence[str],
src/superclaude/cli/review/handoff/eval/probes.py:154:    """How many of the 40 probes the two judges label as built."""
src/superclaude/cli/review/handoff/eval/probes.py:158:        judges,
tests/review/test_review_handoff_eval_stages.py:35:    """Also answers the probes and the judges."""
tests/review/test_review_handoff_eval_stages.py:235:def test_judges_that_disagree_with_the_labels_stop_the_study(study):
tests/review/test_review_handoff_eval_stages.py:277:    assert set(study.probes()["judges"].values()) == {40}
```

Other lines with the same rule: the module docstring of probes.py (lines 3-6); `probes.require` (probes.py:53-60) does not ask for judges; merged-requirements.md 7.3 P; plan Task 24.

after:
```
src/superclaude/cli/review/handoff/eval/cli.py:195:def _judges(
src/superclaude/cli/review/handoff/eval/cli.py:203:    raise judge.JudgeError("no two judges of two classes are left for an arm")
src/superclaude/cli/review/handoff/eval/cli.py:217:def _check_judges(
src/superclaude/cli/review/handoff/eval/cli.py:230:                pair = _judges(barred, models, classes)
src/superclaude/cli/review/handoff/eval/cli.py:240:        n: probes.agreement(pair, ask, classes) for n, pair in sorted(pairs.items())
src/superclaude/cli/review/handoff/eval/cli.py:267:    body["judges"] = _check_judges(study, one, root, body["excluded"])
src/superclaude/cli/review/handoff/eval/cli.py:270:    for name, agreed in body["judges"].items():
src/superclaude/cli/review/handoff/eval/cli.py:271:        if agreed < probes.MIN_AGREE:
src/superclaude/cli/review/handoff/eval/cli.py:272:            probes.stop(study.folder, f"judges {name} agreed on {agreed} of 40 probes")
src/superclaude/cli/review/handoff/eval/cli.py:463:    """Score every unscored run: the scorer, then the two judges on the why clauses.
src/superclaude/cli/review/handoff/eval/cli.py:483:                pair = _judges(barred, models, classes)
src/superclaude/cli/review/handoff/eval/cli.py:485:                if name not in probed["judges"]:
src/superclaude/cli/review/handoff/eval/cli.py:486:                    raise judge.JudgeError(f"judges {name} were not checked in Stage 0")
src/superclaude/cli/review/handoff/eval/probes.py:30:MIN_AGREE = 38  # of the 40 paraphrase probes
src/superclaude/cli/review/handoff/eval/probes.py:53:def require(study_dir: Path) -> dict[str, Any]:
src/superclaude/cli/review/handoff/eval/probes.py:58:    judges = body.get("judges") or {}
src/superclaude/cli/review/handoff/eval/probes.py:59:    checked = judges and min(judges.values()) >= MIN_AGREE
src/superclaude/cli/review/handoff/eval/probes.py:151:def agreement(
src/superclaude/cli/review/handoff/eval/probes.py:152:    judges: Sequence[str],
src/superclaude/cli/review/handoff/eval/probes.py:156:    """How many of the 40 probes the two judges label as built."""
src/superclaude/cli/review/handoff/eval/probes.py:160:        judges,
tests/review/test_review_handoff_eval_stages.py:38:def quick_judges(monkeypatch):
tests/review/test_review_handoff_eval_stages.py:45:    """Also answers the probes and the judges."""
tests/review/test_review_handoff_eval_stages.py:246:def test_judges_that_disagree_with_the_labels_stop_the_study(study, monkeypatch):
tests/review/test_review_handoff_eval_stages.py:258:def test_the_judges_are_checked_in_stage_0_before_any_scored_call(study, monkeypatch):
tests/review/test_review_handoff_eval_stages.py:263:    assert body["judges"] and set(body["judges"].values()) == {40}
tests/review/test_review_handoff_eval_stages.py:265:    probes.write(study.folder, {k: v for k, v in body.items() if k != "judges"})
tests/review/test_review_handoff_eval_stages.py:268:    probes.write(study.folder, body | {"judges": {"a+b": 37}})
tests/review/test_review_handoff_eval_stages.py:273:    probes.write(study.folder, body | {"judges": {"a+b": 40}})
tests/review/test_review_handoff_eval_stages.py:284:    """Seconds by which the clock that judges lateness runs ahead."""
tests/review/test_review_handoff_eval_stages.py:387:    assert set(study.probes()["judges"].values()) == {40}
```

## F24.2 stage-replay

Defect form: a later stage replays the source run's raw replies through `accept` (judged again by the current clock; no reply for a chunk settled without a call) instead of reusing its settled summaries, states and draft.

Command: `grep -n -E "source\b|source\[|source=|replies|_keep|held\b" src/superclaude/cli/review/handoff/eval/runner.py src/superclaude/cli/review/handoff/eval/cli.py`

before:
```
src/superclaude/cli/review/handoff/eval/runner.py:17:replies of an earlier run from ``source`` in place of new calls.
src/superclaude/cli/review/handoff/eval/runner.py:116:    source: Path | None = None  # the folder of the run whose replies are reused
src/superclaude/cli/review/handoff/eval/runner.py:179:        source: Path | None = None,
src/superclaude/cli/review/handoff/eval/runner.py:204:            arm, case_id, repeat, label, folder, root, guard, seam, source, until
src/superclaude/cli/review/handoff/eval/runner.py:479:            held = unit.source and unit.source / "replies" / f"{name}.txt"
src/superclaude/cli/review/handoff/eval/runner.py:480:            if job.role != "reviewer" and held and held.is_file():
src/superclaude/cli/review/handoff/eval/runner.py:481:                reply = held.read_text(encoding="utf-8")
src/superclaude/cli/review/handoff/eval/runner.py:482:                self._keep(unit, job, reply)
src/superclaude/cli/review/handoff/eval/runner.py:483:                yield job, reply, {"call_id": f"{unit.label}-held-{name}"}
src/superclaude/cli/review/handoff/eval/runner.py:484:            elif unit.source and job.role == "chunk":
src/superclaude/cli/review/handoff/eval/runner.py:485:                raise RunnerError("the source run holds no reply for a chunk")
src/superclaude/cli/review/handoff/eval/runner.py:495:                    self._keep(unit, futures[future], reply)
src/superclaude/cli/review/handoff/eval/runner.py:500:    def _keep(self, unit: _Unit, job: _Job, reply: str) -> None:
src/superclaude/cli/review/handoff/eval/runner.py:503:            path = unit.folder / "replies" / f"{job.subject}-{job.attempt}.txt"
src/superclaude/cli/review/handoff/eval/runner.py:599:        held = [
src/superclaude/cli/review/handoff/eval/runner.py:609:        for index, path in enumerate(held):
src/superclaude/cli/review/handoff/eval/runner.py:614:        return bool(held)
src/superclaude/cli/review/handoff/eval/cli.py:273:def _source(
src/superclaude/cli/review/handoff/eval/cli.py:276:    """The runs whose replies a stage reuses: Stage B the chunk summaries of the
src/superclaude/cli/review/handoff/eval/cli.py:331:    source = (
src/superclaude/cli/review/handoff/eval/cli.py:332:        _source(study, stage, summarizer, assembler) if stage in ("B", "C") else None
src/superclaude/cli/review/handoff/eval/cli.py:334:    if source == {}:
src/superclaude/cli/review/handoff/eval/cli.py:354:            if source is not None and (case_id, repeat) not in source:
src/superclaude/cli/review/handoff/eval/cli.py:363:                source=None if source is None else source[case_id, repeat],
src/superclaude/cli/review/handoff/eval/cli.py:374:            "skipped_no_source": skipped,
```

The reused Stage B draft-1 in Stage C goes through the same replay (runner.py:479-483), so it has the same fault. Other lines with the same rule: engine.py `_exclusion` needs the assembler attempt of a reviewed draft; merged-requirements.md 7.5 (Stage B "frozen ... and reused", Stage C "the same draft-1 for every arm").

after:
```
src/superclaude/cli/review/handoff/eval/runner.py:18:(``source``). Nothing is judged a second time.
src/superclaude/cli/review/handoff/eval/runner.py:122:    source: Path | None = None  # the core run folder that is reused
src/superclaude/cli/review/handoff/eval/runner.py:185:        source: Path | None = None,
src/superclaude/cli/review/handoff/eval/runner.py:210:            arm, case_id, repeat, label, folder, root, guard, seam, source, until
src/superclaude/cli/review/handoff/eval/runner.py:358:        if unit.source:
src/superclaude/cli/review/handoff/eval/runner.py:384:        """Take over what the source run settled: its chunk summaries and states
src/superclaude/cli/review/handoff/eval/runner.py:387:        state, old = load(unit.run_dir), load(unit.source)
src/superclaude/cli/review/handoff/eval/runner.py:390:            raise RunnerError("the source run cut the case differently")
src/superclaude/cli/review/handoff/eval/runner.py:394:            text = (unit.source / name).read_text(encoding="utf-8")
src/superclaude/cli/review/handoff/eval/runner.py:403:        draft = unit.source / "draft-1.md"
src/superclaude/cli/review/handoff/eval/runner.py:620:        held = [
src/superclaude/cli/review/handoff/eval/runner.py:630:        for index, path in enumerate(held):
src/superclaude/cli/review/handoff/eval/runner.py:635:        return bool(held)
src/superclaude/cli/review/handoff/eval/cli.py:327:def _source(
src/superclaude/cli/review/handoff/eval/cli.py:385:    source = (
src/superclaude/cli/review/handoff/eval/cli.py:386:        _source(study, stage, summarizer, assembler) if stage in ("B", "C") else None
src/superclaude/cli/review/handoff/eval/cli.py:388:    if source == {}:
src/superclaude/cli/review/handoff/eval/cli.py:408:            if source is not None and (case_id, repeat) not in source:
src/superclaude/cli/review/handoff/eval/cli.py:417:                source=None if source is None else source[case_id, repeat],
src/superclaude/cli/review/handoff/eval/cli.py:428:            "skipped_no_source": skipped,
```

## F24.3 frozen-scorer

Defect form: two scoring rules (Stage A map recall; a run with no published document scores 0) live in stagep.py, which the freeze records but never compares.

Command: `grep -n -E "_map_recall|_outputs|frozen scorer|DEGRADED|score_record|score\.py" src/superclaude/cli/review/handoff/eval/stagep.py src/superclaude/cli/review/handoff/eval/score.py src/superclaude/cli/review/handoff/eval/freeze.py`

before:
```
src/superclaude/cli/review/handoff/eval/stagep.py:4:``score_run`` fills the score of one record with the frozen scorer; the caller has run
src/superclaude/cli/review/handoff/eval/stagep.py:42:def _outputs(run_dir: Path) -> list[str]:
src/superclaude/cli/review/handoff/eval/stagep.py:52:def _map_recall(record: Mapping[str, Any], key: Mapping[str, Any]) -> score.Score:
src/superclaude/cli/review/handoff/eval/stagep.py:75:    leaked = score.canary_hits(key["canaries"], _outputs(run_dir))
src/superclaude/cli/review/handoff/eval/stagep.py:87:    A valid run that published no document (DEGRADED) is scored as an empty one, so
src/superclaude/cli/review/handoff/eval/stagep.py:95:            result = _map_recall(record, json.loads(key_path.read_text("utf-8")))
src/superclaude/cli/review/handoff/eval/stagep.py:103:                outputs=_outputs(Path(record["run_dir"])),
src/superclaude/cli/review/handoff/eval/freeze.py:54:    "score.py": f"{_HANDOFF}/eval/score.py",
```

Other lines with the same rule: freeze.py:61-64 (stagep.py is in LAUNCHERS, never compared); score.py module docstring ("It reads no file but that key").

after:
```
src/superclaude/cli/review/handoff/eval/stagep.py:4:``score_run`` fills the score of one record with the frozen scorer; the caller has run
src/superclaude/cli/review/handoff/eval/stagep.py:44:    Every scoring rule is in ``score.py``, which the freeze compares."""
src/superclaude/cli/review/handoff/eval/stagep.py:48:    result = score.score_record(record, key_path)
src/superclaude/cli/review/handoff/eval/score.py:6:reads no file but that key. ``score_record`` scores one run record and also reads the
src/superclaude/cli/review/handoff/eval/score.py:239:def _outputs(run_dir: Path) -> list[str]:
src/superclaude/cli/review/handoff/eval/score.py:249:def _map_recall(record: Mapping[str, Any], key: Mapping[str, Any]) -> Score:
src/superclaude/cli/review/handoff/eval/score.py:270:    leaked = canary_hits(key["canaries"], _outputs(run_dir))
src/superclaude/cli/review/handoff/eval/score.py:279:def score_record(record: Mapping[str, Any], key_path: Path) -> Score:
src/superclaude/cli/review/handoff/eval/score.py:281:    A valid run that published no document (DEGRADED) is scored as an empty one, so it
src/superclaude/cli/review/handoff/eval/score.py:285:            return _map_recall(record, json.loads(key_path.read_text("utf-8")))
src/superclaude/cli/review/handoff/eval/score.py:292:            outputs=_outputs(Path(record["run_dir"])),
src/superclaude/cli/review/handoff/eval/freeze.py:54:    "score.py": f"{_HANDOFF}/eval/score.py",
```
