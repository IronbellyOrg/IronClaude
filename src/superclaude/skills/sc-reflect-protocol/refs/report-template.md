# REPORT.md template (Wave 5 synthesis skeleton)

## Template overview

Wave 5 reads this ref and writes the report body to `REPORT.md.draft` matching the skeleton below; a script step publishes it as `REPORT.md` (SKILL.md section 4.5, step 5.1). Every section is fillable without ambiguity: required fields are listed inline, conditional sections name their activation triggers, and worked examples illustrate the exact rendering format. The Grounded vs `[INFERRED]` tag is binary — there is no third bucket. Per-Task Verdicts is conditional and only activates when `per_task_verdicts.length ≥ 2` per §16 row 6 (P4-MANDATORY). The Grounding Gaps section only renders when `grounding-gaps.yaml` is non-empty. The Findings block section is written only for a Tier 2 run of the `shadow` or `panel` engine, including one that fell back to `legacy`. All other sections are unconditional.

Wave 5 MUST NOT introduce findings that were not already classified upstream. Unclassifiable findings are dropped before Wave 5 synthesis per §11.1 (no third bucket). Wave 5's job is to render the validated card stream into the skeleton, not to re-judge it.

## Report header (required)

The header block is the first content in the emitted artifact. It is rendered as a fenced YAML block so downstream parsers (budget ledgers, CI) can lift fields without Markdown parsing.

```yaml
contract_version: 1.9.0
status: success | partial | needs_human_decision
mode: pre | post
tier_reached: 1 | 2
confidence_calibrated: 0.00-1.00
citations_total: <int>
citations_revalidated: <int>          # M ≤ citations_total; equals citations_total in full_reread mode
citations_dropped: <int>              # sample-count when sampled; absolute when full_reread
citations_inferred: <int>             # count of [INFERRED]-tagged claims
citation_budget_policy: full_reread | sampled
coverage_degraded: parsed-sparse | null   # D13 Step 1B.2b guard; null when labeling density is healthy (UC-1 only; omit in post mode)
reachability_gate_ran: <bool>            # FR-RH1 (UC-2, contract 1.7.0); UC-1 may omit the reachability_* block
reachability_ledger_path: <abs path> | null          # null when the gate did not run
reachability_requirements_scanned: <int>             # side-effect-bearing requirements evaluated
reachability_unreachable: <int>                      # real-boot-proven Regression rows
reachability_unproven: <int>                         # annotated-sink Grounding-Gap rows
reachability_real_boot_ran: <bool>                   # best-effort boot fired at least once
reachability_skip_reason: --no-reachability|no-side-effect-requirements|spec-and-tasklist-absent|null
```

Required fields (header is invalid if any are missing):

- `contract_version` — pins the return-contract version this artifact was generated against.
- `status` — terminal verdict. `partial` is forced if evidence-validator dropped any citations, if `--no-evidence-validator` was used, or if `citations_total == 0 AND mode == post` (UC-2 vacuous-success rule, §11.2). UC-1 (`mode == pre`) with `citations_total == 0` is legitimate and may emit `status: success`.
- `mode` — `pre` (UC-1 spec-coverage) or `post` (UC-2 post-execution verdict).
- `tier_reached` — `1` for single-reviewer, `2` for heterogeneous ensemble + adversarial merge.
- `confidence_calibrated` — calibrator-derived score; self-reported confidence is NOT permitted in this field.
- `citations_total / citations_revalidated / citations_dropped / citations_inferred` — see budget-policy band below.
- `citation_budget_policy` — `full_reread` when `citations_total ≤ 20`; `sampled` otherwise.

## In plain words

The first prose section of the emitted report, directly after the header block and before every other section. At most 15 lines; the technical detail follows unchanged.

Background: <one or two plain sentences: what was reviewed and why>
What each answer does: <one line per decision the report leaves to a person, saying what each answer would do; write "No answer needed." when none is open>
Risks: <what could go wrong if the report's recommendation is followed, in plain words>

## Inferred requirements (Pass 2) section (UC-1, D13)

