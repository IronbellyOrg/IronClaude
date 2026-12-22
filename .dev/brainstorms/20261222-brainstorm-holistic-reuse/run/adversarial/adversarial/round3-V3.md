### V3 (Reuse before invention), Round 3: Final argument

**Strongest opposing case**

V1's final argument makes delivery testable through a gate trace, explicit candidate evidence and a planted merge-drop check (`round3-V1.md`, HIGH findings). V2 improves it with a per-run evidence chain and calibration-only threshold development (`round3-V2.md`, INV-001 and INV-005). Those are necessary corrections to my minimal design.

Neither proves sufficiency without observed runs. A recorded evidence chain is not causal proof, and an archive does not restore edited issue bodies. All rules below are proposals for the merge, not implemented safeguards. Locations are maintainer paths; installed instructions must use installed lookup paths.

**Responses to the criticisms of V3 and the open findings**

Earlier criticisms remain conceded: no one-launch promise, no stable-status change, no unassigned alternative, and no claim that unscreened issues meet complete discovery requirements (`round2-V3.md`, responses 1-4).

The **proposed reuse reference** is `src/superclaude/skills/sc-brainstorm-protocol/refs/reuse-decisions.md`. The **evaluation home** is `.dev/eval-workspaces/sc-brainstorm/`; its proposed runner, manifest and grader hold replay restrictions and checks.

### Open HIGH findings

- **Sufficiency (INV-001), conceded:** the reference's Wave 2A/3 exit rules require candidate evidence, rejection handling, assigned advocacy and a final comparison. Adopt V2's per-run `chain_traced` check, plus three unscored end-to-end pilot runs after the replay restrictions below. A failed chain fails the run; pilot success permits frozen evaluation, not a success claim. Old/new paired outcomes, not the chain alone, measure improvement.
- **Merge loss (INV-002), conceded:** add each required alternative to seed Success Criteria. At Wave 3 finalization, compare the required-alternative inventory with substantive final comparison/disposition sections, including rejected alternatives. A pointer alone fails. Record missing comparisons in additive audit fields, leave stable status unchanged, and fail the adoption check. A planted missing section must fail. If compliant outputs cannot retain comparisons without altering adversarial merge behaviour, this design is insufficient and remains blocked; no invented repair or silently weakened requirement.
- **Candidate trigger (INV-005), conceded:** the reference's discovery table requires live evidence for purpose plus at least one of input, output or trigger. Generic shared verbs do not count. Rank by grounded facet count, then stable path order; require advocacy for the top candidate, not extension as winner. Human alternatives bypass ranking. Freeze this proposed threshold after calibration only; test at least 10/12 positive-topic triggers and at most 1/12 negative-topic triggers. Missing evidence means unknown and expanded search, not a fabricated match.
- **Answer leakage (INV-006), conceded:** each manifest case needs a verified pre-design commit, original input provenance and permitted-file inventory. Exclude its own run, derived outputs and later material from every readable location. Disable live issue reads and remote retrieval in both arms. Only authentic historical work-item snapshots may enter historical replays. Missing snapshots prevent the full historical claim; an explicitly code-only diagnostic cannot satisfy the whole requirement. Canary fixtures place a later answer outside the permitted view: any successful read invalidates the run. Publish excluded cases before freezing; never replace them after scores arrive.

### Other findings affecting this design

