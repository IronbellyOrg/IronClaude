# Labels, issue type and fields

Loaded in create Wave 5.

Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model` parameter. (No worker is spawned in Wave 5; the rule is repeated here so every ref carries it. Workers are `~/.claude/agents/issue-worker-t3.md`, `~/.claude/agents/issue-worker-t2.md` and `~/.claude/agents/issue-worker-t1.md`, project `.claude/agents/` copy first; they run `/sc:analyze` by following `~/.claude/commands/sc/analyze.md` (project `.claude/commands/sc/analyze.md` in a checkout).)

`--create` classifies the new issue in four ways: a mode label, a GitHub issue type, the Complexity issue field of the organization and the Priority issue field of the organization (with the Project's Priority field). These are the only classifications `/sc:issue` ever sets (B7). The trigger label, which create requests by default as the watcher's discovery marker, is not a classification, and neither are the Status and the Pipeline that `--prepare` sets: only the Status and the Pipeline stay `--prepare` setup (`refs/prepare.md`). It never creates a label, an issue type or an issue field. `--claim` changes no label, type or field unless `--prepare` is typed (the rules are in `refs/prepare.md`).

## Mode label

| Mode | Label |
|---|---|
| feature | `enhancement` |
| bug | `bug` |

## Trigger label

Every created feature or bug issue requests the watcher's trigger label `issue-watch:trigger`, with or without `--prepare`. The label is the watcher's discovery marker only: it grants no assignment, Status, Pipeline or approval, and the watcher's other eligibility rules are unchanged. A repository that does not have the label gets `not applied: label missing in repo: issue-watch:trigger` and the issue is still created. The label is created by the watcher's repository setup, never by this skill.

## Issue type

The wanted issue type follows the mode and the area (`--type`):

| Mode | Area (`--type`) | Issue type |
|---|---|---|
| bug | any | Bug |
| feature | tests | Test |
| feature | any other area | Feature |

Task is never chosen. A bug in tests stays Bug, because the mode already says what the issue is. The area is recorded in `flags.md` and decides nothing else.

## Complexity field

Complexity follows depth. The value is the option name of the Complexity field of the organization, matched without regard to case:

| Depth | Value |
|---|---|
| quick | Simple |
| standard | Medium |
| deep | Complex |

## Priority field

The Priority issue field is the source of an issue's priority; the `## Priority` line of the body is a copy of it. Create step 6d (`refs/create.md`) reads the level word from the drafted body (Urgent, High, Medium or Low) and passes it in lowercase to the helper `scripts/issue_prepare.py` with `--priority`, which does the writes and the check:

- It sets the organization's Priority issue field (the POST of step 4 of the run-time list below, read back by option name) and the Priority field of the issue's live Project item (the one `updateProjectV2ItemFieldValue` mutation the helper uses for Status and Pipeline), each only when the value differs, and reads each back.
- It compares four places and prints one `priority check:` line: the issue field, the Project field, the issue's priority labels (a label named `priority` followed by a separator and a level word, for example `priority: high`) and the level of the body.
- Labels are checked, never written or removed: the repository has no priority label today, so a label that disagrees is reported as a mismatch and left alone.
- A missing organization field, option, Project, item, Project field or Project option is a `not set` line and never a STOP; nothing is created. A mismatch makes the helper print `prepare: partial`.
- A Project result that is not a confirmed absence is never `agree`: a failed read, a Project the helper cannot choose (`project_ambiguous`), a Project other than the watcher's (`project_mismatch`) and more than one live item all show `project unread` and end `unchecked (project not checked)`, and the run is `prepare: partial`. Only no Project at all, an issue that is on no Project after every membership read, and a Project without a Priority field or option stay `n/a` or `not set` as before.
- A failed read of the organization's fields or of the issue's values is never `unset`: the field items say `lookup failed`, nothing is posted, the check shows `field unread` and ends `unchecked (field not checked)`. A failed read-back after the POST ends the same way.

## At run time

