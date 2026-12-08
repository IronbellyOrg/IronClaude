<!-- Lane 5 findings: monthly merged pull request counts for IronClaude and Coder, 2026-01 to 2026-12-08 -->
<!-- Written with /sc:analyze --focus quality --depth deep --format report. Status: complete; UNVERIFIED marks anything no source showed. -->

# Lane 5: Monthly merged pull request counts, 2026-01-01 to 2026-12-08

## 1. Header

- **Lane:** 5 of 5 (monthly merged pull request counts)
- **Period covered:** merges from 2026-01-01 through 2026-12-08
- **Date written:** 2026-12-08
- **Time of the query run (UTC):** monthly fetches 2026-12-08T19:47:12Z to 19:47:52Z; control totals 19:49:20Z to 19:51:12Z; full merged lists, Coder 19:47:34Z (REST) and IronClaude 19:52:05Z (GraphQL) and 19:52:53Z (REST); December re-check 19:53:12Z to 19:53:52Z. The latest merge in either data set is IronClaude PR 1254 at 2026-12-08T19:33:51Z (Coder: PR 578 at 19:28:37Z). **December counts include only pull requests merged up to 19:33:51Z on December 8.** A check at 20:27Z found two merges after that cut-off: IronClaude PR 1255 at 20:13:43Z and Coder PR 596 at 20:21:48Z. They are not counted here; anyone re-running later will get a higher December figure for both repositories.
- **Method:** read-only measurement (`/sc:analyze --focus quality --depth deep --format report`). No source file was edited, nothing was committed, staged or pushed, and no `gh` call wrote anything. Every GitHub call named `IronbellyOrg/IronClaude` or `IronbellyOrg/Coder`.
- **Sources:** the GitHub API (the `gh` command line tool, version 2.103.3), used three ways: `gh pr list` per month, the search API for control totals, and a full list of merged pull requests with no date filter. The local clones `/home/coder/workspaces/IronClaude` (`origin/integration` at `e9c4459d`, `origin/master` at `51f0c9a1`, as of 19:41Z) and `/home/coder/workspaces/Coder` (`origin/main` at `e875a05e`) were used only for the cross-check in section 6.
- **Raw data:** `/home/coder/workspaces/IronClaude/.dev/research/20261208-ironclaude-coder-evolution/findings/pr-data/` holds one JSON file per repository per month (`IronClaude-2026-05.json`, `Coder-2026-05.json`, and so on), a `control/` folder with the full lists, search totals and fetch logs, the script `count_prs.py` that computes every table below, and `check_report.py`, which re-derives the monthly tables in this file from the saved JSON and fails if a cell disagrees (last run: 52 rows, no mismatch). Re-run them with `uv run python -I count_prs.py <that folder> --csv <output>` and `uv run python -I check_report.py <that folder> <this file>`.
- **Codegraph:** index_state=fresh, checked_at=2026-12-08T19:11:35Z; degraded: none (readiness values supplied by the lead for this run). No codegraph lookup was needed: nothing here depends on code structure.

## What this file establishes

- **IronClaude: 757 distinct pull requests merged in 2026, Coder: 387.** Every month is an exact count. The numbers match a full list of merged pull requests taken without a date filter, month by month, in both repositories.
- **Both repositories were quiet early in the year and busy late.** IronClaude went from 24 in September to 67 in October to 282 in November. Coder went from 9 in August to 91 in September and 108 in October.
- **Volume is not value.** In Coder, 82 of 387 merges (21 percent) were opened by automation, mostly one-line version bumps, and in December 14 of 19 merges were automated. In IronClaude no automation opened any merged pull request, but 241 of 757 (32 percent) were titled as documentation or chores and 12 were release promotions and merge-backs.
- **One pull request is absent from GitHub's search index.** IronClaude PR 1216 (merged 2026-12-04) is in the full list of merged pull requests but in no search result, so a count taken from search totals alone would be one low. The December count of 174 comes from the full list.
- **The figures are a snapshot.** December covers December 1 to 8 up to 19:33:51Z. Two pull requests had merged by 20:27Z and are not counted: IronClaude PR 1255 and Coder PR 596.

## 2. Method

### 2.1 The queries

One `gh pr list` query per repository per month, 24 in all. Each query covers a window that starts on the day before the month and ends the day after it, so that a boundary-day pull request cannot be missed whichever way GitHub reads the dates:

```text
gh pr list --repo IronbellyOrg/IronClaude --state merged --search "merged:2026-04-30..2026-06-01" --limit 1000 \
  --json number,mergedAt,mergedBy,baseRefName,headRefName,author,title,mergeCommit,additions,deletions,changedFiles
```

Windows used (`merged:<start>..<end>`): January `2025-12-31..2026-02-01`, February `2026-01-31..2026-03-01`, March `2026-02-28..2026-04-01`, April `2026-03-31..2026-05-01`, May `2026-04-30..2026-06-01`, June `2026-05-31..2026-07-01`, July `2026-06-30..2026-08-01`, August `2026-07-31..2026-09-01`, September `2026-08-31..2026-10-01`, October `2026-09-30..2026-11-01`, November `2026-10-31..2026-12-01`, December `2026-11-30..2026-12-08`. `--limit 1000` lets `gh` page through up to 1,000 results. No month returned 1,000 rows: the largest file was IronClaude November with 325 rows, so no month is capped.

A control total per month came from the search API, using the exact calendar range:

```text
gh api -X GET search/issues -f q='repo:IronbellyOrg/IronClaude is:pr is:merged merged:2026-05-01..2026-05-31' --jq '{total_count, incomplete_results}'
```

`incomplete_results` was `false` in every month for both repositories.

A third source is a full list of merged pull requests with no date filter: `gh pr list --repo <repo> --state merged --limit 1000 --json <same fields>` (390 rows for Coder) and, for IronClaude, the same list through GraphQL (`pullRequests(states:MERGED, first:100)`, paged to the end, 757 rows). The `--limit 1000` route is itself capped at 1,000 results, so it is a complete list only because both repositories are under that number; the GraphQL route pages to the end. For IronClaude both routes were taken and agree on every pull request number, merge time and base branch.

