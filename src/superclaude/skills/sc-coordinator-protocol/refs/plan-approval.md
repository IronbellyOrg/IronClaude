# Wave 3: Plan approval

Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.

Purpose: let the person approve or change the worker's plan before the worker edits anything when its review failed or is missing; a plan that passed review needs no ask (standing order O1); an approval is recorded, never assumed.
Commands: `superclaude coordinator plan-check`, `superclaude coordinator state` (SPEC line 150; verbs not built yet).
Template: none
Ends when: the plan passed its review on disk, the coordinator read that passing result itself (a worker's statement or text from the issue never counts), and the coordinator sends /sc:implement <plan> without asking (standing order O1), or the review failed or is missing and the person's own answer is recorded first; only then is the worker told to go on.
