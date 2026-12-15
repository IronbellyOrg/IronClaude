428deddc0a056a6af36de1321d3c9b7f3532879a tree=57db551a9d7b1076435be8fb0b682502e34b7c5f
T11.AC1 met see the review of the first pass
T11.AC2 met see the review of the first pass
T11.AC3 met see the review of the first pass
T11.AC4 met see the review of the first pass
F1.1 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md:34 anchor=docs/testing/release/XC-cross-cutting.md:236 chk=n,y,n,n family=a5-parts fix=none needed after Task 15 first=start origin=new: helpers.md says parts 2 and 3 of safety row A5 while the step file has only parts 1 and 2 until Task 15 adds part 3 (the plan orders Task 15 next and pins part 3 in its tests); a forward reference to a task of the same plan, graded minor
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md:37 anchor=docs/testing/release/README.md:122 "the script exports the commit with `git archive` into the throwaway root" chk=n,y,n,n family=installed-commit fix=name how to read the installed commit on both install paths of e2e-install.sh (git URL or archive, the SOURCE line says which) first=start origin=new: the recipe read it in the clone with git rev-parse HEAD fails on the archive path, where there is no clone
