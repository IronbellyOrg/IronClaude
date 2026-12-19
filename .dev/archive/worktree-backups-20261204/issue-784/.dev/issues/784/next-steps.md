/model claude-gw-tier1b

# Next steps for #784

Plan boundary: after step 3
Level: full --submit

Run these in order, after the `/model` line. Owner order of 2026-12-03: review the plan with /sc:reflect --mode pre, and only once it passes run /sc:implement on it; then open the pull request. Never merge.

1. Find the plan. Spec sources: the issue body, scope as kept by the 2026-12-03 review (the "Updated 2026-12-03" block); evidence in `.dev/issuecleanup/c-items-review-20261203/784.md` of the coordinator checkout. No plan file exists. It builds on the coordinator skill of issue 782 (pull request 1124, not merged yet): if that skill is not on origin/integration when you reach /sc:implement, stop after the plan review and print a DECISION NEEDED: line.
   - If a tasklist plan exists: go to step 2 with it.
   - If the issue body holds a full plan: save it verbatim as `.dev/issues/784/plan-from-issue.md` and use it as the plan.
   - If no plan exists: write one with `/sc:workflow @.dev/issues/784/issue-summary.md --depth standard --handoff none` (the project rule needs a written plan for work across files), and use its printed plan path.
2. `/sc:reflect --mode pre --spec <spec file from step 1, or .dev/issues/784/issue-summary.md> --tasklist <plan path>`
   - Read its REPORT.md. FAIL: fix the plan (`/sc:workflow --revise <package-dir> --review <REPORT.md>` for a workflow package, else edit the plan) and review again, at most 2 fix rounds, then print a line starting with `DECISION NEEDED:` with the open blocking findings and wait.
   - If /sc:reflect cannot run: review the plan by hand instead. Confirm it covers every requirement of the spec, check it against today's code and every pull request merged since the issue was created, write the proposed fixes, and spawn subagents to debate them (`/sc:adversarial --compare` on the plan and the revised plan); apply the result.
3. A point that needs the owner: print `DECISION NEEDED:` and wait.
4. `/sc:implement <reviewed plan path>`
5. Scope check, then `/sc:pr-submit --monitor 3 --head <this branch> --base integration`. Never merge.

- Effort estimate: 6 hours
