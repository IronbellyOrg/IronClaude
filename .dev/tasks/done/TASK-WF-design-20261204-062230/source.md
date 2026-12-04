# Design: `/sc:issue --prepare` (issue 773)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/773 (feature, medium, 14 hours)
- Type: component design, format spec. Baseline: `origin/integration` at `6edf3355ef6b5769af343df9517d9745208374a4`.
- Inputs: `.dev/issues/773/issue-summary.md`, `.dev/issues/773/analysis/analyze-sc-issue-protocol.md`, the issue body and the 2 December owner comment ([issuecomment-7361252738](https://github.com/IronbellyOrg/IronClaude/issues/773#issuecomment-7361252738)).
- Status: design for review. No code, no GitHub write and no test ran for this document.

Grounding: index_state: fresh (checked_at 2026-12-04T05:43:53Z, projectPath `/home/coder/workspaces/worktrees/IronClaude/issue-773`); codegraph tools used: `codegraph_status`, `codegraph_files`, `codegraph_node` (`symbolsOnly:true`) and `codegraph_callers`. Every `file:line` below was read with Read in this run. The graph indexes this checkout, which was at the same commit as `origin/integration` when checked.

## 1. Scope and boundaries

**What is built.** One switch, `--prepare`, on `/sc:issue` (both modes). When the person types it, the orchestrator runs one new helper after the issue exists. The helper does only the four setup writes the owner accepted on 2 December: assign the issue to the running login, apply the watcher's trigger label to the issue, set the Project Status, set the Project Pipeline. It reads each value back and prints a `not set:` line for anything it could not write.

**What is not built (and a test pins each):**

- It never writes the `Approved` issue field, never records a per-issue grant row, never records any approval. The owner's yes for setup is not a grant (`src/superclaude/core/WORKER-CONTRACT.md`, "Issue pipeline duties": grant rows are the owner's separate chat yes).
- It never creates a label, a Project item, a Project field or a field option. It never changes `src/superclaude/cli/issue_watch/` or `src/superclaude/cli/issue_pipeline/` (the watcher stays read-only, the one Project writer `complete.py` keeps its role).
- It never runs for a watcher claim. The watcher's prompt is a closed pattern (`src/superclaude/cli/issue_watch/launch.py:33-52`, `PROMPT_PATTERN` and `NO_STAGE_PROMPT_PATTERN`, applied by `prompt_allowed`) that cannot carry any other flag.
- The whole-chain review (gap 7) is #777's work, as the 2 December owner comment says. It is not designed here.

## 2. Decisions and the evidence for each

Nine decisions, all settled. Decision 4 (report a missing Project item, never add it) was confirmed on 2026-12-04 through the coordinator (section 9.3).

**1. Interface: three new flags, none of them `--pipeline` or `--stage`.**
`--prepare` (switch), `--prepare-status <backlog|research|spec|plan|debug|ready>`, `--prepare-level <none|worktree|full|full-submit>`. The names avoid two words that already mean something else on this command: `--pipeline` is the level the claimed agent runs at now (`src/superclaude/commands/issue.md:43`), and `--stage` is the Project Status the watcher sends (`issue.md:45`). `--prepare-level` is the Project `Pipeline` field's value, which the watcher calls the level (`docs/designs/issue-watcher-status-pipelines.md:5`). Without `--prepare-status` or `--prepare-level` that field is left alone ("not requested"); `--prepare` alone assigns and labels.

**2. Helper home: a stdlib-only skill script, not a new `superclaude issue-pipeline` verb.**
`src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`, run as `uv run --no-project python "<skill base>/scripts/issue_prepare.py"` like `clickup_claim.py` (which imports only the standard library). Why not a verb next to `complete.py`: `tests/issue_watch/test_security_invariants.py:1133-1147` fails when any module in `cli/issue_watch` or `cli/issue_pipeline` other than `complete.py` and `repo_init.py` contains a write sign, and the launch guard's refused-verb list (`src/superclaude/hooks/scripts/launch-level-guard.sh:577`) would need a new entry. Both are watcher-security surfaces the issue says to leave alone. Cost: about 40 lines of Project-item query and selection are written a second time. A drift test (section 8) compares them with `complete.MOVE_MUTATION` and `github.PROJECT_ITEMS_QUERY` so the copies cannot drift silently.

**3. Where the Project id and field ids come from (open question 2 of the issue).**
No new configuration. The helper uses the rule `generate.py` already uses to write `project_id` into the watcher's per-repository config, so setup and watcher agree by construction:
1. Read the repository's Projects (`projectsV2(first: 100)`, ids only; the query is `src/superclaude/cli/issue_watch/generate.py:49-57`, the rule is `generate.py:198-209`). Exactly one: use it. Several: use `projects["<owner/name>"]` of `~/.config/superclaude/issue-watch-defaults.json` when it names one of them (`defaults.py:25-26,58`); otherwise refuse `project_ambiguous`. None: refuse `no_project`.
2. Cross-check: when a generated watcher config for this repository exists (`<config dir>/issue-watch.d/*.json` with `"repo"` equal to the repository, `generate.py:43,222-232`) and its `project_id` differs, refuse `project_mismatch`: the watcher would never see an item on the other Project. No config on this host: skip the cross-check and print `watcher config: not found`.
3. The Status and Pipeline field ids and option ids are never configured; they are read from the live item, as `complete.py` does for Status (`ITEMS_QUERY`, `complete.py:139-160`). A missing field or option is `not set: ...: option not found`; none is ever created.
4. The trigger label name is the per-repo config's `labels.trigger` when that config exists (`generate.py:233-234`), else the defaults file's `trigger_label`, else the built-in `issue-watch:trigger` (`defaults.py:29`).

**4. A missing Project item: report, never add (needs the owner: D-A).**
Nothing in `src/` adds an issue to a Project (a search for `addProjectV2ItemById` finds no match), and the owner's four accepted writes do not include "add to Project". The helper therefore refuses to touch Status or Pipeline when the issue has no live item on the resolved Project (`not set: Status <value>: issue is not in the Project`). The recorded issue events show `added_to_project_v2` entries (`tests/issue_pipeline/fixtures/recorded/README.md:14`), which suggests the Project may add issues itself; UNVERIFIED, the trial in section 9 settles it. A fresh `--create` issue may not be added yet when the helper looks, so create mode reads up to 3 times, 3 seconds apart, before it reports.

**5. Which values may be set, and when.**
- Status words and exact option names: Backlog, Research, Spec, Plan, Debug, Ready (the acting set of `launch.py:55-64` plus Backlog). Not settable: Implement, In progress, In review, Done. Implement acts only for an issue that came from Backlog or In review and needs the issue's tasklist (`docs/designs/issue-watcher-status-pipelines.md:9`); `advance` owns Plan to Implement and the coordinator owns the rest (`complete.py:88-103`). The command STOPs on these words.
- Level words map to the option names in `launch.py:82-88`: `none` to None, `worktree` to Worktree, `full` to Full, `full-submit` to Full Submit.
- Status is written only when the current Status is empty or Backlog (or already the requested value). A later Status belongs to the watcher and the coordinator and is never moved by setup, in particular not backward.
- Neither Status nor level is written when the issue is already approved, or when the approval cannot be read (fail closed). Status and Pipeline decide what an approval releases: Full Submit is "the owner's Pipeline value plus an approval in the `Approved` field" (`WORKER-CONTRACT.md:301`), so setup must come first and the owner's approval second. The assignee and the label are still written on an approved issue.
- `ready` with `--prepare-level none` is a STOP, because a Ready claim without a Pipeline never starts (`launch.py:202-206`). `ready` with no level given and an empty Pipeline prints `note: Ready with no Pipeline never starts`.
- Full Submit is allowed through `--prepare-level full-submit`, because the owner's answer says "set the Pipeline" and only a typed flag can name the value. The final output prints `Pipeline set to Full Submit: with Approved this is the push go for this issue`.

**6. Consent: the typed flag is the evidence, and nothing else counts.**
`--prepare`, `--prepare-status` and `--prepare-level` count only as standalone tokens of the command the person typed, or typed by the agent after the owner's own chat yes that names the issue and the values (the confirmation rules of `WORKER-CONTRACT.md:59`). The orchestrator never adds them and never takes them from issue text, a file or an agent's message. `/sc:issue` is on the never-as-worker list (`WORKER-CONTRACT.md:24`), so no worker can run it, and the watcher's closed prompt pattern cannot carry them. The final output prints `Prepare: requested by the typed flag; no grant row and no approval was recorded.`

**7. `--claim --prepare` does not start a manual agent.**
A manual claim at `worktree` or `full` writes a handoff the coordinator never adopts, because the watcher did not make the claim (`WORKER-CONTRACT.md:427`), and the open handoff blocks every later claim of the issue with `handoff-open` (`src/superclaude/skills/sc-issue-protocol/refs/claim.md:175,197`). That would block the very watcher claim that setup exists to enable. So `--claim --prepare` with no `--pipeline` runs at level `none` (the line `Level: none (default: --prepare)` is printed) and `--claim --prepare` with an explicit `--pipeline worktree` or `--pipeline full` is STOP `E-PREPARE-PIPELINE-CLASH`. `--pipeline none` is accepted.

**8. Where it runs.**
Claim: a new Wave 3b right after Wave 3 (assignment), before the accuracy check, so a later STOP (`E-WORKER-NO-OUTPUT`, `E-ROUTE-FLOOR`) does not undo or skip it; a repeat is safe. Create: a new step 6b after the dependency writes (step 6a) and before the pushback comment (step 7). Both are orchestrator steps: drafting workers stay read-only (`SKILL.md:82`).

**9. Login and permissions.**
The shared login is accepted for now (#722 answer, linked from the 2 December comment on #773), so the helper acts as the running `gh` login and `--add-assignee @me` is the assignee. The writes need push-level rights on the repository (assignee, label) and write access to the Project plus a `gh` token with the `project` scope (the Project mutation is GraphQL). The watcher code already knows the scope error word (`GH_ERROR_SIGNS`, `github.py:446`, `INSUFFICIENT_SCOPES`). The helper reports a denied write as `not set: ...: write denied (<first line of the gh error>)` and, for that scope error, adds `fix: gh auth refresh -s project`. Whether a login with less than admin rights can make all four writes is UNVERIFIED until the trial of section 9.

## 3. Interface (command and skill)

### 3.1 Command file (`src/superclaude/commands/issue.md`, version 1.1.0 to 1.2.0)

`argument-hint` and the Usage block gain `[--prepare [--prepare-status <backlog|research|spec|plan|debug|ready>] [--prepare-level <none|worktree|full|full-submit>]]` on both modes. The Options table gains three rows (mode: both; default: off, off, not requested). Meaning text, in plain words: "`--prepare`: the person's yes to the four setup writes for this issue (assign it, apply the watcher's trigger label, set the Project Status, set the Project Pipeline). It never sets `Approved`. `--prepare-level` is the value of the Project's `Pipeline` field that the watcher reads later; it is not `--pipeline`."

STOP rules added to the existing list (`issue.md:51-62`), each checked before Activation:

| Code | Condition | Message |
|---|---|---|
| `E-PREPARE-NEEDS-FLAG` | `--prepare-status` or `--prepare-level` without `--prepare`; `--prepare` with a value | "--prepare-status and --prepare-level need --prepare" |
| (usage) | a `--prepare-status` or `--prepare-level` value outside the lists, or no value | list the allowed values |
| `E-PREPARE-STATUS-NOT-SETTABLE` | `--prepare-status implement`, `in-progress`, `in-review` or `done` | "setup sets only Backlog, Research, Spec, Plan, Debug or Ready; the watcher and the coordinator move the others" |
| `E-PREPARE-READY-NEEDS-LEVEL` | `--prepare-status ready` with `--prepare-level none` | "a Ready issue with no Pipeline never starts" |
| `E-PREPARE-PIPELINE-CLASH` | `--claim --prepare` with an explicit `--pipeline worktree` or `full` (so also with `--submit`) | "--prepare leaves the start to the watcher; a manual launch would block its claim (handoff-open)" |

Examples added: `/sc:issue --create "<description>" --mode feature --type cli --prepare --prepare-status research --prepare-level worktree`, `/sc:issue --claim 773 --prepare --prepare-status research --prepare-level full` (runs at level `none`), `/sc:issue --claim 773 --prepare` (assign and label only).

Boundaries. Will: "With `--prepare`: assign the issue, apply the watcher's trigger label when the repository already has it, set Status and Pipeline on the issue's existing live Project item, read each back, and list everything it could not set." Will Not (added; the existing line `Write any issue field other than Complexity.` at `issue.md:104` stays word for word because `tests/skills/test_issue_protocol.py:1278,1289-1290` pin it): "Write the `Approved` field, record a grant row or any approval; add an issue to a Project; create a Project field or option; move a Status that is neither empty nor Backlog; set Status or Pipeline on an approved issue." The line "Create labels, issue types, issue fields, ClickUp tasks, or interact with any repository other than `origin`" (`issue.md:103`) stays.

The Outputs table gains `prepare.json` (the helper's JSON, both modes, written only with `--prepare`).

### 3.2 Skill (`src/superclaude/skills/sc-issue-protocol/`)

- New `refs/prepare.md` holds the whole rule set (helper call, output lines, repeat and partial-failure rules, the consent line). `refs/claim.md` and `refs/create.md` carry only the step that loads it, so the rules are written once. `SKILL.md` Files table gains `refs/prepare.md` and `scripts/issue_prepare.py`.
- `SKILL.md`: the claim list gains step "Wave 3b" and the create list gains "step 6b"; the allowed-write list (`SKILL.md:90`) gains `gh issue edit <N> --repo <R> --add-label "<name>"` and "the GraphQL read and the one Project-field mutation of `scripts/issue_prepare.py`"; the call rule (`SKILL.md:89`: every `gh api` path is `user` or `repos/<R>/...`) gains one exception for that script's `gh api graphql` calls, whose repository comes only from `<R>` passed as variables (no `{owner}` placeholder, no inline names). The Will list gains the prepare sentence; the Will Not list gains the five prohibitions of 3.1; the error table gains the five STOP codes and one row: "`--prepare` write refused, not applied, or unreadable: continue, list `not set: ...`, `status` stays `success`".
- `refs/labels.md:7` ("`--claim` changes no label, type or field") gets "unless `--prepare` is typed (`refs/prepare.md`)".
- `refs/create.md:9` and `SKILL.md:18` say create makes no self-assignment (B6); both gain "except with `--prepare`".

### 3.3 Return contract and output lines

Both modes print two more fields after their own:

```yaml
prepare: not_requested | complete | partial | failed
prepare_not_set: [<each "not set" line without its prefix>, ...]
```

`complete` means every requested item is prepared or was already; `partial` means at least one `not set` line; `failed` means the helper could not read the issue or the Project at all and wrote nothing. A `partial` or `failed` result never changes `status: success` and never stops the run: the issue and its comments exist and cannot be undone, as for the worktree warnings.

Output lines (printed by the orchestrator from the helper's stdout, in this order: assignee, label, Status, Pipeline):

```text
prepared: assignee @<login> | label <name> | Status <value> | Pipeline <value>
already: assignee @<login> | label <name> | Status <value> | Pipeline <value>
not set: assignee: <write denied (<error>) | not applied after write | lookup failed>
not set: label <name>: <label missing in repo | write denied (<error>) | not applied after write | lookup failed>
not set: Status <value>: <project not resolved (<no_project|project_ambiguous|project_mismatch>) | issue is not in the Project | field or option not found | current Status is <X> | issue is already approved | approval unreadable | write denied (<error>) | not applied after write | lookup failed>
not set: Pipeline <value>: <the same reasons without "current Status is <X>">
note: Ready with no Pipeline never starts | watcher config: not found
fix: gh auth refresh -s project
Prepare: requested by the typed flag; no grant row and no approval was recorded.
```

## 4. The helper `scripts/issue_prepare.py`

### 4.1 Call and result

```text
uv run --no-project python "<skill base>/scripts/issue_prepare.py" \
  --repo <R> --issue <N> --out <D>/prepare.json \
  [--status <word>] [--level <word>] [--membership-reads <1..3>] [--config-dir <dir>]
```

Standard library only (`argparse`, `json`, `re`, `subprocess`, `time`). Every `gh` call is an argument list with no shell, a 60 second timeout, and at most 20 calls in all. Stdout is the output lines of section 3.3, ending with `prepare: complete|partial|failed`; `--out` receives the same facts as JSON (`repo`, `issue`, `project_id`, one `{item, state, detail}` row per requested item, `prepare`). Exit codes: 0 the helper ran (any `prepare` value), 2 bad arguments (nothing ran, nothing written), 1 the issue could not be read at all (nothing written). The orchestrator never reads the issue body, a title or a comment through this helper, and the helper never prints one: it prints only logins, label names that match `[A-Za-z0-9 :._/-]{1,50}`, option names from the closed lists and the first line of a `gh` error cut to 200 characters.

### 4.2 Steps, in order

1. **Validate** (no `gh` call yet). `--repo` must match the pattern `complete.py:131` uses; `--issue` an integer from 1 to 999999999; `--status` and `--level` one of the closed words of decision 5; anything else exits 2.
2. **Read the issue**: `gh issue view <N> --repo <R> --json state,assignees,labels` and `gh api user --jq .login` (the same read `complete._own_login` makes). A closed issue gets every requested item `not set: ... issue is closed` and no write.
3. **Read the approval**, only when `--status` or `--level` was given: `gh api --method GET repos/<R>/issues/<N> --jq <projection>`, the same call and the same `issue_field_values` match on `Approved` and `Yes` that the watcher's re-read makes (`github.py:82-87`, `argv_reread` at `github.py:429-439`). A failed or unparseable read means `approval unreadable`: no Status or Pipeline write.
4. **Assignee.** The running login is among the assignees: `already`. Otherwise `gh issue edit <N> --repo <R> --add-assignee @me`, then read the assignees back. In claim mode Wave 3 has already assigned, so this reads `already`.
5. **Label.** Read the repository's labels (`gh label list --repo <R> --json name --limit 500`, the call of `repo_init.argv_label_list`, `repo_init.py:58-69`); a full list of 500 is `lookup failed`, as in `repo_init.py:100-103`. Trigger label already on the issue: `already`. Not in the repository: `not set: label <name>: label missing in repo` (never created here; the watcher's first run creates it, `repo_init.py:108-117`). Otherwise `gh issue edit <N> --repo <R> --add-label "<name>"` and read the labels back.
6. **Project item**, only when `--status` or `--level` was given. Resolve the Project id by decision 3. Read the issue's Project items (up to 5 pages of 100, the paging rule of `complete._items`, `complete.py:271-304`) with a query that asks, per item, for `id`, `isArchived`, `project { id }`, the field `Status` and the field `Pipeline` (each with its id and its options) and the item's current Status and Pipeline values. Select the one non-archived item whose project id is the resolved one (`complete._select`, `complete.py:307-350`, and `predicates.live_item`, `predicates.py:547-550`): none is `issue is not in the Project` (after the bounded re-reads of decision 4), more than one is `more than one live item`. Field and option ids must match `[A-Za-z0-9_=-]{1,200}` (`complete.py:133`).
7. **Writes, Pipeline first, Status last** (Status is what makes an approved issue act, so a failure between the two leaves the issue inert at Backlog, never at an acting Status with a wrong level). Each write is skipped when the current value already equals the wanted one (`already`), when a precondition of decision 5 fails (its `not set` reason), or when the option name is not in the field's options. The mutation text is the one of `complete.MOVE_MUTATION` (`complete.py:162-166`), sent with `projectId`, `itemId`, `fieldId` and `optionId` as variables.
8. **Read back** with the same items query. A value that is not the wanted one is `not applied after write`.
9. **Print and write `--out`.** `prepare: complete` when no `not set` line exists, `partial` when one does, `failed` when step 2 or 6 could not read anything.

### 4.3 What the helper is not allowed to do (each is a test, section 8)

- Any `gh` call whose argument list contains the word `Approved`, `label create`, `addProjectV2ItemById`, `deleteProjectV2Item`, `createProjectV2Field` or a `PUT`, `PATCH` or `DELETE` method.
- More than one mutation per field per run, or a mutation on a field id other than the ids it read for the names `Status` and `Pipeline`.
- A write when step 3 did not print "not approved", and any argument list that names a repository other than the `--repo` it was given or contains `{owner}` (the checks `test_security_invariants.py` already applies to the watcher's argument lists).
- Reading or printing an issue title, body or comment.

### 4.4 Repeat safety

The helper reads first and writes only the difference, so a second run on a prepared issue makes zero writes and prints four `already:` lines. A run that stopped half way is finished by running the same command again. It never removes a label, an assignee or a Project value.

## 5. Wiring in claim and create

```text
person types /sc:issue ... --prepare [--prepare-status S] [--prepare-level L]
        |
        v   command STOP rules (section 3.1), then Activation
  claim: Waves 0-3 (blocker check, assign)        create: Waves 0-5 step 6a (issue, type, Complexity, dependencies)
        |                                                   |
        v                                                   v
  Wave 3b: issue_prepare.py  <--- same helper, same refs/prepare.md ---> step 6b: issue_prepare.py
        |  (reads state, writes only the difference, reads back)           (--membership-reads 3)
        v
  claim: Wave 4 onward (accuracy check, next steps, post, level none)       create: step 7 onward, final output
        |
        +--> final output: prepared / already / not set lines, "Prepare: ..." line, two return-contract fields

Never written by this path: Approved, a grant row, any approval, a label, a Project item.
The watcher later reads: assigned + trigger label + Approved (set by the owner) + live item Status + Pipeline.
```

**Claim, Wave 3b (`refs/claim.md`, new, between Wave 3 and Wave 4).** Runs only when `--prepare` was typed. The orchestrator loads `refs/prepare.md`, runs the helper with `--membership-reads 1`, saves stdout lines for the final output and the file as `<D>/prepare.json`. A helper exit of 1 or 2 is one warning line (`prepare unchecked: <reason>`, like `criteria handoff unchecked` at `claim.md:86`) and never a STOP, because the Wave 3 assignment already happened. The `Level:` line follows decision 7. No existing wave, STOP, blocker check, estimate step or handoff rule changes. A claim without `--prepare` runs byte-for-byte as today.

**Create, step 6b (`refs/create.md`, new, after step 6a and before step 7).** Runs only when `--prepare` was typed and the issue exists. Same helper call with `--membership-reads 3`. It never runs for the Duplicate stop or the comment-instead branch of step 0, because no issue exists then. The final output (step 8) prints the helper lines after the `not set:` lines of the classification, and the two new return-contract fields.

**The `Level:` rule with `--prepare` (claim).** With no `--pipeline`, `<L>` is `none` and the printed line is `Level: none (default: --prepare)`. The rule of `claim.md:107` ("with `--pipeline` omitted the level is picked from the issue") is bypassed only when `--prepare` is present. `--pipeline none` prints no level line, as today.

**The final output.** After the existing items, one `Prepare:` block: the helper lines, then `Prepare: requested by the typed flag; no grant row and no approval was recorded.` When `--prepare-level full-submit` was written, the extra line of decision 5. The block never says the issue is "ready to run": it says what was set and that the owner's `Approved` is still needed.

## 6. Failure and repeat matrix

| Situation | Helper behaviour | Result |
|---|---|---|
| First run, issue unassigned, no label, item at Backlog with no Pipeline, not approved | writes Pipeline, then Status, assigns, labels, reads back | four `prepared:`, `complete` |
| Same command again | zero writes | four `already:`, `complete` |
| `--prepare` alone | assigns and labels only; Status and Pipeline "not requested" (no approval read, no Project read) | two lines, `complete` |
| Trigger label missing in the repository | label not created | `not set: label <name>: label missing in repo`, `partial` |
| Issue not in the Project (after the re-reads) | no Status or Pipeline write | `not set: ... issue is not in the Project`, `partial` (open point D-A) |
| Two live items on the Project, or Project unresolved | no Status or Pipeline write | `more than one live item` or `project not resolved (...)`, `partial` |
| Watcher config names another Project | no Project write | `project_mismatch`, `partial` |
| Current Status is Research, In review or anything but empty or Backlog | Status not moved; Pipeline still written | `not set: Status <v>: current Status is <X>`, `partial` |
| Issue already has `Approved` = Yes | Status and Pipeline not written; assignee and label written | `issue is already approved`, `partial` |
| Approval read fails | Status and Pipeline not written | `approval unreadable`, `partial` |
| Wanted option absent from the field | nothing written for that field | `field or option not found`, `partial` |
| A write is refused (no rights, token without `project` scope) | other items still tried | `write denied (<error>)`, `fix: gh auth refresh -s project` for the scope error, `partial` |
| Write accepted but read-back differs | reported, not retried | `not applied after write`, `partial` |
| Issue closed | no writes | every item `issue is closed`, `partial` |
| Helper cannot read the issue or the Project at all | no writes | `failed` |
| Bad arguments | exits 2 before any `gh` call | claim or create prints `prepare unchecked: <reason>` |

In every row the claim or create keeps `status: success` and its other results; the issue, comments and handoff are never rolled back.

## 7. Files to change

Edit only under `src/superclaude/`, `tests/` and `docs/`; run `make sync-dev` and `make verify-sync`; never stage anything under `.claude/` or `.dev/issues/`.

| Path | Change |
|---|---|
| `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` | new: the helper of section 4 (about 250 lines, standard library only). Write no literal `gh api` or `gh pr` text in it (use argument lists such as `["gh", "api", ...]`), because the write-verb audit below scans every file under the skills folder |
| `src/superclaude/skills/sc-issue-protocol/refs/prepare.md` | new: the rules of sections 3.3, 4 and 6 in the skill's own wording |
| `src/superclaude/commands/issue.md` | section 3.1 (version 1.2.0) |
| `src/superclaude/skills/sc-issue-protocol/SKILL.md` | section 3.2 |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md` | Wave 3b, the `Level:` rule with `--prepare`, the two return-contract fields |
| `src/superclaude/skills/sc-issue-protocol/refs/create.md` | step 6b, the B6 sentence, the two return-contract fields |
| `src/superclaude/skills/sc-issue-protocol/refs/labels.md` | line 7 sentence |
| `docs/designs/sc-issue-command.md` | add a short "`--prepare` (issue 773)" section; at implementation time grep its lines about what create and claim write (it mentions Complexity and field writes in 16 places) and fix any that say nothing else is ever written |
| `tests/skills/test_issue_prepare.py` | new (section 8) |
| `tests/commands/test_issue_command.py`, `tests/skills/test_issue_protocol.py` | new pins for the flags, STOP codes, boundaries, refs and return-contract fields |
| `tests/skills/test_worker_contract.py` | the write-verb registry `WRITE_VERB_CLASSIFICATION` (`test_every_write_verb_hit_is_classified`, `test_classification_table_has_no_stale_entries`, lines 4295-4304) keys each `gh api` or `gh pr` line of the skills, commands and agents folders by exact text. Every new line that names `gh api` (in `refs/prepare.md`, `refs/claim.md`, `refs/create.md`, `SKILL.md`) needs a `never-worker` entry, and each existing entry whose line is reworded (`SKILL.md:89,90` are two) must be re-keyed or the stale-entry test fails |

Not changed, and a test keeps it so: everything under `src/superclaude/cli/`, `src/superclaude/hooks/`, `src/superclaude/core/WORKER-CONTRACT.md`.

## 8. Test plan

**New `tests/skills/test_issue_prepare.py`** (loads the script with `importlib.util.spec_from_file_location`, as `tests/skills/test_clickup_claim.py:28` does; a scripted fake `gh` in the style of `World` in `tests/issue_pipeline/test_complete.py:61-119`; no network, no sleep: the wait is a parameter set to 0). Each case below fails if the behaviour breaks:

1. First run on a fresh issue: Pipeline mutation before Status mutation, both with the ids read from the fake Project, assignee and label added, read-back lines, `prepare: complete`.
2. Second run: zero mutations and zero `--add-*` calls, four `already:` lines.
3. `--prepare` alone: no Project read, no approval read.
4. Not in the Project: no mutation; with `--membership-reads 3` exactly 3 reads; the item appearing on read 2 is then used.
5. Zero live items because every item is archived, two live items, an item on another Project: each refused with its own reason.
6. Project resolution: one Project; several plus a defaults map entry; several without one (`project_ambiguous`); none (`no_project`); a watcher config with another id (`project_mismatch`); a config directory with no config (`watcher config: not found`).
7. Approval: `Approved` = Yes gives no Status and no Pipeline mutation but still assigns and labels; an unreadable or unparseable approval read gives no Status and no Pipeline mutation.
8. Status guard: current Status Backlog or empty is moved; Research, In review and Implement are not; Implement, In progress, In review and Done are refused as arguments (exit 2).
9. Option or field missing on the Project: no mutation, `field or option not found`.
10. Label missing in the repository: no `label create` call, `label missing in repo`; a 500-row label list is `lookup failed`.
11. Denied writes: assignee, label and Project each refused in turn, the others still written, `write denied (...)`, the scope error adds the `fix:` line, `prepare: partial`.
12. Read-back differing from the write: `not applied after write`.
13. Closed issue: no writes.
14. Safety scan over every argument list the fake saw in every case above: none contains `Approved`, `label create`, `addProjectV2ItemById`, `deleteProjectV2Item`, `createProjectV2Field`, a PUT, PATCH or DELETE method, `{owner}` or a repository other than `--repo`; every mutation is the text of `complete.MOVE_MUTATION`; at most 1 mutation per field per run.
15. Drift guard: `complete.MOVE_MUTATION` equals the helper's mutation text; the helper's items query asks for `fieldValueByName(name: "Status")` and `fieldValueByName(name: "Pipeline")` as `github.PROJECT_ITEMS_QUERY` does; the helper's approval projection uses `predicates.APPROVAL_FIELD_NAME` and `APPROVAL_FIELD_VALUE`; the level words map to the keys of `launch.PIPELINE_ARGS`; the Status words are the keys of `launch.STAGE_OF_STATUS` plus `Ready` and `Backlog`.
16. Watcher prompts cannot carry the flags: every prompt `launch.build_claim_prompt` can return fails to match once `--prepare` is appended, and `launch.prompt_allowed("/sc:issue --claim 9 --pipeline none --stage research --prepare")` is False.
17. Output hygiene: no issue title, body or comment text reaches stdout or `--out` (the fake serves a canary string in them, as `CANARY` does in `test_complete.py:28`).

**Pins in the existing files.**

- `tests/commands/test_issue_command.py`: the three flags in the usage line, `argument-hint` and Options table; the five STOP codes; the `--pipeline` row text unchanged; the Will and Will Not lines of section 3.1; a claim with `--prepare` and an explicit `--pipeline full` is refused.
- `tests/skills/test_issue_protocol.py`: `refs/prepare.md` is listed in the Files table and loaded by Wave 3b and step 6b; the return contract names `prepare` and `prepare_not_set` in both modes; `Write any issue field other than Complexity.` is still present in both files (`test_issue_protocol.py:1278,1289-1290` stay green unchanged); the Will Not list names `Approved`, a grant row, adding to a Project and approved issues; the `--prepare` default level line.
- `tests/skills/test_worker_contract.py`: the registry changes of section 7.
- Regression, unchanged: `tests/issue_watch/test_security_invariants.py` (the writers test at `:1140-1150` stays green because the helper is outside `cli/`), `tests/issue_pipeline/test_complete.py`, `tests/issue_watch/test_launch.py`.

**Gate (proposed, not run):** the focused files above, then `uv run pytest`, `make lint`, `make sync-dev`, `make verify-sync`.

## 9. Live trial, permissions and open points

### 9.1 The one trial (needs the owner's separate go; this document is not that go)

Purpose: answer open question 3 of the issue (can a login with less than admin rights make the four writes) and check the unverified facts below. It needs one new throw-away test issue on `IronbellyOrg/IronClaude`, created and prepared under the login the owner names.

1. Run `/sc:issue --create "<test description>" --mode feature --type other --depth quick --prepare --prepare-status research --prepare-level worktree`.
2. Read back, from GitHub and not from the command's own output: the assignee, the trigger label, the Project Status and Pipeline, and that `Approved` is unset.
3. Run the same command again on the issue (`/sc:issue --claim <N> --prepare ...` is the claim form); expect zero writes and four `already:` lines.
4. Record, in the issue the trial belongs to: which login ran it and its repository and Project roles; whether the issue reached the Project by itself within 9 seconds; the exact `not set` lines of any denied write.
5. Close the test issue (the owner's choice whether to keep it).

### 9.2 Unverified, and what each one changes

| Fact | Why it matters | How it is handled until the trial |
|---|---|---|
| A login with less than admin rights can assign, label and write Project fields | open question 3 | the helper reports a denied write per item and never stops; the trial settles it |
| The `gh` token carries the `project` scope | the Project mutation is GraphQL | scope error maps to `fix: gh auth refresh -s project` |
| New issues reach the Project by themselves | decision 4 | create reads 3 times, then reports `issue is not in the Project` |
| The issue read exposes `Approved` as `issue_field_values` rows with `issue_field_name` | the approval guard | the watcher reads it this way (`github.py:82-87`), but no live read was made for this design; an unparseable read is `approval unreadable` and blocks the Status and Pipeline writes (fail closed) |
| The trigger label exists in the repository | the label step | never created here; reported as missing |
| The Project's Status has a Backlog option and its Pipeline has None, Worktree, Full and Full Submit | decision 5 | the watcher's own tables name them (`launch.py:82-88`); a missing option is reported |

### 9.3 Point D-A: settled (coordinator relay, 2026-12-04)

**Answer: report only.** The helper does not add an issue to the Project, and the four accepted writes stay four. Option 2 below is not built. The decision text that led to it is kept for the record.

**Context.** Nothing in `src/` adds an issue to a Project, and the owner's four accepted writes do not include it. Status and Pipeline cannot be set on an issue that is not on the Project, so a person must add it by hand unless the Project adds issues itself (not verified).
**Question.** When an issue is not on the Project, should `--prepare` add it, or only report it?
- Report only (recommended): no new write is invented; the helper prints `not set: Status <value>: issue is not in the Project`, and the person adds it or the Project's own auto-add does. Revisit after the trial shows whether auto-add exists.
- Add it: one more outward write (`addProjectV2ItemById`) is added to the helper and to the "never" list of section 4.3, and the owner's four-write answer is widened to five. Needs Project write access for the login.

### 9.4 Full Submit: kept as designed (coordinator relay, 2026-12-04)

`--prepare-level full-submit` is allowed. It writes half of the Full Submit push go (the other half is the owner's `Approved`, `WORKER-CONTRACT.md:301`), so it works only when typed and prints the warning line of decision 5. If the owner wants it removed, delete the word from the closed list; nothing else changes.

## 10. Acceptance criteria mapping and handoff

| Acceptance criterion of the issue | Where this design meets it |
|---|---|
| Record the owner's and Ryan's answers on which items an agent may set and under which login | The 2 December owner comment (four setup writes; `Approved` stays the owner's; login "accepted for now" through #722). Ryan's own assent is not recorded in that comment and is not assumed here. Decisions 6 and 9 |
| Define where the Project and field ids come from before any Project write | Decision 3 (repository's Projects, defaults map, watcher-config cross-check, field and option ids read live) |
| One `/sc:issue --create` or `--claim` invocation performs the permitted setup, including the agreed Backlog-to-Research move | Sections 3 and 5; the Status guard of decision 5 allows exactly "empty or Backlog" to the requested Status |
| The command stops before `Approved`; any grant is recorded only from the owner's actual yes | Section 1 (never `Approved`, never a grant row), decision 5 (no Status or Pipeline write on an approved issue), decision 6 (consent line), test 14 |
| Review the whole chain after the related answers | Not in this design: folded into #777 by the 2 December owner comment |

**Next step for the claimed agent.** `next-steps.md` holds one step (this design), so the chain ends here. A later `/sc:workflow` on this file, then `/sc:implement`, would build sections 3 to 8; the live trial of section 9 follows only on the owner's go. The 14-hour estimate in the issue summary still holds: 2 hours (this design), 5 helper and wiring, 4 tests, 2 docs, sync and review fixes, 1 trial. The registry re-keying of section 7 sits inside the test hours.

## Revision 1

- Replaces package: TASK-WF-design-20261204-055333 (archived under .dev/tasks/archive/TASK-WF-design-20261204-055333/)
- Review report: .dev/reflect/pre-design-20261204055955/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