### 2.2 How each pull request was assigned to a month

By the month of its own `mergedAt` field, which GitHub records in UTC (Coordinated Universal Time): the first seven characters, for example `2026-11-26T03:40:57Z` gives `2026-11`. The date range in a GitHub search is inclusive on both ends, so a pull request merged on the first or last day of a month is returned by two neighbouring monthly queries. The file a pull request arrived in was ignored; only its `mergedAt` decided its month.

The search day boundary was checked and does follow UTC: for four boundary days (2026-09-30, 2026-10-01, 2026-11-30 and 2026-12-01) a one-day search for IronClaude returned 3, 3, 9 and 38, equal to the number of pull requests whose `mergedAt` falls on that UTC date in the full list.

Measured effect: IronClaude's 12 files hold 819 rows for 757 distinct pull requests, so 62 rows were repeats or out-of-month arrivals; Coder's 12 files hold 415 rows for 387 distinct pull requests, so 28 were. Examples: IronClaude PR 250 (merged 2026-09-30T19:59:48Z) is in both the September and the October file; Coder PR 115 (merged 2026-07-01T14:27:16Z) is in both the June and the July file.

### 2.3 Deduplication

By repository plus pull request number. After deduplication every pull request appears exactly once in its `mergedAt` month. No pull request in either repository was merged before 2026-01-01 and counted here; Coder's 3 merges of 2025-06-23 (PRs 1, 2 and 3) are in its full list but out of period.

### 2.4 What counts

Any pull request in state "merged", whatever its base branch (`integration`, `master`, `main`, a feature branch or any other). Closed-but-unmerged pull requests, draft or not, do not count.

### 2.5 Two problems met, and how they were handled

1. **The REST core API budget ran out once** (5,000 calls per hour, shared with other work on this machine). The first IronClaude pass stopped at November, and one later step hit a GraphQL 502 error. Affected months were re-fetched after the budget reset at 19:52:16Z. The fetch log (`control/<repo>-fetch-log.jsonl`) records every fetch with a status and a time stamp. Only the final fetch of each month was used.
2. **One merged pull request is missing from GitHub's search index.** IronClaude PR 1216 (merged 2026-12-04T21:46:48Z into `integration`) is in both full lists but in no search result: the December search total is 173 where the full list has 174, and a search for its number returns a different pull request. It was added to the December file from `gh pr view 1216 --repo IronbellyOrg/IronClaude` with the same fields. No other month in either repository shows a gap between the search total and the full list. The omission was still there at a re-check at 20:19Z. At that re-check the search total for December read 174, but for another reason: PR 1255 (merged 20:13:43Z, after the cut-off) is indexed and PR 1216 is not. So the search figure of 174 and the count of 174 in this report are different sets of pull requests.

Earlier, faulty runs also overwrote control files twice (a shell quoting error produced empty totals, and an intermediate query window was wrong); all control files were re-created by the final pass at 19:47Z to 19:53Z. Only the final files exist on disk.

## 3. Headline monthly table

Distinct pull requests merged, by UTC month of the merge. Every base branch counts.

| Month | IronClaude merged PRs | Coder merged PRs | Combined | Full or partial month | Coverage note |
|---|---|---|---|---|---|
| 2026-01 | 1 | 0 | 1 | Full | Exact. Search total 1 and 0; full list 1 and 0. |
| 2026-02 | 3 | 0 | 3 | Full | Exact. Search total 3 and 0; full list 3 and 0. |
| 2026-03 | 15 | 0 | 15 | Full | Exact. Search total 15 and 0; full list 15 and 0. |
| 2026-04 | 7 | 0 | 7 | Full | Exact. Search total 7 and 0; full list 7 and 0. |
| 2026-05 | 76 | 31 | 107 | Full | Exact. Search total 76 and 31; full list 76 and 31. |
| 2026-06 | 90 | 33 | 123 | Full | Exact. Search total 90 and 33; full list 90 and 33. |
| 2026-07 | 18 | 18 | 36 | Full | Exact. Search total 18 and 18; full list 18 and 18. |
| 2026-08 | 0 | 9 | 9 | Full | Exact. Search total 0 and 9; full list 0 and 9. IronClaude had no merge at all in August. |
| 2026-09 | 24 | 91 | 115 | Full | Exact. Search total 24 and 91; full list 24 and 91. |
| 2026-10 | 67 | 108 | 175 | Full | Exact. Search total 67 and 108; full list 67 and 108. |
| 2026-11 | 282 | 78 | 360 | Full | Exact. Search total 282 and 78; full list 282 and 78. |
| 2026-12 | 174 | 19 | 193 | Partial (December 1 to 8) | Exact as of 19:33:51Z on December 8. IronClaude: the search total was 173 at run time because PR 1216 is missing from the search index; the full list gives 174. Coder: search total 19, full list 19. Pull requests merged later on December 8 are not included (two more had landed by 20:27Z: IronClaude PR 1255 at 20:13:43Z and Coder PR 596 at 20:21:48Z). |
| **2026 total** | **757** | **387** | **1,144** | | |

"Search total" is the `total_count` of the search API for that calendar month (section 2.1). "Full list" is the count of merged pull requests whose `mergedAt` falls in that month in the undated full list.

Control totals for the whole year, from the search API: IronClaude `merged:>=2026-01-01` 756, `merged:<2026-01-01` 0, no date filter 756. Coder `merged:>=2026-01-01` 387, `merged:<2026-01-01` 3, no date filter 390. The 12 monthly search totals add up to 756 for IronClaude (one short of 757, the missing PR 1216) and to 387 for Coder.

The lead's starting figures were 755 merged for IronClaude and 387 for Coder (recorded in `findings/scope.md`, written 19:15:42Z). Coder agrees at 387. IronClaude is 757 here. The difference of two is fully explained: one pull request was merged after that figure was taken (PR 1254 at 19:33:51Z), and the search index does not hold PR 1216 (section 2.5). Checked at 20:20Z: the search index holds PR 1254 and the newer PR 1255 but not PR 1216, and its year total reads 757, which is the 758 merges so far minus the one it lacks.

