# Reflect report: pre-execution audit of `inputs/spec.md`

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.64     # mean of the two blind-calibrated reviewer cards (0.61, 0.66); not adjusted by the merge
citations_total: 102            # 74 in the merged findings (54 spec, 20 plan) + 28 inferred-requirement quotes
citations_revalidated: 102
citations_dropped: 0
citations_inferred: 2
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## Verdict

**The spec is not safe to turn into a tasklist as written.** The verdict holds on the spec-internal defects alone (M1, M2, M7-M12). It does not depend on whether this checkout is the spec's baseline.

The finding set is **not exhaustive**. Fixing M1-M17 does not by itself make the spec tasklist-safe (INV-012).

- 17 merged findings: 3 CRITICAL, 9 MAJOR, 5 MINOR; 11 blocking.
- 8 blocking findings hold from the spec text alone. 3 (M3, M4, M5) hold only if this checkout is the spec's baseline.

## Settings and interpretation

- Spec-only pass. No `--tasklist` was given, so spec-to-tasklist matching cannot be computed. `coverage_pct` and `coverage_pct_union` are **null**. Section 7 acceptance checks stand in as an INFERRED requirement-to-check traceability view (findings M8, M10-M12).
- `--depth deep` forced Tier 2 (hard override, section 5.1).
- Engine: shared review [x], template `@[x]`, 2 reviewers: sonnet (analyzer) and haiku (qa; the haiku seat is a stand-in). A third seat was skipped (no model after exclusion).
- Merge: `sc-adversarial` Mode A, convergence **0.955** (stricter label-match count 0.818), base variant 2, 1 unresolved conflict.
- Environment is Anthropic-only: vendor diversity is single, model-class diversity is full.
- Executor class unknown: `executor_class_resolved: false` (WARN, anti-self-confirmation rule could not be applied).
- `coverage_degraded: parsed-sparse`: 28 inferred rows exceed the parsed rows, so coverage was inference-assisted.

## Inferred requirements (Pass 2)

28 rows (INF-001..INF-028); each verbatim quote was re-read against its cited spec lines by the evidence-validator. All matched. Rows are in `artifacts/inferred-requirements.json`.

## Merged findings

Corrections from the evidence-validator are applied here and are not applied to `adversarial/adversarial/merged-findings.md`, which stays as the merge output.

| ID | Sev | Blocking | Finding |
|---|---|---|---|
| M1 | CRITICAL | yes | **AC-C1 cannot pass.** The raw `\|` pattern matches 0 lines (vacuous pass). With plain pipes it hits 44 lines in 9 files. *Correction:* 9 of those hits are in the contract file, which SA-2 allows. The other 35 are in 8 files SA-2 does not allow, so they show drift from SA-2's baseline. AC-C1 does not exclude `core/`. (spec 172, 147) |
| M2 | CRITICAL | yes at P1 | **Step 4 asserts `d['status']` in a four-value set and `d['command']`**, but WC-4 lets existing contracts keep their fields. AC-1.2 fails at P1; P0 is exempt. *Correction:* the workflow *package* contract (`return-contract.md:5-27`) has `status: success\|partial\|failed` and no `command`; the same file now also carries a worker contract block with `command` at line 62. (spec 183, 62, 262, 196, 194) |
| M3 | CRITICAL | yes, baseline-relative | P0 work already exists in this checkout (`install_core.py:31`, `WORKER-CONTRACT.md`, `HOW-WE-WORK.md:367-372`, `tests/skills/test_worker_contract.py`). A verbatim tasklist redoes it and AC-0.1 passes vacuously. |
| M4 | MAJOR | yes, baseline-relative | The 43-command 10/27/6 split does not match the 37 command files here: 13 absent, 7 present but unclassified. AC-1.1 targets missing files. |
| M5 | MAJOR | yes for P4 gating, baseline-relative | D4 is settled opposite to D4(a); D2 is settled as a third option outside the (a)/(b) menu (`WORKER-CONTRACT.md:42, 59`). Whether the 2026-11-17 amendment binds the spec is a user decision. |
| M6 | MAJOR | no | E5's baseline (only ccsession-tag mentions Orca; HOW-WE-WORK has 0) is false here: HOW-WE-WORK has **11 matching lines** (a line count) and an Orca coordination section. SA-2's stated baseline is stale. |
| M7 | MAJOR | yes at P1 | WC-4 puts every contract at `<output-dir>/return-contract.yaml`; the adversarial row fixes `<output>/adversarial/return-contract.yaml`. AC-1.4 and step 3 have no single expected path. Whether step 3 can run at P0 is OPEN. |
| M8 | MAJOR | yes | AC-0.4 says step 5 verifies "no Agent-tool wrapper", but step 5 searches only for `AskUserQuestion`. WC-7 has no working check. |
| M9 | MAJOR | yes | AC-2.2 requires `--outcome failed` and `status: blocked` for every P2 gate-trigger run. WC-3 allows an ask instead, and research, auggie-review and cleanup resolve gates by default. |
| M10 | MAJOR | yes for WC-6, SA-6 | No section-7 check for WC-6 (resume or safe re-run) or SA-6 (reflect headless rule). WC-3 and WC-12 are also unchecked but need no command change. |
| M11 | MAJOR | yes | SA-1 applies to every phase but is checked only by manual AC-2.5 in P2. AC-C5 offsets command files only, not skills. |
| M12 | MAJOR | yes | The P0 brief template and the section 2.3 brief duties have no acceptance check. |
| M13 | MINOR | no | The spec's evidence base (`.dev/orca-command-refactor/`) and its repo root are absent here, so most of its citations cannot be re-read. A grounding gap, not a refutation. |
| M14 | MINOR | no | AC-C4 checks only the staged index, so an already-committed `.claude/` change passes. |
| M15 | MINOR | no | brainstorm and init-lite appear in no phase's Commands column; coverage rests on the P1 scope text. |
| M16 | MINOR | no | AC-4.2 has no before-snapshot of the PR list. |
| M17 | MINOR | no | Post-run step 6 can fail on other workers' files in a shared worktree. |

