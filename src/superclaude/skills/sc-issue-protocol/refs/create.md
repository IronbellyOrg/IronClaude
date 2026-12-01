# Create mode (`/sc:issue --create "<description>"`)

Loaded at the start of create mode. `<R>` is the origin repo (`owner/repo`), `<skill base>` the directory that holds this skill's `SKILL.md`. Files are written to `<D>` = `.dev/issues/draft-<YYYYMMDD-HHMMSS>-<slug>/` until the issue exists, then the directory is renamed to `.dev/issues/<N>/` (default D10). `<slug>` is built from the first words of the description: lower-case it, replace every run of characters other than `a-z` and `0-9` with one `-`, drop any leading or trailing `-`, cut it to at most 40 characters (dropping a trailing `-` left by the cut), and use `untitled` when nothing is left. The slug therefore holds only `a-z`, `0-9` and `-`: never `/`, `.`, `\`, a space or `..`, so `<D>` always stays directly under `.dev/issues/`.

Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model` parameter.

Workers are `~/.claude/agents/issue-worker-t3.md`, `~/.claude/agents/issue-worker-t2.md` and `~/.claude/agents/issue-worker-t1.md` (Claude Code reads the project `.claude/agents/` copy first when one exists). Load `refs/tiers.md` before the first spawn. A worker that needs a codebase pass runs `/sc:analyze` by following `~/.claude/commands/sc/analyze.md` (project `.claude/commands/sc/analyze.md` in a checkout). Every file under `<D>` starts as a copy of its template under `templates/`.

Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; every `gh api` path is `user` or starts with `repos/<R>/`, never a brace placeholder, with one exception: the T3 lookup worker's read-only GET of `orgs/<owner of R>/issue-fields` (`<owner>` is the part of `<R>` before the slash). No other `orgs/` path is allowed, and the orchestrator and the T1 and T2 workers keep the old rule. Only the orchestrator writes to GitHub: besides `gh issue create --repo <R>` and `gh issue comment <N> --repo <R>`, its only GitHub field write is the POST of `refs/labels.md` (`gh api -X POST repos/<R>/issues/<N>/issue-field-values`). The related comment goes up with `gh issue comment <M> --repo <R> --body-file <file>` on the existing issue, or is edited with `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<file>`, and the dependency writes are the POSTs of Wave 5 step 6a (`gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input <file>`). Create mode makes no ClickUp call and no self-assignment (B6).

## Wave 0: prerequisites (orchestrator)

1. `uv run --no-project python "<skill base>/scripts/origin_repo.py"` prints `<R>` from the `origin` remote; a non-zero exit is STOP `E-NO-ORIGIN`.
2. `gh auth status` must succeed; else STOP `E-GH-AUTH`.
3. Check that `<slug>` matches `^[a-z0-9]+(-[a-z0-9]+)*$`; if it does not, rebuild it by the rule above before going on. Create `<D>`.
4. Write the description to `<D>/description.md` from `templates/description.md`. An `@path` description is read from that file.

## Wave 1: lookup (issue-worker-t3, B13)

Spawn `issue-worker-t3` with the job "create lookup", `<R>`, the description's keywords, the depth (`quick`, `standard` or `deep`, which sets the search count and the body-fetch cap below) and `<D>`. The worker lists the repo's labels (`gh label list --repo <R> --limit 200 --json name`), reads the issue types of the repo (`gh api repos/<R>/issue-types`) and the Complexity field of the organization (`gh api orgs/<owner of R>/issue-fields`, the one allowed `orgs/` path; it records the id, the data type and the option names of the field named `Complexity`), looks for related issues (below) and writes `<D>/scout.md` from `templates/scout-report.md` (create section: `### Repo labels`, `### Repo issue types`, `### Complexity field`, `### Related issue candidates`). A lookup that fails is recorded as `lookup failed: <reason>` and never stops the run.

