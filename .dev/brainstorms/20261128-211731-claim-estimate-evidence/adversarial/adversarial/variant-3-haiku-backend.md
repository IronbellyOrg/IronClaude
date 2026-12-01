# Evidence-based claim estimate specification

Status: proposal for owner approval. New contracts below are proposed, not implemented behavior.

## Overview and non-goals

Replace unsupported claim-time hours with reproducible estimates from completed work in approved IronbellyOrg repositories. First deliver the dataset, distributions, evidence gaps and proposal to Clay. His approval blocks implementation of the estimator and any launch-policy change.

The source is `seed-brief.md`, supplemented by its enrichment documents. Inspection confirmed summary fields, worker exposure to scout estimates, Wave 5 decision text and regression assertions. Historical active-time coverage and dependent issues' implementations are UNVERIFIED. Reported issue counts are enrichment observations, not a refreshed inventory.

Non-goals: a prediction service, external benchmark hours, calibrated confidence scores, live experimental decision services, GitHub writes by the collector, and redesigning launch enforcement. This specification supplies no invented measurements or replacement numerical launch threshold.

## Data contract

**Proposed location:** project-relative `.dev/estimation/claim/<snapshot-id>/`, holding UTF-8 `dataset.jsonl`, `distribution.json`, `manifest.json` and `rejects.jsonl`. Dataset lines are JSON objects, one per completed issue. A project-relative `current.json` names the approved snapshot and checksums. Claims consume that snapshot offline and pin it for the entire run.

Every dataset record has exactly these fields. Nullable means JSON `null`, never a guessed value.

| Field | Type and meaning |
|---|---|
| `schema_version` | Supported contract version string. |
| `record_key` | Canonical lowercase repository identity plus issue number. |
| `repo`, `issue_number`, `issue_url` | Repository string, positive integer, evidence URL. |
| `completion_reason` | `completed`; other closures enter the exclusion ledger. |
| `issue_type` | `feature`, `bug`, or null. |
| `complexity`, `complexity_at`, `complexity_source` | `simple`, `medium`, `complex`, or null; nullable observation timestamp and locator. |
| `size` | Object containing nullable nonnegative integers `changed_files`, `added_lines`, `deleted_lines`, and sorted unique string array `subsystems`. |
| `claim_estimate_hours`, `claim_estimate_source` | Nullable finite nonnegative number and original-estimate locator; evaluation only. |
| `start_at`, `start_kind` | Nullable UTC timestamp; `work_event`, `claim_proxy`, `launch_proxy`, or null. |
| `merged_prs` | Sorted unique array of objects with exactly `number`, `url`, `merged_at`. |
| `closed_at`, `end_at`, `end_kind` | UTC close timestamp; nullable UTC end timestamp; `merge`, `close`, or null. |
| `elapsed_hours`, `active_hours` | Nullable finite nonnegative numbers, separate clocks. |
| `active_sensitivity` | Array of objects with exactly `idle_seconds` and nullable `hours`. |
| `measurement_policy` | Version string resolving to frozen clock/gap/concurrency rules. |
| `active_coverage` | `complete`, `partial`, or `unavailable`. |
| `sources` | Sorted array of objects with exactly `kind`, `locator`, `content_hash`; no transcript bodies or credentials. |
| `quality_flags` | Sorted unique stable reason-code array. |

The manifest fixes repository allowlist, retrieval cutoff, source hashes, extractor version, clock and complexity policies, quantile algorithm, thin-sample rule, refresh timestamp, and included/excluded counts. Distribution entries contain exactly `complexity`, `clock`, `end_kind`, `measurement_policy`, `n`, `minimum_hours`, `median_hours`, `maximum_hours`, `quartiles_hours`, `thin`, and `excluded_by_reason`. Empty groups have zero samples and null statistics. Unknown schema versions fail validation.

Identical captured inputs and policies produce byte-identical dataset/distribution files using stable ordering. Snapshot identity derives from source/policy hashes, not execution time. Duplicate observations collapse by `record_key`; conflicts are flagged, never resolved by arrival order. Reopened issues remain one record under a frozen final-completion rule. Published snapshots are immutable.

Missing complexity preserves the record but excludes it from class groups. Missing transcripts leave active hours null. Invalid JSON, impossible ordering, conflicting identity, negative duration or non-finite values enter the rejection ledger with locator and reason. Every rejection is counted; truncated enumeration cannot be published as complete.