Probe notes (not findings, not raised by either reviewer): **INV-003**, AC-C5 and AC-0.3 diff against `master...HEAD`, but the project branches from `integration`, so the checks can fail on unrelated commits, and here (HEAD = master) they pass vacuously [INFERRED: depends on the branch model, which the spec does not state]. **INV-007**, SA-3 is checked only on two P1 commands. **INV-012**, the set is not shown exhaustive [INFERRED].

## Unresolved

1. **A-001: is this checkout the spec's intended baseline?** The spec names another repo root, `.dev/` is absent, and the contract text descends from the spec. The answer decides whether M3, M4, M5 (and M6, M13) are blocking spec defects or checkout staleness.
2. Step 3 at P0, literal versus charitable reading (M7).
3. Does the D2 amendment (`WORKER-CONTRACT.md:59`) bind the spec? A user decision.
4. How AC-2.2's pass condition should be rewritten (M9).
5. WC-3 and WC-12: recorded as non-blocking in the merge; one advocate left it open.

## Evidence validation

- Citations re-read: 74 in merged findings, 28 INF quotes. **Dropped: 0.**
- Zero drops is a suspect result, so I checked it. The validator re-ran the counts itself (44 hits in 9 files, raw pattern 0, 13 absent and 7 unclassified commands, 37 files, 11 lines) and found 3 wording corrections (M1, M2, M6), applied above. Two citations are weaker than the rest: M7's `WORKER-CONTRACT.md:33-36` is context rather than direct proof, and M12's `:376` is a heading.
- The [x] pre-check flagged 21 of 96 reviewer citations as missing-file or not-in-snapshot. These are plan-role paths outside the 1-file snapshot, and the merge re-read them directly.
- Reviewer errors the debate caught, all withdrawn or downgraded in the merge: reviewer 1 mis-cited `WORKER-CONTRACT.md:41-42` and `issue.md:97` and overstated D2; reviewer 2's F4 ignored the carve-out at spec 194, F13 cited a nonexistent coverage matrix, and F17 was overstated. The reviewer cards are unedited.

## Grounding gaps and caveats

- No tasklist: coverage is null by construction.
- The spec's evidence base and repo root are absent (M13). Baseline-dependent findings are flagged.
- **T1 card** has two known flaws: it says the P2 phase row matches the 3.2 split of 11 (P2 lists 15), and it embeds the findings-block instruction text, which the calibrator read as a missing findings block. The [x] reviewers' cards are unaffected.
- The two reviewers are different model classes but one vendor. The haiku seat is a stand-in.
- Convergence 0.955 counts agreement on diff points; the stricter label-match count is 0.818.
- Judge identity is unknown (the adversarial return contract names none).
- Memory persistence (`docs/memory/reflect/`, `.superclaude/memory/reflect/`) was skipped to keep the repository tree unchanged.

## Recommendations

- **R-1 (P0):** Rewrite AC-C1 in `inputs/spec.md` (line 172). Use plain pipes, exclude `core/` and the allowed contract file, and have it fail on an empty result so a vacuous pass is impossible. Verifier: run it on a tree that is known to violate SA-2 and confirm it prints hits.
- **R-2 (P0):** Reconcile section 7.2 step 4 (line 183) with WC-4 (line 62). Either map each command's own status to the four values or assert only fields that every contract keeps. Verifier: run step 4 against the workflow package contract.
- **R-3 (P0):** Settle A-001 first. Name the baseline commit for the spec and re-run the baseline-dependent findings (M3-M6, M13) against it.
- **R-4 (P1):** Add section-7 checks for WC-6, SA-6, WC-7 (step 5 should search for the Agent tool), SA-1 and SA-3 on every phase, and the P0 brief template. Verifier: each requirement ID appears in an acceptance check.
- **R-5 (P1):** Pick one adversarial contract path (line 83 vs 62) and update AC-1.4 and step 3 to it. Rewrite AC-2.2 per gate type (M9).
- **R-6 (P2):** Fix the minor checks (AC-C4, AC-4.2, `master...HEAD` in AC-C5 and AC-0.3, step 6).

## Inferred-claim audit

- `citations_inferred: 2` (PA-1 and INV-012 above).
- Inferred fraction: 2 / 102 = 0.02. No WARN.

## Tier 3

`--remediate` was not passed, so no remediation is offered.
