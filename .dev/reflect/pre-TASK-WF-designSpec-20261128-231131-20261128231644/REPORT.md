# Reflect report: pre-execution review (UC-1) of the P0 plan for issue 721

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.86          # mean of the two blind-calibrated Tier 2 cards (0.82 and 0.90); the Tier 1 card calibrated at 0.73
citations_total: 179
citations_revalidated: 178
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
finding_counts: {blocking: 9, label_high: 6, medium: 9, note: 1}
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 178`: size of the re-Read sample (at most `citations_total`).
> - `citations_dropped: 2`: drops observed in the sample only. This is the field that gates promotion.
> - `citations_dropped_extrapolated: 2`: population estimate, recording only.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## Summary

The plan is not ready to run as written. Nine findings are Blocking and nine are Medium; the review run is complete and its evidence was re-read (status above), so the plan needs the repairs listed under Recommendations before `/sc:implement` runs it.

- What was reviewed: the 14-task plan `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md` (phase P0, the evidence phase of the design for issue 721) against its spec `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md`.
- How: a Tier 1 grounded pass (calibrated 0.73), then two reviewers on different model classes (analyzer on haiku, qa on opus; the executor class sonnet was excluded), blind calibration of each card (0.82 and 0.90), a two-round debate between two advocates that ended in agreement on all 27 debated points, and an independent invariant probe that found 15 unaddressed risks, 6 of them HIGH.
- The coverage matrix is lexical and cannot judge a spec whose requirements are labelled `FR-n`: 0 labelled ids were parsed, 56 requirement-bearing spans were inferred and quote-checked, and 22 matched by word overlap (0.3929). 35 of the 56 belong to phases P1 to P3, which the plan defers on purpose (`.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:19`). Read in substance, every P0 item is delivered except where a finding below says otherwise.
- The debate did not formally converge: six HIGH invariant findings are open (see Debate outcome), so the merged result is marked partial by the adversarial step, although the diff-point agreement was 27 of 27.

**Citation keys used in the tables below:** `P:N` and `plan:N` = line N of `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md`; `S:N` and `spec:N` = line N of `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md`; `R:N` and `merged-requirements.md:N` = line N of `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`; `qa.md:N` = line N of `~/.claude/skills/sc-implement-protocol/refs/qa.md`. A path written out in full is cited as written.

## Verdict (merged card)

FAIL. The plan cannot be accepted as written: nine findings are Blocking.

| Grade | Count | Findings |
|---|---|---|
| Blocking (Decision) | 4 | M-01, M-05, M-06, M-08 |
| Blocking (Missing) | 5 | M-02, M-03, M-04, M-07, M-09 |
| Medium | 9 | M-10 to M-18 |
| Note | 1 | M-19 |

Total: 19 findings (9 Blocking, 9 Medium, 1 Note). Eight further debated points are not defects or are descriptive only (see Debate outcome and Withdrawn or not required). The debate did not fully converge: 15 invariant probe findings are unaddressed, 6 of them HIGH (see Invariant probe findings and Debate outcome).


## Findings

<!-- Source: base Variant 2 rows 1 to 6, 13 and 14 (M-01, M-02, M-03, M-05, M-06, M-07, M-08, M-09) re-graded per plan change #1; Variant 1 finding 8 (M-04) per plan change #3. Order and numbering follow the task brief. -->

| # | Debate point | Grade | Location (path:line) | What is wrong and the affected action | Evidence (path:line, quoted) | Fix |
|---|---|---|---|---|---|---|
| M-01 | C-001 | Blocking (Decision) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:189` | T1 F1 holds: `git diff` cannot see untracked files, no task stages or commits anything, and HEAD equalled `origin/integration` at review time (44e877319), so the check listed nothing and passes even if a file appears under `src/`. Affected action: the no-`src/` Constraint (FR-66) that Clay's approval rests on has no working check. New: T1's fix (add untracked files, reject anything outside the allowed prefixes) would itself fail on folders that were already untracked before Task 1 (`.dev/brainstorms/20261128-211731-claim-estimate-evidence/`, `.dev/issues/721/`, `.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/`). | plan:189 "`git diff --name-only` against `origin/integration` lists only paths under `.dev/estimation/` and this package"; plan:20 "No file under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/` changes."; orchestrator command output at review time (2026-11-28 23:20 UTC): `git rev-parse` printed 44e877319 for both `HEAD` and `origin/integration`, and `git diff --name-only origin/integration` listed 0 files; `origin/integration` has since moved to 42d9639bb after a fetch by another session (a live case of INV-001 (a)) | In Task 1, save the list from `git ls-files --others --exclude-standard` to the package `artifacts/` before any edit. In Task 14, check `git diff --name-only origin/integration` plus the current `git ls-files --others --exclude-standard`, minus that saved list, and allow only `.dev/estimation/` and the package. The check must cover newly created untracked files as well as tracked changes, and the pre-existing untracked inputs are recorded separately. |
| M-02 | C-002 | Blocking (Missing) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:140-142` | The spec's step-2 test and FR-9 require rebuilding the table twice with identical bytes. The plan's only rebuild-twice test covers the dataset files, and neither Task 10 nor Task 11 rebuilds `table.json` or `table-report.md` twice. Affected action: the distribution table Clay approves with the snapshot can differ from run to run (for example rows in set order) while every acceptance check passes. | spec:202 "Rebuild twice, byte-identical (FR-9)"; merged-requirements.md:540 "gives byte-identical dataset and table files"; plan:94 "produces byte-identical `dataset.jsonl`, `rejects.jsonl` and `manifest.json`" | Add to Task 10 acceptance, and again after the re-run in Task 11: two builds from the same snapshot and registry give byte-identical `table.json` and `table-report.md` (fixed row and key order, Decimal printing, no run timestamp). |
| M-03 | C-003 | Blocking (Missing) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:188-190` | FR-66 requires Clay's approval to name both the snapshot and the proposal version, and the spec records that approval in the pull request and the story file. The proposal has no version, and its closing step does not say where or how Clay records the approval. Plan line 19 already says "approval recorded"; the missing parts are a proposal version and a named place where Clay records the approval. Affected action: the gate that the second planning run waits for (plan:19 "with the approval recorded") cannot be met as FR-66 states it. | merged-requirements.md:615 "the approval names the snapshot and the proposal version"; spec:203 "recorded in the pull request and the story file"; plan:188 "the proposal names the snapshot identifier it was built from"; plan:190 "ends with the exact next step for Clay (approve the snapshot and the proposal, or reply with changes)" | Give `proposal.md` a version line. Make its closing step ask Clay to reply in the pull request (and the story file) naming the snapshot identifier and that version. Add both to the Task 14 acceptance. |
| M-04 | C-004 | Blocking (Missing) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:80 | Required clock-start inputs are not connected to record construction. Affected action: selecting the earliest work event; first-commit timestamps are not acquired, other event sources are survey-only, and attaching transcripts does not recompute the start. | P:125 "Nothing is added to the dataset by this task"; P:115 "the record's start and end"; R:159 requires the earliest claim, watcher, worker or transcript event, with first commit as fallback | Feed available start events into record construction; recompute starts when transcripts attach; acquire the commit fallback; test both paths. The fix must move start resolution after Task 7 and recompute `elapsed_hours` and `pre-claim` (invariant probe INV-004: Task 5 fixes `start_at` before Task 7 builds transcripts, and Task 8 only clips intervals to the existing start). |
| M-05 | C-005 | Blocking (Decision) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:38` | Broken plan check. Task 1's third acceptance line can only be met by the manifest that Task 6 builds. `/sc:implement` reviews each task against citations in that task's own changes, so Task 1 cannot pass its review as written. Affected action: Task 1 completion, which every other task depends on. | plan:38 "A later tool that reads the policy records its SHA-256 in the dataset manifest"; plan:91 "The manifest lists the policy SHA-256"; `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:27` "For each AC of Ti, cite `path:line` in the produced diff"; qa.md:21 "Missing \| AC/instruction not in the diff" | Move this line to Task 6 acceptance as: `manifest.json` holds the SHA-256 of `policy.json`, and the builder refuses to run without it. |
| M-06 | C-006 | Blocking (Decision) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:163` and `:177` | Two acceptance lines fix the thin-evidence floor at 10. That breaks the plan's own Constraint, contradicts Task 10 (where floors are illustration only) and contradicts owner decision O-3, which withdrew exactly the value 10. Affected action: the Task 12 and Task 13 checks require the forbidden choice, and Task 14 copies those thin labels into the proposal that Clay uses to decide O-3 (plan:188). | plan:25 "No value that Clay owns (idle threshold, thin-evidence floor, ...) is chosen"; plan:137 "floors 5, 10 and 15 (illustration only, owner value O-3)"; plan:163 "a figure with n under 10 is labelled thin"; plan:177 "marks every class with n under 10 as thin"; merged-requirements.md:631 "an earlier fixed value of 10 was withdrawn as hard-coded"; spec:87 "Every empty list or null above is a value Clay sets (O-1, O-2, O-3, O-6)" | In both lines, show thin status at the illustration floors 5, 10 and 15, labelled owner value O-3, instead of a single cutoff. |
| M-07 | C-016 | Blocking (Missing) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:91` | FR-6 puts the gap rule and every idle threshold in the dataset header, but the manifest holds only the policy hash. Once Clay sets O-1 and `policy.json` changes, the snapshot no longer carries the thresholds it was built with. Affected action: the dataset header that FR-6 requires before any active time is computed; the snapshot Clay approves cannot show the gap rule and thresholds its active-hour figures were built with. | merged-requirements.md:537 "The dataset header holds the gap rule and every idle threshold before any active time is computed"; plan:91 "The manifest lists the policy SHA-256" | Copy the gap rule and the thresholds into `manifest.json`, and test it. |
| M-08 | C-017 | Blocking (Decision) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:22` | Two calls the plan requires cannot use either form that Constraint plan:22 allows: `gh repo list IronbellyOrg` (plan:56) and `gh api graphql` (plan:67). The final review checks every Constraint, so it may flag Tasks 3 and 4. Affected action: the final review of the plan's Constraints and the acceptance of Tasks 3 and 4, which require these two calls. | plan:22 "every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path)"; plan:56 "`gh repo list IronbellyOrg --limit 200`"; `/home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:311` "a plan `## Constraints` item is violated" | Widen plan:22 to allow `gh repo list IronbellyOrg` and GraphQL queries that name the owner and repository inside the query. |
| M-09 | X-001 | Blocking (Missing) | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:137`, `:148`, `:154` | T1 F2, regraded. Task 10 must add the complex and not-complex rows once the registry exists, but the classifier is created in Task 11, and Task 11 does not list `table.py` among its changes. Following the text, `table.py` gets its own path classifier or imports a module that does not exist yet. FR-11 requires a single path normalizer and a dataset-wide test, and no acceptance line has that test. Spec 3.1 fills the record `subsystems` field from the registry, but nothing rebuilds the records after Task 11, so the snapshot keeps `subsystems: null` next to an existing registry. Affected action: the complex and not-complex n values and per-claim words that Task 14 copies to Clay (plan:188). Two classifiers can disagree on them. | plan:137 "the rows keyed by issue type plus `complex` or `not-complex` are added when `.dev/estimation/subsystems.json` exists"; plan:148 "Create ... `.dev/estimation/tools/classify_paths.py`"; plan:154 "After the registry exists, `.dev/estimation/tools/table.py` is run again"; merged-requirements.md:542 "One path normalizer with the registry's `ignore` list ... a test fails when any path of a dataset pull request is neither mapped, ignored nor listed as unmapped"; spec:65 "`subsystems` (from the registry, or null with no registry)" | Move the registry-row step into Task 11: extend `table.py` to call `classify_paths.py` (the only classifier), re-run `build_dataset.py` so records carry `subsystems`, add the FR-11 dataset-wide test, then re-run the table. |
| M-10 | C-007 | Medium | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:104 | Session attribution identifies an issue number but not the repository. The interval needs a repository-qualified key and the acceptance needs counts per repository. | P:104 "`issue_key`" and "`issue-<N>`"; P:109 "attributed sessions per repository"; S:65 "`<owner>/<repo>#<n>`" | Define repository resolution from the checkout or transcript project path; test two repositories sharing an issue number. |
| M-11 | C-008 | Medium | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:56 | Repository selection relies on searching for a hidden comment marker without testing a known positive. Unverified mechanism, not proof that the search fails. | P:60 excludes repositories without hits; P:61 tests "a cap-reached search, an unreadable repository and a repository with no claims" | Require the search to find a known claim before treating zero hits as zero claims; otherwise inspect comments directly. |
| M-12 | C-009 | Medium | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:123 | Task 9 needs the dataset but depends only on the survey. Numeric order hides the missing dependency. | P:123 "Depends on: Task 3"; P:125 "how many of the issues in the dataset it covers" | Add Task 6 as a dependency and name the snapshot used. |
| M-13 | C-010 | Medium | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:56`, `:67`, `:72`, `:109` | Tasks 3, 4 and 7 write into `<snapshot>/` folders, but the snapshot identifier is a hash of the raw files that Task 4 is still writing, and only Task 6 computes it. The router refuses per-record writes anywhere else and the plan names no other destination, so it never says where these files go before the identifier exists. | plan:56 "It writes `.dev/estimation/dataset/<snapshot>/survey.json`"; plan:67 "stored under `raw/` of the snapshot folder routed by Task 2"; plan:91 "a snapshot identifier equal to the first 12 hexadecimal characters of the SHA-256 of the policy hash joined with the source hashes"; plan:44 "refuses to write a per-record file anywhere else" | State that these tasks write into a provisional folder under the routed root, and that Task 6 renames it to the computed identifier. |
| M-14 | C-011 | Medium | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:115`, `:119` | Task 8 takes the transcript intervals that feed active hours, but no step adds those intervals to the hashed sources in the manifest. Two live builds on different days can therefore give different active hours under the same snapshot identifier, and the identifier Clay approves does not pin those figures. | plan:104 "Output goes under `.dev/estimation/local/` only"; plan:91 manifest lists "the source file hashes"; spec:67 "snapshot id = first 12 hex characters of the SHA-256 of the manifest's policy and source hashes" | Task 7 writes the interval file once under `local/<snapshot>/`, Task 8 reads only that file, and its hash joins the source hashes. |
| M-15 | C-012 | Medium | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:33`, `:36` | `policy.json` fixes the clock end (owner decision O-2) without the `owner_value` marker, while thresholds (O-1) and floors (O-3) are labelled. Every elapsed and active figure uses the merge end only, so Clay gets no figure at the `closedAt` end to decide O-2 with. | plan:33 "the clock-end rule (merge of the last linked pull request, with the close time recorded beside it, close-only issues as their own population)"; spec:87 "a value Clay sets (O-1, O-2, O-3, O-6)"; merged-requirements.md:630 "Which clock end is primary?" | Mark the clock end `"owner_value": true`, with merge as the recommended illustration. Have Task 10 report elapsed hours at both ends. |
| M-16 | C-013 | Medium | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:71` | The read-only check searches the code only for explicit write flags. A paginated REST call written with `-F per_page=100` and no `--method GET` sends POST and still passes, and so does a GraphQL `mutation`. Constraint plan:22 forbids writes. | plan:71 "the test greps `acquire.py` for `-X POST`, `-X PATCH`, `-X PUT`, `-X DELETE`"; `src/superclaude/cli/issue_watch/github.py:155-156` "Every REST path call carries --method GET (gh defaults to POST once parameters are added)" | Require `--method GET` on every `gh api repos/...` call in `visibility.py`, `survey.py` and `acquire.py`, have the test check for it, and check that no GraphQL text contains `mutation`. |
| M-17 | C-015 | Medium | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:70`, `:27` | When the snapshot is committed for the pull request, the end-of-file and trailing-whitespace hooks rewrite files, so stored raw JSON stops matching its `.sha256` file. A raw page over 1000 KB blocks the commit. This repository has already excluded hashed snapshots from these hooks once (issue 501). The plan cannot edit the hook config (plan:20). UNVERIFIED: whether `gh` output ends with a newline, and how large the raw pages are. | `.pre-commit-config.yaml:17-18` "end-of-file-fixer ... # Issue 501: hashed source-input snapshot and verbatim CLI manifests."; `.pre-commit-config.yaml:31` "args: ['--maxkb=1000']"; plan:70 "the `.sha256` files match the stored JSON" | Write every stored file with a final newline and no trailing spaces before hashing it, split pages under 1000 KB, and test both. |
| M-18 | X-002 | Medium | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:20` | The plan places the evidence-phase tests beside the tools, where `make test` does not collect them, while the spec asks for `tests/estimate/` fixtures. This is a departure from the spec that the plan does not list as a decision for Clay. The tests exist and pytest does collect them when the folder is named on the command line (see Notes), so the grade settled at Medium; variant 1's Blocking (Missing) was withdrawn by its advocate. | S:201 "`tests/estimate/` fixtures"; P:21 "`make test` does not collect them"; this card's Notes: "`uv run pytest .dev/estimation/tools -q` collects the tests even though `.dev` is hidden" | List the departure from `tests/estimate/` as a decision for Clay. |
| M-19 | C-018 | Note | `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:189` | The reflect protocol's Wave 5 writes `docs/memory/reflect/deviation-patterns-{slug}.md`, a tracked file under `docs/`. That is a tracked-file change that a list of untracked files cannot cover, so the Task 14 check at plan:189 and the Constraint at plan:20 would flag it. The Task 14 check needs an explicit allowance for that path, or the file must be kept out of the diff. Actual creation of the file was not verified. | `~/.claude/skills/sc-reflect-protocol/SKILL.md:582` "Write docs/memory/reflect/deviation-patterns-{slug}.md <merged>"; plan:189 "`git diff --name-only` against `origin/integration`"; plan:20 "No file under `src/`, `tests/`, `plugins/`, `docs/` or `.claude/` changes." | Add an explicit allowance for `docs/memory/reflect/` in the Task 14 check, or keep that file out of the diff. |


