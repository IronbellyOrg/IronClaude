# Spec B for credit-rewrite.py: the changed-rows lists, the new-source rows of pass C2 and C3 and the gap-14 to summary rows.
# Runs after spec A (same namespace): it uses the names L, G, RUN977, ... that spec A defines.
# ---- changed-rows list and counts
L(2801, "Where the owner's answers to #771 are written (PR #987 says they were applied to the design) was not read",
  f"Where the owner's answers to #771 are recorded ({N(987)} says they were applied to the design) was not read")
# ---- new-source rows of pass C2 (credit notes)
L(2812, "gap-12: it added the S13 row (WORKER-CONTRACT.md:149), changed the sweep sentence (WORKER-CONTRACT.md:323) and added tests (tests/skills/test_worker_contract.py:223-235 and :1286-1413), and settles the UNVERIFIED question whether it touches the L4 row or the Never line",
  f"gap-12: blame at pin 2: {CM(('core', '149,323'), ('twc', '223-235,1286-1413'))} (the S13 row, the sweep sentence and the tests), which settles the UNVERIFIED question whether it touches the L4 row or the Never line")
L(2813, "gap-12: it wrote the worker-settings bullet (WORKER-CONTRACT.md:333) when the contract change list is updated",
  f"gap-12: blame at pin 2: {C('core', '333')} (the worker-settings bullet), named when the contract change list is updated")
L(2814, 'gap-11: it changed commands/issue.md and SKILL.md (create-mode related-issue check), part of the "changed in 12 places" correction',
  f'gap-11: blame at pin 2: {CM(("issue", LN("issue", "#967")), ("skill", LN("skill", "#967")))} (the create-mode related-issue check in `commands/issue.md` and `SKILL.md`), part of the "changed in 12 places" correction')
L(2815, "gap-7, gap-9, gap-10, gap-11, gap-12: the handoff record, the Handoff duty, the `level` slot of the brief, the guard pattern, the claim without launch",
  f"gap-7, gap-9, gap-10, gap-11, gap-12: blame at pin 2: {CM(('cli', '139-312'), ('core', '334-350'), ('briefpy', BRIEFPY), ('guard', '458-460,462'), ('claim', '129-133'))} (the handoff record, the Handoff duty, the `level` slot of the brief, the guard pattern, the claim without launch)")
L(2816, "the Run rule (WORKER-CONTRACT.md:86-99) and the closeout mentions at :93 and :96 (its body",
  f"the Run rule and its closeout mention: {RUN977} (its body")
L(2818, "the log-only worker-stop guard skeleton (hooks.json:190-200)", f"the log-only worker-stop guard skeleton: {HOOK981}")
L(2820, "the exact closeout Task title in the Run rule (WORKER-CONTRACT.md:96)", f"the exact closeout Task title in the Run rule: {RUN988}")
L(2821, "gap-10: the criteria carry in refs/claim.md, refs/chains.md and launch-prompt.md line 16, which fires",
  f"gap-10: the criteria carry: {CM(('claim', '66-67,83,168'), ('chains', '12-13,18-19'), ('launch', '16'))}, which fires")
# ---- reads and scan lists
L(2833, "plus the pull request numbers #965, #966, #967, #968, #977, #978, #981, #987, #988, #990 (no covered line",
  "plus the pull request numbers `#965`, `#966`, `#967`, `#968`, `#977`, `#978`, `#981`, `#987`, `#988`, `#990` (no covered line")
L(2846, "bodies of pull requests #987 and #978", "bodies of the design pull requests S-262 and S-260")
# ---- gap-15 to gap-18
L(2886, "the PRs #944 and #946 text of the line is at pin 1", "the text of #944 and #946 in the line is at pin 1")
L(2924, "mentions PRs #851 and #946 as touching the runbook", "mentions #851 and #946 as touching the runbook")
L(2934, "PR #968 changed what the claim does at levels worktree and full (it writes a handoff record and ends; the coordinator starts the agent: WORKER-CONTRACT.md:334 at pin 2)",
  f"at pin 2 the claim at levels worktree and full writes a handoff record and ends, and the coordinator starts the agent ({C('core', '334')})")
L(2936, "(WORKER-CONTRACT.md:86-99 at pin 2, PRs #977 and #988)", f"(at pin 2: {RUN977}; {RUN988})")
L(2937, "'delivered in part by PR #968'", '"delivered in part by PR #968"')
G("(the changed files with their pull requests #965, #966, #967, #968, #977, #988, #990; #772's new updated_at and Status Spec)",
  f"(the files that differ at pin 2, with their blame owners, one pull request per clause: {N(965)}; {N(966)}; {N(967)}; {N(968)}; {N(977)}; {N(988)}; {N(990)}; #772's new updated_at and Status Spec)", 2)
L(2984, "fall in hunk h14 (pin 2 :162-166, PR #968)", f"fall in hunk h14 ({C('claim', '162-166')})")
L(2984, "commands/issue.md:16 (hunk h2, PR #968) and sc-issue-protocol/SKILL.md:17 (hunk h2, PR #968)",
  f"commands/issue.md:16 (hunk h2, {C('issue', '16')}) and sc-issue-protocol/SKILL.md:17 (hunk h2, {C('skill', '17')})")