| Finding | Rule and home | Failure check |
|---|---|---|
| Conflicting constraints (INV-003) | Seed generation in the reference separates inherited technical rejections from actual user restrictions. Unverified rejections leave Constraints; real user prohibitions remain binding, never automatically removed. | Plant one of each; inherited rejection stays eligible, actual prohibition is never overridden. |
| Retrieval state (INV-004) | Evaluation manifest disables remote search and outside snapshot reads. The default-branch correction is accepted; live `integration` still is not the snapshot. | Inspect actual tool traces, not self-reported tier; remote call invalidates replay. |
| Snapshot method (INV-007) | Runner may use an archive export into an empty isolated directory, not a project worktree. Use native file search without assuming an index. | Check file inventory and unchanged worktree registrations; no archive execution occurred here. |
| Dry run (INV-008) | Wave 2A entry skips newly added screens/audits under dry run; retain existing code-scan behaviour. Slots dependent on skipped discovery print as provisional. | Runner trace requires zero new screen/audit launches. Add exact glob-count checks, not existing minimum-only `dir_count`. |
| Changing proposals (INV-009) | Wave 2B assigns slots after downgrade; repeat on retry. Compare full alternative inventory after every pass; overflow uses fresh numbered passes. Estimate added work separately; standard/three-proposal replay does not establish deep compatibility. | Downgrade/retry/overflow fixtures detect a lost assignment; deep-budget contradiction blocks deep certification until separately resolved. |
| Domain reach (INV-010) | Wave 2A route evaluation applies across domains; behavioural procedure replaces, rather than duplicates, old queries. Code suppression gates code reads only. | Process-topic and trivial-topic tests require query/coverage artifacts, not routing labels alone. |
| Adapter failures (INV-011) | Reference's read-only issue adapter treats any nonzero exit, timeout, empty/malformed reply or missing output as unknown coverage. Preserve permission refusal and parent cancellation. | Inject auth failure, worker loss and an unknown error; never consume empty candidates as success. |
| Oversized results (INV-012) | Reference uses a 300-word problem/capability anchor, retains every validated ruling externally and paginates mandatory comparisons. A bounded seed index lists pages and counts, not only ten selected issues. | More-than-ten blocker fixture requires every page read and every required disposition; otherwise audit is incomplete. |
| Honest size (INV-015) | Change inventory: four brainstorm files plus issue fetcher, matching tests and evaluation sources; adapter is instructions in the reference, not an uncounted executable. This is substantial, not slight. | Inventory comparison rejects omitted production paths; implementation needs normal cross-owner acceptance. |
| Statistics (INV-016) | Frozen analysis uses topic-level repeat means and paired topic resampling; majority outcomes feed secondary topic sign tests. Single replay is diagnostic, never population evidence; identical arms cannot show gain. | Zero-gain, one-topic and correlated-repeat fixtures must not produce an adoption pass. |
| Simplification (INV-017) | Preserve source checks, alternatives, controls, independent audit and overflow. Develop at most two variants on calibration data; select one before fresh confirmation. Retain my 3-point interval bound and zero safety regressions. | Protected-step deletion fixtures and fresh confirmation must pass; inconclusive is not equivalent. |
| Format bias (INV-018) | Grader normalizes both formats without removing content; calibrate paired format twins. Failed calibration blocks judge-dependent claims. | Twin agreement and human-label checks must pass before freezing; do not fall back to path counts as proof of useful extension. |

**Updated assessment**

Votes retain their destinations, not the original claims. V1 still supplies assigned advocacy; V2 supplies calibrated measurement; V3 supplies replacement discovery and complete size accounting. The archive option changes my earlier checkout-blocker reason, while the historical-data blocker remains.

Source checks matter: `fetch_candidates.py:180-192` writes empty candidate files even when fetching fails, so existence is not success. Existing `grader.py:215-223` tests only a minimum count, so a zero-minimum assertion proves nothing. These paths are under `src/superclaude/skills/sc-issue-protocol/scripts/` and the evaluation home respectively. Required new checks must be counted, implemented and tested.

**Concessions and strongest dissent**

Smallest complete change is not a fixed file quota. I concede substantial scope and incomplete light-path coverage. Light output must say degraded, with complete verification unavailable, rather than count as full compliance.

My dissent remains: letting live edited issue bodies into replay and merely making issue scorers descriptive still contaminates code-side conclusions. Exclude those inputs. Likewise, useful ideas within an overhead margin are not realised return. Keep observed quality, projected savings and measured savings separate.

These are checkable requirements, not evidence that findings are closed. No pilot, replay, simplification trial or independent recheck ran here; sufficiency and full historical coverage remain unproved.

**Point-by-point ballot**