Related-issue lookup. The worker runs the depth's number of searches (quick 3, standard 5, deep 8). They are built from the description's keywords, its distinctive nouns, the paths and components it names and the labels it will carry, and each is `gh issue list --repo <R> --state all --search "<terms>" --json number,title,state,url --limit 30`. The hits are united by issue number, and each keeps the first search that returned it (the `Found by` column). The worker fetches the body and the numeric id of the hits in search-rank order, with a read-only `gh api repos/<R>/issues/<M>` GET each, for at most quick 15, standard 30, deep 45 hits; a hit beyond that cap is recorded as `not fetched`. It writes the fetched records (`number`, `title`, `state`, `url`, `id`, `body`) to `<D>/candidates.json`, runs `uv run --no-project python "<skill base>/scripts/candidate_overlap.py" --new <D>/description.md --candidates <D>/candidates.json`, and records the rows with `shortlisted: true` under `### Related issue candidates` together with the search count and the found, fetched and shortlisted counts. When every search fails, the final output says `check did not run: <reason>` and the run goes on. A lookup that found nothing is recorded as `no candidates`, and the check still counts as run. A failed or empty lookup never stops the run; what to do with the candidates is decided in Wave 1b and Wave 4.

Worker returns no file or an empty one: retry once, then STOP `E-WORKER-NO-OUTPUT` naming the path.

## Wave 1b: judge the related issues

The check runs at every depth: quick does not skip it. The judging worker follows the depth (`quick`: `issue-worker-t3`, `standard`: `issue-worker-t2`, `deep`: `issue-worker-t1` with the T1 to T2 fallback of Wave 2). Spawn it with the job "related-issue judgement", `<R>`, the depth with its judging budget (quick 5, standard 10, deep 15), `<D>` and the path `<D>/related-issues.md`. It reads the bodies of the shortlisted candidates, best score first, up to the depth's budget (quick 5, standard 10, deep 15), and writes `<D>/related-issues.md` from `templates/related-issues.md`: one ruling per judged candidate, Kind being exactly one of these:

- Duplicate: the existing issue already asks for the same outcome.
- Overlap: part of the new issue is already covered by the existing one.
- Related: same area, no shared work.
- Blocked by: the new issue cannot be done until the existing one is done.
- Blocks: an existing issue would depend on the new one.
- None: not related; it is left out of the body.

Evidence rule: Duplicate, Overlap, Blocked by and Blocks need a short quote from the new description and a short quote from the existing issue. Related needs one quote naming the shared area. A ruling missing its required quotes drops to Related when it has a shared-area quote, else to None. Title similarity alone is never evidence. A closed candidate may be ruled Duplicate, and the Why cell says that it is closed. A shortlisted candidate beyond the budget is not ruled: it goes under `## Unjudged` and the final output prints `unjudged: #<M>` for it. With no shortlisted candidate the worker still writes the file, with a `None` row. The Overlap recommendation (`post with the overlap stated` or `comment on #<M> instead`, with the reason) goes under `## Recommendation`, and each Blocked by and Blocks pair under `## Dependencies`.

Worker returns no file or an empty one: retry once, then STOP `E-WORKER-NO-OUTPUT` naming the path.

## Wave 2: settle the flags

"All flags given" means both `--mode` and `--type` were passed. When only one was passed, keep it and choose the missing one as in the "a flag missing" column (default D12).