L(2985, "(hunk h4, PR #968)", f"(hunk h4, {C('core', '279')})")
L(3006, "the PRs #735, #736, #752, #754 are baseline history", "#735, #736, #752 and #754 are baseline history")
L(3033, "issue.md:16 is in hunk h2 (PR #968;", f"issue.md:16 is in hunk h2 ({C('issue', '16')};")
G("(amendment of PR #968, note for issue 949)", f"(amendment, {C('zero', '66-67')}; note for issue 949)", 2)
# ---- conflicts
L(3062, "in a pin 1 hunk (PR #944) that", "in a pin 1 hunk (older than pin 1) that")
L(3064, "was added at pin 1 (PR #944);", "is pin 1 text;")
L(3068, "pin 2 adds more changes to WORKER-CONTRACT.md (PRs #965, #966, #968, #977, #988; evidence-moved.md:568-574) none of which names #901; the S13 'hook cap reached' row (:149, PR #965) says",
  f"pin 2 text of WORKER-CONTRACT.md has five blame owners ({N(965)}; {N(966)}; {N(968)}; {N(977)}; {N(988)}; evidence-moved.md:568-574), none of which names #901; the S13 'hook cap reached' row ({C('core', '149')}) says")
L(3068, "unchanged: PR #933's change to WORKER-CONTRACT.md is baseline-to-pin 1 history", "unchanged: #933's change to WORKER-CONTRACT.md is baseline-to-pin 1 history")
L(3074, "sits in the pin 1 hunk (PR #944) but", "sits in a pin 1 hunk (older than pin 1) but")
L(3084, "PR #987 body (own read R-D", f"{N(987)} body (own read R-D")
L(3084, "UNVERIFIED: PR #987 ('apply", f"UNVERIFIED: {N(987)} ('apply")
L(3085, "must read the #987 design before restating K-5", f"must read the design of {N(987)} before restating K-5")
L(3088, "line 710 (changed at pin 1 by PR #944) still holds", "line 710 (in a pin 1 hunk, older than pin 1) still holds")
L(3091, "(hunk h2 of PR #968, wording kept: R-B [G1])", f"(hunk h2, {C('issue', '16')}; wording kept: R-B [G1])")
# ---- search-scope, end, summary
L(3117, "additions of PRs #968 and #990 and others; the sentence is dated", "additions at pin 2 (their blame owners are in the Part 1 maps); the sentence is dated")
L(3148, "(rows 12 and 13 were rewritten by PR #990 but end with", f"(rows 12 and 13 are {C('chains', '12-13')} but end with")
L(3166, "the design is merged (#978, #987)", f"the design is merged ({DESIGN})")
L(3205, "the design of PR #987 is read (UNVERIFIED", f"the design of {N(987)} is read (UNVERIFIED")
L(3210, "the design file changed by PR #987", f"the design file named in {N(987)}")
L(3216, "credits the pin 2 changes of S-16, S-17, S-18, S-109, S-216, S-217, S-139, S-135, S-93, S-13, S-80, S-04, S-140, S-218, S-143, S-81 in gaps 16, 17 (cli.py shifted) and 18 (rows 1914, 1917, 1980, 1999) and in K-6.",
  "its lines in the paths of S-16, S-17, S-18, S-109, S-216, S-217, S-139, S-135, S-93, S-13, S-80, S-04, S-140, S-218, S-143, S-81 are in the Part 1 blame maps, used in gaps 16, 17 (cli.py shifted) and 18 (rows 1914, 1917, 1980, 1999) and in K-6.")
L(3216, "- Pull request, IronClaude #968 (merge", f"- Pull request, IronClaude {N(968)} (merge")
L(3217, "- Pull request, IronClaude #987 (merge `488b1dda8dc1b39c30c3cefa7b7da0814eb8f369`, 2026-12-01T08:15:47Z) and #978 (merge `4de943f2548fa7e88582ee2957aa4ef9982e88e9`):",
  f"- Pull requests, IronClaude: {N(987)} (merge `488b1dda8dc1b39c30c3cefa7b7da0814eb8f369`, 2026-12-01T08:15:47Z); {N(978)} (merge `4de943f2548fa7e88582ee2957aa4ef9982e88e9`):")
L(3218, "- Pull requests #965, #977, #988, #990, #966, #967, #981 (merge SHAs in `evidence-moved.md:2028-2045`): cited only through the paths they changed; a later task that credits a contract or claim.md change to one of them needs the row.",
  f"- Seven pull requests carry register rows S-255 to S-264 since the register edit of this task, one per clause: {N(965)}; {N(977)}; {N(988)}; {N(990)}; {N(966)}; {N(967)}; {N(981)} (merge SHAs in `evidence-moved.md:2028-2045`): each is cited only through the lines `git blame` at pin 2 gives it (the Part 1 blame maps); a later task that ties a contract or claim.md line to one of them cites the row.")
