b00d066d8f8bcc00f0a7b90dd2bd47190aec5471
family manifest-source-hashes
defect form: an input the build reads is missing from the manifest source_hashes
search: grep -n -E "source_hashes|summary_dir|issue_summary_file" tools/build_dataset.py tools/records.py tools/test_build_dataset.py
before:
tools/build_dataset.py:103:def snapshot_id(policy_line, source_hashes, interval_hash=None, registry_hash=None):
tools/build_dataset.py:105:    parts = [policy_line, *[f"{k}={v}" for k, v in sorted(source_hashes.items())],
tools/build_dataset.py:110:def run(root=visibility.ROOT, public_in=None, local_in=None, postprocess=None, summary_dir=".dev/issues",
tools/build_dataset.py:125:    repo_rows, source_hashes = [], {"survey.json": file_hash(survey_path)}
tools/build_dataset.py:127:        source_hashes["survey-local.json"] = file_hash(local_survey)
tools/build_dataset.py:133:                            summary_dir=summary_dir if repo == CHECKOUT_REPO else None)
tools/build_dataset.py:142:        source_hashes[f"raw/{repo}"] = tree_hash(folder)
tools/build_dataset.py:157:        "source_hashes": dict(sorted(source_hashes.items())), "transcript_interval_sha256": interval_hash,
tools/records.py:153:def build(repo, folder, survey_numbers, policy, summary_dir=None):
tools/records.py:174:        rec = build_record(repo, folder, issue, claimed_ids[number], merged, index, policy, summary_dir, ledger)
tools/records.py:190:def build_record(repo, folder, issue, claim_ids, merged, index, policy, summary_dir, ledger):
tools/records.py:270:    summary = cross_check_summary(summary_dir, number, hours)
tools/records.py:328:def cross_check_summary(summary_dir, number, hours):
tools/records.py:330:    if summary_dir is None:
tools/records.py:332:    path = Path(summary_dir) / str(number) / "issue-summary.md"
tools/records.py:338:    return {"differs": differs, "source": {"kind": "issue_summary_file", "locator": f".dev/issues/{number}/issue-summary.md",
tools/test_build_dataset.py:51:    return bd.run(root, summary_dir=None, **kw)
tools/test_build_dataset.py:71:    assert bd.tree_hash(folder) == build(root)["source_hashes"][f"raw/{REPO}"]
tools/test_build_dataset.py:106:    assert set(manifest["source_hashes"]) == {"survey.json", f"raw/{REPO}"}
tools/test_build_dataset.py:134:    base = dict(policy_line="aaa initial freeze", source_hashes={"survey.json": "s1", "raw/x": "r1"})
tools/test_build_dataset.py:143:    assert bd.snapshot_id(**{**base, "source_hashes": {"survey.json": "s1", "raw/x": "r2"}}) != one
tools/test_build_dataset.py:155:    ids = {bd.snapshot_id(m["policy_line"], m["source_hashes"], m["transcript_interval_sha256"], m["registry_sha256"])
tools/test_build_dataset.py:204:    out = bd.run(root, public_in=snapshot, local_in=root / "local" / "first", summary_dir=None)
coupled sites: manifest source_hashes, the snapshot_id inputs (manifest.source_hashes), test_the_manifest_holds..., records.cross_check_summary
after:
tools/build_dataset.py:103:def snapshot_id(policy_line, source_hashes, interval_hash=None, registry_hash=None):
tools/build_dataset.py:105:    parts = [policy_line, *[f"{k}={v}" for k, v in sorted(source_hashes.items())],
tools/build_dataset.py:110:def run(root=visibility.ROOT, public_in=None, local_in=None, postprocess=None, summary_dir=".dev/issues",
tools/build_dataset.py:125:    repo_rows, source_hashes = [], {"survey.json": file_hash(survey_path)}
tools/build_dataset.py:127:        source_hashes["survey-local.json"] = file_hash(local_survey)
tools/build_dataset.py:133:                            summary_dir=summary_dir if repo == CHECKOUT_REPO else None)
tools/build_dataset.py:142:        source_hashes[f"raw/{repo}"] = tree_hash(folder)
tools/build_dataset.py:144:                           for s in rec["sources"] if s["kind"] == "issue_summary_file")
tools/build_dataset.py:146:            source_hashes[f"issue-summaries/{repo}"] = sha256_bytes(("\n".join(summaries) + "\n").encode("utf-8"))
tools/build_dataset.py:161:        "source_hashes": dict(sorted(source_hashes.items())), "transcript_interval_sha256": interval_hash,
tools/records.py:153:def build(repo, folder, survey_numbers, policy, summary_dir=None):
tools/records.py:174:        rec = build_record(repo, folder, issue, claimed_ids[number], merged, index, policy, summary_dir, ledger)
tools/records.py:190:def build_record(repo, folder, issue, claim_ids, merged, index, policy, summary_dir, ledger):
tools/records.py:270:    summary = cross_check_summary(summary_dir, number, hours)
tools/records.py:328:def cross_check_summary(summary_dir, number, hours):
tools/records.py:330:    if summary_dir is None:
tools/records.py:332:    path = Path(summary_dir) / str(number) / "issue-summary.md"
tools/records.py:338:    return {"differs": differs, "source": {"kind": "issue_summary_file", "locator": f".dev/issues/{number}/issue-summary.md",
tools/test_build_dataset.py:51:    return bd.run(root, summary_dir=None, **kw)
tools/test_build_dataset.py:71:    assert bd.tree_hash(folder) == build(root)["source_hashes"][f"raw/{REPO}"]
tools/test_build_dataset.py:106:    assert set(manifest["source_hashes"]) == {"survey.json", f"raw/{REPO}"}
tools/test_build_dataset.py:111:def test_the_summary_files_a_record_cross_checks_are_in_the_source_hashes(tmp_path):
tools/test_build_dataset.py:117:    first = bd.run(root, summary_dir=summaries)
tools/test_build_dataset.py:119:    assert key in first["source_hashes"]
tools/test_build_dataset.py:121:    second = bd.run(root, summary_dir=summaries)
tools/test_build_dataset.py:122:    assert second["source_hashes"][key] != first["source_hashes"][key]
tools/test_build_dataset.py:123:    ids = [bd.snapshot_id(m["policy_line"], m["source_hashes"]) for m in (first, second)]
tools/test_build_dataset.py:125:    assert key not in build(root)["source_hashes"]  # no summary read, no entry
tools/test_build_dataset.py:151:    base = dict(policy_line="aaa initial freeze", source_hashes={"survey.json": "s1", "raw/x": "r1"})
tools/test_build_dataset.py:160:    assert bd.snapshot_id(**{**base, "source_hashes": {"survey.json": "s1", "raw/x": "r2"}}) != one
tools/test_build_dataset.py:172:    ids = {bd.snapshot_id(m["policy_line"], m["source_hashes"], m["transcript_interval_sha256"], m["registry_sha256"])
tools/test_build_dataset.py:221:    out = bd.run(root, public_in=snapshot, local_in=root / "local" / "first", summary_dir=None)