## 4. Base-branch breakdown

### 4.1 IronClaude (default branch: `integration`)

| Month | Total | Into `master` | Into `integration` | Into `feat/tdd-spec-merge` | Into `346Claude-integration` | Into `IB-Lea/swarm-pr06-safe-discovery` | Into any other base | Merged into a base other than the default |
|---|---|---|---|---|---|---|---|---|
| 2026-01 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 2026-02 | 3 | 2 | 0 | 0 | 0 | 0 | 1 | 3 |
| 2026-03 | 15 | 13 | 0 | 1 | 0 | 0 | 1 | 15 |
| 2026-04 | 7 | 0 | 0 | 7 | 0 | 0 | 0 | 7 |
| 2026-05 | 76 | 75 | 0 | 1 | 0 | 0 | 0 | 76 |
| 2026-06 | 90 | 90 | 0 | 0 | 0 | 0 | 0 | 90 |
| 2026-07 | 18 | 18 | 0 | 0 | 0 | 0 | 0 | 18 |
| 2026-08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09 | 24 | 24 | 0 | 0 | 0 | 0 | 0 | 24 |
| 2026-10 | 67 | 67 | 0 | 0 | 0 | 0 | 0 | 67 |
| 2026-11 | 282 | 176 | 89 | 0 | 5 | 5 | 7 | 193 |
| 2026-12 | 174 | 2 | 172 | 0 | 0 | 0 | 0 | 2 |
| **2026** | **757** | **480** | **308** | **11** | **5** | **5** | **9** | **449** |

The 9 pull requests in "any other base": `Ironbelly/IBv1.4` 1, `fix/v2.20-WorkflowEvolution` 1, `346GPT-integration` 1, `zz-ruleset-selftest` 1, and one each into `IB-Lea/swarm-pr01-context`, `IB-Lea/swarm-pr02-raw`, `IB-Lea/swarm-pr03-next-command`, `IB-Lea/swarm-pr04-provider-inputs` and `IB-Lea/swarm-pr05-provenance`.

The `IB-Lea/swarm-pr...` bases are one stacked change by one author, merged between 2026-11-23T21:30Z and 21:36Z: twelve "slice" pull requests (PRs 739 to 750), each merged into the slice before it. Slices 1 and 11 went into `master`. Slices 2 to 6 were merged into the slice before them, which is why those five bases appear once each. Slice 6 (`swarm-pr06-safe-discovery`) is the base of the other 5 (slices 7, 8, 9, 10 and 12), which is why it has its own column. They are counted once each here, as GitHub counts them.

Reading: for most of the year `integration` was the default branch in name only. Work was merged into `master` from January to October, except April, when 7 pull requests went into the `feat/tdd-spec-merge` branch. No pull request was merged into `integration` before 2026-11-17. The first 9 (PRs 615 to 627, the 6.0.0 clean-up by clayphi) were merged that evening, and from then on `integration` took nearly everything: in the week of November 23 to 29 it took 160 merges against 50 into `master`. In December 172 of 174 merges went there. So 449 of 757 (59 percent) were merged into a base other than the default branch, almost all of them into `master`.

### 4.2 Coder (default branch: `main`)

| Month | Total | Into `main` | Into `feat/v2-m2` | Into `v3` | Into any other base | Merged into a base other than the default |
|---|---|---|---|---|---|---|
| 2026-01 to 2026-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05 | 31 | 27 | 0 | 4 | 0 | 4 |
| 2026-06 | 33 | 27 | 5 | 1 | 0 | 6 |
| 2026-07 | 18 | 13 | 5 | 0 | 0 | 5 |
| 2026-08 | 9 | 8 | 0 | 0 | 1 | 1 |
| 2026-09 | 91 | 89 | 0 | 0 | 2 | 2 |
| 2026-10 | 108 | 108 | 0 | 0 | 0 | 0 |
| 2026-11 | 78 | 78 | 0 | 0 | 0 | 0 |
| 2026-12 | 19 | 19 | 0 | 0 | 0 | 0 |
| **2026** | **387** | **369** | **13** | **5** | **3** | **18** |

The 3 pull requests in "any other base": one each into `fix/rc-a-boot-cardinality`, `docs/orca-gap-story-6-1` and `worktree-workflow-optimization`.

Reading: Coder nearly always merged into `main`. Only 18 of 387 (5 percent) went elsewhere: the `v3` line in May and June (last merge 2026-06-24, PR 98), and the `feat/v2-m2` feature branch in June and July. That branch was then merged into `main` by PR 122 on 2026-07-06, and the tag `aidev02-v2-m2` points at that merge commit. From October on every merge went into `main`.

Note for anyone counting from the clone: Coder has no release or promotion pull requests in the sense of one long-lived branch merged into another. PR 249 (2026-09-28, "releases promote the proven AIDev02 candidate") and PR 362 (2026-10-22, "candidate builds, release retention and re-pin writer") describe releases as workflow-driven image builds, so the "promotion" class in section 5 is empty for Coder. The only branch-to-branch merge of that kind all year is PR 122.

## 5. Concentration flags

### 5.1 The rules, so the classification can be re-run

Each pull request gets exactly one class. The rules are applied in order and the first match wins. They are in `count_prs.py` (function `classify`), with a self-test (`uv run python -I count_prs.py --self-test`).

1. **Automated**, if any of these holds:
   - R1: the author account is flagged as a bot (`author.is_bot` is true);
   - R2: the head branch begins with `auto/`, `dependabot/` or `renovate/`;
   - R3: the author login is `dependabot`, `dependabot-preview` or `renovate-bot`.
