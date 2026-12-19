## Flag review for this issue

This issue was filed with the flags the user gave. A check at `deep` depth chose differently; the reasons are below. The issue was not reclassified.

| Flag | User's flag | Worker's choice | Reason for the difference |
|---|---|---|---|
| `--mode` | bug | feature | The deliverable is a design and feasibility study ("A design (not an implementation)") and Not in scope bans changing any skill or hook, which reads as a new mechanism rather than a defect to fix. The debate did not converge (33%): the user's side holds that a step the skills call mandatory but the runtime lets an agent skip is a defect. |
| `--type` | core | hook | Hooks are the preferred shape in ask 2 and every precedent cited is a hook. The user's side holds that `core` stays correct if the study picks the item 5 skill-refactor fallback, which has no hook; the area decides nothing else. |

Debate record: `.dev/issues/1150/adversarial/` (diff analysis, transcript, base selection, refactor plan, merge log).

<!-- sc:issue:create-review -->
