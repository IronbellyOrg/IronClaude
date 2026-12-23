2e6a76a0e02e1459a82d2df057e5a51c80a94ab2
A1 r1-1 F1.1 minor src/superclaude/skills/sc-issue-protocol/scripts/issue_allowed_files.py:198-204 ac=scope chk=n,n,n,n append writes through a temporary file and os.replace, so a summary with mode 644 comes out as mode 600; the bytes are unchanged and the AC is met (fix: copy the mode before os.replace)