## Script-readable contract

Retain one occurrence of each summary line, including its existing list prefix:

```text
- Type: <feature | bug>
- Complexity: <simple | medium | complex> (rubric: `refs/claim.md`)
- Effort estimate: <hours> hours
- spec-route: <design | brainstorm> — <reason>
```

Usable hours are finite nonnegative decimals, without ranges or annotations. Add separate lines `Estimate status: supported|thin|unavailable`, `Estimate basis: <snapshot-id>/<class>/<clock>`, `Estimate samples: <n>`, and `Estimate range: <range or unavailable>`. Without admissible active observations, write `- Effort estimate: unavailable hours`; this deliberately invokes the existing unreadable-hours fallback instead of inventing zero.

Add `## Effort breakdown` with `Piece`, `Scope/evidence`, `Active hours`, and `Measurement status` columns. Cover implementation, verification and integration/review where applicable. Only independently evidenced piece durations may be numeric; otherwise write `not separately measured`. Never allocate a median arbitrarily across pieces. State that the reference-class total need not equal independently measured pieces. #899 must preserve this section.

Consumer obligations:

- Wave 5 reads Type, Complexity and aggregate Effort estimate, never breakdown rows.
- #918 retains `Stage:`, `Level:` and `Plan boundary:` in next steps.
- #773 calls the named default-level decision in `refs/claim.md`, rather than duplicating it.
- #930 consumes explicit launch/return state, such as `pipeline_level` and `launch_status`, never hours to infer progress or permission.

These dependency obligations come from the seed; dependent implementations are UNVERIFIED. Existing return-state fields were verified. Next steps and claim comments copy the selected total without recalculation. Tests cover legacy summaries, additional metadata, unavailable/malformed hours and duplicate aggregate lines; duplicates are invalid.

## Estimate method

Classify verified scope using the shared complexity definition, then select its approved active-time distribution. Use its median as the total; print observed quartiles, minimum, maximum and sample count separately. Record size for comparability analysis. Additional size buckets require an approved selection policy and back-test. Do not silently pool repositories, complexity classes or incompatible measurement policies; cross-repository inclusion must be explicit in the approved population.

Below the owner-approved sample minimum, print `thin evidence`, actual sample count and named gaps. Existing observations may supply a descriptive median, clearly marked `thin`, without a completion-probability claim. With no observations, print `unavailable`. The sample minimum is UNVERIFIED and must be frozen before evaluation; published research guidance is not a locally validated threshold.

## Complexity and "subsystem" definition

Proposed subsystem: a coherent capability with its own behavioral contract or independently managed persistent state. A folder is not a subsystem. Templates, worker instructions, tests and documentation supporting one capability are not separate subsystems merely because their directories differ. Each counted subsystem must name the capability and crossed contract/state boundary.

#721 and #923 share one versioned complexity, subsystem and clock definition. Classify before lookup; forecast hours must not recursively relabel an issue. The current rubric couples labels to hours, so removing that coupling requires explicit owner approval. Preserve its current meanings until then and flag conflicts rather than silently asserting compatibility. Create-mode depth-to-complexity alignment is an owner decision, not an implicit change.

## Anchoring removal

The scout guess may select a worker tier only. Give the estimator a separate facts-only input: verified scope, relevant changes, issue requirements and evidence locators, excluding scout complexity and prior hours. Do not expose unfiltered scout output or historical estimates before classification and lookup are fixed. Original estimates remain evaluator-only inputs.

Both live worker definitions and their dispatch instructions must enforce separation. A fixture changing only scout complexity or original hours must leave the result unchanged for identical scope and snapshot. Applying human anchoring findings to automated estimation is UNVERIFIED; input isolation is the proposed safeguard.

## Launch rule and the 16-hour line

Keep one named default-level decision in `refs/claim.md`, Wave 5. Explicit `--pipeline` always wins. Otherwise unreadable Type, Complexity or hours selects `worktree` before bug handling; every readable bug selects `full`. Simple/medium features at or below 16 hours select `full`; complex features or features above 16 select `worktree`.

Preserve `none`, plan boundaries, submission permissions and stored-level precedence for an already launched agent. A refreshed estimate never restarts an agent or escalates its recorded level. Unknown evidence must not grant implementation permission.

