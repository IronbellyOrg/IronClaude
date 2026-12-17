## Accuracy check for #1057

**Verdict:** out_of_date

Checked against `origin/integration` at 1148b90fa, and the pull requests merged since the issue was opened (0, list truncated: no).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "Ready currently fails the watcher Project check" (`predicates.py:300`) | still true, line moved | `src/superclaude/cli/issue_watch/predicates.py:321` `ALLOWED_STATUSES = ("Research", "Spec", "Plan", "Implement", "Debug")`; `project_check` returns `project_mismatch` for Ready |
| 2 | "The current checkout accepts Research, Spec, Plan and Debug" | changed | Integration also accepts `Implement` (`predicates.py:321`), added by commit 92337992f (issue 891, PR #944) |
| 3 | "The pipeline is a GitHub Project item single-select field named `Pipeline`" (`github.py:99-110`) | still true, line moved | `github.py:119` `pipeline: fieldValueByName(name: "Pipeline")`, read at `github.py:909` |
| 4 | "`launch.py:33-45` maps them respectively to `--stage research`, `spec`, `plan` and `debug`" | changed | `launch.py:40-46` `STAGE_OF_STATUS` also maps `Implement` to `implement`; `PROMPT_PATTERN` (`launch.py:33-37`) lists `research\|spec\|plan\|implement\|debug` |
| 5 | "map it to a claim with no `--stage`, retaining the closed prompt validation" | changed (needs new work) | `PROMPT_PATTERN` ends in a mandatory ` --stage (...)$` and `build_claim_prompt` (`launch.py:121-141`) always appends `--stage`; a no-stage form needs a new pattern branch and a `STAGE_OF_STATUS` exception |
| 6 | "The closed #891 and PR #944 describe Implement work, but this checkout's watcher does not include Implement; do not assume that precedent's runtime changes are present" | gone | They are present on integration: 92337992f (feat, #891) and d50de8e6e (PR 944 follow-up: approver-only re-arm) |
| 7 | "Ready" is a status the watcher can trigger on | changed (design conflict) | `docs/designs/issue-watcher-status-pipelines.md:9` and its table row at line 24: "Ready triggers nothing"; Ready is a source status of Implement (`predicates.py:337` `IMPLEMENT_SOURCE_STATUSES = ("Backlog", "Ready", "In review")`) |
| 8 | Claim checks, Project revalidation and launch in `cycle.py:1000-1037`, `:1055-1151` | changed, line moved and extended | `cycle.py:1004-1018` records seen Status (never Implement) and `_implement_gate`; `:1195-1248` `_revalidate` compares Status and Pipeline and re-runs `implement_source_check`; `:1289-1296` builds the prompt from the revalidated item |
| 9 | "No-stage claim uses `/sc:recommend` and its next-steps chain (`refs/claim.md:80-84`)" | still true, line moved | `refs/claim.md:102-106` on integration: "Without `--stage`: invoke `Skill sc-recommend`"; launch prompt rendered for `worktree` or `full` with optional `[--stage <stage>]` |
| 10 | "Existing Research, Spec, Plan and Debug mappings remain unchanged" (docs at `status-pipelines.md:5-23`, `watcher.md:21`) | changed | Docs on integration cover five Statuses and section 14 (Implement, `seen_status`, re-arm, `implement_level_none`); a Ready design change contradicts line 9 and the Ready row |
| 11 | "Ready Full ... runs the recommended next steps through completed work" | changed (new interaction) | If the chain reaches `/sc:implement` and the Status later moves to Implement, `implement_source_check` and the re-arm path (`cycle.py:1028-1060`) apply; a Ready claim becomes `claimed` and a Ready to Implement move needs an approver mover |
| 12 | "`generate.py` generates configuration, not the claim prompt" | still true | Not changed by #944 or #946 |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #944 | Implement Status and stepwise Status movement (issue 891) | `predicates.py`, `launch.py`, `cycle.py`, `record.py`, `docs/designs/issue-watcher-status-pipelines.md` | Adds Implement to `ALLOWED_STATUSES`, `STAGE_OF_STATUS` and `PROMPT_PATTERN`; makes Ready a source Status, not a trigger |
| #946 | Approver-only Implement re-arm (PR 944 follow-up) | `cycle.py`, `predicates.py`, `github.py` | Adds `implement_mover_check` and `status_events`; any Ready design must not weaken it |

<!-- sc:issue:accuracy-check -->