| Depth | All flags given | A flag missing |
|---|---|---|
| quick | Take the user's flags at face value; the orchestrator writes `<D>/flags.md` | `issue-worker-t2` reads `description.md` and `scout.md` and chooses |
| standard | `issue-worker-t2` runs a quick validation of the user's flags; differences become a pushback comment posted after the issue (Wave 5) | `issue-worker-t1` chooses |
| deep | Two variants debated: the orchestrator writes `<D>/flags-user.md` (the user's flags) and `issue-worker-t1` writes `<D>/flags-t1.md` (an independent choice), then `Skill sc:adversarial-protocol` with `--compare <D>/flags-user.md,<D>/flags-t1.md --depth quick`; differences become the pushback comment (default D13) | `issue-worker-t1` runs `/sc:analyze` on the code the description touches, then chooses |

Every `issue-worker-t1` spawn in this mode (the Wave 1b related-issue judgement, the Wave 2 flag choices and the Wave 4 deep body) follows the T1 -> T2 fallback of `refs/tiers.md`: when `claude-gw-tier1b` is not served to this user, retry the same job once with `issue-worker-t2`, same inputs and output paths. The retry's spawn prompt tells the T2 worker to put `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.` in the first lines of `related-issues.md` for the judgement, of `flags.md` (or `flags-t1.md`) for a flag job and of `draft-notes.md` for a body job. Only a T2 fallback that is not served is STOP `E-TIER-UNAVAILABLE`; there is no alias fallback.

Complexity follows depth, as the issue body pairs them (default D17): `quick` = Simple, `standard` = Medium, `deep` = Complex; the value is the option name of the Complexity field.

Every choice is written to `<D>/flags.md` from `templates/flags-decision.md` (mode, type, issue type, complexity, reasons); `flags-user.md` and `flags-t1.md` use the same template. The `Issue type` row is derived by the orchestrator from the mode and the area by the rule of `refs/labels.md` (a bug is Bug, a feature in the area `tests` is Test, any other feature is Feature), after any worker returns. The issue is filed with the user's flags when the user gave them (the pushback comment explains any disagreement; the issue is not silently reclassified), else with the worker's choice.

## Wave 3: pick the template

Mode selects feature or bug; depth selects simple or complex:

| Mode | `quick` or `standard` | `deep` |
|---|---|---|
| feature | `templates/issue-feature-simple.md` | `templates/issue-feature-complex.md` |
| bug | `templates/issue-bug-simple.md` | `templates/issue-bug-complex.md` |

## Wave 4: draft the body

| Depth | Worker | Codebase pass |
|---|---|---|
| quick | `issue-worker-t3` | `/sc:analyze --depth quick` on the touched area |
| standard | `issue-worker-t2` | `/sc:analyze` (no `--depth`) |
| deep | `issue-worker-t1` | `/sc:analyze --depth deep` |

At deep depth the `issue-worker-t1` spawn falls back to `issue-worker-t2` as described in Wave 2. The worker fills the chosen template into `<D>/issue-body.md`, keeping every heading and writing "Not known yet" where the description and the codebase pass give nothing (no invented facts), except in the three required plan sections defined in the next subsection. The worker also receives `<D>/related-issues.md` and builds the body's related-issues section from it: each Related issue is linked as `#<M>` with its reason, an Overlap is stated as "Overlaps #<M>: <what is already covered>" when the issue will be posted, and each Blocked by and Blocks pair is named in words (the pair is recorded through GitHub in Wave 5 step 6a); a Duplicate or a None ruling adds nothing to the body. It lists, in `<D>/draft-notes.md` (from `templates/draft-notes.md`), under New material every addition beyond the description (assumptions included), which is kept without any question, and under Contradictions only a supported contradiction of the user's own words. A contradiction is one of exactly four categories: reversed choice (the draft reverses a choice the user stated), dropped requirement (the draft omits a requirement the user stated), changed flag (the drafted issue would not honor `--mode`, `--type` or `--depth` as given) and user-stated fact contradicted by verified code (the worker read the code and the user's stated fact is false). Each contradiction line carries its category, the user's own words in quotes (or the flag as passed) and the conflicting evidence (draft text, or a `path:line` the worker read); a line missing any of the three is recorded as New material instead. An addition that is the only evidence of a contradiction is listed under Contradictions.

Secrets rule: the drafting worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from `~/.env`, environment variables or credential files into the issue body or the notes. If the draft would contain such material, the worker leaves the value out and lists that under Contradictions (naming the place, never the value), so the contradiction question is asked.

### Required plan sections (Priority, Fix approach, Test plan)

The three sections `## Priority`, `## Fix approach` and `## Test plan` are the last three headings of every issue-body template, in that order, so an issue arrives with its plan already written and whoever picks it up only executes.

At every depth (quick, standard and deep) the worker fills `## Priority`, `## Fix approach` and `## Test plan` from its `/sc:analyze` pass; "Not known yet" is not allowed in these three sections; where the pass leaves a gap, the worker states its assumption in the section and lists it in `draft-notes.md`; every other section keeps the "Not known yet" rule.

- **Priority**: exactly one of Urgent, High, Medium or Low, then a one-line reason that names the trigger of the rule it follows from the rule set below. Never blank.
- **Fix approach**: the ordered steps to do the work; for each step the files or components it touches (taken from the `/sc:analyze` pass); the SC commands or skills to run in order (for example `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`); and the repo and the base branch.
- **Test plan**: the tests to add or change, the regression gate (the full suite, lint and sync checks), and how a reviewer verifies the result.

An assumption the worker makes where the pass leaves a gap goes under "New material" in `draft-notes.md`, one line per assumption, starting with "Assumption:". Assumptions are kept and never cause a question.

The Priority rule set is defined once, here; the templates and the workers point at it.

| Level | Trigger |
|---|---|
| Urgent | Data loss, a security exposure, or a broken release or gate with no workaround. |
| High | A documented command or gate fails, or other work is blocked. |
| Medium | Degraded behaviour with a workaround, or a planned feature. |
| Low | Cosmetic, wording, or docs only. |

Choose the highest level whose trigger the issue meets.

### Contradiction prompt rule (default D14)

Ask only when `draft-notes.md` lists a supported contradiction of the user's own description, instruction or flag: reversed choice, dropped requirement, changed flag, or a user-stated fact contradicted by verified code (each with the user's own words and the conflicting evidence), or when `<D>/related-issues.md` holds a Duplicate or an Overlap ruling. Empty notes, or notes with only `None` under both headings, and a `related-issues.md` with no Duplicate and no Overlap ruling, ask zero questions and Wave 5 posts. One or more supported contradiction items ask exactly one question (AskUserQuestion), once per run, naming every item, with the choices "keep my wording" (change the draft to honor the user's words), "keep the draft" (accept the draft's change) and "edit". A Duplicate or Overlap ruling joins that same single question (asked in plain chat when a person is present but the question tool cannot be used), which then names every ruling, and a closed candidate is named as closed. With a Duplicate ruling no new issue is created whatever the answer, and there is no "post anyway" choice: the choices are "comment on #<M> instead" (the person names which duplicate; Wave 5 step 0 posts `related-comment.md` there) and "stop" (nothing is posted). With only Overlap rulings the question first states the recommendation and its reason, and the choices are "follow the recommendation", "post with the overlap stated" and "comment on #<M> instead" (the person names which overlap). A comment goes to exactly one existing issue per run. With no person to ask (an unattended run with nobody to answer), a Duplicate stops with nothing posted (Wave 5 step 0, stop branch) and an Overlap follows its recommendation; when that recommendation is "comment on #<M> instead", the comment goes to the Overlap with the highest score. Apply the answer to `<D>/issue-body.md` before Wave 5; it changes only the contradicted items and, for an Overlap that is posted, adds the "Overlaps #<M>" statement. Related, Blocked by, Blocks and every New material item ask nothing. Every New material item, assumptions included, stays in the body and in `draft-notes.md` whatever the answer, and is listed in the final output. A worker's disagreement with a supplied flag is not a contradiction when the issue is filed with the user's flag (Wave 2, line "The issue is filed with the user's flags when the user gave them"); it stays the pushback comment of Wave 5 step 7. The full body is never shown for approval (B1).

## Wave 5: post (orchestrator, directly)

Load `refs/labels.md`.

0. No issue is created when Wave 4 ended with a Duplicate stop or with the choice "comment on #<M> instead" (an unattended Overlap that follows a "comment on #<M> instead" recommendation counts as that choice). Branch stop (a Duplicate stop, chosen or by the no-person default): post nothing, create no issue, keep `<D>` as the draft directory, print the Duplicate issue numbers with their states and the line `nothing posted`, and finish with STOP `E-DUPLICATE`. Branch comment (the chosen "comment on #<M> instead" for the one issue the person named, or the unattended Overlap recommendation): fill `<D>/related-comment.md` from `templates/related-comment.md`; find this user's earlier comment on #<M> with a read-only `gh api --paginate repos/<R>/issues/<M>/comments` GET (search every returned page before deciding that none is found), matched by the marker `<!-- sc:issue:create-related -->` and by the `Source:` line (the slug and the first 8 hex characters of the sha256 of the text of `<D>/description.md`, never the draft directory name, which changes at each run); edit it with `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<D>/related-comment.md` when one is found, otherwise post it with `gh issue comment <M> --repo <R> --body-file <D>/related-comment.md`; create no issue, print the comment URL, keep `<D>`, and finish with STOP `E-COMMENT-INSTEAD`. A comment that fails to post or to edit is STOP `E-POST-FAILED`. Steps 1 to 8 run only when no such branch applies.
1. Labels = the mode label only (`enhancement` for feature, `bug` for bug), intersected with the repo labels in `scout.md`. A missing one is listed in the final output, never created (B7). No label for the area or for the complexity is requested.
2. Issue type: the wanted type follows the rule of `refs/labels.md`. When it is listed under `### Repo issue types` in `scout.md`, the create command of step 3 gets `--type "<name>"`; otherwise omit the flag and remember `not set: issue type <name>: type missing in repo` (or `lookup failed`).
3. `gh issue create --repo <R> --title "<prefix><title>" --body-file <D>/issue-body.md --label "<label>"` (give `--label` only when step 1 kept the label; omit it when the repo lacks the label; plus `--type "<name>"` when step 2 allows it), with the prefix `[FEATURE] ` or `[BUG] ` (default D21). Failure -> STOP `E-CREATE-FAILED`; the draft directory is kept.
4. Read `<N>` from the issue URL that step 3 prints, then rename `<D>` to `.dev/issues/<N>/`.
5. Type read-back: `gh issue view <N> --repo <R> --json issueType --jq .issueType.name`. When `--type` was passed and the result is empty or different, remember `not set: issue type <name>: not applied after create`.
6. Complexity field: when `### Complexity field` in `scout.md` lists the field and an option equal to the wanted value (`quick` = Simple, `standard` = Medium, `deep` = Complex), write `.dev/issues/<N>/complexity-field.json` and run `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input .dev/issues/<N>/complexity-field.json` (body and error handling in `refs/labels.md`). A failed POST remembers `not set: field Complexity <value>: write failed (<first line of the gh error>)`. After a success, read the values back with `gh api repos/<R>/issues/<N>/issue-field-values` and remember `not set: field Complexity <value>: not applied after create` when the value is absent. A missing field remembers `not set: field Complexity <value>: field not found in org` (or `lookup failed`).
6a. Dependencies, for each Blocked by and Blocks pair of `.dev/issues/<N>/related-issues.md`. For a Blocked by pair write `.dev/issues/<N>/dependency-<M>.json` as `{"issue_id": <id of #M from scout.md>}` and run `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input .dev/issues/<N>/dependency-<M>.json`. For a Blocks pair read the new issue's id with `gh api repos/<R>/issues/<N> --jq .id`, write `.dev/issues/<N>/dependency-blocks-<M>.json` as `{"issue_id": <new id>}` and POST it to `repos/<R>/issues/<M>/dependencies/blocked_by` in the same way. Read each relationship back with the GET of the same path (`gh api repos/<R>/issues/<N>/dependencies/blocked_by`, or `repos/<R>/issues/<M>/dependencies/blocked_by` for a Blocks pair). A refusal, or a read-back without the pair, remembers `not set: dependency blocked-by #<M>: <write failed (<first line of the gh error>) | not applied after create | not supported>` (`not set: dependency blocks #<M>: ...` for the reverse direction; `not supported` when the endpoint answers 404 or 410). A refused write never stops the run, and the pair stays named in the body. Every recorded Blocks write is printed with a line `now blocks claiming #<M>`, because the claim blocker check stops a claim of #<M> while the new issue is open, so a wrong ruling can be removed.
7. Standard or deep with all flags given and a disagreement in Wave 2: write `.dev/issues/<N>/create-review.md` from `templates/create-review-comment.md` (it ends with `<!-- sc:issue:create-review -->`) and post it with `gh issue comment <N> --repo <R> --body-file .dev/issues/<N>/create-review.md`. Failure -> STOP `E-POST-FAILED`.
8. Print the issue URL, the directory, every `not applied: label missing in repo` line and every `not set` line (formats in `refs/labels.md`), one `kept without approval: <item>` line for every retained addition, and whether a contradiction question was asked and how it was answered, plus one `related: #<M> (<kind>)` line for every Related, Overlap, Blocked by and Blocks ruling, one `dependency recorded: #<A> blocked by #<B>` line for every recorded dependency, where #<A> is the blocked issue and #<B> the blocking one (`#<N> blocked by #<M>` for a Blocked by pair, `#<M> blocked by #<N>` for a Blocks pair, which also gets its `now blocks claiming #<M>` line), one `unjudged: #<M>` line for every shortlisted candidate beyond the judging budget, and the `check did not run: <reason>` line when every search failed. No ClickUp call (B6). No self-assignment. Do not stage or commit `.dev/issues/` (default D24).

A failed type, field or dependency never stops the run once the issue exists. Among steps 1 to 8 only `gh issue create --repo <R>` (`E-CREATE-FAILED`) and the pushback comment (`E-POST-FAILED`) keep their STOP codes; step 0 ends with `E-DUPLICATE` (nothing posted) or `E-COMMENT-INSTEAD` (a comment was posted or edited and no issue created), and a related comment that fails is `E-POST-FAILED`.
