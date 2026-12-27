49584f5b46d0fbb05ec89cd58031bdc6401c0f88
family=assert-scope
form: an assertion searches a whole file where the task names one paragraph of it
search: grep -n 'SKILL_MD.read_text' tests/skills/test_issue_estimate_claim_wiring.py
before:
141:    assert "and never a `name`" in SKILL_MD.read_text(encoding="utf-8")
204:        for ln in SKILL_MD.read_text(encoding="utf-8").splitlines()
234:    assert "(`spec-route:` stays as the worker wrote it)" not in SKILL_MD.read_text(
coupled: test_claim_mode_item_5_of_skill_md_names_step_4b (already picks the item 5 line)
after:
143:        for ln in SKILL_MD.read_text(encoding="utf-8").splitlines()
209:        for ln in SKILL_MD.read_text(encoding="utf-8").splitlines()
239:    assert "(`spec-route:` stays as the worker wrote it)" not in SKILL_MD.read_text(