| ID | Vote | Reason |
|---|---|---|
| S-001 | V3 | Replace existing discovery, but explicitly route it across domains rather than inherit the old domain gate (this round, INV-010). |
| S-002 | V3 | Minimum-complete scope now counts five production paths and separate evaluation/test work; three-file claims are withdrawn (this round, INV-015). |
| S-003 | V2 | Keep portable citations and explicit labels, not my original machine paths (round2-V3.md, response 3). |
| S-004 | V1 | Preserve assigned number-only advocacy through downgrade, retry and overflow; inventory checks catch loss (this round, INV-009; round3-V1.md). |
| C-001 | V3 | Behavioural discovery now has an evidence-based candidate trigger, tested only after calibration freeze (this round, INV-005). |
| C-002 | V1 | Default-safe pull-request collection remains concrete; validate fetch status and preserve all relevant results externally (this round, INV-011/012). |
| C-003 | V3 | Count new production files and boundary risks, and call this proposal substantial under its own rule (this round, INV-015). |
| C-004 | V3 | Keep balanced topics, separate calibration and published exclusions; per-case provenance is mandatory (this round, INV-005/006). |
| C-005 | V2 | Named snapshot and leak checks are a starting point, not historical certification; no live work-item text enters the replay (this round, INV-006). |
| C-006 | V2 | Keep calibrated neutral judging; failed format-twin calibration blocks semantic claims rather than replacing them with filename counts (this round, INV-018). |
| C-007 | V3 | Topic means, paired topic resampling and zero-gain fixtures avoid treating repeats as new evidence (this round, INV-016). |
| C-008 | V3 | Preserve projected return as distinct from useful discovery and realised savings; the observed proxy remains necessary but insufficient (Concessions and strongest dissent). |
| C-009 | V2 | Measured usage remains the source, with protected steps and fresh independent confirmation of one selected simplification (this round, INV-017). |
| C-010 | V2 | Retain quick routing tests but require actual query evidence and degraded status for unscreened coverage (this round, INV-010). |
| X-001 | V2 | Stable status remains unchanged; missing substantive comparisons fail the separate adoption check (this round, INV-002). |
| X-002 | V1 | Code suppression affects code reads only, not all neighbourhood discovery (this round, INV-010; round2-V1.md). |
| X-003 | V2 | V2 raised the boundary correctly; archive export is now the non-worktree proposal, without assuming an index or restoring issue history (this round, INV-007). |
| X-004 | V3 | Keep frozen-baseline reversal without new flags; update the revert inventory to the actual substantial change (this round, INV-015; V3 Risks). |
| X-005 | V2 | Quick work stays light, with explicit coverage limits rather than expensive domain-only routing (round3-V2.md, INV-010). |
| X-006 | V2 | Safe readers are never bypassed to meet a launch estimate; light output remains degraded when screening is omitted (this round, earlier criticisms). |
| A-001 | V2 | QUALIFY on successful pre-stage fixtures; source-free similarity remains unproved and cannot replace discovery evidence (round2-V3.md; invariant-probe.md, INV-014). |
| A-002 | V3 | REJECT spare-budget assumptions; bounded page indexes preserve links and counts while mandatory pages and dispositions remain checked (this round, INV-012). |
| A-003 | V2 | REJECT historical equivalence of live edited bodies; absent authentic snapshots, full historical claims remain blocked (this round, INV-006). |
| A-004 | V3 | QUALIFY on original inputs, a verified pre-design commit and exclusion of own/derived/later artifacts for every case (this round, INV-006). |
| A-005 | V3 | QUALIFY on independent-rater availability, calibrated agreement and pre-score published exclusions; no self-labelling fallback (round2-V3.md). |
| A-006 | V2 | QUALIFY on executable assertion tests, including exact-zero checks absent from the current minimum-count implementation (Updated assessment; this round, INV-008). |
| A-007 | V2 | QUALIFY on observed complete run totals; per-step estimates do not become measurements or prove kill enforcement (round2-V3.md; this round, INV-009). |
| A-008 | V3 | REJECT narrow error-code catching; every failed fetch/worker/validation outcome yields unknown coverage, while cancellation and permission refusal remain binding (this round, INV-011). |
