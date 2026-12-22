6648b1ea157bdd852c70e62aef54f406799fa1d1 tree=578967437794506106ac138884727fff58023326
T9.AC1 met docs/testing/release/G06-pr-git-closeout.md:295
T9.AC2 met ./artifacts/t9-names.md:3-9
T9.AC3 met ./artifacts/t9-tests.log
F1.1 sev=blocking trigger=B2 ac=scope at=docs/testing/release/G06-pr-git-closeout.md:331 anchor=src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:250-255 chk=n,y,n,n family=standin-pr-checks-help fix=hand a pr checks ... --help call to the real gh, as A5 Part 3 does first=A1 origin=new: entry (b) attaches with --monitor 1, whose CI-wait preflight needs --json in the help of gh pr checks; the stand-in printed [] for every pr checks call, help included, so entry (b) would stop at the preflight instead of pr_head_mismatch.
F1.1 resolved