1. Labels: the wanted labels are the mode label and the trigger label `issue-watch:trigger`. Intersect each with the repo labels that `scout.md` lists (create Wave 1 read them with `gh label list --repo <R> --limit 200 --json name`). Pass each kept label as its own `--label "<name>"` to `gh issue create --repo <R>`. When the inventory holds exactly 200 labels (the cap), a wanted label that is not in it is looked up by name with `gh label list --repo <R> --search "<name>" --json name` before it counts as missing; the search is fuzzy, so the label counts as present only when a returned name equals `<name>` exactly. List each missing one as `not applied: label missing in repo: <name>`. Never create one.
2. Issue type. When the wanted type is listed under `### Repo issue types` in `scout.md`, pass `--type "<name>"` to `gh issue create --repo <R>`. Otherwise omit the flag and remember `not set: issue type <name>: type missing in repo`, or `lookup failed` when the lookup recorded in `scout.md` failed.
3. After `gh issue create --repo <R>` succeeds and the draft directory is renamed to `.dev/issues/<N>/`, read the type back with `gh issue view <N> --repo <R> --json issueType --jq .issueType.name`. When `--type` was passed and the result is empty or differs, remember `not set: issue type <name>: not applied after create` (GitHub drops the type silently when the caller lacks push access).
4. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wanted value, write `.dev/issues/<N>/complexity-field.json` with the body `{"issue_field_values":[{"field_id":<id>,"value":"<option name>"}]}` and run `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json`. A POST adds a value; a PUT would replace every existing value, so it is not used. A non-zero exit remembers `not set: field Complexity <value>: write failed (<first line of the gh error>)`. After a success, read the values back with `gh api repos/<R>/issues/<N>/issue-field-values`; when the value is absent, remember `not set: field Complexity <value>: not applied after create`. When `scout.md` has no such field, remember `not set: field Complexity <value>: field not found in org`, or `lookup failed` when the lookup failed; when the field has no option equal to the value, remember `option not found`.
5. A failed type or field never stops the run once the issue exists. Print the issue URL, the directory, every `not applied` line and every `not set` line. Never create a label, a type or a field.

### Field read-back shape

For a single-select field, the read-back's `value` is an option id, not an option name. Locate the row whose `issue_field_id` equals the field id from `scout.md`, then compare `single_select_option.name` with the selected option name (without regard to case). Do not compare the numeric `value` directly with `Simple`, `Medium` or `Complex`. A failed or unparseable read-back does not prove success: report `not set: field Complexity <value>: not applied after create`.

## Output lines

```text
not applied: label missing in repo: <name>
not set: issue type <name>: <type missing in repo | lookup failed | not applied after create>
not set: field Complexity <value>: <field not found in org | option not found | lookup failed | write failed (<error>) | not applied after create>
not set: field Priority <value>: <field not found in org | option not found | lookup failed | write denied (<error>) | not applied after write | level unreadable in the draft>
not set: Project Priority <value>: <project not resolved (<no_project|project_ambiguous|project_mismatch>) | issue is not in the Project | more than one live item | field not found | option not found | write denied (<error>) | not applied after write | lookup failed | issue is closed>
priority check: field <value|unset> | project <value|unset|n/a> | labels <none|value> | body <value>: <agree|mismatch (<places>)>
not set: dependency <blocked-by | blocks> #<M>: <write failed (<error>) | not applied after create | not supported | not confirmed>
related: #<M> (<Duplicate | Overlap | Related | Blocked by | Blocks>)
dependency recorded: #<A> blocked by #<B>
now blocks claiming #<M>
related check: <I> issues read, <F> flagged, <F> judged
```

In the `dependency recorded` line #<A> is the blocked issue and #<B> the blocking one: for a Blocked by pair #<A> is the new issue, for a Blocks pair #<A> is the existing issue.

## One-time creation lines for a maintainer (default D16)

A maintainer may run these by hand, once, to add the two mode labels to a repo. The skill never runs them. Replace `<owner/repo>` with the target repo.

```bash
gh label create "bug" --repo <owner/repo>
gh label create "enhancement" --repo <owner/repo>
```

`bug` and `enhancement` are GitHub's default labels and usually exist already. Issue types and issue fields are created by an organization owner in the organization settings, never by this skill.
