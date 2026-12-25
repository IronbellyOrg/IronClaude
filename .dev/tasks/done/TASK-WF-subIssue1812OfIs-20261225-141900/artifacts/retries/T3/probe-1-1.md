8b65ebb98b3557c5fbeb72db88f6060d8a437abb
family: coverage-guard
defect form: the coverage test lists a setting as unable to differ from its default although the job schema allows another value, so a setting that resume drops is hidden
command: grep -n -e 'target.kind' -e '_CANNOT_DIFFER' -e '"kind": "file"' tests/swarm/test_resume_context.py
before:
1436:_CANNOT_DIFFER = {
1437:    "target.kind": (
1516:            "kind": "file",
1561:    assert same_as_default == set(_CANNOT_DIFFER)
1564:    assert all(_CANNOT_DIFFER.values()) and all(_NOT_RESTORED.values())
coupled sites: tests/swarm/test_resume_context.py _NOT_RESTORED (the list target.kind moves to); _coverage_spec (the value that must become non-default)
after:
1438:_CANNOT_DIFFER: dict[str, str] = {}  # none today: every setting can differ
1448:    "target.kind": (
1449:        "the record does not save the target kind and the first checks ignore "
1562:    assert same_as_default == set(_CANNOT_DIFFER)
1567:    assert all(_CANNOT_DIFFER.values()) and all(_NOT_RESTORED.values())
family: manifest-bytes
defect form: a new test calls resume_mode on the job record without asserting that the bytes of manifest.json are unchanged
command: grep -n -e 'resume_mode(' -e 'read_bytes() == before' -e '_resume_settings_job(' tests/swarm/test_resume_context.py
before (lines after 1170, the tests this task added):
1292:def _resume_settings_job(output: Path) -> dict:
1300:    assert (output / "manifest.json").read_bytes() == before
1306:    job = preflight_mod.resume_mode(output / "manifest.json")
1313:    resumed = _resume_settings_job(output)
1333:    resumed = _resume_settings_job(output)
1341:    job = preflight_mod.resume_mode(output / "manifest.json")
1343:    assert (output / "manifest.json").read_bytes() == before
1351:    job = preflight_mod.resume_mode(output / "manifest.json")
1353:    assert (output / "manifest.json").read_bytes() == before
1364:    job = preflight_mod.resume_mode(path)
1366:    assert path.read_bytes() == before
1389:    job = preflight_mod.resume_mode(output / "manifest.json")
1393:    assert (output / "manifest.json").read_bytes() == before
1416:    ordinary = preflight_mod.resume_mode(output / "manifest.json")
1419:    relensed = preflight_mod.resume_mode(output / "manifest.json", force_relens=True)
1431:    assert (output / "manifest.json").read_bytes() == before
1562:    resumed = preflight_mod.resume_mode(tmp_path / "out" / "manifest.json")
1575:    _resume_settings_job(output)
coupled sites: line 1562 (the flagged call, no check); line 1306 (resume_mode before the checked resume, no check of its own); line 1416 (the ordinary resume runs before the bytes are read at 1418)
after:
1292:def _resume_settings_job(output: Path) -> dict:
1300:    assert (output / "manifest.json").read_bytes() == before
1307:    job = preflight_mod.resume_mode(output / "manifest.json")
1308:    assert (output / "manifest.json").read_bytes() == before
1315:    resumed = _resume_settings_job(output)
1335:    resumed = _resume_settings_job(output)
1343:    job = preflight_mod.resume_mode(output / "manifest.json")
1345:    assert (output / "manifest.json").read_bytes() == before
1353:    job = preflight_mod.resume_mode(output / "manifest.json")
1355:    assert (output / "manifest.json").read_bytes() == before
1366:    job = preflight_mod.resume_mode(path)
1368:    assert path.read_bytes() == before
1391:    job = preflight_mod.resume_mode(output / "manifest.json")
1395:    assert (output / "manifest.json").read_bytes() == before
1419:    ordinary = preflight_mod.resume_mode(output / "manifest.json")
1421:    relensed = preflight_mod.resume_mode(output / "manifest.json", force_relens=True)
1433:    assert (output / "manifest.json").read_bytes() == before
1564:    resumed = preflight_mod.resume_mode(tmp_path / "out" / "manifest.json")
1565:    assert (tmp_path / "out" / "manifest.json").read_bytes() == before
1578:    _resume_settings_job(output)
