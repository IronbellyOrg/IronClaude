cb5d5d103b9e3d995bc4c2aef55427008ea76956
family negative-witness-fails-unfixed (from review r1-1, F1.1)
defect form: a test listed among the unread cases that must pass on the unfixed code asserts an outcome that only the fixed code gives (unread_ids equal to exactly one row)
command: grep -nE 'orca:g0|outside root|== \["orca:' tests/coord_watch/test_observation.py
before:
98:    assert sorted(obs.rows) == ["orca:d1", "transcript:s1"]
202:    assert [r.row_id for r in obs.rows.values() if r.unread] == ["orca:d1"]
292:    assert [r.row_id for r in obs.rows.values() if r.decision] == ["orca:d1"]
409:    assert unread_ids(obs) == ["orca:d1"]
416:        "outside root",
427:    assert unread_ids(obs) == ["orca:d1"]
434:        "outside root",
449:    assert unread_ids(obs) == ["orca:d1"]
459:            src["unscanned"] = "outside root"
463:    assert unread_ids(obs) == ["orca:g0"]
472:    assert unread_ids(obs) == ["orca:d1"]
487:    assert unread_ids(obs) == ["orca:d1"]
505:    assert unread_ids(obs) == ["orca:d1"]
514:    assert unread_ids(obs) == ["orca:d1"]
524:    assert unread_ids(obs) == ["orca:d1"]
coupled sites: every test of the settled-row section that builds on live_shaped(); the equality asserts on unread_ids in that section
family lifecycle-matrix-incomplete (from review r1-1, F1.2)
defect form: the lifecycle matrix covers only some of the read inputs it is meant to apply to
command: grep -nE 'lifecycle|settled\(' tests/coord_watch/test_observation.py
before:
51:    lifecycle=None,
55:    if lifecycle is not None:  # None leaves the key out: a payload with no lifecycle
56:        dims["lifecycle"] = lifecycle
298:# contract gap of a removed worktree for ever, so neither can ever be read again. For a row whose lifecycle
309:def settled(row_id, *, notes=(), **kw):
310:    return row(row_id, notes=notes, lifecycle="settled", **kw)
318:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE]), row("orca:d2")]
327:    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE])]
337:        settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE, NOTE_CONTRACT_UNREADABLE])
350:        settled(
368:    rows = [settled(f"orca:g{n}", notes=[NOTE_CONTRACT_UNREADABLE]) for n in range(11)]
370:        settled("orca:x1", notes=[NOTE_EXITED_UNREADABLE]),
371:        settled(
378:        row("orca:w1", lifecycle="running"),
395:@pytest.mark.parametrize("lifecycle", ["running", "unknown", None, 5, "Settled"])
397:def test_a_row_whose_lifecycle_is_not_exactly_settled_stays_unread(
398:    tmp_path, lifecycle, case
404:    rows = [row("orca:d1", notes=notes, lifecycle=lifecycle)]
422:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
443:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
468:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
483:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
501:    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE, other])]
510:    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE + ": extra"])]
519:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
539:    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE])]
coupled sites: the parametrization of test_a_row_whose_lifecycle_is_not_exactly_settled_stays_unread; the settled() helper
after: (re-run after the fix pass)
negative-witness-fails-unfixed:
98:    assert sorted(obs.rows) == ["orca:d1", "transcript:s1"]
202:    assert [r.row_id for r in obs.rows.values() if r.unread] == ["orca:d1"]
292:    assert [r.row_id for r in obs.rows.values() if r.decision] == ["orca:d1"]
419:    assert unread_ids(obs) == ["orca:d1"]
441:        "outside root",
452:    assert unread_ids(obs) == ["orca:d1"]
459:        "outside root",
474:    assert unread_ids(obs) == ["orca:d1"]
484:            src["unscanned"] = "outside root"
488:    assert "orca:g0" in unread_ids(
499:    assert unread_ids(obs) == ["orca:d1"]
514:    assert unread_ids(obs) == ["orca:d1"]
532:    assert unread_ids(obs) == ["orca:d1"]
541:    assert unread_ids(obs) == ["orca:d1"]
551:    assert unread_ids(obs) == ["orca:d1"]
lifecycle-matrix-incomplete:
51:    lifecycle=None,
55:    if lifecycle is not None:  # None leaves the key out: a payload with no lifecycle
56:        dims["lifecycle"] = lifecycle
298:# contract gap of a removed worktree for ever, so neither can ever be read again. For a row whose lifecycle
309:def settled(row_id, *, notes=(), **kw):
310:    return row(row_id, notes=notes, lifecycle="settled", **kw)
318:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE]), row("orca:d2")]
327:    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE])]
337:        settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE, NOTE_CONTRACT_UNREADABLE])
350:        settled(
368:    rows = [settled(f"orca:g{n}", notes=[NOTE_CONTRACT_UNREADABLE]) for n in range(11)]
370:        settled("orca:x1", notes=[NOTE_EXITED_UNREADABLE]),
371:        settled(
378:        row("orca:w1", lifecycle="running"),
408:@pytest.mark.parametrize("lifecycle", ["running", "unknown", None, 5, "Settled"])
410:def test_a_row_whose_lifecycle_is_not_exactly_settled_stays_unread(
411:    tmp_path, lifecycle, case
414:    rows = [row("orca:d1", notes=notes, lifecycle=lifecycle, **kw)]
423:@pytest.mark.parametrize("lifecycle", ["running", "unknown", "Settled"])
424:def test_a_live_shaped_payload_without_a_settled_lifecycle_is_not_complete(
425:    tmp_path, lifecycle
429:        each["detail"]["dimensions"]["lifecycle"] = lifecycle
447:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
468:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
495:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
510:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
528:    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE, other])]
537:    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE + ": extra"])]
546:    rows = [settled("orca:d1", notes=[NOTE_CONTRACT_UNREADABLE])]
566:    rows = [settled("orca:d1", notes=[NOTE_EXITED_UNREADABLE])]
