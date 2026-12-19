2ccb0e3cdde82c3fc85284b63a91a904542641a6
family=retarget-derive
defect: a kept test that edited refs/read.md or refs/derive.md is retargeted to a file other than refs/intake.md, or a kept scan lost its only negative test
command: grep -nE -e "refs/texts\.md|has_its_headings|Steps table equals|outside the table" tests/skills/test_iteration_clickup_protocol.py
before:
168:# -- the checkers: ... and the Steps table equals the Files table ---
250:    assert seen <= set(codes), f"a code outside the table: ..."
465:def test_skill_md_has_its_headings_once_each_and_in_order
806:        ("refs/texts.md", "Then open `rollover.md` and check it."),
866,868,869: refs/texts.md rows of the planning-name test (original rows, not retargets)
coupled sites: lines 168, 465, 582-583, 806
after:
168:# -- the checkers: the Files table equals the folder ---
250: unchanged
465:def test_skill_md_has_its_three_required_headings
585:    with pytest.raises(AssertionError, match="outside the table"):
806 now refs/intake.md
