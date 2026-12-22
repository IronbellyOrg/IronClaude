d3166e8faaf4175fd641ee305a3e3a31f5864035 tree=none
Review 1 (A1) of T1, reviewer reflect-reviewer (sonnet class), verbatim marks:
T1.AC1 met base-gate-summary.md:8-10,26,31-32
T1.AC2 met base-gate-summary.md:31-32 and base-constants.md:1-3
T1.AC3 met base-constants.md:5,7,11-15
T1.AC4 met base-copy.md:5-11,27
T1.AC5 met base-gate-summary.md:22
F1.1 sev=blocking trigger=B4 ac=scope at=artifacts/base-copy.md:3-11 anchor="extract a clean copy of the branch head with `git archive HEAD` into a temporary directory" chk=n,n,n,y family=base-copy-method fix=build the copy from the content of HEAD, record the guard refusal as evidence, say the copy is built once before any edit covers="extract a clean copy of the branch head with `git archive HEAD`" first=start origin=unknown: the recipe was `git ls-files -z | tar ...`, which copies working-tree files, not the content of HEAD; the claim that `git archive` was refused had no evidence row.
F1.2 sev=note trigger=none ac=T1.AC3 at=artifacts/base-constants.md:5-15 anchor="each with the command that produced it" chk=n,n,n,n family=constants-command-note fix=none needed: one shared command prints all five values and no per-row command column exists. Form only.