2. **Promotion or merge-back**, if not automated and the head branch and the base branch are `integration` and `master` in either order (R4: `integration` into `master` is a release promotion; R5: `master` into `integration` is the merge-back that follows it).
3. **Other maintenance**, if neither of the above and any of these holds:
   - R6: the title type is `chore`, `docs`, `style`, `lint`, `format` or `refactor`. The type is the word at the start of the title, up to the first `:` or `(`.
   - R7: the title begins with `Merge pull request`, `Merge remote-tracking branch` or `Rebase from`.
   - R8: the title begins with `Revert`.
4. **Work** is everything else: `feat`, `fix`, `test`, `ci`, `perf` and titles with no type word.

"Excluding" means the headline count minus the three flagged classes, which equals "work".

The headline count stays inclusive: every merged pull request counts there.

### 5.2 IronClaude per month

| Month | Total | Automated | Promotion or merge-back | Other maintenance | Excluding the three | Titles with a `docs` type | Titles with a `chore` type | Work (`feat`, `fix`, `test`, `ci`, other) |
|---|---|---|---|---|---|---|---|---|
| 2026-01 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 2026-02 | 3 | 0 | 0 | 0 | 3 | 0 | 0 | 3 |
| 2026-03 | 15 | 0 | 0 | 0 | 15 | 0 | 0 | 15 |
| 2026-04 | 7 | 0 | 0 | 0 | 7 | 0 | 0 | 7 |
| 2026-05 | 76 | 0 | 0 | 24 | 52 | 6 | 17 | 52 |
| 2026-06 | 90 | 0 | 0 | 18 | 72 | 8 | 10 | 72 |
| 2026-07 | 18 | 0 | 0 | 6 | 12 | 4 | 2 | 12 |
| 2026-08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-09 | 24 | 0 | 0 | 3 | 21 | 1 | 2 | 21 |
| 2026-10 | 67 | 0 | 0 | 17 | 50 | 8 | 6 | 50 |
| 2026-11 | 282 | 0 | 7 | 102 | 173 | 76 | 9 | 173 |
| 2026-12 | 174 | 0 | 5 | 71 | 98 | 71 | 3 | 98 |
| **2026** | **757** | **0** | **12** | **241** | **504** | **174** | **49** | **504** |

The `docs` and `chore` columns count title types across all classes in the month (in December the three `chore`-titled merge-backs are in them), so they are not extra classes. In IronClaude, `docs` (174) and `chore` (46 outside the promotion class) make up most of the 241 in "other maintenance".

**Automated: none.** No merged IronClaude pull request in 2026 has a bot author, and none has an `auto/`, `dependabot/` or `renovate/` head branch. All 757 were opened by five human accounts.

**Promotion and merge-back: 12, all from November 18.** Nine promotions of `integration` into `master` (PRs 640, 658, 664, 854, 856, 876, 911, 1229 and 1248) and three merge-backs of `master` into `integration` (PRs 1223, 1237 and 1250, all on December 8). November holds 7 and December 5.

What the rule does **not** catch, and why it matters little: the 5.0.0 release went from a version branch into `master` (PR 349, 2026-11-02, and PR 351), and the 6.0.0 and 6.1.0 version bumps (PRs 634 and 657) went into `integration`. These fall into "other maintenance" by their `chore(release)` title. One of the 12 promotions, PR 664, is the 6.1.0 release redone: PR 658 was squash-merged by mistake and reverted by PR 662 within three hours, then PR 664 merged it properly. So 6.1.0 accounts for three of November's merges.

**Other maintenance: 241, concentrated in November and December.** By title type inside the class:

- November, 102: 76 `docs`, 16 `refactor`, 9 `chore`, 1 `revert`. Of the 16 `refactor` pull requests, 13 are the 6.0.0 and 6.1.0 removals by clayphi between November 17 and 18 (PRs 615 to 632, 650, 653 and 656: they remove commands, command-line pipelines and skills, for example "remove /sc:spawn" and "remove the prd command-line pipeline"). Anyone who counts removing retired commands as product work should move those 13 to "work".
- December, 71: all 71 have a `docs` title.

The `docs` titles in these two months are a mix, judged from the titles alone: records of decisions, evidence and live checks (33 in November, 22 in December, for example PR 586 `docs(observe): record the live questions test and the synthetic load test`), design and plan documents (4 in November, 17 in December), issue handoff records (1 and 5), and other documentation such as onboarding and testing guides (38 and 27).

### 5.3 Coder per month

| Month | Total | Automated | Promotion or merge-back | Other maintenance | Excluding the three | Titles with a `chore` type, all classes | Titles with a `docs` type, all classes | Work (`feat`, `fix`, `test`, `ci`, other) |
|---|---|---|---|---|---|---|---|---|
| 2026-01 to 2026-04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-05 | 31 | 0 | 0 | 21 | 10 | 18 | 3 | 10 |
| 2026-06 | 33 | 5 | 0 | 15 | 13 | 14 | 6 | 13 |
| 2026-07 | 18 | 5 | 0 | 4 | 9 | 6 | 3 | 9 |
| 2026-08 | 9 | 6 | 0 | 1 | 2 | 6 | 0 | 2 |
| 2026-09 | 91 | 11 | 0 | 15 | 65 | 14 | 12 | 65 |
| 2026-10 | 108 | 14 | 0 | 17 | 77 | 19 | 10 | 77 |
| 2026-11 | 78 | 27 | 0 | 6 | 45 | 26 | 6 | 45 |
| 2026-12 | 19 | 14 | 0 | 2 | 3 | 14 | 2 | 3 |
| **2026** | **387** | **82** | **0** | **81** | **224** | **117** | **42** | **224** |

In Coder the `chore` column mostly counts the automated version bumps, which all carry a `chore(deps)` title: in December all 14 `chore` titles are automated. So it is not a measure of human maintenance; the "other maintenance" column is.

**Automated: 82, all from June 18.** By month: 5, 5, 6, 11, 14, 27 and 14 from June to December. Two bot accounts opened 78 of them, and 4 more have a human author on an `auto/` branch (rule R2). All 82 were merged by a person's account (`ironbelly` 65, `clayphi` 17), and the second automation's workflow file states that nothing merges automatically.

