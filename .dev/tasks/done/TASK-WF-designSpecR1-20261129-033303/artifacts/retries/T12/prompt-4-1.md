32614b38d8e308894dc096c9375fbe9cd8bbb80e
Review one task for spec compliance.

Task brief: ## Task 12: Write the findings with their caveats

Depends on: Task 9, Task 11

Create `.dev/estimation/evidence/findings.md` from the dataset and table of the snapshot built in Task 11. It reports, each with its n, its source and its caveats: the share of claims whose recorded complexity equals the scout's first guess (read from `.dev/issues/*/scout.md` and `issue-summary.md` of this checkout; the sample is local to this checkout and says so), how many recorded estimates exceed the claim-to-close wall-clock time and under which assumptions that bound holds, how recorded estimates cluster (the distinct values and their counts), how many estimates are at or under 16 hours for features and how the recorded complexity word and the hours disagree for features (the two-sided 16-hour table of requirement FR-53, with elapsed and active hours where active hours exist), how many records have authoritative active hours, and how the claim-time figures differ from the figures the debate advocates quoted in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` section 3 (each difference is listed, none is hidden). It also has two sections: "How projected time varies with complexity" (the per-class figures and the step ratios of `table-report.md`, each with n, source file and thin status at the floors 5, 10 and 15, and the plain statement of which classes have too few records to say) (R2-1) and "Overhead on top of working time" (each component per class with n, the share of the working time, the identity check result on the snapshot, and the UNVERIFIED caveat defined in Task 8, which also states that when sessions overlap, a gap in one session that contains an event of another session is counted as a gap between sessions (downtime), so downtime can be overstated and human wait understated for such records) (R2-2, Q-3). A final section lists every UNVERIFIED source, every class that is thin at each illustration floor, and every owner value that the figures depend on.

Acceptance criteria:
- T12.AC1: Every figure in `findings.md` states n and the file or table it was computed from, and states its thin status at the illustration floors 5, 10 and 15 (owner value O-3); no single floor is applied.
- T12.AC2: The 16-hour table shows, for features, the estimate side against the measured side at each threshold where active hours exist, and says plainly where it cannot be filled.
- T12.AC3: The comparison with the quoted figures lists each figure of the merged requirements' evidence table that was recounted, the new value, and whether it matches.
- T12.AC4: The section "How projected time varies with complexity" gives, for each class, the figures and step ratios of `table-report.md` with n, source file and thin status at the floors 5, 10 and 15, and names every class with too few records to say (R2-1).
- T12.AC5: The section "Overhead on top of working time" gives each component per class with n, its share of the working time, the identity check result on the snapshot (computed from `dataset.jsonl`: for each record, `event_span_hours` against the five other fields, active hours and the four bucket fields, at each threshold; a record with null `event_span_hours` is not checked) (Q-2) and the UNVERIFIED caveat (R2-2).
Global constraints: ## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded and with the owner revision of 29 Nov 2026 (the last Constraint below) as additional input, plans P1 to P3 (Q-1).
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) or under this package's `./artifacts/`. The only other paths that may change are written by the review tooling, not by a task: `.dev/reflect/` and `docs/memory/reflect/`. No file under `src/`, `tests/`, `plugins/`, `docs/` (except `docs/memory/reflect/`) or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`. Tests live beside the tools under `.dev/estimation/tools/` and run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them). Step 1 of section 8 of ./source.md names `tests/estimate/`; this plan departs from it for the reason just given, and Task 14 lists the departure as a decision for Clay.
- GitHub access is read-only. Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions: `gh repo list IronbellyOrg`, which names the owner, and `gh api graphql`, whose query text names the owner and the repository. Every `gh api repos/...` call carries `--method GET`. No GraphQL text contains `mutation`. No write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd`, `gitBranch` and `type` values are used (requirement FR-71) (Q-4).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds. A projection is working time plus an allowance for overhead (human reply wait, interruptions, downtime); the overhead is measured separately and never folded into the active-time figures, and the allowance is Clay's owner value (R2-2).
- No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound (A-4), standard allowance (A-5)) is chosen. Each is stored in `policy.json` as an object that holds its illustration value next to `"owner_value": true`, and is reported at the illustration value or at several values, labelled as illustration; the acceptance margin, the confusion cap, the minimum evaluable coverage (owner decision O-9) and the standard allowance (A-5) have no illustration chosen here: each is stored with `"owner_value": true`, `illustration: null` and a `reason` ("no source proposes a value") (C-005); the standard allowance also holds an `illustration_rule` (its one `reason` is the one just named) (Q-5), and its illustration is computed by Task 10 from the measured data and shown in the proposal, not chosen here (R2-2). No acceptance line of any task fixes such a value.
- Every stored file ends with exactly one newline and has no trailing spaces, and every stored page is under 1000 KB, so the repository's pre-commit hooks leave it unchanged after its hash is written.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.
- Owner revision of 29 Nov 2026 (Clay): R2-1, the evidence and the proposal show how projected time varies by complexity (per-class figures, and the decision on how the claim estimate scales with complexity, added decision A-6, a proposal decision); R2-2, the evidence phase measures from session timestamps only separate overhead components (time waiting for a human reply, interruptions, downtime between sessions), reported per class with sample sizes, and the proposal states a standard allowance for them, Clay's owner value with an illustration (added decision A-5; the interruption bound is added decision A-4), so that a projection is working time plus that allowance. The spec snapshot ./source.md does not contain this revision; this bullet and Tasks 7, 8, 10, 12, 13 and 14 are its record (Q-1).
Start sha: 32614b38d8e308894dc096c9375fbe9cd8bbb80e
Diff against the start snapshot: diff --git a/.dev/estimation/evidence/findings.md b/.dev/estimation/evidence/findings.md
new file mode 100644
index 000000000..cbcb92a2d
--- /dev/null
+++ b/.dev/estimation/evidence/findings.md
@@ -0,0 +1,749 @@
+# Findings of the claim-estimate evidence phase
+
+This file reports what the dataset of snapshot `4ee616f7a807` says about how long finished claims took and how the recorded claim estimates relate to that time. It is evidence for Clay, not a decision. Nothing here chooses an owner value: thresholds, floors, the interruption bound and the allowance are shown as illustrations from `policy.json`, side by side.
+
+Every number in this file was written by `.dev/estimation/tools/findings_figures.py` from the snapshot files and the local scout files, and saved in `.dev/estimation/evidence/findings-figures.json`; this text is filled in from that file by the same script, and a machine check fails on any number that the saved figures do not hold.
+
+```text
+uv run python -I .dev/estimation/tools/findings_figures.py figures
+uv run python -I .dev/estimation/tools/findings_figures.py render
+uv run python -I .dev/estimation/tools/findings_figures.py check
+```
+
+## Scope and how to read the figures
+
+- Population: the records of the snapshot, public and non-public. Every class figure in this file uses the public records only. Non-public repositories appear only as counts, listed next with their n.
+  - Records of public repositories in this snapshot: 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+  - Records of non-public repositories, held back so that no per-record figure of them is stored here: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
+- The raw pages were captured on 2026-11-30.
+- The sample of scout and summary files is local to this checkout. It holds only the issues whose claim or creation ran from this checkout, so it is not a sample of all claims.
+- Every figure states n (the number of records behind it), the file or table it was computed from, and its thin status at the illustration floors 5, 10 and 15, in the same sentence or bullet, or in the n, Source and Thin status columns of its table. For a share written as x of y, n is y. For a count of a set of records, and for a figure computed over a set (a median, a sum), n is the size of that set. A figure is "thin at" the floors that its n is below. "not thin" means n reaches all three floors. "n only" means n is 2 or less, and no quantile is printed for it. The floors are an illustration of owner value O-3 (the sample floor). No single floor is applied.
+- Idle thresholds (300, 900, 1800 seconds) are an illustration of owner value O-1 (the idle threshold). Active hours are working time. Elapsed hours are wall-clock time, an upper bound of effort, never effort.
+- p25, p50 and p75 are the quarter point, the median and the three-quarter point of the sorted values, by the nearest-rank rule. UNVERIFIED means that this host could not check the item, with the command tried recorded in the survey. A claim is "completed" when its issue was closed as completed and it carries a claim comment.
+
+Checks that the inputs are the ones the manifest names:
+
+- The raw pages the snapshot was built from (`dataset/4af79006e845/raw/`) match the hash in the manifest: yes.
+- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: yes.
+- Rendering `table-report.md` from `table.json` gives the stored file byte for byte: yes.
+- The issue list of the snapshot the source survey counted (`4af79006e845`) equals the issue list of this snapshot: yes.
+
+## Records with authoritative active hours
+
+Authoritative active hours exist only where session transcripts cover the whole window from the start to the end of the claim. Coverage is complete when the attributed sessions reach from within the smallest idle threshold of the start to within the same threshold of the end. It is partial when sessions cover only some of the window, and unavailable when there are none. Partial and unavailable records keep no active hours; no elapsed time, zero or session lifetime is put in their place. Transcripts exist only for work done on this host and kept on it, so the records with active hours are a recent, host-specific subset and not a random sample of all claims.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, field `active_coverage`, over the public records.
+
+| Transcript coverage | n records | n public records | Percent of public records | Thin status of n records (floors 5, 10 and 15) | Thin status of n public records (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- |
+| complete | 7 | 55 | 12.7 | thin at 10, 15 | not thin |
+| partial | 16 | 55 | 29.1 | not thin | not thin |
+| unavailable | 32 | 55 | 58.2 | not thin | not thin |
+
+- Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+- Public records with elapsed time only (no authoritative active hours): 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
+- Public records with elapsed hours at the merge end: 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
+- Public records with elapsed hours at the close end: 55. n 55; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
+- Non-public repositories, counts only, records with complete coverage: 0 of 7; partial: 1 of 7; unavailable: 6 of 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+## Recorded complexity against the scout's first guess
+
+The scout is the first lookup worker of a claim. Its first guess of complexity is written before the accuracy worker writes the recorded word in the summary. Equality between the two is consistent with anchoring on the scout's guess, but it does not prove it: the summary worker reads the scout, and the two may agree because the issue is plainly simple or plainly complex.
+
+The sample is local to this checkout.
+
+- Scout files present: 45. n 45; source .dev/issues/*/scout.md; thin status at the floors 5, 10 and 15: not thin.
+- Claim scouts: 24 of 45 scout files. n 45; source .dev/issues/*/scout.md; thin status at the floors 5, 10 and 15: not thin.
+- Claim scouts that carry a first guess of complexity: 24 of 24 claim scouts. n 24; source .dev/issues/*/scout.md; thin status at the floors 5, 10 and 15: not thin.
+- Summary files present: 25. n 25; source .dev/issues/*/issue-summary.md; thin status at the floors 5, 10 and 15: not thin.
+- Issues with both a first guess and a summary word: 24 of 24 claim scouts that carry a first guess. n 24; source .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md; thin status at the floors 5, 10 and 15: not thin.
+
+Source: `.dev/issues/*/scout.md` and `.dev/issues/*/issue-summary.md` of this checkout, and `dataset/4ee616f7a807/dataset.jsonl` for the claim comment word.
+
+| Comparison | n | Equal | Percent equal | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- |
+| Summary complexity equals scout first guess, all pairs | 24 | 23 | 95.8 | not thin |
+| Summary complexity equals scout first guess, throwaway live checks | 14 | 14 | 100.0 | thin at 15 |
+| Summary complexity equals scout first guess, other claims | 10 | 9 | 90.0 | thin at 15 |
+| Claim comment word (dataset) equals scout first guess | 7 | 6 | 85.7 | thin at 10, 15 |
+| Claim comment word (dataset) equals summary word | 7 | 7 | 100.0 | thin at 10, 15 |
+
+- A claim is a throwaway live check when its scout or summary names the test folder of the live checks or the word throwaway: 14 of 24 issues with both files. n 24; source .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md; thin status at the floors 5, 10 and 15: not thin.
+
+## Recorded estimates against the claim-to-close wall-clock time
+
+An estimate above the wall-clock window cannot be elapsed working time of that window, but only if these assumptions hold. They are assumptions, not findings:
+
+- There was no unrecorded work before the window starts. The first window starts at the claim comment. The third window starts at the earliest known start (claim comment, first commit of a linked pull request or first attributed session event) and so allows for work before the claim.
+- The hours meant elapsed agent working time and not human-equivalent time. If a claim estimate means human-equivalent hours, the comparison is between two different quantities.
+- The end of the window (the close of the issue, or the merge of the last linked pull request) marks the end of the work. Close can lag the work, and an issue can be closed long after its pull request merged.
+- Parallel agents break the bound only for summed agent-hours, never for the union of active time. The wall-clock window is a union, so it is the right bound for the union.
+- The first claim comment holds the estimate. A re-claim or an edit is not followed.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, fields `claim_estimate_hours`, `claim_created_at`, `start_at`, `closed_at`, `end_at`, `end_kind`; counted in whole seconds (an estimate is above the window when its seconds are more).
+
+| Window | Recorded complexity | n with a window | Estimate above the window | Percent | Estimate above twice the window | Thin status of n with a window (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- |
+| claim comment to the close of the issue | simple | 10 | 4 | 40.0 | 3 | thin at 15 |
+| claim comment to the close of the issue | medium | 19 | 10 | 52.6 | 5 | not thin |
+| claim comment to the close of the issue | complex | 26 | 15 | 57.7 | 8 | not thin |
+| claim comment to the close of the issue | all | 55 | 29 | 52.7 | 16 | not thin |
+| claim comment to the merge of the last linked pull request | simple | 5 | 0 | 0.0 | 0 | thin at 10, 15 |
+| claim comment to the merge of the last linked pull request | medium | 19 | 9 | 47.4 | 5 | not thin |
+| claim comment to the merge of the last linked pull request | complex | 24 | 16 | 66.7 | 11 | not thin |
+| claim comment to the merge of the last linked pull request | all | 48 | 25 | 52.1 | 16 | not thin |
+| earliest known start to the clock end | simple | 8 | 2 | 25.0 | 1 | thin at 10, 15 |
+| earliest known start to the clock end | medium | 19 | 9 | 47.4 | 5 | not thin |
+| earliest known start to the clock end | complex | 26 | 17 | 65.4 | 12 | not thin |
+| earliest known start to the clock end | all | 53 | 28 | 52.8 | 18 | not thin |
+
+- claim comment to the close of the issue: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 0 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- claim comment to the merge of the last linked pull request: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 7 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- earliest known start to the clock end: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 2 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+- Cross-check: the dataset flag `estimate-exceeds-wallclock` (claim comment to close) is set on 29 of 55 records. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Cross-check: this count of the same window is 29 of 55 records with a window. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Records whose start is before their claim comment (flag `pre-claim`): 20 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Claim comments that were edited: 1 of 55; claims that were claimed again: 1 of 55. The first claim comment is the one read. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+## How recorded estimates cluster
+
+The table shows which hour values were recorded and how often. It shows the clustering only; it does not show why a value was chosen.
+
+- Records that hold a range instead of a number, not in the table: 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Distinct estimate values among the numeric estimates: 17. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, field `claim_estimate_hours`.
+
+| Estimate (hours) | n records | Recorded simple | Recorded medium | Recorded complex | Other or none | Thin status of n records (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- |
+| 0.5 | 2 | 2 | 0 | 0 | 0 | n only |
+| 2 | 3 | 3 | 0 | 0 | 0 | thin at 5, 10, 15 |
+| 3 | 6 | 5 | 0 | 1 | 0 | thin at 10, 15 |
+| 6 | 4 | 0 | 4 | 0 | 0 | thin at 5, 10, 15 |
+| 8 | 11 | 0 | 11 | 0 | 0 | thin at 15 |
+| 10 | 1 | 0 | 0 | 1 | 0 | n only |
+| 12 | 7 | 0 | 4 | 3 | 0 | thin at 10, 15 |
+| 14 | 1 | 0 | 0 | 1 | 0 | n only |
+| 18 | 4 | 0 | 0 | 4 | 0 | thin at 5, 10, 15 |
+| 20 | 2 | 0 | 0 | 2 | 0 | n only |
+| 24 | 3 | 0 | 0 | 3 | 0 | thin at 5, 10, 15 |
+| 30 | 3 | 0 | 0 | 3 | 0 | thin at 5, 10, 15 |
+| 32 | 1 | 0 | 0 | 1 | 0 | n only |
+| 38 | 1 | 0 | 0 | 1 | 0 | n only |
+| 40 | 3 | 0 | 0 | 3 | 0 | thin at 5, 10, 15 |
+| 48 | 2 | 0 | 0 | 2 | 0 | n only |
+| 56 | 1 | 0 | 0 | 1 | 0 | n only |
+
+- The most common value is 8 hours, 11 of 55 numeric estimates (20.0 percent). n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.
+- Recorded medium: 3 distinct values, 6, 8, 12 hours. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Recorded complex: 13 distinct values, 3, 10, 12, 14, 18, 20, 24, 30, 32, 38, 40, 48, 56 hours. n 26; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+## Features at the 16-hour line
+
+The 16-hour line is today's launch rule. It is shown as a fact of that rule, not as a proposal. The cutoff is an owner decision (O-10, the cutoff of the launch rule). Only records whose GitHub issue type is Feature are counted as features. The measured side of the two-sided table is the union of active hours at each idle threshold, which exists only for features with complete coverage; where no feature qualifies the table says that it cannot be filled. Elapsed hours are an upper bound of effort and are shown beside it, labelled so, for the features that have both numbers.
+
+- Records whose issue type is Feature: 19 of 55 public records. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Public records with no issue type, which cannot be told apart as features and are not in these tables: 25 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Features with a numeric estimate: 19 of 19 features. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Features with an estimate at or under 16 hours: 11 of 19 (57.9 percent); over 16 hours: 8 of 19. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, features with a numeric estimate, split by the recorded complexity word.
+
+| Recorded complexity word (features) | Estimate at or under 16 hours | Estimate over 16 hours | n | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- |
+| simple | 2 | 0 | 2 | n only |
+| medium | 6 | 0 | 6 | thin at 10, 15 |
+| complex | 3 | 8 | 11 | thin at 15 |
+
+- The word and the hours disagree when a feature is recorded complex with an estimate at or under 16 hours, or recorded simple or medium with an estimate over 16 hours: 3 of 19 features (15.8 percent). n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Simple or medium features with an estimate over 16 hours: 0 of 8 simple and medium features; the largest estimate of a simple or medium feature is 12 hours. n 8; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+Two-sided tables at the 16-hour line, estimate side against measured side (the union of active hours at each idle threshold).
+
+- Features with authoritative active hours: 3 of 19 features. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, features with authoritative active hours, idle 300 s.
+
+| Estimate side \ measured active hours | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- |
+| estimate at or under 16 hours | 1 | 0 | 3 | thin at 5, 10, 15 |
+| estimate over 16 hours | 2 | 0 | 3 | thin at 5, 10, 15 |
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, features with authoritative active hours, idle 900 s.
+
+| Estimate side \ measured active hours | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- |
+| estimate at or under 16 hours | 1 | 0 | 3 | thin at 5, 10, 15 |
+| estimate over 16 hours | 2 | 0 | 3 | thin at 5, 10, 15 |
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, features with authoritative active hours, idle 1800 s.
+
+| Estimate side \ measured active hours | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- |
+| estimate at or under 16 hours | 1 | 0 | 3 | thin at 5, 10, 15 |
+| estimate over 16 hours | 1 | 1 | 3 | thin at 5, 10, 15 |
+
+- The other 16 of the 19 features have no authoritative active hours, so their measured side cannot be filled at any idle threshold and they are not in the two-sided tables above. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+
+- The features with authoritative active hours, one row each: 3. n 3; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the features with authoritative active hours.
+
+| Recorded word | Estimate (hours) | Elapsed hours, start to clock end | Active hours, idle 300 s | Active hours, idle 900 s | Active hours, idle 1800 s | n (features in this table) | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- |
+| complex | 40 | 27.947 | 14.372 | 15.566 | 16.419 | 3 | thin at 5, 10, 15 |
+| medium | 8 | 4.567 | 3.479 | 4.054 | 4.534 | 3 | thin at 5, 10, 15 |
+| complex | 18 | 21.561 | 4.861 | 6.737 | 7.339 | 3 | thin at 5, 10, 15 |
+
+Estimate side against elapsed hours, for the features that have both numbers (elapsed hours are an upper bound):
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, features that have an estimate and elapsed hours at merge (an upper bound of effort, not effort).
+
+| Estimate side \ elapsed hours at merge | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- |
+| estimate at or under 16 hours | 9 | 2 | 18 | not thin |
+| estimate over 16 hours | 1 | 6 | 18 | not thin |
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, features that have an estimate and elapsed hours at close (an upper bound of effort, not effort).
+
+| Estimate side \ elapsed hours at close | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- |
+| estimate at or under 16 hours | 9 | 2 | 19 | not thin |
+| estimate over 16 hours | 2 | 6 | 19 | not thin |
+
+## Comparison with the figures the debate advocates quoted
+
+The evidence section (the third section) of the merged requirements quotes figures counted on 2026-11-28 by the debate advocates. Each quoted figure that this snapshot can recount is listed with its new value and whether it matches. A difference is listed and not hidden. 82 lines were listed: 19 match, 2 give the same finding on a larger population, 42 differ, 10 have no like-for-like quoted counterpart and 9 could not be recounted. n 82; source .dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md (the quoted figures) and the comparison table below; thin status at the floors 5, 10 and 15: not thin. The new value of each line comes from the file named in the Source column; the quoted values are read from the third section of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (each phrase is searched in that file before it is used).
+
+The recount covers 55 completed claims; the quoted figures count the claims known on the day they were written. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin. The raw pages were captured on 2026-11-30. 7 of the 198 closed issues were closed after the day of the quoted counts (2026-11-28). n 198; source dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json; thin status at the floors 5, 10 and 15: not thin. A larger population explains a larger count. A difference that it cannot explain is a difference of definition or of data, and the Note column names the cause when it is known. The first column is the identifier of the row of the quoted evidence table that the figure comes from (for example E-5 is the row about the scout's guess). The matches column reads: yes (same text), same finding (the counts differ because the population grew, but the statement holds), no (different value), not comparable (the quote and the recount count different things) or not recounted (this step cannot recount it; the reason is given).
+
+Source: the Source column of the table; n is the number of records the new figure counts or takes a share of.
+
+| Quoted figure | What | Quoted value | New value | Matches | n of the new figure | Thin status of n of the new figure (floors 5, 10 and 15) | Source | Note |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| E-1 | closed issues | 191 | 198 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-1 | completed | 109 | 116 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-1 | not planned | 81 | 81 | yes | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-1 | duplicate | 1 | 1 | yes | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-1 | issue type Feature | 45 | 46 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-1 | issue type Bug | 13 | 14 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-1 | issue type Task | 3 | 4 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-1 | issue type Test | 3 | 3 | yes | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-1 | issue type no type | 127 | 131 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-1 | issue type carry a type | 64 | 67 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-2 | closed issues with the Complexity field set (stored value, any time) | 73 | 79 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json | the dataset keeps the create-time value only when the timeline proves it |
+| E-2 | of them completed | 46 | 52 | no | 79 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-2 | completed claims whose create-time field is proven by the timeline | - | 15 | not comparable | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl | no quoted figure of this kind |
+| E-3 | closed issues carrying a claim comment | 87 | 79 | not comparable | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/index/index.json | the quoted count is over issues of every state; open issues are not in the raw pages |
+| E-3 | date of the first claim comment | 2026-11-04 | 2026-11-04 | yes | 81 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/comments/*.json |  |
+| E-4 | completed claims (population) | 51 | 55 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl | claims closed after the quoted count are included |
+| E-4 | first claim comment says complex | 24 | 26 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-4 | first claim comment says medium | 19 | 19 | yes | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-4 | first claim comment says simple | 8 | 10 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-4 | claim comments edited (the quote says one) | 1 | 1 | yes | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-5 | claims where both files parse | 24 | 24 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
+| E-5 | summary equals scout | 23 | 23 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
+| E-5 | issues where they differ | 512 | 512 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
+| E-5 | throwaway live checks | 14 | 14 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
+| E-5 | other claims | 10 | 10 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
+| E-5 | other claims where summary equals scout | 9 | 9 | yes | 10 | thin at 15 | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
+| E-6 | completed claims recorded complex | 24 | 26 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-6 | of them with an estimate at or under 16 hours | 5 | 6 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-6 | issue and hours of those claims | 390 10, 512 12, 571 3, 638 14, 826 12 | 390 10, 512 12, 571 3, 638 14, 826 12, 879 12 | no | 6 | thin at 10, 15 | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-7 | completed claims that carry the field (stored value, any time) | 30 | 33 | no | 33 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-7 | field and claim disagree | 8 | 7 | no | 33 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-7 | of those, claim rated higher | 7 | 7 | yes | 7 | thin at 10, 15 | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
+| E-7 | same, with the field proven at create by the timeline: carry the field | - | 15 | not comparable | 15 | not thin | dataset/4ee616f7a807/dataset.jsonl | stricter definition |
+| E-7 | same, proven: disagree | - | 4 | not comparable | 15 | not thin | dataset/4ee616f7a807/dataset.jsonl | stricter definition |
+| E-7 | same, proven: of those, claim rated higher | - | 4 | not comparable | 4 | thin at 5, 10, 15 | dataset/4ee616f7a807/dataset.jsonl | stricter definition |
+| E-7 | hours from claim to close of the claim for issue 504 | 4.3 | 4.3 | yes | 1 | n only | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-7 | hours from claim to close of the claim for issue 764 | 1.8 | 1.8 | yes | 1 | n only | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-8 | simple: claims; smallest to largest estimate (hours) | 26; 0.1 to 4 | 10; 0.5 to 3 | not comparable | 10 | thin at 15 | dataset/4ee616f7a807/dataset.jsonl | the quote counts every claim, open issues included; this counts completed claims |
+| E-8 | medium: claims; smallest to largest estimate (hours) | 24; 6 to 16 | 19; 6 to 12 | not comparable | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl | the quote counts every claim, open issues included; this counts completed claims |
+| E-8 | complex: claims; smallest to largest estimate (hours) | 35; 3 to 56 | 26; 3 to 56 | not comparable | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl | the quote counts every claim, open issues included; this counts completed claims |
+| E-8 | completed simple or medium claims with an estimate above 12 hours | 0 | 0 | yes | 29 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-9 | medium estimates (n) | 18 | 19 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-9 | distinct medium values | 6, 8, 12 | 6, 8, 12 | yes | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-9 | medium estimates that are exactly 8 | 10 | 11 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-10 | estimate above claim-to-close time, all | 28 of 51 | 29 of 55 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-10 | same, recorded complex | 14 of 24 | 15 of 26 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-10 | same, recorded medium | 10 of 18 | 10 of 19 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-10 | same, recorded simple | 4 of 9 | 4 of 10 | no | 10 | thin at 15 | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-10 | same, claim to last linked merge | 28 of 46 | 25 of 48 | no | 48 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-10 | estimate above twice the claim-to-close time | 15 of 51 | 16 of 55 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-10 | the count without two scratch probes | - | - | not recounted | - | - | - | the probes are named by hand in the quote; no rule here selects them |
+| E-11 | claim-to-close hours, complex | p50 16.2, p25 8.7, p75 43.8, max 373.1, n 24 | p50 16.2, p25 8.7, p75 43.8, max 373.1, n 26 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-11 | claim-to-close hours, medium | p50 8.0, p25 3.9, p75 13.6, n 18 | p50 8.7, p25 3.9, p75 15.9, n 19 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-11 | claim-to-close hours, simple | p50 2.0, p25 0.6, p75 10.5, n 9 | p50 6.5, p25 0.6, p75 10.5, n 10 | no | 10 | thin at 15 | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-11 | the two issues closed together, long after their claims: seconds apart; days after their claims | 2; 10 | 2; 9.9, 10.0 | no | 2 | n only | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-12 | claims linked through a closing reference | 25 | 29 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-12 | claims linked through a branch named for the issue | 40 | 44 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-12 | claims linked through a closing keyword in the body | 24 | 29 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-12 | claims linked by at least one channel | 46 | 50 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-12 | merged pull requests listed in the raw index | 567 | 580 | no | 580 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/index/index.json | the quote counts since a date the raw index does not state |
+| E-13 | session transcript files on this host (the quote counts by modification time) | 130 | 311 | no | 311 | not thin | local/4af79006e845/transcript-coverage.json (never committed) | different counting method; not reconciled |
+| E-13 | issues with at least one attributed session (quote: attribution unverified) | - | 40 | not comparable | 40 | not thin | local/4af79006e845/transcript-coverage.json (never committed) |  |
+| E-13 | claims made on or after the quoted oldest transcript date | 29 | 33 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-14 | summary files in this checkout | 25 or 24 | 25 | same finding | 25 | not thin | .dev/issues/*/issue-summary.md | the quoted counts differ from each other; the new count equals one of them |
+| E-16 | linked claims (population) | 46 | 50 | no | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-16 | claims with two or more top folders, all paths | 46 of 46 | 50 of 50 | same finding | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl | every linked claim in both counts |
+| E-16 | same, `.dev/` and `.claude/` excluded | 41 of 46 | 45 of 50 | no | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-17 | linked claims with a `.dev/` path | 41 of 46 | 45 of 50 | no | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-17 | `.dev/` paths of all merged paths (paths counted once per claim) | 6826 of 7603 | 7105 of 7916 | no | 7916 | not thin | dataset/4ee616f7a807/dataset.jsonl | the quote does not say how paths of shared pull requests are counted |
+| E-18 | completed complex claims that map to one entry (draft registry, not the quoted proxy) | 315, 361, 390, 450, 606, 838 | 450 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl | a different registry |
+| E-19 | linked pull requests with 100 or more acquired paths | 17 of 58 | 17 of 63 | no | 63 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-19 | most paths of one pull request | 2831 | 2831 | yes | 63 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
+| E-19 | linked pull requests flagged as truncated | - | 0 | not comparable | 63 | not thin | dataset/4ee616f7a807/dataset.jsonl | no quoted figure of this kind |
+| E-23 | binary floating point sum of 4.4, 5.7, 5.3 and 0.6 | 16.000000000000004 | 16.000000000000004 | yes | 4 | thin at 5, 10, 15 | .dev/estimation/tools/findings_figures.py |  |
+| E-12 | merged pull requests that carry a closing-issue reference | - | - | not recounted | - | - | - | needs GitHub's own link records; this step runs no GitHub call |
+| E-15 | counts of tracked files under three folders | - | - | not recounted | - | - | - | repository file counts, not claim-time figures |
+| E-20 | edit history of one issue | - | - | not recounted | - | - | - | read through GitHub; this step runs no GitHub call |
+| E-21 | readers of the hours line in code | - | - | not recounted | - | - | - | a code search, not a dataset figure |
+| E-22 | size labels of the repository | - | - | not recounted | - | - | - | the repository label list is not in the raw pages, which hold closed issues only |
+| E-24 | subagent documentation | - | - | not recounted | - | - | - | a web page of another product; this step has no network |
+| E-25 | a review comment on one open issue | - | - | not recounted | - | - | - | open issues are not in the raw pages |
+| E-26 | files that restate the launch rule | - | - | not recounted | - | - | - | a text search of files, not a dataset figure |
+
+## How projected time varies with complexity
+
+This section gives, for each class, the per-class figures and the step ratios of `table-report.md`. Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", and `dataset/4ee616f7a807/table.json`, which is computed from `dataset/4ee616f7a807/dataset.jsonl`. The class tables below are built from `table.json`, and the generator fails if the n, p50, p75, lower class, n of lower class or ratio of any row differs from the same row of `table-report.md`, so the figures and ratios equal the report. Each row has three thin statuses at the floors 5, 10 and 15, each computed from the n beside it: the status of n (the class) covers the p50 and the p75, the status of n of lower class covers that n, and the status of n of ratio, the smaller of the two n, covers the ratio. A ratio is thin at a floor when the smaller of its two n is below it.
+
+A step ratio is the p50 of a class divided by the p50 of the next-lower complexity class of the same issue type. It is a ratio of two small samples, and it is thin when the smaller of the two n is below a floor. The summary of how many step ratios sit at each thin status:
+
+Source: `dataset/4ee616f7a807/table.json` (field `ratios` of each class key), summarised by thin status.
+
+| Class key | Figure | n step ratios | Count n only | Count thin at 5, 10, 15 | Count thin at 10, 15 | Count thin at 15 | Count not thin | Thin status of n step ratios (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| issue type plus recorded complexity word | elapsed hours at merge | 7 | 4 | 1 | 2 | 0 | 0 | thin at 10, 15 |
+| issue type plus recorded complexity word | elapsed hours at close | 7 | 3 | 1 | 3 | 0 | 0 | thin at 10, 15 |
+| issue type plus recorded complexity word | active hours, idle 300 s | 7 | 7 | 0 | 0 | 0 | 0 | thin at 10, 15 |
+| issue type plus recorded complexity word | active hours, idle 900 s | 7 | 7 | 0 | 0 | 0 | 0 | thin at 10, 15 |
+| issue type plus recorded complexity word | active hours, idle 1800 s | 7 | 7 | 0 | 0 | 0 | 0 | thin at 10, 15 |
+| issue type plus complex or not complex | elapsed hours at merge | 3 | 1 | 1 | 1 | 0 | 0 | thin at 5, 10, 15 |
+| issue type plus complex or not complex | elapsed hours at close | 3 | 1 | 1 | 1 | 0 | 0 | thin at 5, 10, 15 |
+| issue type plus complex or not complex | active hours, idle 300 s | 3 | 3 | 0 | 0 | 0 | 0 | thin at 5, 10, 15 |
+| issue type plus complex or not complex | active hours, idle 900 s | 3 | 3 | 0 | 0 | 0 | 0 | thin at 5, 10, 15 |
+| issue type plus complex or not complex | active hours, idle 1800 s | 3 | 3 | 0 | 0 | 0 | 0 | thin at 5, 10, 15 |
+
+Classes with too few records to say anything about the figure (n of 2 or less, printed as n only):
+
+Source: `dataset/4ee616f7a807/table.json`, the n of each class and measure.
+
+| Class key | Class | Measure | n | Thin status of n (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- |
+| issue type plus recorded complexity word | Bug / simple | active hours (complete coverage) | 0 | n only |
+| issue type plus recorded complexity word | Bug / medium | active hours (complete coverage) | 1 | n only |
+| issue type plus recorded complexity word | Bug / complex | active hours (complete coverage) | 1 | n only |
+| issue type plus recorded complexity word | Feature / simple | active hours (complete coverage) | 0 | n only |
+| issue type plus recorded complexity word | Feature / medium | active hours (complete coverage) | 1 | n only |
+| issue type plus recorded complexity word | Feature / complex | active hours (complete coverage) | 2 | n only |
+| issue type plus recorded complexity word | Task / simple | active hours (complete coverage) | 0 | n only |
+| issue type plus recorded complexity word | Task / medium | active hours (complete coverage) | 0 | n only |
+| issue type plus recorded complexity word | no type / simple | active hours (complete coverage) | 0 | n only |
+| issue type plus recorded complexity word | no type / medium | active hours (complete coverage) | 1 | n only |
+| issue type plus recorded complexity word | no type / complex | active hours (complete coverage) | 1 | n only |
+| issue type plus recorded complexity word | Bug / simple | elapsed hours at merge | 1 | n only |
+| issue type plus recorded complexity word | Feature / simple | elapsed hours at merge | 2 | n only |
+| issue type plus recorded complexity word | Task / simple | elapsed hours at merge | 2 | n only |
+| issue type plus recorded complexity word | Task / medium | elapsed hours at merge | 1 | n only |
+| issue type plus recorded complexity word | no type / simple | elapsed hours at merge | 0 | n only |
+| issue type plus recorded complexity word | Bug / simple | elapsed hours at close | 1 | n only |
+| issue type plus recorded complexity word | Feature / simple | elapsed hours at close | 2 | n only |
+| issue type plus recorded complexity word | Task / simple | elapsed hours at close | 2 | n only |
+| issue type plus recorded complexity word | Task / medium | elapsed hours at close | 1 | n only |
+| issue type plus complex or not complex | Bug / not-complex | active hours (complete coverage) | 1 | n only |
+| issue type plus complex or not complex | Bug / complex | active hours (complete coverage) | 1 | n only |
+| issue type plus complex or not complex | Feature / not-complex | active hours (complete coverage) | 0 | n only |
+| issue type plus complex or not complex | Feature / no-paths | active hours (complete coverage) | 0 | n only |
+| issue type plus complex or not complex | Task / complex | active hours (complete coverage) | 0 | n only |
+| issue type plus complex or not complex | no type / not-complex | active hours (complete coverage) | 0 | n only |
+| issue type plus complex or not complex | no type / complex | active hours (complete coverage) | 1 | n only |
+| issue type plus complex or not complex | no type / no-paths | active hours (complete coverage) | 1 | n only |
+| issue type plus complex or not complex | Feature / not-complex | elapsed hours at merge | 2 | n only |
+| issue type plus complex or not complex | Feature / no-paths | elapsed hours at merge | 0 | n only |
+| issue type plus complex or not complex | no type / no-paths | elapsed hours at merge | 0 | n only |
+| issue type plus complex or not complex | Feature / not-complex | elapsed hours at close | 2 | n only |
+| issue type plus complex or not complex | Feature / no-paths | elapsed hours at close | 1 | n only |
+
+The full per-class figures follow. Each row holds n of the class with its thin status at the floors 5, 10 and 15 (the status covers the p50 and p75 beside it), the lower class with its n and thin status, and n of the ratio, the smaller of the two n, with its thin status (the status covers the ratio). A dash means the class has no lower class.
+
+### issue type plus recorded complexity word
+
+#### Bug
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.
+
+| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| simple | elapsed hours at merge | 1 | n only | n only | n only | - | - | - | - | - | - |
+| simple | elapsed hours at close | 1 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| medium | elapsed hours at merge | 4 | thin at 5, 10, 15 | 15.928 | 35.773 | simple | 1 | n only | 1 | n only | n only |
+| medium | elapsed hours at close | 4 | thin at 5, 10, 15 | 15.929 | 36.931 | simple | 1 | n only | 1 | n only | n only |
+| medium | active hours, idle 300 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| medium | active hours, idle 900 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| medium | active hours, idle 1800 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 10.651 | 10.651 | medium | 4 | thin at 5, 10, 15 | 3 | 0.669 | thin at 5, 10, 15 |
+| complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 14.755 | 14.755 | medium | 4 | thin at 5, 10, 15 | 3 | 0.926 | thin at 5, 10, 15 |
+| complex | active hours, idle 300 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
+| complex | active hours, idle 900 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
+| complex | active hours, idle 1800 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
+
+#### Feature
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.
+
+| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| simple | elapsed hours at merge | 2 | n only | n only | n only | - | - | - | - | - | - |
+| simple | elapsed hours at close | 2 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| medium | elapsed hours at merge | 6 | thin at 10, 15 | 5.674 | 8.681 | simple | 2 | n only | 2 | n only | n only |
+| medium | elapsed hours at close | 6 | thin at 10, 15 | 8.681 | 10.464 | simple | 2 | n only | 2 | n only | n only |
+| medium | active hours, idle 300 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| medium | active hours, idle 900 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| medium | active hours, idle 1800 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| complex | elapsed hours at merge | 10 | thin at 15 | 19.551 | 24.731 | medium | 6 | thin at 10, 15 | 6 | 3.445 | thin at 10, 15 |
+| complex | elapsed hours at close | 11 | thin at 15 | 16.378 | 24.261 | medium | 6 | thin at 10, 15 | 6 | 1.887 | thin at 10, 15 |
+| complex | active hours, idle 300 s | 2 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
+| complex | active hours, idle 900 s | 2 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
+| complex | active hours, idle 1800 s | 2 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
+
+#### Task
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.
+
+| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| simple | elapsed hours at merge | 2 | n only | n only | n only | - | - | - | - | - | - |
+| simple | elapsed hours at close | 2 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| medium | elapsed hours at merge | 1 | n only | n only | n only | simple | 2 | n only | 1 | n only | n only |
+| medium | elapsed hours at close | 1 | n only | n only | n only | simple | 2 | n only | 1 | n only | n only |
+| medium | active hours, idle 300 s | 0 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| medium | active hours, idle 900 s | 0 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| medium | active hours, idle 1800 s | 0 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+
+#### no type
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.
+
+| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| simple | elapsed hours at merge | 0 | n only | n only | n only | - | - | - | - | - | - |
+| simple | elapsed hours at close | 5 | thin at 10, 15 | 0.880 | 0.880 | - | - | - | - | - | - |
+| simple | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| simple | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| medium | elapsed hours at merge | 8 | thin at 10, 15 | 8.128 | 11.188 | simple | 0 | n only | 0 | n only | n only |
+| medium | elapsed hours at close | 8 | thin at 10, 15 | 8.128 | 13.761 | simple | 5 | thin at 10, 15 | 5 | 9.239 | thin at 10, 15 |
+| medium | active hours, idle 300 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| medium | active hours, idle 900 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| medium | active hours, idle 1800 s | 1 | n only | n only | n only | simple | 0 | n only | 0 | n only | n only |
+| complex | elapsed hours at merge | 11 | thin at 15 | 12.732 | 21.577 | medium | 8 | thin at 10, 15 | 8 | 1.567 | thin at 10, 15 |
+| complex | elapsed hours at close | 12 | thin at 15 | 16.370 | 49.972 | medium | 8 | thin at 10, 15 | 8 | 2.014 | thin at 10, 15 |
+| complex | active hours, idle 300 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
+| complex | active hours, idle 900 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
+| complex | active hours, idle 1800 s | 1 | n only | n only | n only | medium | 1 | n only | 1 | n only | n only |
+
+### issue type plus complex or not complex
+
+#### Bug
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.
+
+| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| not-complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 36.930 | 36.930 | - | - | - | - | - | - |
+| not-complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 36.931 | 36.931 | - | - | - | - | - | - |
+| not-complex | active hours, idle 300 s | 1 | n only | n only | n only | - | - | - | - | - | - |
+| not-complex | active hours, idle 900 s | 1 | n only | n only | n only | - | - | - | - | - | - |
+| not-complex | active hours, idle 1800 s | 1 | n only | n only | n only | - | - | - | - | - | - |
+| complex | elapsed hours at merge | 5 | thin at 10, 15 | 10.651 | 24.772 | not-complex | 3 | thin at 5, 10, 15 | 3 | 0.288 | thin at 5, 10, 15 |
+| complex | elapsed hours at close | 5 | thin at 10, 15 | 14.755 | 24.772 | not-complex | 3 | thin at 5, 10, 15 | 3 | 0.400 | thin at 5, 10, 15 |
+| complex | active hours, idle 300 s | 1 | n only | n only | n only | not-complex | 1 | n only | 1 | n only | n only |
+| complex | active hours, idle 900 s | 1 | n only | n only | n only | not-complex | 1 | n only | 1 | n only | n only |
+| complex | active hours, idle 1800 s | 1 | n only | n only | n only | not-complex | 1 | n only | 1 | n only | n only |
+
+#### Feature
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.
+
+| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| not-complex | elapsed hours at merge | 2 | n only | n only | n only | - | - | - | - | - | - |
+| not-complex | elapsed hours at close | 2 | n only | n only | n only | - | - | - | - | - | - |
+| not-complex | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| not-complex | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| not-complex | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| complex | elapsed hours at merge | 16 | not thin | 15.301 | 27.293 | not-complex | 2 | n only | 2 | n only | n only |
+| complex | elapsed hours at close | 16 | not thin | 15.487 | 23.191 | not-complex | 2 | n only | 2 | n only | n only |
+| complex | active hours, idle 300 s | 3 | thin at 5, 10, 15 | 4.861 | 4.861 | not-complex | 0 | n only | 0 | n only | n only |
+| complex | active hours, idle 900 s | 3 | thin at 5, 10, 15 | 6.737 | 6.737 | not-complex | 0 | n only | 0 | n only | n only |
+| complex | active hours, idle 1800 s | 3 | thin at 5, 10, 15 | 7.339 | 7.339 | not-complex | 0 | n only | 0 | n only | n only |
+| no-paths | elapsed hours at merge | 0 | n only | n only | n only | - | - | - | - | - | - |
+| no-paths | elapsed hours at close | 1 | n only | n only | n only | - | - | - | - | - | - |
+| no-paths | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| no-paths | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| no-paths | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+
+#### Task
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.
+
+| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| complex | elapsed hours at merge | 3 | thin at 5, 10, 15 | 9.745 | 9.745 | - | - | - | - | - | - |
+| complex | elapsed hours at close | 3 | thin at 5, 10, 15 | 9.745 | 9.745 | - | - | - | - | - | - |
+| complex | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| complex | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| complex | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+
+#### no type
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity" (the figures and ratios), and `dataset/4ee616f7a807/table.json` (the n behind each thin status), class table under the heading above.
+
+| Complexity | Figure | n | Thin status of n (floors 5, 10 and 15) | p50 | p75 | Lower class | n of lower class | Thin status of n of lower class (floors 5, 10 and 15) | n of ratio (smaller of the two n) | Ratio p50 / lower p50 | Thin status of n of ratio (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| not-complex | elapsed hours at merge | 5 | thin at 10, 15 | 17.784 | 18.067 | - | - | - | - | - | - |
+| not-complex | elapsed hours at close | 7 | thin at 10, 15 | 8.128 | 17.784 | - | - | - | - | - | - |
+| not-complex | active hours, idle 300 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| not-complex | active hours, idle 900 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| not-complex | active hours, idle 1800 s | 0 | n only | n only | n only | - | - | - | - | - | - |
+| complex | elapsed hours at merge | 14 | thin at 15 | 9.267 | 12.732 | not-complex | 5 | thin at 10, 15 | 5 | 0.521 | thin at 10, 15 |
+| complex | elapsed hours at close | 14 | thin at 15 | 10.720 | 43.810 | not-complex | 7 | thin at 10, 15 | 7 | 1.319 | thin at 10, 15 |
+| complex | active hours, idle 300 s | 1 | n only | n only | n only | not-complex | 0 | n only | 0 | n only | n only |
+| complex | active hours, idle 900 s | 1 | n only | n only | n only | not-complex | 0 | n only | 0 | n only | n only |
+| complex | active hours, idle 1800 s | 1 | n only | n only | n only | not-complex | 0 | n only | 0 | n only | n only |
+| no-paths | elapsed hours at merge | 0 | n only | n only | n only | - | - | - | - | - | - |
+| no-paths | elapsed hours at close | 4 | thin at 5, 10, 15 | 0.495 | 8.697 | - | - | - | - | - | - |
+| no-paths | active hours, idle 300 s | 1 | n only | n only | n only | - | - | - | - | - | - |
+| no-paths | active hours, idle 900 s | 1 | n only | n only | n only | - | - | - | - | - | - |
+| no-paths | active hours, idle 1800 s | 1 | n only | n only | n only | - | - | - | - | - | - |
+
+## Overhead on top of working time
+
+Overhead is time outside active time. It has three components: waiting for a human reply, interruptions, and downtime between sessions. A fourth bucket, other idle time, is not overhead and is shown only beside it. Overhead is measured separately and never folded into the active-time figures. The standard allowance that a projection would add for it is an owner value (A-5, the standard allowance); this file computes an illustration and does not choose it. Source: `dataset/4ee616f7a807/table.json` and `dataset/4ee616f7a807/table-report.md` (section "Overhead on top of working time"), computed from `dataset/4ee616f7a807/dataset.jsonl`. The interruption bound used by the split is 7200 seconds, an illustration of owner value A-4.
+
+The overhead is measured only on the public records whose coverage is complete, which are the sample of every overhead figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15. The first table pools them, in whole seconds. A share is the hours of the component divided by the active hours. The result is reported as measured: the shares are above one hundred percent because interruption gaps (gaps longer than the interruption bound) are long next to active time, and it is not smoothed. Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+Source: `dataset/4ee616f7a807/table.json` and `dataset/4ee616f7a807/dataset.jsonl`, pooled over the public records with complete coverage.
+
+| Idle seconds | n records | Active hours (sum) | Human wait (share of active) | Interruption (share of active) | Downtime (share of active) | Overhead (share of active) | Other idle time, not overhead (share of active) | Thin status of n records (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| 300 | 7 | 33.008 | 6.662 (20.2 percent) | 46.273 (140.2 percent) | 26.076 (79.0 percent) | 79.012 (239.4 percent) | 0.442 (1.3 percent) | thin at 10, 15 |
+| 900 | 7 | 38.637 | 3.142 (8.1 percent) | 45.107 (116.7 percent) | 25.576 (66.2 percent) | 73.825 (191.1 percent) | 0.000 (0.0 percent) | thin at 10, 15 |
+| 1800 | 7 | 42.420 | 1.701 (4.0 percent) | 43.357 (102.2 percent) | 24.984 (58.9 percent) | 70.042 (165.1 percent) | 0.000 (0.0 percent) | thin at 10, 15 |
+
+The spread of the overhead share (overhead hours divided by active hours) over single records:
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, one share per public record with complete coverage and active hours above zero.
+
+| Idle seconds | n with active hours above zero | p25 | p50 | p75 | min | max | Records with overhead above active hours | Records where interruption is the largest component | Thin status of n with active hours above zero (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| 300 | 7 | 0.294 | 1.547 | 3.401 | 0.279 | 36.181 | 4 | 4 | thin at 10, 15 |
+| 900 | 7 | 0.127 | 1.196 | 2.184 | 0.118 | 20.710 | 4 | 4 | thin at 10, 15 |
+| 1800 | 7 | 0.000 | 0.999 | 1.922 | 0.000 | 12.367 | 3 | 4 | thin at 10, 15 |
+
+Each component per class, as the p50 in hours and, in brackets, the p50 share of active hours (a share of one half means half of the active hours). A class with n of 2 or less is n only.
+
+Source: `dataset/4ee616f7a807/table.json`, over the records with complete coverage.
+
+| Class key | Class | Idle seconds | n records | Human wait: p50 hours (p50 share of active hours) | Interruption: p50 hours (p50 share) | Downtime: p50 hours (p50 share) | Thin status of n records (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- |
+| issue type plus recorded complexity word | Bug / medium | 300 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Bug / medium | 900 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Bug / medium | 1800 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Bug / complex | 300 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Bug / complex | 900 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Bug / complex | 1800 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Feature / medium | 300 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Feature / medium | 900 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Feature / medium | 1800 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Feature / complex | 300 | 2 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Feature / complex | 900 | 2 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | Feature / complex | 1800 | 2 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | no type / medium | 300 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | no type / medium | 900 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | no type / medium | 1800 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | no type / complex | 300 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | no type / complex | 900 | 1 | n only | n only | n only | n only |
+| issue type plus recorded complexity word | no type / complex | 1800 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | Bug / not-complex | 300 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | Bug / not-complex | 900 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | Bug / not-complex | 1800 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | Bug / complex | 300 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | Bug / complex | 900 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | Bug / complex | 1800 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | Feature / complex | 300 | 3 | 1.024 (0.274) | 12.204 (0.849) | 0.259 (0.035) | thin at 5, 10, 15 |
+| issue type plus complex or not complex | Feature / complex | 900 | 3 | 0.103 (0.007) | 11.871 (0.763) | 0.092 (0.014) | thin at 5, 10, 15 |
+| issue type plus complex or not complex | Feature / complex | 1800 | 3 | 0.000 (0.000) | 11.371 (0.693) | 0.000 (0.000) | thin at 5, 10, 15 |
+| issue type plus complex or not complex | no type / complex | 300 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | no type / complex | 900 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | no type / complex | 1800 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | no type / no-paths | 300 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | no type / no-paths | 900 | 1 | n only | n only | n only | n only |
+| issue type plus complex or not complex | no type / no-paths | 1800 | 1 | n only | n only | n only | n only |
+
+Illustration of the standard allowance (owner value A-5), computed by the rule stored in `policy.json`: At idle 900 s, over the records with complete coverage, the medians of the share of active hours are, rounded by the rule stored in policy.json: downtime 0 percent, human wait 10 percent, interruption 90 percent, overhead 120 percent. This is computed, not chosen. n 7; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: thin at 10, 15. Both this illustration and the pooled figures above rest on few records.
+
+### Identity check
+
+Computed from `dataset/4ee616f7a807/dataset.jsonl`: for each public record whose `event_span_hours` is not null, the span is compared with active hours plus the four bucket fields (human wait, interruption, downtime, other idle) at each idle threshold, in whole seconds (`to_seconds`).
+
+- Records checked, which have a stored `event_span_hours`: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+- Records with a null `event_span_hours`, not checked: 48. n 48; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
+- Records with at least one failure, among the records checked: 0 of 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+Source: `dataset/4ee616f7a807/dataset.jsonl`, the records checked above.
+
+| Idle seconds | n records checked | Records where the sum differs from the span | Thin status of n records checked (floors 5, 10 and 15) |
+| --- | --- | --- | --- |
+| 300 | 7 | 0 | thin at 10, 15 |
+| 900 | 7 | 0 | thin at 10, 15 |
+| 1800 | 7 | 0 | thin at 10, 15 |
+
+- Non-public repositories, counts only: records checked: 0. n 0; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: n only.
+- Non-public repositories, counts only: records with a null `event_span_hours`, not checked: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
+- Non-public repositories, counts only: records with at least one failure, among the records checked: 0 of 0. n 0; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: n only.
+
+### Caveats of the overhead figures
+
+- UNVERIFIED: a line of type user can also be a tool result, so a long wait for a tool is counted as a human wait. The two cannot be told apart without reading message content, which is not allowed.
+- When sessions overlap, a gap in one session that contains an event of another session is counted as a gap between sessions (downtime). So downtime can be overstated and human wait understated for such records.
+- The interruption bound (7200 seconds) is an illustration of owner value A-4 (the interruption bound). A different bound moves time between interruption and human wait.
+- Only records with complete coverage have overhead figures. They are recent and host-specific, and the overhead share is above one hundred percent in the pooled figures, so the figures say how large the measured overhead was on these records and not what a standard allowance should be.
+
+## UNVERIFIED sources, thin classes and owner values
+
+### UNVERIFIED sources
+
+The source survey (`.dev/estimation/evidence/source-survey.md`) lists these sources as UNVERIFIED, each with the command tried and its output:
+
+- Orca servers on other hosts.
+- Pull-request monitor logs in `orca-port-evidence` folders: 5 files. n 5; source .dev/estimation/evidence/source-survey.md; thin status at the floors 5, 10 and 15: thin at 10, 15. And under `.local/state`: 1 file. n 1; source .dev/estimation/evidence/source-survey.md; thin status at the floors 5, 10 and 15: n only.
+- Pull-request monitor logs on other machines.
+- Coverage of the non-public snapshot records by plan ledgers and by <non-public repository> monitor logs. Non-public snapshot records counted: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
+
+Also UNVERIFIED: the label names that carry the security and data-migration flag, in `evidence/registry-per-claim.md`, section "Source of the security and data-migration flag (UNVERIFIED)". The overhead split rests on the UNVERIFIED assumption about tool results given above. The quoted figures that were not recounted are listed in the comparison table with the reason.
+
+Coverage of the other time sources, copied from the survey (its counts were taken from the snapshot the survey names, which holds the same issues as this one):
+
+Source: `.dev/estimation/evidence/source-survey.md`, the coverage table of the survey. Each count in its cells is replaced by a pointer and listed with its n in the figures table below it.
+
+| Time source | Reachable | History depth | Snapshot issues covered | Identifies an issue |
+| --- | --- | --- | --- | --- |
+| Orca worker records | yes (local runtime) | dispatches 2026-10-26 15:42:07 to 2026-11-20 02:47:17; runs created 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z | see the figures table (by worktree folder or task text), see the figures table | no (a worktree folder name and free task text) |
+| Issue-watcher audit records | yes (see the figures table) | 2026-11-25T14:40:04Z, when the first watcher store was created, to 2026-11-30T21:29:10Z, the last line read | see the figures table, see the figures table | yes (`issue` field of audit lines, see the figures table) |
+| Pull-request monitor run logs | yes (see the figures table) | folder stamps 20261023 to 20261130 on see the figures table; event timestamps 2026-11-24T18:21:52.834089+00:00 to 2026-11-30T07:52:11.983877+00:00 in the IronClaude files | see the figures table by worktree folder name; see the figures table | no (a pull request number; the folder `issue-<N>` that holds the file names an issue) |
+| Plan ledgers `progress.md` under `.dev/tasks/done/` | yes | `created:` times 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z | see the figures table and see the figures table by a text mention | no |
+
+Source: `.dev/estimation/evidence/source-survey.md`, the counts of the coverage table, one per row.
+
+| Time source | Column of the survey table | Figure | n | Thin status of n (floors 5, 10 and 15) | Source of the figure |
+| --- | --- | --- | --- | --- | --- |
+| Orca worker records | Snapshot issues covered | 3 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
+| Orca worker records | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
+| Issue-watcher audit records | Reachable | 3 state folders | 3 | thin at 5, 10, 15 | .dev/estimation/evidence/source-survey.md |
+| Issue-watcher audit records | Snapshot issues covered | 2 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
+| Issue-watcher audit records | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
+| Issue-watcher audit records | Identifies an issue | 4 issues | 4 | thin at 5, 10, 15 | .dev/estimation/evidence/source-survey.md |
+| Pull-request monitor run logs | Reachable | 46 files | 46 | not thin | .dev/estimation/evidence/source-survey.md |
+| Pull-request monitor run logs | History depth | 29 of the 46 files | 46 | not thin | .dev/estimation/evidence/source-survey.md |
+| Pull-request monitor run logs | Snapshot issues covered | 16 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
+| Pull-request monitor run logs | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
+| Plan ledgers `progress.md` under `.dev/tasks/done/` | Snapshot issues covered | 41 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
+| Plan ledgers `progress.md` under `.dev/tasks/done/` | Snapshot issues covered | 1 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
+
+### Classes that are thin at each illustration floor
+
+Source: `table-report.md` of the snapshot, section "Sample sizes and thin classes". Each list names the classes whose n is below the floor, by the n of active hours, of elapsed hours at merge and of elapsed hours at close. Classes named n only have n of 2 or less.
+
+#### issue type plus recorded complexity word
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "Sample sizes and thin classes", the class counts of the class key named above.
+
+| Class | n records | n active hours | n elapsed at merge | n elapsed at close | Thin status of n records (floors 5, 10 and 15) | Thin status of n active hours (floors 5, 10 and 15) | Thin status of n elapsed at merge (floors 5, 10 and 15) | Thin status of n elapsed at close (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| Bug / simple | 1 | 0 | 1 | 1 | n only | n only | n only | n only |
+| Bug / medium | 4 | 1 | 4 | 4 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
+| Bug / complex | 3 | 1 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
+| Feature / simple | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
+| Feature / medium | 6 | 1 | 6 | 6 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
+| Feature / complex | 11 | 2 | 10 | 11 | thin at 15 | n only | thin at 15 | thin at 15 |
+| Task / simple | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
+| Task / medium | 1 | 0 | 1 | 1 | n only | n only | n only | n only |
+| no type / simple | 5 | 0 | 0 | 5 | thin at 10, 15 | n only | n only | thin at 10, 15 |
+| no type / medium | 8 | 1 | 8 | 8 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
+| no type / complex | 12 | 1 | 11 | 12 | thin at 15 | n only | thin at 15 | thin at 15 |
+
+- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium; no type / simple
+  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium
+- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium
+  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium
+- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
+- Classes named `n only` are listed with their n in the table of classes with too few records, in the section on how projected time varies with complexity.
+
+#### issue type plus complex or not complex
+
+Source: `dataset/4ee616f7a807/table-report.md`, section "Sample sizes and thin classes", the class counts of the class key named above.
+
+| Class | n records | n active hours | n elapsed at merge | n elapsed at close | Thin status of n records (floors 5, 10 and 15) | Thin status of n active hours (floors 5, 10 and 15) | Thin status of n elapsed at merge (floors 5, 10 and 15) | Thin status of n elapsed at close (floors 5, 10 and 15) |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| Bug / not-complex | 3 | 1 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
+| Bug / complex | 5 | 1 | 5 | 5 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
+| Feature / not-complex | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
+| Feature / complex | 16 | 3 | 16 | 16 | not thin | thin at 5, 10, 15 | not thin | not thin |
+| Feature / no-paths | 1 | 0 | 0 | 1 | n only | n only | n only | n only |
+| Task / complex | 3 | 0 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
+| no type / not-complex | 7 | 0 | 5 | 7 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
+| no type / complex | 14 | 1 | 14 | 14 | thin at 15 | n only | thin at 15 | thin at 15 |
+| no type / no-paths | 4 | 1 | 0 | 4 | thin at 5, 10, 15 | n only | n only | thin at 5, 10, 15 |
+
+- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
+  - by n of elapsed hours at merge: Bug / not-complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / no-paths
+  - by n of elapsed hours at close: Bug / not-complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / no-paths
+- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
+  - by n of elapsed hours at merge: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / no-paths
+  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / no-paths
+- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
+  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
+  - by n of elapsed hours at merge: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
+  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
+- Classes named `n only` are listed with their n in the table of classes with too few records, in the section on how projected time varies with complexity.
+
+### Owner values the figures depend on
+
+None of these is chosen here. Each is read from `policy.json` and shown as an illustration.
+
+| Owner value | Stored as in policy.json | Illustration shown | Figures that depend on it |
+| --- | --- | --- | --- |
+| O-1 | idle_thresholds_seconds | [300, 900, 1800] | active hours, the overhead split, the two-sided table at the line, the identity check |
+| O-2 | clock_end | "merge of the last linked pull request, with the close time recorded beside it" | elapsed hours at merge and at close, and the windows of the wall-clock bound |
+| O-6 | range_quantiles | ["p25", "p50", "p75"] | the p25, p50 and p75 columns of every class table |
+| O-3 | sample_floor | [5, 10, 15] | every thin status |
+| O-5 | simple_medium_band_hours | 4 | no figure here |
+| O-18 | acquisition_retry_bound | 3 | no figure here |
+| A-4 | interruption_bound_seconds | 7200 | the split of the time over the idle threshold into interruption and human wait |
+| A-5 | standard_allowance | none chosen | the computed illustration of the allowance |
+| O-9 | acceptance_margin | none chosen | no figure here (no illustration exists) |
+| O-9 | confusion_cap | none chosen | no figure here (no illustration exists) |
+| O-9 | minimum_evaluable_coverage | none chosen | no figure here (no illustration exists) |
+| O-10 | the cutoff of the launch rule (not in policy.json) | 16 hours is today's rule, shown as a fact, not proposed | the two-sided table at the line |
diff --git a/.dev/estimation/tools/findings_figures.py b/.dev/estimation/tools/findings_figures.py
new file mode 100644
index 000000000..1b381b9dc
--- /dev/null
+++ b/.dev/estimation/tools/findings_figures.py
@@ -0,0 +1,1455 @@
+"""Compute every figure of ``evidence/findings.md`` from a finalized snapshot and write the findings from them.
+
+Run from the repository root (three steps; each prints one line):
+
+    uv run python -I .dev/estimation/tools/findings_figures.py figures   # writes evidence/findings-figures.json
+    uv run python -I .dev/estimation/tools/findings_figures.py render    # writes evidence/findings.md from that json
+    uv run python -I .dev/estimation/tools/findings_figures.py check     # machine check of findings.md
+
+``figures`` reads only: the public ``dataset.jsonl``, ``table.json``, ``table-report.md`` and ``manifest.json`` of the
+snapshot; the raw pages the snapshot was built from (their tree hash is checked against the manifest); the local scout and
+summary files of this checkout (``.dev/issues``); ``policy.json``; the two evidence files of the earlier steps; and the
+quoted figures of ``merged-requirements.md`` section 3. It reads the local dataset of non-public repositories for counts
+only and writes no per-record figure of it. Every number in the json is formatted here, so the markdown holds no number
+that was typed by hand: ``findings_template.txt`` holds prose without digits and ``{{name}}`` placeholders that
+``render`` fills from the json, and ``check`` fails on any number token of ``findings.md`` that is not in the json.
+
+Every figure is built with ``fig(value, population, source, floors)``: ``population`` is the list, set or dict of the
+records (or files) that the figure counts or takes a share of, never a number, and n is its length. ``check`` also runs a
+coverage lint (``coverage_problems``) over the whole rendered file: each count, share or hours figure must carry
+``n <k>; source <file>; thin status at the floors ...: <status>`` itself, or sit in a table row whose table has an n column,
+a Thin status column and a source (a Source column or a ``Source:`` line directly before the table). Every n column of such
+a table has its own Thin status column (``Thin status of X`` for the n column headed X), the status must follow from that n,
+and a p50, p75 or ratio that holds a number must not sit beside the status ``n only`` of its own n.
+
+The class tables of the section on complexity are built from ``table.json`` (``class_rows``) and cross-checked cell by cell
+against the stored ``table-report.md`` (``check_class_rows``); generation fails on any difference.
+"""
+from __future__ import annotations
+
+import json
+import re
+import sys
+from collections import Counter
+from decimal import ROUND_HALF_UP, Decimal
+from pathlib import Path
+
+try:
+    from tools import acquire, active_time, build_dataset, records
+    from tools import table as tb
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import acquire, active_time, build_dataset, records
+    from tools import table as tb
+
+SNAPSHOT = "4ee616f7a807"
+REPO = "IronbellyOrg/IronClaude"
+RAW_FOLDER = "IronbellyOrg__IronClaude"
+REQUIREMENTS = ".dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md"
+LINE_HOURS = 16  # today's launch rule line; a fact of the rule, not a value chosen here (the cutoff is an owner decision)
+WORDS = ("simple", "medium", "complex")
+BUCKETS = active_time.BUCKETS
+COMPONENTS = ("human_wait", "interruption", "downtime")
+TEMPLATE = "findings_template.txt"
+FIGURES_FILE = "findings-figures.json"
+FINDINGS_FILE = "findings.md"
+NUMBER = re.compile(r"(?<![\w.\-])\d+(?:\.\d+)?(?![\w\-])")  # a standalone number; not part of a name, date, id or range
+QUOTE_NUMBER = re.compile(r"(?<![\w.])\d+(?:\.\d+)?")
+PLACEHOLDER = re.compile(r"\{\{([a-z0-9_]+)\}\}")
+OLD_SNAPSHOT_DATASET_FLAG = "estimate-exceeds-wallclock"
+STATUS_PATTERN = r"(?:n only|not thin|thin at \d+(?:, \d+)*)"
+ANNOTATION = re.compile(r"n (\d+); source ([^;]+); thin status at the floors (\d+(?:, \d+)*(?: and \d+)?): (" + STATUS_PATTERN + r")\.?")
+LINT_NUMBER = re.compile(r"(?<![\w.\-#/])\d+(?:\.\d+)?(?![\w\-/])")  # a figure: not part of a name, date, id, path or issue number
+TIMESTAMP = re.compile(r"\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})?)?|\b20\d{6}\b")
+FILE_LIKE = re.compile(r"\.(?:md|jsonl|json|txt|py)\b")
+
+
+# ---- small helpers ----
+
+def hours_dec(seconds):
+    return (Decimal(seconds) / Decimal(3600)).quantize(Decimal("0.000001"))
+
+
+def seconds_of(hours):
+    return active_time.to_seconds(Decimal(hours))
+
+
+def pct(part, whole):
+    """A percentage with one decimal (halves go up); the word 'percent' is added by the caller."""
+    if not whole:
+        return "-"
+    return str((Decimal(part) * 100 / Decimal(whole)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))
+
+
+def ofn(part, whole):
+    return f"{part} of {whole}"
+
+
+def one(value):
+    """Hours with one decimal, the way the quoted figures are printed."""
+    return format(Decimal(value).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP), "f")
+
+
+def plain(value):
+    """A number without trailing zeros (8, 0.5, 12)."""
+    value = Decimal(value)
+    return format(value.quantize(Decimal(1)) if value == value.to_integral_value() else value.normalize(), "f")
+
+
+def status(n, floors):
+    return tb.flag(n, floors)
+
+
+def floors_text(floors):
+    return ", ".join(str(f) for f in floors[:-1]) + f" and {floors[-1]}"
+
+
+def table_lines(headers, rows):
+    return tb.md(headers, rows)
+
+
+def size_of(population):
+    """n of a figure: the length of the list, set or dict of the records it counts. A bare number is refused."""
+    if isinstance(population, (str, bytes, int, float, Decimal)) or not hasattr(population, "__len__"):
+        raise TypeError(f"a figure takes the records it counts, not a number or a text: {population!r}")
+    return len(population)
+
+
+def annotation(population, source, floors):
+    """``n <n>; source <file>; thin status at the floors <floors>: <status>.`` with n = len(population)."""
+    n = size_of(population)
+    if ";" in source or not FILE_LIKE.search(source):
+        raise ValueError(f"a source must be a file or table path without a semicolon: {source!r}")
+    return f"n {n}; source {source}; thin status at the floors {floors_text(floors)}: {status(n, floors)}."
+
+
+def fig(value, population, source, floors):
+    """The value, then its annotation: n is the length of ``population``, the records the figure counts or takes a share of."""
+    return f"{str(value).rstrip('.')}. {annotation(population, source, floors)}"
+
+
+def n_cells(population, floors):
+    """The n and Thin status cells of a table row whose figure counts ``population``."""
+    n = size_of(population)
+    return [n, status(n, floors)]
+
+
+def counted(k, what):
+    """A stand-in list for a count that a stored file or the survey states without listing the items (n = that count)."""
+    return [what] * int(k)
+
+
+def word_of(rec):
+    return rec["claim_complexity"] if rec["claim_complexity"] in WORDS else "other"
+
+
+def type_label(rec):
+    return rec["issue_type"] or "no type"
+
+
+def load_json(path):
+    return json.loads(Path(path).read_text(encoding="utf-8"), parse_float=Decimal)
+
+
+# ---- counting rules (hand-checked in test_findings_figures.py) ----
+
+def wall_seconds(rec, kind):
+    """The wall-clock window of a record in whole seconds, or None when it has no end of that kind.
+
+    ``close``: claim comment to the close of the issue; ``merge``: claim comment to the merge of the last linked pull
+    request (only when that is the clock end); ``start``: the resolved start (claim, first commit or first transcript
+    event) to the clock end.
+    """
+    if kind == "close":
+        a, b = rec["claim_created_at"], rec["closed_at"]
+    elif kind == "merge":
+        a, b = rec["claim_created_at"], rec["end_at"] if rec["end_kind"] == "last-linked-pr-merge" else None
+    elif kind == "start":
+        a, b = rec["start_at"], rec["end_at"]
+    else:
+        raise ValueError(kind)
+    if not a or not b:
+        return None
+    return int((records.ts(b) - records.ts(a)).total_seconds())
+
+
+def estimate_seconds(rec):
+    hours = rec["claim_estimate_hours"]
+    return None if hours is None else seconds_of(hours)
+
+
+def exceed_counts(recs, kind):
+    """Per recorded word and in total: records with a positive window, estimate above it, estimate above twice it.
+
+    A record with no numeric estimate (a range), no end of that kind, or a window of zero or less seconds is counted
+    apart and is in none of the three counts.
+    """
+    out = {w: {"n": 0, "above": 0, "twice": 0} for w in (*WORDS, "other", "all")}
+    apart = {"no_estimate": 0, "no_end": 0, "not_positive": 0}
+    for r in recs:
+        est = estimate_seconds(r)
+        if est is None:
+            apart["no_estimate"] += 1
+            continue
+        window = wall_seconds(r, kind)
+        if window is None:
+            apart["no_end"] += 1
+            continue
+        if window <= 0:
+            apart["not_positive"] += 1
+            continue
+        for key in (word_of(r), "all"):
+            out[key]["n"] += 1
+            out[key]["above"] += est > window
+            out[key]["twice"] += est > 2 * window
+    return out, apart
+
+
+def clusters(recs):
+    """Distinct numeric estimates with their counts, in total and per recorded word; ranges are counted apart."""
+    values = {}
+    ranges = 0
+    for r in recs:
+        if r["claim_estimate_hours"] is None:
+            ranges += 1
+            continue
+        key = Decimal(r["claim_estimate_hours"]).normalize()
+        cell = values.setdefault(key, Counter())
+        cell["all"] += 1
+        cell[word_of(r)] += 1
+    return dict(sorted(values.items())), ranges
+
+
+def side(hours_value, line=LINE_HOURS):
+    """'under' for at or under the line, else 'over' (compared in whole seconds)."""
+    return "under" if seconds_of(hours_value) <= line * 3600 else "over"
+
+
+def having_both(rows, estimate_of, measured_of):
+    """The rows that have both numbers: the population of a two-sided table."""
+    return [r for r in rows if estimate_of(r) is not None and measured_of(r) is not None]
+
+
+def two_sided(rows, estimate_of, measured_of, line=LINE_HOURS):
+    """2 by 2 counts of estimate side against measured side for the rows that have both numbers."""
+    cells = Counter()
+    for r in having_both(rows, estimate_of, measured_of):
+        cells[(side(estimate_of(r), line), side(measured_of(r), line))] += 1
+    return cells
+
+
+def window_population(recs, kind):
+    """The records that ``exceed_counts`` counts for a window: a numeric estimate and a window of more than zero seconds."""
+    return [r for r in recs if estimate_seconds(r) is not None and (wall_seconds(r, kind) or 0) > 0]
+
+
+def identity_check(recs, thresholds):
+    """event_span_hours against active hours plus the four bucket fields, in whole seconds, at each threshold.
+
+    A record with null event_span_hours is not checked. Returns counts and the thresholds that failed per record.
+    """
+    checked, failed, null_span = 0, [], 0
+    per_threshold = {t: {"checked": 0, "failed": 0} for t in thresholds}
+    for r in recs:
+        if r["event_span_hours"] is None:
+            null_span += 1
+            continue
+        checked += 1  # the checked records are the ones with a span: see ``span_split``
+        span = active_time.to_seconds(r["event_span_hours"])
+        bad = False
+        for t in thresholds:
+            total = active_time.to_seconds(tb.entry(r["active_hours_by_threshold"], t)["union_hours"])
+            total += sum(active_time.to_seconds(tb.entry(r[f"{b}_hours_by_threshold"], t)["hours"]) for b in BUCKETS)
+            per_threshold[t]["checked"] += 1
+            if total != span:
+                per_threshold[t]["failed"] += 1
+                bad = True
+        if bad:
+            failed.append(r["record_key"])
+    return {"records": len(recs), "checked": checked, "null_span": null_span, "failed_records": len(failed),
+            "per_threshold": per_threshold}
+
+
+def span_split(recs):
+    """The records the identity check looks at (a span is stored) and the ones it leaves out (null span)."""
+    return [r for r in recs if r["event_span_hours"] is not None], [r for r in recs if r["event_span_hours"] is None]
+
+
+def pooled_overhead(complete, thresholds):
+    """Sums in whole seconds over complete-coverage records, per threshold, with the per-record share spread."""
+    out = []
+    for t in thresholds:
+        sums = Counter()
+        shares, above, interruption_largest = [], 0, 0
+        for r in complete:
+            active = active_time.to_seconds(tb.entry(r["active_hours_by_threshold"], t)["union_hours"])
+            part = {b: active_time.to_seconds(tb.entry(r[f"{b}_hours_by_threshold"], t)["hours"]) for b in BUCKETS}
+            overhead = sum(part[c] for c in COMPONENTS)
+            sums["active"] += active
+            sums["overhead"] += overhead
+            sums["span"] += active_time.to_seconds(r["event_span_hours"])
+            for b in BUCKETS:
+                sums[b] += part[b]
+            if active:
+                shares.append((Decimal(overhead) / Decimal(active)).quantize(tb.Q))
+            above += overhead > active
+            interruption_largest += part["interruption"] > max(part["human_wait"], part["downtime"])
+        out.append({"idle_seconds": t, "n": len(complete), "sums": dict(sums), "shares": tb.stats(shares),
+                    "n_shares": len(shares), "above_active": above, "interruption_largest": interruption_largest})
+    return out
+
+
+# ---- reading the inputs ----
+
+def parse_scout(text):
+    mode = re.search(r"^- Mode:\s*(\w+)", text, re.M)
+    issue = re.search(r"^- Issue:\s*#(\d+)", text, re.M)
+    start = text.find("### First guesses")
+    guess = re.compile(r"^- Complexity:\s*(simple|medium|complex)\b", re.M | re.I).search(text, start) if start >= 0 else None
+    return {"mode": mode.group(1) if mode else None, "issue": int(issue.group(1)) if issue else None,
+            "guess": guess.group(1).lower() if guess else None, "marker": bool(re.search(r"ob-442|throwaway", text, re.I))}
+
+
+def parse_summary(text):
+    issue = re.search(r"^- Issue:\s*\S*/issues/(\d+)", text, re.M)
+    word = re.search(r"^- Complexity:\s*(simple|medium|complex)\b", text, re.M | re.I)
+    return {"issue": int(issue.group(1)) if issue else None, "word": word.group(1).lower() if word else None,
+            "marker": bool(re.search(r"ob-442|throwaway", text, re.I))}
+
+
+def read_local_sample(issues_dir):
+    scouts = [parse_scout(p.read_text(encoding="utf-8")) for p in sorted(Path(issues_dir).glob("*/scout.md"))]
+    summaries = [parse_summary(p.read_text(encoding="utf-8")) for p in sorted(Path(issues_dir).glob("*/issue-summary.md"))]
+    return scouts, summaries
+
+
+def pair_up(scouts, summaries):
+    """One entry per issue whose claim scout has a first guess and whose summary has a complexity word."""
+    by_summary = {s["issue"]: s for s in summaries if s["issue"] is not None and s["word"]}
+    pairs = []
+    for sc in scouts:
+        if sc["mode"] == "claim" and sc["guess"] and sc["issue"] in by_summary:
+            sm = by_summary[sc["issue"]]
+            pairs.append({"issue": sc["issue"], "guess": sc["guess"], "word": sm["word"],
+                          "throwaway": sc["marker"] or sm["marker"]})
+    return pairs
+
+
+def section_of(text, title):
+    """The lines under ``## <title>`` of a report, up to the next ``## `` heading (heading line left out)."""
+    lines = text.splitlines()
+    start = next(i for i, ln in enumerate(lines) if ln == f"## {title}") + 1
+    end = next((i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines))
+    return lines[start:end]
+
+
+def trim(lines):
+    while lines and not lines[0].strip():
+        lines = lines[1:]
+    while lines and not lines[-1].strip():
+        lines = lines[:-1]
+    return lines
+
+
+def quoted_numbers(requirements_text, needle):
+    """The numbers of a phrase quoted from section 3 of the merged requirements; the phrase must be in that text."""
+    if needle not in requirements_text:
+        raise ValueError(f"quoted phrase not found in the merged requirements: {needle!r}")
+    return [Decimal(m.group(0)) for m in QUOTE_NUMBER.finditer(needle)]
+
+
+def top_folder(path):
+    return path.split("/", 1)[0] if "/" in path else "(root)"
+
+
+# ---- copied tables and survey figures ----
+
+POLICY_TABLE_HEADER = "Stored as in policy.json"
+SAMPLE_HEADER = ["Class", "Records", "n active hours", "n elapsed at merge", "n elapsed at close"]
+TITLE_COUNT = re.compile(r" \((\d+) (files?)\)")
+TITLE_RECORDS = re.compile(r"\bthe (\d+) non-public snapshot records\b")
+SURVEY_OF = re.compile(r"(\d+) of (?:the )?(\d+)( files)?( IronClaude| non-public)?")
+SURVEY_COUNT = re.compile(r"(\d+) (state folders|files|issues)")
+SURVEY_DEPTH = re.compile(r" within \d+ directory levels")
+POINTER = "see the figures table"
+CLASS_SECTION = "How time varies with complexity"
+RATIO_N_HEADER = "n of ratio (smaller of the two n)"
+
+
+def split_cells(line):
+    return [c.strip() for c in line.strip().strip("|").split("|")]
+
+
+def class_rows(table, floors):
+    """The rows of the class tables of the section on complexity, built from ``table.json`` the way ``table.py`` builds
+    the report's section "How time varies with complexity" (``complexity_section``).
+
+    Each row is ``(family label, issue type label, report cells, new cells)``. The report cells are the eight cells the
+    report prints (complexity, figure, n, p50, p75, lower class, n of lower class, ratio); the new cells add one thin status
+    per n: the status of the class n (it covers the p50 and p75), of the n of the lower class, and of the n of the ratio (the
+    smaller of the two n; it covers the ratio). Where a class has no lower class, the lower-class and ratio cells, with their
+    status cells, are ``-``.
+    """
+    out = []
+    for f in table["families"]:
+        looked_up = {(r["issue_type"], r["complexity"], r["figure"], r["idle_seconds"]): r for r in f["ratios"]}
+        for issue_type in dict.fromkeys(c["issue_type"] for c in f["classes"]):
+            for c in (c for c in f["classes"] if c["issue_type"] == issue_type):
+                for name, idle, s in tb.figure_rows(c):
+                    r = looked_up.get((issue_type, c["complexity"], name, idle))
+                    small = None if r is None else min(r["n"], r["n_lower"])
+                    p50 = "n only" if s["n"] <= tb.N_ONLY else tb.fmt(s["p50"])
+                    p75 = "n only" if s["n"] <= tb.N_ONLY else tb.fmt(s["p75"])
+                    lower = "-" if r is None else r["lower_complexity"]
+                    n_lower = "-" if r is None else r["n_lower"]
+                    ratio = "-" if r is None else "n only" if small <= tb.N_ONLY else tb.fmt(r["ratio"])
+                    report = [c["complexity"] or "none", tb.figure_label(name, idle), s["n"], p50, p75, lower, n_lower, ratio]
+                    new = [report[0], report[1], s["n"], tb.flag(s["n"], floors), p50, p75, lower, n_lower,
+                           "-" if r is None else tb.flag(r["n_lower"], floors), "-" if r is None else small, ratio,
+                           "-" if r is None else tb.flag(small, floors)]
+                    out.append((tb.family_label(f), issue_type or "no type", [str(x) for x in report], new))
+    return out
+
+
+def report_class_rows(report_text):
+    """The class table rows of the stored report's section "How time varies with complexity", without the Thin column:
+    ``(family label, issue type label, first eight cells)`` per row."""
+    out, family, issue = [], None, None
+    for ln in trim(section_of(report_text, CLASS_SECTION)):
+        if ln.startswith("#### "):
+            issue = ln[5:]
+        elif ln.startswith("### "):
+            family = ln[4:]
+        elif ln.startswith("|"):
+            cells = split_cells(ln)
+            if cells[0] != "Complexity" and not set(cells[0]) <= {"-"}:
+                out.append((family, issue, cells[:8]))
+    return out
+
+
+def check_class_rows(rows, report_text):
+    """Fail on any difference between the rows built from table.json and the same rows of the stored report: the n, p50,
+    p75, lower class, n of lower class and ratio of every (class, figure) row must be equal."""
+    mine = [(fam, issue, report) for fam, issue, report, _ in rows]
+    stored = report_class_rows(report_text)
+    for k, (a, b) in enumerate(zip(mine, stored), 1):
+        if a != b:
+            raise ValueError(f"class table row {k} differs from table-report.md: built {a}, stored {b}")
+    if len(mine) != len(stored):
+        raise ValueError(f"the class tables hold {len(mine)} rows, table-report.md holds {len(stored)}")
+
+
+def class_tables_text(rows, thin_header, source_line):
+    """The class tables of the section on complexity: one table per class key and issue type, with the thin status of each of
+    the three n columns (class, lower class, ratio) beside it."""
+    header = ["Complexity", "Figure", "n", thin_header("n"), "p50", "p75", "Lower class", "n of lower class", thin_header("n of lower class"),
+              RATIO_N_HEADER, "Ratio p50 / lower p50", thin_header("n of ratio")]
+    groups = {}
+    for family, issue, _, new in rows:
+        groups.setdefault(family, {}).setdefault(issue, []).append(new)
+    out = []
+    for family, issues in groups.items():
+        out += [f"### {family}", ""]
+        for issue, members in issues.items():
+            out += [f"#### {issue}", "", source_line, "", *table_lines(header, members), ""]
+    return "\n".join(out).rstrip("\n")
+
+
+def add_source_lines(lines, source_line):
+    """Put a ``Source:`` line, with a blank line after it, directly before every table of a block of report lines."""
+    out, prev_table = [], False
+    for ln in lines:
+        is_table = ln.startswith("|")
+        if is_table and not prev_table:
+            out += [source_line, ""]
+        out.append(ln)
+        prev_table = is_table
+    return out
+
+
+def augment_sample_tables(lines, floors, ftext):
+    """Add one Thin status column per n column to each class count table of the report's thin class section."""
+    out, i = [], 0
+    while i < len(lines):
+        if not lines[i].startswith("|"):
+            out.append(lines[i])
+            i += 1
+            continue
+        j = i
+        while j < len(lines) and lines[j].startswith("|"):
+            j += 1
+        block = [split_cells(ln) for ln in lines[i:j]]
+        if block[0] != SAMPLE_HEADER:
+            raise ValueError(f"the class count table of the report has another header than expected: {block[0]}")
+        names = ["n records", *SAMPLE_HEADER[2:]]
+        out += tb.md(["Class", *names, *(f"Thin status of {h} (floors {ftext})" for h in names)],
+                     [[c[0], *c[1:], *(tb.flag(int(x), floors) for x in c[1:])] for c in block[2:]])
+        i = j
+    return out
+
+
+def thin_class_lines(sample_lines, floors, ftext, report_path):
+    """The thin class section of the report with Thin status columns, a Source line per table and demoted headings.
+
+    The lists of classes named n only (which carry a count in brackets) are not repeated: the table of classes with too
+    few records in the section on complexity lists them with n and thin status.
+    """
+    out, skipping = [], False
+    for ln in add_source_lines(augment_sample_tables(sample_lines, floors, ftext),
+                               f"Source: `{report_path}`, section \"Sample sizes and thin classes\", the class counts of the class key named above."):
+        if ln.startswith("- Classes named `n only`"):
+            out.append("- Classes named `n only` are listed with their n in the table of classes with too few records, in the section on how projected time varies with complexity.")
+            skipping = True
+            continue
+        if skipping and ln.startswith("  - "):
+            continue
+        skipping = False
+        out.append("#" + ln if ln.startswith("#") else ln)
+    return out
+
+
+def unverified_bullet(title, non_public, local_src, survey_file, floors):
+    """One UNVERIFIED source of the survey; each count in its title gets its own n, source and thin status."""
+
+    def files(m):
+        k = int(m.group(1))
+        return f": {k} {m.group(2)}. {annotation(counted(k, 'file'), survey_file, floors)}"
+
+    out = TITLE_COUNT.sub(files, title)
+    m = TITLE_RECORDS.search(title)
+    if m:
+        k = int(m.group(1))
+        if k != len(non_public):
+            raise ValueError("the survey names another number of non-public snapshot records than this snapshot holds")
+        out = TITLE_RECORDS.sub("the non-public snapshot records", out) + " " + fig(f"Non-public snapshot records counted: {k}", non_public, local_src, floors)
+    return "- " + re.sub(r"\.{2,}", ".", out).replace(". and ", ". And ")
+
+
+def survey_coverage_text(cov_table, recs, non_public, local_src, survey_file, floors):
+    """The survey's coverage table with every count of its cells listed as one row of a figures table, with n and thin status."""
+    header = split_cells(cov_table[0])
+    body = [split_cells(ln) for ln in cov_table[2:]]
+    figures, rows = [], []
+    for row in body:
+        name, new_row = row[0], [row[0]]
+        for col, cell in zip(header[1:], row[1:]):
+            cell = SURVEY_DEPTH.sub("", cell)
+
+            def of(m, name=name, col=col):
+                n = int(m.group(2))
+                if m.group(3):
+                    pop = counted(n, "file")
+                elif n == len(recs) and "non-public" not in (m.group(4) or ""):
+                    pop = recs
+                elif n == len(non_public):
+                    pop = non_public
+                else:
+                    raise ValueError(f"a count of the survey table matches no population of this snapshot: {m.group(0)!r}")
+                figures.append([name, col, m.group(0).strip(), *n_cells(pop, floors), survey_file])
+                return POINTER
+
+            def plain_count(m, name=name, col=col):
+                figures.append([name, col, m.group(0), *n_cells(counted(int(m.group(1)), m.group(2)), floors), survey_file])
+                return POINTER
+
+            cell = SURVEY_COUNT.sub(plain_count, SURVEY_OF.sub(of, cell))
+            if LINT_NUMBER.findall(TIMESTAMP.sub(" ", re.sub(r"`[^`]*`", " ", cell))):
+                raise ValueError(f"a number of the survey table is not listed as a figure: {cell!r}")
+            new_row.append(cell)
+        rows.append(new_row)
+    ftext = floors_text(floors)
+    return "\n".join([
+        f"Source: `{survey_file}`, the coverage table of the survey. Each count in its cells is replaced by a pointer and listed with its n in the figures table below it.", "",
+        *tb.md(["Time source", *header[1:]], rows), "",
+        f"Source: `{survey_file}`, the counts of the coverage table, one per row.", "",
+        *tb.md(["Time source", "Column of the survey table", "Figure", "n", f"Thin status of n (floors {ftext})", "Source of the figure"], figures),
+    ])
+
+
+# ---- the figures ----
+
+def compute(root, snapshot=SNAPSHOT):
+    root = Path(root).resolve()
+    repo_root = root.parents[1]
+    folder = root / "dataset" / snapshot
+    manifest = load_json(folder / "manifest.json")
+    policy, _, _ = build_dataset.check_policy(root)
+    recs = tb.load(folder / "dataset.jsonl")
+    table = load_json(folder / "table.json")
+    report_text = (folder / "table-report.md").read_text(encoding="utf-8")
+    floors = list(policy["sample_floor"]["illustration"])
+    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
+    bound = policy["interruption_bound_seconds"]["illustration"]
+    ftext = floors_text(floors)
+    text = {}
+    ds = f"dataset/{snapshot}/dataset.jsonl"
+    tj = f"dataset/{snapshot}/table.json"
+    tr = f"dataset/{snapshot}/table-report.md"
+    survey_file = ".dev/estimation/evidence/source-survey.md"
+    input_snapshot = manifest["input_snapshot"]
+    raw_folder = f"dataset/{input_snapshot}/raw/{RAW_FOLDER}"
+    src_issues, src_comments, src_index = f"{raw_folder}/issues/*.json", f"{raw_folder}/comments/*.json", f"{raw_folder}/index/index.json"
+    src_scout, src_summary = ".dev/issues/*/scout.md", ".dev/issues/*/issue-summary.md"
+    src_scout_both = f"{src_scout} and {src_summary}"
+
+    def stated(value, population, source):
+        return fig(value, population, source, floors)
+
+    def n_of(population):
+        return n_cells(population, floors)
+
+    def thin_header(what):
+        return f"Thin status of {what} (floors {ftext})"
+
+    # integrity of the inputs
+    raw = root / "dataset" / input_snapshot / "raw" / RAW_FOLDER
+    raw_ok = build_dataset.tree_hash(raw) == manifest["source_hashes"][f"raw/{REPO}"]
+    rebuilt = build_dataset.dumps(tb.build_table(recs, policy, manifest)) + "\n"
+    table_ok = rebuilt == (folder / "table.json").read_text(encoding="utf-8")
+    report_ok = tb.render(table) == report_text
+    first_ids = {r["issue_number"] for r in tb.load(root / "dataset" / input_snapshot / "dataset.jsonl")}
+    same_issues = first_ids == {r["issue_number"] for r in recs}
+    local_path = root / "local" / snapshot / "dataset.jsonl"
+    local_recs = tb.load(local_path) if local_path.is_file() else []
+    n_non_public = manifest_non_public(manifest)
+    if local_recs and len(local_recs) != n_non_public:
+        raise ValueError("the local dataset and the manifest disagree on the number of non-public records")
+    non_public = local_recs or counted(n_non_public, "non-public record")  # the manifest holds the count when the local file is absent
+    local_src = f"local/{snapshot}/dataset.jsonl (never committed)"
+    text["integrity"] = "\n".join([
+        f"- The raw pages the snapshot was built from (`dataset/{input_snapshot}/raw/`) match the hash in the manifest: {'yes' if raw_ok else 'NO'}.",
+        f"- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: {'yes' if table_ok else 'NO'}.",
+        f"- Rendering `table-report.md` from `table.json` gives the stored file byte for byte: {'yes' if report_ok else 'NO'}.",
+        f"- The issue list of the snapshot the source survey counted (`{input_snapshot}`) equals the issue list of this snapshot: {'yes' if same_issues else 'NO'}.",
+    ])
+    if not (raw_ok and table_ok and report_ok):
+        raise ValueError("an input of the findings does not match its stored hash or its table")
+
+    # introduction
+    complete = [r for r in recs if r["active_coverage"] == "complete"]
+    scouts, summaries = read_local_sample(repo_root / ".dev" / "issues")
+    text["snapshot"] = snapshot
+    text["floors"] = ftext
+    text["thresholds"] = ", ".join(str(t) for t in thresholds)
+    text["line_hours"] = str(LINE_HOURS)
+    text["bound_seconds"] = str(bound)
+    text["raw_captured"] = manifest["raw_data_captured"]
+    text["population"] = "\n".join([
+        "  - " + stated(f"Records of public repositories in this snapshot: {len(recs)}", recs, ds),
+        "  - " + stated(f"Records of non-public repositories, held back so that no per-record figure of them is stored here: {len(non_public)}", non_public, local_src),
+    ])
+
+    # coverage
+    by_coverage = {k: [r for r in recs if r["active_coverage"] == k] for k in ("complete", "partial", "unavailable")}
+    cov_rows = [[k, len(v), len(recs), pct(len(v), len(recs)), status(len(v), floors), status(len(recs), floors)] for k, v in by_coverage.items()]
+    figs_of = {id(r): tb.figures(r, thresholds) for r in recs}
+    elapsed_only = [r for r in recs if r["active_coverage"] != "complete" and (figs_of[id(r)]["merge"] is not None or figs_of[id(r)]["close"] is not None)]
+    with_merge = [r for r in recs if figs_of[id(r)]["merge"] is not None]
+    with_close = [r for r in recs if figs_of[id(r)]["close"] is not None]
+    tc = tb_counts(table)
+    if (len(elapsed_only), len(with_merge), len(with_close), len(complete)) != (tc["elapsed_only"], tc["elapsed_merge"], tc["elapsed_close"], tc["active_authoritative"]):
+        raise ValueError("the record lists and the counts of table.json disagree")
+    non_public_cov = {k: [r for r in local_recs if r["active_coverage"] == k] for k in ("complete", "partial", "unavailable")}
+    text["coverage"] = "\n".join([
+        f"Source: `{ds}`, field `active_coverage`, over the public records.", "",
+        *table_lines(["Transcript coverage", "n records", "n public records", "Percent of public records", thin_header("n records"), thin_header("n public records")], cov_rows), "",
+        "- " + stated(f"Public records with authoritative active hours, the sample behind every active hours figure: {len(complete)}", complete, ds),
+        "- " + stated(f"Public records with elapsed time only (no authoritative active hours): {len(elapsed_only)}", elapsed_only, tj),
+        "- " + stated(f"Public records with elapsed hours at the merge end: {len(with_merge)}", with_merge, tj),
+        "- " + stated(f"Public records with elapsed hours at the close end: {len(with_close)}", with_close, tj),
+        "- " + stated(f"Non-public repositories, counts only, records with complete coverage: {len(non_public_cov['complete'])} of {len(local_recs) or len(non_public)}; "
+                 f"partial: {len(non_public_cov['partial'])} of {len(local_recs) or len(non_public)}; unavailable: {len(non_public_cov['unavailable'])} of {len(local_recs) or len(non_public)}",
+                 non_public, local_src),
+    ])
+
+    # scout against recorded complexity
+    pairs = pair_up(scouts, summaries)
+    claim_scouts = [s for s in scouts if s["mode"] == "claim"]
+    guessed = [s for s in claim_scouts if s["guess"]]
+    groups = {"all pairs": pairs, "throwaway live checks": [p for p in pairs if p["throwaway"]],
+              "other claims": [p for p in pairs if not p["throwaway"]]}
+    by_issue = {r["issue_number"]: r for r in recs}
+    joined = [dict(p, claim=by_issue[p["issue"]]["claim_complexity"]) for p in pairs if p["issue"] in by_issue]
+    scout_rows = []
+    for name, group in groups.items():
+        eq = sum(p["guess"] == p["word"] for p in group)
+        scout_rows.append([f"Summary complexity equals scout first guess, {name}", *n_of(group)[:1], eq, pct(eq, len(group)), n_of(group)[1]])
+    eq_claim = sum(p["guess"] == p["claim"] for p in joined)
+    eq_sum_claim = sum(p["word"] == p["claim"] for p in joined)
+    scout_rows.append(["Claim comment word (dataset) equals scout first guess", *n_of(joined)[:1], eq_claim, pct(eq_claim, len(joined)), n_of(joined)[1]])
+    scout_rows.append(["Claim comment word (dataset) equals summary word", *n_of(joined)[:1], eq_sum_claim, pct(eq_sum_claim, len(joined)), n_of(joined)[1]])
+    text["scout"] = "\n".join([
+        "The sample is local to this checkout.", "",
+        "- " + stated(f"Scout files present: {len(scouts)}", scouts, src_scout),
+        "- " + stated(f"Claim scouts: {len(claim_scouts)} of {len(scouts)} scout files", scouts, src_scout),
+        "- " + stated(f"Claim scouts that carry a first guess of complexity: {len(guessed)} of {len(claim_scouts)} claim scouts", claim_scouts, src_scout),
+        "- " + stated(f"Summary files present: {len(summaries)}", summaries, src_summary),
+        "- " + stated(f"Issues with both a first guess and a summary word: {len(pairs)} of {len(guessed)} claim scouts that carry a first guess", guessed, src_scout_both), "",
+        f"Source: `{src_scout}` and `{src_summary}` of this checkout, and `{ds}` for the claim comment word.", "",
+        *table_lines(["Comparison", "n", "Equal", "Percent equal", thin_header("n")], scout_rows), "",
+        "- " + stated(f"A claim is a throwaway live check when its scout or summary names the test folder of the live checks or the word throwaway: {len(groups['throwaway live checks'])} of {len(pairs)} issues with both files", pairs, src_scout_both),
+    ])
+    scout_data = {"pairs": len(pairs), "equal": sum(p["guess"] == p["word"] for p in pairs),
+                  "differ_issues": sorted(p["issue"] for p in pairs if p["guess"] != p["word"]),
+                  "throwaway": len(groups["throwaway live checks"]),
+                  "throwaway_equal": sum(p["guess"] == p["word"] for p in groups["throwaway live checks"]),
+                  "real": len(groups["other claims"]), "real_equal": sum(p["guess"] == p["word"] for p in groups["other claims"]),
+                  "summary_files": len(summaries)}
+
+    # estimates against the wall clock
+    windows = (("close", "claim comment to the close of the issue"), ("merge", "claim comment to the merge of the last linked pull request"),
+               ("start", "earliest known start to the clock end"))
+    wall_rows, apart_lines, exceed = [], [], {}
+    for kind, label in windows:
+        res, apart = exceed_counts(recs, kind)
+        exceed[kind] = res
+        for w in (*WORDS, "all"):
+            c = res[w]
+            members = [r for r in window_population(recs, kind) if w == "all" or word_of(r) == w]
+            if len(members) != c["n"]:
+                raise ValueError("a window population and its count disagree")
+            wall_rows.append([label, w, *n_of(members)[:1], c["above"], pct(c["above"], c["n"]), c["twice"], n_of(members)[1]])
+        apart_lines.append("- " + stated(f"{label}: records left out of the counts: no numeric estimate (a range) {apart['no_estimate']} of {len(recs)}, "
+                                    f"no end of that kind {apart['no_end']} of {len(recs)}, a window of zero or less seconds {apart['not_positive']} of {len(recs)}", recs, ds))
+    close_window = window_population(recs, "close")
+    flagged = sum(OLD_SNAPSHOT_DATASET_FLAG in r["quality_flags"] for r in recs)
+    pre_claim = sum("pre-claim" in r["quality_flags"] for r in recs)
+    edited = sum("claim-comment-edited" in r["quality_flags"] for r in recs)
+    re_claimed = sum("re-claim" in r["quality_flags"] for r in recs)
+    text["wallclock"] = "\n".join([
+        f"Source: `{ds}`, fields `claim_estimate_hours`, `claim_created_at`, `start_at`, `closed_at`, `end_at`, `end_kind`; counted in whole "
+        "seconds (an estimate is above the window when its seconds are more).", "",
+        *table_lines(["Window", "Recorded complexity", "n with a window", "Estimate above the window", "Percent", "Estimate above twice the window",
+                      thin_header("n with a window")], wall_rows), "",
+        *apart_lines, "",
+        "- " + stated(f"Cross-check: the dataset flag `{OLD_SNAPSHOT_DATASET_FLAG}` (claim comment to close) is set on {flagged} of {len(recs)} records", recs, ds),
+        "- " + stated(f"Cross-check: this count of the same window is {exceed['close']['all']['above']} of {len(close_window)} records with a window", close_window, ds),
+        "- " + stated(f"Records whose start is before their claim comment (flag `pre-claim`): {pre_claim} of {len(recs)}", recs, ds),
+        "- " + stated(f"Claim comments that were edited: {edited} of {len(recs)}; claims that were claimed again: {re_claimed} of {len(recs)}. The first claim comment is the one read", recs, ds),
+    ])
+
+    # clusters
+    values, ranges = clusters(recs)
+    numeric_recs = [r for r in recs if r["claim_estimate_hours"] is not None]
+    range_recs = [r for r in recs if r["claim_estimate_hours"] is None]
+    by_value = {v: [r for r in numeric_recs if Decimal(r["claim_estimate_hours"]).normalize() == v] for v in values}
+    if [len(by_value[v]) for v in values] != [c["all"] for c in values.values()] or len(range_recs) != ranges:
+        raise ValueError("the cluster lists and the cluster counts disagree")
+    rows = [[plain(v), *n_of(by_value[v])[:1], c["simple"], c["medium"], c["complex"], c["other"], n_of(by_value[v])[1]] for v, c in values.items()]
+    top_value, top_cell = max(values.items(), key=lambda kv: (kv[1]["all"], -kv[0]))
+    by_word_numeric = {w: [r for r in numeric_recs if word_of(r) == w] for w in WORDS}
+    by_word_values = {w: sorted({Decimal(r["claim_estimate_hours"]).normalize() for r in by_word_numeric[w]}) for w in WORDS}
+    text["clusters"] = "\n".join([
+        "- " + stated(f"Records that hold a range instead of a number, not in the table: {ranges} of {len(recs)}", recs, ds),
+        "- " + stated(f"Distinct estimate values among the numeric estimates: {len(values)}", numeric_recs, ds), "",
+        f"Source: `{ds}`, field `claim_estimate_hours`.", "",
+        *table_lines(["Estimate (hours)", "n records", "Recorded simple", "Recorded medium", "Recorded complex", "Other or none", thin_header("n records")], rows), "",
+        "- " + stated(f"The most common value is {plain(top_value)} hours, {top_cell['all']} of {len(numeric_recs)} numeric estimates ({pct(top_cell['all'], len(numeric_recs))} percent)", numeric_recs, ds),
+        *["- " + stated(f"Recorded {w}: {len(by_word_values[w])} distinct values, " + ", ".join(plain(v) for v in by_word_values[w]) + " hours", by_word_numeric[w], ds) for w in WORDS],
+    ])
+
+    # features at the 16-hour line
+    feats = [r for r in recs if r["issue_type"] == "Feature"]
+    untyped = [r for r in recs if r["issue_type"] is None]
+    feats_numeric = [r for r in feats if r["claim_estimate_hours"] is not None]
+    cross = Counter((word_of(r), side(r["claim_estimate_hours"])) for r in feats_numeric)
+    under_total = sum(v for (w, s), v in cross.items() if s == "under")
+    disagree = cross[("complex", "under")] + sum(cross[(w, "over")] for w in ("simple", "medium"))
+    by_word_feats = {w: [r for r in feats_numeric if word_of(r) == w] for w in WORDS}
+    cross_rows = [[w, cross[(w, "under")], cross[(w, "over")], *n_of(by_word_feats[w])] for w in WORDS]
+    sm_feats = [r for r in feats_numeric if word_of(r) in ("simple", "medium")]
+    sm_over = sum(cross[(w, "over")] for w in ("simple", "medium"))
+    max_sm = max((Decimal(r["claim_estimate_hours"]) for r in sm_feats), default=None)
+    feature_complete = [r for r in feats if r["active_coverage"] == "complete"]
+    two_blocks = []
+    for t in thresholds:
+        est_of = lambda r: r["claim_estimate_hours"]  # noqa: E731
+        meas_of = lambda r, t=t: tb.entry(r["active_hours_by_threshold"], t)["union_hours"]  # noqa: E731
+        members = having_both(feature_complete, est_of, meas_of)
+        cells = two_sided(feature_complete, est_of, meas_of)
+        if not members:
+            two_blocks += ["- " + stated(f"Idle {t} s: the table cannot be filled, because no feature has authoritative active hours", feature_complete, ds), ""]
+            continue
+        two_blocks += [f"Source: `{ds}`, features with authoritative active hours, idle {t} s.", "",
+                       *table_lines(["Estimate side \\ measured active hours", f"at or under {LINE_HOURS} hours", f"over {LINE_HOURS} hours", "n (all features in this table)", thin_header("n")],
+                                    [[f"estimate at or under {LINE_HOURS} hours", cells[("under", "under")], cells[("under", "over")], *n_of(members)],
+                                     [f"estimate over {LINE_HOURS} hours", cells[("over", "under")], cells[("over", "over")], *n_of(members)]]), ""]
+    elapsed_blocks = []
+    for label, measured in (("elapsed hours at merge", lambda r: r["elapsed_hours"] if r["end_kind"] == "last-linked-pr-merge" else None),
+                            ("elapsed hours at close", lambda r: records.hours_between(r["start_at"], r["closed_at"]) if r["closed_at"] else None)):
+        est_of = lambda r: r["claim_estimate_hours"]  # noqa: E731
+        members = having_both(feats, est_of, measured)
+        cells = two_sided(feats, est_of, measured)
+        elapsed_blocks += [f"Source: `{ds}`, features that have an estimate and {label} (an upper bound of effort, not effort).", "",
+                           *table_lines(["Estimate side \\ " + label, f"at or under {LINE_HOURS} hours", f"over {LINE_HOURS} hours", "n (all features in this table)", thin_header("n")],
+                                        [[f"estimate at or under {LINE_HOURS} hours", cells[("under", "under")], cells[("under", "over")], *n_of(members)],
+                                         [f"estimate over {LINE_HOURS} hours", cells[("over", "under")], cells[("over", "over")], *n_of(members)]]), ""]
+    feature_active = table_lines(
+        ["Recorded word", "Estimate (hours)", "Elapsed hours, start to clock end", *(f"Active hours, idle {t} s" for t in thresholds), "n (features in this table)", thin_header("n")],
+        [[word_of(r), plain(r["claim_estimate_hours"]), tb.fmt(r["elapsed_hours"]),
+          *(tb.fmt(tb.entry(r["active_hours_by_threshold"], t)["union_hours"]) for t in thresholds), *n_of(feature_complete)] for r in feature_complete])
+    text["features"] = "\n".join([
+        "- " + stated(f"Records whose issue type is Feature: {len(feats)} of {len(recs)} public records", recs, ds),
+        "- " + stated(f"Public records with no issue type, which cannot be told apart as features and are not in these tables: {len(untyped)} of {len(recs)}", recs, ds),
+        "- " + stated(f"Features with a numeric estimate: {len(feats_numeric)} of {len(feats)} features", feats, ds),
+        "- " + stated(f"Features with an estimate at or under {LINE_HOURS} hours: {under_total} of {len(feats_numeric)} ({pct(under_total, len(feats_numeric))} percent); over {LINE_HOURS} hours: {len(feats_numeric) - under_total} of {len(feats_numeric)}", feats_numeric, ds), "",
+        f"Source: `{ds}`, features with a numeric estimate, split by the recorded complexity word.", "",
+        *table_lines(["Recorded complexity word (features)", f"Estimate at or under {LINE_HOURS} hours", f"Estimate over {LINE_HOURS} hours", "n", thin_header("n")], cross_rows), "",
+        "- " + stated(f"The word and the hours disagree when a feature is recorded complex with an estimate at or under {LINE_HOURS} hours, or recorded simple or medium with an estimate over {LINE_HOURS} hours: "
+                 f"{disagree} of {len(feats_numeric)} features ({pct(disagree, len(feats_numeric))} percent)", feats_numeric, ds),
+        "- " + stated(f"Simple or medium features with an estimate over {LINE_HOURS} hours: {sm_over} of {len(sm_feats)} simple and medium features; the largest estimate of a simple or medium feature is {plain(max_sm) if max_sm is not None else 'none'} hours", sm_feats, ds), "",
+        f"Two-sided tables at the {LINE_HOURS}-hour line, estimate side against measured side (the union of active hours at each idle threshold).", "",
+        "- " + stated(f"Features with authoritative active hours: {len(feature_complete)} of {len(feats)} features", feats, ds), "",
+        *two_blocks,
+        "- " + stated(f"The other {len(feats) - len(feature_complete)} of the {len(feats)} features have no authoritative active hours, so their measured side cannot be filled at any idle threshold "
+                      "and they are not in the two-sided tables above", feats, ds), "",
+        *(["- " + stated(f"The features with authoritative active hours, one row each: {len(feature_complete)}", feature_complete, ds), "",
+           f"Source: `{ds}`, the features with authoritative active hours.", "", *feature_active, ""] if feature_complete else []),
+        "Estimate side against elapsed hours, for the features that have both numbers (elapsed hours are an upper bound):", "", *elapsed_blocks,
+    ])
+
+    # comparison with the quoted figures
+    requirements = (repo_root / REQUIREMENTS).read_text(encoding="utf-8")
+    rows = []
+    q = lambda needle: quoted_numbers(requirements, needle)  # noqa: E731
+
+    def add(key, name, quoted, new, population, source, note="", verdict=None):
+        """One comparison line; ``population`` is the list the figure counts or takes a share of (n is its length).
+
+        The verdict is yes or no by exact text unless the caller names another.
+        """
+        if verdict is None:
+            verdict = "not comparable" if str(quoted) == "-" else "yes" if str(quoted) == str(new) else "no"
+        rows.append([key, name, quoted, new, verdict, *n_of(population), source, note])
+        return verdict
+
+    def not_recounted(key, what, reason):
+        rows.append([key, what, "-", "-", "not recounted", "-", "-", "-", reason])
+
+    raw_issues = acquire.load_pages(raw, "issues")
+    closed = [i for i in raw_issues if "pull_request" not in i and i["state"] == "closed"]
+    reasons = Counter(i["state_reason"] for i in closed)
+    types = Counter((i.get("type") or {}).get("name") for i in closed)
+    a = q("191 closed issues: 109 completed, 81 not planned, 1 duplicate")
+    new = [len(closed), reasons["completed"], reasons["not_planned"], reasons["duplicate"]]
+    for name, qv, nv in zip(("closed issues", "completed", "not planned", "duplicate"), a, new):
+        add("E-1", name, plain(qv), nv, closed, src_issues)
+    b = q("45 Feature, 13 Bug, 3 Task, 3 Test, 127 with no type; 64 carry a type")
+    typed = len(closed) - types[None]
+    for name, qv, nv in zip(("Feature", "Bug", "Task", "Test", "no type", "carry a type"), b,
+                            (types["Feature"], types["Bug"], types["Task"], types["Test"], types[None], typed)):
+        add("E-1", f"issue type {name}", plain(qv), nv, closed, src_issues)
+    e2 = q("set on 73 closed issues, 46 of them completed")
+    stored = [i for i in closed if any(v.get("issue_field_name") == "Complexity" for v in (i.get("issue_field_values") or []))]
+    add("E-2", "closed issues with the Complexity field set (stored value, any time)", plain(e2[0]), len(stored), closed, src_issues,
+        "the dataset keeps the create-time value only when the timeline proves it")
+    add("E-2", "of them completed", plain(e2[1]), sum(i["state_reason"] == "completed" for i in stored), stored, src_issues)
+    proven = sum(r["create_time_complexity"] is not None for r in recs)
+    add("E-2", "completed claims whose create-time field is proven by the timeline", "-", proven, recs, ds, "no quoted figure of this kind")
+    e3 = q("87 issues carry a claim comment")
+    index = load_json(raw / "index" / "index.json")
+    add("E-3", "closed issues carrying a claim comment", plain(e3[0]), len(index["claimed_issues"]), closed, src_index,
+        "the quoted count is over issues of every state; open issues are not in the raw pages", verdict="not comparable")
+    claim_times = sorted(c["created_at"] for c in acquire.load_pages(raw, "comments") if acquire.MARKER in (c.get("body") or ""))
+    first_claim = claim_times[0][:10]
+    needle3 = "the first is dated 2026-11-04"
+    if needle3 not in requirements:
+        raise ValueError("quoted first claim date not found")
+    add("E-3", "date of the first claim comment", "2026-11-04", first_claim, claim_times, src_comments)
+    word_counts = Counter(word_of(r) for r in recs)
+    e4_first = q("24 complex, 19 medium, 8 simple")
+    e4_total = q("51 claimed issues closed as completed")
+    add("E-4", "completed claims (population)", plain(e4_total[0]), len(recs), recs, ds, "claims closed after the quoted count are included")
+    for name, qv in zip(("complex", "medium", "simple"), e4_first):
+        add("E-4", f"first claim comment says {name}", plain(qv), word_counts[name], recs, ds)
+    if "One claim comment in 51 was edited" not in requirements:
+        raise ValueError("quoted edited-claim phrase not found")
+    add("E-4", "claim comments edited (the quote says one)", "1", edited, recs, ds)
+    e5a = q("equals the scout's in 23 (only #512 differs)")
+    e5b = q("14 of the 24 are throwaway live checks")
+    e5c = q("on the 10 real claims it is 9 of 10")
+    add("E-5", "claims where both files parse", plain(q("In the 24 local claims where both files parse")[0]), scout_data["pairs"], pairs, src_scout_both)
+    add("E-5", "summary equals scout", plain(e5a[0]), scout_data["equal"], pairs, src_scout_both)
+    add("E-5", "issues where they differ", plain(e5a[1]), ", ".join(str(i) for i in scout_data["differ_issues"]) or "none", pairs, src_scout_both)
+    add("E-5", "throwaway live checks", plain(e5b[0]), scout_data["throwaway"], pairs, src_scout_both)
+    add("E-5", "other claims", plain(e5c[0]), scout_data["real"], pairs, src_scout_both)
+    add("E-5", "other claims where summary equals scout", plain(e5c[1]), scout_data["real_equal"], groups["other claims"], src_scout_both)
+    e6 = q("Of the 24 completed claims labelled complex, 5 carry estimates of 16 hours or less: #390 10, #512 12, #571 3, #638 14, #826 12")
+    complex_recs = [r for r in recs if word_of(r) == "complex"]
+    low = [r for r in complex_recs if r["claim_estimate_hours"] is not None and seconds_of(r["claim_estimate_hours"]) <= LINE_HOURS * 3600]
+    add("E-6", "completed claims recorded complex", plain(e6[0]), len(complex_recs), recs, ds)
+    add("E-6", f"of them with an estimate at or under {LINE_HOURS} hours", plain(e6[1]), len(low), complex_recs, ds)
+    quoted_pairs = {int(e6[i]): Decimal(e6[i + 1]) for i in range(3, len(e6), 2)}
+    new_pairs = {r["issue_number"]: Decimal(r["claim_estimate_hours"]) for r in low}
+    add("E-6", "issue and hours of those claims", ", ".join(f"{k} {plain(v)}" for k, v in sorted(quoted_pairs.items())),
+        ", ".join(f"{k} {plain(v)}" for k, v in sorted(new_pairs.items())), low, ds)
+    cts = [r for r in recs if r["create_time_complexity"] is not None]
+    e7 = q("Of 30 completed claims that also carry the create-time field, 8 disagree with the claim, and 7 of those 8 are rated higher at claim. #504 and #764 had the field Simple and the claim complex at 18 hours; they closed 4.3 and 1.8 wall-clock hours after the claim")
+    order = {w: i for i, w in enumerate(WORDS)}
+    stored_by_issue = {i["number"]: next((v["single_select_option"]["name"].lower() for v in i.get("issue_field_values") or []
+                                          if v.get("issue_field_name") == "Complexity"), None) for i in closed}
+    with_stored = [r for r in recs if stored_by_issue.get(r["issue_number"])]
+    dis_stored = [r for r in with_stored if stored_by_issue[r["issue_number"]] != word_of(r)]
+    hi_stored = [r for r in dis_stored if order.get(word_of(r), -1) > order.get(stored_by_issue[r["issue_number"]], -1)]
+    dis_proven = [r for r in cts if r["create_time_complexity"] != word_of(r)]
+    hi_proven = [r for r in dis_proven if order.get(word_of(r), -1) > order.get(r["create_time_complexity"], -1)]
+    add("E-7", "completed claims that carry the field (stored value, any time)", plain(e7[0]), len(with_stored), with_stored, src_issues)
+    add("E-7", "field and claim disagree", plain(e7[1]), len(dis_stored), with_stored, src_issues)
+    add("E-7", "of those, claim rated higher", plain(e7[2]), len(hi_stored), dis_stored, src_issues)
+    add("E-7", "same, with the field proven at create by the timeline: carry the field", "-", len(cts), cts, ds, "stricter definition")
+    add("E-7", "same, proven: disagree", "-", len(dis_proven), cts, ds, "stricter definition")
+    add("E-7", "same, proven: of those, claim rated higher", "-", len(hi_proven), dis_proven, ds, "stricter definition")
+    for number, new_hours in ((int(e7[4]), e7[7]), (int(e7[5]), e7[8])):
+        r = by_issue.get(number)
+        got = "not in the dataset" if r is None else (one(hours_dec(wall_seconds(r, "close"))) if wall_seconds(r, "close") is not None else "-")
+        add("E-7", f"hours from claim to close of the claim for issue {number}", plain(new_hours), got, [r] if r else [], ds)
+    e8 = {w: q(n) for w, n in (("simple", "simple 26 claims (0.1-4 h)"), ("medium", "medium 24 (6-16 h)"), ("complex", "complex 35 (3-56 h)"))}
+    numeric_by_word = {w: [r for r in recs if word_of(r) == w and r["claim_estimate_hours"] is not None] for w in WORDS}
+    for w in WORDS:
+        st = tb.stats([Decimal(r["claim_estimate_hours"]) for r in numeric_by_word[w]])
+        qv = e8[w]
+        add("E-8", f"{w}: claims; smallest to largest estimate (hours)",
+            f"{plain(qv[0])}; {plain(qv[1])} to {plain(qv[2])}", f"{st['n']}; {plain(st['min'])} to {plain(st['max'])}", numeric_by_word[w], ds,
+            "the quote counts every claim, open issues included; this counts completed claims", verdict="not comparable")
+    e8b = q("No simple or medium completed claim was estimated above 12 hours")
+    sm = numeric_by_word["simple"] + numeric_by_word["medium"]
+    add("E-8", "completed simple or medium claims with an estimate above 12 hours", "0", sum(Decimal(r["claim_estimate_hours"]) > e8b[0] for r in sm), sm, ds)
+    e9 = q("The 18 medium estimates take only the values 6, 8 and 12, and 10 of them are exactly 8")
+    med_recs = numeric_by_word["medium"]
+    med = Counter(Decimal(r["claim_estimate_hours"]).normalize() for r in med_recs)
+    add("E-9", "medium estimates (n)", plain(e9[0]), len(med_recs), med_recs, ds)
+    add("E-9", "distinct medium values", ", ".join(plain(x) for x in e9[1:4]), ", ".join(plain(v) for v in sorted(med)), med_recs, ds)
+    add("E-9", "medium estimates that are exactly 8", plain(e9[4]), med[Decimal(8)], med_recs, ds)
+    e10 = q("28 of 51 completed claims estimated more hours than passed between claim comment and close (complex 14 of 24, medium 10 of 18, simple 4 of 9)")
+    cl = exceed["close"]
+    close_by_word = {w: [r for r in close_window if word_of(r) == w] for w in WORDS}
+    add("E-10", "estimate above claim-to-close time, all", f"{plain(e10[0])} of {plain(e10[1])}", ofn(cl["all"]["above"], cl["all"]["n"]), close_window, ds)
+    for i, w in enumerate(("complex", "medium", "simple")):
+        add("E-10", f"same, recorded {w}", f"{plain(e10[2 + 2 * i])} of {plain(e10[3 + 2 * i])}", ofn(cl[w]["above"], cl[w]["n"]), close_by_word[w], ds)
+    e10b = q("With the last linked merge as the end: 28 of 46")
+    mg = exceed["merge"]
+    add("E-10", "same, claim to last linked merge", f"{plain(e10b[0])} of {plain(e10b[1])}", ofn(mg["all"]["above"], mg["all"]["n"]), window_population(recs, "merge"), ds)
+    e10c = q("15 of 51 exceed twice the window")
+    add("E-10", "estimate above twice the claim-to-close time", f"{plain(e10c[0])} of {plain(e10c[1])}", ofn(cl["all"]["twice"], cl["all"]["n"]), close_window, ds)
+    if "Without two scratch probes (#452, #365): 26 of 49" not in requirements:
+        raise ValueError("quoted scratch-probe phrase not found")
+    rows.append(["E-10", "the count without two scratch probes", "-", "-", "not recounted", "-", "-", "-",
+                 "the probes are named by hand in the quote; no rule here selects them"])
+    e11 = {w: q(n) for w, n in (("complex", "complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24)"),
+                                ("medium", "medium 8.0 h (p25 3.9, p75 13.6, n 18)"), ("simple", "simple 2.0 h (p25 0.6, p75 10.5, n 9)"))}
+    for w in ("complex", "medium", "simple"):
+        members = close_by_word[w]
+        st = tb.stats([hours_dec(wall_seconds(r, "close")) for r in members])
+        qv = e11[w]
+        quoted_text = f"p50 {one(qv[0])}, p25 {one(qv[1])}, p75 {one(qv[2])}" + (f", max {one(qv[3])}" if w == "complex" else "") + f", n {plain(qv[-1])}"
+        new_text = f"p50 {one(st['p50'])}, p25 {one(st['p25'])}, p75 {one(st['p75'])}" + (f", max {one(st['max'])}" if w == "complex" else "") + f", n {st['n']}"
+        add("E-11", f"claim-to-close hours, {w}", quoted_text, new_text, members, ds)
+    e11b = q("#346 and #394 closed two seconds apart, ten days after their claims")
+    lag = [r for r in recs if r["issue_number"] in (int(e11b[0]), int(e11b[1]))]
+    gap = abs(int((records.ts(lag[0]["closed_at"]) - records.ts(lag[1]["closed_at"])).total_seconds())) if len(lag) == 2 else None
+    days = sorted(Decimal(wall_seconds(r, "close")) / 86400 for r in lag if wall_seconds(r, "close") is not None)
+    add("E-11", "the two issues closed together, long after their claims: seconds apart; days after their claims", "2; 10",
+        "-" if gap is None else f"{gap}; {', '.join(one(x) for x in days)}", lag, ds)
+    e12 = q("Of the 51 completed claims: 25 have a closing reference, 40 a branch named `issue-<N>`, 24 a closing keyword in the body; 46 have at least one of the three. 46 of the 51 link a merged pull request")
+    chan = Counter()
+    for r in recs:
+        for c in {c for p in r["merged_prs"] for c in p["link_channel"]}:
+            chan[c] += 1
+    linked = [r for r in recs if r["merged_prs"]]
+    for name, key, qv in (("closing reference", "closing_reference", e12[1]), ("branch named for the issue", "branch", e12[2]), ("closing keyword in the body", "closing_keyword", e12[3])):
+        add("E-12", f"claims linked through a {name}", plain(qv), chan[key], recs, ds)
+    add("E-12", "claims linked by at least one channel", plain(e12[4]), len(linked), recs, ds)
+    add("E-12", "merged pull requests listed in the raw index", plain(q("567 merged pull requests since")[0]), index["merged_pull_requests_listed"], index["pull_requests"], src_index,
+        "the quote counts since a date the raw index does not state")
+    e13a = q("130 session transcripts on this host")
+    coverage_path = root / "local" / input_snapshot / "transcript-coverage.json"
+    interval_path = root / "local" / input_snapshot / "transcript-intervals.jsonl"
+    coverage_src = f"local/{input_snapshot}/transcript-coverage.json (never committed)"
+    # the coverage counts are used only when the interval file they belong to is the one the manifest hashed
+    coverage = (json.loads(coverage_path.read_text(encoding="utf-8")) if coverage_path.is_file() and interval_path.is_file()
+                and build_dataset.file_hash(interval_path) == manifest["transcript_interval_sha256"] else None)
+    if coverage is not None:  # the coverage file stores counts only, so the lists below are stand-ins of that length
+        files = counted(coverage["transcript_files"], "transcript file")
+        add("E-13", "session transcript files on this host (the quote counts by modification time)", plain(e13a[0]), len(files), files, coverage_src,
+            "different counting method; not reconciled")
+        add("E-13", "issues with at least one attributed session (quote: attribution unverified)", "-", coverage["issues_with_attributed_sessions"],
+            counted(coverage["issues_with_attributed_sessions"], "issue"), coverage_src, "")
+    e13b = q("29 of the 51 completed claims were claimed on or after that date")
+    after = sum(r["claim_created_at"] >= "2026-11-16" for r in recs)
+    add("E-13", "claims made on or after the quoted oldest transcript date", plain(e13b[0]), after, recs, ds)
+    e14 = q("25 `.dev/issues/*/issue-summary.md` files in this checkout by one count, 24 past summaries by another")
+    add("E-14", "summary files in this checkout", f"{plain(e14[0])} or {plain(e14[1])}", len(summaries), summaries, src_summary,
+        "the quoted counts differ from each other; the new count equals one of them" if len(summaries) in e14 else "the quoted counts differ from each other",
+        verdict="same finding" if len(summaries) in e14 else "no")
+    e16 = q("every one of the 46 linked completed claims counts 2 or more top folders; with `.dev/` and `.claude/` excluded, 41 of 46 still do")
+    paths_of = lambda r: sorted({p for pr in r["merged_prs"] for p in pr["changed_paths"]})  # noqa: E731
+    two_all = sum(len({top_folder(p) for p in paths_of(r)}) >= 2 for r in linked)
+    two_ex = sum(len({top_folder(p) for p in paths_of(r)} - {".dev", ".claude"}) >= 2 for r in linked)
+    add("E-16", "linked claims (population)", plain(e16[0]), len(linked), linked, ds)
+    add("E-16", "claims with two or more top folders, all paths", f"{plain(e16[0])} of {plain(e16[0])}", ofn(two_all, len(linked)), linked, ds,
+        "every linked claim in both counts", verdict="same finding" if two_all == len(linked) else "no")
+    add("E-16", "same, `.dev/` and `.claude/` excluded", f"{plain(e16[2])} of {plain(e16[0])}", ofn(two_ex, len(linked)), linked, ds)
+    e17 = q("`.dev/` paths appear in 41 of 46 linked claims and make up 6826 of 7603 merged paths")
+    dev_claims = sum(any(p.startswith(".dev/") for p in paths_of(r)) for r in linked)
+    all_paths = [p for r in linked for p in paths_of(r)]
+    dev_paths = sum(p.startswith(".dev/") for p in all_paths)
+    add("E-17", "linked claims with a `.dev/` path", f"{plain(e17[0])} of {plain(e17[1])}", ofn(dev_claims, len(linked)), linked, ds)
+    add("E-17", "`.dev/` paths of all merged paths (paths counted once per claim)", f"{plain(e17[2])} of {plain(e17[3])}", ofn(dev_paths, len(all_paths)), all_paths, ds,
+        "the quote does not say how paths of shared pull requests are counted")
+    e18 = q("Completed complex claims that map to one entry under the lenient proxy: #315, #361, #390, #450, #606, #838")
+    one_entry = sorted(r["issue_number"] for r in recs if word_of(r) == "complex" and r["subsystems"]["entry_count"] == 1)
+    add("E-18", "completed complex claims that map to one entry (draft registry, not the quoted proxy)", ", ".join(plain(x) for x in e18),
+        ", ".join(str(x) for x in one_entry), complex_recs, ds, "a different registry")
+    e19 = q("17 of 58 linked pull requests return 100 or more files")
+    e19b = q("the largest pull request has 2831 files")
+    prs = {pr["number"]: len(pr["changed_paths"]) for r in recs for pr in r["merged_prs"]}
+    big = sum(v >= 100 for v in prs.values())
+    add("E-19", "linked pull requests with 100 or more acquired paths", f"{plain(e19[0])} of {plain(e19[1])}", ofn(big, len(prs)), prs, ds)
+    add("E-19", "most paths of one pull request", plain(e19b[0]), max(prs.values()), prs, ds)
+    truncated = len({p["number"] for r in recs for p in r["subsystems"]["prs"] if p["files_truncated"]})
+    add("E-19", "linked pull requests flagged as truncated", "-", truncated, prs, ds, "no quoted figure of this kind")
+    summands = [4.4, 5.7, 5.3, 0.6]
+    add("E-23", "binary floating point sum of 4.4, 5.7, 5.3 and 0.6", "16.000000000000004", repr(sum(summands)), summands, ".dev/estimation/tools/findings_figures.py")
+    not_recounted("E-12", "merged pull requests that carry a closing-issue reference", "needs GitHub's own link records; this step runs no GitHub call")
+    not_recounted("E-15", "counts of tracked files under three folders", "repository file counts, not claim-time figures")
+    not_recounted("E-20", "edit history of one issue", "read through GitHub; this step runs no GitHub call")
+    not_recounted("E-21", "readers of the hours line in code", "a code search, not a dataset figure")
+    not_recounted("E-22", "size labels of the repository", "the repository label list is not in the raw pages, which hold closed issues only")
+    not_recounted("E-24", "subagent documentation", "a web page of another product; this step has no network")
+    not_recounted("E-25", "a review comment on one open issue", "open issues are not in the raw pages")
+    not_recounted("E-26", "files that restate the launch rule", "a text search of files, not a dataset figure")
+    text["quoted_table"] = "\n".join([
+        "Source: the Source column of the table; n is the number of records the new figure counts or takes a share of.", "",
+        *table_lines(["Quoted figure", "What", "Quoted value", "New value", "Matches", "n of the new figure", thin_header("n of the new figure"), "Source", "Note"], rows)])
+    matches = Counter(r[4] for r in rows)
+    text["quoted_summary"] = stated(f"{len(rows)} lines were listed: {matches['yes']} match, {matches['same finding']} give the same finding on a larger population, "
+                               f"{matches['no']} differ, {matches['not comparable']} have no like-for-like quoted counterpart and {matches['not recounted']} could not be recounted",
+                               rows, f"{REQUIREMENTS} (the quoted figures) and the comparison table below") + (
+        " The new value of each line comes from the file named in the Source column; the quoted values are read from the third section of "
+        f"`{REQUIREMENTS}` (each phrase is searched in that file before it is used).")
+    text["quoted_population"] = (stated(f"The recount covers {len(recs)} completed claims; the quoted figures count the claims known on the day they were written", recs, ds)
+                                 + f" The raw pages were captured on {manifest['raw_data_captured']}.")
+    closed_late = sum(i["closed_at"][:10] > "2026-11-28" for i in closed)
+    text["quoted_late"] = stated(f"{closed_late} of the {len(closed)} closed issues were closed after the day of the quoted counts (2026-11-28)", closed, src_issues)
+
+    # how projected time varies with complexity
+    class_row_list = class_rows(table, floors)
+    check_class_rows(class_row_list, report_text)  # the figures and ratios must equal the stored report, row by row
+    class_source = (f"Source: `{tr}`, section \"{CLASS_SECTION}\" (the figures and ratios), and `{tj}` (the n behind each thin status), "
+                    "class table under the heading above.")
+    sample_lines = trim(section_of(report_text, "Sample sizes and thin classes"))
+    measures = (("active hours (complete coverage)", lambda c: c["by_threshold"][0]["active_hours"]["n"]),
+                ("elapsed hours at merge", lambda c: c["elapsed_merge_hours"]["n"]),
+                ("elapsed hours at close", lambda c: c["elapsed_close_hours"]["n"]))
+    few_rows = [[tb.family_label(fam), tb.label(c), name, m(c), status(m(c), floors)]
+                for fam in table["families"] for name, m in measures for c in fam["classes"] if m(c) <= tb.N_ONLY]
+    categories = ["n only", *("thin at " + ", ".join(str(f) for f in floors[i:]) for i in range(len(floors))), "not thin"]
+    ratio_rows = []
+    for fam in table["families"]:
+        by_figure = {}
+        for r in fam["ratios"]:
+            by_figure.setdefault((r["figure"], r["idle_seconds"]), []).append(r)
+        for (figure, idle), members in by_figure.items():
+            tally = Counter(tb.flag(min(r["n"], r["n_lower"]), floors) for r in members)
+            ratio_rows.append([tb.family_label(fam), tb.figure_label(figure, idle), *n_of(members)[:1], *(tally[c] for c in categories), n_of(members)[1]])
+    text["ratio_summary"] = "\n".join([
+        f"Source: `{tj}` (field `ratios` of each class key), summarised by thin status.", "",
+        *table_lines(["Class key", "Figure", "n step ratios", *(f"Count {c}" for c in categories), thin_header("n step ratios")], ratio_rows)])
+    text["n_only"] = str(tb.N_ONLY)
+    text["complexity_table"] = class_tables_text(class_row_list, thin_header, class_source)
+    text["complexity_few"] = "\n".join([
+        f"Source: `{tj}`, the n of each class and measure.", "",
+        *table_lines(["Class key", "Class", "Measure", "n", thin_header("n")], few_rows)]) if few_rows else "No class has so few records."
+    text["complexity_source"] = (f"Source: `{tr}`, section \"{CLASS_SECTION}\", and `{tj}`, which is computed from `{ds}`. "
+                                 "The class tables below are built from `table.json`, and the generator fails if the n, p50, p75, lower class, n of lower class or ratio "
+                                 "of any row differs from the same row of `table-report.md`, so the figures and ratios equal the report. "
+                                 f"Each row has three thin statuses at the floors {ftext}, each computed from the n beside it: the status of n (the class) covers the p50 and the p75, "
+                                 "the status of n of lower class covers that n, and the status of n of ratio, the smaller of the two n, covers the ratio. "
+                                 "A ratio is thin at a floor when the smaller of its two n is below it.")
+
+    # overhead
+    pool = pooled_overhead(complete, thresholds)
+    pool_rows = []
+    for p in pool:
+        s = p["sums"]
+        row = [p["idle_seconds"], *n_of(complete)[:1], hours_text(s["active"])]
+        row += [f"{hours_text(s[c])} ({pct(s[c], s['active'])} percent)" for c in COMPONENTS]
+        row += [f"{hours_text(s['overhead'])} ({pct(s['overhead'], s['active'])} percent)", f"{hours_text(s['other_idle'])} ({pct(s['other_idle'], s['active'])} percent)", n_of(complete)[1]]
+        pool_rows.append(row)
+    dominant = []
+    for p in pool:
+        s = p["sums"]
+        name = max(COMPONENTS, key=lambda c: s[c])
+        dominant.append(f"idle {p['idle_seconds']} s: {name.replace('_', ' ')} ({pct(s[name], s['active'])} percent of active hours)")
+    text["overhead_dominant"] = stated("; ".join(dominant), complete, ds)
+    text["overhead_population"] = stated(f"the public records whose coverage is complete, which are the sample of every overhead figure: {len(complete)}", complete, ds)
+    spread_rows = []
+    for p in pool:
+        st = p["shares"]
+        sharing = [r for r in complete if active_time.to_seconds(tb.entry(r["active_hours_by_threshold"], p["idle_seconds"])["union_hours"])]
+        if len(sharing) != p["n_shares"]:
+            raise ValueError("the list of records with active hours above zero and its count disagree")
+        spread_rows.append([p["idle_seconds"], *n_of(sharing)[:1], *tb.cells(st), p["above_active"], p["interruption_largest"], n_of(sharing)[1]])
+    overhead_class_rows = []
+    for fam in table["families"]:
+        for c in fam["classes"]:
+            for e in c["by_threshold"]:
+                if e["active_hours"]["n"] == 0:
+                    continue
+                n_class = e["active_hours"]["n"]
+
+                def cell(comp, e=e, n_class=n_class):
+                    hrs, shr = e[f"{comp}_hours"], e[f"{comp}_share"]
+                    return "n only" if n_class <= tb.N_ONLY or shr["n"] <= tb.N_ONLY else f"{tb.fmt(hrs['p50'])} ({tb.fmt(shr['p50'])})"
+
+                overhead_class_rows.append([tb.family_label(fam), tb.label(c), e["idle_seconds"], n_class, *(cell(comp) for comp in COMPONENTS), status(n_class, floors)])
+    checked, null_span = span_split(recs)
+    ident = identity_check(recs, thresholds)
+    if (len(checked), len(null_span)) != (ident["checked"], ident["null_span"]):
+        raise ValueError("the identity check lists and counts disagree")
+    allow = table["allowance_illustration"]
+    if allow["n"] != len(complete):
+        raise ValueError("the allowance illustration and the complete-coverage records disagree")
+    allow_value = (f"{allow['text']} (at idle {allow['idle_seconds']} s)" if "text" in allow else
+                   f"At idle {allow['idle_seconds']} s, over the records with complete coverage, the medians of the share of active hours are, rounded by the rule stored in policy.json: "
+                   + ", ".join(f"{k.replace('_', ' ')} {v} percent" for k, v in allow["percent"].items()) + ". This is computed, not chosen")
+    text["overhead_pooled"] = "\n".join([
+        f"Source: `{tj}` and `{ds}`, pooled over the public records with complete coverage.", "",
+        *table_lines(["Idle seconds", "n records", "Active hours (sum)", "Human wait (share of active)", "Interruption (share of active)", "Downtime (share of active)",
+                      "Overhead (share of active)", "Other idle time, not overhead (share of active)", thin_header("n records")], pool_rows)])
+    text["overhead_spread"] = "\n".join([
+        f"Source: `{ds}`, one share per public record with complete coverage and active hours above zero.", "",
+        *table_lines(["Idle seconds", "n with active hours above zero", "p25", "p50", "p75", "min", "max", "Records with overhead above active hours",
+                      "Records where interruption is the largest component", thin_header("n with active hours above zero")], spread_rows)])
+    text["overhead_class"] = "\n".join([
+        f"Source: `{tj}`, over the records with complete coverage.", "",
+        *table_lines(["Class key", "Class", "Idle seconds", "n records", "Human wait: p50 hours (p50 share of active hours)",
+                      "Interruption: p50 hours (p50 share)", "Downtime: p50 hours (p50 share)", thin_header("n records")], overhead_class_rows)])
+    text["overhead_allowance"] = stated(allow_value, complete, tj)
+    identity_lines = [
+        f"Computed from `{ds}`: for each public record whose `event_span_hours` is not null, the span is compared with active hours plus the four bucket fields (human wait, interruption, downtime, other idle) at each idle threshold, in whole seconds (`to_seconds`).", "",
+        "- " + stated(f"Records checked, which have a stored `event_span_hours`: {len(checked)}", checked, ds),
+        "- " + stated(f"Records with a null `event_span_hours`, not checked: {len(null_span)}", null_span, ds),
+        "- " + stated(f"Records with at least one failure, among the records checked: {ident['failed_records']} of {len(checked)}", checked, ds), "",
+        f"Source: `{ds}`, the records checked above.", "",
+        *table_lines(["Idle seconds", "n records checked", "Records where the sum differs from the span", thin_header("n records checked")],
+                     [[t, v["checked"], v["failed"], status(v["checked"], floors)] for t, v in ident["per_threshold"].items()]),
+    ]
+    if local_recs:
+        l_checked, l_null = span_split(local_recs)
+        l_ident = identity_check(local_recs, thresholds)
+        identity_lines += ["",
+                           "- " + stated(f"Non-public repositories, counts only: records checked: {len(l_checked)}", l_checked, local_src),
+                           "- " + stated(f"Non-public repositories, counts only: records with a null `event_span_hours`, not checked: {len(l_null)}", l_null, local_src),
+                           "- " + stated(f"Non-public repositories, counts only: records with at least one failure, among the records checked: {l_ident['failed_records']} of {len(l_checked)}", l_checked, local_src)]
+    text["identity"] = "\n".join(identity_lines)
+    text["overhead_source"] = (f"Source: `{tj}` and `{tr}` (section \"Overhead on top of working time\"), computed from `{ds}`. "
+                               f"The interruption bound used by the split is {bound} seconds, an illustration of owner value A-4.")
+
+    # sources, thin classes, owner values
+    survey_text = (root / "evidence" / "source-survey.md").read_text(encoding="utf-8")
+    unver = [ln for ln in section_of(survey_text, "UNVERIFIED sources") if ln.startswith("- **")]
+    unver_titles = [re.match(r"- \*\*(.+?)\*\*", ln).group(1) for ln in unver]
+    survey_lines = survey_text.splitlines()
+    cov_start = next(i for i, ln in enumerate(survey_lines) if ln.startswith("| Source |"))
+    cov_table = []
+    for ln in survey_lines[cov_start:]:
+        if not ln.startswith("|"):
+            break
+        cov_table.append(ln)
+    registry_text = (root / "evidence" / "registry-per-claim.md").read_text(encoding="utf-8")
+    label_heading = "Source of the security and data-migration flag (UNVERIFIED)"
+    if label_heading not in registry_text:
+        raise ValueError("registry-per-claim.md lost the UNVERIFIED label heading")
+    text["unverified_sources"] = "\n".join(unverified_bullet(t, non_public, local_src, survey_file, floors) for t in unver_titles)
+    text["unverified_registry"] = f"`evidence/registry-per-claim.md`, section \"{label_heading}\"."
+    text["source_coverage"] = survey_coverage_text(cov_table, recs, non_public, local_src, survey_file, floors)
+    text["thin_classes"] = "\n".join(thin_class_lines(sample_lines, floors, ftext, tr))
+    used_by = {
+        "idle_thresholds_seconds": "active hours, the overhead split, the two-sided table at the line, the identity check",
+        "clock_end": "elapsed hours at merge and at close, and the windows of the wall-clock bound",
+        "range_quantiles": "the p25, p50 and p75 columns of every class table",
+        "sample_floor": "every thin status",
+        "simple_medium_band_hours": "no figure here",
+        "acquisition_retry_bound": "no figure here",
+        "interruption_bound_seconds": "the split of the time over the idle threshold into interruption and human wait",
+        "standard_allowance": "the computed illustration of the allowance",
+        "acceptance_margin": "no figure here (no illustration exists)",
+        "confusion_cap": "no figure here (no illustration exists)",
+        "minimum_evaluable_coverage": "no figure here (no illustration exists)",
+    }
+    owner = []
+    for key, val in policy.items():
+        if isinstance(val, dict) and val.get("owner_value"):
+            ill = val.get("illustration")
+            owner.append([val["id"], key, "none chosen" if ill is None else json.dumps(ill), used_by.get(key, "not classified")])
+    if "O-10" not in requirements:
+        raise ValueError("the cutoff decision O-10 is not named in the requirements")
+    owner.append(["O-10", "the cutoff of the launch rule (not in policy.json)", f"{LINE_HOURS} hours is today's rule, shown as a fact, not proposed", "the two-sided table at the line"])
+    text["owner_values"] = "\n".join(table_lines(["Owner value", POLICY_TABLE_HEADER, "Illustration shown", "Figures that depend on it"], owner))
+    meta = {"snapshot_id": snapshot, "extractor": "findings_figures-2", "dataset": ds, "table": tj, "report": tr,
+            "floors": floors, "thresholds": thresholds, "line_hours": LINE_HOURS, "interruption_bound_seconds": bound, "n_only": tb.N_ONLY,
+            "records_public": len(recs), "records_non_public": len(non_public)}
+    return {"meta": meta, "text": text}
+
+
+def manifest_non_public(manifest):
+    return sum(r["included"] for r in manifest["repositories"] if r["visibility"] != "public")
+
+
+def tb_counts(table):
+    return table["counts"]
+
+
+def hours_text(seconds):
+    return tb.fmt(hours_dec(seconds))
+
+
+# ---- render and check ----
+
+def render(figures, template_text):
+    text = figures["text"]
+    missing = sorted(set(PLACEHOLDER.findall(template_text)) - set(text))
+    if missing:
+        raise ValueError(f"placeholders without a figure: {missing}")
+    body = PLACEHOLDER.sub(lambda m: text[m.group(1)], template_text)
+    body = "\n".join(ln.rstrip() for ln in body.splitlines())
+    return re.sub(r"\n{3,}", "\n\n", body).rstrip("\n") + "\n"
+
+
+def number_tokens(text):
+    return set(NUMBER.findall(text))
+
+
+def strings_of(obj):
+    if isinstance(obj, str):
+        yield obj
+    elif isinstance(obj, dict):
+        for k, v in obj.items():
+            yield from strings_of(k)
+            yield from strings_of(v)
+    elif isinstance(obj, (list, tuple)):
+        for v in obj:
+            yield from strings_of(v)
+    elif isinstance(obj, (int, Decimal)) and not isinstance(obj, bool):
+        yield str(obj)
+
+
+def outside_fences(text):
+    keep, fenced = [], False
+    for ln in text.splitlines():
+        if ln.startswith("```"):
+            fenced = not fenced
+            continue
+        if not fenced:
+            keep.append(ln)
+    return "\n".join(keep)
+
+
+def policy_patterns(meta):
+    """Phrases whose numbers are policy parameters, not figures: the floors, the idle thresholds, the interruption bound,
+    the 16-hour line and the n-only cutoff, each recognised only in its own phrase and only with the values stored in the meta."""
+    def alt(values):
+        return "(?:" + "|".join(sorted({str(v) for v in values}, key=lambda s: (-len(s), s))) + ")"
+
+    def many(a):
+        return rf"{a}(?:(?:, and |, | and ){a})*"
+
+    floors = alt(meta["floors"])
+    idle = alt([*meta.get("thresholds", []), meta.get("interruption_bound_seconds", 7200)])
+    return [re.compile(rf"\bfloors?(?: are)? {many(floors)}\b", re.I), re.compile(rf"\bthin at(?: floor)? {many(floors)}\b", re.I),
+            re.compile(rf"\bidle {idle} s\b", re.I), re.compile(rf"\b{many(idle)} seconds\b"),
+            re.compile(rf"\b{meta.get('line_hours', LINE_HOURS)} hours?\b"), re.compile(rf"\b{meta.get('n_only', tb.N_ONLY)} or less\b")]
+
+
+def figure_tokens(chunk, patterns):
+    """The number tokens of a piece of text that are figures: code spans, dates, times and policy phrases are removed first."""
+    s = TIMESTAMP.sub(" ", re.sub(r"`[^`]*`", " ", chunk))
+    for p in patterns:
+        s = p.sub(" ", s)
+    return LINT_NUMBER.findall(s)
+
+
+def prose_problems(line, number, meta, patterns):
+    """A line outside tables: every figure in it must be followed, in the same line, by its own n, source and thin status."""
+    problems, pos = [], 0
+    for m in ANNOTATION.finditer(line):
+        chunk, pos = line[pos:m.start()], m.end()
+        n, source, floors_seen, seen = int(m.group(1)), m.group(2), m.group(3), m.group(4)
+        if floors_seen != floors_text(meta["floors"]):
+            problems.append(f"line {number}: the floors named in the thin status are not the floors of the policy")
+        if seen != tb.flag(n, meta["floors"]):
+            problems.append(f"line {number}: thin status '{seen}' does not follow from n {n}")
+        if not FILE_LIKE.search(source):
+            problems.append(f"line {number}: the source '{source}' is not a file")
+        for x, y in re.findall(r"(\d+) of (?:the )?(\d+)", re.sub(r"`[^`]*`", " ", chunk)):
+            if int(y) != n:
+                problems.append(f"line {number}: '{x} of {y}' is followed by n {n}, not n {y}")
+    left = figure_tokens(line[pos:], patterns)
+    if left:
+        problems.append(f"line {number}: figure {left[0]} has no n, source and thin status of its own")
+    return problems
+
+
+THIN_OF = re.compile(r"thin status of (.+?)(?: \(floors [^)]*\))?$")
+VALUE_HEADERS = ("p25", "p50", "p75", "min", "max")
+
+
+def pair_thin_columns(low, n_cols, thin_cols):
+    """``{thin column: n column}``. ``Thin status of X`` pairs with the n column whose header is X, else with the only n column
+    whose header starts with X; any other Thin column pairs with the only n column of the table. A column that finds no single
+    partner is left out."""
+    pairs = {}
+    for t in thin_cols:
+        m = THIN_OF.match(low[t])
+        if m:
+            exact = [c for c in n_cols if low[c] == m.group(1)]
+            candidates = exact or [c for c in n_cols if low[c].startswith(m.group(1))]
+        else:
+            candidates = n_cols
+        if len(candidates) == 1:
+            pairs[t] = candidates[0]
+    return pairs
+
+
+def table_problems(lines, first, end, meta, patterns):
+    """Rows of a table that hold a figure: the table needs an n column, a Thin status column and a source (a Source column or
+    a ``Source:`` line directly before it). Each n column needs its own Thin status column (``Thin status of X`` pairs with the
+    n column whose header starts with X; a plain Thin status column pairs with the only n column), and each such row needs a
+    whole n, a valid thin status that follows from the n it is paired with ("-" only beside an n of "-") and a file as source.
+    A p25, p50, p75, min, max or ratio cell that holds a number must not sit beside the status "n only" of its own n (a ratio
+    belongs to the n column headed ``n of ratio`` when there is one, every other value to the first n column). A table headed
+    ``Stored as in policy.json`` lists policy values, not figures, and is not checked."""
+    header = split_cells(lines[first])
+    low = [h.lower() for h in header]
+    n_cols = [k for k, h in enumerate(low) if re.match(r"n(\s|$)", h)]
+    thin_cols = [k for k, h in enumerate(low) if h.startswith("thin")]
+    source_cols = [k for k, h in enumerate(low) if h.startswith("source")]
+    before = next((lines[k] for k in range(first - 1, -1, -1) if lines[k].strip()), "")
+    qualified = bool(n_cols and thin_cols and (source_cols or before.startswith("Source:")))
+    problems = []
+    if POLICY_TABLE_HEADER in header:
+        return problems
+    pairs = pair_thin_columns(low, n_cols, thin_cols) if qualified else {}
+    thin_of = {c: t for t, c in pairs.items()}
+    if qualified:
+        problems += [f"line {first + 1}: the thin status column '{header[t]}' pairs with no single n column" for t in thin_cols if t not in pairs]
+        problems += [f"line {first + 1}: the n column '{header[c]}' has no thin status column of its own" for c in n_cols if c not in thin_of]
+    value_cols = [k for k, h in enumerate(low) if h in VALUE_HEADERS or h.startswith("ratio")]
+    ratio_n = next((c for c in n_cols if low[c].startswith("n of ratio")), None)
+    for k in range(first + 2, end):
+        cells, number = split_cells(lines[k]), k + 1
+        tokens = figure_tokens(" | ".join(cells), patterns)
+        if not tokens:
+            continue
+        if not qualified:
+            problems.append(f"line {number}: figure {tokens[0]} in a table row, but the table has no n column, no Thin status column or no source")
+            continue
+        if len(cells) != len(header):
+            problems.append(f"line {number}: the row has {len(cells)} cells, the header {len(header)}")
+            continue
+        for j, c in enumerate(n_cols):
+            if not (cells[c].isdigit() or (j > 0 and cells[c] == "-")):
+                problems.append(f"line {number}: the n cell '{cells[c]}' is not a whole number")
+        for t in thin_cols:
+            beside_dash = t in pairs and cells[pairs[t]] == "-"
+            if not (re.fullmatch(STATUS_PATTERN, cells[t]) or (beside_dash and cells[t] == "-")):
+                problems.append(f"line {number}: the thin status cell '{cells[t]}' is not a status")
+        for c in source_cols:
+            if not FILE_LIKE.search(cells[c]):
+                problems.append(f"line {number}: the source cell '{cells[c]}' is not a file")
+        for t, c in pairs.items():
+            if cells[c].isdigit() and cells[t] != tb.flag(int(cells[c]), meta["floors"]):
+                problems.append(f"line {number}: thin status '{cells[t]}' does not follow from n {cells[c]}")
+            elif cells[c] == "-" and cells[t] != "-":
+                problems.append(f"line {number}: thin status '{cells[t]}' sits beside an n of '-'")
+        for v in value_cols:
+            own = ratio_n if low[v].startswith("ratio") and ratio_n is not None else n_cols[0]
+            if re.search(r"\d", cells[v]) and own in thin_of and cells[thin_of[own]] == "n only":
+                problems.append(f"line {number}: '{cells[v]}' under '{header[v]}' is printed beside the status 'n only' of its n")
+    return problems
+
+
+def coverage_problems(findings_text, meta):
+    """The coverage lint of T12.AC1 over the whole file, outside code fences.
+
+    Headings are skipped. Every other line, and every table row, that holds a number token other than a date, a time, a
+    policy parameter (floors, idle thresholds, the interruption bound, the 16-hour line, the n-only cutoff in their own
+    phrases) or text in backticks must either carry ``n <k>; source <file>; thin status at the floors ...: <status>`` after
+    the figure in the same line (a figure after the last annotation of a line fails), or be a row of a table with an n column,
+    a Thin status column and a source. The annotation must name the policy floors, a thin status that follows from its n,
+    and a file; an ``x of y`` before it must have y equal to that n. Failing lines are reported by number.
+    """
+    lines, patterns, problems, fenced, i = findings_text.splitlines(), policy_patterns(meta), [], False, 0
+    while i < len(lines):
+        line = lines[i]
+        if line.startswith("```"):
+            fenced = not fenced
+        elif fenced or line.startswith("#"):
+            pass
+        elif line.startswith("|"):
+            end = i
+            while end < len(lines) and lines[end].startswith("|"):
+                end += 1
+            problems += table_problems(lines, i, end, meta, patterns)
+            i = end
+            continue
+        else:
+            problems += prose_problems(line, i + 1, meta, patterns)
+        i += 1
+    return problems
+
+
+def check(findings_text, figures, template_text=None):
+    """Problems found: number tokens of the findings outside fenced blocks that are not in the saved figures, form faults,
+    and the lines that fail the coverage lint (``coverage_problems``)."""
+    problems = []
+    known = set()
+    for s in strings_of(figures):
+        known |= number_tokens(s)
+    for tok in sorted(number_tokens(outside_fences(findings_text)) - known, key=lambda t: (len(t), t)):
+        problems.append(f"number not in the figures output: {tok}")
+    if template_text is not None:
+        stripped = PLACEHOLDER.sub("", template_text)
+        for tok in sorted(number_tokens(outside_fences(stripped))):
+            problems.append(f"number typed in the template: {tok}")
+    if "—" in findings_text:
+        problems.append("an em dash")
+    if any(ln != ln.rstrip() for ln in findings_text.splitlines()):
+        problems.append("trailing spaces")
+    if not findings_text.endswith("\n") or findings_text.endswith("\n\n"):
+        problems.append("the file does not end with exactly one newline")
+    if PLACEHOLDER.search(findings_text):
+        problems.append("an unfilled placeholder")
+    if len(findings_text.encode("utf-8")) >= 1000 * 1024:
+        problems.append("page of 1000 KB or more")
+    problems += coverage_problems(findings_text, figures["meta"])
+    return problems
+
+
+def main(argv):
+    root = Path(__file__).resolve().parents[1]
+    evidence = root / "evidence"
+    if len(argv) < 2 or argv[1] not in ("figures", "render", "check"):
+        sys.exit("usage: findings_figures.py figures|render|check")
+    if argv[1] == "figures":
+        figures = compute(root)
+        (evidence / FIGURES_FILE).write_text(json.dumps(figures, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
+        print(f"figures of snapshot {figures['meta']['snapshot_id']}: {len(figures['text'])} named values written to evidence/{FIGURES_FILE}")
+        return 0
+    figures = json.loads((evidence / FIGURES_FILE).read_text(encoding="utf-8"))
+    template = (Path(__file__).resolve().parent / TEMPLATE).read_text(encoding="utf-8")
+    if argv[1] == "render":
+        (evidence / FINDINGS_FILE).write_text(render(figures, template), encoding="utf-8")
+        print(f"findings written to evidence/{FINDINGS_FILE}")
+        return 0
+    problems = check((evidence / FINDINGS_FILE).read_text(encoding="utf-8"), figures, template)
+    unused = sorted(set(figures["text"]) - set(PLACEHOLDER.findall(template)))
+    print(f"machine check: {len(problems)} problems; {len(unused)} figure values unused by the template" + (f" ({', '.join(unused)})" if unused else ""))
+    for p in problems:
+        print(f"  {p}")
+    return 1 if problems else 0
+
+
+if __name__ == "__main__":
+    sys.exit(main(sys.argv))
diff --git a/.dev/estimation/tools/test_findings_figures.py b/.dev/estimation/tools/test_findings_figures.py
new file mode 100644
index 000000000..4fb3cf2b7
--- /dev/null
+++ b/.dev/estimation/tools/test_findings_figures.py
@@ -0,0 +1,407 @@
+import json
+from collections import Counter
+from decimal import Decimal
+from pathlib import Path
+
+import pytest
+
+from tools import active_time
+from tools import findings_figures as ff
+from tools import table as tb
+
+ESTIMATION = Path(__file__).resolve().parents[1]
+D = Decimal
+
+
+def rec(word="medium", estimate=2, claim="2026-01-01T00:00:00Z", close="2026-01-01T02:00:00Z", end=None, end_kind="close",
+        start=None, itype="Feature"):
+    """A record with only the fields the counting rules read; estimate None is a range."""
+    return {"record_key": "r", "claim_complexity": word, "claim_estimate_hours": None if estimate is None else D(str(estimate)),
+            "claim_created_at": claim, "closed_at": close, "end_at": end or close, "end_kind": end_kind,
+            "start_at": start or claim, "issue_type": itype}
+
+
+# ---- the wall-clock bound ----
+
+def test_wall_seconds_kinds():
+    r = rec(close="2026-01-01T03:00:00Z", end="2026-01-01T02:00:00Z", end_kind="last-linked-pr-merge", start="2025-12-31T23:00:00Z")
+    assert ff.wall_seconds(r, "close") == 3 * 3600
+    assert ff.wall_seconds(r, "merge") == 2 * 3600
+    assert ff.wall_seconds(r, "start") == 3 * 3600  # 23:00 the day before to 02:00
+    assert ff.wall_seconds(rec(), "merge") is None  # the end is the close, not a merge
+    assert ff.wall_seconds(rec(end_kind="ambiguous-link") | {"end_at": None}, "start") is None
+
+
+def test_estimate_above_window_is_decided_in_whole_seconds():
+    window = 7200
+    cases = {"2": False,          # equal to the window: not above
+             "2.0001": False,     # 7200.36 s, floors to 7200 in whole seconds
+             "2.000278": True,    # 7201.0008 s, 7201 s
+             "3": True}
+    for hours, expected in cases.items():
+        counts, apart = ff.exceed_counts([rec(estimate=hours)], "close")
+        assert counts["all"]["n"] == 1 and apart == {"no_estimate": 0, "no_end": 0, "not_positive": 0}
+        assert (counts["all"]["above"] == 1) is expected, (hours, window)
+
+
+def test_exceed_counts_by_word_twice_and_left_out_records():
+    recs = [rec("simple", 3),                                   # 3 h over a 2 h window: above, not twice
+            rec("simple", 2),                                   # equal: not above
+            rec("complex", 5),                                  # 5 h over 2 h: above and twice (5 > 4)
+            rec("complex", 4),                                  # 4 h over 2 h: above, not twice (4 = 4)
+            rec("medium", None),                                # a range: counted apart
+            rec("medium", 1, close="2026-01-01T00:00:00Z"),     # window of zero seconds: counted apart
+            rec("medium", 1, close="2025-12-31T00:00:00Z")]     # close before the claim: counted apart
+    counts, apart = ff.exceed_counts(recs, "close")
+    assert counts["simple"] == {"n": 2, "above": 1, "twice": 0}
+    assert counts["complex"] == {"n": 2, "above": 2, "twice": 1}
+    assert counts["medium"] == {"n": 0, "above": 0, "twice": 0}
+    assert counts["all"] == {"n": 4, "above": 3, "twice": 1}
+    assert apart == {"no_estimate": 1, "no_end": 0, "not_positive": 2}
+
+
+def test_merge_window_leaves_out_records_without_a_merge_end():
+    merged = rec(estimate=3, end="2026-01-01T01:00:00Z", end_kind="last-linked-pr-merge")
+    counts, apart = ff.exceed_counts([merged, rec(estimate=3)], "merge")
+    assert counts["all"] == {"n": 1, "above": 1, "twice": 1} and apart["no_end"] == 1
+
+
+# ---- clusters and the 16-hour table ----
+
+def test_clusters_count_values_per_word_and_ranges_apart():
+    recs = [rec("medium", "8"), rec("medium", "8.0"), rec("simple", "0.5"), rec("complex", 12), rec("medium", None), rec("weird", 12)]
+    values, ranges = ff.clusters(recs)
+    assert ranges == 1
+    assert list(values) == [D("0.5"), D(8), D(12)]
+    assert values[D(8)] == Counter({"all": 2, "medium": 2})
+    assert values[D(12)] == Counter({"all": 2, "complex": 1, "other": 1})
+    assert ff.plain(D("8.0")) == "8" and ff.plain(D("0.50")) == "0.5" and ff.plain(D(12)) == "12"
+
+
+def test_side_of_the_line_is_whole_seconds():
+    assert ff.side(D(16)) == "under"           # exactly at the line counts as at or under
+    assert ff.side(D("16.0001")) == "under"    # 57600.36 s floors to 57600
+    assert ff.side(D("16.000278")) == "over"   # 57601 s
+    assert ff.side(D("15.9")) == "under"
+
+
+def test_two_sided_table_counts_each_cell_and_skips_missing_numbers():
+    rows = [{"e": 8, "m": 3}, {"e": 8, "m": 20}, {"e": 40, "m": 3}, {"e": 40, "m": 17}, {"e": 16, "m": 16}, {"e": None, "m": 5}, {"e": 8, "m": None}]
+    cells = ff.two_sided(rows, lambda r: None if r["e"] is None else D(r["e"]), lambda r: None if r["m"] is None else D(r["m"]))
+    assert cells == Counter({("under", "under"): 2, ("under", "over"): 1, ("over", "under"): 1, ("over", "over"): 1})
+    assert ff.two_sided([], lambda r: r, lambda r: r) == Counter()
+
+
+# ---- the identity check and overhead sums ----
+
+def sec_hours(s):
+    return active_time.hours(s)
+
+
+def complete(span, union, human, interruption, downtime, other, cap=300):
+    def entry(field, value):
+        return [{"idle_seconds": cap, field: sec_hours(value) if value is not None else None}]
+    return {"record_key": "x", "event_span_hours": None if span is None else sec_hours(span),
+            "active_hours_by_threshold": [{"idle_seconds": cap, "union_hours": sec_hours(union), "summed_hours": sec_hours(union)}],
+            "human_wait_hours_by_threshold": entry("hours", human), "interruption_hours_by_threshold": entry("hours", interruption),
+            "downtime_hours_by_threshold": entry("hours", downtime), "other_idle_hours_by_threshold": entry("hours", other)}
+
+
+def test_identity_check_holds_in_whole_seconds_despite_rounded_hours():
+    # 1111 + 1234 + 2345 + 1311 + 321 = 6322 s; each hours value is rounded to six decimals, the comparison is in seconds
+    good = complete(6322, 1111, 1234, 2345, 1311, 321)
+    off_by_one = complete(6322, 1111, 1234, 2345, 1311, 322)
+    null_span = complete(None, 1, 1, 1, 1, 1)
+    out = ff.identity_check([good, off_by_one, null_span], [300])
+    assert out["records"] == 3 and out["checked"] == 2 and out["null_span"] == 1 and out["failed_records"] == 1
+    assert out["per_threshold"][300] == {"checked": 2, "failed": 1}
+    assert ff.identity_check([good], [300])["failed_records"] == 0
+
+
+def test_identity_check_fails_when_one_bucket_is_dropped():
+    r = complete(6000, 1000, 2000, 1500, 1000, 500)
+    assert ff.identity_check([r], [300])["failed_records"] == 0
+    r["other_idle_hours_by_threshold"] = [{"idle_seconds": 300, "hours": sec_hours(0)}]
+    assert ff.identity_check([r], [300])["failed_records"] == 1
+
+
+def test_pooled_overhead_sums_in_seconds_and_counts_shares_above_one():
+    a = complete(10000, 1000, 2000, 4000, 3000, 0)   # overhead 9000 over active 1000: share 9, interruption largest
+    b = complete(6000, 4000, 1000, 500, 500, 0)      # overhead 2000 over active 4000: share 0.5, human wait largest
+    out = ff.pooled_overhead([a, b], [300])[0]
+    assert out["sums"]["active"] == 5000 and out["sums"]["overhead"] == 11000
+    assert out["sums"]["human_wait"] == 3000 and out["sums"]["interruption"] == 4500 and out["sums"]["downtime"] == 3500
+    assert out["above_active"] == 1 and out["interruption_largest"] == 1 and out["n_shares"] == 2
+    assert out["shares"]["min"] == D("0.5") and out["shares"]["max"] == D(9)
+    assert ff.pct(11000, 5000) == "220.0" and ff.pct(1, 3) == "33.3" and ff.pct(1, 0) == "-"
+
+
+# ---- reading the local sample ----
+
+SCOUT = """# Scout report
+
+- Mode: claim
+- Repo: IronbellyOrg/IronClaude
+
+## Claim
+
+- Issue: #339
+
+### First guesses
+
+- Complexity: Complex: reasons
+- Type: feature
+"""
+
+
+def test_parse_scout_and_summary_and_pairing():
+    sc = ff.parse_scout(SCOUT)
+    assert sc == {"mode": "claim", "issue": 339, "guess": "complex", "marker": False}
+    assert ff.parse_scout(SCOUT.replace("- Mode: claim", "- Mode: create"))["mode"] == "create"
+    assert ff.parse_scout("- Mode: claim\n- Issue: #5\n### First guesses\n\n- Type: bug\n")["guess"] is None
+    assert ff.parse_scout(SCOUT + "\nfile ob-442/T1.txt\n")["marker"] is True
+    sm = ff.parse_summary("- Issue: https://github.com/IronbellyOrg/IronClaude/issues/339\n- Complexity: simple (rubric)\n")
+    assert sm == {"issue": 339, "word": "simple", "marker": False}
+    pairs = ff.pair_up([sc, dict(sc, issue=7, mode="create"), dict(sc, issue=8)], [sm, dict(sm, issue=7), dict(sm, issue=9)])
+    assert pairs == [{"issue": 339, "guess": "complex", "word": "simple", "throwaway": False}]
+
+
+def test_parse_scout_ignores_a_complexity_line_before_the_first_guesses():
+    text = "- Mode: claim\n- Issue: #1\n- Complexity: simple\n### First guesses\n\n- Complexity: medium: x\n"
+    assert ff.parse_scout(text)["guess"] == "medium"
+
+
+# ---- quoted figures, number check and rendering ----
+
+def test_quoted_numbers_are_read_from_the_phrase_and_the_phrase_must_exist():
+    text = "table: complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24); #346 and #394"
+    assert ff.quoted_numbers(text, "complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24)") == [D("16.2"), D("8.7"), D("43.8"), D("373.1"), D(24)]
+    assert ff.quoted_numbers(text, "#346 and #394") == [D(346), D(394)]
+    with pytest.raises(ValueError):
+        ff.quoted_numbers(text, "medium 8.0 h")
+
+
+def test_number_tokens_skip_names_dates_ranges_and_codes():
+    tokens = ff.number_tokens("n 24, 3.5 hours, 1800 s, 5, 10 and 15. Date 2026-11-28, snapshot 4ee616f7a807, owner value O-3, E-10, p25, 16-hour, 3x")
+    assert tokens == {"24", "3.5", "1800", "5", "10", "15"}
+
+
+META = {"floors": [5, 10, 15], "thresholds": [300, 900, 1800], "line_hours": 16, "interruption_bound_seconds": 7200, "n_only": 2}
+ANN = "n 24; source dataset/x/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin."
+
+
+def test_check_reports_a_typed_number_and_form_faults():
+    figures = {"meta": META, "text": {"a": f"Count 24 and share 0.213. {ANN}"}}
+    assert ff.check(f"Count 24 and share 0.213. {ANN}\n", figures) == []
+    assert ff.check(f"Count 25. {ANN}\n", figures) == ["number not in the figures output: 25"]
+    assert ff.check(f"```text\nn 99\n```\nCount 24. {ANN}\n", figures) == []
+    problems = ff.check("a — b \nline\n\n", figures)
+    assert "an em dash" in problems and "trailing spaces" in problems
+    assert "the file does not end with exactly one newline" in problems
+    assert ff.check("{{open}}\n", figures) == ["an unfilled placeholder"]
+    assert ff.check("fine\n", figures, template_text="prose with 7 typed {{a}}\n") == ["number typed in the template: 7"]
+
+
+# ---- the figure constructor and the coverage lint (T12.AC1) ----
+
+def test_fig_takes_a_population_not_a_number_and_states_n_source_and_thin_status():
+    line = ff.fig("Simple or medium features with an estimate over 16 hours: 0 of 8", ["f"] * 8, "dataset/x/dataset.jsonl", [5, 10, 15])
+    assert line == ("Simple or medium features with an estimate over 16 hours: 0 of 8. n 8; source dataset/x/dataset.jsonl; "
+                    "thin status at the floors 5, 10 and 15: thin at 10, 15.")
+    assert ff.n_cells(["a", "b"], [5, 10, 15]) == [2, "n only"] and ff.n_cells({1: 1, 2: 2, 3: 3}, [5, 10, 15]) == [3, "thin at 5, 10, 15"]
+    for bad in (8, 8.0, D(8), "8"):
+        with pytest.raises(TypeError):
+            ff.fig("x", bad, "a.json", [5, 10, 15])
+    with pytest.raises(ValueError):
+        ff.fig("x", [], "not a file; either", [5, 10, 15])
+
+
+def test_a_line_with_a_count_and_no_thin_status_fails_the_lint():
+    assert ff.coverage_problems(f"Records with a window: 7. {ANN}\n", META) == []
+    no_thin = "Records with a window: 7. n 7; source dataset/x/dataset.jsonl.\n"
+    assert ff.coverage_problems(no_thin, META) == ["line 1: figure 7 has no n, source and thin status of its own"]
+    assert ff.coverage_problems("Records with a window: 7.\n", META) == ["line 1: figure 7 has no n, source and thin status of its own"]
+    # a second figure after the last annotation of a line is not covered by it
+    assert ff.coverage_problems(f"First: 7. {ANN} Second: 9.\n", META) == ["line 1: figure 9 has no n, source and thin status of its own"]
+    # an x of y must be followed by the n that is y, and the status must follow from the n
+    assert ff.coverage_problems(f"Share: 7 of 55. {ANN}\n", META) == ["line 1: '7 of 55' is followed by n 24, not n 55"]
+    wrong = ANN.replace("not thin", "thin at 15")
+    assert ff.coverage_problems(f"Count: 7. {wrong}\n", META) == ["line 1: thin status 'thin at 15' does not follow from n 24"]
+    # headings, dates, code spans, fenced blocks and policy phrases need nothing
+    text = ("## Features at the 16-hour line\n\nOn 2026-11-28 `p25 7` at the floors 5, 10 and 15, thin at 10, 15, idle 300 s, "
+            "(300, 900, 1800 seconds), 7200 seconds, 16 hours, n is 2 or less.\n\n```text\nn 99\n```\n")
+    assert ff.coverage_problems(text, META) == []
+    # a policy number outside its own phrase is a figure
+    assert ff.coverage_problems("Idle 13 s and 16 files.\n", META) != []
+
+
+def test_table_rows_with_figures_need_n_thin_status_and_a_source():
+    good = ("Source: `dataset/x/dataset.jsonl`.\n\n| Class | n records | Equal | Thin status (floors 5, 10 and 15) |\n| --- | --- | --- | --- |\n"
+            "| a | 7 | 3 | thin at 10, 15 |\n| b | 30 | 3 | not thin |\n")
+    assert ff.coverage_problems(good, META) == []
+    no_thin = "Source: `a.json`.\n\n| Class | n records | Equal |\n| --- | --- | --- |\n| a | 7 | 3 |\n"
+    assert ff.coverage_problems(no_thin, META)[0].startswith("line 5: figure 7 in a table row")
+    no_source = good.replace("Source: `dataset/x/dataset.jsonl`.\n\n", "")
+    assert len(ff.coverage_problems(no_source, META)) == 2
+    with_column = no_source.replace("| Thin status (floors 5, 10 and 15) |", "| Thin status (floors 5, 10 and 15) | Source |").replace(
+        "| --- | --- | --- | --- |", "| --- | --- | --- | --- | --- |").replace("thin at 10, 15 |", "thin at 10, 15 | a.json |").replace("not thin |", "not thin | b.md |")
+    assert ff.coverage_problems(with_column, META) == []
+    wrong_status = good.replace("| a | 7 | 3 | thin at 10, 15 |", "| a | 7 | 3 | not thin |")
+    assert ff.coverage_problems(wrong_status, META) == ["line 5: thin status 'not thin' does not follow from n 7"]
+    # a row without a figure is left alone, and the policy table is not a figure table
+    assert ff.coverage_problems("| Quoted | n |\n| --- | --- |\n| E-12 | - |\n", META) == []
+    assert ff.coverage_problems("| Owner value | Stored as in policy.json |\n| --- | --- |\n| O-1 | [300, 900] |\n| O-5 | 4 |\n", META) == []
+
+
+THIN_N = "Thin status of n (floors 5, 10 and 15)"
+THIN_LOWER = "Thin status of n of lower class (floors 5, 10 and 15)"
+
+
+def test_a_table_with_two_n_columns_and_one_thin_column_fails():
+    two_n = ("Source: `a.json`.\n\n| Class | n | n of lower class | Thin status (floors 5, 10 and 15) |\n| --- | --- | --- | --- |\n"
+             "| a | 16 | 3 | not thin |\n")
+    problems = ff.coverage_problems(two_n, META)
+    assert any("has no thin status column of its own" in p for p in problems)
+    assert any("pairs with no single n column" in p for p in problems)
+    # one Thin column per n column, each named after its n column, passes; a dash status sits only beside an n of a dash
+    paired = (f"Source: `a.json`.\n\n| Class | n | {THIN_N} | n of lower class | {THIN_LOWER} |\n| --- | --- | --- | --- | --- |\n"
+              "| a | 16 | not thin | 3 | thin at 5, 10, 15 |\n| b | 4 | thin at 5, 10, 15 | - | - |\n")
+    assert ff.coverage_problems(paired, META) == []
+    assert ff.coverage_problems(paired.replace("| 3 | thin at 5, 10, 15 |", "| 3 | n only |"), META) == [
+        "line 5: thin status 'n only' does not follow from n 3"]
+    assert ff.coverage_problems(paired.replace("| - | - |", "| - | thin at 15 |"), META) == ["line 6: thin status 'thin at 15' sits beside an n of '-'"]
+
+
+def test_a_printed_p50_beside_the_status_n_only_fails():
+    base = f"Source: `a.json`.\n\n| Class | n | {THIN_N} | p50 | p75 |\n| --- | --- | --- | --- | --- |\n| a | 16 | not thin | 15.301 | 27.293 |\n"
+    assert ff.coverage_problems(base, META) == []
+    problems = ff.coverage_problems(base.replace("| not thin |", "| n only |"), META)
+    assert "line 5: thin status 'n only' does not follow from n 16" in problems
+    assert sum("printed beside the status 'n only' of its n" in p for p in problems) == 2  # the p50 and the p75
+    # a status that is right for its n still fails when a number is printed under it
+    right_status = ff.coverage_problems(base.replace("| 16 | not thin |", "| 2 | n only |"), META)
+    assert len(right_status) == 2 and all("printed beside the status 'n only' of its n" in p for p in right_status)
+    assert ff.coverage_problems(base.replace("| 16 | not thin | 15.301 | 27.293 |", "| 2 | n only | n only | n only |"), META) == []
+
+
+def test_a_row_with_n_10_and_the_status_thin_at_10_and_15_fails():
+    base = f"Source: `a.json`.\n\n| Class | n | {THIN_N} |\n| --- | --- | --- |\n| a | 10 | thin at 15 |\n"
+    assert ff.coverage_problems(base, META) == []
+    assert ff.coverage_problems(base.replace("thin at 15", "thin at 10, 15"), META) == ["line 5: thin status 'thin at 10, 15' does not follow from n 10"]
+
+
+def toy_table():
+    def klass(word, merge, close, active):
+        stats = lambda xs: tb.stats([D(str(x)) for x in xs])  # noqa: E731
+        return {"issue_type": "Feature", "complexity": word, "elapsed_merge_hours": stats(merge), "elapsed_close_hours": stats(close),
+                "by_threshold": [{"idle_seconds": 300, "active_hours": stats(active)}]}
+
+    classes = [klass("simple", [1, 2], [1, 2], []), klass("medium", [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], [3]),
+               klass("complex", list(range(1, 17)), list(range(1, 17)), [1, 2, 3])]
+    family = {"name": "evidence_only", "class_key": ["issue_type", "recorded_complexity_word"], "words": ["simple", "medium", "complex"],
+              "classes": classes, "ratios": tb.ratios(classes, ("simple", "medium", "complex"))}
+    return {"families": [family], "floors": [5, 10, 15]}
+
+
+def test_class_rows_give_each_n_its_own_status_and_equal_the_report():
+    table = toy_table()
+    rows = ff.class_rows(table, [5, 10, 15])
+    report = "\n".join(tb.complexity_section(table))
+    ff.check_class_rows(rows, report)
+    new = {(r[2][0], r[2][1]): [str(x) for x in r[3]] for r in rows}
+    # complexity, figure, n, status, p50, p75, lower class, n lower, status lower, n of ratio, ratio, status of ratio
+    assert new[("simple", "elapsed hours at merge")][2:] == ["2", "n only", "n only", "n only", "-", "-", "-", "-", "-", "-"]
+    medium = new[("medium", "elapsed hours at merge")]
+    assert medium[2:4] == ["6", "thin at 10, 15"] and medium[4] != "n only" and medium[6:] == ["simple", "2", "n only", "2", "n only", "n only"]
+    big = new[("complex", "elapsed hours at merge")]
+    assert big[2:4] == ["16", "not thin"] and big[6:9] == ["medium", "6", "thin at 10, 15"] and big[9] == "6" and big[10] != "n only" and big[11] == "thin at 10, 15"
+    # a changed cell of the stored report stops generation
+    for old, changed in (("| medium | elapsed hours at merge | 6 |", "| medium | elapsed hours at merge | 7 |"),
+                         ("| complex | elapsed hours at merge | 16 |", "| complex | elapsed hours at merge | 16 | 0.001 |")):
+        with pytest.raises(ValueError):
+            ff.check_class_rows(rows, report.replace(old, changed))
+    with pytest.raises(ValueError):
+        ff.check_class_rows(rows[:-1], report)
+    # the tables built from the rows pass the coverage lint
+    text = ff.class_tables_text(rows, lambda what: f"Thin status of {what} (floors 5, 10 and 15)", "Source: `a.json`.")
+    assert ff.coverage_problems(text, META) == []
+
+
+def test_the_simple_or_medium_over_16_hours_figure_has_n_8_and_is_thin_at_10_and_15():
+    findings = FINDINGS.read_text(encoding="utf-8") if FINDINGS.is_file() else None
+    if findings is None:
+        pytest.skip("findings not generated yet")
+    lines = [ln for ln in findings.splitlines() if ln.startswith("- Simple or medium features with an estimate over 16 hours")]
+    assert len(lines) == 1
+    assert "of 8 simple and medium features" in lines[0] and " n 8; source dataset/" in lines[0]
+    assert lines[0].endswith("thin status at the floors 5, 10 and 15: thin at 10, 15.")
+
+
+def test_render_fills_placeholders_and_refuses_unknown_ones():
+    figures = {"text": {"a": "one", "b": "x\n\n\n\ny   "}}
+    assert ff.render(figures, "{{a}} and {{b}}\n\n\n") == "one and x\n\ny\n"
+    with pytest.raises(ValueError):
+        ff.render(figures, "{{missing}}")
+
+
+def test_strings_of_walks_text_and_numbers_but_not_booleans():
+    got = list(ff.strings_of({"k": ["a", 5, D("1.5"), True, {"z": "q"}]}))
+    assert got == ["k", "a", "5", "1.5", "z", "q"]
+
+
+def test_section_of_and_trim():
+    text = "## A\n\nx\n\n## B\n\ny\n\n"
+    assert ff.trim(ff.section_of(text, "A")) == ["x"]
+    assert ff.trim(ff.section_of(text, "B")) == ["y"]
+    assert ff.top_folder("a/b/c.py") == "a" and ff.top_folder("README.md") == "(root)"
+
+
+# ---- the committed files agree with each other ----
+
+FINDINGS = ESTIMATION / "evidence" / ff.FINDINGS_FILE
+FIGURES = ESTIMATION / "evidence" / ff.FIGURES_FILE
+TEMPLATE = Path(ff.__file__).resolve().parent / ff.TEMPLATE
+
+
+@pytest.mark.skipif(not (FINDINGS.is_file() and FIGURES.is_file()), reason="findings not generated yet")
+def test_committed_findings_pass_the_machine_check_and_match_the_template():
+    figures = json.loads(FIGURES.read_text(encoding="utf-8"))
+    findings = FINDINGS.read_text(encoding="utf-8")
+    assert ff.check(findings, figures, TEMPLATE.read_text(encoding="utf-8")) == []
+    assert ff.render(figures, TEMPLATE.read_text(encoding="utf-8")) == findings
+    assert "non-public" in findings and "Overhead on top of working time" in findings
+    assert "How projected time varies with complexity" in findings
+
+
+@pytest.mark.skipif(not (FINDINGS.is_file() and FIGURES.is_file()), reason="findings not generated yet")
+def test_rendered_findings_pass_check_with_zero_problems_and_the_coverage_lint():
+    figures = json.loads(FIGURES.read_text(encoding="utf-8"))
+    findings = FINDINGS.read_text(encoding="utf-8")
+    assert ff.coverage_problems(findings, figures["meta"]) == []
+    assert len(ff.check(findings, figures, TEMPLATE.read_text(encoding="utf-8"))) == 0
+    # the lint is not vacuous on the real file: removing the thin status of one figure makes it fail by line number
+    broken = findings.replace("; thin status at the floors 5, 10 and 15: not thin.", ".", 1)
+    assert ff.coverage_problems(broken, figures["meta"])
+
+
+@pytest.mark.skipif(not FINDINGS.is_file(), reason="findings not generated yet")
+def test_rendered_feature_row_shows_each_n_with_its_own_status():
+    rows = [ln for ln in FINDINGS.read_text(encoding="utf-8").splitlines() if ln.startswith("| complex | elapsed hours at merge | 16 |")]
+    assert len(rows) == 1
+    cells = [c.strip() for c in rows[0].strip("|").split("|")]
+    # n 16 is not thin; the lower class (n 2) and the ratio (smaller of 16 and 2, so n 2) are n only and print no ratio
+    assert cells[2:4] == ["16", "not thin"]
+    assert cells[6:] == ["not-complex", "2", "n only", "2", "n only", "n only"]
+
+
+@pytest.mark.skipif(not (ESTIMATION / "local" / ff.SNAPSHOT / "dataset.jsonl").is_file(), reason="local files are not in this checkout")
+def test_saved_figures_equal_a_fresh_computation():
+    fresh = ff.compute(ESTIMATION)
+    saved = json.loads(FIGURES.read_text(encoding="utf-8"))
+    assert json.loads(json.dumps(fresh, ensure_ascii=False)) == saved
+
+
+def test_table_flag_text_is_the_one_the_findings_use():
+    assert ff.status(2, [5, 10, 15]) == tb.flag(2, [5, 10, 15]) == "n only"
+    assert ff.status(7, [5, 10, 15]) == "thin at 10, 15"
+    assert ff.floors_text([5, 10, 15]) == "5, 10 and 15"
diff --git a/.dev/estimation/tools/findings_template.txt b/.dev/estimation/tools/findings_template.txt
new file mode 100644
index 000000000..7e5838447
--- /dev/null
+++ b/.dev/estimation/tools/findings_template.txt
@@ -0,0 +1,140 @@
+# Findings of the claim-estimate evidence phase
+
+This file reports what the dataset of snapshot `{{snapshot}}` says about how long finished claims took and how the recorded claim estimates relate to that time. It is evidence for Clay, not a decision. Nothing here chooses an owner value: thresholds, floors, the interruption bound and the allowance are shown as illustrations from `policy.json`, side by side.
+
+Every number in this file was written by `.dev/estimation/tools/findings_figures.py` from the snapshot files and the local scout files, and saved in `.dev/estimation/evidence/findings-figures.json`; this text is filled in from that file by the same script, and a machine check fails on any number that the saved figures do not hold.
+
+```text
+uv run python -I .dev/estimation/tools/findings_figures.py figures
+uv run python -I .dev/estimation/tools/findings_figures.py render
+uv run python -I .dev/estimation/tools/findings_figures.py check
+```
+
+## Scope and how to read the figures
+
+- Population: the records of the snapshot, public and non-public. Every class figure in this file uses the public records only. Non-public repositories appear only as counts, listed next with their n.
+{{population}}
+- The raw pages were captured on {{raw_captured}}.
+- The sample of scout and summary files is local to this checkout. It holds only the issues whose claim or creation ran from this checkout, so it is not a sample of all claims.
+- Every figure states n (the number of records behind it), the file or table it was computed from, and its thin status at the illustration floors {{floors}}, in the same sentence or bullet, or in the n, Source and Thin status columns of its table. For a share written as x of y, n is y. For a count of a set of records, and for a figure computed over a set (a median, a sum), n is the size of that set. A figure is "thin at" the floors that its n is below. "not thin" means n reaches all three floors. "n only" means n is {{n_only}} or less, and no quantile is printed for it. The floors are an illustration of owner value O-3 (the sample floor). No single floor is applied.
+- Idle thresholds ({{thresholds}} seconds) are an illustration of owner value O-1 (the idle threshold). Active hours are working time. Elapsed hours are wall-clock time, an upper bound of effort, never effort.
+- p25, p50 and p75 are the quarter point, the median and the three-quarter point of the sorted values, by the nearest-rank rule. UNVERIFIED means that this host could not check the item, with the command tried recorded in the survey. A claim is "completed" when its issue was closed as completed and it carries a claim comment.
+
+Checks that the inputs are the ones the manifest names:
+
+{{integrity}}
+
+## Records with authoritative active hours
+
+Authoritative active hours exist only where session transcripts cover the whole window from the start to the end of the claim. Coverage is complete when the attributed sessions reach from within the smallest idle threshold of the start to within the same threshold of the end. It is partial when sessions cover only some of the window, and unavailable when there are none. Partial and unavailable records keep no active hours; no elapsed time, zero or session lifetime is put in their place. Transcripts exist only for work done on this host and kept on it, so the records with active hours are a recent, host-specific subset and not a random sample of all claims.
+
+{{coverage}}
+
+## Recorded complexity against the scout's first guess
+
+The scout is the first lookup worker of a claim. Its first guess of complexity is written before the accuracy worker writes the recorded word in the summary. Equality between the two is consistent with anchoring on the scout's guess, but it does not prove it: the summary worker reads the scout, and the two may agree because the issue is plainly simple or plainly complex.
+
+{{scout}}
+
+## Recorded estimates against the claim-to-close wall-clock time
+
+An estimate above the wall-clock window cannot be elapsed working time of that window, but only if these assumptions hold. They are assumptions, not findings:
+
+- There was no unrecorded work before the window starts. The first window starts at the claim comment. The third window starts at the earliest known start (claim comment, first commit of a linked pull request or first attributed session event) and so allows for work before the claim.
+- The hours meant elapsed agent working time and not human-equivalent time. If a claim estimate means human-equivalent hours, the comparison is between two different quantities.
+- The end of the window (the close of the issue, or the merge of the last linked pull request) marks the end of the work. Close can lag the work, and an issue can be closed long after its pull request merged.
+- Parallel agents break the bound only for summed agent-hours, never for the union of active time. The wall-clock window is a union, so it is the right bound for the union.
+- The first claim comment holds the estimate. A re-claim or an edit is not followed.
+
+{{wallclock}}
+
+## How recorded estimates cluster
+
+The table shows which hour values were recorded and how often. It shows the clustering only; it does not show why a value was chosen.
+
+{{clusters}}
+
+## Features at the {{line_hours}}-hour line
+
+The {{line_hours}}-hour line is today's launch rule. It is shown as a fact of that rule, not as a proposal. The cutoff is an owner decision (O-10, the cutoff of the launch rule). Only records whose GitHub issue type is Feature are counted as features. The measured side of the two-sided table is the union of active hours at each idle threshold, which exists only for features with complete coverage; where no feature qualifies the table says that it cannot be filled. Elapsed hours are an upper bound of effort and are shown beside it, labelled so, for the features that have both numbers.
+
+{{features}}
+
+## Comparison with the figures the debate advocates quoted
+
+The evidence section (the third section) of the merged requirements quotes figures counted on 2026-11-28 by the debate advocates. Each quoted figure that this snapshot can recount is listed with its new value and whether it matches. A difference is listed and not hidden. {{quoted_summary}}
+
+{{quoted_population}} {{quoted_late}} A larger population explains a larger count. A difference that it cannot explain is a difference of definition or of data, and the Note column names the cause when it is known. The first column is the identifier of the row of the quoted evidence table that the figure comes from (for example E-5 is the row about the scout's guess). The matches column reads: yes (same text), same finding (the counts differ because the population grew, but the statement holds), no (different value), not comparable (the quote and the recount count different things) or not recounted (this step cannot recount it; the reason is given).
+
+{{quoted_table}}
+
+## How projected time varies with complexity
+
+This section gives, for each class, the per-class figures and the step ratios of `table-report.md`. {{complexity_source}}
+
+A step ratio is the p50 of a class divided by the p50 of the next-lower complexity class of the same issue type. It is a ratio of two small samples, and it is thin when the smaller of the two n is below a floor. The summary of how many step ratios sit at each thin status:
+
+{{ratio_summary}}
+
+Classes with too few records to say anything about the figure (n of {{n_only}} or less, printed as n only):
+
+{{complexity_few}}
+
+The full per-class figures follow. Each row holds n of the class with its thin status at the floors {{floors}} (the status covers the p50 and p75 beside it), the lower class with its n and thin status, and n of the ratio, the smaller of the two n, with its thin status (the status covers the ratio). A dash means the class has no lower class.
+
+{{complexity_table}}
+
+## Overhead on top of working time
+
+Overhead is time outside active time. It has three components: waiting for a human reply, interruptions, and downtime between sessions. A fourth bucket, other idle time, is not overhead and is shown only beside it. Overhead is measured separately and never folded into the active-time figures. The standard allowance that a projection would add for it is an owner value (A-5, the standard allowance); this file computes an illustration and does not choose it. {{overhead_source}}
+
+The overhead is measured only on {{overhead_population}} The first table pools them, in whole seconds. A share is the hours of the component divided by the active hours. The result is reported as measured: the shares are above one hundred percent because interruption gaps (gaps longer than the interruption bound) are long next to active time, and it is not smoothed. Largest pooled component: {{overhead_dominant}}
+
+{{overhead_pooled}}
+
+The spread of the overhead share (overhead hours divided by active hours) over single records:
+
+{{overhead_spread}}
+
+Each component per class, as the p50 in hours and, in brackets, the p50 share of active hours (a share of one half means half of the active hours). A class with n of {{n_only}} or less is n only.
+
+{{overhead_class}}
+
+Illustration of the standard allowance (owner value A-5), computed by the rule stored in `policy.json`: {{overhead_allowance}} Both this illustration and the pooled figures above rest on few records.
+
+### Identity check
+
+{{identity}}
+
+### Caveats of the overhead figures
+
+- UNVERIFIED: a line of type user can also be a tool result, so a long wait for a tool is counted as a human wait. The two cannot be told apart without reading message content, which is not allowed.
+- When sessions overlap, a gap in one session that contains an event of another session is counted as a gap between sessions (downtime). So downtime can be overstated and human wait understated for such records.
+- The interruption bound ({{bound_seconds}} seconds) is an illustration of owner value A-4 (the interruption bound). A different bound moves time between interruption and human wait.
+- Only records with complete coverage have overhead figures. They are recent and host-specific, and the overhead share is above one hundred percent in the pooled figures, so the figures say how large the measured overhead was on these records and not what a standard allowance should be.
+
+## UNVERIFIED sources, thin classes and owner values
+
+### UNVERIFIED sources
+
+The source survey (`.dev/estimation/evidence/source-survey.md`) lists these sources as UNVERIFIED, each with the command tried and its output:
+
+{{unverified_sources}}
+
+Also UNVERIFIED: the label names that carry the security and data-migration flag, in {{unverified_registry}} The overhead split rests on the UNVERIFIED assumption about tool results given above. The quoted figures that were not recounted are listed in the comparison table with the reason.
+
+Coverage of the other time sources, copied from the survey (its counts were taken from the snapshot the survey names, which holds the same issues as this one):
+
+{{source_coverage}}
+
+### Classes that are thin at each illustration floor
+
+Source: `table-report.md` of the snapshot, section "Sample sizes and thin classes". Each list names the classes whose n is below the floor, by the n of active hours, of elapsed hours at merge and of elapsed hours at close. Classes named n only have n of {{n_only}} or less.
+
+{{thin_classes}}
+
+### Owner values the figures depend on
+
+None of these is chosen here. Each is read from `policy.json` and shown as an illustration.
+
+{{owner_values}}

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/estimation/evidence/findings.md b/.dev/estimation/evidence/findings.md
deleted file mode 100644
index 5325b9423..000000000
--- a/.dev/estimation/evidence/findings.md
+++ /dev/null
@@ -1,747 +0,0 @@
-# Findings of the claim-estimate evidence phase
-
-This file reports what the dataset of snapshot `4ee616f7a807` says about how long finished claims took and how the recorded claim estimates relate to that time. It is evidence for Clay, not a decision. Nothing here chooses an owner value: thresholds, floors, the interruption bound and the allowance are shown as illustrations from `policy.json`, side by side.
-
-Every number in this file was written by `.dev/estimation/tools/findings_figures.py` from the snapshot files and the local scout files, and saved in `.dev/estimation/evidence/findings-figures.json`; this text is filled in from that file by the same script, and a machine check fails on any number that the saved figures do not hold.
-
-```text
-uv run python -I .dev/estimation/tools/findings_figures.py figures
-uv run python -I .dev/estimation/tools/findings_figures.py render
-uv run python -I .dev/estimation/tools/findings_figures.py check
-```
-
-## Scope and how to read the figures
-
-- Population: the records of the snapshot, public and non-public. Every class figure in this file uses the public records only. Non-public repositories appear only as counts, listed next with their n.
-  - Records of public repositories in this snapshot: 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-  - Records of non-public repositories, held back so that no per-record figure of them is stored here: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
-- The raw pages were captured on 2026-11-30.
-- The sample of scout and summary files is local to this checkout. It holds only the issues whose claim or creation ran from this checkout, so it is not a sample of all claims.
-- Every figure states n (the number of records behind it), the file or table it was computed from, and its thin status at the illustration floors 5, 10 and 15, in the same sentence or bullet, or in the n, Source and Thin status columns of its table. For a share written as x of y, n is y. For a count of a set of records, and for a figure computed over a set (a median, a sum), n is the size of that set. A figure is "thin at" the floors that its n is below. "not thin" means n reaches all three floors. "n only" means n is 2 or less, and no quantile is printed for it. The floors are an illustration of owner value O-3 (the sample floor). No single floor is applied.
-- Idle thresholds (300, 900, 1800 seconds) are an illustration of owner value O-1 (the idle threshold). Active hours are working time. Elapsed hours are wall-clock time, an upper bound of effort, never effort.
-- p25, p50 and p75 are the quarter point, the median and the three-quarter point of the sorted values, by the nearest-rank rule. UNVERIFIED means that this host could not check the item, with the command tried recorded in the survey. A claim is "completed" when its issue was closed as completed and it carries a claim comment.
-
-Checks that the inputs are the ones the manifest names:
-
-- The raw pages the snapshot was built from (`dataset/4af79006e845/raw/`) match the hash in the manifest: yes.
-- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: yes.
-- Rendering `table-report.md` from `table.json` gives the stored file byte for byte: yes.
-- The issue list of the snapshot the source survey counted (`4af79006e845`) equals the issue list of this snapshot: yes.
-
-## Records with authoritative active hours
-
-Authoritative active hours exist only where session transcripts cover the whole window from the start to the end of the claim. Coverage is complete when the attributed sessions reach from within the smallest idle threshold of the start to within the same threshold of the end. It is partial when sessions cover only some of the window, and unavailable when there are none. Partial and unavailable records keep no active hours; no elapsed time, zero or session lifetime is put in their place. Transcripts exist only for work done on this host and kept on it, so the records with active hours are a recent, host-specific subset and not a random sample of all claims.
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, field `active_coverage`, over the public records.
-
-| Transcript coverage | n records | n public records | Percent of public records | Thin status of n records (floors 5, 10 and 15) | Thin status of n public records (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- |
-| complete | 7 | 55 | 12.7 | thin at 10, 15 | not thin |
-| partial | 16 | 55 | 29.1 | not thin | not thin |
-| unavailable | 32 | 55 | 58.2 | not thin | not thin |
-
-- Public records with authoritative active hours, the sample behind every active hours figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
-- Public records with elapsed time only (no authoritative active hours): 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
-- Public records with elapsed hours at the merge end: 48. n 48; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
-- Public records with elapsed hours at the close end: 55. n 55; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: not thin.
-- Non-public repositories, counts only, records with complete coverage: 0 of 7; partial: 1 of 7; unavailable: 6 of 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
-
-## Recorded complexity against the scout's first guess
-
-The scout is the first lookup worker of a claim. Its first guess of complexity is written before the accuracy worker writes the recorded word in the summary. Equality between the two is consistent with anchoring on the scout's guess, but it does not prove it: the summary worker reads the scout, and the two may agree because the issue is plainly simple or plainly complex.
-
-The sample is local to this checkout.
-
-- Scout files present: 45. n 45; source .dev/issues/*/scout.md; thin status at the floors 5, 10 and 15: not thin.
-- Claim scouts: 24 of 45 scout files. n 45; source .dev/issues/*/scout.md; thin status at the floors 5, 10 and 15: not thin.
-- Claim scouts that carry a first guess of complexity: 24 of 24 claim scouts. n 24; source .dev/issues/*/scout.md; thin status at the floors 5, 10 and 15: not thin.
-- Summary files present: 25. n 25; source .dev/issues/*/issue-summary.md; thin status at the floors 5, 10 and 15: not thin.
-- Issues with both a first guess and a summary word: 24 of 24 claim scouts that carry a first guess. n 24; source .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md; thin status at the floors 5, 10 and 15: not thin.
-
-Source: `.dev/issues/*/scout.md` and `.dev/issues/*/issue-summary.md` of this checkout, and `dataset/4ee616f7a807/dataset.jsonl` for the claim comment word.
-
-| Comparison | n | Equal | Percent equal | Thin status of n (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- |
-| Summary complexity equals scout first guess, all pairs | 24 | 23 | 95.8 | not thin |
-| Summary complexity equals scout first guess, throwaway live checks | 14 | 14 | 100.0 | thin at 15 |
-| Summary complexity equals scout first guess, other claims | 10 | 9 | 90.0 | thin at 15 |
-| Claim comment word (dataset) equals scout first guess | 7 | 6 | 85.7 | thin at 10, 15 |
-| Claim comment word (dataset) equals summary word | 7 | 7 | 100.0 | thin at 10, 15 |
-
-- A claim is a throwaway live check when its scout or summary names the test folder of the live checks or the word throwaway: 14 of 24 issues with both files. n 24; source .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md; thin status at the floors 5, 10 and 15: not thin.
-
-## Recorded estimates against the claim-to-close wall-clock time
-
-An estimate above the wall-clock window cannot be elapsed working time of that window, but only if these assumptions hold. They are assumptions, not findings:
-
-- There was no unrecorded work before the window starts. The first window starts at the claim comment. The third window starts at the earliest known start (claim comment, first commit of a linked pull request or first attributed session event) and so allows for work before the claim.
-- The hours meant elapsed agent working time and not human-equivalent time. If a claim estimate means human-equivalent hours, the comparison is between two different quantities.
-- The end of the window (the close of the issue, or the merge of the last linked pull request) marks the end of the work. Close can lag the work, and an issue can be closed long after its pull request merged.
-- Parallel agents break the bound only for summed agent-hours, never for the union of active time. The wall-clock window is a union, so it is the right bound for the union.
-- The first claim comment holds the estimate. A re-claim or an edit is not followed.
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, fields `claim_estimate_hours`, `claim_created_at`, `start_at`, `closed_at`, `end_at`, `end_kind`; counted in whole seconds (an estimate is above the window when its seconds are more).
-
-| Window | Recorded complexity | n with a window | Estimate above the window | Percent | Estimate above twice the window | Thin status of n with a window (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- |
-| claim comment to the close of the issue | simple | 10 | 4 | 40.0 | 3 | thin at 15 |
-| claim comment to the close of the issue | medium | 19 | 10 | 52.6 | 5 | not thin |
-| claim comment to the close of the issue | complex | 26 | 15 | 57.7 | 8 | not thin |
-| claim comment to the close of the issue | all | 55 | 29 | 52.7 | 16 | not thin |
-| claim comment to the merge of the last linked pull request | simple | 5 | 0 | 0.0 | 0 | thin at 10, 15 |
-| claim comment to the merge of the last linked pull request | medium | 19 | 9 | 47.4 | 5 | not thin |
-| claim comment to the merge of the last linked pull request | complex | 24 | 16 | 66.7 | 11 | not thin |
-| claim comment to the merge of the last linked pull request | all | 48 | 25 | 52.1 | 16 | not thin |
-| earliest known start to the clock end | simple | 8 | 2 | 25.0 | 1 | thin at 10, 15 |
-| earliest known start to the clock end | medium | 19 | 9 | 47.4 | 5 | not thin |
-| earliest known start to the clock end | complex | 26 | 17 | 65.4 | 12 | not thin |
-| earliest known start to the clock end | all | 53 | 28 | 52.8 | 18 | not thin |
-
-- claim comment to the close of the issue: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 0 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- claim comment to the merge of the last linked pull request: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 7 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- earliest known start to the clock end: records left out of the counts: no numeric estimate (a range) 0 of 55, no end of that kind 2 of 55, a window of zero or less seconds 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-
-- Cross-check: the dataset flag `estimate-exceeds-wallclock` (claim comment to close) is set on 29 of 55 records. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Cross-check: this count of the same window is 29 of 55 records with a window. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Records whose start is before their claim comment (flag `pre-claim`): 20 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Claim comments that were edited: 1 of 55; claims that were claimed again: 1 of 55. The first claim comment is the one read. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-
-## How recorded estimates cluster
-
-The table shows which hour values were recorded and how often. It shows the clustering only; it does not show why a value was chosen.
-
-- Records that hold a range instead of a number, not in the table: 0 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Distinct estimate values among the numeric estimates: 17. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, field `claim_estimate_hours`.
-
-| Estimate (hours) | n records | Recorded simple | Recorded medium | Recorded complex | Other or none | Thin status of n records (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- |
-| 0.5 | 2 | 2 | 0 | 0 | 0 | n only |
-| 2 | 3 | 3 | 0 | 0 | 0 | thin at 5, 10, 15 |
-| 3 | 6 | 5 | 0 | 1 | 0 | thin at 10, 15 |
-| 6 | 4 | 0 | 4 | 0 | 0 | thin at 5, 10, 15 |
-| 8 | 11 | 0 | 11 | 0 | 0 | thin at 15 |
-| 10 | 1 | 0 | 0 | 1 | 0 | n only |
-| 12 | 7 | 0 | 4 | 3 | 0 | thin at 10, 15 |
-| 14 | 1 | 0 | 0 | 1 | 0 | n only |
-| 18 | 4 | 0 | 0 | 4 | 0 | thin at 5, 10, 15 |
-| 20 | 2 | 0 | 0 | 2 | 0 | n only |
-| 24 | 3 | 0 | 0 | 3 | 0 | thin at 5, 10, 15 |
-| 30 | 3 | 0 | 0 | 3 | 0 | thin at 5, 10, 15 |
-| 32 | 1 | 0 | 0 | 1 | 0 | n only |
-| 38 | 1 | 0 | 0 | 1 | 0 | n only |
-| 40 | 3 | 0 | 0 | 3 | 0 | thin at 5, 10, 15 |
-| 48 | 2 | 0 | 0 | 2 | 0 | n only |
-| 56 | 1 | 0 | 0 | 1 | 0 | n only |
-
-- The most common value is 8 hours, 11 of 55 numeric estimates (20.0 percent). n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Recorded simple: 3 distinct values, 0.5, 2, 3 hours. n 10; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 15.
-- Recorded medium: 3 distinct values, 6, 8, 12 hours. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Recorded complex: 13 distinct values, 3, 10, 12, 14, 18, 20, 24, 30, 32, 38, 40, 48, 56 hours. n 26; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-
-## Features at the 16-hour line
-
-The 16-hour line is today's launch rule. It is shown as a fact of that rule, not as a proposal. The cutoff is an owner decision (O-10, the cutoff of the launch rule). Only records whose GitHub issue type is Feature are counted as features. The measured side of the two-sided table is the union of active hours at each idle threshold, which exists only for features with complete coverage; where no feature qualifies the table says that it cannot be filled. Elapsed hours are an upper bound of effort and are shown beside it, labelled so, for the features that have both numbers.
-
-- Records whose issue type is Feature: 19 of 55 public records. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Public records with no issue type, which cannot be told apart as features and are not in these tables: 25 of 55. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Features with a numeric estimate: 19 of 19 features. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Features with an estimate at or under 16 hours: 11 of 19 (57.9 percent); over 16 hours: 8 of 19. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, features with a numeric estimate, split by the recorded complexity word.
-
-| Recorded complexity word (features) | Estimate at or under 16 hours | Estimate over 16 hours | n | Thin status of n (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- |
-| simple | 2 | 0 | 2 | n only |
-| medium | 6 | 0 | 6 | thin at 10, 15 |
-| complex | 3 | 8 | 11 | thin at 15 |
-
-- The word and the hours disagree when a feature is recorded complex with an estimate at or under 16 hours, or recorded simple or medium with an estimate over 16 hours: 3 of 19 features (15.8 percent). n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Simple or medium features with an estimate over 16 hours: 0 of 8 simple and medium features; the largest estimate of a simple or medium feature is 12 hours. n 8; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
-
-Two-sided tables at the 16-hour line, estimate side against measured side (the union of active hours at each idle threshold).
-
-- Features with authoritative active hours: 3 of 19 features. n 19; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, features with authoritative active hours, idle 300 s.
-
-| Estimate side \ measured active hours | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- |
-| estimate at or under 16 hours | 1 | 0 | 3 | thin at 5, 10, 15 |
-| estimate over 16 hours | 2 | 0 | 3 | thin at 5, 10, 15 |
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, features with authoritative active hours, idle 900 s.
-
-| Estimate side \ measured active hours | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- |
-| estimate at or under 16 hours | 1 | 0 | 3 | thin at 5, 10, 15 |
-| estimate over 16 hours | 2 | 0 | 3 | thin at 5, 10, 15 |
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, features with authoritative active hours, idle 1800 s.
-
-| Estimate side \ measured active hours | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- |
-| estimate at or under 16 hours | 1 | 0 | 3 | thin at 5, 10, 15 |
-| estimate over 16 hours | 1 | 1 | 3 | thin at 5, 10, 15 |
-
-- The features with authoritative active hours, one row each: 3. n 3; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 5, 10, 15.
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, the features with authoritative active hours.
-
-| Recorded word | Estimate (hours) | Elapsed hours, start to clock end | Active hours, idle 300 s | Active hours, idle 900 s | Active hours, idle 1800 s | n (features in this table) | Thin status of n (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- |
-| complex | 40 | 27.947 | 14.372 | 15.566 | 16.419 | 3 | thin at 5, 10, 15 |
-| medium | 8 | 4.567 | 3.479 | 4.054 | 4.534 | 3 | thin at 5, 10, 15 |
-| complex | 18 | 21.561 | 4.861 | 6.737 | 7.339 | 3 | thin at 5, 10, 15 |
-
-Estimate side against elapsed hours, for the features that have both numbers (elapsed hours are an upper bound):
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, features that have an estimate and elapsed hours at merge (an upper bound of effort, not effort).
-
-| Estimate side \ elapsed hours at merge | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- |
-| estimate at or under 16 hours | 9 | 2 | 18 | not thin |
-| estimate over 16 hours | 1 | 6 | 18 | not thin |
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, features that have an estimate and elapsed hours at close (an upper bound of effort, not effort).
-
-| Estimate side \ elapsed hours at close | at or under 16 hours | over 16 hours | n (all features in this table) | Thin status of n (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- |
-| estimate at or under 16 hours | 9 | 2 | 19 | not thin |
-| estimate over 16 hours | 2 | 6 | 19 | not thin |
-
-## Comparison with the figures the debate advocates quoted
-
-The evidence section (the third section) of the merged requirements quotes figures counted on 2026-11-28 by the debate advocates. Each quoted figure that this snapshot can recount is listed with its new value and whether it matches. A difference is listed and not hidden. 82 lines were listed: 19 match, 2 give the same finding on a larger population, 42 differ, 10 have no like-for-like quoted counterpart and 9 could not be recounted. n 82; source .dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md (the quoted figures) and the comparison table below; thin status at the floors 5, 10 and 15: not thin. The new value of each line comes from the file named in the Source column; the quoted values are read from the third section of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (each phrase is searched in that file before it is used).
-
-The recount covers 55 completed claims; the quoted figures count the claims known on the day they were written. n 55; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin. The raw pages were captured on 2026-11-30. 7 of the 198 closed issues were closed after the day of the quoted counts (2026-11-28). n 198; source dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json; thin status at the floors 5, 10 and 15: not thin. A larger population explains a larger count. A difference that it cannot explain is a difference of definition or of data, and the Note column names the cause when it is known. The first column is the identifier of the row of the quoted evidence table that the figure comes from (for example E-5 is the row about the scout's guess). The matches column reads: yes (same text), same finding (the counts differ because the population grew, but the statement holds), no (different value), not comparable (the quote and the recount count different things) or not recounted (this step cannot recount it; the reason is given).
-
-Source: the Source column of the table; n is the number of records the new figure counts or takes a share of.
-
-| Quoted figure | What | Quoted value | New value | Matches | n of the new figure | Thin status of n of the new figure (floors 5, 10 and 15) | Source | Note |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| E-1 | closed issues | 191 | 198 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-1 | completed | 109 | 116 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-1 | not planned | 81 | 81 | yes | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-1 | duplicate | 1 | 1 | yes | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-1 | issue type Feature | 45 | 46 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-1 | issue type Bug | 13 | 14 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-1 | issue type Task | 3 | 4 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-1 | issue type Test | 3 | 3 | yes | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-1 | issue type no type | 127 | 131 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-1 | issue type carry a type | 64 | 67 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-2 | closed issues with the Complexity field set (stored value, any time) | 73 | 79 | no | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json | the dataset keeps the create-time value only when the timeline proves it |
-| E-2 | of them completed | 46 | 52 | no | 79 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-2 | completed claims whose create-time field is proven by the timeline | - | 15 | not comparable | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl | no quoted figure of this kind |
-| E-3 | closed issues carrying a claim comment | 87 | 79 | not comparable | 198 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/index/index.json | the quoted count is over issues of every state; open issues are not in the raw pages |
-| E-3 | date of the first claim comment | 2026-11-04 | 2026-11-04 | yes | 81 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/comments/*.json |  |
-| E-4 | completed claims (population) | 51 | 55 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl | claims closed after the quoted count are included |
-| E-4 | first claim comment says complex | 24 | 26 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-4 | first claim comment says medium | 19 | 19 | yes | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-4 | first claim comment says simple | 8 | 10 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-4 | claim comments edited (the quote says one) | 1 | 1 | yes | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-5 | claims where both files parse | 24 | 24 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
-| E-5 | summary equals scout | 23 | 23 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
-| E-5 | issues where they differ | 512 | 512 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
-| E-5 | throwaway live checks | 14 | 14 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
-| E-5 | other claims | 10 | 10 | yes | 24 | not thin | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
-| E-5 | other claims where summary equals scout | 9 | 9 | yes | 10 | thin at 15 | .dev/issues/*/scout.md and .dev/issues/*/issue-summary.md |  |
-| E-6 | completed claims recorded complex | 24 | 26 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-6 | of them with an estimate at or under 16 hours | 5 | 6 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-6 | issue and hours of those claims | 390 10, 512 12, 571 3, 638 14, 826 12 | 390 10, 512 12, 571 3, 638 14, 826 12, 879 12 | no | 6 | thin at 10, 15 | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-7 | completed claims that carry the field (stored value, any time) | 30 | 33 | no | 33 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-7 | field and claim disagree | 8 | 7 | no | 33 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-7 | of those, claim rated higher | 7 | 7 | yes | 7 | thin at 10, 15 | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/issues/*.json |  |
-| E-7 | same, with the field proven at create by the timeline: carry the field | - | 15 | not comparable | 15 | not thin | dataset/4ee616f7a807/dataset.jsonl | stricter definition |
-| E-7 | same, proven: disagree | - | 4 | not comparable | 15 | not thin | dataset/4ee616f7a807/dataset.jsonl | stricter definition |
-| E-7 | same, proven: of those, claim rated higher | - | 4 | not comparable | 4 | thin at 5, 10, 15 | dataset/4ee616f7a807/dataset.jsonl | stricter definition |
-| E-7 | hours from claim to close of the claim for issue 504 | 4.3 | 4.3 | yes | 1 | n only | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-7 | hours from claim to close of the claim for issue 764 | 1.8 | 1.8 | yes | 1 | n only | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-8 | simple: claims; smallest to largest estimate (hours) | 26; 0.1 to 4 | 10; 0.5 to 3 | not comparable | 10 | thin at 15 | dataset/4ee616f7a807/dataset.jsonl | the quote counts every claim, open issues included; this counts completed claims |
-| E-8 | medium: claims; smallest to largest estimate (hours) | 24; 6 to 16 | 19; 6 to 12 | not comparable | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl | the quote counts every claim, open issues included; this counts completed claims |
-| E-8 | complex: claims; smallest to largest estimate (hours) | 35; 3 to 56 | 26; 3 to 56 | not comparable | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl | the quote counts every claim, open issues included; this counts completed claims |
-| E-8 | completed simple or medium claims with an estimate above 12 hours | 0 | 0 | yes | 29 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-9 | medium estimates (n) | 18 | 19 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-9 | distinct medium values | 6, 8, 12 | 6, 8, 12 | yes | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-9 | medium estimates that are exactly 8 | 10 | 11 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-10 | estimate above claim-to-close time, all | 28 of 51 | 29 of 55 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-10 | same, recorded complex | 14 of 24 | 15 of 26 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-10 | same, recorded medium | 10 of 18 | 10 of 19 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-10 | same, recorded simple | 4 of 9 | 4 of 10 | no | 10 | thin at 15 | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-10 | same, claim to last linked merge | 28 of 46 | 25 of 48 | no | 48 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-10 | estimate above twice the claim-to-close time | 15 of 51 | 16 of 55 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-10 | the count without two scratch probes | - | - | not recounted | - | - | - | the probes are named by hand in the quote; no rule here selects them |
-| E-11 | claim-to-close hours, complex | p50 16.2, p25 8.7, p75 43.8, max 373.1, n 24 | p50 16.2, p25 8.7, p75 43.8, max 373.1, n 26 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-11 | claim-to-close hours, medium | p50 8.0, p25 3.9, p75 13.6, n 18 | p50 8.7, p25 3.9, p75 15.9, n 19 | no | 19 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-11 | claim-to-close hours, simple | p50 2.0, p25 0.6, p75 10.5, n 9 | p50 6.5, p25 0.6, p75 10.5, n 10 | no | 10 | thin at 15 | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-11 | the two issues closed together, long after their claims: seconds apart; days after their claims | 2; 10 | 2; 9.9, 10.0 | no | 2 | n only | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-12 | claims linked through a closing reference | 25 | 29 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-12 | claims linked through a branch named for the issue | 40 | 44 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-12 | claims linked through a closing keyword in the body | 24 | 29 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-12 | claims linked by at least one channel | 46 | 50 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-12 | merged pull requests listed in the raw index | 567 | 580 | no | 580 | not thin | dataset/4af79006e845/raw/IronbellyOrg__IronClaude/index/index.json | the quote counts since a date the raw index does not state |
-| E-13 | session transcript files on this host (the quote counts by modification time) | 130 | 311 | no | 311 | not thin | local/4af79006e845/transcript-coverage.json (never committed) | different counting method; not reconciled |
-| E-13 | issues with at least one attributed session (quote: attribution unverified) | - | 40 | not comparable | 40 | not thin | local/4af79006e845/transcript-coverage.json (never committed) |  |
-| E-13 | claims made on or after the quoted oldest transcript date | 29 | 33 | no | 55 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-14 | summary files in this checkout | 25 or 24 | 25 | same finding | 25 | not thin | .dev/issues/*/issue-summary.md | the quoted counts differ from each other; the new count equals one of them |
-| E-16 | linked claims (population) | 46 | 50 | no | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-16 | claims with two or more top folders, all paths | 46 of 46 | 50 of 50 | same finding | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl | every linked claim in both counts |
-| E-16 | same, `.dev/` and `.claude/` excluded | 41 of 46 | 45 of 50 | no | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-17 | linked claims with a `.dev/` path | 41 of 46 | 45 of 50 | no | 50 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-17 | `.dev/` paths of all merged paths (paths counted once per claim) | 6826 of 7603 | 7105 of 7916 | no | 7916 | not thin | dataset/4ee616f7a807/dataset.jsonl | the quote does not say how paths of shared pull requests are counted |
-| E-18 | completed complex claims that map to one entry (draft registry, not the quoted proxy) | 315, 361, 390, 450, 606, 838 | 450 | no | 26 | not thin | dataset/4ee616f7a807/dataset.jsonl | a different registry |
-| E-19 | linked pull requests with 100 or more acquired paths | 17 of 58 | 17 of 63 | no | 63 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-19 | most paths of one pull request | 2831 | 2831 | yes | 63 | not thin | dataset/4ee616f7a807/dataset.jsonl |  |
-| E-19 | linked pull requests flagged as truncated | - | 0 | not comparable | 63 | not thin | dataset/4ee616f7a807/dataset.jsonl | no quoted figure of this kind |
-| E-23 | binary floating point sum of 4.4, 5.7, 5.3 and 0.6 | 16.000000000000004 | 16.000000000000004 | yes | 4 | thin at 5, 10, 15 | .dev/estimation/tools/findings_figures.py |  |
-| E-12 | merged pull requests that carry a closing-issue reference | - | - | not recounted | - | - | - | needs GitHub's own link records; this step runs no GitHub call |
-| E-15 | counts of tracked files under three folders | - | - | not recounted | - | - | - | repository file counts, not claim-time figures |
-| E-20 | edit history of one issue | - | - | not recounted | - | - | - | read through GitHub; this step runs no GitHub call |
-| E-21 | readers of the hours line in code | - | - | not recounted | - | - | - | a code search, not a dataset figure |
-| E-22 | size labels of the repository | - | - | not recounted | - | - | - | the repository label list is not in the raw pages, which hold closed issues only |
-| E-24 | subagent documentation | - | - | not recounted | - | - | - | a web page of another product; this step has no network |
-| E-25 | a review comment on one open issue | - | - | not recounted | - | - | - | open issues are not in the raw pages |
-| E-26 | files that restate the launch rule | - | - | not recounted | - | - | - | a text search of files, not a dataset figure |
-
-## How projected time varies with complexity
-
-This section gives, for each class, the per-class figures and the step ratios of the class table. Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", computed from `dataset/4ee616f7a807/table.json`, which is computed from `dataset/4ee616f7a807/dataset.jsonl`. The report is rendered again here from `table.json` and is byte-identical to the stored file; the only change in the copy is that the header of the Thin column names the floors 5, 10 and 15. n is the number of records behind each figure; a step ratio is thin at a floor when the smaller of its two n is below it.
-
-A step ratio is the p50 of a class divided by the p50 of the next-lower complexity class of the same issue type. It is a ratio of two small samples, and it is thin when the smaller of the two n is below a floor. The summary of how many step ratios sit at each thin status:
-
-Source: `dataset/4ee616f7a807/table.json` (field `ratios` of each class key), summarised by thin status.
-
-| Class key | Figure | n step ratios | Count n only | Count thin at 5, 10, 15 | Count thin at 10, 15 | Count thin at 15 | Count not thin | Thin status of n step ratios (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| issue type plus recorded complexity word | elapsed hours at merge | 7 | 4 | 1 | 2 | 0 | 0 | thin at 10, 15 |
-| issue type plus recorded complexity word | elapsed hours at close | 7 | 3 | 1 | 3 | 0 | 0 | thin at 10, 15 |
-| issue type plus recorded complexity word | active hours, idle 300 s | 7 | 7 | 0 | 0 | 0 | 0 | thin at 10, 15 |
-| issue type plus recorded complexity word | active hours, idle 900 s | 7 | 7 | 0 | 0 | 0 | 0 | thin at 10, 15 |
-| issue type plus recorded complexity word | active hours, idle 1800 s | 7 | 7 | 0 | 0 | 0 | 0 | thin at 10, 15 |
-| issue type plus complex or not complex | elapsed hours at merge | 3 | 1 | 1 | 1 | 0 | 0 | thin at 5, 10, 15 |
-| issue type plus complex or not complex | elapsed hours at close | 3 | 1 | 1 | 1 | 0 | 0 | thin at 5, 10, 15 |
-| issue type plus complex or not complex | active hours, idle 300 s | 3 | 3 | 0 | 0 | 0 | 0 | thin at 5, 10, 15 |
-| issue type plus complex or not complex | active hours, idle 900 s | 3 | 3 | 0 | 0 | 0 | 0 | thin at 5, 10, 15 |
-| issue type plus complex or not complex | active hours, idle 1800 s | 3 | 3 | 0 | 0 | 0 | 0 | thin at 5, 10, 15 |
-
-Classes with too few records to say anything about the figure (n of 2 or less, printed as n only):
-
-Source: `dataset/4ee616f7a807/table.json`, the n of each class and measure.
-
-| Class key | Class | Measure | n | Thin status of n (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- |
-| issue type plus recorded complexity word | Bug / simple | active hours (complete coverage) | 0 | n only |
-| issue type plus recorded complexity word | Bug / medium | active hours (complete coverage) | 1 | n only |
-| issue type plus recorded complexity word | Bug / complex | active hours (complete coverage) | 1 | n only |
-| issue type plus recorded complexity word | Feature / simple | active hours (complete coverage) | 0 | n only |
-| issue type plus recorded complexity word | Feature / medium | active hours (complete coverage) | 1 | n only |
-| issue type plus recorded complexity word | Feature / complex | active hours (complete coverage) | 2 | n only |
-| issue type plus recorded complexity word | Task / simple | active hours (complete coverage) | 0 | n only |
-| issue type plus recorded complexity word | Task / medium | active hours (complete coverage) | 0 | n only |
-| issue type plus recorded complexity word | no type / simple | active hours (complete coverage) | 0 | n only |
-| issue type plus recorded complexity word | no type / medium | active hours (complete coverage) | 1 | n only |
-| issue type plus recorded complexity word | no type / complex | active hours (complete coverage) | 1 | n only |
-| issue type plus recorded complexity word | Bug / simple | elapsed hours at merge | 1 | n only |
-| issue type plus recorded complexity word | Feature / simple | elapsed hours at merge | 2 | n only |
-| issue type plus recorded complexity word | Task / simple | elapsed hours at merge | 2 | n only |
-| issue type plus recorded complexity word | Task / medium | elapsed hours at merge | 1 | n only |
-| issue type plus recorded complexity word | no type / simple | elapsed hours at merge | 0 | n only |
-| issue type plus recorded complexity word | Bug / simple | elapsed hours at close | 1 | n only |
-| issue type plus recorded complexity word | Feature / simple | elapsed hours at close | 2 | n only |
-| issue type plus recorded complexity word | Task / simple | elapsed hours at close | 2 | n only |
-| issue type plus recorded complexity word | Task / medium | elapsed hours at close | 1 | n only |
-| issue type plus complex or not complex | Bug / not-complex | active hours (complete coverage) | 1 | n only |
-| issue type plus complex or not complex | Bug / complex | active hours (complete coverage) | 1 | n only |
-| issue type plus complex or not complex | Feature / not-complex | active hours (complete coverage) | 0 | n only |
-| issue type plus complex or not complex | Feature / no-paths | active hours (complete coverage) | 0 | n only |
-| issue type plus complex or not complex | Task / complex | active hours (complete coverage) | 0 | n only |
-| issue type plus complex or not complex | no type / not-complex | active hours (complete coverage) | 0 | n only |
-| issue type plus complex or not complex | no type / complex | active hours (complete coverage) | 1 | n only |
-| issue type plus complex or not complex | no type / no-paths | active hours (complete coverage) | 1 | n only |
-| issue type plus complex or not complex | Feature / not-complex | elapsed hours at merge | 2 | n only |
-| issue type plus complex or not complex | Feature / no-paths | elapsed hours at merge | 0 | n only |
-| issue type plus complex or not complex | no type / no-paths | elapsed hours at merge | 0 | n only |
-| issue type plus complex or not complex | Feature / not-complex | elapsed hours at close | 2 | n only |
-| issue type plus complex or not complex | Feature / no-paths | elapsed hours at close | 1 | n only |
-
-The full per-class figures follow, copied from the report. Each row holds n, the p50 and p75, the lower class with its n, the ratio, and the thin status at the floors 5, 10 and 15.
-
-### issue type plus recorded complexity word
-
-#### Bug
-
-Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", the class table under the heading above.
-
-| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin status (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| simple | elapsed hours at merge | 1 | n only | n only | - | - | - | n only |
-| simple | elapsed hours at close | 1 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
-| medium | elapsed hours at merge | 4 | 15.928 | 35.773 | simple | 1 | n only | n only |
-| medium | elapsed hours at close | 4 | 15.929 | 36.931 | simple | 1 | n only | n only |
-| medium | active hours, idle 300 s | 1 | n only | n only | simple | 0 | n only | n only |
-| medium | active hours, idle 900 s | 1 | n only | n only | simple | 0 | n only | n only |
-| medium | active hours, idle 1800 s | 1 | n only | n only | simple | 0 | n only | n only |
-| complex | elapsed hours at merge | 3 | 10.651 | 10.651 | medium | 4 | 0.669 | thin at 5, 10, 15 |
-| complex | elapsed hours at close | 3 | 14.755 | 14.755 | medium | 4 | 0.926 | thin at 5, 10, 15 |
-| complex | active hours, idle 300 s | 1 | n only | n only | medium | 1 | n only | n only |
-| complex | active hours, idle 900 s | 1 | n only | n only | medium | 1 | n only | n only |
-| complex | active hours, idle 1800 s | 1 | n only | n only | medium | 1 | n only | n only |
-
-#### Feature
-
-Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", the class table under the heading above.
-
-| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin status (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| simple | elapsed hours at merge | 2 | n only | n only | - | - | - | n only |
-| simple | elapsed hours at close | 2 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
-| medium | elapsed hours at merge | 6 | 5.674 | 8.681 | simple | 2 | n only | n only |
-| medium | elapsed hours at close | 6 | 8.681 | 10.464 | simple | 2 | n only | n only |
-| medium | active hours, idle 300 s | 1 | n only | n only | simple | 0 | n only | n only |
-| medium | active hours, idle 900 s | 1 | n only | n only | simple | 0 | n only | n only |
-| medium | active hours, idle 1800 s | 1 | n only | n only | simple | 0 | n only | n only |
-| complex | elapsed hours at merge | 10 | 19.551 | 24.731 | medium | 6 | 3.445 | thin at 10, 15 |
-| complex | elapsed hours at close | 11 | 16.378 | 24.261 | medium | 6 | 1.887 | thin at 10, 15 |
-| complex | active hours, idle 300 s | 2 | n only | n only | medium | 1 | n only | n only |
-| complex | active hours, idle 900 s | 2 | n only | n only | medium | 1 | n only | n only |
-| complex | active hours, idle 1800 s | 2 | n only | n only | medium | 1 | n only | n only |
-
-#### Task
-
-Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", the class table under the heading above.
-
-| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin status (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| simple | elapsed hours at merge | 2 | n only | n only | - | - | - | n only |
-| simple | elapsed hours at close | 2 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
-| medium | elapsed hours at merge | 1 | n only | n only | simple | 2 | n only | n only |
-| medium | elapsed hours at close | 1 | n only | n only | simple | 2 | n only | n only |
-| medium | active hours, idle 300 s | 0 | n only | n only | simple | 0 | n only | n only |
-| medium | active hours, idle 900 s | 0 | n only | n only | simple | 0 | n only | n only |
-| medium | active hours, idle 1800 s | 0 | n only | n only | simple | 0 | n only | n only |
-
-#### no type
-
-Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", the class table under the heading above.
-
-| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin status (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| simple | elapsed hours at merge | 0 | n only | n only | - | - | - | n only |
-| simple | elapsed hours at close | 5 | 0.880 | 0.880 | - | - | - | thin at 10, 15 |
-| simple | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
-| simple | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
-| medium | elapsed hours at merge | 8 | 8.128 | 11.188 | simple | 0 | n only | n only |
-| medium | elapsed hours at close | 8 | 8.128 | 13.761 | simple | 5 | 9.239 | thin at 10, 15 |
-| medium | active hours, idle 300 s | 1 | n only | n only | simple | 0 | n only | n only |
-| medium | active hours, idle 900 s | 1 | n only | n only | simple | 0 | n only | n only |
-| medium | active hours, idle 1800 s | 1 | n only | n only | simple | 0 | n only | n only |
-| complex | elapsed hours at merge | 11 | 12.732 | 21.577 | medium | 8 | 1.567 | thin at 10, 15 |
-| complex | elapsed hours at close | 12 | 16.370 | 49.972 | medium | 8 | 2.014 | thin at 10, 15 |
-| complex | active hours, idle 300 s | 1 | n only | n only | medium | 1 | n only | n only |
-| complex | active hours, idle 900 s | 1 | n only | n only | medium | 1 | n only | n only |
-| complex | active hours, idle 1800 s | 1 | n only | n only | medium | 1 | n only | n only |
-
-### issue type plus complex or not complex
-
-#### Bug
-
-Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", the class table under the heading above.
-
-| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin status (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| not-complex | elapsed hours at merge | 3 | 36.930 | 36.930 | - | - | - | thin at 5, 10, 15 |
-| not-complex | elapsed hours at close | 3 | 36.931 | 36.931 | - | - | - | thin at 5, 10, 15 |
-| not-complex | active hours, idle 300 s | 1 | n only | n only | - | - | - | n only |
-| not-complex | active hours, idle 900 s | 1 | n only | n only | - | - | - | n only |
-| not-complex | active hours, idle 1800 s | 1 | n only | n only | - | - | - | n only |
-| complex | elapsed hours at merge | 5 | 10.651 | 24.772 | not-complex | 3 | 0.288 | thin at 5, 10, 15 |
-| complex | elapsed hours at close | 5 | 14.755 | 24.772 | not-complex | 3 | 0.400 | thin at 5, 10, 15 |
-| complex | active hours, idle 300 s | 1 | n only | n only | not-complex | 1 | n only | n only |
-| complex | active hours, idle 900 s | 1 | n only | n only | not-complex | 1 | n only | n only |
-| complex | active hours, idle 1800 s | 1 | n only | n only | not-complex | 1 | n only | n only |
-
-#### Feature
-
-Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", the class table under the heading above.
-
-| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin status (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| not-complex | elapsed hours at merge | 2 | n only | n only | - | - | - | n only |
-| not-complex | elapsed hours at close | 2 | n only | n only | - | - | - | n only |
-| not-complex | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
-| not-complex | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
-| not-complex | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
-| complex | elapsed hours at merge | 16 | 15.301 | 27.293 | not-complex | 2 | n only | n only |
-| complex | elapsed hours at close | 16 | 15.487 | 23.191 | not-complex | 2 | n only | n only |
-| complex | active hours, idle 300 s | 3 | 4.861 | 4.861 | not-complex | 0 | n only | n only |
-| complex | active hours, idle 900 s | 3 | 6.737 | 6.737 | not-complex | 0 | n only | n only |
-| complex | active hours, idle 1800 s | 3 | 7.339 | 7.339 | not-complex | 0 | n only | n only |
-| no-paths | elapsed hours at merge | 0 | n only | n only | - | - | - | n only |
-| no-paths | elapsed hours at close | 1 | n only | n only | - | - | - | n only |
-| no-paths | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
-| no-paths | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
-| no-paths | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
-
-#### Task
-
-Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", the class table under the heading above.
-
-| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin status (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| complex | elapsed hours at merge | 3 | 9.745 | 9.745 | - | - | - | thin at 5, 10, 15 |
-| complex | elapsed hours at close | 3 | 9.745 | 9.745 | - | - | - | thin at 5, 10, 15 |
-| complex | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
-| complex | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
-| complex | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
-
-#### no type
-
-Source: `dataset/4ee616f7a807/table-report.md`, section "How time varies with complexity", the class table under the heading above.
-
-| Complexity | Figure | n | p50 | p75 | Lower class | n of lower class | Ratio p50 / lower p50 | Thin status (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| not-complex | elapsed hours at merge | 5 | 17.784 | 18.067 | - | - | - | thin at 10, 15 |
-| not-complex | elapsed hours at close | 7 | 8.128 | 17.784 | - | - | - | thin at 10, 15 |
-| not-complex | active hours, idle 300 s | 0 | n only | n only | - | - | - | n only |
-| not-complex | active hours, idle 900 s | 0 | n only | n only | - | - | - | n only |
-| not-complex | active hours, idle 1800 s | 0 | n only | n only | - | - | - | n only |
-| complex | elapsed hours at merge | 14 | 9.267 | 12.732 | not-complex | 5 | 0.521 | thin at 10, 15 |
-| complex | elapsed hours at close | 14 | 10.720 | 43.810 | not-complex | 7 | 1.319 | thin at 10, 15 |
-| complex | active hours, idle 300 s | 1 | n only | n only | not-complex | 0 | n only | n only |
-| complex | active hours, idle 900 s | 1 | n only | n only | not-complex | 0 | n only | n only |
-| complex | active hours, idle 1800 s | 1 | n only | n only | not-complex | 0 | n only | n only |
-| no-paths | elapsed hours at merge | 0 | n only | n only | - | - | - | n only |
-| no-paths | elapsed hours at close | 4 | 0.495 | 8.697 | - | - | - | thin at 5, 10, 15 |
-| no-paths | active hours, idle 300 s | 1 | n only | n only | - | - | - | n only |
-| no-paths | active hours, idle 900 s | 1 | n only | n only | - | - | - | n only |
-| no-paths | active hours, idle 1800 s | 1 | n only | n only | - | - | - | n only |
-
-## Overhead on top of working time
-
-Overhead is time outside active time. It has three components: waiting for a human reply, interruptions, and downtime between sessions. A fourth bucket, other idle time, is not overhead and is shown only beside it. Overhead is measured separately and never folded into the active-time figures. The standard allowance that a projection would add for it is an owner value (A-5, the standard allowance); this file computes an illustration and does not choose it. Source: `dataset/4ee616f7a807/table.json` and `dataset/4ee616f7a807/table-report.md` (section "Overhead on top of working time"), computed from `dataset/4ee616f7a807/dataset.jsonl`. The interruption bound used by the split is 7200 seconds, an illustration of owner value A-4.
-
-The overhead is measured only on the public records whose coverage is complete, which are the sample of every overhead figure: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15. The first table pools them, in whole seconds. A share is the hours of the component divided by the active hours. The result is reported as measured: the shares are above one hundred percent because interruption gaps (gaps longer than the interruption bound) are long next to active time, and it is not smoothed. Largest pooled component: idle 300 s: interruption (140.2 percent of active hours); idle 900 s: interruption (116.7 percent of active hours); idle 1800 s: interruption (102.2 percent of active hours). n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
-
-Source: `dataset/4ee616f7a807/table.json` and `dataset/4ee616f7a807/dataset.jsonl`, pooled over the public records with complete coverage.
-
-| Idle seconds | n records | Active hours (sum) | Human wait (share of active) | Interruption (share of active) | Downtime (share of active) | Overhead (share of active) | Other idle time, not overhead (share of active) | Thin status of n records (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| 300 | 7 | 33.008 | 6.662 (20.2 percent) | 46.273 (140.2 percent) | 26.076 (79.0 percent) | 79.012 (239.4 percent) | 0.442 (1.3 percent) | thin at 10, 15 |
-| 900 | 7 | 38.637 | 3.142 (8.1 percent) | 45.107 (116.7 percent) | 25.576 (66.2 percent) | 73.825 (191.1 percent) | 0.000 (0.0 percent) | thin at 10, 15 |
-| 1800 | 7 | 42.420 | 1.701 (4.0 percent) | 43.357 (102.2 percent) | 24.984 (58.9 percent) | 70.042 (165.1 percent) | 0.000 (0.0 percent) | thin at 10, 15 |
-
-The spread of the overhead share (overhead hours divided by active hours) over single records:
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, one share per public record with complete coverage and active hours above zero.
-
-| Idle seconds | n with active hours above zero | p25 | p50 | p75 | min | max | Records with overhead above active hours | Records where interruption is the largest component | Thin status of n with active hours above zero (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| 300 | 7 | 0.294 | 1.547 | 3.401 | 0.279 | 36.181 | 4 | 4 | thin at 10, 15 |
-| 900 | 7 | 0.127 | 1.196 | 2.184 | 0.118 | 20.710 | 4 | 4 | thin at 10, 15 |
-| 1800 | 7 | 0.000 | 0.999 | 1.922 | 0.000 | 12.367 | 3 | 4 | thin at 10, 15 |
-
-Each component per class, as the p50 in hours and, in brackets, the p50 share of active hours (a share of one half means half of the active hours). A class with n of 2 or less is n only.
-
-Source: `dataset/4ee616f7a807/table.json`, over the records with complete coverage.
-
-| Class key | Class | Idle seconds | n records | Human wait: p50 hours (p50 share of active hours) | Interruption: p50 hours (p50 share) | Downtime: p50 hours (p50 share) | Thin status of n records (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- |
-| issue type plus recorded complexity word | Bug / medium | 300 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Bug / medium | 900 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Bug / medium | 1800 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Bug / complex | 300 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Bug / complex | 900 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Bug / complex | 1800 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Feature / medium | 300 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Feature / medium | 900 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Feature / medium | 1800 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Feature / complex | 300 | 2 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Feature / complex | 900 | 2 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | Feature / complex | 1800 | 2 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | no type / medium | 300 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | no type / medium | 900 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | no type / medium | 1800 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | no type / complex | 300 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | no type / complex | 900 | 1 | n only | n only | n only | n only |
-| issue type plus recorded complexity word | no type / complex | 1800 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | Bug / not-complex | 300 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | Bug / not-complex | 900 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | Bug / not-complex | 1800 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | Bug / complex | 300 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | Bug / complex | 900 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | Bug / complex | 1800 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | Feature / complex | 300 | 3 | 1.024 (0.274) | 12.204 (0.849) | 0.259 (0.035) | thin at 5, 10, 15 |
-| issue type plus complex or not complex | Feature / complex | 900 | 3 | 0.103 (0.007) | 11.871 (0.763) | 0.092 (0.014) | thin at 5, 10, 15 |
-| issue type plus complex or not complex | Feature / complex | 1800 | 3 | 0.000 (0.000) | 11.371 (0.693) | 0.000 (0.000) | thin at 5, 10, 15 |
-| issue type plus complex or not complex | no type / complex | 300 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | no type / complex | 900 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | no type / complex | 1800 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | no type / no-paths | 300 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | no type / no-paths | 900 | 1 | n only | n only | n only | n only |
-| issue type plus complex or not complex | no type / no-paths | 1800 | 1 | n only | n only | n only | n only |
-
-Illustration of the standard allowance (owner value A-5), computed by the rule stored in `policy.json`: At idle 900 s, over the records with complete coverage, the medians of the share of active hours are, rounded by the rule stored in policy.json: downtime 0 percent, human wait 10 percent, interruption 90 percent, overhead 120 percent. This is computed, not chosen. n 7; source dataset/4ee616f7a807/table.json; thin status at the floors 5, 10 and 15: thin at 10, 15. Both this illustration and the pooled figures above rest on few records.
-
-### Identity check
-
-Computed from `dataset/4ee616f7a807/dataset.jsonl`: for each public record whose `event_span_hours` is not null, the span is compared with active hours plus the four bucket fields (human wait, interruption, downtime, other idle) at each idle threshold, in whole seconds (`to_seconds`).
-
-- Records checked, which have a stored `event_span_hours`: 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
-- Records with a null `event_span_hours`, not checked: 48. n 48; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin.
-- Records with at least one failure, among the records checked: 0 of 7. n 7; source dataset/4ee616f7a807/dataset.jsonl; thin status at the floors 5, 10 and 15: thin at 10, 15.
-
-Source: `dataset/4ee616f7a807/dataset.jsonl`, the records checked above.
-
-| Idle seconds | n records checked | Records where the sum differs from the span | Thin status of n records checked (floors 5, 10 and 15) |
-| --- | --- | --- | --- |
-| 300 | 7 | 0 | thin at 10, 15 |
-| 900 | 7 | 0 | thin at 10, 15 |
-| 1800 | 7 | 0 | thin at 10, 15 |
-
-- Non-public repositories, counts only: records checked: 0. n 0; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: n only.
-- Non-public repositories, counts only: records with a null `event_span_hours`, not checked: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
-- Non-public repositories, counts only: records with at least one failure, among the records checked: 0 of 0. n 0; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: n only.
-
-### Caveats of the overhead figures
-
-- UNVERIFIED: a line of type user can also be a tool result, so a long wait for a tool is counted as a human wait. The two cannot be told apart without reading message content, which is not allowed.
-- When sessions overlap, a gap in one session that contains an event of another session is counted as a gap between sessions (downtime). So downtime can be overstated and human wait understated for such records.
-- The interruption bound (7200 seconds) is an illustration of owner value A-4 (the interruption bound). A different bound moves time between interruption and human wait.
-- Only records with complete coverage have overhead figures. They are recent and host-specific, and the overhead share is above one hundred percent in the pooled figures, so the figures say how large the measured overhead was on these records and not what a standard allowance should be.
-
-## UNVERIFIED sources, thin classes and owner values
-
-### UNVERIFIED sources
-
-The source survey (`.dev/estimation/evidence/source-survey.md`) lists these sources as UNVERIFIED, each with the command tried and its output:
-
-- Orca servers on other hosts.
-- Pull-request monitor logs in `orca-port-evidence` folders: 5 files. n 5; source .dev/estimation/evidence/source-survey.md; thin status at the floors 5, 10 and 15: thin at 10, 15. And under `.local/state`: 1 file. n 1; source .dev/estimation/evidence/source-survey.md; thin status at the floors 5, 10 and 15: n only.
-- Pull-request monitor logs on other machines.
-- Coverage of the non-public snapshot records by plan ledgers and by <non-public repository> monitor logs. Non-public snapshot records counted: 7. n 7; source local/4ee616f7a807/dataset.jsonl (never committed); thin status at the floors 5, 10 and 15: thin at 10, 15.
-
-Also UNVERIFIED: the label names that carry the security and data-migration flag, in `evidence/registry-per-claim.md`, section "Source of the security and data-migration flag (UNVERIFIED)". The overhead split rests on the UNVERIFIED assumption about tool results given above. The quoted figures that were not recounted are listed in the comparison table with the reason.
-
-Coverage of the other time sources, copied from the survey (its counts were taken from the snapshot the survey names, which holds the same issues as this one):
-
-Source: `.dev/estimation/evidence/source-survey.md`, the coverage table of the survey. Each count in its cells is replaced by a pointer and listed with its n in the figures table below it.
-
-| Time source | Reachable | History depth | Snapshot issues covered | Identifies an issue |
-| --- | --- | --- | --- | --- |
-| Orca worker records | yes (local runtime) | dispatches 2026-10-26 15:42:07 to 2026-11-20 02:47:17; runs created 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z | see the figures table (by worktree folder or task text), see the figures table | no (a worktree folder name and free task text) |
-| Issue-watcher audit records | yes (see the figures table) | 2026-11-25T14:40:04Z, when the first watcher store was created, to 2026-11-30T21:29:10Z, the last line read | see the figures table, see the figures table | yes (`issue` field of audit lines, see the figures table) |
-| Pull-request monitor run logs | yes (see the figures table) | folder stamps 20261023 to 20261130 on see the figures table; event timestamps 2026-11-24T18:21:52.834089+00:00 to 2026-11-30T07:52:11.983877+00:00 in the IronClaude files | see the figures table by worktree folder name; see the figures table | no (a pull request number; the folder `issue-<N>` that holds the file names an issue) |
-| Plan ledgers `progress.md` under `.dev/tasks/done/` | yes | `created:` times 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z | see the figures table and see the figures table by a text mention | no |
-
-Source: `.dev/estimation/evidence/source-survey.md`, the counts of the coverage table, one per row.
-
-| Time source | Column of the survey table | Figure | n | Thin status of n (floors 5, 10 and 15) | Source of the figure |
-| --- | --- | --- | --- | --- | --- |
-| Orca worker records | Snapshot issues covered | 3 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
-| Orca worker records | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
-| Issue-watcher audit records | Reachable | 3 state folders | 3 | thin at 5, 10, 15 | .dev/estimation/evidence/source-survey.md |
-| Issue-watcher audit records | Snapshot issues covered | 2 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
-| Issue-watcher audit records | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
-| Issue-watcher audit records | Identifies an issue | 4 issues | 4 | thin at 5, 10, 15 | .dev/estimation/evidence/source-survey.md |
-| Pull-request monitor run logs | Reachable | 46 files | 46 | not thin | .dev/estimation/evidence/source-survey.md |
-| Pull-request monitor run logs | History depth | 29 of the 46 files | 46 | not thin | .dev/estimation/evidence/source-survey.md |
-| Pull-request monitor run logs | Snapshot issues covered | 16 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
-| Pull-request monitor run logs | Snapshot issues covered | 0 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
-| Plan ledgers `progress.md` under `.dev/tasks/done/` | Snapshot issues covered | 41 of 55 IronClaude | 55 | not thin | .dev/estimation/evidence/source-survey.md |
-| Plan ledgers `progress.md` under `.dev/tasks/done/` | Snapshot issues covered | 1 of 7 non-public | 7 | thin at 10, 15 | .dev/estimation/evidence/source-survey.md |
-
-### Classes that are thin at each illustration floor
-
-Source: `table-report.md` of the snapshot, section "Sample sizes and thin classes". Each list names the classes whose n is below the floor, by the n of active hours, of elapsed hours at merge and of elapsed hours at close. Classes named n only have n of 2 or less.
-
-#### issue type plus recorded complexity word
-
-Source: `dataset/4ee616f7a807/table-report.md`, section "Sample sizes and thin classes", the class counts of the class key named above.
-
-| Class | n records | n active hours | n elapsed at merge | n elapsed at close | Thin status of n records (floors 5, 10 and 15) | Thin status of n active hours (floors 5, 10 and 15) | Thin status of n elapsed at merge (floors 5, 10 and 15) | Thin status of n elapsed at close (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| Bug / simple | 1 | 0 | 1 | 1 | n only | n only | n only | n only |
-| Bug / medium | 4 | 1 | 4 | 4 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
-| Bug / complex | 3 | 1 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
-| Feature / simple | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
-| Feature / medium | 6 | 1 | 6 | 6 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
-| Feature / complex | 11 | 2 | 10 | 11 | thin at 15 | n only | thin at 15 | thin at 15 |
-| Task / simple | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
-| Task / medium | 1 | 0 | 1 | 1 | n only | n only | n only | n only |
-| no type / simple | 5 | 0 | 0 | 5 | thin at 10, 15 | n only | n only | thin at 10, 15 |
-| no type / medium | 8 | 1 | 8 | 8 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
-| no type / complex | 12 | 1 | 11 | 12 | thin at 15 | n only | thin at 15 | thin at 15 |
-
-- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
-  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
-  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium; no type / simple
-  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Task / simple; Task / medium
-- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
-  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
-  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium
-  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Task / simple; Task / medium; no type / simple; no type / medium
-- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
-  - by n of active hours (complete coverage): Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
-  - by n of elapsed hours at merge: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
-  - by n of elapsed hours at close: Bug / simple; Bug / medium; Bug / complex; Feature / simple; Feature / medium; Feature / complex; Task / simple; Task / medium; no type / simple; no type / medium; no type / complex
-- Classes named `n only` are listed with their n in the table of classes with too few records, in the section on how projected time varies with complexity.
-
-#### issue type plus complex or not complex
-
-Source: `dataset/4ee616f7a807/table-report.md`, section "Sample sizes and thin classes", the class counts of the class key named above.
-
-| Class | n records | n active hours | n elapsed at merge | n elapsed at close | Thin status of n records (floors 5, 10 and 15) | Thin status of n active hours (floors 5, 10 and 15) | Thin status of n elapsed at merge (floors 5, 10 and 15) | Thin status of n elapsed at close (floors 5, 10 and 15) |
-| --- | --- | --- | --- | --- | --- | --- | --- | --- |
-| Bug / not-complex | 3 | 1 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
-| Bug / complex | 5 | 1 | 5 | 5 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
-| Feature / not-complex | 2 | 0 | 2 | 2 | n only | n only | n only | n only |
-| Feature / complex | 16 | 3 | 16 | 16 | not thin | thin at 5, 10, 15 | not thin | not thin |
-| Feature / no-paths | 1 | 0 | 0 | 1 | n only | n only | n only | n only |
-| Task / complex | 3 | 0 | 3 | 3 | thin at 5, 10, 15 | n only | thin at 5, 10, 15 | thin at 5, 10, 15 |
-| no type / not-complex | 7 | 0 | 5 | 7 | thin at 10, 15 | n only | thin at 10, 15 | thin at 10, 15 |
-| no type / complex | 14 | 1 | 14 | 14 | thin at 15 | n only | thin at 15 | thin at 15 |
-| no type / no-paths | 4 | 1 | 0 | 4 | thin at 5, 10, 15 | n only | n only | thin at 5, 10, 15 |
-
-- Thin at floor 5 (illustration of owner value O-3; thin means n below the floor):
-  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
-  - by n of elapsed hours at merge: Bug / not-complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / no-paths
-  - by n of elapsed hours at close: Bug / not-complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / no-paths
-- Thin at floor 10 (illustration of owner value O-3; thin means n below the floor):
-  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
-  - by n of elapsed hours at merge: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / no-paths
-  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / no-paths
-- Thin at floor 15 (illustration of owner value O-3; thin means n below the floor):
-  - by n of active hours (complete coverage): Bug / not-complex; Bug / complex; Feature / not-complex; Feature / complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
-  - by n of elapsed hours at merge: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
-  - by n of elapsed hours at close: Bug / not-complex; Bug / complex; Feature / not-complex; Feature / no-paths; Task / complex; no type / not-complex; no type / complex; no type / no-paths
-- Classes named `n only` are listed with their n in the table of classes with too few records, in the section on how projected time varies with complexity.
-
-### Owner values the figures depend on
-
-None of these is chosen here. Each is read from `policy.json` and shown as an illustration.
-
-| Owner value | Stored as in policy.json | Illustration shown | Figures that depend on it |
-| --- | --- | --- | --- |
-| O-1 | idle_thresholds_seconds | [300, 900, 1800] | active hours, the overhead split, the two-sided table at the line, the identity check |
-| O-2 | clock_end | "merge of the last linked pull request, with the close time recorded beside it" | elapsed hours at merge and at close, and the windows of the wall-clock bound |
-| O-6 | range_quantiles | ["p25", "p50", "p75"] | the p25, p50 and p75 columns of every class table |
-| O-3 | sample_floor | [5, 10, 15] | every thin status |
-| O-5 | simple_medium_band_hours | 4 | no figure here |
-| O-18 | acquisition_retry_bound | 3 | no figure here |
-| A-4 | interruption_bound_seconds | 7200 | the split of the time over the idle threshold into interruption and human wait |
-| A-5 | standard_allowance | none chosen | the computed illustration of the allowance |
-| O-9 | acceptance_margin | none chosen | no figure here (no illustration exists) |
-| O-9 | confusion_cap | none chosen | no figure here (no illustration exists) |
-| O-9 | minimum_evaluable_coverage | none chosen | no figure here (no illustration exists) |
-| O-10 | the cutoff of the launch rule (not in policy.json) | 16 hours is today's rule, shown as a fact, not proposed | the two-sided table at the line |
diff --git a/.dev/estimation/tools/findings_figures.py b/.dev/estimation/tools/findings_figures.py
deleted file mode 100644
index f3fad2abe..000000000
--- a/.dev/estimation/tools/findings_figures.py
+++ /dev/null
@@ -1,1343 +0,0 @@
-"""Compute every figure of ``evidence/findings.md`` from a finalized snapshot and write the findings from them.
-
-Run from the repository root (three steps; each prints one line):
-
-    uv run python -I .dev/estimation/tools/findings_figures.py figures   # writes evidence/findings-figures.json
-    uv run python -I .dev/estimation/tools/findings_figures.py render    # writes evidence/findings.md from that json
-    uv run python -I .dev/estimation/tools/findings_figures.py check     # machine check of findings.md
-
-``figures`` reads only: the public ``dataset.jsonl``, ``table.json``, ``table-report.md`` and ``manifest.json`` of the
-snapshot; the raw pages the snapshot was built from (their tree hash is checked against the manifest); the local scout and
-summary files of this checkout (``.dev/issues``); ``policy.json``; the two evidence files of the earlier steps; and the
-quoted figures of ``merged-requirements.md`` section 3. It reads the local dataset of non-public repositories for counts
-only and writes no per-record figure of it. Every number in the json is formatted here, so the markdown holds no number
-that was typed by hand: ``findings_template.txt`` holds prose without digits and ``{{name}}`` placeholders that
-``render`` fills from the json, and ``check`` fails on any number token of ``findings.md`` that is not in the json.
-
-Every figure is built with ``fig(value, population, source, floors)``: ``population`` is the list, set or dict of the
-records (or files) that the figure counts or takes a share of, never a number, and n is its length. ``check`` also runs a
-coverage lint (``coverage_problems``) over the whole rendered file: each count, share or hours figure must carry
-``n <k>; source <file>; thin status at the floors ...: <status>`` itself, or sit in a table row whose table has an n column,
-a Thin status column and a source (a Source column or a ``Source:`` line directly before the table).
-"""
-from __future__ import annotations
-
-import json
-import re
-import sys
-from collections import Counter
-from decimal import ROUND_HALF_UP, Decimal
-from pathlib import Path
-
-try:
-    from tools import acquire, active_time, build_dataset, records
-    from tools import table as tb
-except ImportError:  # run as a script
-    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
-    from tools import acquire, active_time, build_dataset, records
-    from tools import table as tb
-
-SNAPSHOT = "4ee616f7a807"
-REPO = "IronbellyOrg/IronClaude"
-RAW_FOLDER = "IronbellyOrg__IronClaude"
-REQUIREMENTS = ".dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md"
-LINE_HOURS = 16  # today's launch rule line; a fact of the rule, not a value chosen here (the cutoff is an owner decision)
-WORDS = ("simple", "medium", "complex")
-BUCKETS = active_time.BUCKETS
-COMPONENTS = ("human_wait", "interruption", "downtime")
-TEMPLATE = "findings_template.txt"
-FIGURES_FILE = "findings-figures.json"
-FINDINGS_FILE = "findings.md"
-NUMBER = re.compile(r"(?<![\w.\-])\d+(?:\.\d+)?(?![\w\-])")  # a standalone number; not part of a name, date, id or range
-QUOTE_NUMBER = re.compile(r"(?<![\w.])\d+(?:\.\d+)?")
-PLACEHOLDER = re.compile(r"\{\{([a-z0-9_]+)\}\}")
-OLD_SNAPSHOT_DATASET_FLAG = "estimate-exceeds-wallclock"
-STATUS_PATTERN = r"(?:n only|not thin|thin at \d+(?:, \d+)*)"
-ANNOTATION = re.compile(r"n (\d+); source ([^;]+); thin status at the floors (\d+(?:, \d+)*(?: and \d+)?): (" + STATUS_PATTERN + r")\.?")
-LINT_NUMBER = re.compile(r"(?<![\w.\-#/])\d+(?:\.\d+)?(?![\w\-/])")  # a figure: not part of a name, date, id, path or issue number
-TIMESTAMP = re.compile(r"\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})?)?|\b20\d{6}\b")
-FILE_LIKE = re.compile(r"\.(?:md|jsonl|json|txt|py)\b")
-
-
-# ---- small helpers ----
-
-def hours_dec(seconds):
-    return (Decimal(seconds) / Decimal(3600)).quantize(Decimal("0.000001"))
-
-
-def seconds_of(hours):
-    return active_time.to_seconds(Decimal(hours))
-
-
-def pct(part, whole):
-    """A percentage with one decimal (halves go up); the word 'percent' is added by the caller."""
-    if not whole:
-        return "-"
-    return str((Decimal(part) * 100 / Decimal(whole)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))
-
-
-def ofn(part, whole):
-    return f"{part} of {whole}"
-
-
-def one(value):
-    """Hours with one decimal, the way the quoted figures are printed."""
-    return format(Decimal(value).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP), "f")
-
-
-def plain(value):
-    """A number without trailing zeros (8, 0.5, 12)."""
-    value = Decimal(value)
-    return format(value.quantize(Decimal(1)) if value == value.to_integral_value() else value.normalize(), "f")
-
-
-def status(n, floors):
-    return tb.flag(n, floors)
-
-
-def floors_text(floors):
-    return ", ".join(str(f) for f in floors[:-1]) + f" and {floors[-1]}"
-
-
-def table_lines(headers, rows):
-    return tb.md(headers, rows)
-
-
-def size_of(population):
-    """n of a figure: the length of the list, set or dict of the records it counts. A bare number is refused."""
-    if isinstance(population, (str, bytes, int, float, Decimal)) or not hasattr(population, "__len__"):
-        raise TypeError(f"a figure takes the records it counts, not a number or a text: {population!r}")
-    return len(population)
-
-
-def annotation(population, source, floors):
-    """``n <n>; source <file>; thin status at the floors <floors>: <status>.`` with n = len(population)."""
-    n = size_of(population)
-    if ";" in source or not FILE_LIKE.search(source):
-        raise ValueError(f"a source must be a file or table path without a semicolon: {source!r}")
-    return f"n {n}; source {source}; thin status at the floors {floors_text(floors)}: {status(n, floors)}."
-
-
-def fig(value, population, source, floors):
-    """The value, then its annotation: n is the length of ``population``, the records the figure counts or takes a share of."""
-    return f"{str(value).rstrip('.')}. {annotation(population, source, floors)}"
-
-
-def n_cells(population, floors):
-    """The n and Thin status cells of a table row whose figure counts ``population``."""
-    n = size_of(population)
-    return [n, status(n, floors)]
-
-
-def counted(k, what):
-    """A stand-in list for a count that a stored file or the survey states without listing the items (n = that count)."""
-    return [what] * int(k)
-
-
-def word_of(rec):
-    return rec["claim_complexity"] if rec["claim_complexity"] in WORDS else "other"
-
-
-def type_label(rec):
-    return rec["issue_type"] or "no type"
-
-
-def load_json(path):
-    return json.loads(Path(path).read_text(encoding="utf-8"), parse_float=Decimal)
-
-
-# ---- counting rules (hand-checked in test_findings_figures.py) ----
-
-def wall_seconds(rec, kind):
-    """The wall-clock window of a record in whole seconds, or None when it has no end of that kind.
-
-    ``close``: claim comment to the close of the issue; ``merge``: claim comment to the merge of the last linked pull
-    request (only when that is the clock end); ``start``: the resolved start (claim, first commit or first transcript
-    event) to the clock end.
-    """
-    if kind == "close":
-        a, b = rec["claim_created_at"], rec["closed_at"]
-    elif kind == "merge":
-        a, b = rec["claim_created_at"], rec["end_at"] if rec["end_kind"] == "last-linked-pr-merge" else None
-    elif kind == "start":
-        a, b = rec["start_at"], rec["end_at"]
-    else:
-        raise ValueError(kind)
-    if not a or not b:
-        return None
-    return int((records.ts(b) - records.ts(a)).total_seconds())
-
-
-def estimate_seconds(rec):
-    hours = rec["claim_estimate_hours"]
-    return None if hours is None else seconds_of(hours)
-
-
-def exceed_counts(recs, kind):
-    """Per recorded word and in total: records with a positive window, estimate above it, estimate above twice it.
-
-    A record with no numeric estimate (a range), no end of that kind, or a window of zero or less seconds is counted
-    apart and is in none of the three counts.
-    """
-    out = {w: {"n": 0, "above": 0, "twice": 0} for w in (*WORDS, "other", "all")}
-    apart = {"no_estimate": 0, "no_end": 0, "not_positive": 0}
-    for r in recs:
-        est = estimate_seconds(r)
-        if est is None:
-            apart["no_estimate"] += 1
-            continue
-        window = wall_seconds(r, kind)
-        if window is None:
-            apart["no_end"] += 1
-            continue
-        if window <= 0:
-            apart["not_positive"] += 1
-            continue
-        for key in (word_of(r), "all"):
-            out[key]["n"] += 1
-            out[key]["above"] += est > window
-            out[key]["twice"] += est > 2 * window
-    return out, apart
-
-
-def clusters(recs):
-    """Distinct numeric estimates with their counts, in total and per recorded word; ranges are counted apart."""
-    values = {}
-    ranges = 0
-    for r in recs:
-        if r["claim_estimate_hours"] is None:
-            ranges += 1
-            continue
-        key = Decimal(r["claim_estimate_hours"]).normalize()
-        cell = values.setdefault(key, Counter())
-        cell["all"] += 1
-        cell[word_of(r)] += 1
-    return dict(sorted(values.items())), ranges
-
-
-def side(hours_value, line=LINE_HOURS):
-    """'under' for at or under the line, else 'over' (compared in whole seconds)."""
-    return "under" if seconds_of(hours_value) <= line * 3600 else "over"
-
-
-def having_both(rows, estimate_of, measured_of):
-    """The rows that have both numbers: the population of a two-sided table."""
-    return [r for r in rows if estimate_of(r) is not None and measured_of(r) is not None]
-
-
-def two_sided(rows, estimate_of, measured_of, line=LINE_HOURS):
-    """2 by 2 counts of estimate side against measured side for the rows that have both numbers."""
-    cells = Counter()
-    for r in having_both(rows, estimate_of, measured_of):
-        cells[(side(estimate_of(r), line), side(measured_of(r), line))] += 1
-    return cells
-
-
-def window_population(recs, kind):
-    """The records that ``exceed_counts`` counts for a window: a numeric estimate and a window of more than zero seconds."""
-    return [r for r in recs if estimate_seconds(r) is not None and (wall_seconds(r, kind) or 0) > 0]
-
-
-def identity_check(recs, thresholds):
-    """event_span_hours against active hours plus the four bucket fields, in whole seconds, at each threshold.
-
-    A record with null event_span_hours is not checked. Returns counts and the thresholds that failed per record.
-    """
-    checked, failed, null_span = 0, [], 0
-    per_threshold = {t: {"checked": 0, "failed": 0} for t in thresholds}
-    for r in recs:
-        if r["event_span_hours"] is None:
-            null_span += 1
-            continue
-        checked += 1  # the checked records are the ones with a span: see ``span_split``
-        span = active_time.to_seconds(r["event_span_hours"])
-        bad = False
-        for t in thresholds:
-            total = active_time.to_seconds(tb.entry(r["active_hours_by_threshold"], t)["union_hours"])
-            total += sum(active_time.to_seconds(tb.entry(r[f"{b}_hours_by_threshold"], t)["hours"]) for b in BUCKETS)
-            per_threshold[t]["checked"] += 1
-            if total != span:
-                per_threshold[t]["failed"] += 1
-                bad = True
-        if bad:
-            failed.append(r["record_key"])
-    return {"records": len(recs), "checked": checked, "null_span": null_span, "failed_records": len(failed),
-            "per_threshold": per_threshold}
-
-
-def span_split(recs):
-    """The records the identity check looks at (a span is stored) and the ones it leaves out (null span)."""
-    return [r for r in recs if r["event_span_hours"] is not None], [r for r in recs if r["event_span_hours"] is None]
-
-
-def pooled_overhead(complete, thresholds):
-    """Sums in whole seconds over complete-coverage records, per threshold, with the per-record share spread."""
-    out = []
-    for t in thresholds:
-        sums = Counter()
-        shares, above, interruption_largest = [], 0, 0
-        for r in complete:
-            active = active_time.to_seconds(tb.entry(r["active_hours_by_threshold"], t)["union_hours"])
-            part = {b: active_time.to_seconds(tb.entry(r[f"{b}_hours_by_threshold"], t)["hours"]) for b in BUCKETS}
-            overhead = sum(part[c] for c in COMPONENTS)
-            sums["active"] += active
-            sums["overhead"] += overhead
-            sums["span"] += active_time.to_seconds(r["event_span_hours"])
-            for b in BUCKETS:
-                sums[b] += part[b]
-            if active:
-                shares.append((Decimal(overhead) / Decimal(active)).quantize(tb.Q))
-            above += overhead > active
-            interruption_largest += part["interruption"] > max(part["human_wait"], part["downtime"])
-        out.append({"idle_seconds": t, "n": len(complete), "sums": dict(sums), "shares": tb.stats(shares),
-                    "n_shares": len(shares), "above_active": above, "interruption_largest": interruption_largest})
-    return out
-
-
-# ---- reading the inputs ----
-
-def parse_scout(text):
-    mode = re.search(r"^- Mode:\s*(\w+)", text, re.M)
-    issue = re.search(r"^- Issue:\s*#(\d+)", text, re.M)
-    start = text.find("### First guesses")
-    guess = re.compile(r"^- Complexity:\s*(simple|medium|complex)\b", re.M | re.I).search(text, start) if start >= 0 else None
-    return {"mode": mode.group(1) if mode else None, "issue": int(issue.group(1)) if issue else None,
-            "guess": guess.group(1).lower() if guess else None, "marker": bool(re.search(r"ob-442|throwaway", text, re.I))}
-
-
-def parse_summary(text):
-    issue = re.search(r"^- Issue:\s*\S*/issues/(\d+)", text, re.M)
-    word = re.search(r"^- Complexity:\s*(simple|medium|complex)\b", text, re.M | re.I)
-    return {"issue": int(issue.group(1)) if issue else None, "word": word.group(1).lower() if word else None,
-            "marker": bool(re.search(r"ob-442|throwaway", text, re.I))}
-
-
-def read_local_sample(issues_dir):
-    scouts = [parse_scout(p.read_text(encoding="utf-8")) for p in sorted(Path(issues_dir).glob("*/scout.md"))]
-    summaries = [parse_summary(p.read_text(encoding="utf-8")) for p in sorted(Path(issues_dir).glob("*/issue-summary.md"))]
-    return scouts, summaries
-
-
-def pair_up(scouts, summaries):
-    """One entry per issue whose claim scout has a first guess and whose summary has a complexity word."""
-    by_summary = {s["issue"]: s for s in summaries if s["issue"] is not None and s["word"]}
-    pairs = []
-    for sc in scouts:
-        if sc["mode"] == "claim" and sc["guess"] and sc["issue"] in by_summary:
-            sm = by_summary[sc["issue"]]
-            pairs.append({"issue": sc["issue"], "guess": sc["guess"], "word": sm["word"],
-                          "throwaway": sc["marker"] or sm["marker"]})
-    return pairs
-
-
-def section_of(text, title):
-    """The lines under ``## <title>`` of a report, up to the next ``## `` heading (heading line left out)."""
-    lines = text.splitlines()
-    start = next(i for i, ln in enumerate(lines) if ln == f"## {title}") + 1
-    end = next((i for i in range(start, len(lines)) if lines[i].startswith("## ")), len(lines))
-    return lines[start:end]
-
-
-def trim(lines):
-    while lines and not lines[0].strip():
-        lines = lines[1:]
-    while lines and not lines[-1].strip():
-        lines = lines[:-1]
-    return lines
-
-
-def quoted_numbers(requirements_text, needle):
-    """The numbers of a phrase quoted from section 3 of the merged requirements; the phrase must be in that text."""
-    if needle not in requirements_text:
-        raise ValueError(f"quoted phrase not found in the merged requirements: {needle!r}")
-    return [Decimal(m.group(0)) for m in QUOTE_NUMBER.finditer(needle)]
-
-
-def top_folder(path):
-    return path.split("/", 1)[0] if "/" in path else "(root)"
-
-
-# ---- copied tables and survey figures ----
-
-POLICY_TABLE_HEADER = "Stored as in policy.json"
-SAMPLE_HEADER = ["Class", "Records", "n active hours", "n elapsed at merge", "n elapsed at close"]
-TITLE_COUNT = re.compile(r" \((\d+) (files?)\)")
-TITLE_RECORDS = re.compile(r"\bthe (\d+) non-public snapshot records\b")
-SURVEY_OF = re.compile(r"(\d+) of (?:the )?(\d+)( files)?( IronClaude| non-public)?")
-SURVEY_COUNT = re.compile(r"(\d+) (state folders|files|issues)")
-SURVEY_DEPTH = re.compile(r" within \d+ directory levels")
-POINTER = "see the figures table"
-
-
-def split_cells(line):
-    return [c.strip() for c in line.strip().strip("|").split("|")]
-
-
-def rename_header_cell(lines, old, new):
-    """Rename one header cell of every table in a block of report lines."""
-    out, prev_table = [], False
-    for ln in lines:
-        is_table = ln.startswith("|")
-        if is_table and not prev_table:
-            ln = "| " + " | ".join(new if c == old else c for c in split_cells(ln)) + " |"
-        out.append(ln)
-        prev_table = is_table
-    return out
-
-
-def add_source_lines(lines, source_line):
-    """Put a ``Source:`` line, with a blank line after it, directly before every table of a block of report lines."""
-    out, prev_table = [], False
-    for ln in lines:
-        is_table = ln.startswith("|")
-        if is_table and not prev_table:
-            out += [source_line, ""]
-        out.append(ln)
-        prev_table = is_table
-    return out
-
-
-def augment_sample_tables(lines, floors, ftext):
-    """Add one Thin status column per n column to each class count table of the report's thin class section."""
-    out, i = [], 0
-    while i < len(lines):
-        if not lines[i].startswith("|"):
-            out.append(lines[i])
-            i += 1
-            continue
-        j = i
-        while j < len(lines) and lines[j].startswith("|"):
-            j += 1
-        block = [split_cells(ln) for ln in lines[i:j]]
-        if block[0] != SAMPLE_HEADER:
-            raise ValueError(f"the class count table of the report has another header than expected: {block[0]}")
-        names = ["n records", *SAMPLE_HEADER[2:]]
-        out += tb.md(["Class", *names, *(f"Thin status of {h} (floors {ftext})" for h in names)],
-                     [[c[0], *c[1:], *(tb.flag(int(x), floors) for x in c[1:])] for c in block[2:]])
-        i = j
-    return out
-
-
-def thin_class_lines(sample_lines, floors, ftext, report_path):
-    """The thin class section of the report with Thin status columns, a Source line per table and demoted headings.
-
-    The lists of classes named n only (which carry a count in brackets) are not repeated: the table of classes with too
-    few records in the section on complexity lists them with n and thin status.
-    """
-    out, skipping = [], False
-    for ln in add_source_lines(augment_sample_tables(sample_lines, floors, ftext),
-                               f"Source: `{report_path}`, section \"Sample sizes and thin classes\", the class counts of the class key named above."):
-        if ln.startswith("- Classes named `n only`"):
-            out.append("- Classes named `n only` are listed with their n in the table of classes with too few records, in the section on how projected time varies with complexity.")
-            skipping = True
-            continue
-        if skipping and ln.startswith("  - "):
-            continue
-        skipping = False
-        out.append("#" + ln if ln.startswith("#") else ln)
-    return out
-
-
-def unverified_bullet(title, non_public, local_src, survey_file, floors):
-    """One UNVERIFIED source of the survey; each count in its title gets its own n, source and thin status."""
-
-    def files(m):
-        k = int(m.group(1))
-        return f": {k} {m.group(2)}. {annotation(counted(k, 'file'), survey_file, floors)}"
-
-    out = TITLE_COUNT.sub(files, title)
-    m = TITLE_RECORDS.search(title)
-    if m:
-        k = int(m.group(1))
-        if k != len(non_public):
-            raise ValueError("the survey names another number of non-public snapshot records than this snapshot holds")
-        out = TITLE_RECORDS.sub("the non-public snapshot records", out) + " " + fig(f"Non-public snapshot records counted: {k}", non_public, local_src, floors)
-    return "- " + re.sub(r"\.{2,}", ".", out).replace(". and ", ". And ")
-
-
-def survey_coverage_text(cov_table, recs, non_public, local_src, survey_file, floors):
-    """The survey's coverage table with every count of its cells listed as one row of a figures table, with n and thin status."""
-    header = split_cells(cov_table[0])
-    body = [split_cells(ln) for ln in cov_table[2:]]
-    figures, rows = [], []
-    for row in body:
-        name, new_row = row[0], [row[0]]
-        for col, cell in zip(header[1:], row[1:]):
-            cell = SURVEY_DEPTH.sub("", cell)
-
-            def of(m, name=name, col=col):
-                n = int(m.group(2))
-                if m.group(3):
-                    pop = counted(n, "file")
-                elif n == len(recs) and "non-public" not in (m.group(4) or ""):
-                    pop = recs
-                elif n == len(non_public):
-                    pop = non_public
-                else:
-                    raise ValueError(f"a count of the survey table matches no population of this snapshot: {m.group(0)!r}")
-                figures.append([name, col, m.group(0).strip(), *n_cells(pop, floors), survey_file])
-                return POINTER
-
-            def plain_count(m, name=name, col=col):
-                figures.append([name, col, m.group(0), *n_cells(counted(int(m.group(1)), m.group(2)), floors), survey_file])
-                return POINTER
-
-            cell = SURVEY_COUNT.sub(plain_count, SURVEY_OF.sub(of, cell))
-            if LINT_NUMBER.findall(TIMESTAMP.sub(" ", re.sub(r"`[^`]*`", " ", cell))):
-                raise ValueError(f"a number of the survey table is not listed as a figure: {cell!r}")
-            new_row.append(cell)
-        rows.append(new_row)
-    ftext = floors_text(floors)
-    return "\n".join([
-        f"Source: `{survey_file}`, the coverage table of the survey. Each count in its cells is replaced by a pointer and listed with its n in the figures table below it.", "",
-        *tb.md(["Time source", *header[1:]], rows), "",
-        f"Source: `{survey_file}`, the counts of the coverage table, one per row.", "",
-        *tb.md(["Time source", "Column of the survey table", "Figure", "n", f"Thin status of n (floors {ftext})", "Source of the figure"], figures),
-    ])
-
-
-# ---- the figures ----
-
-def compute(root, snapshot=SNAPSHOT):
-    root = Path(root).resolve()
-    repo_root = root.parents[1]
-    folder = root / "dataset" / snapshot
-    manifest = load_json(folder / "manifest.json")
-    policy, _, _ = build_dataset.check_policy(root)
-    recs = tb.load(folder / "dataset.jsonl")
-    table = load_json(folder / "table.json")
-    report_text = (folder / "table-report.md").read_text(encoding="utf-8")
-    floors = list(policy["sample_floor"]["illustration"])
-    thresholds = list(policy["idle_thresholds_seconds"]["illustration"])
-    bound = policy["interruption_bound_seconds"]["illustration"]
-    ftext = floors_text(floors)
-    text = {}
-    ds = f"dataset/{snapshot}/dataset.jsonl"
-    tj = f"dataset/{snapshot}/table.json"
-    tr = f"dataset/{snapshot}/table-report.md"
-    survey_file = ".dev/estimation/evidence/source-survey.md"
-    input_snapshot = manifest["input_snapshot"]
-    raw_folder = f"dataset/{input_snapshot}/raw/{RAW_FOLDER}"
-    src_issues, src_comments, src_index = f"{raw_folder}/issues/*.json", f"{raw_folder}/comments/*.json", f"{raw_folder}/index/index.json"
-    src_scout, src_summary = ".dev/issues/*/scout.md", ".dev/issues/*/issue-summary.md"
-    src_scout_both = f"{src_scout} and {src_summary}"
-
-    def stated(value, population, source):
-        return fig(value, population, source, floors)
-
-    def n_of(population):
-        return n_cells(population, floors)
-
-    def thin_header(what):
-        return f"Thin status of {what} (floors {ftext})"
-
-    # integrity of the inputs
-    raw = root / "dataset" / input_snapshot / "raw" / RAW_FOLDER
-    raw_ok = build_dataset.tree_hash(raw) == manifest["source_hashes"][f"raw/{REPO}"]
-    rebuilt = build_dataset.dumps(tb.build_table(recs, policy, manifest)) + "\n"
-    table_ok = rebuilt == (folder / "table.json").read_text(encoding="utf-8")
-    report_ok = tb.render(table) == report_text
-    first_ids = {r["issue_number"] for r in tb.load(root / "dataset" / input_snapshot / "dataset.jsonl")}
-    same_issues = first_ids == {r["issue_number"] for r in recs}
-    local_path = root / "local" / snapshot / "dataset.jsonl"
-    local_recs = tb.load(local_path) if local_path.is_file() else []
-    n_non_public = manifest_non_public(manifest)
-    if local_recs and len(local_recs) != n_non_public:
-        raise ValueError("the local dataset and the manifest disagree on the number of non-public records")
-    non_public = local_recs or counted(n_non_public, "non-public record")  # the manifest holds the count when the local file is absent
-    local_src = f"local/{snapshot}/dataset.jsonl (never committed)"
-    text["integrity"] = "\n".join([
-        f"- The raw pages the snapshot was built from (`dataset/{input_snapshot}/raw/`) match the hash in the manifest: {'yes' if raw_ok else 'NO'}.",
-        f"- Rebuilding `table.json` from `dataset.jsonl` gives the stored file byte for byte: {'yes' if table_ok else 'NO'}.",
-        f"- Rendering `table-report.md` from `table.json` gives the stored file byte for byte: {'yes' if report_ok else 'NO'}.",
-        f"- The issue list of the snapshot the source survey counted (`{input_snapshot}`) equals the issue list of this snapshot: {'yes' if same_issues else 'NO'}.",
-    ])
-    if not (raw_ok and table_ok and report_ok):
-        raise ValueError("an input of the findings does not match its stored hash or its table")
-
-    # introduction
-    complete = [r for r in recs if r["active_coverage"] == "complete"]
-    scouts, summaries = read_local_sample(repo_root / ".dev" / "issues")
-    text["snapshot"] = snapshot
-    text["floors"] = ftext
-    text["thresholds"] = ", ".join(str(t) for t in thresholds)
-    text["line_hours"] = str(LINE_HOURS)
-    text["bound_seconds"] = str(bound)
-    text["raw_captured"] = manifest["raw_data_captured"]
-    text["population"] = "\n".join([
-        "  - " + stated(f"Records of public repositories in this snapshot: {len(recs)}", recs, ds),
-        "  - " + stated(f"Records of non-public repositories, held back so that no per-record figure of them is stored here: {len(non_public)}", non_public, local_src),
-    ])
-
-    # coverage
-    by_coverage = {k: [r for r in recs if r["active_coverage"] == k] for k in ("complete", "partial", "unavailable")}
-    cov_rows = [[k, len(v), len(recs), pct(len(v), len(recs)), status(len(v), floors), status(len(recs), floors)] for k, v in by_coverage.items()]
-    figs_of = {id(r): tb.figures(r, thresholds) for r in recs}
-    elapsed_only = [r for r in recs if r["active_coverage"] != "complete" and (figs_of[id(r)]["merge"] is not None or figs_of[id(r)]["close"] is not None)]
-    with_merge = [r for r in recs if figs_of[id(r)]["merge"] is not None]
-    with_close = [r for r in recs if figs_of[id(r)]["close"] is not None]
-    tc = tb_counts(table)
-    if (len(elapsed_only), len(with_merge), len(with_close), len(complete)) != (tc["elapsed_only"], tc["elapsed_merge"], tc["elapsed_close"], tc["active_authoritative"]):
-        raise ValueError("the record lists and the counts of table.json disagree")
-    non_public_cov = {k: [r for r in local_recs if r["active_coverage"] == k] for k in ("complete", "partial", "unavailable")}
-    text["coverage"] = "\n".join([
-        f"Source: `{ds}`, field `active_coverage`, over the public records.", "",
-        *table_lines(["Transcript coverage", "n records", "n public records", "Percent of public records", thin_header("n records"), thin_header("n public records")], cov_rows), "",
-        "- " + stated(f"Public records with authoritative active hours, the sample behind every active hours figure: {len(complete)}", complete, ds),
-        "- " + stated(f"Public records with elapsed time only (no authoritative active hours): {len(elapsed_only)}", elapsed_only, tj),
-        "- " + stated(f"Public records with elapsed hours at the merge end: {len(with_merge)}", with_merge, tj),
-        "- " + stated(f"Public records with elapsed hours at the close end: {len(with_close)}", with_close, tj),
-        "- " + stated(f"Non-public repositories, counts only, records with complete coverage: {len(non_public_cov['complete'])} of {len(local_recs) or len(non_public)}; "
-                 f"partial: {len(non_public_cov['partial'])} of {len(local_recs) or len(non_public)}; unavailable: {len(non_public_cov['unavailable'])} of {len(local_recs) or len(non_public)}",
-                 non_public, local_src),
-    ])
-
-    # scout against recorded complexity
-    pairs = pair_up(scouts, summaries)
-    claim_scouts = [s for s in scouts if s["mode"] == "claim"]
-    guessed = [s for s in claim_scouts if s["guess"]]
-    groups = {"all pairs": pairs, "throwaway live checks": [p for p in pairs if p["throwaway"]],
-              "other claims": [p for p in pairs if not p["throwaway"]]}
-    by_issue = {r["issue_number"]: r for r in recs}
-    joined = [dict(p, claim=by_issue[p["issue"]]["claim_complexity"]) for p in pairs if p["issue"] in by_issue]
-    scout_rows = []
-    for name, group in groups.items():
-        eq = sum(p["guess"] == p["word"] for p in group)
-        scout_rows.append([f"Summary complexity equals scout first guess, {name}", *n_of(group)[:1], eq, pct(eq, len(group)), n_of(group)[1]])
-    eq_claim = sum(p["guess"] == p["claim"] for p in joined)
-    eq_sum_claim = sum(p["word"] == p["claim"] for p in joined)
-    scout_rows.append(["Claim comment word (dataset) equals scout first guess", *n_of(joined)[:1], eq_claim, pct(eq_claim, len(joined)), n_of(joined)[1]])
-    scout_rows.append(["Claim comment word (dataset) equals summary word", *n_of(joined)[:1], eq_sum_claim, pct(eq_sum_claim, len(joined)), n_of(joined)[1]])
-    text["scout"] = "\n".join([
-        "The sample is local to this checkout.", "",
-        "- " + stated(f"Scout files present: {len(scouts)}", scouts, src_scout),
-        "- " + stated(f"Claim scouts: {len(claim_scouts)} of {len(scouts)} scout files", scouts, src_scout),
-        "- " + stated(f"Claim scouts that carry a first guess of complexity: {len(guessed)} of {len(claim_scouts)} claim scouts", claim_scouts, src_scout),
-        "- " + stated(f"Summary files present: {len(summaries)}", summaries, src_summary),
-        "- " + stated(f"Issues with both a first guess and a summary word: {len(pairs)} of {len(guessed)} claim scouts that carry a first guess", guessed, src_scout_both), "",
-        f"Source: `{src_scout}` and `{src_summary}` of this checkout, and `{ds}` for the claim comment word.", "",
-        *table_lines(["Comparison", "n", "Equal", "Percent equal", thin_header("n")], scout_rows), "",
-        "- " + stated(f"A claim is a throwaway live check when its scout or summary names the test folder of the live checks or the word throwaway: {len(groups['throwaway live checks'])} of {len(pairs)} issues with both files", pairs, src_scout_both),
-    ])
-    scout_data = {"pairs": len(pairs), "equal": sum(p["guess"] == p["word"] for p in pairs),
-                  "differ_issues": sorted(p["issue"] for p in pairs if p["guess"] != p["word"]),
-                  "throwaway": len(groups["throwaway live checks"]),
-                  "throwaway_equal": sum(p["guess"] == p["word"] for p in groups["throwaway live checks"]),
-                  "real": len(groups["other claims"]), "real_equal": sum(p["guess"] == p["word"] for p in groups["other claims"]),
-                  "summary_files": len(summaries)}
-
-    # estimates against the wall clock
-    windows = (("close", "claim comment to the close of the issue"), ("merge", "claim comment to the merge of the last linked pull request"),
-               ("start", "earliest known start to the clock end"))
-    wall_rows, apart_lines, exceed = [], [], {}
-    for kind, label in windows:
-        res, apart = exceed_counts(recs, kind)
-        exceed[kind] = res
-        for w in (*WORDS, "all"):
-            c = res[w]
-            members = [r for r in window_population(recs, kind) if w == "all" or word_of(r) == w]
-            if len(members) != c["n"]:
-                raise ValueError("a window population and its count disagree")
-            wall_rows.append([label, w, *n_of(members)[:1], c["above"], pct(c["above"], c["n"]), c["twice"], n_of(members)[1]])
-        apart_lines.append("- " + stated(f"{label}: records left out of the counts: no numeric estimate (a range) {apart['no_estimate']} of {len(recs)}, "
-                                    f"no end of that kind {apart['no_end']} of {len(recs)}, a window of zero or less seconds {apart['not_positive']} of {len(recs)}", recs, ds))
-    close_window = window_population(recs, "close")
-    flagged = sum(OLD_SNAPSHOT_DATASET_FLAG in r["quality_flags"] for r in recs)
-    pre_claim = sum("pre-claim" in r["quality_flags"] for r in recs)
-    edited = sum("claim-comment-edited" in r["quality_flags"] for r in recs)
-    re_claimed = sum("re-claim" in r["quality_flags"] for r in recs)
-    text["wallclock"] = "\n".join([
-        f"Source: `{ds}`, fields `claim_estimate_hours`, `claim_created_at`, `start_at`, `closed_at`, `end_at`, `end_kind`; counted in whole "
-        "seconds (an estimate is above the window when its seconds are more).", "",
-        *table_lines(["Window", "Recorded complexity", "n with a window", "Estimate above the window", "Percent", "Estimate above twice the window",
-                      thin_header("n with a window")], wall_rows), "",
-        *apart_lines, "",
-        "- " + stated(f"Cross-check: the dataset flag `{OLD_SNAPSHOT_DATASET_FLAG}` (claim comment to close) is set on {flagged} of {len(recs)} records", recs, ds),
-        "- " + stated(f"Cross-check: this count of the same window is {exceed['close']['all']['above']} of {len(close_window)} records with a window", close_window, ds),
-        "- " + stated(f"Records whose start is before their claim comment (flag `pre-claim`): {pre_claim} of {len(recs)}", recs, ds),
-        "- " + stated(f"Claim comments that were edited: {edited} of {len(recs)}; claims that were claimed again: {re_claimed} of {len(recs)}. The first claim comment is the one read", recs, ds),
-    ])
-
-    # clusters
-    values, ranges = clusters(recs)
-    numeric_recs = [r for r in recs if r["claim_estimate_hours"] is not None]
-    range_recs = [r for r in recs if r["claim_estimate_hours"] is None]
-    by_value = {v: [r for r in numeric_recs if Decimal(r["claim_estimate_hours"]).normalize() == v] for v in values}
-    if [len(by_value[v]) for v in values] != [c["all"] for c in values.values()] or len(range_recs) != ranges:
-        raise ValueError("the cluster lists and the cluster counts disagree")
-    rows = [[plain(v), *n_of(by_value[v])[:1], c["simple"], c["medium"], c["complex"], c["other"], n_of(by_value[v])[1]] for v, c in values.items()]
-    top_value, top_cell = max(values.items(), key=lambda kv: (kv[1]["all"], -kv[0]))
-    by_word_numeric = {w: [r for r in numeric_recs if word_of(r) == w] for w in WORDS}
-    by_word_values = {w: sorted({Decimal(r["claim_estimate_hours"]).normalize() for r in by_word_numeric[w]}) for w in WORDS}
-    text["clusters"] = "\n".join([
-        "- " + stated(f"Records that hold a range instead of a number, not in the table: {ranges} of {len(recs)}", recs, ds),
-        "- " + stated(f"Distinct estimate values among the numeric estimates: {len(values)}", numeric_recs, ds), "",
-        f"Source: `{ds}`, field `claim_estimate_hours`.", "",
-        *table_lines(["Estimate (hours)", "n records", "Recorded simple", "Recorded medium", "Recorded complex", "Other or none", thin_header("n records")], rows), "",
-        "- " + stated(f"The most common value is {plain(top_value)} hours, {top_cell['all']} of {len(numeric_recs)} numeric estimates ({pct(top_cell['all'], len(numeric_recs))} percent)", numeric_recs, ds),
-        *["- " + stated(f"Recorded {w}: {len(by_word_values[w])} distinct values, " + ", ".join(plain(v) for v in by_word_values[w]) + " hours", by_word_numeric[w], ds) for w in WORDS],
-    ])
-
-    # features at the 16-hour line
-    feats = [r for r in recs if r["issue_type"] == "Feature"]
-    untyped = [r for r in recs if r["issue_type"] is None]
-    feats_numeric = [r for r in feats if r["claim_estimate_hours"] is not None]
-    cross = Counter((word_of(r), side(r["claim_estimate_hours"])) for r in feats_numeric)
-    under_total = sum(v for (w, s), v in cross.items() if s == "under")
-    disagree = cross[("complex", "under")] + sum(cross[(w, "over")] for w in ("simple", "medium"))
-    by_word_feats = {w: [r for r in feats_numeric if word_of(r) == w] for w in WORDS}
-    cross_rows = [[w, cross[(w, "under")], cross[(w, "over")], *n_of(by_word_feats[w])] for w in WORDS]
-    sm_feats = [r for r in feats_numeric if word_of(r) in ("simple", "medium")]
-    sm_over = sum(cross[(w, "over")] for w in ("simple", "medium"))
-    max_sm = max((Decimal(r["claim_estimate_hours"]) for r in sm_feats), default=None)
-    feature_complete = [r for r in feats if r["active_coverage"] == "complete"]
-    two_blocks = []
-    for t in thresholds:
-        est_of = lambda r: r["claim_estimate_hours"]  # noqa: E731
-        meas_of = lambda r, t=t: tb.entry(r["active_hours_by_threshold"], t)["union_hours"]  # noqa: E731
-        members = having_both(feature_complete, est_of, meas_of)
-        cells = two_sided(feature_complete, est_of, meas_of)
-        if not members:
-            two_blocks += ["- " + stated(f"Idle {t} s: the table cannot be filled, because no feature has authoritative active hours", feature_complete, ds), ""]
-            continue
-        two_blocks += [f"Source: `{ds}`, features with authoritative active hours, idle {t} s.", "",
-                       *table_lines(["Estimate side \\ measured active hours", f"at or under {LINE_HOURS} hours", f"over {LINE_HOURS} hours", "n (all features in this table)", thin_header("n")],
-                                    [[f"estimate at or under {LINE_HOURS} hours", cells[("under", "under")], cells[("under", "over")], *n_of(members)],
-                                     [f"estimate over {LINE_HOURS} hours", cells[("over", "under")], cells[("over", "over")], *n_of(members)]]), ""]
-    elapsed_blocks = []
-    for label, measured in (("elapsed hours at merge", lambda r: r["elapsed_hours"] if r["end_kind"] == "last-linked-pr-merge" else None),
-                            ("elapsed hours at close", lambda r: records.hours_between(r["start_at"], r["closed_at"]) if r["closed_at"] else None)):
-        est_of = lambda r: r["claim_estimate_hours"]  # noqa: E731
-        members = having_both(feats, est_of, measured)
-        cells = two_sided(feats, est_of, measured)
-        elapsed_blocks += [f"Source: `{ds}`, features that have an estimate and {label} (an upper bound of effort, not effort).", "",
-                           *table_lines(["Estimate side \\ " + label, f"at or under {LINE_HOURS} hours", f"over {LINE_HOURS} hours", "n (all features in this table)", thin_header("n")],
-                                        [[f"estimate at or under {LINE_HOURS} hours", cells[("under", "under")], cells[("under", "over")], *n_of(members)],
-                                         [f"estimate over {LINE_HOURS} hours", cells[("over", "under")], cells[("over", "over")], *n_of(members)]]), ""]
-    feature_active = table_lines(
-        ["Recorded word", "Estimate (hours)", "Elapsed hours, start to clock end", *(f"Active hours, idle {t} s" for t in thresholds), "n (features in this table)", thin_header("n")],
-        [[word_of(r), plain(r["claim_estimate_hours"]), tb.fmt(r["elapsed_hours"]),
-          *(tb.fmt(tb.entry(r["active_hours_by_threshold"], t)["union_hours"]) for t in thresholds), *n_of(feature_complete)] for r in feature_complete])
-    text["features"] = "\n".join([
-        "- " + stated(f"Records whose issue type is Feature: {len(feats)} of {len(recs)} public records", recs, ds),
-        "- " + stated(f"Public records with no issue type, which cannot be told apart as features and are not in these tables: {len(untyped)} of {len(recs)}", recs, ds),
-        "- " + stated(f"Features with a numeric estimate: {len(feats_numeric)} of {len(feats)} features", feats, ds),
-        "- " + stated(f"Features with an estimate at or under {LINE_HOURS} hours: {under_total} of {len(feats_numeric)} ({pct(under_total, len(feats_numeric))} percent); over {LINE_HOURS} hours: {len(feats_numeric) - under_total} of {len(feats_numeric)}", feats_numeric, ds), "",
-        f"Source: `{ds}`, features with a numeric estimate, split by the recorded complexity word.", "",
-        *table_lines(["Recorded complexity word (features)", f"Estimate at or under {LINE_HOURS} hours", f"Estimate over {LINE_HOURS} hours", "n", thin_header("n")], cross_rows), "",
-        "- " + stated(f"The word and the hours disagree when a feature is recorded complex with an estimate at or under {LINE_HOURS} hours, or recorded simple or medium with an estimate over {LINE_HOURS} hours: "
-                 f"{disagree} of {len(feats_numeric)} features ({pct(disagree, len(feats_numeric))} percent)", feats_numeric, ds),
-        "- " + stated(f"Simple or medium features with an estimate over {LINE_HOURS} hours: {sm_over} of {len(sm_feats)} simple and medium features; the largest estimate of a simple or medium feature is {plain(max_sm) if max_sm is not None else 'none'} hours", sm_feats, ds), "",
-        f"Two-sided tables at the {LINE_HOURS}-hour line, estimate side against measured side (the union of active hours at each idle threshold).", "",
-        "- " + stated(f"Features with authoritative active hours: {len(feature_complete)} of {len(feats)} features", feats, ds), "",
-        *two_blocks,
-        *(["- " + stated(f"The features with authoritative active hours, one row each: {len(feature_complete)}", feature_complete, ds), "",
-           f"Source: `{ds}`, the features with authoritative active hours.", "", *feature_active, ""] if feature_complete else []),
-        "Estimate side against elapsed hours, for the features that have both numbers (elapsed hours are an upper bound):", "", *elapsed_blocks,
-    ])
-
-    # comparison with the quoted figures
-    requirements = (repo_root / REQUIREMENTS).read_text(encoding="utf-8")
-    rows = []
-    q = lambda needle: quoted_numbers(requirements, needle)  # noqa: E731
-
-    def add(key, name, quoted, new, population, source, note="", verdict=None):
-        """One comparison line; ``population`` is the list the figure counts or takes a share of (n is its length).
-
-        The verdict is yes or no by exact text unless the caller names another.
-        """
-        if verdict is None:
-            verdict = "not comparable" if str(quoted) == "-" else "yes" if str(quoted) == str(new) else "no"
-        rows.append([key, name, quoted, new, verdict, *n_of(population), source, note])
-        return verdict
-
-    def not_recounted(key, what, reason):
-        rows.append([key, what, "-", "-", "not recounted", "-", "-", "-", reason])
-
-    raw_issues = acquire.load_pages(raw, "issues")
-    closed = [i for i in raw_issues if "pull_request" not in i and i["state"] == "closed"]
-    reasons = Counter(i["state_reason"] for i in closed)
-    types = Counter((i.get("type") or {}).get("name") for i in closed)
-    a = q("191 closed issues: 109 completed, 81 not planned, 1 duplicate")
-    new = [len(closed), reasons["completed"], reasons["not_planned"], reasons["duplicate"]]
-    for name, qv, nv in zip(("closed issues", "completed", "not planned", "duplicate"), a, new):
-        add("E-1", name, plain(qv), nv, closed, src_issues)
-    b = q("45 Feature, 13 Bug, 3 Task, 3 Test, 127 with no type; 64 carry a type")
-    typed = len(closed) - types[None]
-    for name, qv, nv in zip(("Feature", "Bug", "Task", "Test", "no type", "carry a type"), b,
-                            (types["Feature"], types["Bug"], types["Task"], types["Test"], types[None], typed)):
-        add("E-1", f"issue type {name}", plain(qv), nv, closed, src_issues)
-    e2 = q("set on 73 closed issues, 46 of them completed")
-    stored = [i for i in closed if any(v.get("issue_field_name") == "Complexity" for v in (i.get("issue_field_values") or []))]
-    add("E-2", "closed issues with the Complexity field set (stored value, any time)", plain(e2[0]), len(stored), closed, src_issues,
-        "the dataset keeps the create-time value only when the timeline proves it")
-    add("E-2", "of them completed", plain(e2[1]), sum(i["state_reason"] == "completed" for i in stored), stored, src_issues)
-    proven = sum(r["create_time_complexity"] is not None for r in recs)
-    add("E-2", "completed claims whose create-time field is proven by the timeline", "-", proven, recs, ds, "no quoted figure of this kind")
-    e3 = q("87 issues carry a claim comment")
-    index = load_json(raw / "index" / "index.json")
-    add("E-3", "closed issues carrying a claim comment", plain(e3[0]), len(index["claimed_issues"]), closed, src_index,
-        "the quoted count is over issues of every state; open issues are not in the raw pages", verdict="not comparable")
-    claim_times = sorted(c["created_at"] for c in acquire.load_pages(raw, "comments") if acquire.MARKER in (c.get("body") or ""))
-    first_claim = claim_times[0][:10]
-    needle3 = "the first is dated 2026-11-04"
-    if needle3 not in requirements:
-        raise ValueError("quoted first claim date not found")
-    add("E-3", "date of the first claim comment", "2026-11-04", first_claim, claim_times, src_comments)
-    word_counts = Counter(word_of(r) for r in recs)
-    e4_first = q("24 complex, 19 medium, 8 simple")
-    e4_total = q("51 claimed issues closed as completed")
-    add("E-4", "completed claims (population)", plain(e4_total[0]), len(recs), recs, ds, "claims closed after the quoted count are included")
-    for name, qv in zip(("complex", "medium", "simple"), e4_first):
-        add("E-4", f"first claim comment says {name}", plain(qv), word_counts[name], recs, ds)
-    if "One claim comment in 51 was edited" not in requirements:
-        raise ValueError("quoted edited-claim phrase not found")
-    add("E-4", "claim comments edited (the quote says one)", "1", edited, recs, ds)
-    e5a = q("equals the scout's in 23 (only #512 differs)")
-    e5b = q("14 of the 24 are throwaway live checks")
-    e5c = q("on the 10 real claims it is 9 of 10")
-    add("E-5", "claims where both files parse", plain(q("In the 24 local claims where both files parse")[0]), scout_data["pairs"], pairs, src_scout_both)
-    add("E-5", "summary equals scout", plain(e5a[0]), scout_data["equal"], pairs, src_scout_both)
-    add("E-5", "issues where they differ", plain(e5a[1]), ", ".join(str(i) for i in scout_data["differ_issues"]) or "none", pairs, src_scout_both)
-    add("E-5", "throwaway live checks", plain(e5b[0]), scout_data["throwaway"], pairs, src_scout_both)
-    add("E-5", "other claims", plain(e5c[0]), scout_data["real"], pairs, src_scout_both)
-    add("E-5", "other claims where summary equals scout", plain(e5c[1]), scout_data["real_equal"], groups["other claims"], src_scout_both)
-    e6 = q("Of the 24 completed claims labelled complex, 5 carry estimates of 16 hours or less: #390 10, #512 12, #571 3, #638 14, #826 12")
-    complex_recs = [r for r in recs if word_of(r) == "complex"]
-    low = [r for r in complex_recs if r["claim_estimate_hours"] is not None and seconds_of(r["claim_estimate_hours"]) <= LINE_HOURS * 3600]
-    add("E-6", "completed claims recorded complex", plain(e6[0]), len(complex_recs), recs, ds)
-    add("E-6", f"of them with an estimate at or under {LINE_HOURS} hours", plain(e6[1]), len(low), complex_recs, ds)
-    quoted_pairs = {int(e6[i]): Decimal(e6[i + 1]) for i in range(3, len(e6), 2)}
-    new_pairs = {r["issue_number"]: Decimal(r["claim_estimate_hours"]) for r in low}
-    add("E-6", "issue and hours of those claims", ", ".join(f"{k} {plain(v)}" for k, v in sorted(quoted_pairs.items())),
-        ", ".join(f"{k} {plain(v)}" for k, v in sorted(new_pairs.items())), low, ds)
-    cts = [r for r in recs if r["create_time_complexity"] is not None]
-    e7 = q("Of 30 completed claims that also carry the create-time field, 8 disagree with the claim, and 7 of those 8 are rated higher at claim. #504 and #764 had the field Simple and the claim complex at 18 hours; they closed 4.3 and 1.8 wall-clock hours after the claim")
-    order = {w: i for i, w in enumerate(WORDS)}
-    stored_by_issue = {i["number"]: next((v["single_select_option"]["name"].lower() for v in i.get("issue_field_values") or []
-                                          if v.get("issue_field_name") == "Complexity"), None) for i in closed}
-    with_stored = [r for r in recs if stored_by_issue.get(r["issue_number"])]
-    dis_stored = [r for r in with_stored if stored_by_issue[r["issue_number"]] != word_of(r)]
-    hi_stored = [r for r in dis_stored if order.get(word_of(r), -1) > order.get(stored_by_issue[r["issue_number"]], -1)]
-    dis_proven = [r for r in cts if r["create_time_complexity"] != word_of(r)]
-    hi_proven = [r for r in dis_proven if order.get(word_of(r), -1) > order.get(r["create_time_complexity"], -1)]
-    add("E-7", "completed claims that carry the field (stored value, any time)", plain(e7[0]), len(with_stored), with_stored, src_issues)
-    add("E-7", "field and claim disagree", plain(e7[1]), len(dis_stored), with_stored, src_issues)
-    add("E-7", "of those, claim rated higher", plain(e7[2]), len(hi_stored), dis_stored, src_issues)
-    add("E-7", "same, with the field proven at create by the timeline: carry the field", "-", len(cts), cts, ds, "stricter definition")
-    add("E-7", "same, proven: disagree", "-", len(dis_proven), cts, ds, "stricter definition")
-    add("E-7", "same, proven: of those, claim rated higher", "-", len(hi_proven), dis_proven, ds, "stricter definition")
-    for number, new_hours in ((int(e7[4]), e7[7]), (int(e7[5]), e7[8])):
-        r = by_issue.get(number)
-        got = "not in the dataset" if r is None else (one(hours_dec(wall_seconds(r, "close"))) if wall_seconds(r, "close") is not None else "-")
-        add("E-7", f"hours from claim to close of the claim for issue {number}", plain(new_hours), got, [r] if r else [], ds)
-    e8 = {w: q(n) for w, n in (("simple", "simple 26 claims (0.1-4 h)"), ("medium", "medium 24 (6-16 h)"), ("complex", "complex 35 (3-56 h)"))}
-    numeric_by_word = {w: [r for r in recs if word_of(r) == w and r["claim_estimate_hours"] is not None] for w in WORDS}
-    for w in WORDS:
-        st = tb.stats([Decimal(r["claim_estimate_hours"]) for r in numeric_by_word[w]])
-        qv = e8[w]
-        add("E-8", f"{w}: claims; smallest to largest estimate (hours)",
-            f"{plain(qv[0])}; {plain(qv[1])} to {plain(qv[2])}", f"{st['n']}; {plain(st['min'])} to {plain(st['max'])}", numeric_by_word[w], ds,
-            "the quote counts every claim, open issues included; this counts completed claims", verdict="not comparable")
-    e8b = q("No simple or medium completed claim was estimated above 12 hours")
-    sm = numeric_by_word["simple"] + numeric_by_word["medium"]
-    add("E-8", "completed simple or medium claims with an estimate above 12 hours", "0", sum(Decimal(r["claim_estimate_hours"]) > e8b[0] for r in sm), sm, ds)
-    e9 = q("The 18 medium estimates take only the values 6, 8 and 12, and 10 of them are exactly 8")
-    med_recs = numeric_by_word["medium"]
-    med = Counter(Decimal(r["claim_estimate_hours"]).normalize() for r in med_recs)
-    add("E-9", "medium estimates (n)", plain(e9[0]), len(med_recs), med_recs, ds)
-    add("E-9", "distinct medium values", ", ".join(plain(x) for x in e9[1:4]), ", ".join(plain(v) for v in sorted(med)), med_recs, ds)
-    add("E-9", "medium estimates that are exactly 8", plain(e9[4]), med[Decimal(8)], med_recs, ds)
-    e10 = q("28 of 51 completed claims estimated more hours than passed between claim comment and close (complex 14 of 24, medium 10 of 18, simple 4 of 9)")
-    cl = exceed["close"]
-    close_by_word = {w: [r for r in close_window if word_of(r) == w] for w in WORDS}
-    add("E-10", "estimate above claim-to-close time, all", f"{plain(e10[0])} of {plain(e10[1])}", ofn(cl["all"]["above"], cl["all"]["n"]), close_window, ds)
-    for i, w in enumerate(("complex", "medium", "simple")):
-        add("E-10", f"same, recorded {w}", f"{plain(e10[2 + 2 * i])} of {plain(e10[3 + 2 * i])}", ofn(cl[w]["above"], cl[w]["n"]), close_by_word[w], ds)
-    e10b = q("With the last linked merge as the end: 28 of 46")
-    mg = exceed["merge"]
-    add("E-10", "same, claim to last linked merge", f"{plain(e10b[0])} of {plain(e10b[1])}", ofn(mg["all"]["above"], mg["all"]["n"]), window_population(recs, "merge"), ds)
-    e10c = q("15 of 51 exceed twice the window")
-    add("E-10", "estimate above twice the claim-to-close time", f"{plain(e10c[0])} of {plain(e10c[1])}", ofn(cl["all"]["twice"], cl["all"]["n"]), close_window, ds)
-    if "Without two scratch probes (#452, #365): 26 of 49" not in requirements:
-        raise ValueError("quoted scratch-probe phrase not found")
-    rows.append(["E-10", "the count without two scratch probes", "-", "-", "not recounted", "-", "-", "-",
-                 "the probes are named by hand in the quote; no rule here selects them"])
-    e11 = {w: q(n) for w, n in (("complex", "complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24)"),
-                                ("medium", "medium 8.0 h (p25 3.9, p75 13.6, n 18)"), ("simple", "simple 2.0 h (p25 0.6, p75 10.5, n 9)"))}
-    for w in ("complex", "medium", "simple"):
-        members = close_by_word[w]
-        st = tb.stats([hours_dec(wall_seconds(r, "close")) for r in members])
-        qv = e11[w]
-        quoted_text = f"p50 {one(qv[0])}, p25 {one(qv[1])}, p75 {one(qv[2])}" + (f", max {one(qv[3])}" if w == "complex" else "") + f", n {plain(qv[-1])}"
-        new_text = f"p50 {one(st['p50'])}, p25 {one(st['p25'])}, p75 {one(st['p75'])}" + (f", max {one(st['max'])}" if w == "complex" else "") + f", n {st['n']}"
-        add("E-11", f"claim-to-close hours, {w}", quoted_text, new_text, members, ds)
-    e11b = q("#346 and #394 closed two seconds apart, ten days after their claims")
-    lag = [r for r in recs if r["issue_number"] in (int(e11b[0]), int(e11b[1]))]
-    gap = abs(int((records.ts(lag[0]["closed_at"]) - records.ts(lag[1]["closed_at"])).total_seconds())) if len(lag) == 2 else None
-    days = sorted(Decimal(wall_seconds(r, "close")) / 86400 for r in lag if wall_seconds(r, "close") is not None)
-    add("E-11", "the two issues closed together, long after their claims: seconds apart; days after their claims", "2; 10",
-        "-" if gap is None else f"{gap}; {', '.join(one(x) for x in days)}", lag, ds)
-    e12 = q("Of the 51 completed claims: 25 have a closing reference, 40 a branch named `issue-<N>`, 24 a closing keyword in the body; 46 have at least one of the three. 46 of the 51 link a merged pull request")
-    chan = Counter()
-    for r in recs:
-        for c in {c for p in r["merged_prs"] for c in p["link_channel"]}:
-            chan[c] += 1
-    linked = [r for r in recs if r["merged_prs"]]
-    for name, key, qv in (("closing reference", "closing_reference", e12[1]), ("branch named for the issue", "branch", e12[2]), ("closing keyword in the body", "closing_keyword", e12[3])):
-        add("E-12", f"claims linked through a {name}", plain(qv), chan[key], recs, ds)
-    add("E-12", "claims linked by at least one channel", plain(e12[4]), len(linked), recs, ds)
-    add("E-12", "merged pull requests listed in the raw index", plain(q("567 merged pull requests since")[0]), index["merged_pull_requests_listed"], index["pull_requests"], src_index,
-        "the quote counts since a date the raw index does not state")
-    e13a = q("130 session transcripts on this host")
-    coverage_path = root / "local" / input_snapshot / "transcript-coverage.json"
-    interval_path = root / "local" / input_snapshot / "transcript-intervals.jsonl"
-    coverage_src = f"local/{input_snapshot}/transcript-coverage.json (never committed)"
-    # the coverage counts are used only when the interval file they belong to is the one the manifest hashed
-    coverage = (json.loads(coverage_path.read_text(encoding="utf-8")) if coverage_path.is_file() and interval_path.is_file()
-                and build_dataset.file_hash(interval_path) == manifest["transcript_interval_sha256"] else None)
-    if coverage is not None:  # the coverage file stores counts only, so the lists below are stand-ins of that length
-        files = counted(coverage["transcript_files"], "transcript file")
-        add("E-13", "session transcript files on this host (the quote counts by modification time)", plain(e13a[0]), len(files), files, coverage_src,
-            "different counting method; not reconciled")
-        add("E-13", "issues with at least one attributed session (quote: attribution unverified)", "-", coverage["issues_with_attributed_sessions"],
-            counted(coverage["issues_with_attributed_sessions"], "issue"), coverage_src, "")
-    e13b = q("29 of the 51 completed claims were claimed on or after that date")
-    after = sum(r["claim_created_at"] >= "2026-11-16" for r in recs)
-    add("E-13", "claims made on or after the quoted oldest transcript date", plain(e13b[0]), after, recs, ds)
-    e14 = q("25 `.dev/issues/*/issue-summary.md` files in this checkout by one count, 24 past summaries by another")
-    add("E-14", "summary files in this checkout", f"{plain(e14[0])} or {plain(e14[1])}", len(summaries), summaries, src_summary,
-        "the quoted counts differ from each other; the new count equals one of them" if len(summaries) in e14 else "the quoted counts differ from each other",
-        verdict="same finding" if len(summaries) in e14 else "no")
-    e16 = q("every one of the 46 linked completed claims counts 2 or more top folders; with `.dev/` and `.claude/` excluded, 41 of 46 still do")
-    paths_of = lambda r: sorted({p for pr in r["merged_prs"] for p in pr["changed_paths"]})  # noqa: E731
-    two_all = sum(len({top_folder(p) for p in paths_of(r)}) >= 2 for r in linked)
-    two_ex = sum(len({top_folder(p) for p in paths_of(r)} - {".dev", ".claude"}) >= 2 for r in linked)
-    add("E-16", "linked claims (population)", plain(e16[0]), len(linked), linked, ds)
-    add("E-16", "claims with two or more top folders, all paths", f"{plain(e16[0])} of {plain(e16[0])}", ofn(two_all, len(linked)), linked, ds,
-        "every linked claim in both counts", verdict="same finding" if two_all == len(linked) else "no")
-    add("E-16", "same, `.dev/` and `.claude/` excluded", f"{plain(e16[2])} of {plain(e16[0])}", ofn(two_ex, len(linked)), linked, ds)
-    e17 = q("`.dev/` paths appear in 41 of 46 linked claims and make up 6826 of 7603 merged paths")
-    dev_claims = sum(any(p.startswith(".dev/") for p in paths_of(r)) for r in linked)
-    all_paths = [p for r in linked for p in paths_of(r)]
-    dev_paths = sum(p.startswith(".dev/") for p in all_paths)
-    add("E-17", "linked claims with a `.dev/` path", f"{plain(e17[0])} of {plain(e17[1])}", ofn(dev_claims, len(linked)), linked, ds)
-    add("E-17", "`.dev/` paths of all merged paths (paths counted once per claim)", f"{plain(e17[2])} of {plain(e17[3])}", ofn(dev_paths, len(all_paths)), all_paths, ds,
-        "the quote does not say how paths of shared pull requests are counted")
-    e18 = q("Completed complex claims that map to one entry under the lenient proxy: #315, #361, #390, #450, #606, #838")
-    one_entry = sorted(r["issue_number"] for r in recs if word_of(r) == "complex" and r["subsystems"]["entry_count"] == 1)
-    add("E-18", "completed complex claims that map to one entry (draft registry, not the quoted proxy)", ", ".join(plain(x) for x in e18),
-        ", ".join(str(x) for x in one_entry), complex_recs, ds, "a different registry")
-    e19 = q("17 of 58 linked pull requests return 100 or more files")
-    e19b = q("the largest pull request has 2831 files")
-    prs = {pr["number"]: len(pr["changed_paths"]) for r in recs for pr in r["merged_prs"]}
-    big = sum(v >= 100 for v in prs.values())
-    add("E-19", "linked pull requests with 100 or more acquired paths", f"{plain(e19[0])} of {plain(e19[1])}", ofn(big, len(prs)), prs, ds)
-    add("E-19", "most paths of one pull request", plain(e19b[0]), max(prs.values()), prs, ds)
-    truncated = len({p["number"] for r in recs for p in r["subsystems"]["prs"] if p["files_truncated"]})
-    add("E-19", "linked pull requests flagged as truncated", "-", truncated, prs, ds, "no quoted figure of this kind")
-    summands = [4.4, 5.7, 5.3, 0.6]
-    add("E-23", "binary floating point sum of 4.4, 5.7, 5.3 and 0.6", "16.000000000000004", repr(sum(summands)), summands, ".dev/estimation/tools/findings_figures.py")
-    not_recounted("E-12", "merged pull requests that carry a closing-issue reference", "needs GitHub's own link records; this step runs no GitHub call")
-    not_recounted("E-15", "counts of tracked files under three folders", "repository file counts, not claim-time figures")
-    not_recounted("E-20", "edit history of one issue", "read through GitHub; this step runs no GitHub call")
-    not_recounted("E-21", "readers of the hours line in code", "a code search, not a dataset figure")
-    not_recounted("E-22", "size labels of the repository", "the repository label list is not in the raw pages, which hold closed issues only")
-    not_recounted("E-24", "subagent documentation", "a web page of another product; this step has no network")
-    not_recounted("E-25", "a review comment on one open issue", "open issues are not in the raw pages")
-    not_recounted("E-26", "files that restate the launch rule", "a text search of files, not a dataset figure")
-    text["quoted_table"] = "\n".join([
-        "Source: the Source column of the table; n is the number of records the new figure counts or takes a share of.", "",
-        *table_lines(["Quoted figure", "What", "Quoted value", "New value", "Matches", "n of the new figure", thin_header("n of the new figure"), "Source", "Note"], rows)])
-    matches = Counter(r[4] for r in rows)
-    text["quoted_summary"] = stated(f"{len(rows)} lines were listed: {matches['yes']} match, {matches['same finding']} give the same finding on a larger population, "
-                               f"{matches['no']} differ, {matches['not comparable']} have no like-for-like quoted counterpart and {matches['not recounted']} could not be recounted",
-                               rows, f"{REQUIREMENTS} (the quoted figures) and the comparison table below") + (
-        " The new value of each line comes from the file named in the Source column; the quoted values are read from the third section of "
-        f"`{REQUIREMENTS}` (each phrase is searched in that file before it is used).")
-    text["quoted_population"] = (stated(f"The recount covers {len(recs)} completed claims; the quoted figures count the claims known on the day they were written", recs, ds)
-                                 + f" The raw pages were captured on {manifest['raw_data_captured']}.")
-    closed_late = sum(i["closed_at"][:10] > "2026-11-28" for i in closed)
-    text["quoted_late"] = stated(f"{closed_late} of the {len(closed)} closed issues were closed after the day of the quoted counts (2026-11-28)", closed, src_issues)
-
-    # how projected time varies with complexity
-    complexity_lines = trim(section_of(report_text, "How time varies with complexity"))
-    complexity_lines = complexity_lines[next(i for i, ln in enumerate(complexity_lines) if ln.startswith("### ")):]  # drop the report's own intro
-    complexity_lines = add_source_lines(rename_header_cell(complexity_lines, "Thin", f"Thin status (floors {ftext})"),
-                                        f"Source: `{tr}`, section \"How time varies with complexity\", the class table under the heading above.")
-    sample_lines = trim(section_of(report_text, "Sample sizes and thin classes"))
-    measures = (("active hours (complete coverage)", lambda c: c["by_threshold"][0]["active_hours"]["n"]),
-                ("elapsed hours at merge", lambda c: c["elapsed_merge_hours"]["n"]),
-                ("elapsed hours at close", lambda c: c["elapsed_close_hours"]["n"]))
-    few_rows = [[tb.family_label(fam), tb.label(c), name, m(c), status(m(c), floors)]
-                for fam in table["families"] for name, m in measures for c in fam["classes"] if m(c) <= tb.N_ONLY]
-    categories = ["n only", *("thin at " + ", ".join(str(f) for f in floors[i:]) for i in range(len(floors))), "not thin"]
-    ratio_rows = []
-    for fam in table["families"]:
-        by_figure = {}
-        for r in fam["ratios"]:
-            by_figure.setdefault((r["figure"], r["idle_seconds"]), []).append(r)
-        for (figure, idle), members in by_figure.items():
-            tally = Counter(tb.flag(min(r["n"], r["n_lower"]), floors) for r in members)
-            ratio_rows.append([tb.family_label(fam), tb.figure_label(figure, idle), *n_of(members)[:1], *(tally[c] for c in categories), n_of(members)[1]])
-    text["ratio_summary"] = "\n".join([
-        f"Source: `{tj}` (field `ratios` of each class key), summarised by thin status.", "",
-        *table_lines(["Class key", "Figure", "n step ratios", *(f"Count {c}" for c in categories), thin_header("n step ratios")], ratio_rows)])
-    text["n_only"] = str(tb.N_ONLY)
-    text["complexity_table"] = "\n".join(complexity_lines)
-    text["complexity_few"] = "\n".join([
-        f"Source: `{tj}`, the n of each class and measure.", "",
-        *table_lines(["Class key", "Class", "Measure", "n", thin_header("n")], few_rows)]) if few_rows else "No class has so few records."
-    text["complexity_source"] = (f"Source: `{tr}`, section \"How time varies with complexity\", computed from `{tj}`, which is computed from `{ds}`. "
-                                 f"The report is rendered again here from `table.json` and is byte-identical to the stored file; the only change in the copy is that the header of the Thin column names the floors {ftext}. "
-                                 f"n is the number of records behind each figure; a step ratio is thin at a floor when the smaller of its two n is below it.")
-
-    # overhead
-    pool = pooled_overhead(complete, thresholds)
-    pool_rows = []
-    for p in pool:
-        s = p["sums"]
-        row = [p["idle_seconds"], *n_of(complete)[:1], hours_text(s["active"])]
-        row += [f"{hours_text(s[c])} ({pct(s[c], s['active'])} percent)" for c in COMPONENTS]
-        row += [f"{hours_text(s['overhead'])} ({pct(s['overhead'], s['active'])} percent)", f"{hours_text(s['other_idle'])} ({pct(s['other_idle'], s['active'])} percent)", n_of(complete)[1]]
-        pool_rows.append(row)
-    dominant = []
-    for p in pool:
-        s = p["sums"]
-        name = max(COMPONENTS, key=lambda c: s[c])
-        dominant.append(f"idle {p['idle_seconds']} s: {name.replace('_', ' ')} ({pct(s[name], s['active'])} percent of active hours)")
-    text["overhead_dominant"] = stated("; ".join(dominant), complete, ds)
-    text["overhead_population"] = stated(f"the public records whose coverage is complete, which are the sample of every overhead figure: {len(complete)}", complete, ds)
-    spread_rows = []
-    for p in pool:
-        st = p["shares"]
-        sharing = [r for r in complete if active_time.to_seconds(tb.entry(r["active_hours_by_threshold"], p["idle_seconds"])["union_hours"])]
-        if len(sharing) != p["n_shares"]:
-            raise ValueError("the list of records with active hours above zero and its count disagree")
-        spread_rows.append([p["idle_seconds"], *n_of(sharing)[:1], *tb.cells(st), p["above_active"], p["interruption_largest"], n_of(sharing)[1]])
-    class_rows = []
-    for fam in table["families"]:
-        for c in fam["classes"]:
-            for e in c["by_threshold"]:
-                if e["active_hours"]["n"] == 0:
-                    continue
-                n_class = e["active_hours"]["n"]
-
-                def cell(comp, e=e, n_class=n_class):
-                    hrs, shr = e[f"{comp}_hours"], e[f"{comp}_share"]
-                    return "n only" if n_class <= tb.N_ONLY or shr["n"] <= tb.N_ONLY else f"{tb.fmt(hrs['p50'])} ({tb.fmt(shr['p50'])})"
-
-                class_rows.append([tb.family_label(fam), tb.label(c), e["idle_seconds"], n_class, *(cell(comp) for comp in COMPONENTS), status(n_class, floors)])
-    checked, null_span = span_split(recs)
-    ident = identity_check(recs, thresholds)
-    if (len(checked), len(null_span)) != (ident["checked"], ident["null_span"]):
-        raise ValueError("the identity check lists and counts disagree")
-    allow = table["allowance_illustration"]
-    if allow["n"] != len(complete):
-        raise ValueError("the allowance illustration and the complete-coverage records disagree")
-    allow_value = (f"{allow['text']} (at idle {allow['idle_seconds']} s)" if "text" in allow else
-                   f"At idle {allow['idle_seconds']} s, over the records with complete coverage, the medians of the share of active hours are, rounded by the rule stored in policy.json: "
-                   + ", ".join(f"{k.replace('_', ' ')} {v} percent" for k, v in allow["percent"].items()) + ". This is computed, not chosen")
-    text["overhead_pooled"] = "\n".join([
-        f"Source: `{tj}` and `{ds}`, pooled over the public records with complete coverage.", "",
-        *table_lines(["Idle seconds", "n records", "Active hours (sum)", "Human wait (share of active)", "Interruption (share of active)", "Downtime (share of active)",
-                      "Overhead (share of active)", "Other idle time, not overhead (share of active)", thin_header("n records")], pool_rows)])
-    text["overhead_spread"] = "\n".join([
-        f"Source: `{ds}`, one share per public record with complete coverage and active hours above zero.", "",
-        *table_lines(["Idle seconds", "n with active hours above zero", "p25", "p50", "p75", "min", "max", "Records with overhead above active hours",
-                      "Records where interruption is the largest component", thin_header("n with active hours above zero")], spread_rows)])
-    text["overhead_class"] = "\n".join([
-        f"Source: `{tj}`, over the records with complete coverage.", "",
-        *table_lines(["Class key", "Class", "Idle seconds", "n records", "Human wait: p50 hours (p50 share of active hours)",
-                      "Interruption: p50 hours (p50 share)", "Downtime: p50 hours (p50 share)", thin_header("n records")], class_rows)])
-    text["overhead_allowance"] = stated(allow_value, complete, tj)
-    identity_lines = [
-        f"Computed from `{ds}`: for each public record whose `event_span_hours` is not null, the span is compared with active hours plus the four bucket fields (human wait, interruption, downtime, other idle) at each idle threshold, in whole seconds (`to_seconds`).", "",
-        "- " + stated(f"Records checked, which have a stored `event_span_hours`: {len(checked)}", checked, ds),
-        "- " + stated(f"Records with a null `event_span_hours`, not checked: {len(null_span)}", null_span, ds),
-        "- " + stated(f"Records with at least one failure, among the records checked: {ident['failed_records']} of {len(checked)}", checked, ds), "",
-        f"Source: `{ds}`, the records checked above.", "",
-        *table_lines(["Idle seconds", "n records checked", "Records where the sum differs from the span", thin_header("n records checked")],
-                     [[t, v["checked"], v["failed"], status(v["checked"], floors)] for t, v in ident["per_threshold"].items()]),
-    ]
-    if local_recs:
-        l_checked, l_null = span_split(local_recs)
-        l_ident = identity_check(local_recs, thresholds)
-        identity_lines += ["",
-                           "- " + stated(f"Non-public repositories, counts only: records checked: {len(l_checked)}", l_checked, local_src),
-                           "- " + stated(f"Non-public repositories, counts only: records with a null `event_span_hours`, not checked: {len(l_null)}", l_null, local_src),
-                           "- " + stated(f"Non-public repositories, counts only: records with at least one failure, among the records checked: {l_ident['failed_records']} of {len(l_checked)}", l_checked, local_src)]
-    text["identity"] = "\n".join(identity_lines)
-    text["overhead_source"] = (f"Source: `{tj}` and `{tr}` (section \"Overhead on top of working time\"), computed from `{ds}`. "
-                               f"The interruption bound used by the split is {bound} seconds, an illustration of owner value A-4.")
-
-    # sources, thin classes, owner values
-    survey_text = (root / "evidence" / "source-survey.md").read_text(encoding="utf-8")
-    unver = [ln for ln in section_of(survey_text, "UNVERIFIED sources") if ln.startswith("- **")]
-    unver_titles = [re.match(r"- \*\*(.+?)\*\*", ln).group(1) for ln in unver]
-    survey_lines = survey_text.splitlines()
-    cov_start = next(i for i, ln in enumerate(survey_lines) if ln.startswith("| Source |"))
-    cov_table = []
-    for ln in survey_lines[cov_start:]:
-        if not ln.startswith("|"):
-            break
-        cov_table.append(ln)
-    registry_text = (root / "evidence" / "registry-per-claim.md").read_text(encoding="utf-8")
-    label_heading = "Source of the security and data-migration flag (UNVERIFIED)"
-    if label_heading not in registry_text:
-        raise ValueError("registry-per-claim.md lost the UNVERIFIED label heading")
-    text["unverified_sources"] = "\n".join(unverified_bullet(t, non_public, local_src, survey_file, floors) for t in unver_titles)
-    text["unverified_registry"] = f"`evidence/registry-per-claim.md`, section \"{label_heading}\"."
-    text["source_coverage"] = survey_coverage_text(cov_table, recs, non_public, local_src, survey_file, floors)
-    text["thin_classes"] = "\n".join(thin_class_lines(sample_lines, floors, ftext, tr))
-    used_by = {
-        "idle_thresholds_seconds": "active hours, the overhead split, the two-sided table at the line, the identity check",
-        "clock_end": "elapsed hours at merge and at close, and the windows of the wall-clock bound",
-        "range_quantiles": "the p25, p50 and p75 columns of every class table",
-        "sample_floor": "every thin status",
-        "simple_medium_band_hours": "no figure here",
-        "acquisition_retry_bound": "no figure here",
-        "interruption_bound_seconds": "the split of the time over the idle threshold into interruption and human wait",
-        "standard_allowance": "the computed illustration of the allowance",
-        "acceptance_margin": "no figure here (no illustration exists)",
-        "confusion_cap": "no figure here (no illustration exists)",
-        "minimum_evaluable_coverage": "no figure here (no illustration exists)",
-    }
-    owner = []
-    for key, val in policy.items():
-        if isinstance(val, dict) and val.get("owner_value"):
-            ill = val.get("illustration")
-            owner.append([val["id"], key, "none chosen" if ill is None else json.dumps(ill), used_by.get(key, "not classified")])
-    if "O-10" not in requirements:
-        raise ValueError("the cutoff decision O-10 is not named in the requirements")
-    owner.append(["O-10", "the cutoff of the launch rule (not in policy.json)", f"{LINE_HOURS} hours is today's rule, shown as a fact, not proposed", "the two-sided table at the line"])
-    text["owner_values"] = "\n".join(table_lines(["Owner value", POLICY_TABLE_HEADER, "Illustration shown", "Figures that depend on it"], owner))
-    meta = {"snapshot_id": snapshot, "extractor": "findings_figures-2", "dataset": ds, "table": tj, "report": tr,
-            "floors": floors, "thresholds": thresholds, "line_hours": LINE_HOURS, "interruption_bound_seconds": bound, "n_only": tb.N_ONLY,
-            "records_public": len(recs), "records_non_public": len(non_public)}
-    return {"meta": meta, "text": text}
-
-
-def manifest_non_public(manifest):
-    return sum(r["included"] for r in manifest["repositories"] if r["visibility"] != "public")
-
-
-def tb_counts(table):
-    return table["counts"]
-
-
-def hours_text(seconds):
-    return tb.fmt(hours_dec(seconds))
-
-
-# ---- render and check ----
-
-def render(figures, template_text):
-    text = figures["text"]
-    missing = sorted(set(PLACEHOLDER.findall(template_text)) - set(text))
-    if missing:
-        raise ValueError(f"placeholders without a figure: {missing}")
-    body = PLACEHOLDER.sub(lambda m: text[m.group(1)], template_text)
-    body = "\n".join(ln.rstrip() for ln in body.splitlines())
-    return re.sub(r"\n{3,}", "\n\n", body).rstrip("\n") + "\n"
-
-
-def number_tokens(text):
-    return set(NUMBER.findall(text))
-
-
-def strings_of(obj):
-    if isinstance(obj, str):
-        yield obj
-    elif isinstance(obj, dict):
-        for k, v in obj.items():
-            yield from strings_of(k)
-            yield from strings_of(v)
-    elif isinstance(obj, (list, tuple)):
-        for v in obj:
-            yield from strings_of(v)
-    elif isinstance(obj, (int, Decimal)) and not isinstance(obj, bool):
-        yield str(obj)
-
-
-def outside_fences(text):
-    keep, fenced = [], False
-    for ln in text.splitlines():
-        if ln.startswith("```"):
-            fenced = not fenced
-            continue
-        if not fenced:
-            keep.append(ln)
-    return "\n".join(keep)
-
-
-def policy_patterns(meta):
-    """Phrases whose numbers are policy parameters, not figures: the floors, the idle thresholds, the interruption bound,
-    the 16-hour line and the n-only cutoff, each recognised only in its own phrase and only with the values stored in the meta."""
-    def alt(values):
-        return "(?:" + "|".join(sorted({str(v) for v in values}, key=lambda s: (-len(s), s))) + ")"
-
-    def many(a):
-        return rf"{a}(?:(?:, and |, | and ){a})*"
-
-    floors = alt(meta["floors"])
-    idle = alt([*meta.get("thresholds", []), meta.get("interruption_bound_seconds", 7200)])
-    return [re.compile(rf"\bfloors?(?: are)? {many(floors)}\b", re.I), re.compile(rf"\bthin at(?: floor)? {many(floors)}\b", re.I),
-            re.compile(rf"\bidle {idle} s\b", re.I), re.compile(rf"\b{many(idle)} seconds\b"),
-            re.compile(rf"\b{meta.get('line_hours', LINE_HOURS)} hours?\b"), re.compile(rf"\b{meta.get('n_only', tb.N_ONLY)} or less\b")]
-
-
-def figure_tokens(chunk, patterns):
-    """The number tokens of a piece of text that are figures: code spans, dates, times and policy phrases are removed first."""
-    s = TIMESTAMP.sub(" ", re.sub(r"`[^`]*`", " ", chunk))
-    for p in patterns:
-        s = p.sub(" ", s)
-    return LINT_NUMBER.findall(s)
-
-
-def prose_problems(line, number, meta, patterns):
-    """A line outside tables: every figure in it must be followed, in the same line, by its own n, source and thin status."""
-    problems, pos = [], 0
-    for m in ANNOTATION.finditer(line):
-        chunk, pos = line[pos:m.start()], m.end()
-        n, source, floors_seen, seen = int(m.group(1)), m.group(2), m.group(3), m.group(4)
-        if floors_seen != floors_text(meta["floors"]):
-            problems.append(f"line {number}: the floors named in the thin status are not the floors of the policy")
-        if seen != tb.flag(n, meta["floors"]):
-            problems.append(f"line {number}: thin status '{seen}' does not follow from n {n}")
-        if not FILE_LIKE.search(source):
-            problems.append(f"line {number}: the source '{source}' is not a file")
-        for x, y in re.findall(r"(\d+) of (?:the )?(\d+)", re.sub(r"`[^`]*`", " ", chunk)):
-            if int(y) != n:
-                problems.append(f"line {number}: '{x} of {y}' is followed by n {n}, not n {y}")
-    left = figure_tokens(line[pos:], patterns)
-    if left:
-        problems.append(f"line {number}: figure {left[0]} has no n, source and thin status of its own")
-    return problems
-
-
-def table_problems(lines, first, end, meta, patterns):
-    """Rows of a table that hold a figure: the table needs an n column, a Thin status column and a source (a Source column or
-    a ``Source:`` line directly before it), and each such row needs a whole n, a valid thin status that follows from that n
-    (when n columns and Thin columns pair up) and a file as source. A table headed ``Stored as in policy.json`` lists policy
-    values, not figures, and is not checked."""
-    header = split_cells(lines[first])
-    low = [h.lower() for h in header]
-    n_cols = [k for k, h in enumerate(low) if re.match(r"n(\s|$)", h)]
-    thin_cols = [k for k, h in enumerate(low) if h.startswith("thin")]
-    source_cols = [k for k, h in enumerate(low) if h.startswith("source")]
-    before = next((lines[k] for k in range(first - 1, -1, -1) if lines[k].strip()), "")
-    qualified = bool(n_cols and thin_cols and (source_cols or before.startswith("Source:")))
-    problems = []
-    if POLICY_TABLE_HEADER in header:
-        return problems
-    for k in range(first + 2, end):
-        cells, number = split_cells(lines[k]), k + 1
-        tokens = figure_tokens(" | ".join(cells), patterns)
-        if not tokens:
-            continue
-        if not qualified:
-            problems.append(f"line {number}: figure {tokens[0]} in a table row, but the table has no n column, no Thin status column or no source")
-            continue
-        if len(cells) != len(header):
-            problems.append(f"line {number}: the row has {len(cells)} cells, the header {len(header)}")
-            continue
-        for j, c in enumerate(n_cols):
-            if not (cells[c].isdigit() or (j > 0 and cells[c] == "-")):
-                problems.append(f"line {number}: the n cell '{cells[c]}' is not a whole number")
-        for c in thin_cols:
-            if not re.fullmatch(STATUS_PATTERN, cells[c]):
-                problems.append(f"line {number}: the thin status cell '{cells[c]}' is not a status")
-        for c in source_cols:
-            if not FILE_LIKE.search(cells[c]):
-                problems.append(f"line {number}: the source cell '{cells[c]}' is not a file")
-        if len(n_cols) == len(thin_cols):
-            for c, t in zip(n_cols, thin_cols):
-                if cells[c].isdigit() and cells[t] != tb.flag(int(cells[c]), meta["floors"]):
-                    problems.append(f"line {number}: thin status '{cells[t]}' does not follow from n {cells[c]}")
-    return problems
-
-
-def coverage_problems(findings_text, meta):
-    """The coverage lint of T12.AC1 over the whole file, outside code fences.
-
-    Headings are skipped. Every other line, and every table row, that holds a number token other than a date, a time, a
-    policy parameter (floors, idle thresholds, the interruption bound, the 16-hour line, the n-only cutoff in their own
-    phrases) or text in backticks must either carry ``n <k>; source <file>; thin status at the floors ...: <status>`` after
-    the figure in the same line (a figure after the last annotation of a line fails), or be a row of a table with an n column,
-    a Thin status column and a source. The annotation must name the policy floors, a thin status that follows from its n,
-    and a file; an ``x of y`` before it must have y equal to that n. Failing lines are reported by number.
-    """
-    lines, patterns, problems, fenced, i = findings_text.splitlines(), policy_patterns(meta), [], False, 0
-    while i < len(lines):
-        line = lines[i]
-        if line.startswith("```"):
-            fenced = not fenced
-        elif fenced or line.startswith("#"):
-            pass
-        elif line.startswith("|"):
-            end = i
-            while end < len(lines) and lines[end].startswith("|"):
-                end += 1
-            problems += table_problems(lines, i, end, meta, patterns)
-            i = end
-            continue
-        else:
-            problems += prose_problems(line, i + 1, meta, patterns)
-        i += 1
-    return problems
-
-
-def check(findings_text, figures, template_text=None):
-    """Problems found: number tokens of the findings outside fenced blocks that are not in the saved figures, form faults,
-    and the lines that fail the coverage lint (``coverage_problems``)."""
-    problems = []
-    known = set()
-    for s in strings_of(figures):
-        known |= number_tokens(s)
-    for tok in sorted(number_tokens(outside_fences(findings_text)) - known, key=lambda t: (len(t), t)):
-        problems.append(f"number not in the figures output: {tok}")
-    if template_text is not None:
-        stripped = PLACEHOLDER.sub("", template_text)
-        for tok in sorted(number_tokens(outside_fences(stripped))):
-            problems.append(f"number typed in the template: {tok}")
-    if "—" in findings_text:
-        problems.append("an em dash")
-    if any(ln != ln.rstrip() for ln in findings_text.splitlines()):
-        problems.append("trailing spaces")
-    if not findings_text.endswith("\n") or findings_text.endswith("\n\n"):
-        problems.append("the file does not end with exactly one newline")
-    if PLACEHOLDER.search(findings_text):
-        problems.append("an unfilled placeholder")
-    if len(findings_text.encode("utf-8")) >= 1000 * 1024:
-        problems.append("page of 1000 KB or more")
-    problems += coverage_problems(findings_text, figures["meta"])
-    return problems
-
-
-def main(argv):
-    root = Path(__file__).resolve().parents[1]
-    evidence = root / "evidence"
-    if len(argv) < 2 or argv[1] not in ("figures", "render", "check"):
-        sys.exit("usage: findings_figures.py figures|render|check")
-    if argv[1] == "figures":
-        figures = compute(root)
-        (evidence / FIGURES_FILE).write_text(json.dumps(figures, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
-        print(f"figures of snapshot {figures['meta']['snapshot_id']}: {len(figures['text'])} named values written to evidence/{FIGURES_FILE}")
-        return 0
-    figures = json.loads((evidence / FIGURES_FILE).read_text(encoding="utf-8"))
-    template = (Path(__file__).resolve().parent / TEMPLATE).read_text(encoding="utf-8")
-    if argv[1] == "render":
-        (evidence / FINDINGS_FILE).write_text(render(figures, template), encoding="utf-8")
-        print(f"findings written to evidence/{FINDINGS_FILE}")
-        return 0
-    problems = check((evidence / FINDINGS_FILE).read_text(encoding="utf-8"), figures, template)
-    unused = sorted(set(figures["text"]) - set(PLACEHOLDER.findall(template)))
-    print(f"machine check: {len(problems)} problems; {len(unused)} figure values unused by the template" + (f" ({', '.join(unused)})" if unused else ""))
-    for p in problems:
-        print(f"  {p}")
-    return 1 if problems else 0
-
-
-if __name__ == "__main__":
-    sys.exit(main(sys.argv))
diff --git a/.dev/estimation/tools/findings_template.txt b/.dev/estimation/tools/findings_template.txt
deleted file mode 100644
index 6286dd9d7..000000000
--- a/.dev/estimation/tools/findings_template.txt
+++ /dev/null
@@ -1,140 +0,0 @@
-# Findings of the claim-estimate evidence phase
-
-This file reports what the dataset of snapshot `{{snapshot}}` says about how long finished claims took and how the recorded claim estimates relate to that time. It is evidence for Clay, not a decision. Nothing here chooses an owner value: thresholds, floors, the interruption bound and the allowance are shown as illustrations from `policy.json`, side by side.
-
-Every number in this file was written by `.dev/estimation/tools/findings_figures.py` from the snapshot files and the local scout files, and saved in `.dev/estimation/evidence/findings-figures.json`; this text is filled in from that file by the same script, and a machine check fails on any number that the saved figures do not hold.
-
-```text
-uv run python -I .dev/estimation/tools/findings_figures.py figures
-uv run python -I .dev/estimation/tools/findings_figures.py render
-uv run python -I .dev/estimation/tools/findings_figures.py check
-```
-
-## Scope and how to read the figures
-
-- Population: the records of the snapshot, public and non-public. Every class figure in this file uses the public records only. Non-public repositories appear only as counts, listed next with their n.
-{{population}}
-- The raw pages were captured on {{raw_captured}}.
-- The sample of scout and summary files is local to this checkout. It holds only the issues whose claim or creation ran from this checkout, so it is not a sample of all claims.
-- Every figure states n (the number of records behind it), the file or table it was computed from, and its thin status at the illustration floors {{floors}}, in the same sentence or bullet, or in the n, Source and Thin status columns of its table. For a share written as x of y, n is y. For a count of a set of records, and for a figure computed over a set (a median, a sum), n is the size of that set. A figure is "thin at" the floors that its n is below. "not thin" means n reaches all three floors. "n only" means n is {{n_only}} or less, and no quantile is printed for it. The floors are an illustration of owner value O-3 (the sample floor). No single floor is applied.
-- Idle thresholds ({{thresholds}} seconds) are an illustration of owner value O-1 (the idle threshold). Active hours are working time. Elapsed hours are wall-clock time, an upper bound of effort, never effort.
-- p25, p50 and p75 are the quarter point, the median and the three-quarter point of the sorted values, by the nearest-rank rule. UNVERIFIED means that this host could not check the item, with the command tried recorded in the survey. A claim is "completed" when its issue was closed as completed and it carries a claim comment.
-
-Checks that the inputs are the ones the manifest names:
-
-{{integrity}}
-
-## Records with authoritative active hours
-
-Authoritative active hours exist only where session transcripts cover the whole window from the start to the end of the claim. Coverage is complete when the attributed sessions reach from within the smallest idle threshold of the start to within the same threshold of the end. It is partial when sessions cover only some of the window, and unavailable when there are none. Partial and unavailable records keep no active hours; no elapsed time, zero or session lifetime is put in their place. Transcripts exist only for work done on this host and kept on it, so the records with active hours are a recent, host-specific subset and not a random sample of all claims.
-
-{{coverage}}
-
-## Recorded complexity against the scout's first guess
-
-The scout is the first lookup worker of a claim. Its first guess of complexity is written before the accuracy worker writes the recorded word in the summary. Equality between the two is consistent with anchoring on the scout's guess, but it does not prove it: the summary worker reads the scout, and the two may agree because the issue is plainly simple or plainly complex.
-
-{{scout}}
-
-## Recorded estimates against the claim-to-close wall-clock time
-
-An estimate above the wall-clock window cannot be elapsed working time of that window, but only if these assumptions hold. They are assumptions, not findings:
-
-- There was no unrecorded work before the window starts. The first window starts at the claim comment. The third window starts at the earliest known start (claim comment, first commit of a linked pull request or first attributed session event) and so allows for work before the claim.
-- The hours meant elapsed agent working time and not human-equivalent time. If a claim estimate means human-equivalent hours, the comparison is between two different quantities.
-- The end of the window (the close of the issue, or the merge of the last linked pull request) marks the end of the work. Close can lag the work, and an issue can be closed long after its pull request merged.
-- Parallel agents break the bound only for summed agent-hours, never for the union of active time. The wall-clock window is a union, so it is the right bound for the union.
-- The first claim comment holds the estimate. A re-claim or an edit is not followed.
-
-{{wallclock}}
-
-## How recorded estimates cluster
-
-The table shows which hour values were recorded and how often. It shows the clustering only; it does not show why a value was chosen.
-
-{{clusters}}
-
-## Features at the {{line_hours}}-hour line
-
-The {{line_hours}}-hour line is today's launch rule. It is shown as a fact of that rule, not as a proposal. The cutoff is an owner decision (O-10, the cutoff of the launch rule). Only records whose GitHub issue type is Feature are counted as features. The measured side of the two-sided table is the union of active hours at each idle threshold, which exists only for features with complete coverage; where no feature qualifies the table says that it cannot be filled. Elapsed hours are an upper bound of effort and are shown beside it, labelled so, for the features that have both numbers.
-
-{{features}}
-
-## Comparison with the figures the debate advocates quoted
-
-The evidence section (the third section) of the merged requirements quotes figures counted on 2026-11-28 by the debate advocates. Each quoted figure that this snapshot can recount is listed with its new value and whether it matches. A difference is listed and not hidden. {{quoted_summary}}
-
-{{quoted_population}} {{quoted_late}} A larger population explains a larger count. A difference that it cannot explain is a difference of definition or of data, and the Note column names the cause when it is known. The first column is the identifier of the row of the quoted evidence table that the figure comes from (for example E-5 is the row about the scout's guess). The matches column reads: yes (same text), same finding (the counts differ because the population grew, but the statement holds), no (different value), not comparable (the quote and the recount count different things) or not recounted (this step cannot recount it; the reason is given).
-
-{{quoted_table}}
-
-## How projected time varies with complexity
-
-This section gives, for each class, the per-class figures and the step ratios of the class table. {{complexity_source}}
-
-A step ratio is the p50 of a class divided by the p50 of the next-lower complexity class of the same issue type. It is a ratio of two small samples, and it is thin when the smaller of the two n is below a floor. The summary of how many step ratios sit at each thin status:
-
-{{ratio_summary}}
-
-Classes with too few records to say anything about the figure (n of {{n_only}} or less, printed as n only):
-
-{{complexity_few}}
-
-The full per-class figures follow, copied from the report. Each row holds n, the p50 and p75, the lower class with its n, the ratio, and the thin status at the floors {{floors}}.
-
-{{complexity_table}}
-
-## Overhead on top of working time
-
-Overhead is time outside active time. It has three components: waiting for a human reply, interruptions, and downtime between sessions. A fourth bucket, other idle time, is not overhead and is shown only beside it. Overhead is measured separately and never folded into the active-time figures. The standard allowance that a projection would add for it is an owner value (A-5, the standard allowance); this file computes an illustration and does not choose it. {{overhead_source}}
-
-The overhead is measured only on {{overhead_population}} The first table pools them, in whole seconds. A share is the hours of the component divided by the active hours. The result is reported as measured: the shares are above one hundred percent because interruption gaps (gaps longer than the interruption bound) are long next to active time, and it is not smoothed. Largest pooled component: {{overhead_dominant}}
-
-{{overhead_pooled}}
-
-The spread of the overhead share (overhead hours divided by active hours) over single records:
-
-{{overhead_spread}}
-
-Each component per class, as the p50 in hours and, in brackets, the p50 share of active hours (a share of one half means half of the active hours). A class with n of {{n_only}} or less is n only.
-
-{{overhead_class}}
-
-Illustration of the standard allowance (owner value A-5), computed by the rule stored in `policy.json`: {{overhead_allowance}} Both this illustration and the pooled figures above rest on few records.
-
-### Identity check
-
-{{identity}}
-
-### Caveats of the overhead figures
-
-- UNVERIFIED: a line of type user can also be a tool result, so a long wait for a tool is counted as a human wait. The two cannot be told apart without reading message content, which is not allowed.
-- When sessions overlap, a gap in one session that contains an event of another session is counted as a gap between sessions (downtime). So downtime can be overstated and human wait understated for such records.
-- The interruption bound ({{bound_seconds}} seconds) is an illustration of owner value A-4 (the interruption bound). A different bound moves time between interruption and human wait.
-- Only records with complete coverage have overhead figures. They are recent and host-specific, and the overhead share is above one hundred percent in the pooled figures, so the figures say how large the measured overhead was on these records and not what a standard allowance should be.
-
-## UNVERIFIED sources, thin classes and owner values
-
-### UNVERIFIED sources
-
-The source survey (`.dev/estimation/evidence/source-survey.md`) lists these sources as UNVERIFIED, each with the command tried and its output:
-
-{{unverified_sources}}
-
-Also UNVERIFIED: the label names that carry the security and data-migration flag, in {{unverified_registry}} The overhead split rests on the UNVERIFIED assumption about tool results given above. The quoted figures that were not recounted are listed in the comparison table with the reason.
-
-Coverage of the other time sources, copied from the survey (its counts were taken from the snapshot the survey names, which holds the same issues as this one):
-
-{{source_coverage}}
-
-### Classes that are thin at each illustration floor
-
-Source: `table-report.md` of the snapshot, section "Sample sizes and thin classes". Each list names the classes whose n is below the floor, by the n of active hours, of elapsed hours at merge and of elapsed hours at close. Classes named n only have n of {{n_only}} or less.
-
-{{thin_classes}}
-
-### Owner values the figures depend on
-
-None of these is chosen here. Each is read from `policy.json` and shown as an illustration.
-
-{{owner_values}}
diff --git a/.dev/estimation/tools/test_findings_figures.py b/.dev/estimation/tools/test_findings_figures.py
deleted file mode 100644
index 1d0ebb02e..000000000
--- a/.dev/estimation/tools/test_findings_figures.py
+++ /dev/null
@@ -1,323 +0,0 @@
-import json
-from collections import Counter
-from decimal import Decimal
-from pathlib import Path
-
-import pytest
-
-from tools import active_time
-from tools import findings_figures as ff
-from tools import table as tb
-
-ESTIMATION = Path(__file__).resolve().parents[1]
-D = Decimal
-
-
-def rec(word="medium", estimate=2, claim="2026-01-01T00:00:00Z", close="2026-01-01T02:00:00Z", end=None, end_kind="close",
-        start=None, itype="Feature"):
-    """A record with only the fields the counting rules read; estimate None is a range."""
-    return {"record_key": "r", "claim_complexity": word, "claim_estimate_hours": None if estimate is None else D(str(estimate)),
-            "claim_created_at": claim, "closed_at": close, "end_at": end or close, "end_kind": end_kind,
-            "start_at": start or claim, "issue_type": itype}
-
-
-# ---- the wall-clock bound ----
-
-def test_wall_seconds_kinds():
-    r = rec(close="2026-01-01T03:00:00Z", end="2026-01-01T02:00:00Z", end_kind="last-linked-pr-merge", start="2025-12-31T23:00:00Z")
-    assert ff.wall_seconds(r, "close") == 3 * 3600
-    assert ff.wall_seconds(r, "merge") == 2 * 3600
-    assert ff.wall_seconds(r, "start") == 3 * 3600  # 23:00 the day before to 02:00
-    assert ff.wall_seconds(rec(), "merge") is None  # the end is the close, not a merge
-    assert ff.wall_seconds(rec(end_kind="ambiguous-link") | {"end_at": None}, "start") is None
-
-
-def test_estimate_above_window_is_decided_in_whole_seconds():
-    window = 7200
-    cases = {"2": False,          # equal to the window: not above
-             "2.0001": False,     # 7200.36 s, floors to 7200 in whole seconds
-             "2.000278": True,    # 7201.0008 s, 7201 s
-             "3": True}
-    for hours, expected in cases.items():
-        counts, apart = ff.exceed_counts([rec(estimate=hours)], "close")
-        assert counts["all"]["n"] == 1 and apart == {"no_estimate": 0, "no_end": 0, "not_positive": 0}
-        assert (counts["all"]["above"] == 1) is expected, (hours, window)
-
-
-def test_exceed_counts_by_word_twice_and_left_out_records():
-    recs = [rec("simple", 3),                                   # 3 h over a 2 h window: above, not twice
-            rec("simple", 2),                                   # equal: not above
-            rec("complex", 5),                                  # 5 h over 2 h: above and twice (5 > 4)
-            rec("complex", 4),                                  # 4 h over 2 h: above, not twice (4 = 4)
-            rec("medium", None),                                # a range: counted apart
-            rec("medium", 1, close="2026-01-01T00:00:00Z"),     # window of zero seconds: counted apart
-            rec("medium", 1, close="2025-12-31T00:00:00Z")]     # close before the claim: counted apart
-    counts, apart = ff.exceed_counts(recs, "close")
-    assert counts["simple"] == {"n": 2, "above": 1, "twice": 0}
-    assert counts["complex"] == {"n": 2, "above": 2, "twice": 1}
-    assert counts["medium"] == {"n": 0, "above": 0, "twice": 0}
-    assert counts["all"] == {"n": 4, "above": 3, "twice": 1}
-    assert apart == {"no_estimate": 1, "no_end": 0, "not_positive": 2}
-
-
-def test_merge_window_leaves_out_records_without_a_merge_end():
-    merged = rec(estimate=3, end="2026-01-01T01:00:00Z", end_kind="last-linked-pr-merge")
-    counts, apart = ff.exceed_counts([merged, rec(estimate=3)], "merge")
-    assert counts["all"] == {"n": 1, "above": 1, "twice": 1} and apart["no_end"] == 1
-
-
-# ---- clusters and the 16-hour table ----
-
-def test_clusters_count_values_per_word_and_ranges_apart():
-    recs = [rec("medium", "8"), rec("medium", "8.0"), rec("simple", "0.5"), rec("complex", 12), rec("medium", None), rec("weird", 12)]
-    values, ranges = ff.clusters(recs)
-    assert ranges == 1
-    assert list(values) == [D("0.5"), D(8), D(12)]
-    assert values[D(8)] == Counter({"all": 2, "medium": 2})
-    assert values[D(12)] == Counter({"all": 2, "complex": 1, "other": 1})
-    assert ff.plain(D("8.0")) == "8" and ff.plain(D("0.50")) == "0.5" and ff.plain(D(12)) == "12"
-
-
-def test_side_of_the_line_is_whole_seconds():
-    assert ff.side(D(16)) == "under"           # exactly at the line counts as at or under
-    assert ff.side(D("16.0001")) == "under"    # 57600.36 s floors to 57600
-    assert ff.side(D("16.000278")) == "over"   # 57601 s
-    assert ff.side(D("15.9")) == "under"
-
-
-def test_two_sided_table_counts_each_cell_and_skips_missing_numbers():
-    rows = [{"e": 8, "m": 3}, {"e": 8, "m": 20}, {"e": 40, "m": 3}, {"e": 40, "m": 17}, {"e": 16, "m": 16}, {"e": None, "m": 5}, {"e": 8, "m": None}]
-    cells = ff.two_sided(rows, lambda r: None if r["e"] is None else D(r["e"]), lambda r: None if r["m"] is None else D(r["m"]))
-    assert cells == Counter({("under", "under"): 2, ("under", "over"): 1, ("over", "under"): 1, ("over", "over"): 1})
-    assert ff.two_sided([], lambda r: r, lambda r: r) == Counter()
-
-
-# ---- the identity check and overhead sums ----
-
-def sec_hours(s):
-    return active_time.hours(s)
-
-
-def complete(span, union, human, interruption, downtime, other, cap=300):
-    def entry(field, value):
-        return [{"idle_seconds": cap, field: sec_hours(value) if value is not None else None}]
-    return {"record_key": "x", "event_span_hours": None if span is None else sec_hours(span),
-            "active_hours_by_threshold": [{"idle_seconds": cap, "union_hours": sec_hours(union), "summed_hours": sec_hours(union)}],
-            "human_wait_hours_by_threshold": entry("hours", human), "interruption_hours_by_threshold": entry("hours", interruption),
-            "downtime_hours_by_threshold": entry("hours", downtime), "other_idle_hours_by_threshold": entry("hours", other)}
-
-
-def test_identity_check_holds_in_whole_seconds_despite_rounded_hours():
-    # 1111 + 1234 + 2345 + 1311 + 321 = 6322 s; each hours value is rounded to six decimals, the comparison is in seconds
-    good = complete(6322, 1111, 1234, 2345, 1311, 321)
-    off_by_one = complete(6322, 1111, 1234, 2345, 1311, 322)
-    null_span = complete(None, 1, 1, 1, 1, 1)
-    out = ff.identity_check([good, off_by_one, null_span], [300])
-    assert out["records"] == 3 and out["checked"] == 2 and out["null_span"] == 1 and out["failed_records"] == 1
-    assert out["per_threshold"][300] == {"checked": 2, "failed": 1}
-    assert ff.identity_check([good], [300])["failed_records"] == 0
-
-
-def test_identity_check_fails_when_one_bucket_is_dropped():
-    r = complete(6000, 1000, 2000, 1500, 1000, 500)
-    assert ff.identity_check([r], [300])["failed_records"] == 0
-    r["other_idle_hours_by_threshold"] = [{"idle_seconds": 300, "hours": sec_hours(0)}]
-    assert ff.identity_check([r], [300])["failed_records"] == 1
-
-
-def test_pooled_overhead_sums_in_seconds_and_counts_shares_above_one():
-    a = complete(10000, 1000, 2000, 4000, 3000, 0)   # overhead 9000 over active 1000: share 9, interruption largest
-    b = complete(6000, 4000, 1000, 500, 500, 0)      # overhead 2000 over active 4000: share 0.5, human wait largest
-    out = ff.pooled_overhead([a, b], [300])[0]
-    assert out["sums"]["active"] == 5000 and out["sums"]["overhead"] == 11000
-    assert out["sums"]["human_wait"] == 3000 and out["sums"]["interruption"] == 4500 and out["sums"]["downtime"] == 3500
-    assert out["above_active"] == 1 and out["interruption_largest"] == 1 and out["n_shares"] == 2
-    assert out["shares"]["min"] == D("0.5") and out["shares"]["max"] == D(9)
-    assert ff.pct(11000, 5000) == "220.0" and ff.pct(1, 3) == "33.3" and ff.pct(1, 0) == "-"
-
-
-# ---- reading the local sample ----
-
-SCOUT = """# Scout report
-
-- Mode: claim
-- Repo: IronbellyOrg/IronClaude
-
-## Claim
-
-- Issue: #339
-
-### First guesses
-
-- Complexity: Complex: reasons
-- Type: feature
-"""
-
-
-def test_parse_scout_and_summary_and_pairing():
-    sc = ff.parse_scout(SCOUT)
-    assert sc == {"mode": "claim", "issue": 339, "guess": "complex", "marker": False}
-    assert ff.parse_scout(SCOUT.replace("- Mode: claim", "- Mode: create"))["mode"] == "create"
-    assert ff.parse_scout("- Mode: claim\n- Issue: #5\n### First guesses\n\n- Type: bug\n")["guess"] is None
-    assert ff.parse_scout(SCOUT + "\nfile ob-442/T1.txt\n")["marker"] is True
-    sm = ff.parse_summary("- Issue: https://github.com/IronbellyOrg/IronClaude/issues/339\n- Complexity: simple (rubric)\n")
-    assert sm == {"issue": 339, "word": "simple", "marker": False}
-    pairs = ff.pair_up([sc, dict(sc, issue=7, mode="create"), dict(sc, issue=8)], [sm, dict(sm, issue=7), dict(sm, issue=9)])
-    assert pairs == [{"issue": 339, "guess": "complex", "word": "simple", "throwaway": False}]
-
-
-def test_parse_scout_ignores_a_complexity_line_before_the_first_guesses():
-    text = "- Mode: claim\n- Issue: #1\n- Complexity: simple\n### First guesses\n\n- Complexity: medium: x\n"
-    assert ff.parse_scout(text)["guess"] == "medium"
-
-
-# ---- quoted figures, number check and rendering ----
-
-def test_quoted_numbers_are_read_from_the_phrase_and_the_phrase_must_exist():
-    text = "table: complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24); #346 and #394"
-    assert ff.quoted_numbers(text, "complex median 16.2 h (p25 8.7, p75 43.8, max 373.1, n 24)") == [D("16.2"), D("8.7"), D("43.8"), D("373.1"), D(24)]
-    assert ff.quoted_numbers(text, "#346 and #394") == [D(346), D(394)]
-    with pytest.raises(ValueError):
-        ff.quoted_numbers(text, "medium 8.0 h")
-
-
-def test_number_tokens_skip_names_dates_ranges_and_codes():
-    tokens = ff.number_tokens("n 24, 3.5 hours, 1800 s, 5, 10 and 15. Date 2026-11-28, snapshot 4ee616f7a807, owner value O-3, E-10, p25, 16-hour, 3x")
-    assert tokens == {"24", "3.5", "1800", "5", "10", "15"}
-
-
-META = {"floors": [5, 10, 15], "thresholds": [300, 900, 1800], "line_hours": 16, "interruption_bound_seconds": 7200, "n_only": 2}
-ANN = "n 24; source dataset/x/dataset.jsonl; thin status at the floors 5, 10 and 15: not thin."
-
-
-def test_check_reports_a_typed_number_and_form_faults():
-    figures = {"meta": META, "text": {"a": f"Count 24 and share 0.213. {ANN}"}}
-    assert ff.check(f"Count 24 and share 0.213. {ANN}\n", figures) == []
-    assert ff.check(f"Count 25. {ANN}\n", figures) == ["number not in the figures output: 25"]
-    assert ff.check(f"```text\nn 99\n```\nCount 24. {ANN}\n", figures) == []
-    problems = ff.check("a — b \nline\n\n", figures)
-    assert "an em dash" in problems and "trailing spaces" in problems
-    assert "the file does not end with exactly one newline" in problems
-    assert ff.check("{{open}}\n", figures) == ["an unfilled placeholder"]
-    assert ff.check("fine\n", figures, template_text="prose with 7 typed {{a}}\n") == ["number typed in the template: 7"]
-
-
-# ---- the figure constructor and the coverage lint (T12.AC1) ----
-
-def test_fig_takes_a_population_not_a_number_and_states_n_source_and_thin_status():
-    line = ff.fig("Simple or medium features with an estimate over 16 hours: 0 of 8", ["f"] * 8, "dataset/x/dataset.jsonl", [5, 10, 15])
-    assert line == ("Simple or medium features with an estimate over 16 hours: 0 of 8. n 8; source dataset/x/dataset.jsonl; "
-                    "thin status at the floors 5, 10 and 15: thin at 10, 15.")
-    assert ff.n_cells(["a", "b"], [5, 10, 15]) == [2, "n only"] and ff.n_cells({1: 1, 2: 2, 3: 3}, [5, 10, 15]) == [3, "thin at 5, 10, 15"]
-    for bad in (8, 8.0, D(8), "8"):
-        with pytest.raises(TypeError):
-            ff.fig("x", bad, "a.json", [5, 10, 15])
-    with pytest.raises(ValueError):
-        ff.fig("x", [], "not a file; either", [5, 10, 15])
-
-
-def test_a_line_with_a_count_and_no_thin_status_fails_the_lint():
-    assert ff.coverage_problems(f"Records with a window: 7. {ANN}\n", META) == []
-    no_thin = "Records with a window: 7. n 7; source dataset/x/dataset.jsonl.\n"
-    assert ff.coverage_problems(no_thin, META) == ["line 1: figure 7 has no n, source and thin status of its own"]
-    assert ff.coverage_problems("Records with a window: 7.\n", META) == ["line 1: figure 7 has no n, source and thin status of its own"]
-    # a second figure after the last annotation of a line is not covered by it
-    assert ff.coverage_problems(f"First: 7. {ANN} Second: 9.\n", META) == ["line 1: figure 9 has no n, source and thin status of its own"]
-    # an x of y must be followed by the n that is y, and the status must follow from the n
-    assert ff.coverage_problems(f"Share: 7 of 55. {ANN}\n", META) == ["line 1: '7 of 55' is followed by n 24, not n 55"]
-    wrong = ANN.replace("not thin", "thin at 15")
-    assert ff.coverage_problems(f"Count: 7. {wrong}\n", META) == ["line 1: thin status 'thin at 15' does not follow from n 24"]
-    # headings, dates, code spans, fenced blocks and policy phrases need nothing
-    text = ("## Features at the 16-hour line\n\nOn 2026-11-28 `p25 7` at the floors 5, 10 and 15, thin at 10, 15, idle 300 s, "
-            "(300, 900, 1800 seconds), 7200 seconds, 16 hours, n is 2 or less.\n\n```text\nn 99\n```\n")
-    assert ff.coverage_problems(text, META) == []
-    # a policy number outside its own phrase is a figure
-    assert ff.coverage_problems("Idle 13 s and 16 files.\n", META) != []
-
-
-def test_table_rows_with_figures_need_n_thin_status_and_a_source():
-    good = ("Source: `dataset/x/dataset.jsonl`.\n\n| Class | n records | Equal | Thin status (floors 5, 10 and 15) |\n| --- | --- | --- | --- |\n"
-            "| a | 7 | 3 | thin at 10, 15 |\n| b | 30 | 3 | not thin |\n")
-    assert ff.coverage_problems(good, META) == []
-    no_thin = "Source: `a.json`.\n\n| Class | n records | Equal |\n| --- | --- | --- |\n| a | 7 | 3 |\n"
-    assert ff.coverage_problems(no_thin, META)[0].startswith("line 5: figure 7 in a table row")
-    no_source = good.replace("Source: `dataset/x/dataset.jsonl`.\n\n", "")
-    assert len(ff.coverage_problems(no_source, META)) == 2
-    with_column = no_source.replace("| Thin status (floors 5, 10 and 15) |", "| Thin status (floors 5, 10 and 15) | Source |").replace(
-        "| --- | --- | --- | --- |", "| --- | --- | --- | --- | --- |").replace("thin at 10, 15 |", "thin at 10, 15 | a.json |").replace("not thin |", "not thin | b.md |")
-    assert ff.coverage_problems(with_column, META) == []
-    wrong_status = good.replace("| a | 7 | 3 | thin at 10, 15 |", "| a | 7 | 3 | not thin |")
-    assert ff.coverage_problems(wrong_status, META) == ["line 5: thin status 'not thin' does not follow from n 7"]
-    # a row without a figure is left alone, and the policy table is not a figure table
-    assert ff.coverage_problems("| Quoted | n |\n| --- | --- |\n| E-12 | - |\n", META) == []
-    assert ff.coverage_problems("| Owner value | Stored as in policy.json |\n| --- | --- |\n| O-1 | [300, 900] |\n| O-5 | 4 |\n", META) == []
-
-
-def test_the_simple_or_medium_over_16_hours_figure_has_n_8_and_is_thin_at_10_and_15():
-    findings = FINDINGS.read_text(encoding="utf-8") if FINDINGS.is_file() else None
-    if findings is None:
-        pytest.skip("findings not generated yet")
-    lines = [ln for ln in findings.splitlines() if ln.startswith("- Simple or medium features with an estimate over 16 hours")]
-    assert len(lines) == 1
-    assert "of 8 simple and medium features" in lines[0] and " n 8; source dataset/" in lines[0]
-    assert lines[0].endswith("thin status at the floors 5, 10 and 15: thin at 10, 15.")
-
-
-def test_render_fills_placeholders_and_refuses_unknown_ones():
-    figures = {"text": {"a": "one", "b": "x\n\n\n\ny   "}}
-    assert ff.render(figures, "{{a}} and {{b}}\n\n\n") == "one and x\n\ny\n"
-    with pytest.raises(ValueError):
-        ff.render(figures, "{{missing}}")
-
-
-def test_strings_of_walks_text_and_numbers_but_not_booleans():
-    got = list(ff.strings_of({"k": ["a", 5, D("1.5"), True, {"z": "q"}]}))
-    assert got == ["k", "a", "5", "1.5", "z", "q"]
-
-
-def test_section_of_and_trim():
-    text = "## A\n\nx\n\n## B\n\ny\n\n"
-    assert ff.trim(ff.section_of(text, "A")) == ["x"]
-    assert ff.trim(ff.section_of(text, "B")) == ["y"]
-    assert ff.top_folder("a/b/c.py") == "a" and ff.top_folder("README.md") == "(root)"
-
-
-# ---- the committed files agree with each other ----
-
-FINDINGS = ESTIMATION / "evidence" / ff.FINDINGS_FILE
-FIGURES = ESTIMATION / "evidence" / ff.FIGURES_FILE
-TEMPLATE = Path(ff.__file__).resolve().parent / ff.TEMPLATE
-
-
-@pytest.mark.skipif(not (FINDINGS.is_file() and FIGURES.is_file()), reason="findings not generated yet")
-def test_committed_findings_pass_the_machine_check_and_match_the_template():
-    figures = json.loads(FIGURES.read_text(encoding="utf-8"))
-    findings = FINDINGS.read_text(encoding="utf-8")
-    assert ff.check(findings, figures, TEMPLATE.read_text(encoding="utf-8")) == []
-    assert ff.render(figures, TEMPLATE.read_text(encoding="utf-8")) == findings
-    assert "non-public" in findings and "Overhead on top of working time" in findings
-    assert "How projected time varies with complexity" in findings
-
-
-@pytest.mark.skipif(not (FINDINGS.is_file() and FIGURES.is_file()), reason="findings not generated yet")
-def test_rendered_findings_pass_check_with_zero_problems_and_the_coverage_lint():
-    figures = json.loads(FIGURES.read_text(encoding="utf-8"))
-    findings = FINDINGS.read_text(encoding="utf-8")
-    assert ff.coverage_problems(findings, figures["meta"]) == []
-    assert len(ff.check(findings, figures, TEMPLATE.read_text(encoding="utf-8"))) == 0
-    # the lint is not vacuous on the real file: removing the thin status of one figure makes it fail by line number
-    broken = findings.replace("; thin status at the floors 5, 10 and 15: not thin.", ".", 1)
-    assert ff.coverage_problems(broken, figures["meta"])
-
-
-@pytest.mark.skipif(not (ESTIMATION / "local" / ff.SNAPSHOT / "dataset.jsonl").is_file(), reason="local files are not in this checkout")
-def test_saved_figures_equal_a_fresh_computation():
-    fresh = ff.compute(ESTIMATION)
-    saved = json.loads(FIGURES.read_text(encoding="utf-8"))
-    assert json.loads(json.dumps(fresh, ensure_ascii=False)) == saved
-
-
-def test_table_flag_text_is_the_one_the_findings_use():
-    assert ff.status(2, [5, 10, 15]) == tb.flag(2, [5, 10, 15]) == "n only"
-    assert ff.status(7, [5, 10, 15]) == "thin at 10, 15"
-    assert ff.floors_text([5, 10, 15]) == "5, 10 and 15"

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T12.AC1 at=.dev/estimation/evidence/findings.md:94 anchor="states n and the file or table it was computed from, and states its thin status at the illustration floors 5, 10 and 15" chk=y,n,n,n family=ac1-figure-basis fix=add n and "thin status at the floors 5, 10 and 15: <status>" to the figure lines that lack them (generated by `findings_figures.py` and `findings_template.txt`, so edit the generator and re-render) covers="every figure in findings.md states n ... and states its thin status" first=start origin=new: The line "Claim comments that were edited: 1; claims that were claimed again: 1 ... (n 55)" has n but no thin status. Line 142 ("Simple or medium features with an estimate over 16 hours: 0; the largest estimate ... is 12 hours") has neither n nor thin status. Lines 88-90 ("no end of that kind 7" and "2") and line 92 (the 29 of 55 cross-check) also give counts without a thin status.
F2.1 sev=blocking trigger=B2 ac=T12.AC1 at=.dev/estimation/evidence/findings.md:142 anchor=.dev/estimation/evidence/findings.md:137-138 chk=n,y,n,n family=ac1-wrong-n fix=In findings_figures.py:499 call basis() with the simple-plus-medium feature count (2 + 6 = 8), not n_est (19); the line then reads n 8, thin at 10, 15; then re-run figures, render and check first=A2 origin=fix-induced: The line "Simple or medium features with an estimate over 16 hours: 0 ... 12 hours" states n 19 and "not thin", but the figure covers only the simple (n 2) and medium (n 6) features, so its n is 8.
F2.2 sev=blocking trigger=B1 ac=T12.AC1 at=.dev/estimation/evidence/findings.md:581 anchor="states its thin status at the illustration floors 5, 10 and 15" chk=y,n,n,n family=ac1-thin-basis fix=Add n and thin status at the floors 5, 10 and 15 to the count in each of lines 581-583 ("5 files", "1 file", "the 7 non-public snapshot records") and add a thin-status column to the coverage table at 589-594 (figures "3 of 55", "2 of 55", "16 of 55", "41 of 55", "1 of 7", "46 files", "29 of the 46 files", "4 issues"); then fix the template or script and re-render covers="states n and the file or table it was computed from, and states its thin status" first=A1 origin=late: The UNVERIFIED-sources bullets (581-583) and the time-source coverage table (591-594) state counts with no thin status; the table has no thin-status column.
F2.3 sev=blocking trigger=B1 ac=T12.AC1 at=.dev/estimation/evidence/findings.md:167 anchor="states its thin status at the illustration floors 5, 10 and 15" chk=y,n,n,n family=ac1-thin-basis fix=Add the source file and thin status to the sentence at 167, or add a thin-status column to the table at 169-173; also add a thin status after the counts "19 records; 25 public records have no issue type" at 131 covers="states n and the file or table it was computed from, and states its thin status" first=A1 origin=late: The sentence above the one-row-per-feature table gives only "(n 3)". It names no source and no thin status, and the table has no thin-status column. Line 131 also states counts of 19 and 25 with no thin status.
F2.4 sev=blocking trigger=B1 ac=T12.AC1 at=.dev/estimation/evidence/findings.md:15 anchor="states its thin status at the illustration floors 5, 10 and 15" chk=y,n,n,n family=ac1-thin-basis fix=Append n, source and thin status at the floors 5, 10 and 15 to the sentences with counts at 15 (55 and 7), 49 (45, 24, 25 file counts), 193 ("82 lines ... 19 match, 2, 42, 10, 9") and 195 ("55 completed claims", "7 of the 198"), as was done for line 43 and line 565 covers="Every figure in `findings.md` states n and the file or table it was computed from" first=A1 origin=late: These prose sentences state counts as figures with no thin status. Line 15 and the counts in lines 193 and 195 also name no source.
F3.1 sev=blocking trigger=B1 ac=T12.AC1 at=.dev/estimation/evidence/findings.md:485 anchor="states its thin status at the illustration floors 5, 10 and 15" chk=y,n,n,n family=ac1-thin-basis fix=In the generator, add a "Thin status of n" column to each copied class table, computed as `tb.flag(n, floors)` for the class n. Relabel the existing Thin column as the ratio's status (smaller of the two n). Update the sentence at `findings.md:368` to say so, then re-run figures, render and check. covers="Every figure in `findings.md` states n ... and states its thin status" first=A3 origin=new: In the class tables of "How projected time varies with complexity", the Thin column holds the status of the step ratio (smaller of the two n), not of the p50 and p75 printed beside n. That puts a wrong status on printed figures. Ten rows print a p50 and p75 from n of 3 or more but say "n only", which `findings.md:20` defines as n of 2 or less with no quantile printed: 383, 384, 405, 406, 444 (n 4, 4, 6, 6, 8) and 485-489 (n 16, 16, 3, 3, 3; for example `| complex | elapsed hours at merge | 16 | 15.301 | 27.293 | not-complex | 2 | n only | n only |`). Other rows state a ratio status that is not the status of their n. At `findings.md:410`, n 10 says "thin at 10, 15" although n 10 is thin only at 15. The p50 and p75 thin status at the floors 5, 10 and 15 is therefore missing or wrong for these rows. It is the same in the n-only-labelled rows of the second family.

Saved-probe re-check hit locations (may be empty): probe re-run (hit locations of the saved probe):
.dev/estimation/evidence/findings.md:100
.dev/estimation/evidence/findings.md:101
.dev/estimation/evidence/findings.md:102
.dev/estimation/evidence/findings.md:104
.dev/estimation/evidence/findings.md:105
.dev/estimation/evidence/findings.md:107
.dev/estimation/evidence/findings.md:161


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
