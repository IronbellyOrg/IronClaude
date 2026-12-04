# /sc:reflect pre-execution audit: Orca worker-contract spec

- Mode: pre (UC-1, spec-only; no `--tasklist` supplied) | Depth: deep (forced Tier 2) | Tier reached: 2 | Engine: [x]
- Spec: `inputs/spec.md` (285 lines, sha256 `d3cdbe57...5200d`) | Contract version 1.9.0
- Verdict: **blocking-defects**. The spec cannot be executed as a phased plan until M-1 and M-2 are fixed. Status: see `return-contract.yaml` (partial).
- Calibrated confidence (final): **0.66**. This is the lower of the two reviewer calibrations, chosen because the calibrator marked reviewer 1 as overstated (R1-F4, F7, F11, F13). Component scores: Tier 1 card 0.62 (self 0.78); reviewer 1 (sonnet, analyzer) 0.72; reviewer 2 (haiku, qa) 0.66. Calibrator class opus, disjoint from both reviewers (`calibrator_diversity: full`).
- Adversarial merge: convergence 0.82 (23/28 points), base variant reviewer 1. Findings: 19 (2 HIGH, 9 MEDIUM, 8 LOW/NOTE).
- Evidence-validator: 73 citations checked; 61 verified, 9 weak (re-pointed below), 3 dropped, plus 3 claim-level overstatements corrected. The validator had no shell: hit counts (9 / 1 / 34 / 44 / 39 files) and the pipe-check results are **orchestrator-run, not validator-verified**.
- Coverage: `coverage_pct: null`. With no tasklist there is nothing to map the 18 normative IDs (WC-1..12, SA-1..6) against; this is not `coverage_undefined` (IDs parsed fine). Every WC and SA row was nonetheless read against sections 3, 6, 7 and 9.

All `spec:N` citations are line numbers of `inputs/spec.md`. Checkout paths are relative to the repo root `[path]`.

## Findings (merged, highest severity first)