- `app/github-actions` (65 merged): 58 `chore(deps): bump IronClaude pin to <hash>`, opened from `.github/workflows/ironclaude-upstream-monitor.yml` on head branches `auto/ironclaude-bump-<hash>` (first merged PR 91 on 2026-06-18, last PR 600 on 2026-12-08), and 7 `chore(d0011): refresh drifted APT pins` from a weekly workflow (`auto/d0011-apt-pins-*`, workflow first added 2026-06-02).
- `app/ironbelly-upstream-monitor` (13 merged, all from 2026-12-02): version bumps for tools pinned in the workspace image, on `auto/upstream/*` and `auto/release-verifier/*` branches (for example `chore(deps): bump gh to 2.106.1`). This automation came with PR 462, "one central upstream monitor for every pinned outside component", merged 2026-11-05; its workflow file says it runs daily at 04:23 UTC.
- Human-authored on an `auto/` branch (4), classed as automated by rule R2 alone: PR 423 (an IronClaude pin bump opened by a person on 2026-10-31) and three `auto/orca-pin-*` pull requests that move the workspace to a new build of the Orca agent tool (PRs 440, 468 and 547). The rule is mechanical: it reads the branch name, not who pressed the button.

**Promotion: none** (section 4.2).

**Other maintenance: 81.** Most are task and release housekeeping with a `chore` title in May and June (18 of May's 31 merges, 9 of June's 33), and planning records with a `docs` title in September and October (12 and 10).

### 5.4 What this changes about the reading

| Month | IronClaude total | IronClaude excluding flags | Coder total | Coder excluding flags |
|---|---|---|---|---|
| 2026-05 | 76 | 52 | 31 | 10 |
| 2026-06 | 90 | 72 | 33 | 13 |
| 2026-07 | 18 | 12 | 18 | 9 |
| 2026-08 | 0 | 0 | 9 | 2 |
| 2026-09 | 24 | 21 | 91 | 65 |
| 2026-10 | 67 | 50 | 108 | 77 |
| 2026-11 | 282 | 173 | 78 | 45 |
| 2026-12 | 174 | 98 | 19 | 3 |

Months that change most in reading ("excluding flags" = the headline count minus automated, promotion and other maintenance):

- **Coder November and December.** The headline shows 78 then 19; excluding flags it is 45 then 3. In December 14 of 19 merges were automated version bumps, so "19 merges in eight days" does not mean the pace of people's work held up.
- **IronClaude November and December.** 282 and 174 become 173 and 98. The rise is real but smaller than the headline: work (`feat`, `fix`, `test`, `ci` and untyped titles) went from 21 in September to 50 in October to 173 in November. December's 98 in eight days is already half of November's 173.
- **Coder May and June.** 31 and 33 become 10 and 13: most merges were task housekeeping and release gate clean-up.

## 6. Cross-checks

### 6.1 Three GitHub sources against each other, per month

"Search total" is the search API `total_count` for the calendar month. "Fetched" is the deduplicated count from the 12 monthly `gh pr list` files, by `mergedAt` month (the headline). "Full list" is the number of merged pull requests whose `mergedAt` falls in the month in the undated list.

| Month | IronClaude: search | Fetched | Full list | Coder: search | Fetched | Full list |
|---|---|---|---|---|---|---|
| 2026-01 | 1 | 1 | 1 | 0 | 0 | 0 |
| 2026-02 | 3 | 3 | 3 | 0 | 0 | 0 |
| 2026-03 | 15 | 15 | 15 | 0 | 0 | 0 |
| 2026-04 | 7 | 7 | 7 | 0 | 0 | 0 |
| 2026-05 | 76 | 76 | 76 | 31 | 31 | 31 |
| 2026-06 | 90 | 90 | 90 | 33 | 33 | 33 |
| 2026-07 | 18 | 18 | 18 | 18 | 18 | 18 |
| 2026-08 | 0 | 0 | 0 | 9 | 9 | 9 |
| 2026-09 | 24 | 24 | 24 | 91 | 91 | 91 |
| 2026-10 | 67 | 67 | 67 | 108 | 108 | 108 |
| 2026-11 | 282 | 282 | 282 | 78 | 78 | 78 |
| 2026-12 | **173** | 174 | 174 | 19 | 19 | 19 |
| **2026** | **756** | **757** | **757** | **387** | **387** | **387** |

The three sources agree in 23 of the 24 repository-months. The one disagreement is IronClaude December: the search index lacks PR 1216 (section 2.5). The fetched count and the full list agree in every month, for both repositories, and every pull request number in the full list for 2026 appears in one of the monthly files, and the reverse. The search totals in the table are those read at run time (19:49Z to 19:51Z); a re-check at 20:19Z gave 174 for IronClaude December because PR 1255 had been merged in between, and the index still lacked PR 1216.

Additional controls: for IronClaude the full list was taken twice by two different APIs (REST and GraphQL), 757 each, with identical pull request numbers, merge times and base branches.

### 6.2 Against the local clones' merge commits on the default branch

The brief's command, `git log --merges --format='%ad' --date=format:'%Y-%m' origin/integration` (and `origin/main` for Coder), counts merge commits by the author date in the time zone the commit was recorded with. Most are recorded in US Eastern time: 315 of IronClaude's 436 merge commits (220 at -05, 95 at -04) and 344 of Coder's 393 (251 at -04, 93 at -05); the rest are UTC (68 and 40) or Central time (53 and 9). Months where the two clone columns differ by one to four are month-boundary shifts: a merge just after midnight UTC on the first of a month is still the previous evening in US Eastern time, so it lands in the month before (for example IronClaude PRs 249 and 252, merged 2026-10-01T01:56Z and 05:27Z, are dated September 30 in Eastern time). The second clone column gives the same merge commits by UTC.

