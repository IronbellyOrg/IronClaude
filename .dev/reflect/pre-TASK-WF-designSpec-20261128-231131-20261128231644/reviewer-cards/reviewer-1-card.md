# Reviewer 1 card

Persona: analyzer
Model class: haiku
Plan: .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md
Spec: .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md

Saved by the orchestrator from three replies of the reviewer (the harness cut each reply near 4000 characters). Absolute path prefixes were shortened to repository-relative paths; the keys used by the reviewer are P = the plan, S = the spec, R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. Findings 1 to 3 keep the reviewer's first wording; findings 4 to 9 come from the second reply.

## Findings

| # | Grade | Location (path:line) | What is wrong and the affected action | Evidence (path:line, quoted) | Fix |
|---|---|---|---|---|---|
| 1 | Blocking (Decision) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:189 | The final scope check cannot detect newly created, untracked product files. Affected action: accepting that the evidence phase changed no product code before approval. The check can pass while the constraint it verifies is false. | P:189 "`git diff --name-only` against `origin/integration`"; S:14 "Nothing under `src/` is built before Clay approves" | Check tracked changes and newly created untracked files; record pre-existing untracked inputs separately. |
| 2 | Medium | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:137 | The handoff from the registry classifier to the dataset and table is unspecified. The table must gain structural rows after Task 11, but the plan does not say whether it calls the classifier directly or consumes rebuilt records with `subsystems` filled. | P:154 "`table.py` is run again"; S:65 "`subsystems` (from the registry, or null with no registry)" | Name the classifier consumer and say whether Task 11 rebuilds records before rebuilding the table. |
| 3 | Medium | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:104 | Session attribution identifies an issue number but not the repository. The interval needs a repository-qualified key and the acceptance needs counts per repository. | P:104 "`issue_key`" and "`issue-<N>`"; P:109 "attributed sessions per repository"; S:65 "`<owner>/<repo>#<n>`" | Define repository resolution from the checkout or transcript project path; test two repositories sharing an issue number. |
| 4 | Medium | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:56 | Repository selection relies on searching for a hidden comment marker without testing a known positive. Unverified mechanism, not proof that the search fails. | P:60 excludes repositories without hits; P:61 tests "a cap-reached search, an unreadable repository and a repository with no claims" | Require the search to find a known claim before treating zero hits as zero claims; otherwise inspect comments directly. |
| 5 | Blocking (Missing) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:20 | The plan prohibits the test destination the spec requires. Affected action: delivering the evidence-phase tests where normal test discovery can collect them. | S:201 requires "`tests/estimate/` fixtures"; P:21 places tests beside tools and says "`make test` does not collect them" | Use the specified directory and narrow the constraint, or obtain an approved amendment. |
| 6 | Medium | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:123 | Task 9 needs the dataset but depends only on the survey. Numeric order hides the missing dependency. | P:123 "Depends on: Task 3"; P:125 "how many of the issues in the dataset it covers" | Add Task 6 as a dependency and name the snapshot used. |
| 7 | Blocking (Missing) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:140 | No task checks that rebuilding the distribution table gives identical bytes. Affected action: accepting snapshot reproducibility; the dataset-only check can pass while the table is unstable. | P:94 compares only "`dataset.jsonl`, `rejects.jsonl` and `manifest.json`"; S:202 "Rebuild twice, byte-identical"; R:173 includes "dataset and table files" | Compare two table builds from identical records, policy and registry, including the structural rows added after Task 11. |
| 8 | Blocking (Missing) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:80 | Required clock-start inputs are not connected to record construction. Affected action: selecting the earliest work event; first-commit timestamps are not acquired, other event sources are survey-only, and attaching transcripts does not recompute the start. | P:125 "Nothing is added to the dataset by this task"; P:115 "the record's start and end"; R:159 requires the earliest claim, watcher, worker or transcript event, with first commit as fallback | Feed available start events into record construction; recompute starts when transcripts attach; acquire the commit fallback; test both paths. |
| 9 | Blocking (Missing) | .dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md:190 | The plan requests approval but assigns no step that records the owner's decision. Affected action: leaving the evidence phase with the approval recorded in both required places. | S:203 "recorded in the pull request and the story file"; P:190 only requests approval and a later planning run | Add a post-stop handoff that records the approved snapshot, proposal version and decisions in the pull request and story. |

## Coverage verdict

FAIL. Findings 1, 5, 7, 8 and 9 block acceptance. Deliberately deferred product phases are not missing deliverables.

Matrix disagreements, with plan lines:

- INF-009: standard-library-only Python is delivered at P:21 although unmapped.
- INF-013: aggregate-only table and no stored thin flag are delivered at P:137.
- INF-035: dataset tools and a live run are substantially delivered through Tasks 4 to 8 and P:96; finding 8 leaves the clock incomplete.
- INF-037: dataset reproducibility and unverified-source reporting are delivered at P:94 and P:160; table reproducibility is missing.
- INF-038: marked matched but incomplete: P:190 requests approval without assigning its recording in the pull request and story.
- INF-053: the decision about running without the guard is delivered through the two added decisions at P:184.
- INF-054: the decision about shadow-record storage is likewise delivered at P:184.
- INF-055: transcript and Complexity-field coverage checks are delivered at P:56 and P:109, subject to finding 3.

## Confirmed T1 findings

- F1: confirmed, changed to Blocking (Decision): the scope check misses untracked files.
- F2: confirmed Medium: classifier integration is unspecified; an unavoidable import-order failure is not established.
- F3: confirmed Medium: repository resolution is unspecified; current-host counts were not independently verified.
- F4: confirmed Medium: no positive-control search test; actual indexing behaviour remains unverified.
- F5: not confirmed: bounded retries and aborted publication are required; resume support is not.
- F6: confirmed, changed to Blocking (Missing): the required fixture destination is prohibited.
- F7: confirmed Medium: Task 9 needs the dataset but lacks its dependency.
- F8: confirmed Note: the reflect protocol instructs a documentation-tree write excluded by the plan's scope check; actual creation was not verified.

## Notes

Read-only plan review; no files changed, no commands run, no network requests made. Later-phase deferral is sound. Finding 9 concerns recording approval after the stop, not making the executor wait. API behaviour, search indexing, acquisition volume and transcript coverage remain unverified. No implementation was run or tested.

## Calibration (blind, confidence-calibrator, sonnet class)

calibrated_confidence: 0.82
dimensions: citation grounding 0.93, coverage completeness 0.80, deviation-classification clarity 0.75, risk surface coverage 0.75, recommendation actionability 0.88
citations_not_verified: none (finding 9 overlooks plan line 19 "with the approval recorded"; findings 5 and 9 called arguably over-graded Blocking)
calibrator_model_class: sonnet (reviewer classes: haiku, opus)