When Step 1B.0 Pass 2 emitted any `INF-NNN` rows, the report includes an `## Inferred requirements (Pass 2)` section rendering one table row per inferred requirement: `| INF id | Verbatim quote | Citation (file:line) | Match result |`. Rows the Wave-5 evidence-validator dropped (quote does not match the cited lines) are listed in a one-line POSTSCRIPT inside this section with the drop reason; dropped INF rows go here and NEVER to the Grounding Gaps section (Grounding Gaps is for report-claim gaps per its own rules). A dropped INF row counts as a dropped citation for the header's `citations_dropped` and therefore forces `status: partial` per the existing dropped-citation rule. The recompute scope is exactly: `coverage_pct_union`, `unmapped_requirements_union`, and `S_dev_density` are recomputed over the surviving union before the report finalizes (the parsed-only `coverage_pct` and `unmapped_requirements` are unaffected by INF drops). When Pass 2 emitted zero rows, the section is omitted entirely (do not emit an empty header). This section is distinct from `[INFERRED]`-tagged report claims below: INF rows are spec-extraction artifacts with load-bearing citations, not non-load-bearing inference chains.

## Grounded vs [INFERRED] tagging conventions

Every claim in the body carries one of exactly two tags (binary, per §11.1):

- **Grounded** — backed by a real `file:line` citation, a real diagnostic command + output, or a real spec/PRD section that survives evidence-validator re-Read. This is the default; un-tagged claims are treated as Grounded.
- **`[INFERRED]`** — a claim the reviewer reached without direct citation. The tag MUST be the literal prefix `[INFERRED]` and MUST appear at the start of the claim line.

There is no third bucket. Findings that the upstream reviewer could not tag either way are dropped before Wave 5 synthesis (per §11.1) and never appear in this template's output. The `[INFERRED]` count surfaces in the header as `citations_inferred: N`.

**WARN trigger.** When `citations_total > 20 AND citations_inferred > citations_total / 2`, Wave 5 surfaces an automatic WARN at the foot of the artifact (see Inferred-claim audit footer below). The artifact still ships; this is a soft signal, not a gate.

## Deviation rendering format

Every deviation is rendered using the block template below. The fields mirror §10.7: file:line, mapped tasklist item, spec section, evidence (verified by evidence-validator), classification rationale (signals matched + gold-standard refs), default remediation, and `[INFERRED]` notes when present.

Per-deviation block template:

```markdown
### Deviation D-<id>: <one-line headline>

- **Location:** <file>:<line>
- **Mapped tasklist item:** <task_id> | unmapped
- **Spec section:** <§N.N title> | n/a
- **Evidence:** <quoted file:line excerpt; verified by evidence-validator>
- **Classification:** <one of: authorized | necessary | drift | regression>
- **Classification rationale:** <signals matched from refs/deviation-taxonomy.md + gold-standard refs cited>
- **Default remediation:** <verb-led action; one sentence>
- **[INFERRED] notes:** <only present when the reviewer attached an inferred sub-claim; prefixed with [INFERRED]>
```

Worked example:

```markdown
### Deviation D-003: Hash algorithm switched without spec authorization

- **Location:** src/superclaude/pm_agent/confidence.py:142
- **Mapped tasklist item:** TASK-PM-20260518-confidence-hash
- **Spec section:** §6.3 Confidence checksum integrity
- **Evidence:** "hashlib.md5(payload).hexdigest()" (src/superclaude/pm_agent/confidence.py:142, re-Read 2026-05-27)
- **Classification:** regression
- **Classification rationale:** Signals matched — security-sensitive hash function downgraded from SHA-256 to MD5; gold-standard ref: refs/deviation-taxonomy.md §3.4 "crypto-downgrade is always regression-class".
- **Default remediation:** Restore SHA-256 in confidence.py:142 and add an integrity regression test under tests/pm_agent/.
- **[INFERRED] notes:** [INFERRED] This may also affect the reflexion checkpoint hash chain — no direct citation, follow-up Read needed.
```

## Grounding Gaps section

When `grounding-gaps.yaml` is non-empty (per §10.6), this section enumerates each row. When the file is empty, the section is omitted entirely (do not emit an empty header).

Section template (one block per gap):

```markdown
## Grounding Gaps

### Gap G-<id>

- **Hunk ref:** <file>:<line-range>
- **Evidence missing:** <what evidence would be needed to classify>
- **Why not classifiable:** <which 4-category signals are absent>
- **Next evidence needed:** <concrete next Read / diagnostic / spec lookup>
```

Each row maps 1:1 to a row in `grounding-gaps.yaml`; Wave 5 does NOT introduce new gaps. If this section is non-empty, the header MUST emit `status: needs_human_decision` (per §10.6).