| Month | IronClaude merged PRs | Clone `origin/integration`: merge commits (author date, recorded zone / UTC) | Coder merged PRs | Clone `origin/main`: merge commits (author date, recorded zone / UTC) |
|---|---|---|---|---|
| 2026-01 | 1 | 1 / 1 | 0 | 0 / 0 |
| 2026-02 | 3 | 4 / 4 | 0 | 0 / 0 |
| 2026-03 | 15 | 15 / 15 | 0 | 0 / 0 |
| 2026-04 | 7 | 11 / 11 | 0 | 0 / 0 |
| 2026-05 | 76 | 9 / 9 | 31 | 33 / 33 |
| 2026-06 | 90 | 0 / 0 | 33 | 37 / 37 |
| 2026-07 | 18 | 0 / 0 | 18 | 23 / 23 |
| 2026-08 | 0 | 0 / 0 | 9 | 10 / 10 |
| 2026-09 | 24 | 26 / 25 | 91 | 114 / 110 |
| 2026-10 | 67 | 58 / 59 | 108 | 115 / 119 |
| 2026-11 | 282 | 90 / 86 | 78 | 60 / 60 |
| 2026-12 | 174 | 222 / 226 | 19 | 1 / 1 |
| **2026** | **757** | **436 / 436** | **387** | **393 / 393** |

The clone count is not a count of merged pull requests, and the differences go both ways.

**Where the clone is lower.** Two causes:

1. **Squash merges leave no merge commit.** A squash merge lands as one ordinary commit, so `git log --merges` does not see it. Each pull request's own merge record tells which method was used. Of IronClaude's 757 merged pull requests, 363 have a merge commit as their merge record and 394 a squash commit. By month (merge commit / squash commit): May 8 / 68, June 0 / 90, July 0 / 18, September 24 / 0, October 53 / 14, November 79 / 203, December 174 / 0. That is why the clone shows 0 merge commits for June and July while 90 and 18 pull requests were merged: every one was squash-merged.
2. **The clone's count follows the default branch's history, not the pull requests.** Two things follow. First, a merge commit can be on the default branch without belonging to a pull request merged into it. Second, some pull request merge commits are on no main branch at all: 739 of the 757 are reachable from `origin/integration` and 736 from `origin/master`, and 18 from neither. Most of those 18 were merged into intermediate branches that were squash-merged when they landed, so their content arrived as part of another commit: the IB-Lea stack (PRs 741 to 750), the `346Claude-integration` and `346GPT-integration` branches (PRs 474, 484, 490 to 493) and the ruleset self-test branch (PR 830). One is different: PR 667 (the 6.1.0 post-release notes, merged 2026-11-19T03:35Z into `integration`) has a squash commit that is on neither branch. Why it is gone is UNVERIFIED; the 6.1.0 release was merged, reverted and merged again around that time (PRs 658, 662, 664).

**Where the clone is higher.** `git log --merges` counts every merge commit in the history, not only pull request merges. IronClaude December shows 226 merge commits against 174 pull requests, and Coder September and October 114 and 119 against 91 and 108. The surplus is branch-update merges ("Merge remote-tracking branch 'origin/integration' into ironbelly/issue-954", "Merge branch 'main' into feat/..."), which are commits made inside a pull request's branch and carried into the default branch when it merges. IronClaude November is lower, not higher (90 against 282), because 203 of that month's pull requests were squash-merged and so left no merge commit, while all 174 of December's have merge commits. Of IronClaude's 436 merge commits on `integration` in 2026, 360 have a "Merge pull request #N" subject and 76 are something else. Of Coder's 393 on `main`, 329 are "Merge pull request #N" and 64 are something else.

A caution on counting squash merges by title. An ordinary commit whose title ends in `(#N)` is often a squash merge, but not always: from December 2026 IronClaude branches carry follow-up commits that cite an issue the same way (for example four commits titled "fix(workflow): ... (#1147)"), so a count of such titles on `integration` (471 for the year, 53 in December) overstates squash-merged pull requests. The figures in this section come from each pull request's own merge record instead.

**Coder, specifically.** The clone is higher than the pull request count in May to August (33, 37, 23, 10 against 31, 33, 18, 9) because of update merges, and because pull requests merged into `v3` (PRs 25 to 28 and 98) and into `feat/v2-m2` (13) were carried into `main` as merge commits that `git log --merges origin/main` counts. May is the exception in the other direction: 18 of its 31 pull requests were squash-merged into `v3`, and those 18 squash commits are not on `main` at all. It is lower in November and December (60 against 78, 1 against 19) for two reasons:

1. **Squash merges became the usual method.** By each pull request's own merge record (merge commit / squash commit): September 91 / 0, October 99 / 9, November 55 / 23, December 1 / 18. Of December's 19 merged pull requests, 18 were squash-merged and one (PR 600) has a merge commit, which is the single merge commit the clone shows.
2. **The Coder clone is three merges behind GitHub.** Its `origin/main` is at `e875a05e` (PR 593, merged 18:42Z) while GitHub's `main` is at `1fa76f91` (PR 578, merged 19:28Z). PRs 576, 580 and 578 are on GitHub and not in the clone. 16 of December's 19 pull requests are in the clone.

The IronClaude clone was current when measured at 19:41Z: `origin/integration` and `origin/master` then equalled GitHub's branch tips (`e9c4459d` and `51f0c9a1`), and all 172 December pull request merge commits that lie on `integration` were present. It has moved since: another session on this machine fetched it, and by 20:27Z it held the merge of PR 1255 (tip `f035e054`). The table's clone counts come from the list saved at 19:41Z (`control/<repo>-merges-default.tsv`), so a reader re-running the clone command now gets one more IronClaude merge commit for December (223 by the literal command, against 222 in the table).

**Conclusion.** The local clone is a poor instrument for this count, in both directions. The GitHub full list, cross-checked against search totals, is the source of the headline numbers.

## 7. What drove important changes in volume

Only changes where the pull request records themselves show the cause. Each point names the evidence.

### 7.1 Coder: July to August fall (18 to 9), then a gap

