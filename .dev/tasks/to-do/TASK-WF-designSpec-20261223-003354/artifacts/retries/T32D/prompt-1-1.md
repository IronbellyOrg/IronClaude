Review one change to the handoff eval (issue 1402) for spec compliance, before its final lock.

Task brief. Rulings of the owner and the coordinator, all 2026-12-23:
AC1: our reruns and waits for one of the three proxy slots are our fault; a wait behind the same model's own slow calls counts against it, as in the real command. It is a calculation, not a judgment: take the measured rerun time and slot waiting time off, and call a reply late only if it still exceeds the limit. The fourth reviewer's clock starts when its slot is free. The slot waiting time is recorded. Overlapping delays are taken off once. The 30-minute limit of a whole run uses the same calculation.
AC2: the report counts the dropped runs per combination, and a combination with too few valid runs is shown as not measured, never ranked; the analysis plan says how many lost runs make it not measured.
AC3: a proxy port that is already taken stops the run at the start with the process named, not burn retries.
AC4: the parallel-call probe (p_bleed) must not count as passed when most of its calls never ran.
AC5: before the final lock the lock list grows to every module imported by the scorer, the judges, the prompts and the validity rules that can change a score (launchers stay hash-only); a test shows that editing each newly locked file fails verify; the first (preliminary) lock still passes after the list grows.
AC6: the owner said "yes worker updates all four and 3 tests should pass": the agent body pins in tests/agents/test_agent_frontmatter_policy.py, the release-testing catalogue, docs/testing/release/G11-code-quality-audit.md (and docs/guides/suites-guide.md, already done) list the new skill and its eight agents, and the G11 /sc:handoff step matches the command as it is now.
AC7: the analysis plan also holds the Stage P rules: which combinations the real command can run (three different reviewers, each with a route proof, none of the writer's family), "not runnable" reported apart from "tested and failed", the reviewer-failure rule (rerun at most twice, then INVALID), and the ranked table made by hand.

Requirements background: sections 7.3 to 7.7 of /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md.
Diff against the last reviewed snapshot: /tmp/review-issue1402/TT32D-diff.patch; read it, and read the live files under /home/coder/workspaces/worktrees/IronClaude/issue-1402.
The analysis plan to be locked: /home/coder/.cache/handoff-eval/handoff-1402-20261223c/study/analysis-plan.md; what changed in it since the first lock: /tmp/review-issue1402/T32D-plan.diff; its arms: /home/coder/.cache/handoff-eval/handoff-1402-20261223c/study/arms.json. Check every number and every statement of behaviour in the changed text against the code.
Not part of this change and not yet decided: whether the 24,000-character page size is lowered after the Stage 0 results in study/probes.json. Do not report it.
Also read artifacts/plan-changes.md in the package /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/.

Look in particular for: a reply or a run that counts against a model although our slots or reruns made it late; one that is excused although the model itself was too slow; a delay taken off twice or an overstated amount taken off the 30-minute limit; a wait for the rest of a reader's wave that is computed wrongly; a way the eval-only input of accept could change what the real command does; a file that can change a score and is not locked.

Do not trust the implementer's report.

For each AC, mark it met or unmet with a `path:line` citation. Do not return a verdict.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code this change added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Write one line per finding:
F32D.<j> ac=<AC1..AC7|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text>: <text>

Do not read any retries/ folder other than this prompt, or .dev/troubleshoot/. Limit searches to src/, tests/, docs/testing/release/, .dev/brainstorms/, the package artifacts folder and the study folder.
