# Research Notes: IronClaude and Coder evolution history, January 1 to December 8, 2026

- **Date:** 2026-12-08 (UTC)
- **Scenario:** Source-backed history of how the way of working changed across the IronClaude repository (the agent framework: commands, skills, review and coordination rules) and the Coder repository (the workspace template: where agents run, how it is built, promoted and recovered). Five research lanes run in parallel; one report and two data files come out.
- **Depth Tier:** deep (five parallel lanes, then a fresh reviewer checks the headline claims)
- **Track Count:** 5

---

## EXISTING_FILES

This folder (`/home/coder/workspaces/IronClaude/.dev/research/20261208-ironclaude-coder-evolution/`) held only an empty `findings/` directory before this run. Nothing is reused from earlier work.

Primary sources, all read-only:

- IronClaude clone: `/home/coder/workspaces/IronClaude` (remote `origin` = `https://github.com/IronbellyOrg/IronClaude`, a public fork of SuperClaude). `origin/integration` = `6051162e4488721da33219820034e28a8abb2aea`, `origin/master` = `51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998`; both match GitHub on 2026-12-08. First commit 2025-07-14 (upstream SuperClaude history).
- Coder clone: `/home/coder/workspaces/Coder` (remote `origin` = `https://github.com/IronbellyOrg/Coder`, private). `origin/main` = `e875a05ea0b93b5f2e1d736164415cf025890b85` after a fetch of remote-tracking refs on 2026-12-08. First commit 2025-05-17.
- IronOrca clone: `/home/coder/workspaces/IronOrca` (remote `https://github.com/IronbellyOrg/IronOrca`). Used only for first-implementation dates of orchestration.
- `gh` is logged in as the `ironbelly` account and can read both repositories.

IronClaude tags dated 2026 (annotated tags; tagger date):

| Tag | Tagger date (UTC) | Points at |
|---|---|---|
| `v3.9` | 2026-05-18T16:04:01Z | commit `efaa33db9` (2026-05-18T13:55:30Z) |
| `v5.0.0` | 2026-11-02T23:00:29Z | release PR 349 |
| `v6.0.0` | 2026-11-18T16:39:58Z | release PR 634 on the version line (PR 640 carried it to master) |
| `v6.1.0` | 2026-11-19T01:57:19Z | the merge PR 664; the first release squash PR 658 was reverted and redone as a merge |

The v6.1.0 release note is dated 2026-11-18 and its GitHub release is dated 2026-11-19T01:57:25Z. The report names both.

Coder tags:

| Tag | Tagger date (UTC) | Points at |
|---|---|---|
| `aidev02-v1.0` | 2026-06-22T02:55:13Z | merge of PR 92 (auto/ironclaude-bump-b97b633), commit 2026-06-19 |
| `aidev02-v2-m2` | 2026-07-09T18:28:01Z | merge of PR 122 (feat/v2-m2), commit 2026-07-05 |

Pull requests (GitHub, 2026-12-08). The first reading of this table, at about 19:10 UTC, labelled 782 and 452 as "closed (not merged)". That label was wrong: those two figures were "closed" of any kind, which includes merged. The table below uses the later, correct reading, taken by lane 5 at 20:18 UTC, and the merged totals from lane 5's full lists (757 at 19:33 UTC; the repositories kept changing after that).

| Repository | Open | Closed without merging | Merged | Merged with merge date in 2026 |
|---|---|---|---|---|
| IronClaude | 5 | 28 | 756 by search, 757 by full list | 757 |
| Coder | 15 | 65 | 390 by search, 387 by full list for 2026 | 387 |

- IronClaude's search total is one low because GitHub's search index lacks PR 1216 (merged 2026-12-04). Coder's 390 includes 3 merges of 2025-06-23.
- So few pull requests are abandoned: about one closed without merging for every 27 merged in IronClaude, and one for every 6 in Coder.
- The repositories were still changing while this ran. Lane 5's monthly counts stop at 19:33:51Z on 2026-12-08. The by-account table was taken at 20:26 UTC and shows IronClaude 758 and Coder 388.

