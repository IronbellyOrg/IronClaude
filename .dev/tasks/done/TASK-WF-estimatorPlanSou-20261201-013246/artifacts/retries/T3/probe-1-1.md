dc6f2c381e266b4b01ec6cbc0fb05c7f48f01f3c
family split-scope
defect form: a test case of the old test_classify_paths.py that calls neither rebuild nor per_claim stays under .dev/estimation/tools instead of moving to tests/estimate.
command: grep -nE '^def test_|per_claim\.|rebuild\.' .dev/estimation/tools/test_classify_paths.py
before-output:
29:def test_launch_level_and_chain_row_follow_the_skill_rules():
30:    level = per_claim.launch_level
40:    assert per_claim.chain_row("Feature", "medium") == "Feature, medium" and per_claim.chain_row("Bug", "complex") == "Bug, complex"
41:    assert per_claim.chain_row("Feature", "not-complex").startswith("Feature, simple or medium")
42:    assert per_claim.chain_row("Task", "simple").startswith("no row")
45:def test_a_difference_is_complex_against_complex_and_simple_or_medium_against_not_complex():
46:    assert not per_claim.differs("complex", "complex") and not per_claim.differs("simple", "not-complex")
47:    assert not per_claim.differs("medium", "not-complex")
48:    assert per_claim.differs("medium", "complex") and per_claim.differs("complex", "not-complex")
51:def test_the_rebuild_gives_every_record_subsystems_and_the_per_claim_file_flags_a_difference(tmp_path):
53:    sid = rebuild.rebuild(first, root, summary_dir=None)
56:    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
64:def test_the_committed_file_holds_no_per_claim_row_of_a_non_public_repository_and_the_local_file_does(tmp_path):
66:    sid = rebuild.rebuild(first, root, summary_dir=None)
72:    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
83:def test_the_local_per_claim_file_is_ignored_by_git():
92:def test_the_live_committed_per_claim_file_names_no_non_public_claim():
108:def test_the_per_claim_writer_refuses_a_snapshot_built_with_another_registry(tmp_path):
110:    sid = rebuild.rebuild(first, root, summary_dir=None)
112:    with pytest.raises(per_claim.PerClaimError):
113:        per_claim.generate(root, sid, skill_dir(tmp_path))
118:def test_per_claim_reports_the_skill_as_unreadable_when_its_files_are_missing(tmp_path):
120:    sid = rebuild.rebuild(first, root, summary_dir=None)
121:    committed, _ = per_claim.generate(root, sid, tmp_path / "nowhere")
125:def test_the_flag_labels_of_the_issue_reach_the_record_and_the_per_claim_file(tmp_path):
127:    sid = rebuild.rebuild(first, root, summary_dir=None)
130:    text = per_claim.generate(root, sid, skill_dir(tmp_path))[0].read_text()
coupled sites: the import block of .dev/estimation/tools/test_classify_paths.py (ESTIMATION, live_snapshot, subprocess serve only the two cases) and tests/estimate/test_classify_paths.py (needs subprocess for the moved git check-ignore case).
after:
23:def test_launch_level_and_chain_row_follow_the_skill_rules():
24:    level = per_claim.launch_level
34:    assert per_claim.chain_row("Feature", "medium") == "Feature, medium" and per_claim.chain_row("Bug", "complex") == "Bug, complex"
35:    assert per_claim.chain_row("Feature", "not-complex").startswith("Feature, simple or medium")
36:    assert per_claim.chain_row("Task", "simple").startswith("no row")
39:def test_a_difference_is_complex_against_complex_and_simple_or_medium_against_not_complex():
40:    assert not per_claim.differs("complex", "complex") and not per_claim.differs("simple", "not-complex")
41:    assert not per_claim.differs("medium", "not-complex")
42:    assert per_claim.differs("medium", "complex") and per_claim.differs("complex", "not-complex")
45:def test_the_rebuild_gives_every_record_subsystems_and_the_per_claim_file_flags_a_difference(tmp_path):
47:    sid = rebuild.rebuild(first, root, summary_dir=None)
50:    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
58:def test_the_committed_file_holds_no_per_claim_row_of_a_non_public_repository_and_the_local_file_does(tmp_path):
60:    sid = rebuild.rebuild(first, root, summary_dir=None)
66:    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
77:def test_the_per_claim_writer_refuses_a_snapshot_built_with_another_registry(tmp_path):
79:    sid = rebuild.rebuild(first, root, summary_dir=None)
81:    with pytest.raises(per_claim.PerClaimError):
82:        per_claim.generate(root, sid, skill_dir(tmp_path))
87:def test_per_claim_reports_the_skill_as_unreadable_when_its_files_are_missing(tmp_path):
89:    sid = rebuild.rebuild(first, root, summary_dir=None)
90:    committed, _ = per_claim.generate(root, sid, tmp_path / "nowhere")
94:def test_the_flag_labels_of_the_issue_reach_the_record_and_the_per_claim_file(tmp_path):
96:    sid = rebuild.rebuild(first, root, summary_dir=None)
99:    text = per_claim.generate(root, sid, skill_dir(tmp_path))[0].read_text()