## Reachability & Oracle Admissibility section (UC-2, FR-RH1)

This section renders only when the §6.1 step-5.6 contracted-sink gate ran (`reachability_gate_ran: true`). When the gate skipped (`reachability_skip_reason ∈ {--no-reachability, spec-and-tasklist-absent, no-side-effect-requirements}`) the section is omitted entirely and only the header `reachability_*` skip telemetry is emitted — a skip is NEVER rendered as a Grounding Gap and NEVER sets `needs_human_decision` or `status: partial`.

When rendered, it summarizes the R7 fields and lists one finding per evaluated side-effect requirement from the reachability ledger:

```markdown
## Reachability & Oracle Admissibility

- **Gate:** ran (scanned: <reachability_requirements_scanned>, real boot: <reachability_real_boot_ran>)
- **Unreachable (real-boot-proven Regression):** <reachability_unreachable>
- **Unproven (annotated-sink Grounding Gap):** <reachability_unproven>

### Sink <contracted_sink> — <verdict>
- **Requirement:** <ac-id / file:line>
- **Reachability:** binding <bound|absent> at <entrypoint_ref>; emitter result <checked|discarded> at <emitter_ref>
- **Oracle:** observed sink <contracted|proxy> at <oracle_ref> (oracle_match: <bool>)
- **Real-boot evidence:** <command + observed-sink anchor, or "real-boot unavailable">
```

**Regression vs Grounding Gap rendering (FR-RH1).** A `verdict: unreachable` renders as a Regression D-<id> (real-boot-proven only). A `verdict: unproven` renders a Grounding Gap row **only** when it arises from an explicit `durable_sink:` / `@sink` annotated side-effect requirement with `reachability_unproven > 0`. Grounding Gaps are NEVER rendered for `--no-reachability`, `spec-and-tasklist-absent`, `no-side-effect-requirements`, or semantic-only fallback telemetry; advisory semantic-fallback candidates render (if at all) as non-gating `[INFERRED]` notes, never as gaps.

## Per-Task Verdicts section (P4-MANDATORY when per_task_verdicts.length ≥ 2)

**Activation rule.** This section is emitted if and only if the return contract's `per_task_verdicts` array has length ≥ 2 (§16 row 6, P4-MANDATORY). When length is 0 or 1, the section is omitted entirely. The verdicts are lifted directly from the contract array; Wave 5 does not recompute them.

Per-task subsection template:

```markdown
### Task <task_id>

- **Status:** success | partial | regression
- **Deviation class:** authorized | necessary | drift | regression | none
- **Citations dropped:** <int>
- **Per-task validation strength:** strong | weak | none
- **Evidence anchor:** <file>:<line> | (no evidence anchor)
```

Worked example (2 tasks, demonstrating the activation case):

```markdown
## Per-Task Verdicts

### Task TASK-PM-20260518-confidence-hash

- **Status:** regression
- **Deviation class:** regression
- **Citations dropped:** 0
- **Per-task validation strength:** strong
- **Evidence anchor:** src/superclaude/pm_agent/confidence.py:142

### Task TASK-PM-20260519-reflexion-checkpoint

- **Status:** success
- **Deviation class:** none
- **Citations dropped:** 0
- **Per-task validation strength:** strong
- **Evidence anchor:** src/superclaude/pm_agent/reflexion.py:88
```

## Budget-policy reporting band

When `citation_budget_policy: sampled`, Wave 5 emits this band immediately below the header. When `citation_budget_policy: full_reread`, the band is omitted (the header alone is sufficient).

Band template:

```markdown
> **Citation budget: sampled mode**
> - `citations_revalidated: M` — size of the re-Read sample (M ≤ citations_total).
> - `citations_dropped: <sample-count>` — drops observed in the sample only. This is the field that gates promotion (§14.5.2 condition 6a strict `== 0` check).
> - `citations_dropped_extrapolated: <projection>` — population-level estimate, `round(citations_dropped × (citations_total / citations_revalidated))`. Recording-only; does not gate promotion. A non-zero value SHOULD prompt a follow-up `--depth deep` run that forces `full_reread`.
```

Interpretation hint (rendered as the last line of the band): "The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read."

## Inferred-claim audit footer

Rendered as the final section before Recommendations. Always surfaces `citations_inferred: N` even when N = 0 (so operators can confirm the audit ran).

