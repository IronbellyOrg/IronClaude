94c45195b0379d1e549050d6b6b7f62be18b2ec2
family safety-scan-join (from review r1-1, finding F1.1)
defect form: a multi-word forbidden phrase is matched against text built by joining the arguments with a newline
command: grep -n -E 'join\(|FORBIDDEN_TEXT' tests/skills/test_issue_prepare.py
before:
  48:FORBIDDEN_TEXT = (
  234:    text = "\n".join(argv)
  235:    for word in FORBIDDEN_TEXT:
  598:    joined = "\n".join(lines)
  646:    assert CANARY not in "\n".join(lines)
coupled sites: check_argv and FORBIDDEN_TEXT; lines 598 and 646 join output lines, not arguments, and need no change
after:
  48:FORBIDDEN_TEXT = (
  234:    text = " ".join(argv)  # one space, so a two-word phrase can match an argument list
  235:    for word in FORBIDDEN_TEXT:
  598:    joined = "\n".join(lines)
  646:    assert CANARY not in "\n".join(lines)
