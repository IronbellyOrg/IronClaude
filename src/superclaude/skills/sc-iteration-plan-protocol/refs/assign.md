# Wave 6: Assignment

One verb, no worker: `assign --run <run dir>`. It gives every selected story one owner and proposes theme owners. Once the run, its `config.lock.json` and `facts.json` load (otherwise `E-ITER-RUN-NOT-FOUND`, exit 2), and before wave 5 has ended, it exits 1 (status failed, no `E-ITER-` code, the message "the selection is not complete: run select first"), writes nothing and its receipt is not ok; run `select` first. It writes `plan/assignment.tsv` (the columns key, person, rule, theme, split_rule, start_check (`yes` when a leaving or left login is still assigned, otherwise `no`) and detail (its notes joined by `; `), sorted by story key; the theme is the base name, with `name/2` parts merged) and `plan/themes.tsv`.

## Candidate owners

A candidate owner for a story is a person who:

- is active (a leaving or left person is never a candidate, and nothing is removed from any issue here);
- holds write access to the story's repository: the stricter of the config and the live read (a live read that failed counts as unknown and the config decides; for each story whose owner has such an unknown read on the story's repository, the story's `detail` says "access not verified" and the result line counts the distinct owner and repository pairs (not the stories) as `access_not_verified` and the receipt lists each pair under that name);
- holds every capability the card's needs list names;
- and, for a person on a light load, passes the light profile below.

## The light profile

