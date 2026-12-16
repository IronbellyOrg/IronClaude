# Wave 6: Assignment

One verb, no worker: `assign --run <run dir>`. It gives every selected story one owner and proposes theme owners. It refuses unless wave 5 ended. It writes `plan/assignment.tsv` and `plan/themes.tsv`, both only when every story has a candidate (on `E-ITER-NO-OWNER` it writes neither).

## Candidate owners

A candidate owner for a story is a person who:

- is active (a leaving or left person is never a candidate, and nothing is removed from any issue here);
- holds write access to the story's repository: the stricter of the config and the access that intake read from GitHub and kept in `facts.json` as `people_access`, which the `live` verb does not change (`assign` reads nothing from GitHub). A value there that is unknown or missing leaves the config value. A read that failed is stored as `unknown`, and only that case is reported: the receipt of the call lists such owner and repository pairs as "access not verified", only for the owner a story was finally given, and the story's `detail` says so;
- holds every capability the card's needs list names;
- and, for a person on a light load, passes the light profile below.

## The light profile

A light person only gets a story the profile allows: the story's size is one of the profile sizes, its gate is none, and none of the exclusions that the profile's `exclude` list names applies; a profile with an empty list excludes nothing. The list can name these tags: architecture-change (the card names an architecture change), dependency (a hard prerequisite of the story is not closed: any state but `closed` counts, a prerequisite with no known state included; the hard prerequisites are those named in `refs/select.md`), shared-scope (the story sits in a same-owner or merge-scope pair), permission (its gate is a permission gate), owned-by-other (its area has another owner), and the capability tags design-shaping, security, ruleset and worker-contract. Any other tag the list names is read as a capability tag too. A capability tag excludes a story whose card needs that capability.

The ceiling for a light person is the lower of the profile's maximum share of the selected stories (in percent, rounded down) and its maximum number of stories (the config requires both). Rules 6 and 7 stop at the ceiling, with two exceptions. A ruling (a person ruling or a theme-owner ruling) is not stopped by the ceiling. And a story whose theme owner cannot take it goes to the lowest ratio among the candidates still under the ceiling; when every candidate is at the ceiling, the lowest ratio among all of them takes it, because every story needs an owner.

## The seven rules

The first rule that gives the story an owner wins. The rules are the closed list `assign_rules` of `data/vocabulary.json`.

