f0310a137e31e0370f232c6cac724f0744b1cae3
family case8-arg-refusal (from review r1-1, finding F1.1)
defect form: a section 8 case 1-9 behaviour of the helper has no test in the file
command: grep -n -E 'implement|in-progress|in-review|done' tests/skills/test_issue_prepare.py
before:
coupled sites: the parametrized tests at the end of the file; the helper refusal at issue_prepare.py validate()
after:
  420:@pytest.mark.parametrize("word", ["implement", "in-progress", "in-review", "done"])