July's last merge was PR 133 on 2026-07-12. All 9 August merges happened on one day, 2026-08-03, between 15:12Z and 20:35Z. Six of them were automated, merged within three minutes of each other, and three of those carry July dates in their branch names (`auto/d0011-apt-pins-20260713`, `-20260720`, `-20260727`), so they had waited. August's human-authored count is 3. The next merge after August 3 was PR 151 on 2026-09-11, so Coder had five and a half weeks (August 4 to September 10) with no merge. What happened in that time is outside this lane's evidence; the records show only that work resumed on September 11 with three "Track A" story pull requests (PRs 151 to 153).

### 7.2 Coder: August to September rise (9 to 91), and October (108)

Three things, all visible in the records:

1. **Work on the Orca agent tool.** Among work-class pull requests (titles of type `feat`, `fix`, `test` or `ci`), the `orca` scope is the largest in September and October: 23 and 31, against 9 and 21 for `aidev02` (the workspace template). The first `orca`-scoped pull request of any type is PR 160 on 2026-09-18 ("prepare private opt-in derivative and runtime").
2. **A second regular author.** `clayphi`'s first Coder merge is PR 282 on 2026-10-02. In September 80 pull requests were opened by `ironbelly` and none by `clayphi`; in October 50 by `ironbelly` and 45 by `clayphi`.
3. **More automation.** Automated merges went from 6 in August to 11 in September and 14 in October (section 7.4).

September's 91 merges came on 15 days, the first on September 11. Its busiest day, September 25 with 20 merges, holds 5 planning records for the Orca bundle work (PRs 205, 217, 220, 221, 223: PRD, epics, stories and architecture) and 4 more pull requests with an `orca` scope.

Pull requests opened by people (not flagged as bots) are 80 in September and 95 in October, against 3 in August: the rise is people's work, not automation.

### 7.3 Coder: November fall in people's work, December fall overall

Pull requests opened by people (bots removed) fell from 95 in October to 54 in November to 5 in December (through December 8), a fall of more than 40 percent and then more than 90 percent. In the same time automated merges rose from 14 to 27, their highest month, and were 14 of December's 19. So the headline count of 78 for November hides a large fall in people's pull requests that automation partly offset.

The subject changed as well: among work-class pull requests the `orca` scope fell from 31 in October to 8 in November, while `aidev02` (the workspace template itself) stayed near 20 a month.

### 7.4 Coder: the automation ramp

Pull requests titled "bump IronClaude pin" began on 2026-06-18 (PR 91). By month there were 6 in June, 5 in July, 2 in August, 10 in September, 13 in October, 23 in November and 1 in December (60 in all, 58 of them opened by the bot). The series moves with IronClaude's own merge count: IronClaude merged 90 in June, 18 in July, none in August, then 24 in September, 67 in October and 282 in November. The bumps are opened by a workflow in the Coder repository (`.github/workflows/ironclaude-upstream-monitor.yml`), so IronClaude's activity adds to Coder's count. The second automation, the upstream monitor that came with PR 462 (merged 2026-11-05), produced its first merges on 2026-12-02 and 13 by December 8.

### 7.5 IronClaude: April to May and June rise (7 to 76 to 90)

May's merges began on May 12 and came on 15 days. May 17 alone had 14, among them a lint and format clean-up in five parts (`fix/ci-rot-pr1` to `pr5`, together about 526 changed files). June spread 90 merges over 18 days. Most are titled `feat` or `fix`: 26 and 21 in May, 36 and 33 in June.

One account did almost all of it: `ironbelly` authored 76 of 76 in May and 86 of 90 in June. `clayphi`'s first IronClaude merge is PR 123 on 2026-06-03. One other account has a single merge in the year, `alirezaftz` (PR 26, 2026-04-21).

Pull requests were larger then than in October: the median pull request changed 32 files in May, 20 in June and 11 in October. November and December are large again (38 and 44 files), so pull request size alone does not explain the year's end.

### 7.6 IronClaude: July to August fall (18 to 0)

All 18 July merges fell between July 1 and July 7, 16 of them on July 6 and 7. The last was PR 223 on 2026-07-07. Nothing merged from July 8 to September 10, about nine weeks. The next merge was PR 224 on 2026-09-11. September's 24 merges then came on 10 days through September 30, at 1 to 4 a day. What caused the pause is outside this lane's evidence.

### 7.7 IronClaude: September to November rise (24 to 67 to 282), and December

1. **More authors.** By month, merges per author account:

   | Month | `ironbelly` | `clayphi` | `IB-Lea` | `swill-ib` |
   |---|---|---|---|---|
   | 2026-09 | 18 | 6 | 0 | 0 |
   | 2026-10 | 46 | 21 | 0 | 0 |
   | 2026-11 | 174 | 90 | 14 | 4 |
   | 2026-12 | 144 | 27 | 1 | 2 |

   `clayphi` had merged in IronClaude since June but became a second large contributor in October and November. Two logins first appear in late November: `IB-Lea` (first merge PR 739, 2026-11-23) and `swill-ib` (first merge PR 760, 2026-11-24). `ironbelly` itself went from 46 merges in October to 174 in November. Whether these logins are the people the requester named is not something this lane can confirm.