## Invariant probe findings (not debated)

<!-- Source: invariant-probe.md (Round 2.5 fault-finder analysis, opus class, independent of both advocates), plan change #7; cells copied from the probe, columns reordered -->

These 16 findings were not debated by the advocates. 15 are UNADDRESSED (6 HIGH, 9 MEDIUM) and 1 is ADDRESSED (INV-016). Keys: P = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md`; S = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. The orchestrator re-checked these premises before assembly: `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-721/<session>/subagents/` exists with 50 entries (INV-012); R:98 states "the largest pull request has 2831 files" (INV-013); `src/superclaude/skills/ccsession-tag/README.md:240-241` states the default `cleanupPeriodDays` is 30 (INV-002); `git ls-files docs/memory/reflect` lists 18 tracked files, not 19 as the raw entry said (INV-001, form only).

| ID | Category | Severity | Status | Assumption | Evidence |
|----|----------|----------|--------|------------|----------|
| INV-001 | sufficiency_challenge | HIGH | UNADDRESSED | C-001's fix (save the untracked list in Task 1, compare in Task 14) alone makes the P:189 scope check correct. Three falsifiers: (a) a two-dot diff against `origin/integration`, a ref shared by every worktree of the clone, changes after any `git fetch` and adds upstream `src/` or `docs/` changes (false FAIL); (b) an untracked list cannot see a modified tracked file, so reflect's Wave 5 write to the tracked `docs/memory/reflect/deviation-patterns-{slug}.md` still fails P:189, which refutes the Round 2 premise that the baseline also covers C-018; (c) `.claude/*` is gitignored except the tracked `.claude/settings.json`, so new files under `.claude/` are invisible to the diff and to the untracked list, and the check's `.claude/` prong can fire only for a change to `settings.json` | P:189 "`git diff --name-only` against `origin/integration`"; `consensus-after-round2.md:9` "save the pre-existing untracked list in Task 1"; `round2-advocate-2.md:20` "A baseline of pre-existing changes ... also covers this case"; `~/.claude/skills/sc-reflect-protocol/SKILL.md:582` "Write docs/memory/reflect/deviation-patterns-{slug}.md <merged>"; `.gitignore:127-128` ".claude/*" ... "!.claude/settings.json" |
| INV-002 | sufficiency_challenge | HIGH | UNADDRESSED | C-002's fix (rebuild-twice, byte-identical test for the table) makes FR-9 hold. Falsifier: active-hour rows come from a live scan of `~/.claude/projects` that is neither stored under `raw/` nor hashed, and Claude Code deletes transcripts after `cleanupPeriodDays`; a fixture test passes twice, yet rebuilding the approved snapshot after retention gives different (null) active hours, so C-011 (graded Medium) is a precondition of a Blocking fix | R:540 "from the same stored query text, raw JSON and policies"; P:91 hash inputs are policy and source hashes; P:104 "scans `~/.claude/projects/*/*.jsonl`"; `src/superclaude/skills/ccsession-tag/README.md:240-241` "deletes a conversation ... last changed more than `cleanupPeriodDays` days ago. The default is 30" |
| INV-003 | sufficiency_challenge | HIGH | UNADDRESSED | A proposal version line plus a recording place (C-003) lets the approval name what Clay approved. Falsifier: the approval names a snapshot identifier that does not change when the files under it change (INV-010), and no task forbids editing `proposal.md` after approval without a new version, so "snapshot X, proposal v1" can match two different tables | R:615 "the approval names the snapshot and the proposal version"; P:91 identifier from "the policy hash joined with the source hashes"; P:188 "names the snapshot identifier it was built from" |
| INV-004 | sufficiency_challenge | HIGH | UNADDRESSED | Acquiring first commits and wiring watcher, worker and transcript events (C-004) lets Task 5 set the earliest-event start. Falsifier: Task 5 fixes `start_at` before Task 7 builds transcripts and Task 8 only clips intervals to the existing start, so a transcript start can never become the start; the fix must move start resolution after Task 7 and recompute `elapsed_hours` and `pre-claim` | R:159; P:80 (Task 5 sets the start); P:102 Task 7 "Depends on: Task 2" and runs after Task 5; P:115 "between the record's start and end" |
| INV-005 | sufficiency_challenge | MEDIUM | UNADDRESSED | Moving P:38's check to Task 6 makes "the policy is fixed before any record is computed" checkable. Falsifier: the manifest records whatever `policy.json` holds at build time and no task saves the Task 1 hash, so an edit between Task 1 and the Task 6 or Task 8 build passes; a hash present is not proof of order | P:38; P:91 "The manifest lists the policy SHA-256"; P:115 "extend `.dev/estimation/tools/build_dataset.py` to call it"; R:537 "before any active time is computed" |
| INV-006 | sufficiency_challenge | MEDIUM | UNADDRESSED | Removing "n under 10" from P:163 and P:177 (C-006) removes the chosen floor. Falsifier: P:160 ("every thin class") and P:184 ("thin classes") still need a floor, and with the floor unset every class is thin; unless "thin" is defined per illustrative floor 5, 10 and 15 (as P:137 does) in all four places, either every class is listed or the list cannot be checked | P:160; P:184; P:137; R:165 "While the floor is unset, every class is thin." |
| INV-007 | sufficiency_challenge | MEDIUM | UNADDRESSED | Copying the gap rule and thresholds into the manifest header (C-016) satisfies FR-6. Falsifier: Task 6 writes the header and Task 8 later adds active hours; no acceptance line checks that each record's `idle_seconds` set equals the header list | R:537; P:119 "carry `active_hours_by_threshold` with the three policy thresholds"; S:65 "`active_hours_by_threshold` (list of `idle_seconds` ...)" |
| INV-008 | sufficiency_challenge | MEDIUM | UNADDRESSED | Rewording Constraint P:22 to admit `gh repo list IronbellyOrg` and `gh api graphql` (C-017) settles the constraint. Falsifier: the only repository-argument grep covers `visibility.py`; `survey.py` and `acquire.py` get none, and P:71's write grep misses GraphQL `mutation` and REST calls without `--method GET`; C-013 (Medium) is a precondition | P:22; P:48; P:71; `src/superclaude/cli/issue_watch/github.py:155-156` "gh defaults to POST once parameters are added" |
| INV-009 | sufficiency_challenge | MEDIUM | UNADDRESSED | Filling `subsystems` and adding the FR-11 dataset-wide test (X-001) gives correct `complex` and `not-complex` rows. Falsifier: the structural rule also needs "a security or data-migration flag", and no task defines or acquires one, so the rows Task 14 copies to Clay are entry-count-only while labelled as the structural rule | P:148 "complex when two or more entries or a security or data-migration flag"; P:67 "type and labels"; R:316 |
| INV-010 | state_variables | HIGH | UNADDRESSED | The snapshot identifier names one immutable set of files from Task 6 to Task 14. It hashes only the policy and the raw sources, while Task 8 adds active hours to the records, Task 11 re-runs `table.py` into the same folder, and X-001's fix re-runs the build to fill `subsystems` from a registry whose hash is not an input; one identifier then names at least three different `dataset.jsonl` or `table.json` contents and each rebuild-twice test still passes | P:91; S:67 "snapshot id = first 12 hex characters of the SHA-256 of the manifest's policy and source hashes"; P:119; P:154; R:173 "Published snapshots are immutable" |
| INV-011 | guard_conditions | MEDIUM | UNADDRESSED | The in-scope population is non-empty. P:60 makes scope depend only on the claim-marker search returning a hit; if the search misses the HTML-comment marker (C-008), IronClaude drops out of scope and every later acceptance line passes vacuously (included plus excluded is 0 = 0); no check fails on an empty or unexpectedly small population | P:60; P:84; P:152; P:165; R:82 "87 issues carry a claim comment" |
| INV-012 | collection_boundaries | HIGH | UNADDRESSED | `~/.claude/projects/*/*.jsonl` reaches every session's events. Subagent transcripts sit one level deeper, in `<project>/<session>/subagents/agent-*.jsonl`; while a subagent works the main session shows gaps above T, so union active hours are undercounted, summed agent-hours omit all subagent time, and coverage can still read `complete` | P:104; P:115 "Coverage is `complete` only when attributed sessions span the start-to-end window"; Glob of the project folder of this worktree: 1 top-level transcript and a `subagents/` folder with 50 entries |
| INV-013 | collection_boundaries | MEDIUM | UNADDRESSED | Paginating `pulls/<n>/files` yields the full file list. GitHub caps that endpoint at 3000 files and pagination then ends normally, so a page-link check sees no truncation; the largest linked pull request already has 2831 files and the only test is 250 files; detection needs a compare against the pull request's changed-file count, which the plan does not name | P:67; P:70 "a pull request with 250 files yields all 250 paths"; R:98 "the largest pull request has 2831 files"; https://docs.github.com/en/rest/pulls/pulls "Responses include a maximum of 3000 files" |
| INV-014 | interaction_effects | MEDIUM | UNADDRESSED | The C-012 fix (mark the clock end as owner value O-2) stays local to Task 1. P:36 says owner values the plan does not choose appear as nulls with `"owner_value": true`; read literally, the fix nulls the clock-end rule Task 5 needs, and the same reading nulls the O-1 thresholds Tasks 8 and 10 iterate over | P:36 "holds no null except the owner values that the plan does not choose, which are present as explicit `"owner_value": true` markers"; P:33; P:80; P:115 |
| INV-015 | count_divergence | MEDIUM | UNADDRESSED | The floor of 10 (C-006) is the only owner value an acceptance line hard-codes. P:67 fixes a retry bound of three and P:70 makes it an acceptance line, while O-18 gives the retry bound to Clay and P:25 says no Clay value is chosen; the value changes no figure Clay sees | P:67 "a plan default of three attempts, labelled owner decision O-18"; P:70 "a retry bound of three is enforced"; R:646; P:25 |
| INV-016 | count_divergence | LOW | ADDRESSED | The counts the plan and consensus state match their sources. Checked: 14 tasks; O-1 to O-21 plus the two decisions S:227 to S:230 adds, as P:184 says; 300, 900 and 1800 seconds equal 5, 15 and 30 minutes; the consensus tally 9 + 9 + 1 + 8 = 27; round 1 agreement 20 of 27; the cards' cited lines point at the quoted text | P:184 "O-1 to O-21 ... and the two added by section 10 of ./source.md"; S:227 "This design adds two"; R:629 "the research example is 5, 15 and 30 minutes" |


## Debate outcome

<!-- Source: consensus-after-round2.md (27 debated points, final grades), plan change #6; the "Card row" column maps each point to this card -->

Both advocates (variant 1: haiku class; variant 2: opus class) ended Round 2 in agreement on all 27 debated points (round 1: 20 of 27; round 2 settled the other 7). Agreement is measured on the grade class (Blocking / Medium / Note / not a defect); the limb of a Blocking grade is shown where the advocates agreed on it.

| Point | Topic | Agreed final grade | Notes | Card row |
|---|---|---|---|---|
| S-001 | size and grade mix of the cards | not a defect | | Withdrawn or not required |
| S-002 | closing statement | Note | variant 2 has no overall verdict (form) | Verdict |
| C-001 | Task 14 `git diff --name-only` cannot see untracked files (P:189) | Blocking (Decision) | fix: save the pre-existing untracked list in Task 1, compare against it in Task 14 | M-01 |
| C-002 | no byte-identical rebuild test for the table (S:202, R:540) | Blocking (Missing) | both cards | M-02 |
| C-003 | recording the owner's approval (S:203, R:615) | Blocking (Missing), narrowed | missing: a proposal version line and where Clay records approval; P:19 already says "approval recorded" | M-03 |
| C-004 | first-commit start has no acquisition (P:67, P:115, P:125; R:159) | Blocking (Missing) | only variant 1 raised it; variant 2's advocate conceded | M-04 |
| C-005 | Task 1 acceptance (P:38) needs the Task 6 manifest | Blocking (Decision) | only variant 2 raised it; variant 1's advocate conceded | M-05 |
| C-006 | thin floor 10 in Tasks 12 and 13 (P:163, P:177) against P:25 and O-3 | Blocking (Decision) | | M-06 |
| C-007 | repository identity in session attribution | Medium | | M-10 |
| C-008 | recall of the claim-marker search | Medium | | M-11 |
| C-009 | Task 9 dependency | Medium | no run-time effect under the current executor (it ignores dependency lines) | M-12 |
| C-010 | snapshot folder before the identifier exists | Medium | | M-13 |
| C-011 | transcript intervals not pinned by the snapshot hash | Medium | | M-14 |
| C-012 | clock end (O-2) not marked as an owner value | Medium | | M-15 |
| C-013 | read-only grep misses `--method GET` and `mutation` | Medium | | M-16 |
| C-014 | edit history fetched but not read | not a defect | R:169 requires paging edits; R:159 says the last edit is right | Withdrawn or not required |
| C-015 | pre-commit hooks versus stored raw JSON | Medium | partly UNVERIFIED | M-17 |
| C-016 | gap rule and thresholds not in the manifest header (R:537) | Blocking (Missing) | variant 2's advocate moved from Medium at 65 percent confidence | M-07 |
| C-017 | Constraint P:22 against `gh repo list` and `gh api graphql` | Blocking (Decision) | both advocates moved from Medium; final review rule `qa.md:311` | M-08 |
| C-018 | reflect's own write to a tracked `docs/` file | Note | | M-19 |
| C-019 | walk of the coverage matrix | not a defect | | Withdrawn or not required |
| X-001 | producer of `complex` or `not-complex` table rows | Blocking (Missing) | `subsystems` never filled; no FR-11 dataset-wide test | M-09 |
| X-002 | test destination `tests/estimate/` against `.dev/estimation/tools/` | Medium | variant 1's Blocking withdrawn; pytest collects the path | M-18 |
| X-003 | no resume in Task 4 | not a defect | | Withdrawn or not required |
| A-001 | `merged-requirements.md` binds the plan | QUALIFY | binds where the spec cites it | none (assumption point) |
| A-002 | spec build table binds the P0 plan | QUALIFY | | none (assumption point) |
| A-003 | executor runs tasks in order, reviews each against its own diff | ACCEPT | | none (assumption point) |

Counts: 9 Blocking (C-001, C-002, C-003, C-004, C-005, C-006, C-016, C-017, X-001), 9 Medium (C-007 to C-013, C-015, X-002), 1 Note (C-018), 8 not a defect or form-only.

Convergence status: BLOCKED_BY_INVARIANTS. The advocates agree on all 27 points, but 6 HIGH invariant probe findings are unaddressed: INV-001, INV-002, INV-003, INV-004, INV-010 and INV-012 (see Invariant probe findings). Round 3 was not run because the depth is standard.


## Withdrawn or not required

<!-- Source: refactor-plan.md "Changes NOT Being Made" and plan change #2; consensus-after-round2.md; Variant 1 confirmed T1 F5 -->

None of these four points appears in Findings.

| Point | Topic | Disposition | Reason |
|---|---|---|---|
| C-014 | edit history fetched (`userContentEdits`) but not read; base card row 11 | Withdrawn, not a defect | Withdrawn in round 2 by its own advocate (75 percent confidence). R:169 requires paging through edits, and R:159 says the last edit holds the hours text, so fetching the history is required and reading the last edit is correct. |
| X-003 | no resume in Task 4 (confirmed T1 F5) | Not a defect | R:169 and R:541 require bounded retries and an abort of publication on a truncated enumeration; resume support is not required. |
| C-019 | walk of the coverage matrix | Not a defect | Settled as not a defect in round 2. The matrix points that matter are kept in the Coverage verdict section. |
| S-001 | size and grade mix of the cards | Not a defect | Descriptive only; it changes no finding and no number of findings. |


## Confirmed T1 findings

<!-- Source: base Variant 2 "Confirmed T1 findings" updated with Variant 1's dispositions and consensus-after-round2.md, plan change #8 -->

Final dispositions of the eight findings of the first-pass review (T1), after the debate.

- F1: Blocking (Decision); see M-01. The scope check cannot see untracked files. T1's suggested fix would itself fail on folders that were already untracked before Task 1.
- F2: Blocking (Missing); see M-09 (regraded from Medium). It conflicts with FR-11's single-normalizer rule (merged-requirements.md:542) and with the `subsystems` field rule (spec:65).
- F3: Medium; see M-10. Also, the rule "`cwd` ends in `issue-<N>`" (plan:104) misses sessions started in a subfolder of the worktree; the branch rule covers only part of that gap.
- F4: Medium; see M-11. Also, the marker text tokenizes into words that appear wherever the `/sc:issue claim` command is mentioned, so search may also return false positives (UNVERIFIED).
- F5: not a defect (X-003). Resume is not required by R:169 or R:541. The abort itself is required (merged-requirements.md:541 "A truncated enumeration fails publication"); only resume was missing, and it is not required.
- F6: Medium; see M-18 (X-002). Variant 1's Blocking (Missing) was withdrawn: the tests exist and are collected.
- F7: Medium; see M-12 (C-009). Running in number order hides it; a run ordered by dependencies, or a parallel run, would reach Task 9 before the dataset exists. Round 2 found no run-time effect under the current executor, which ignores dependency lines.
- F8: Note; see M-19 (C-018). The reflect protocol instructs a documentation-tree write excluded by the plan's scope check; actual creation was not verified.


## Coverage verdict

<!-- Source: base Variant 2 "Coverage verdict" (kept), with the INF-037, INF-003 and INF-038 lines corrected per plan change #9 and row references remapped to the M-numbers of this card; Variant 1's coverage verdict agrees on INF-009, INF-013, INF-035, INF-053, INF-054 and INF-055 -->

- INF-009 (P0, unmapped): delivered. plan:21 "Tools are stdlib-only Python 3.10".
- INF-013 (P0, unmapped): delivered. plan:137 "The table holds no issue number and no stored `thin` field"; checked at plan:141.
- INF-035 (P0, unmapped): delivered across Tasks 4 to 8 (plan:67, :80, :91, :104, :115), with live runs at plan:72 and :96.
- INF-037 (P0, unmapped): only partly delivered, so I disagree with T1's "covered in substance". The dataset rebuild-twice test is at plan:94 and the UNVERIFIED lists at plan:129 and :160, but the table rebuild-twice test is absent (Blocking, M-02).
- INF-053 (P0, unmapped): delivered. plan:184 "the two added by section 10 of ./source.md".
- INF-054 (P0, unmapped): delivered. Same line, plan:184.
- INF-055 (P0, unmapped): delivered. plan:56 covers the Complexity field fill (recorded VERIFIED or UNVERIFIED), and plan:109 covers transcript retention and attribution figures.
- INF-032 (P3, unmapped): a P0 version is delivered for arm 0 only. plan:176 "print `draft: no verdict` and exit without a pass or fail".
- INF-001 (P0, matched): stated at plan:20, but its only check, at plan:189, cannot see new files (Blocking, M-01).
- INF-003 and INF-038 (P0, matched): only partly delivered. plan:184 and :190 prepare the decision, but the missing items are the proposal version and the place where Clay records the approval (Blocking, M-03); plan:19 already says "approval recorded".
- INF-006 (P3, matched): not delivered; plan:184 only describes it, and plan:19 defers it.
- INF-030, INF-042 and INF-045 (P1, matched): not delivered; plan:19 defers them, and the matches are word overlaps.
- INF-039 (P1, matched): only the registry draft is delivered (plan:148). The lookup script, filter, `refs/estimate.md` and empty table are deferred (plan:19).
- INF-043 (P2, matched): not delivered. plan:160 gives only a preview of the FR-53 16-hour table, for features only.
- INF-044 (P3, matched): not delivered. plan:173 computes only arm 0.
- INF-048 (P1, matched): not delivered. plan:184 only asks Clay to confirm DD-3.


## Grounding Gaps

The evidence validator re-read 178 of the 179 distinct citations and dropped 2. Both are removed from the findings below and restated within what the evidence supports. This section is the record of the drops; there is no `grounding-gaps.yaml` (these are dropped citations, not unclassifiable findings), so `needs_human_decision` stays false.

### Gap G-01

- **Hunk ref:** M-01 evidence cell, the first version cited the ref files of the main checkout (`refs/heads/clayphi/issue-721` and `refs/remotes/origin/integration`) as both reading 44e87731900b
- **Evidence missing:** the loose ref `refs/remotes/origin/integration` was moved to 42d9639bb by a fetch from another session before validation, so the cited ref no longer reads 44e8773; this worktree's `git rev-parse origin/integration` printed 42d9639bb when re-checked.
- **Why not classifiable:** the claim "HEAD equals `origin/integration`" was true at review time and stale at validation time.
- **Next evidence needed:** none; M-01 now rests on the recorded command output at review time (both refs 44e877319, tracked diff 0 files) and notes the move, which is itself a live case of invariant finding INV-001 (a).

### Gap G-02

- **Hunk ref:** INV-001 (c), the citation `.gitignore:127` ".claude/*"
- **Evidence missing:** line 127 supports that `.claude/*` is ignored, but not that the `.claude/` prong "can never fire": line 128 is `!.claude/settings.json`, so that tracked file can change and show in `git diff`.
- **Why not classifiable:** the claim was stronger than its quote.
- **Next evidence needed:** none; the claim is restated as "new files under `.claude/` are invisible; the prong fires only for a change to `settings.json`" with the citation `.gitignore:127-128`.

## Inferred requirements (Pass 2)

56 rows, each quote re-checked against its cited spec line by `artifacts/tools/coverage_match.py` (none dropped at emission). Match rule: case-folded content-word containment of at least 0.6 against one plan item (a `## Task` block or the `## Constraints` block). Scope P0 = delivered in this plan; P1 to P3 = deferred phases.

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Nothing under `src/` is built before Clay approves the evidence and this design (FR-66) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:14 | matched Constraints (0.7778), scope P0 |
| INF-002 | The dataset snapshot, per-class distributions with n, the thin-class list, the coverage report, a back-test design and a proposal for Clay | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:22 | matched Constraints (0.6154), scope P0 |
| INF-003 | Clay's written approval of the snapshot and the proposal (FR-66) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:22 | matched Constraints (1.0), scope P0 |
| INF-004 | New lines in the summary that no rule reads: breakdown, class line, basis; the estimate agent, filter, lookup script, registry, definitions file, table; the CLI that rebuilds data | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:23 | unmapped (best Constraints 0.4286), scope P1 |
| INF-005 | One commit after #772 merges: new definitions become launch inputs, the guess leaves the accuracy worker, the cutoff decision, every restated copy, tests | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:24 | unmapped (best Task 11 0.2353), scope P2 |
| INF-006 | A class-based arm replaces the breakdown Total as headline only if the pre-registered acceptance rule passes | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:25 | matched Task 14 (0.6667), scope P3 |
| INF-007 | executing P1 starts only after the P0 approval is on record | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:27 | matched Constraints (0.6667), scope P0 |
| INF-008 | so everything a claim runs is a stdlib-only script in the skill folder | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:55 | unmapped (best Constraints 0.2857), scope P1 |
| INF-009 | the installed scripts are stdlib-only and the package supports Python 3.10 (`pyproject.toml:16`) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:59 | unmapped (best Constraints 0.4545), scope P0 |
| INF-010 | One line of `dataset.jsonl` per issue, keys in a fixed order, no key omitted, null for unknown (FR-1, FR-7) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:63 | matched Task 5 (0.6429), scope P0 |
| INF-011 | keys sorted by a fixed list, numbers printed with `repr` of a `Decimal`, no timestamps of the run in any file | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:67 | matched Task 6 (0.6364), scope P0 |
| INF-012 | Raw `gh` JSON is stored under `raw/` with a `.sha256` beside each file, and the query text under `manifest.json` | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:67 | matched Task 4 (1.0), scope P0 |
| INF-013 | No issue number appears (FR-14). There is no stored `thin` field: thin is computed from the floor at lookup (FR-23). | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:87 | unmapped (best Constraints 0.5833), scope P0 |
| INF-014 | a restating path counts 0 only when the change also touches a listed source, else 1 (FR-28) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:98 | matched Task 11 (0.75), scope P0 |
| INF-015 | a repository without the file gets today's behaviour (FR-30) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:98 | unmapped (best Constraints 0.4286), scope P1 |
| INF-016 | A test reads this block and the table header and fails when `definitions_sha256` or `registry_sha256` differ (FR-67). | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:109 | unmapped (best Task 11 0.4167), scope P1 |
| INF-017 | The headline line is always `- Effort estimate: <number> hours` (FR-15) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:122 | unmapped (best Task 5 0.5556), scope P1 |
| INF-018 | `<id>` is the registry entry name assigned by the script, never by the worker (FR-29). | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:124 | unmapped (best Constraints 0.4), scope P1 |
| INF-019 | non-zero exit only for a bad invocation (every data problem is a result, not a crash, FR-25) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:128 | unmapped (best Task 3 0.3636), scope P1 |
| INF-020 | `apply` is the only writer of the new lines, so the line-ownership table of section 3.5 is enforced in one place and tested in one place (FR-26). | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:138 | unmapped (best Task 5 0.3333), scope P1 |
| INF-021 | tools `Read, Grep, Glob, Write`, no `Bash` (FR-42) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:144 | unmapped (best Constraints 0.5), scope P1 |
| INF-022 | drop whole every comment that carries `<!-- sc:issue:claim -->` or `<!-- sc:issue:accuracy-check -->` | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:152 | unmapped (best Task 5 0.5556), scope P1 |
| INF-023 | A `PreToolUse` command hook declared in the agent's own frontmatter | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:161 | unmapped (best Constraints 0.4286), scope P1 |
| INF-024 | The allowlist is built from the run identifier and the repository root: the run's own `input.md`, the definitions file, and the code roots outside `.dev/` and `.claude/`. No wildcard (FR-43). | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:163 | unmapped (best Constraints 0.4211), scope P1 |
| INF-025 | Nothing deletes another run's files (FR-43); the orchestrator publishes an output only when its run id matches the one it spawned. | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:171 | unmapped (best Constraints 0.3077), scope P1 |
| INF-026 | After the accuracy job: step 4b, run filter, spawn the estimate agent (failure never stops the claim) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:177 | unmapped (best Constraints 0.4615), scope P1 |
| INF-027 | keep it between step 2 and the plan-boundary step; keep every pinned sentence | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:178 | unmapped (best Task 7 0.375), scope P1 |
| INF-028 | pins the Wave 5 step 3 sentences and their order; P1 must leave it unedited (FR-46) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:189 | unmapped (best Constraints 0.5), scope P1 |
| INF-029 | every restated copy of the 16-hour rule, in the one switch commit | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:186 | unmapped (best Constraints 0.2857), scope P2 |
| INF-030 | `superclaude estimate collect` copies these into `.dev/estimation/shadow/<owner>-<repo>-<n>-<run-id>.json` | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:193 | matched Constraints (0.75), scope P1 |
| INF-031 | The pre-registration file (`preregistration.json`) names: the sample rule, exclusions, thresholds, arms, measures, margin M, confusion cap, minimum evaluable coverage and primary T | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:195 | matched Task 13 (1.0), scope P0 |
| INF-032 | `backtest` refuses to run when it is missing or any acceptance field is empty (FR-54). | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:195 | unmapped (best Constraints 0.4444), scope P3 |
| INF-033 | Replay runs in a `git archive <claim commit>` export under a temporary directory with `--until=<claim time>` on any `git log` | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:195 | unmapped (best Task 14 0.3333), scope P3 |
| INF-034 | Replay is the secondary evaluation; prospective records are primary (O-8). | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:195 | matched Task 13 (0.8571), scope P0 |
| INF-035 | dataset builder (adapters for issues, PRs, claim comments, transcripts), clock, active time at the thresholds, rejects ledger; run it on the IronbellyOrg repositories | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:201 | unmapped (best Constraints 0.4706), scope P0 |
| INF-036 | Distribution table with n, thin list, source coverage; the evidence report; the back-test design; the proposal | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:202 | matched Task 14 (0.6667), scope P0 |
| INF-037 | Rebuild twice, byte-identical (FR-9); report names every UNVERIFIED source (FR-13) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:202 | unmapped (best Task 14 0.4545), scope P0 |
| INF-038 | Clay's decision on the snapshot, the proposal and O-1..O-21 | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:203 | matched Task 14 (1.0), scope P0 |
| INF-039 | `estimate_lookup.py`, `estimate_filter.py`, `refs/estimate.md`, registry, empty table | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:204 | matched Task 11 (0.6667), scope P1 |
| INF-040 | `issue-estimator.md`, the guard hook, hook install entry | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:205 | unmapped (best Constraints 0.5714), scope P1 |
| INF-041 | Wave 4 step 4b, summary template, shadow records, `estimate collect` | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:206 | unmapped (best Constraints 0.5), scope P1 |
| INF-042 | Promote the P0 tools into `src/superclaude/cli/estimate/` and register the group | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:207 | matched Constraints (0.6667), scope P1 |
| INF-043 | FR-47..FR-53; the before-and-after route table | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:208 | matched Task 12 (0.6), scope P2 |
| INF-044 | Back-test, adoption | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:209 | matched Constraints (0.6667), scope P3 |
| INF-045 | Every P1 and P2 step ends with `make sync-dev` and `make verify-sync` | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:211 | matched Constraints (0.625), scope P1 |
| INF-046 | P0 tools stay under `.dev/estimation/tools/` and are promoted to `src/superclaude/cli/estimate/` in P1 | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:217 | matched Constraints (0.8182), scope P0 |
| INF-047 | JSON for registry, table and constants | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:218 | matched Task 10 (0.75), scope P0 |
| INF-048 | the claim records `isolation: instruction-only` on the shadow record and the run is excluded from the primary evaluation | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:219 | matched Task 13 (0.6), scope P1 |
| INF-049 | Phase and floor live in the constants block of `refs/estimate.md`, not in the table | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:220 | unmapped (best Constraints 0.5556), scope P1 |
| INF-050 | The Launch level rule stays prose in `refs/claim.md` with a label; #773 cites the label | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:221 | unmapped (best Task 11 0.5455), scope P1 |
| INF-051 | `apply` is the only writer of the new summary lines | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:222 | unmapped (best Task 5 0.4), scope P1 |
| INF-052 | `spec-route:` is derived by the orchestrator after the switch | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:223 | unmapped (best Constraints 0.4), scope P2 |
| INF-053 | DD-3 (what happens without the guard) needs Clay's confirmation with O-11. | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:229 | unmapped (best Constraints 0.3333), scope P0 |
| INF-054 | Where shadow records are kept: this design proposes `.dev/estimation/shadow/` in the repository and says whether it is tracked is Clay's call | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:230 | unmapped (best Constraints 0.3846), scope P0 |
| INF-055 | transcript retention and issue-to-session attribution (step 1); the Complexity issue field fill on closed issues (step 1) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:232 | unmapped (best Constraints 0.5833), scope P0 |
| INF-056 | whether a frontmatter hook runs under `bypassPermissions` (step 5) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md:232 | unmapped (best Constraints 0.4286), scope P1 |

## Review mechanics

- Tier decision (`artifacts/tier_decision.yaml`): Tier 2, first escalating rule 4 (the plan touches four domains: code, tests, docs, config); the parse-density guard (`coverage_degraded: parsed-sparse`) also forbade any Tier 1 stop; C 0.73 is below 0.85 (rule 6) and `S_dev_density` 0.6071 is above 0.20 (rule 5).
- Reviewers: reviewer 1 analyzer on haiku, reviewer 2 qa on opus. The session's own class (sonnet, the class that wrote the plan) was excluded from the reviewer pool. Reviewer 1's reply was cut by the harness at about 4000 characters and was re-assembled from three replies.
- Calibration: Tier 1 card 0.73 (opus calibrator); reviewer cards 0.82 and 0.90 (sonnet calibrators; the calibrator class is disjoint from the reviewers but equals the executor class, so `calibrator_diversity: degraded`).
- Debate: standard depth, Mode A of the adversarial skill, two advocates (haiku, opus), two judges for the scoring passes (sonnet), one fault-finder (opus), one merge executor (sonnet). Base variant: reviewer 2's card (0.8970 against 0.7622). Round 3 did not run (depth standard).
- Degraded components: `graph:unlisted` (codegraph not usable; the Glob, Grep and Read floor was used), `t2_model_class_diversity: degraded` (2 reviewers of 3 classes), `t2_vendor_diversity: single` (all aliases are one gateway), `calibrator_diversity: degraded`, `executor_class_source` taken from the session identity, not from a flag.

## Recommendations

Priority P0 = repair before `/sc:implement` runs the plan; P1 = repair in the same pass if cheap.

### Recommendation R-01: Make the Task 14 scope check able to see new files
- **File:** `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md` (Task 1 body and acceptance; Task 14 acceptance at line 189)
- **Change:** Task 1 saves the output of `git ls-files --others --exclude-standard` into the package `artifacts/`; Task 14 checks `git diff --name-only origin/integration` plus the current untracked list, minus the saved list, and allows only `.dev/estimation/`, the package, and an explicit `docs/memory/reflect/` allowance.
- **Verifier:** a dry run that creates a throwaway file under `src/` makes the check fail; remove the file afterwards.
- **Linked deviation(s):** M-01, M-19, INV-001
- **Priority:** P0

### Recommendation R-02: Test that the table rebuilds byte-identical
- **File:** same plan, Task 10 and Task 11 acceptance (lines 140 to 142, 154)
- **Change:** add that two builds from the same snapshot and registry give byte-identical `table.json` and `table-report.md`.
- **Verifier:** `cmp` of the two builds exits 0 in a test.
- **Linked deviation(s):** M-02
- **Priority:** P0

### Recommendation R-03: Give the proposal a version and a place to record approval
- **File:** same plan, Task 14 body and acceptance (lines 184 to 190)
- **Change:** `proposal.md` carries a version line; its closing step asks Clay to reply in the pull request and the story file naming the snapshot identifier and that version.
- **Verifier:** `proposal.md` contains a `version:` line, and its last section names both places.
- **Linked deviation(s):** M-03, INV-003
- **Priority:** P0

### Recommendation R-04: Connect the clock-start inputs
- **File:** same plan, Tasks 4, 5, 7, 8 (lines 67, 80, 104, 115)
- **Change:** acquire first-commit times in Task 4; resolve `start_at` after the transcript intervals exist (after Task 7) and recompute `elapsed_hours` and the `pre-claim` flag.
- **Verifier:** a test with a record whose first transcript event precedes the claim comment gives that event as the start and sets `pre-claim`; a second test covers the first-commit fallback.
- **Linked deviation(s):** M-04, INV-004
- **Priority:** P0

### Recommendation R-05: Move the Task 1 manifest check to Task 6
- **File:** same plan, Task 1 acceptance (line 38) and Task 6 acceptance
- **Change:** the third Task 1 acceptance line moves to Task 6 as: `manifest.json` holds the SHA-256 of `policy.json` and the builder refuses to run without it.
- **Verifier:** every Task 1 acceptance line can be checked from Task 1's own files.
- **Linked deviation(s):** M-05
- **Priority:** P0

### Recommendation R-06: Show thin status at the illustration floors, not at 10
- **File:** same plan, Task 12 and Task 13 acceptance (lines 163 and 177)
- **Change:** replace "n under 10 is labelled thin" by thin status at the floors 5, 10 and 15, labelled owner value O-3, in both lines (and in the Task 12 and Task 14 mentions of thin classes).
- **Verifier:** `grep -n "n under 10"` on the plan returns nothing.
- **Linked deviation(s):** M-06, INV-006
- **Priority:** P0

### Recommendation R-07: Put the gap rule and thresholds in the manifest header
- **File:** same plan, Task 6 body and acceptance (line 91)
- **Change:** `manifest.json` also holds the gap rule and the idle thresholds; each record's `idle_seconds` set must equal that list.
- **Verifier:** a test reads `manifest.json` and finds the gap rule and the three thresholds, and compares them with a record.
- **Linked deviation(s):** M-07, INV-007
- **Priority:** P0

### Recommendation R-08: Widen the Constraint on explicit repository names
- **File:** same plan, Constraints (line 22)
- **Change:** allow `gh repo list IronbellyOrg` and GraphQL queries that name the owner and repository inside the query.
- **Verifier:** the Constraint text names both calls; Tasks 3 and 4 then pass the final Constraint review.
- **Linked deviation(s):** M-08, M-16, INV-008
- **Priority:** P0

### Recommendation R-09: Say which module classifies, and test it dataset-wide
- **File:** same plan, Tasks 10 and 11 (lines 137, 148, 151, 154)
- **Change:** `table.py` calls `classify_paths.py` (the only classifier); Task 11 re-runs `build_dataset.py` so records carry `subsystems`; add the dataset-wide test that fails when a pull request path is neither mapped, ignored nor listed as unmapped; define where the security or data-migration flag comes from.
- **Verifier:** after Task 11 `table.json` contains a `feature|complex` row with n; the dataset-wide test fails on a planted unmapped path.
- **Linked deviation(s):** M-09, INV-009
- **Priority:** P0

### Recommendation R-10: Apply the Medium fixes
- **File:** same plan, as listed in the Fix column of M-10 to M-18
- **Change:** repository derivation for sessions (M-10); a known-positive search check (M-11); Task 9 depends on Task 6 (M-12); a provisional snapshot folder (M-13); transcript interval file hashed into the sources (M-14); owner marker on the clock end (M-15); `--method GET` and no `mutation` (M-16); hook-safe stored files (M-17); the test-location decision for Clay (M-18).
- **Verifier:** each Fix cell names its own check; re-run `/sc:reflect --mode pre` and expect no Medium finding left from this list.
- **Linked deviation(s):** M-10 to M-18
- **Priority:** P1

### Recommendation R-11: Close the HIGH invariant findings
- **File:** same plan, Tasks 4, 6, 7, 8
- **Change:** put the registry hash and the active-hours file hash into the snapshot identifier inputs, or version the snapshot (INV-010); read `<project>/<session>/subagents/` transcripts as well (INV-012); store or hash the transcript scan so a rebuild after retention cannot silently change the figures (INV-002).
- **Verifier:** a test shows two builds with a changed registry give different identifiers; a fixture with a subagent transcript raises summed agent-hours.
- **Linked deviation(s):** INV-002, INV-010, INV-012
- **Priority:** P1

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 179` = 0.00

## Notes

<!-- Source: base Variant 2 "Notes" (kept; the row reference in the second bullet remapped to M-17) plus the calibration line from the two cards' Calibration sections -->

- I ran no git, gh or pytest commands (I have no Bash). I read HEAD and `origin/integration` from the ref files.
- The test command works. In pytest 9.2.0 (`.venv/lib/python3.10/site-packages/_pytest/main.py:575-577`), the ignore check is skipped for folders above an argument given on the command line, so `uv run pytest .dev/estimation/tools -q` collects the tests even though `.dev` is hidden. No installed top-level `tools` package was found. No root `.gitignore` rule hides `.dev/estimation/` outputs (`*.manifest` does not match `manifest.json`).
- UNVERIFIED: whether GitHub search indexes HTML comments (F4); whether `gh` output ends with a newline, and how large raw pages get (M-17); whether detect-secrets (`.pre-commit-config.yaml:42-45`) flags the 64-character hex hashes.
- The deferral at plan:19 is sound. It names the deferred steps, cites FR-66 and names its trigger, and a search of sc-implement-protocol found no step that waits for an approval. It departs from spec:27 ("planned here so the plan can be approved as a whole") but gives its reason. The registry draft in Task 11 builds a step-4 item early, at its final path (spec:89); the P0 class key needs it.
- T1's data-exposure remark: the routing is sound, because committing a public repository's own data into that repository exposes nothing new. Committed public records may carry session ids and host `cwd` values; plan:24 and FR-71 (merged-requirements.md:620) allow this.
- `merged-requirements.md` is untracked and no task commits it, so the proposal must stand on its own. plan:184 already requires that.
- Calibration: the source cards were calibrated blind (confidence-calibrator, sonnet class) at C 0.82 for variant 1 and C 0.90 for variant 2.
