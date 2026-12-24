5901665934defed56b343be2430f318361cfaa84 tree=5a043e3b23de82249ed796d62334bfc02a724d32
T26.AC1 met: `tests/review/decide/test_shadow_tally.py:93`, `tests/review/decide/test_shadow_tally.py:114`
T26.AC2 met: `tests/review/decide/test_shadow_tally.py:130`
T26.AC3 met: `tests/review/decide/test_shadow_tally.py:178`
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/invoke/shadow.py:71 anchor="a malformed or newer-version line is skipped and counted" chk=n,n,n,y family=malformed-line-skip fix=skip a bad date or depth name, and replace a bad byte first=A1 origin=new: some damaged lines stop the whole tally.
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/invoke/shadow.py:82 anchor="reads each with `git show <ref>:<path>`" chk=n,n,n,y family=quoted-path-dropped fix=read the names with -z first=A1 origin=new: a file with a non-ASCII name is left out without a word.
