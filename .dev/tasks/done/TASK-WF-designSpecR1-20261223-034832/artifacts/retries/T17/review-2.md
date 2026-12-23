30a27e6a38728796d7a4d0d6f27dc869807c1657 tree=c1637d999db13ed787cee5e80b991b172e60b611

F1.1 resolved
F1.2 resolved

T17.AC1 met: `tests/skills/test_raw_output_spool_wording.py:20`, `tests/skills/test_raw_output_spool_wording.py:30`, `tests/skills/test_raw_output_spool_wording.py:79`, `tests/skills/test_raw_output_spool_wording.py:94`
T17.AC2 met: `.claude/skills/sc-auggie-review-protocol/SKILL.md:171`
T17.AC3 met: `src/superclaude/skills/sc-troubleshoot-protocol/SKILL.md:197`

F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:185 anchor=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:187 chk=n,y,n,n family=exit-code-lost fix=End the command block with `echo "auggie exit code: $code"`, and add a test where the stand-in `auggie` exits non-zero first=A2 origin=fix-induced: The block saves the exit code in `$code` but never prints it. The command call ends with the status of the last `capture`, which is 0 when the save works, and shell variables do not carry over to the next call. A failed Auggie call therefore looks successful.
F2.2 sev=blocking trigger=B3 ac=scope at=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:190 anchor=src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:184 chk=n,y,y,n family=unsanitized-temp-left fix=Have the block print the two temporary file paths, and have the fallback delete those printed paths instead of `"$raw"` and `"$err"`; add a test for the case where `capture` fails first=A2 origin=fix-induced: The fallback says to run `rm -f -- "$raw" "$err"` "in the same shell". The `capture` error only shows after the block has finished, when that shell's variables are gone. A later `rm -f -- "" ""` succeeds and deletes nothing. The unredacted reply and error output then stay in the output folder, by default under `.dev/reviews/`, so a secret in them could be committed.
