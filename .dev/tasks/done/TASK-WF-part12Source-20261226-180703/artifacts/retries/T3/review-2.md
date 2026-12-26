start=dad3572f0d7d0df68a7fba42a07197ee19940e98 tree=e99a6f8233a956129f1c0d7d24670f19049e0315 review=r2-1
F1.1 resolved
T3.AC1 unmet (F2.1) CHANGELOG.md:19
T3.AC2 met CHANGELOG.md:16
F2.1 sev=blocking trigger=B2 ac=T3.AC1 at=CHANGELOG.md:19 anchor=src/superclaude/cli/install_mcp.py:707 chk=y,y,n,n family=changelog-known-limit fix=Write "or when it is typed in place of the version of a package the installer knows, starts with a digit and is made only of letters, digits, `.`, `+` and `-`", and make the same change in the docstring at src/superclaude/cli/install_mcp.py:740-741. covers="the two part 12 bullets match what Task 1 and Task 2 built" first=A2 origin=fix-induced: The known limit says a short key typed in place of a known package's version is still shown when it starts with a digit, but the code also requires that it hold only letters, digits, `.`, `+` and `-`, so `tavily-mcp@1_abc` prints as `***`. The error overstates what is exposed; it hides no case where a key is shown.
review r3-1 (tree 8b0df7d8bd911140d6384c8547563937a6fcabc4), passing:
F1.1 resolved
F2.1 resolved