| ID | Sev | Finding | Evidence | Fix |
|---|---|---|---|---|
| M-1 | HIGH | WC-4 puts {succeeded, partial, failed, blocked} on the key `status` and tells commands with existing contracts to "keep their fields". Existing contracts in the checkout already use `status` with other values (adversarial and workflow `success\|partial\|failed`, reflect `success\|partial\|failed\|dry-run` plus `stopped-precondition`). The AC step-4 assertion on `d['status']` cannot hold for both. | spec:62, 183, 194; spec:261 (partial support only); checkout: `src/superclaude/core/WORKER-CONTRACT.md:36`, `src/superclaude/skills/sc-adversarial-protocol/SKILL.md:440` | New key for the worker status (the installed contract uses `worker_status`); update WC-2(c), WC-4, WC-5, AC step 4, AC-0.4, and AC-2.2 (spec:200) |
| M-2 | HIGH | AC-C1 must print nothing in every phase and exempts only `ccsession-tag`; P0 writes the contract file and a HOW-WE-WORK Orca section, which SA-2 allows (SA-5 adds a routing-guide Orca section). P0 fails its own common check. Orchestrator-run: 9 hits in `WORKER-CONTRACT.md`, 1 in `HOW-WE-WORK.md`. | spec:147, 150, 158, 167, 172 | Diff against a baseline recorded before any P0 edit; an exemption list alone leaves 34 hits in 7 other files here (orchestrator-run). Make SA-2 and AC-C1 scan the same set |
| M-3 | MED | WC-3 lets any worker `ask` the coordinator and re-invoke with the answer. The implement row and D2(a) say another agent's Ruling does not count. No carve-out. Safety-rule adjacent; settle before P4. | spec:61, 109, 233-236 | WC-3 excludes E-HALT-QA / E-NO-RULING (and the pr-submit HALTs): report blocked, never ask |
| M-4 | MED | AC-1.1 needs a `return-contract.yaml` section for every command in 3.1-3.2. tdd, troubleshoot, release-split and init-lite name only a bespoke report, and the P1 Commands column omits them although the P1 Scope line and spec:79 promise the contract. `/sc:load` is documented as "none". AC-1.2 (each P1 command) is affected only for the commands P1 does list. | spec:79, 85-91, 112, 159, 160, 195, 196 | Add the four to P1 (contract only; P2 keeps gates); give load a contract or exclude it from AC-1.1/1.2 |
| M-5 | MED | AC-0.4 needs 7.2 step 3 to pass at P0, but step 3 requires the WC-4 contract path that only P1 adds (troubleshoot reports `REPORT.md`). | spec:91, 182, 194 | At P0, step 3 accepts the command's existing report path |
| M-6 | MED | AC-4.2 (post-release, no authorization flags) passes whether or not WC-9 holds, because the command already blocks on the missing pre-tag choice first. | spec:113, 209 | Supply the pre-tag choice; record HEAD and `gh pr list --state all` before and after; contract lists install/VM as skipped |
| M-7 | MED | AC-C5/AC-0.3 diff against `master...HEAD`; flow is feature -> integration -> master. | spec:176, 193; `CLAUDE.md:290` | Diff against the recorded phase-start commit; apply with M-8 |
| M-8 | MED | Table-escaped `\|` in AC-C1/C4/C5/AC-0.3. Run raw (orchestrator-run): AC-C1 prints 73233 lines (false fail); AC-C4 `fatal: ambiguous argument '\|'` exit 128; AC-C5 exit 0, no output (silent vacuous pass; AC-0.3 same shape). | spec:172, 175, 176, 193 | Fenced block with plain pipes; run each check once on a known-bad input |
| M-9 | MED | WC-3 "may instead ask" is discretionary but AC-2.2 fixes the outcome (failed + blocked). | spec:61, 200 | Section 2.3 policy line: on a blocked gate, report blocked |
| M-10 | MED | Contract goes in a coordinator-passed directory, but tdd and init-lite take a file-valued `--output`, and several 3.2 rows say "add `--output`" without saying file or directory. | spec:62, 85-87, 90 | Add a per-command column naming the directory flag that receives the contract |
| M-11 | MED | P1/AC-1.1 cover "every command in 3.1 and 3.2", including pr-submit (D3(a): no change), implement and post-release (P4). | spec:114, 139, 159, 195, 240 | Scope AC-1.1 and P1 to the commands each phase converts |
| M-12 | LOW | 7.2 steps 2 and 3 are numbered sequentially (5-minute `worker-show` vs a 900000 ms `check --wait`). Step 2 opens "While it runs", which hints at concurrency, so this is an inference [INFERRED] that a literal sequential reading is possible. | spec:181, 182 | Loop `check --wait --timeout-ms 240000` with `worker-show` between calls until worker_done / escalation / question / consumer_fenced |
| M-13 | LOW | init-lite overwrites its marked report on re-run, against WC-6; index-repo's fixed output location is implied (spec:86), so arguable. | spec:64, 86, 87 | Fresh `--output` per run, with M-4 |
| M-14 | LOW | "Ready today (10)" but four rows need P2 gate conversion. | spec:78-79, 88-91, 160 | Retitle |
| M-15 | LOW | Baseline drift vs this checkout (spec names a different repo root): E5/SA-2 claim only ccsession-tag mentions Orca (44 hits here); `WORKER-CONTRACT.md` already exists; 39 command files vs the 43 listed in spec:76. | spec:4, 25, 76, 147, 172 | State baseline date/commit; enumerate the command set in AC-1.1 |
| M-16 | LOW | No acceptance check for the WC-3 ask path, WC-6 resume, WC-10 (cli-eval), WC-12, or for commands outside 3.x/4. | spec:61, 64, 70, 104, 166-210 | Add a requirement-to-check table |
| M-17 | LOW | WC-10 triggers at 5 minutes, splits at 4; SA-3 and WC-4 give different contract-write triggers. | spec:62, 68, 148, 197 | One threshold, one write trigger |
| M-18 | LOW | AC-3.4 hashes single-owner files "where present"; vacuous if absent. | spec:207 | Create or assert the files first |
| M-19 | NOTE | `KNOWN_CORE_FILES` cited at `install_core.py:13-24`; set spans 15-33 here. | spec:52 | Cite by symbol |

