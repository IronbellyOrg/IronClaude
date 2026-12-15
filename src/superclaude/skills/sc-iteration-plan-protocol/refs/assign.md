# Wave 6: Assignment

One verb, no worker: `assign --run <run dir>`. It gives every selected story one owner and proposes theme owners. It refuses unless wave 5 ended. It writes `plan/assignment.tsv` and `plan/themes.tsv`.

## Candidate owners

A candidate owner for a story is a person who:

- is active (a leaving or left person is never a candidate, and nothing is removed from any issue here);
- holds write access to the story's repository: the stricter of the config and the live read (a live read that failed counts as unknown and the config decides, and the result lists such pairs as "access not verified");
- holds every capability the card's needs list names;
- and, for a person on a light load, passes the light profile below.

## The light profile

A light person only gets a story the profile allows: the story's size is one of the profile sizes, its gate is none, and none of the profile's exclusions applies. The exclusions are: architecture-change (the card names an architecture change), dependency (a hard prerequisite is still open), shared-scope (the story sits in a same-owner or merge-scope pair), permission (its gate is a permission gate), owned-by-other (its area has another owner), and any other tag a team declares, which excludes a story whose card needs that capability.

The ceiling for a light person is the lower of the profile's maximum share of the selected stories (in percent, rounded down) and its maximum number of stories when one is set. Rules 6 and 7 stop at the ceiling, with two exceptions. A ruling (a person ruling or a theme-owner ruling) is the approver's own act and is not stopped by it. And a story whose theme owner cannot take it goes to the lowest ratio among the candidates still under the ceiling; when every candidate is at the ceiling, the lowest ratio among all of them takes it, because every story needs an owner.

## The seven rules

The first rule that gives the story an owner wins. The rules are the closed list `assign_rules` of `data/vocabulary.json`.

| # | Rule | Gives the story to |
|---|---|---|
| 1 | `person-ruling` | the person the approver's person ruling names, when that person is a candidate |
| 2 | `picked-up` | the candidate whose login is in the evidence that the work was picked up (`ongoing.tsv`): the issue's assignees, the authors of the pull requests that close or name it, and the text before the first slash of a matching branch name |
| 3 | `area-owner` | the owner of the story's area (the card names the area, the config names its owner), when that person is a candidate |
| 4 | `github-assignee` | the first candidate who is already assigned to the issue on GitHub |
| 5 | `same-owner` | the owner of the partner story of a same-owner pair of wave 4, once that partner is placed by rules 1 to 4, when that person is a candidate; repeated until nothing changes |
| 6 | `theme-owner` | the owner of the story's theme (themes are taken largest first; a theme-owner ruling names an active person, otherwise the owner is proposed as described below); a story whose theme owner is not a candidate goes to a candidate by the lowest ratio (see the light profile for the ceiling) and is recorded as a split story |
| 7 | `light-rule` | a light person, moved from the stories that rule 6 placed with someone else and that this person may take: whole themes first, then the theme whose largest story is smaller, then the theme with fewer stories, then by theme name; a group moves only when the person stays within the ceiling, and a person is never padded up to it |

The ratio is the stories a person already holds divided by their share; equal ratios keep the order of the config. No time or capacity figure is read: `share` only orders the owners.

## The theme owner proposal

For a theme without a theme-owner ruling, the proposal considers the active people who are candidates for at least one story of the theme. A light person counts only when every story of the theme fits the profile and the ceiling is not passed. Among them, the person who already holds the most stories of the theme through rules 1 to 4 is proposed; a tie goes to the lowest ratio among those who tie; when nobody holds a story of the theme, the lowest ratio among all of them decides; with nobody eligible the theme has no owner.

## Split stories

A story whose owner is not its theme's owner is a split story, and its row records why. The split rule is the closed list `split_rules` of `data/vocabulary.json`.

| Split rule | When |
|---|---|
| `person-ruling` | the approver's person ruling gave it to someone else |
| `picked-up` | picked-up work gave it to someone else |
| `area-owner` | its area owner took it |
| `github-assignee` | a candidate already assigned on GitHub took it |
| `same-owner` | its same-owner partner's owner took it |
| `light-rule` | the light rule moved it to a light person |
| `no-access` | the theme owner has no write access to its repository, or the theme has no owner |
| `no-capability` | the theme owner has write access but is not a candidate for the story: a capability the card needs is missing, or the light profile does not allow it |

The verb prints stories, themes, split stories, access-not-verified pairs and start checks. A story still assigned to a leaving or left login gets a start check and the note that an `assignee-remove` ruling would clear it. A story with no candidate is `E-ITER-NO-OWNER` (exit 1, not a stop): the message names the first story. Fix the input (a `person` ruling, the card's needs or the config's people) and rerun from wave 5.

## Rulings that change it

`person` (one story, one owner) and `theme-owner` (one theme, one owner), recorded with `ruling add` and the approver's own words. Both are approver rulings. A `person` ruling names a person of the config who holds access.

## Ends when

`assign` exits 0 and `plan/assignment.tsv` exists: every selected story has one owner with write access, no story has a leaving owner, and the light profile holds (gate G7, owner per story).

## Stops

`E-ITER-NO-OWNER` (exit 1, not a stop), `E-ITER-RULING-INVALID`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`.
