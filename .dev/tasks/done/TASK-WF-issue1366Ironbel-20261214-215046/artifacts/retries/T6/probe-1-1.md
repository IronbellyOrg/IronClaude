1e7a202a5ac61d6f6f20ef34410f228116451320
family=test-coverage-gap defect=a pin asserts a token or script name is present somewhere in a whole file, so deleting the sentence it should pin still passes
command: grep -nE 'in _text\(|in mechanical_text|in text\b' -- tests/pr_submit/test_worktree_protocol.py
before:
  126:        "scripts/probe-merge.sh" in mechanical_text
  127:        and "scripts/finish-merge.sh" in mechanical_text
  129:    assert "scripts/collect-conflict-evidence.sh" in _text(INTENT)
coupled sites: tests/pr_submit/test_worktree_protocol.py test_each_script_start_sits_under_a_preamble_that_names_the_option (whole-file presence) and BINDING_TOKENS (SKILL.md section script names)
after:
(no hits)