Deviation classes (§10) do not apply: UC-1 audits a spec, so every row is a coverage/consistency finding, not a deviation of executed work.

## Rejected during the debate
- "D4 conflicts with phases 1-3" as a defect: spec:225 says phases 0-3 proceed on the recommendations.
- "97 hits in 22 files": not reproduced by either advocate or the orchestrator (44 is the AC-C1-scope count).
- "AC-C4 passes silently" and "AC-C1 may pass vacuously": both fail loudly when run.

## Evidence-validator corrections applied
- Dropped citations: spec:99 and spec:101 (analyze and build rows, not support for M-10); spec:73 (not support for M-9).
- Claim-level drops: M-4 "no P1 line adds the contract" (reworded to the Commands-column omission); M-6 "no before-state recorded"; the claim that M-1 and M-2 rest only on spec-internal lines.
- Re-pointed: spec:150 added to M-2; spec:76 added to M-15; spec:261 marked partial support for M-1; index-repo location stated as implied (spec:86).

## Inferred requirements (Pass 2)
| ID | Quote | Citation | Match result |
|---|---|---|---|
| INF-001 | "Later phases do not start until the earlier phase's checks in section 7 pass." | spec:154 | n/a (no tasklist) |
| INF-002 | "A phase passes only when every check in its block and every common check passes." | spec:167 | n/a |
| INF-003 | "This is a hard requirement on every phase." | spec:142 | n/a |
| INF-004 | "Each phase is one written plan executed under the repo's level-3 route" | spec:164 | n/a |

Inferred (4) <= parsed (18): no `coverage_degraded`.

## Grounding gaps and limits
- The spec's own evidence (INV-A, INV-B, CAPS line references into `.dev/orca-command-refactor/`) does not exist in this checkout and could not be re-Read. Claims that rest only on it stay `[INFERRED]` (GAP-1).
- Checkout corroboration (`WORKER-CONTRACT.md`) is a later state than the spec (assumption A-001: QUALIFY by both advocates). The conflicting existing `status` values in M-1 come from the checkout (`WORKER-CONTRACT.md:36`, `sc-adversarial-protocol/SKILL.md:440`, the reflect and workflow contracts), not from spec:261, which gives only partial support. M-2 rests on spec lines 147-172 plus orchestrator-run counts.
- The validator could not re-run 7 numeric or shell claims; they are labelled orchestrator-run above.
- Tier 1 card was written inline (root-cause-analyst not spawned) and calibrated 0.62; it missed the `/sc:load` conflict, found by the calibrator and folded into M-4.

## Process deviations (disclosed)
1. Scoring in Step 3 was compact (recall vs merged set + calibrated confidence as qualitative proxy); the 30-criterion CEV rubric and dual-pass position-bias run were not executed.
2. The merge was applied inline by the orchestrator; the merge-executor agent was not spawned.
3. The invariant probe returned 10 UNADDRESSED items (1 HIGH). They were resolved by revising the fixes (M-1, M-2, M-3, M-4, M-7, M-12, M-15, M-16), not by a further advocate round, so those revisions are not advocate-verified. Three points stay unresolved (C-005 severity, C-016 and C-020 undebated).
4. Reviewer and advocate transcripts are persisted condensed, not verbatim.
5. Executor class unknown (`executor_class_resolved: false`); vendor diversity single (Anthropic only); codegraph and auggie tools unavailable (native Grep/Read floor).
6. The Wave 7 / memory persistence step (`docs/memory/reflect/...`) was not run: Wave 7 is UC-2 only, and no tracked file in the audited repo was modified.

## Not done (by design)
No `--remediate`: no Tier 3 offer, no tasklist package, no `/sc:implement`. Re-run `/sc:reflect --mode pre --spec <revised spec> --remediate` after the spec is revised.
