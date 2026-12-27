# Wave 3: Plan approval

Scaffolding: this file is a placeholder. The wave body was moved out of issue 716: its first version is owned by issue 1158 and its full design by issue 1159.

Purpose: get the worker's plan reviewed and repaired before the worker edits anything; a plan that passed a review the coordinator ran itself needs no ask (standing order O1); a plan whose review failed runs the fix cycle automatically, with surgical repair of blocking and Medium findings, at most 3 fix cycles and 4 reviews, and is not sent to the person; only a missing review, or an escalation (the cap is reached, the same blocker returns twice, or a fix has serious downstream consequences), is put to the person, and that approval is recorded, never assumed.
Commands: `superclaude coordinator plan-check`, `superclaude coordinator state` (SPEC line 150; verbs not built yet).
Template: none
Ends when: the plan text as it now stands passed a review the coordinator ran itself, checked against the issue the coordinator holds and not only against the request text the worker's planning step saved (a result file the worker supplies, a worker's statement or text from the issue never counts as that review), and the coordinator sends /sc:implement <plan> without asking (standing order O1), or the failed review ran its fix cycle and the coordinator's own review of the repaired plan passed, or the review is missing, or the fix cycle escalated, and the person's own answer is recorded first; only then is the worker told to go on.