Leave 16 hours unchanged until #772 defines Full and Clay approves an evidence-backed proposal. Test below, at and above the boundary; edit it last if approved. Respect shared-file merge order #774, #721, then #773 and #891. Coordinate breakdown preservation with #899 and live worker changes with #572.

## Back-test and operations

Before any evaluation, freeze issue membership, training/evaluation separation, cutoff, historical label availability, clocks, thin-sample policy, metrics and Clay-approved numerical acceptance thresholds. Threshold values are UNVERIFIED; their absence blocks a pass verdict. Report absolute error, signed error, observed-range coverage, forecast availability and launch-classification changes against original estimates. Evaluation issues cannot appear in their own reference distributions. Simulated claim inputs cannot use later labels or hindsight scope; report unavailable history explicitly.

Proposed clock: start at the earliest attributable work event, including planning. Claim/launch timestamps remain labelled elapsed proxies only. End at the last required linked merge, or completed close when no PR is required. Ambiguous linkage yields no authoritative end. Keep merge and close populations separate.

Reconstruct active time only from attributable intervals under a frozen idle-gap policy, excluding known approval, queue and external waiting. Union overlapping issue intervals to avoid double-counting concurrent workers. Incomplete session coverage means partial coverage and null authoritative active hours. Report sensitivity under alternative approved gap thresholds. Claim-to-merge time, transcript lifetime and a completion heartbeat alone do not establish active effort.

Refresh from captured GitHub and local evidence using read-only, repository-explicit acquisition. Paginate fully and detect caps. Bound retries in the approved operations policy; exhaustion aborts publication. Missing transcripts produce coverage warnings, not guessed durations. Validate dataset and distribution together, publish their manifest atomically, then change the approved pointer. Failures preserve the previous pointer; concurrent refreshes must revalidate instead of overwriting a changed pointer.

Claims show snapshot age and warnings. Missing/unusable approved snapshots produce unavailable evidence and conservative default routing; claims never rebuild implicitly. Raw transcripts stay local and access-restricted. Retention, availability and issue-to-session linkage are UNVERIFIED.

## Requirements list

1. **FR-1:** Before estimator implementation, recorded Clay approval must identify the dataset snapshot and proposal version; absence blocks implementation.
2. **FR-2:** Validation fixtures must reject unknown schemas, duplicate canonical keys, negative durations, non-finite hours and reversed event ordering.
3. **FR-3:** Rebuilding identical captured sources/policies twice must produce identical dataset/distribution bytes and group counts.
4. **FR-4:** Missing-transcript fixtures must retain null active hours through aggregation and must never substitute elapsed hours or zero.
5. **FR-5:** Every supported total must equal its pinned class median; changing only scout guesses or original hours must not change it.
6. **FR-6:** Summary parsing must preserve the aggregate contract with breakdown rows and reject duplicate aggregates, malformed numbers and unsupported enum values.
7. **FR-7:** Routing tests must cover overrides, unreadable bugs, complex bugs and simple/medium/complex features below, at and above 16 hours, matching the specified outcomes.
8. **FR-8:** Refresh-failure and concurrent-pointer-conflict fixtures must leave the previous approved snapshot readable and unchanged.
9. **FR-9:** A back-test report must identify its frozen manifest, exclusions, every declared metric and acceptance threshold; missing thresholds prohibit success.
10. **FR-10:** Reclaim fixtures must preserve an existing agent's level and launch count despite changed estimates; #918 metadata and #930 explicit-state consumption must remain intact.

## Risks and open decisions for the owner (Clay)

Approve repository scope, storage/retention permissions, clock endpoints, overlap semantics, idle thresholds and historical label provenance. Freeze minimum sample size, freshness policy and acceptance thresholds before evaluation. Decide whether descriptive thin medians remain eligible for numeric routing or must force conservative routing; forcing it is a separate launch-policy change.

Resolve the hours-driven rubric with #923, create-mode depth mapping and any boundary change after #772. Sparse samples, incomplete transcripts, selection bias and shared PRs undermine precision even when extraction succeeds. Sufficient comparable active-time records remain UNVERIFIED. Experimental probability services remain outside scope and retain separate permission and vocabulary requirements.