| # | Rule | Gives the story to |
|---|---|---|
| 1 | `person-ruling` | the person a `person` ruling names (recorded by the approver, by the session or by another person of the config, each with a source), when that person is a candidate |
| 2 | `picked-up` | the candidate whose login is in the evidence that the work was picked up (`ongoing.tsv`): the issue's assignees, the authors of the pull requests that close or name it, and the text before the first slash of a matching branch name, read in that order; the first login that is a candidate wins, and a conventional prefix such as fix is not a login; the authors are read from the current snapshot, as in `refs/select.md` (with no current snapshot there are none); login matching ignores case; the logins inside each group come in plain sorted order (upper case before lower case), not in GitHub's order: the assignees and the authors of several pull requests by login, the matching branches by full branch name |
| 3 | `area-owner` | the owner of the story's area (the card names the area, the config names its owner), when that person is a candidate |
| 4 | `github-assignee` | the first candidate, in plain sorted order of login (upper case before lower case; the snapshot keeps the assignees sorted, not in GitHub's order), who is already assigned to the issue on GitHub |
| 5 | `same-owner` | the owner of the partner story of a same-owner pair of wave 4, once that partner is placed (by rules 1 to 4, or by this rule for another partner), when that person is a candidate; repeated until nothing changes; the pairs of `plan/same-owner.tsv` are swept in file order, and a story takes the owner of the first partner that is already placed when its pair is met and whose owner is a candidate (a partner placed only later in the same repeat does not count for an earlier pair) |
| 6 | `theme-owner` | the owner of the story's theme (themes are taken largest first by their number of selected stories, ties by theme name, and a theme in parts such as `name/2` counts as one theme; a theme-owner ruling names an active person, otherwise the owner is proposed as described below); a story whose theme owner is not a candidate goes to a candidate by the lowest ratio (see the light profile for the ceiling) and is recorded as a split story |
| 7 | `light-rule` | a light person, moved from the stories that rule 6 placed with someone else and that this person may take: a group is the stories of one theme that the person may take and that rule 6 placed with someone else, with its largest story and its story count measured over those stories only; whole themes (every story movable) first, then the group whose largest story is smaller, then the group with fewer stories, then by theme name, and light people are handled in config order; a group moves only when the person stays within the ceiling, and a person is never padded up to it |

The ratio is the stories a person already holds divided by their share; equal ratios keep the order of the config. No time or capacity figure is read: `share` only orders the owners.

## The theme owner proposal

For a theme without a theme-owner ruling, the proposal considers the active people who are candidates for at least one story of the theme. A light person counts only when every story of the theme fits the profile and holding the theme's unplaced stories would not take them past the ceiling. Among them, the person who already holds the most stories of the theme through rules 1 to 4 is proposed; a tie goes to the lowest ratio among those who tie; when nobody holds a story of the theme, the lowest ratio among all of them decides; with nobody eligible the theme has no owner.

## Split stories

A story whose owner is not its theme's owner is a split story, and its row records why. The split rule is the closed list `split_rules` of `data/vocabulary.json`.

| Split rule | When |
|---|---|
| `person-ruling` | a `person` ruling gave it to someone else |
| `picked-up` | picked-up work gave it to someone else |
| `area-owner` | its area owner took it |
| `github-assignee` | a candidate already assigned on GitHub took it |
| `same-owner` | its same-owner partner's owner took it |
| `light-rule` | the light rule moved it to a light person |
| `no-access` | the theme owner has no write access to its repository, or the theme has no owner |
| `no-capability` | the theme owner has write access but is not a candidate for the story: a capability the card needs is missing, or the light profile does not allow it |

The result line gives the counts of stories, themes, split stories, access-not-verified pairs and start checks; `plan/themes.tsv` also records each theme's feature, feature reason and how its owner was chosen. A story still assigned to a leaving or left login gets a start check and the note that an `assignee-remove` ruling would clear it. A story with no candidate is `E-ITER-NO-OWNER` (exit 1, not a stop): the result line names the first story. Fix the input (the card's needs or the config's people, or the light profile; a `person` ruling does not make anyone a candidate) and rerun from wave 5. The result line gives `stories` (the count) and `first` (the first story key); the receipt lists every story.

## Rulings that change it

`person` (one story, one owner) is recorded with `ruling add` by the approver, by the session or by another person of the config (`--by`), each with a source. When the approver records it, the approver's quoted words are required as its source too (`ruling add` exits 4 without them). `theme-owner` (one theme, one owner) is recorded by the approver only, with the approver's own words. The key of a `theme-owner` ruling is the theme's name without a part suffix, and `assign` ignores a ruling whose person is not active. A `person` ruling names an active person of the config. Whether that person holds access is not checked when it is recorded: `assign` ignores the ruling when the person is not a candidate, and `select` puts the story out as `no-writer` when the named person is not active, cannot write or lacks a capability the card needs (the light profile is not tested there). The key of a `theme-owner` ruling is not checked against any theme when it is recorded, so a name no theme has is ignored by `assign`.

## Ends when

`assign` exits 0 and `plan/assignment.tsv` exists: every selected story has one owner who is a candidate (active, with write access as defined under Candidate owners (an access value that is unknown or missing leaves the config to decide), and the needed capabilities; the light profile's sizes, gate and exclusions hold), and no story has a leaving owner. The light ceiling can still be passed by rules 1 to 5, by a ruling, or when every candidate is at the ceiling; no end check tests it (gate G7, owner per story).

## Stops

`E-ITER-NO-OWNER` (exit 1, not a stop) and `E-ITER-RUN-LOCKED`. `E-ITER-OVERWRITE-REFUSED` appears only when the run already holds a stop, because `assign` checks no file it writes and has no `--rebuild`. `E-ITER-RULING-INVALID` is raised by `ruling add`, not by `assign`. A missing run folder or `state.json`, a missing `config.lock.json` or one that is not valid JSON, and a run without `facts.json` are each `E-ITER-RUN-NOT-FOUND`, and a missing `--run` is `E-ITER-USAGE` (both exit 2); a `config.lock.json` that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2). These are checked before wave 5; wave 5 not ended is exit 1 with no code.
