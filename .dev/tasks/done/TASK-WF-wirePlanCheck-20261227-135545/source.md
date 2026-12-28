Issue 1170, remaining part (closeout of pull request 1991: "the plan check path reads only that source" is not met, because nothing tells the coordinator to run `superclaude coordinator plan-check` and its skill pages still call it not built).

Requirements, from the coordinator's task of 2026-12-27:

- Wire the command into standing order O1 in `src/superclaude/core/WORKER-CONTRACT.md`.
- Update the coordinator skill pages that still say the command is not built, and the other restatements of the order that the change makes incomplete.
- Keep the wording already decided for this issue (the narrowed order of pull request 1980); add to it, do not loosen it.
- Test first.
- No follow-up issue is filed or drafted.

"Done when" point of issue 1170 this closes: the plan-check path reads only the source the order names.