## PATTERNS_AND_CONVENTIONS

- A fork rule governs every GitHub call: all reads name `IronbellyOrg/IronClaude`, `IronbellyOrg/Coder` or `IronbellyOrg/IronOrca` explicitly (`--repo`, a `repos/IronbellyOrg/...` API path). The public upstream (`SuperClaude-Org/SuperClaude_Framework`) is never contacted, even to read: this run treats its commits only as they appear inside the fork's own history.
- Work is read-only: no push, no `gh` write, no commit, no staging. The `git fetch` of remote-tracking refs is the only write and touches no working files.
- Findings are written to `findings/<lane>.md` as header stubs first and appended section by section. The report and the two CSV files are assembled from those files on disk, not from memory.
- The codegraph readiness check was run once for the whole run: `index_state: fresh`, `access: mcp`, `worktree_root` `/home/coder/workspaces/IronClaude`, `checked_at` 2026-12-08T19:11:35Z, degraded tokens none. Each lane received those values in its brief.

## GAPS_AND_QUESTIONS

- GitHub search caps at 1,000 results per query, so the monthly pull-request counts need subdivided queries and deduplication by repository and PR number (lane 5).
- "Ryan confirms November was when we switched to coordinators, and when Gundy, William and Phillippe joined" is operating history given by the requester. It is shown as such, next to what the repositories document, and is not presented as a documented first implementation or rollout date (lanes 2 and 4).
- The repositories record when tooling existed and when work merged. They do not record when people changed habit, so "broadly adopted" needs a source or stays unclaimed.
- IronClaude's August 2026 is quiet in the record (one automated commit, no merged pull request) and no source found so far says why.

## RECOMMENDED_OUTPUTS

| File | Lane | Content |
|---|---|---|
| `findings/scope.md` | lead | Scope notes: sources, refs, tags, what each source is |
| `findings/ironclaude-h1.md` | 1 | IronClaude, January to June |
| `findings/ironclaude-h2.md` | 2 | IronClaude, July to December |
| `findings/coder.md` | 3 | Coder, full year |
| `findings/integration.md` | 4 | Integration and operating history |
| `findings/monthly-pr-activity.md` and `findings/pr-data/` | 5 | Monthly PR counts, query and coverage record, raw data |
| `findings/review.md` | reviewer | Fresh check of headline milestones, release-versus-rollout claims and monthly counts |
| `evolution-report.md` | assembly | The one history |
| `milestone-evidence.csv` | assembly | Milestone table |
| `monthly-pr-activity.csv` | assembly | Month counts |

## SUGGESTED_PHASES

1. Five parallel research lanes, each a fresh agent that invokes `/sc:analyze` and writes its own findings file.
2. Assembly: the report and two CSV files are built from the lane files on disk.
3. One fresh reviewer re-checks the headline milestones, the release-versus-rollout claims and the monthly counts against the sources.
4. Fixes or "unresolved" marks, then the final files.

## TEMPLATE_NOTES

- These research notes use the installed research-notes template (`~/.claude/templates/modularization-template-review/research-notes_template.md`), section order kept. The lane files use the installed codebase-research and web-research templates where they fit (a header block, then Findings, Gaps, Key Takeaways).
- The reviewer report uses the installed QA templates: source-fidelity (five sections), cross-source contradictions (six sections) and consolidated findings (five sections).
- No installed template fits a chronological history with a timeline table and two CSV files, so `evolution-report.md` and the CSVs use the structure the request itself names: narrative, dated timeline table, final synthesis; and the exact columns listed for each CSV.

## AMBIGUITIES_FOR_USER

N/A. The request fixes the deliverables, the period, the lanes and the limits (no all-hands script, infographic, token analysis, ClickUp update, recommendations deck, chart or publication).
