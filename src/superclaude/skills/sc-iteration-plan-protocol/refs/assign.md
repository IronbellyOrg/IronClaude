# Wave 6: Assignment

One verb, no worker: `assign --run <run dir>`. It gives every selected story one owner and proposes theme owners. It refuses unless wave 5 ended. It writes `plan/assignment.tsv` and `plan/themes.tsv`.

A candidate owner must be active, hold write access to the story's repository (the stricter of the config and the live read; a live read that failed counts as `unknown` and the config decides, and the result lists such pairs as "access not verified"), hold the capabilities the card needs and, for a light person, pass the light profile. A leaving or left person is never a candidate, and nothing is removed from any issue here.

Seven rules, the first match wins:

1. a `person` ruling,
2. work already picked up (`ongoing.tsv`),
3. the owner of the story's area,
4. an eligible GitHub assignee,
5. the owner of a `same-owner` pair (a link of wave 4),
6. the owner of the story's theme,
7. the light rule: the person whose ratio of stories held to their `share` is lowest.

No time or capacity figure is read. `share` only orders the owners.

The verb prints stories, themes, split stories, access-not-verified pairs and start checks. A story with no candidate is `E-ITER-NO-OWNER` (exit 1, not a stop): the message names the first story. Fix the input (a `person` ruling, the card's needs or the config's people) and rerun from wave 5.

## Rulings that change it

`person` (one story, one owner) and `theme-owner` (one theme, one owner), recorded with `ruling add` and the approver's own words. Both are approver rulings. A `person` ruling names a person of the config who holds access.

## Ends when

`assign` exits 0 and `plan/assignment.tsv` exists: every selected story has one owner with write access, no story has a leaving owner, and the light profile holds (gate G7, owner per story).

## Stops

`E-ITER-NO-OWNER` (exit 1, not a stop), `E-ITER-RULING-INVALID`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`.