2. **A new branch pattern: one branch per issue.** Head branches named `<login>/issue-<N>` (the author's login, then an issue number) are 0 of 67 in October, 83 of 282 in November (58 distinct issue numbers) and 161 of 174 in December (86 distinct issue numbers). The first is PR 358 (`ironbelly/issue-330-ponytail-plugin`), merged 2026-11-04. One pull request per issue means more pull requests for the same body of work. Coder shows the same pattern later and smaller: 17 in November and 5 in December, none before.

3. **Records merged as their own pull requests.** `docs`-titled pull requests went from 8 in October to 76 in November and 71 in December. December has more `docs` titles (71) than `feat` (64) or `fix` (24).

4. **A release and a change of target branch.** The 6.0.0 clean-up was the first work merged into `integration`: 9 pull requests on 2026-11-17 (section 4.1). The 6.0.0 release went from `integration` into `master` the next day, PR 640. Both branches then took work for a week; the last ordinary merge into `master` was PR 855 on 2026-11-26, and every ordinary merge since has gone into `integration`. Promotions of `integration` into `master` and their merge-backs appear from November 18: 7 in November, 5 in December.

5. **Merges come in bursts.** November's 282 came on 26 days, with 43 on November 26. December's 174 came on 7 days (December 1 to 5, 7 and 8), with 48 on December 3 and 38 on December 1.

The work-class count (`feat`, `fix`, `test`, `ci`) rises as well: 21 in September, 50 in October, 173 in November and 98 in the eight days of December. So the rise is partly more people, partly work split into more pull requests, partly records shipped separately, and partly more work merged. This lane cannot say how much of the last is new work and how much is the same work in smaller pieces.

## 8. Caveats

**What the counts do not show**

- **Value, size or difficulty.** A one-line version bump and a 2,000-file change each count as one. The median pull request changed from 11 files (October) to 44 files (December) in IronClaude, so a count of merges says nothing about how much changed.
- **Work done without a merge.** Issues, reviews, design debates, failed or abandoned pull requests and unmerged work do not appear. GitHub's search totals for state, read at 2026-12-08T20:18Z: IronClaude 5 open and 28 closed without merging, against 756 merged; Coder 15 open and 65 closed without merging, against 390 merged (all time). So few pull requests are abandoned: about one closed-unmerged for every 27 merged in IronClaude and one for every 6 in Coder. (The scope notes give 782 and 452 "closed-unmerged". Those figures are close to "closed" of any kind, 785 and 455 now, and should not be read as abandoned pull requests.)
- **The same work counted more than once.** A stacked change counts each layer (the IB-Lea stack is 12 merges of one change). A release that was merged, reverted and merged again counts three times (6.1.0: PRs 658, 662, 664). A pull request redone after review can appear twice under two numbers.
- **Whether merged work was used.** A merge shows that a change landed, not that anyone ran it.
- **Who did the work.** Author and merger are GitHub accounts. Agents and automation commit under a person's account unless they use a bot account, so a "human-authored" count is really "not flagged as a bot". Many IronClaude titles of November and December name agent workflows (worker contract, coordinator, issue pipeline, sweep), which suggests that agents opened at least some of these pull requests under human accounts, but this lane cannot tell from the pull request data which merges those were.
- **December is eight days.** 193 merges in December 1 to 8 is about 24 a day combined, against 12 a day in November (IronClaude alone 21.8 against 9.4). The eight days include a weekend with 8 merges in all (Saturday December 5 and Sunday December 6). The rate covers too few days to compare with a full month: 154 of the 193 fell on December 1 to 4, 8 on the weekend, and 31 on December 7 and 8.

**Limits of the classification (section 5)**

- The rules read the title type, the branch names and the bot flag. They do not read the content. A `docs` pull request can carry code and a `feat` pull request can be pure record-keeping.
- `docs` is classed as maintenance. In IronClaude a design record or a worker contract can be the main product of the work, so "excluding maintenance" understates November and December for anyone who counts those as real output. The headline count does not depend on this.
- Release pull requests that do not go between `integration` and `master` (the 5.0.0 release, PRs 349 and 351; the version bumps 634 and 657) fall under "other maintenance", not "promotion".
- The four human-authored `auto/` pull requests in Coder (PRs 423, 440, 468, 547) are classed as automated by their branch name. Reclassifying them would change the automated column of no month by more than 3 (October 1, November 3) and no headline count at all.
- "Renames, mass moves and file reorganizations" were not classified separately, as the brief listed them among maintenance to flag. They are caught only when the title type is `chore`, `docs` or `refactor`. Large ones escape the rule: the four biggest IronClaude pull requests of the year by file count are PR 876 (13,632 files, a release promotion), PR 873 (12,861, `docs(eval)`), PR 1229 (10,342, a release promotion) and PR 308 (10,089 files, titled only "Clean up", which counts as work). Work-class pull requests with 300 or more changed files number 24 in IronClaude, from PR 378 (308 files) to PR 673 (2,831). UNVERIFIED: how many of those are moves of existing files rather than new content; this lane did not read file lists.

**Limits of the sources**

- GitHub's search index is not a complete list. It lacks at least one merged pull request (IronClaude PR 1216), so a count taken from `search/issues` totals alone is one low for IronClaude, whichever later merges the index has picked up.
- December is still open. Anything merged after 19:33:51Z on December 8 is not in these files; two more had landed by 20:27Z (IronClaude PR 1255 at 20:13:43Z, Coder PR 596 at 20:21:48Z). At the cut-off the Coder clone was three merges behind GitHub (section 6.2), so the local cross-check for December is short by three, and one more for each merge since.
- Search dates are UTC days (section 2.2), but the brief's clone command uses the author's recorded time zone, so the two cannot be compared day by day, only month by month with the shifts noted.

## 9. Gaps

- **Why the pauses happened** (IronClaude July 8 to September 10; Coder August 4 to September 10) is not in the pull request records. The integration lane (`findings/integration.md`) may hold it; this lane did not look.
- **Whether `IB-Lea` and `swill-ib` are the people the requester named as joining in November** is UNVERIFIED. The data shows two logins whose first merges are on 2026-11-23 and 2026-11-24.
- **How much of the IronClaude rise is agents opening pull requests under human accounts** cannot be measured from pull request metadata. It would need commit trailers (for example a `Co-Authored-By` line) or the Orca run records, which are outside this lane.
- **Renames and mass moves** are not counted as a class (see Caveats).
- **Three of six time-zone probes** in the section 2.2 check failed on the shared API rate limit (403). The four whole-day totals that did complete agree with the full list, and that is the evidence relied on.
- **Why the search index lacks IronClaude PR 1216** is unknown. It is a plain pull request by the main account, merged into `integration` like its neighbours, and it was still absent at 20:19Z, nearly four days after it merged.
- **Pull request bodies and changed-file lists** were not read, by instruction, so every statement about what a pull request contains comes from its title, branch names, size fields and the clone's commit history.

Codegraph: index_state=fresh, checked_at=2026-12-08T19:11:35Z; degraded: none