Footer template:

```markdown
## Inferred-claim audit

- `citations_inferred: <int>`
- Inferred-fraction: `<citations_inferred> / <citations_total>` = <float, 2 dp>

<!-- WARN block — only rendered when citations_total > 20 AND citations_inferred > citations_total / 2 -->
> **WARN:** Reflection is more inference than evidence. Consider re-running with `--depth deep` or providing more grounding artifacts.
```

The WARN block activates only when both conditions are true: `citations_total > 20` AND `citations_inferred > citations_total / 2`. Below the >20 threshold, low absolute citation counts can legitimately skew the ratio without indicating a problem.

## Recommendations section

Per §12.1 dimension #4 ("Recommendation actionability"), every recommendation MUST be actionable: it names the file, the change, and the verifier that confirms the change landed. Vague advice ("consider improving error handling") is NOT permitted in this section and will be down-graded by the grader.

Section template (one block per recommendation):

```markdown
## Recommendations

### Recommendation R-<id>: <verb-led headline>

- **File:** <path> (or "n/a" for cross-cutting recs with no single file target)
- **Change:** <one-sentence description of the modification>
- **Verifier:** <test command, diagnostic Read, or spec-section re-check that confirms the change>
- **Linked deviation(s):** D-<id>[, D-<id>...] | none (for proactive recs)
- **Priority:** P0 | P1 | P2
```

Worked example:

```markdown
### Recommendation R-001: Restore SHA-256 in confidence checksum

- **File:** src/superclaude/pm_agent/confidence.py
- **Change:** Replace `hashlib.md5` at line 142 with `hashlib.sha256` and update the checksum width in the schema test.
- **Verifier:** `uv run pytest tests/pm_agent/test_confidence_checksum.py -v` passes; re-Read confidence.py:142 confirms SHA-256.
- **Linked deviation(s):** D-003
- **Priority:** P0
```

Wave 5 ordering: P0 recommendations first, then P1, then P2. Within a priority, deviation-linked recs precede proactive recs. Cross-cutting recs (no `file` target) appear last in their priority band.

## Findings block section (Tier 2 runs of the shadow or panel engine)

**When.** Every report of a run that reached Tier 2 under the `shadow` or `panel` engine carries this section, and so does the report of a run that fell back from one of them to `legacy` (`panel_fallback_reason` is set). It is written also when the report lists no finding; the block is then empty. A Tier 1 report and any other report of the `legacy` engine carry no such block.

**Where.** It is the last section of the report, under the exact heading line `## Findings block`, and it holds exactly one fence labelled `findings-v2`. The report holds no other fence labelled `findings-v1` or `findings-v2`.

**What.** One JSON line per finding the report lists after the drops of the evidence validator, and no other line. `id` is the id the report uses for that finding. The grade the report gives a finding decides two fields:

- a blocking finding has `blocking` true;
- a Medium finding has severity `MAJOR` and `blocking` false;
- a Note has severity `MINOR` and `blocking` false.

The other fields (`category`, `lens`, `claim`, `refs`, `citations`) follow the line format of `refs/reviewer-spec.md` of this skill. Every Medium line has a one-line `claim` and at least one citation with role `plan`, with the plan text copied as `quote` when the finding names a plan text.

**From where.** When the merged output of the debate step holds a findings block, its lines are the starting point, changed to the ids and grades of the report. Otherwise the lines are written from the findings of the report.

**Check.** Counted by the rule of `refs/reviewer-spec.md`, the lines of the block give the `blocking`, `medium` and `note` values of `finding_counts` in the run's `return-contract.yaml`. `label_high` is not checked.

**Why.** The plan remediation of `/sc:workflow` reads the Medium findings from the last findings block of the report.

Example with one blocking line, one Medium line and one Note line:

```findings-v2
{"id":"N1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 2 names a check that cannot pass as written.","refs":[],"citations":[{"role":"plan","path":"plan.md","line_start":40,"line_end":40,"quote":"the check prints 0"}]}
{"id":"N2","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 3 has no test for an empty input.","refs":["R-4"],"citations":[{"role":"plan","path":"plan.md","line_start":52,"line_end":53,"quote":"Tests first for the parser"}]}
{"id":"N3","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 5 cites line 12 where the sentence is on line 14.","refs":[],"citations":[{"role":"plan","path":"plan.md","line_start":71,"line_end":71}]}
```