A light person only gets a story the profile allows: the story's size is one of the profile sizes, its gate is none, and none of the exclusions that the profile's `exclude` list names applies; a profile with an empty list excludes nothing. The list can name these tags: architecture-change (the card names an architecture change), dependency (a hard prerequisite is not closed; the hard edges are those of `refs/dependencies.md`: the card's `hard-depends-on`, the hard lines of `plan/buckets.md`, the hard rows of `plan/link-dependencies.tsv`, open blockers and `dependency` rulings; a prerequisite with no state in `keys.tsv` counts as not closed), shared-scope (the story sits in a same-owner or merge-scope pair), permission (its gate is a permission gate; this adds nothing, because the profile already needs the gate to be none), owned-by-other (its area has another owner), and the capability tags design-shaping, security, ruleset and worker-contract. Any other tag the list names is read as a capability tag too. A capability tag excludes a story whose card needs that capability.

The ceiling for a light person is the lower of the profile's maximum share of the selected stories (in percent, rounded down) and its maximum number of stories (the config requires one). Rules 6 and 7 stop at the ceiling, with two exceptions. A ruling (a person ruling or a theme-owner ruling) is not stopped by the ceiling. And a story whose theme owner cannot take it goes to the lowest ratio among the candidates still under the ceiling; when every candidate is at the ceiling, the lowest ratio among all of them takes it, because every story needs an owner.

## The seven rules

The first rule that gives the story an owner wins. The rules are the closed list `assign_rules` of `data/vocabulary.json`.

| # | Rule | Gives the story to |
|---|---|---|
| 1 | `person-ruling` | the person a `person` ruling names (recorded by the approver, or by the session with a cited source), when that person is a candidate |
| 2 | `picked-up` | when `ongoing.tsv` marks the work as picked up, the candidate whose login is in that evidence (logins are compared without case): the assignees in the `ongoing.tsv` row, then the authors, sorted by login, of the pull requests that the row marks as closing or naming the issue (read from the current snapshot), the authors of the pull requests that close or name it, and the text before the first slash of a matching branch name, read in that order; the first login that is a candidate wins, and a conventional prefix such as fix is not a login |
| 3 | `area-owner` | the owner of the story's area (the card names the area, the config names its owner), when that person is a candidate |
| 4 | `github-assignee` | the first candidate, in the order of the assignees in `issues.tsv` (the snapshot of GitHub), who is already assigned to the issue; logins are compared without case |
| 5 | `same-owner` | the owner of the partner story of a same-owner pair of wave 4, once that partner is placed (by rules 1 to 4, or by this rule for another partner), when that person is a candidate; the pairs are read in the order of `plan/same-owner.tsv`, only a pair of two selected stories counts, and with several partners the first placed partner whose owner is a candidate wins; repeated until nothing changes |
| 6 | `theme-owner` | the owner of the story's theme (themes are taken largest first, by the number of selected stories with ties by theme name, and a theme in parts such as `name/2` counts as one theme; a theme-owner ruling names an active person, otherwise the owner is proposed as described below); a story whose theme owner is not a candidate goes to a candidate by the lowest ratio (see the light profile for the ceiling) and is recorded as a split story |
| 7 | `light-rule` | a light person, moved from the stories that rule 6 placed with someone else (every story whose rule is `theme-owner` and whose holder is another person, also when a `theme-owner` ruling named that owner) and that this person may take: a group is the stories of one theme that the person may take and that rule 6 placed with someone else, with its largest story and its story count measured over those stories only; whole themes (every story of the theme movable) first, then smallest first (the group whose largest story is smaller, then the group with fewer stories, then by theme name), and light people are handled in config order; a group moves only when the person stays within the ceiling: a group that does not fit is skipped and the next group is tried, so groups are taken up to the ceiling and a person is never padded up to it; a story already moved by an earlier light person is no longer movable |

The ratio is the stories a person already holds divided by their share; equal ratios keep the order of the config. No time or capacity figure is read: `share` only orders the owners.

## The theme owner proposal

For a theme without a theme-owner ruling, the proposal considers the active people who are candidates for at least one story of the theme. A light person counts only when every story of the theme fits the profile and holding the theme's unplaced stories would not take them past the ceiling. Among them, the person who already holds the most stories of the theme through rules 1 to 4 is proposed; a tie goes to the lowest ratio among those who tie; when nobody holds a story of the theme through rules 1 to 4 (a story placed by rule 5 does not count), the lowest ratio among all of them decides; with nobody eligible the theme has no owner.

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

The result line gives the counts of stories, themes, split stories, access-not-verified pairs and start checks; `plan/themes.tsv` has the columns theme, feature, feature_reason, owner, basis and stories (the first part of the theme listed in `plan/buckets.md` decides the feature and the reason; a theme that names no feature gets `other` with its own reason, or `none` when that is empty too; a theme that is not listed in `plan/buckets.md`, or any theme when that file is missing, gets `other` and `none`), sorted by theme name. The `basis` is `theme-owner-ruling` (an active person named by the ruling), `most-held` (one eligible person holds the most stories of the theme through rules 1 to 4), `lowest-ratio` (a tie, or nobody holds a story of the theme) or `none` (nobody is eligible and the owner is empty). A story still assigned to a leaving or left login gets a start check and the note that an `assignee-remove` ruling would clear it. A story with no candidate is `E-ITER-NO-OWNER` (exit 1, not a stop): nothing is written, and the result line gives the number of such stories and the first one in story-key order (`first=`); every such story is listed in the errors, one `E-ITER-NO-OWNER: <key>` each. Fix the input (the card's needs, or the config's people: their status, access, capabilities and light profile, or the live access) and rerun from wave 5. A `person` ruling does not create a candidate: it applies (rule 1) only when the named person is a candidate, and it can also name someone who is not one. `select` then puts the story out as `no-writer` when the named person fails status, access or capability, and `assign` ignores the ruling when the person fails only the light profile (the story goes to another candidate, or stops with `E-ITER-NO-OWNER` when there is none).

## Rulings that change it

`person` (one story, one owner) is recorded with `ruling add` by the approver (with the approver's quoted words in the source, or the call stops with exit 4), or by the session with a cited source. `theme-owner` (one theme, one owner) is recorded by the approver only, with the approver's own words; its key must be the base theme name without `/<n>`, but `ruling add` checks only that the key is not blank and that the person is active, so a key that is not a base theme name is recorded and never applies, with no message. A `person` ruling names an active person of the config. `card` and `gate` rulings (wave 5 kinds) replace the card fields read here (needs, size, gate, area and architecture-change), and `dependency` rulings add hard edges; `assign` reads the card after these rulings, and they mark wave 5 stale, not wave 6. Whether the person of a `person` ruling holds access is not checked when it is recorded: `assign` ignores the ruling when the person is not a candidate, and ignores a `theme-owner` ruling whose person is no longer active when `assign` runs (the owner is then proposed). `select` keeps only the person a `person` ruling names, and puts the story out as `no-writer` when that person is not active, has no write access to the repository (the stricter of the config and the live read) or lacks a capability the card needs; the light profile is checked only by `assign`.

## Ends when

`assign` exits 0 (its receipt is `ok`) and `plan/assignment.tsv` exists (gate G7, owner per story). The verb itself guarantees that every selected story has one owner who is a candidate (active, with write access as defined under Candidate owners (a live read that is unknown leaves the config to decide), and the needed capabilities; the light profile's sizes, gate and exclusions hold), so no story has a leaving owner; the end check reads only the receipt and the file. The light ceiling can still be passed by rules 1 to 5, by a ruling, or when every candidate is at the ceiling; nothing tests it afterwards.

## Stops

`E-ITER-NO-OWNER` (exit 1, not a stop), `E-ITER-RUN-LOCKED`, `E-ITER-RUN-NOT-FOUND` (the folder is not a run, it has no `facts.json` or no `config.lock.json`, or `config.lock.json` is not readable) and `E-ITER-OVERWRITE-REFUSED` (only when an earlier wave already stopped the run). `ruling add` refuses a kind that is not in the closed ruling list, and the retired kind `assignee-keep` (`E-ITER-RULING-INVALID`); it does not refuse a kind by wave, and a kind other than `person` and `theme-owner` does not mark wave 6 stale. `assign` itself refuses nothing about rulings. `E-ITER-USAGE` (exit 2) is raised when `--run` is missing, and a folder without `state.json` is also `E-ITER-RUN-NOT-FOUND`.
