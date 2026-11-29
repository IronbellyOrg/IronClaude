37f956714d33f61d16f58b34bd37cd954bd39e8c
A1 r1-1 F1.1 minor src/superclaude/cli/issue_pipeline/complete.py:510 ac=scope amiss:n,false:n,harm:n,constraint:n a direct Python caller passing an unhashable status (list or dict) gets TypeError instead of refused:bad_transition; the CLI always passes strings.
