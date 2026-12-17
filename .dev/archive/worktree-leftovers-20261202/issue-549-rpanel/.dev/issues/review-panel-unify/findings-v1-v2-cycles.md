# findings-v1 and findings-v2: the two review cycles, their primitives, and what v2 adds

Written 2026-12-01 for card D1 on https://github.com/IronbellyOrg/IronClaude/issues/992 ("which finding model is the one shared model").
Read against `origin/integration` at `92c3301c8` (fetched 2026-12-01). Every claim below cites a repo-relative file; nothing was run except read-only `git show` and `git grep`.

## 1. In one paragraph

A **finding** is one problem a reviewer reports, written as one JSON line inside a fenced block under `## Findings block` at the end of the reviewer's report.

- **findings-v1** is the format of spec-panel's document review loop: review, revise, re-review, stop at review 3. It comes with two companions that give it a memory across rounds: **prior lines** (`{"prior": "F3", "status": "resolved"}`) and the **ledger** `review-ledger/1`, which tracks each finding's status and computes the verdict.
- **findings-v2** is the format of reflect's Tier 2 **shadow panel**, an opt-in measurement run beside reflect's normal review. It keeps v1's container and core fields and adds seven reflect-oriented fields, mostly about machine-checkable evidence. It also changes four v1 rules, and it refuses prior lines, so it has no memory across rounds.
- v2 output today changes no verdict. It feeds telemetry and the evidence validator's re-read list only.

## 2. Cycle 1: findings-v1 in spec-panel's review loop

```mermaid
flowchart TD
    classDef caller fill:#e8f0fe,stroke:#4a6fa5
    classDef cmd fill:#fff4d6,stroke:#b08a00
    classDef rule fill:#fdecea,stroke:#b03a2e
    classDef agent fill:#e6f4ea,stroke:#2e7d32
    classDef cli fill:#f3e8fd,stroke:#6a1b9a
    classDef data fill:#eeeeee,stroke:#616161
    classDef offrepo fill:#ffffff,stroke:#999999,stroke-dasharray: 5 5

    U["👤 User: /sc:spec-panel @doc --mode critique"]:::caller
    CE["🤖 /sc:cli-eval create, step W2 (skill sc-cli-eval-protocol) runs /sc:spec-panel --mode critique"]:::caller
    SP["📄 command: src/superclaude/commands/spec-panel.md, section Review Loop: grading, verdict, cap of 3 reviews, re-review output, reviser contract"]:::cmd
    PR["📄 rule file: src/superclaude/rules/prompts/document_review_loop_prompts.md (hard gate: read before any review or revise brief). FIRST-REVIEW, RE-REVIEW and REVISE prompts, Findings block, Fix map, Review panel"]:::rule
    COORD["🤖 Coordinator: the session running /sc:spec-panel"]:::agent

    RES["⚙️ superclaude review panel resolve --run-id ID --kind first or re-review (cli/review/panel_cmd.py, panel.py). A panel for a first review, one reviewer for a re-review by default"]:::cli
    PD["🗂️ data: cli/review/data/review-default.json selects template wonsol (review-panel.wonsol.json, schema review-panel/1); seats resolved from review-tiers.default.json (review-tiers/1)"]:::data

    R1["🤖 Reviewer 1 (fresh context, same brief)"]:::agent
    R2["🤖 Reviewer 2"]:::agent
    R3["🤖 Reviewer 3"]:::agent
    REP["📄 Each report: findings, follow-up candidates, verdict line, then the Findings block section with a findings-v1 fence (finding lines; on re-review also one prior line per prior blocking finding)"]:::data

    MERGE["⚙️ superclaude review merge (cli/review/merge_cmd.py): parses every block with findings.parse_block, matches the same defect across reviewers by anchor text, refuses a round with no valid block"]:::cli
    LED["🗂️ ledger review-ledger/1 (cli/review/ledger.py): row status open, resolved_check, resolved, regressed, deferred; verdict; Reviser brief ids"]:::data
    V{"verdict"}
    PASS["✅ verdict: PASS. Medium and minor findings listed as follow-up candidates; the user is asked once whether to open an issue"]:::cmd
    CAP{"review 3 of 3?"}
    ESC["👤 Escalate to the user with the open blocking findings. No fourth review"]:::caller

    REV["🤖 Reviser (REVISE prompt): repairs only the blocking ids, cites the id on every addition, reports bytes added and deleted"]:::agent
    FM["📄 Fix map section with a fixmap-v1 fence: one line per blocking id, applied or rejected"]:::data
    LREV["⚙️ superclaude review ledger revise --old --new --fixmap: moves applied rows to resolved_check, the only state a clean re-review clears"]:::cli
    RR["🤖 Re-review (RE-REVIEW prompt): Step 1 evidence block from diff -w BASELINE CANDIDATE, then prior lines resolved, open or regressed; header review N of 3"]:::agent

    QA["🤖 agent rf-qa: steps 1 to 5 of its Fix Cycle are the re-check procedure spec-panel cites"]:::agent
    FX["⚙️ superclaude review fixcheck (fixcheck.py): mechanical checks of fix edits; called from agents rf-qa and rf-qa-qualitative"]:::cli

    SR["⬜ installed only, not in the repo: /sc:spec-panel-stoprule, skill sc-spec-panel-stoprule-protocol (stoprule.py, sealed ledger, computed verdict), agent finding-grader; kept by the owner on 2026-11-29 (PR 940); maps only in part to review-ledger/1"]:::offrepo
    RL["⬜ installed only: skill sc-review-ledger (variant retired per PR 940)"]:::offrepo

    U --> SP
    CE --> SP
    SP --> PR
    PR --> COORD
    COORD --> RES
    PD -.-> RES
    RES --> R1 & R2 & R3
    R1 & R2 & R3 --> REP
    REP --> MERGE
    MERGE --> LED
    LED --> V
    V -- "PASS" --> PASS
    V -- "FAIL" --> CAP
    CAP -- "yes" --> ESC
    CAP -- "no" --> REV
    REV --> FM
    FM --> LREV
    LREV --> LED
    LREV --> RR
    RR --> REP
    QA -.-> RR
    FX -.-> QA
    SR -.-> SP
    RL -.-> SP
```

Legend: blue = caller; yellow = command; red = rule file; green = agent or session; purple = `superclaude review` CLI; grey = data and formats; dashed = installed under `~/.claude/` only, not in `src/`.

Sources: `src/superclaude/commands/spec-panel.md` (section "Review Loop" and "Review-loop prompts (hard gate)"); `src/superclaude/rules/prompts/document_review_loop_prompts.md` (all sections); `src/superclaude/cli/review/merge_cmd.py`, `ledger.py`, `panel_cmd.py`, `fixcheck_cmd.py`; `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` (W2); `git grep 'review fixcheck'` finds only `agents/rf-qa.md` and `agents/rf-qa-qualitative.md`. The stoprule pieces exist only under `~/.claude/` (Task 1 report `issue-549-pr-impact.md`, section 2).

## 3. Cycle 2: findings-v2 in reflect's Tier 2 shadow panel

The v2 side-car runs only when all of these hold:
- `/sc:reflect` runs with `--t2-engine shadow`;
- the run is UC-1, a pre-execution review;
- the final tier is 2.

Under the default `--t2-engine legacy` the panel code is never called (`sc-reflect-protocol/SKILL.md`, section 4.3a). Workflow calls reflect with defaults, so a workflow run never reaches this path.

```mermaid
flowchart TD
    classDef caller fill:#e8f0fe,stroke:#4a6fa5
    classDef cmd fill:#fff4d6,stroke:#b08a00
    classDef agent fill:#e6f4ea,stroke:#2e7d32
    classDef cli fill:#f3e8fd,stroke:#6a1b9a
    classDef data fill:#eeeeee,stroke:#616161
    classDef legacy fill:#fff8e1,stroke:#8d6e63
    classDef off fill:#ffffff,stroke:#999999,stroke-dasharray: 5 5

    U["👤 User: /sc:reflect --mode pre --t2-engine shadow"]:::caller
    WF["🤖 /sc:workflow Wave 4 (skill sc-workflow-protocol) runs /sc:reflect --mode pre with default flags: engine legacy; at quick depth it passes --depth quick (PR 969), so Tier 1 only. Never reaches the v2 path"]:::caller
    CMD["📄 command: src/superclaude/commands/reflect.md, then Skill sc-reflect-protocol"]:::cmd
    W02["🤖 Waves 0 to 2: alias routing, budget, T1 card, coverage map, blind calibration of the T1 card (agent confidence-calibrator), rubric; grounding via auggie and codegraph; agent reuse-auditor"]:::agent
    T2{"final tier 2 and --t2-engine shadow?"}
    LEG3["🟫 LEGACY, authoritative. Wave 3 reviewer rotation: agents reflect-reviewer (read-only), one card each"]:::legacy
    LEG3C["🟫 Wave 3C blind calibration: agent confidence-calibrator scores each card"]:::legacy
    LEG4["🟫 Wave 4 debate and merge: Skill sc-adversarial-protocol, Mode A (agents debate-orchestrator, merge-executor), writes adversarial/merged-verdict.yaml"]:::legacy
    LEG5["🟫 Wave 5 evidence gate: agent evidence-validator re-reads cited lines and drops unfounded items"]:::legacy
    OUT["✅ REPORT.md, return-contract.yaml (contract 1.9.0, checked by cli/reflect/panel_lint.py), audit.log"]:::legacy

    S1["⚙️ Shadow step 1: superclaude review panel resolve --template @reflect-pre --kind first --env anthropic-only --hard-exclude-class EXECUTOR --strict-distinct; then superclaude review manifest init --schema-id review-panel/1 --schema-id findings-v2 (manifest review-panel-manifest/1)"]:::cli
    S2["Step 2: parity of (persona, model class) between panel/resolution.json and the legacy rotation; recorded, never blocks"]:::data
    S3["Step 3: legacy briefs plus ONE extra line from refs/reviewer-spec.md asking for a findings-v2 block; same reflect-reviewer dispatch; manifest advance dispatched, collected"]:::agent
    S4["⚙️ Step 4: parse each card's Findings block section with findings_v2.parse_block; record findings_block_compliance_rate; one bounded re-ask for the block only; the orchestrator never edits a finding"]:::cli
    S5["Step 5: the calibrator brief gets one extra line: per-finding confidence map calibration: per_finding (F1: 0.85); write panel/cards/reviewer-N.md"]:::agent
    S6["⚙️ Step 6: write panel/coverage.json (assigned and observed rows); run superclaude review cluster (cluster.py, path-aware) and superclaude review verify-citations (verify_cmd.py, writes panel/precheck.json reread_set)"]:::cli
    S7["Step 7: legacy debate runs unchanged; record judge identity"]:::data
    S8["⚙️ Step 8: after the evidence validator, write panel/kept-ids.txt; superclaude review cluster --kept (clusters_kept pass)"]:::cli
    S9["Step 9: identity source observed or requested-pinned; flag identity_mismatch_suspected"]:::data
    S10["⚙️ Step 10: superclaude review manifest advance --stage published (records hashes, rewrites nothing). All panel output stays under OUTPUT/panel/ and telemetry"]:::cli

    CC["⬜ offline: cli/review/card_convert.py converts recorded legacy cards to findings-v2 lines (replay tests)"]:::off
    ENS["⬜ Python Tier 2 ensemble: cli/reflect/ensemble.py drives cli/swarm (dispatch_wave1, normalize_wave2, reduce_wave3); no import of cli/review. Its exact link to the skill's Wave 3 is not traced here"]:::off

    U --> CMD
    WF -.-> CMD
    CMD --> W02 --> T2
    T2 -- "no: legacy only" --> LEG3
    T2 -- "yes: legacy plus side-car" --> LEG3
    T2 -- "yes" --> S1
    LEG3 --> LEG3C --> LEG4 --> LEG5 --> OUT
    S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8 --> S9 --> S10
    LEG3 -. "same cards" .-> S3
    LEG3C -. "same calibrator" .-> S5
    LEG4 -. "same debate" .-> S7
    S6 -. "flagged citations join the re-read set" .-> LEG5
    LEG5 -. "kept ids" .-> S8
    OUT -. "hashes" .-> S10
    CC -.-> S4
    ENS -.-> LEG3
```

Legend: brown = legacy path that decides the verdict; purple = `superclaude review` CLI; green = agents; grey = records; dashed = off the live path.

Sources: `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 4.3a (rules D1 to D5 and the ten shadow-mode steps), `git grep` counts of `reflect-reviewer`, `confidence-calibrator`, `evidence-validator`, `reuse-auditor`, `sc-adversarial-protocol` in that skill; `src/superclaude/cli/review/cluster.py`, `cluster_cmd.py`, `verify_cmd.py`, `manifest.py`, `card_convert.py`; `src/superclaude/skills/sc-workflow-protocol/SKILL.md` line 91; `src/superclaude/cli/reflect/ensemble.py` (per Task 1 report `issue-549-pr-impact.md`).

## 4. How the two formats relate

```mermaid
classDiagram
    class Core_shared_by_v1_and_v2 {
      id : 1-16 chars, unique in the block
      severity : CRITICAL or MAJOR or MINOR
      blocking : bool, MINOR never blocking
      category : contradiction, unpassable-check, data-loss, safety, missing-requirement, other
      claim : at most 300 chars
      refs : up to 8 requirement ids
      anchor2 : optional second exact quote
    }
    class FindingsV1 {
      anchor : REQUIRED exact quote 12-200 chars
      extra keys : not checked
    }
    class PriorLine_v1_only {
      prior : finding id from the prior report
      status : resolved or open or regressed
    }
    class FixMapV1 {
      id : blocking id
      action : applied or rejected
      reason
    }
    class ReviewLedger1 {
      row status : open, resolved_check, resolved, regressed, deferred
      verdict
      Reviser brief ids
    }
    class FindingsV2 {
      anchor : optional when citations exist
      citations : 1-8 Citation
      lens : spec, reflect-pre, reflect-post
      deviation_class : authorized, necessary, drift, regression, none
      reflect_category : ordering, acceptance, coverage, contradiction, risk, deviation
      coverage_rows : row ids from the assigned slice
      self_confidence : 0 to 1
      channel : defect, grounding-gap, advisory
      calibrated_confidence : FORBIDDEN in the line
      prior lines : REJECTED
    }
    class Citation {
      role : plan, spec, source, test, diff, artifact
      path : repo-relative, no .. and not absolute
      line_start, line_end : 1 to n, start not after end
      quote : optional, 12-200 chars
    }
    Core_shared_by_v1_and_v2 <|-- FindingsV1
    Core_shared_by_v1_and_v2 <|-- FindingsV2
    FindingsV1 ..> PriorLine_v1_only : re-review block also holds
    FindingsV1 --> ReviewLedger1 : review merge
    FixMapV1 --> ReviewLedger1 : review ledger revise
    FindingsV2 "1" o-- "1..8" Citation
```

## 5. What v2 adds, field by field

### 5.1 What is really identical

The block container is the same: a `## Findings block` heading, a fenced block, one JSON object per line. Only the fence's info string differs (`findings-v1` against `findings-v2`). v2 reuses v1's code for its id pattern, severity list, category list, block finder and length checks: `findings_v2.py` imports `_ID`, `SEVERITIES`, `CATEGORIES`, `_blocks_after` and `_check_flat` from `findings.py`.

These seven fields carry exactly the same rules in both checkers (`findings.py` `_check_finding`; `findings_v2.py` `check_finding`):

| Field | Rule in both | What it means |
|---|---|---|
| `id` | 1 to 16 characters, `^[A-Za-z0-9][A-Za-z0-9._-]{0,15}$`, unique in the block | The finding's handle; the ledger and the Reviser brief refer to it |
| `severity` | CRITICAL, MAJOR or MINOR | The reviewer's label |
| `blocking` | a boolean; a MINOR finding can never be blocking | Whether this finding can fail the review (consequence grading, PR 582) |
| `category` | contradiction, unpassable-check, data-loss, safety, missing-requirement, other | The kind of defect |
| `claim` | at most 300 characters after whitespace flattening | One sentence naming the wrong outcome |
| `refs` | a list of at most 8 strings | Requirement ids or section numbers the finding rests on |
| `anchor2` | optional, 12 to 200 characters | A second exact quote (the other side of a contradiction) |

### 5.2 What is NOT identical: four rule changes, not just added fields

| # | v1 | v2 | Effect |
|---|---|---|---|
| 1 | `anchor` (an exact quote of the wrong text, 12 to 200 characters) is required | `anchor` is optional when `citations` is present; a finding needs an anchor or citations | v2 can point at evidence by file and line instead of by quoting. A v1 reader would reject an anchor-less v2 line |
| 2 | Prior lines are accepted (`{"prior": "F3", "status": "resolved"}`) | Prior lines are refused ("findings-v2 does not accept prior lines") | v2 has no re-review memory: it cannot say "finding F3 from last round is now fixed". This is the lifecycle the ledger and the 3-review cap depend on |
| 3 | An empty block means "no findings" and is valid | An empty, closed block is valid only when the reviewer was assigned coverage rows and reports every one as observed | v2 does not accept "I found nothing" on its own. The reviewer must also show what it looked at |
| 4 | MAJOR may be non-blocking (consequence grading) | When `reflect_category` is set, blocking must equal "severity is not MINOR": every MAJOR is blocking, every MINOR is not | For reflect-categorized findings, v2 undoes the PR 582 distinction between a blocking MAJOR and a Medium MAJOR |

Two smaller differences:
- v2 parsing reports a **state** (`complete`, `truncated`, `invalid`; callers add `failed` and `timed_out`), and `ok` is true only when the state is complete. v1 reports `ok` plus errors.
- v1 checks no unknown keys, so v1 would accept a v2 line that still carries an `anchor` and ignore its extra keys. This is read from the code, not run.

### 5.3 The seven extra fields

| Field | Allowed values | What it represents | What it starts or enables | Used by today |
|---|---|---|---|---|
| `citations` | 1 to 8 objects `{role, path, line_start, line_end, quote?}`; `role` one of plan, spec, source, test, diff, artifact; `path` repo-relative (no `..`, not absolute); line numbers from 1, start not after end; `quote` optional, 12 to 200 characters | Where the evidence is, as a file and line range plus what kind of document it is | (1) `superclaude review verify-citations` reads each cited file and flags missing-file, out-of-range or quote-not-found. Flagged citations join the evidence validator's re-read list. (2) `review cluster` matches the same defect across reviewers by **path plus line span within 3 lines**, not by quote text. (3) The cluster fingerprint is built from the primary citation | `verify_cmd.py`, `cluster.py`, `cluster_cmd.py`, `card_convert.py` |
| `lens` | spec, reflect-pre, reflect-post (per line, or set for the whole block; the two must agree) | Which review produced the finding: a spec review, a plan review before execution, or an audit after execution | It chooses the **primary citation role** for clustering: plan for reflect-pre, source or diff for reflect-post, spec for spec. reflect-post makes `deviation_class` required. A `spec` lens exists, so v2 was designed with spec reviews in mind | `cluster.py` (`PRIMARY_ROLES`) |
| `deviation_class` | authorized, necessary, drift, regression, none | Reflect's post-execution taxonomy: was a difference between plan and result allowed, necessary, accidental drift, or a regression | Required under lens reflect-post and for `reflect_category` deviation. Clustering treats two findings with different non-null classes as not the same defect and marks the cluster disputed. It is part of the fingerprint | `cluster.py`, `card_convert.py` |
| `reflect_category` | ordering, acceptance, coverage, contradiction, risk, deviation; each allows only certain v1 categories (ordering to other, acceptance to unpassable-check, coverage to missing-requirement, contradiction to contradiction, risk to safety or other, deviation to other) | Reflect's own vocabulary for plan defects, mapped onto v1's category list | It forces severity and blocking to agree (rule change 4) and needs `deviation_class` for deviation | `card_convert.py` (sets it when converting a recorded card) |
| `coverage_rows` | a list of row ids, each inside the reviewer's assigned coverage slice | Which rows of the coverage map (the parts of the plan or spec this reviewer was told to check) the finding belongs to | With the observed rows in `panel/coverage.json`, it makes an empty block valid (rule change 3). A row outside the assigned slice is rejected | `cluster_cmd.py`, `verify_cmd.py` (through `coverage_context`) |
| `self_confidence` | a number from 0 to 1 | The reviewer's own confidence in the finding | Nothing yet. `calibrated_confidence` is forbidden in the line, because calibration is done separately by the confidence-calibrator agent in a `calibration: per_finding` map, which the clustering uses for support and weights | **No consumer found** (`git grep self_confidence` hits only `findings_v2.py`) |
| `channel` | defect, grounding-gap, advisory (absent means defect) | Is this a real defect, a gap in the evidence the reviewer was given, or advice? | Nothing yet. The helper `channel_of` exists, but nothing calls it | **No consumer found** (`git grep channel_of` hits only `findings_v2.py`) |

### 5.4 What v2 brings to the table, in plain terms

1. **Checkable evidence.** v1 proves a finding by quoting the document. v2 can point at any file in the repo by path and line, and a script can check that the file and lines exist and that the quote is there. This is what lets a review of a plan cite the source code, a test or a diff.
2. **Better cross-reviewer matching.** v1 matches the same defect from two reviewers by similar anchor text. v2 matches by the same file and nearby lines, the same requirement ids and a compatible deviation class. Disagreements show up as "disputed" clusters with a support score from the calibrated confidences.
3. **Proof of coverage.** A reviewer that reports nothing must show which assigned rows it checked. This guards against a lazy or truncated reviewer passing as "clean".
4. **Reflect's vocabulary.** Lens, deviation class and reflect category carry reflect's pre and post review taxonomy without changing v1's category list.
5. **Room for later features that are not wired up.** `channel` would separate defects from evidence gaps and advice. `self_confidence` would let a reviewer's own confidence sit beside the calibrator's. Neither is read by anything today.

What v2 does **not** bring: a memory across rounds. No prior lines, no ledger, no fix map, no `resolved_check` state, no 3-review cap logic. In the repo today, v2 lives in a one-pass review that decides nothing (shadow mode).

## 6. Primitives inventory

| Primitive | Kind | v1 cycle | v2 cycle | File |
|---|---|---|---|---|
| `/sc:spec-panel` | command | yes (entry) | no | `src/superclaude/commands/spec-panel.md` |
| document review loop prompts | rule file | yes (hard gate) | no | `src/superclaude/rules/prompts/document_review_loop_prompts.md` |
| `/sc:cli-eval` (W2) | command and skill | caller | no | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` |
| `rf-qa`, `rf-qa-qualitative` | agents | re-check procedure; they call `review fixcheck` | no | `src/superclaude/agents/rf-qa.md`, `rf-qa-qualitative.md` |
| `/sc:spec-panel-stoprule`, `sc-spec-panel-stoprule-protocol`, `finding-grader`, `sc-review-ledger` | command, skills, agent | variant, installed only | no | `~/.claude/` only |
| `/sc:reflect` | command | no | yes (entry) | `src/superclaude/commands/reflect.md` |
| `sc-reflect-protocol` | skill | no | yes | `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `refs/reviewer-spec.md` |
| `/sc:workflow` (Wave 4) | command and skill | no | caller, but never reaches v2 (default engine legacy) | `src/superclaude/skills/sc-workflow-protocol/SKILL.md` |
| `reflect-reviewer` | agent | no | yes (writes the cards) | `src/superclaude/agents/reflect-reviewer.md` |
| `confidence-calibrator` | agent | no | yes (per-finding confidence) | `src/superclaude/agents/confidence-calibrator.md` |
| `evidence-validator` | agent | no | yes (re-reads flagged citations) | `src/superclaude/agents/evidence-validator.md` |
| `reuse-auditor` | agent | no | Tier 1 and 2 support | `src/superclaude/agents/reuse-auditor.md` |
| `sc-adversarial-protocol` with `debate-orchestrator`, `merge-executor` | skill and agents | no | yes (Wave 4 debate, legacy) | `src/superclaude/skills/sc-adversarial-protocol/` |
| `superclaude review panel resolve` | CLI | yes | yes (`@reflect-pre`) | `src/superclaude/cli/review/panel_cmd.py`, `panel.py` |
| `superclaude review merge` | CLI | yes | no | `merge_cmd.py` |
| `superclaude review ledger revise` (and `defer`, `verdict`, `capture`) | CLI | `revise` is named in the loop | no | `ledger_cmd.py`, `ledger.py` |
| `superclaude review fixcheck` | CLI | through rf-qa | no | `fixcheck_cmd.py`, `fixcheck.py` |
| `superclaude review manifest init`, `advance` | CLI | no | yes | `manifest_cmd.py`, `manifest.py` |
| `superclaude review cluster` | CLI | no | yes | `cluster_cmd.py`, `cluster.py` |
| `superclaude review verify-citations` | CLI | no | yes | `verify_cmd.py` |
| `superclaude review telemetry`, `safety-scan` | CLI | not named in either loop | not named | `telemetry_cmd.py`, `safety_cmd.py` (safety-scan is called by `sc-implement-protocol`) |
| `findings.py` (findings-v1, fixmap-v1) | format | yes | its core is reused | `src/superclaude/cli/review/findings.py` |
| `findings_v2.py` (findings-v2) | format | no | yes | `src/superclaude/cli/review/findings_v2.py` |
| `review-ledger/1` | format | yes | no | `ledger.py` |
| `review-panel/1`, `review-tiers/1`, `review-panel-resolution/1` | formats (panel template, tiers, resolution) | yes (`wonsol`) | yes (`reflect-pre` and others) | `panel.py`, `cli/review/data/` |
| `review-panel-manifest/1` | format | no | yes | `manifest.py` |
| reflect contract 1.9.0 and `panel_lint` | format and checker | no | yes (legacy output) | `src/superclaude/cli/reflect/panel_lint.py` |
| `card_convert.py` | converter | no | offline replay only | `src/superclaude/cli/review/card_convert.py` |

## 7. What this means for card D1

- **D1-a** (v1 plus the ledger shared, v2 as reflect's extension) keeps the only format that has a round-to-round memory as the core. v2 already uses v1's code and core fields, and a v2 line that keeps an `anchor` stays readable by a v1 reader.
- **D1-b** (v2 shared) would give spec-panel checkable citations, path-aware matching and proof of coverage. But it would first need prior lines, a ledger and a fix map added to v2, and two of v2's rule changes would hit spec-panel directly:
  - an empty review must show coverage;
  - with `reflect_category`, MAJOR means blocking.
- **Middle path, not on the card:** keep v1 plus the ledger as the core, and let spec-panel reviewers add v2-style `citations` and `lens: spec` as optional keys. v1 already ignores extra keys, and v2 already has a `spec` lens.

**Decision (Owner answer, 2026-12-01): `D1-a`.** The owner's words in chat were "D1-a and add a note".

- **Scope:** option a exactly as written on the card. `findings-v1` plus `review-ledger/1` is the one shared model; `findings-v2` stays reflect's extension built on v1; a digest field lets stoprule's report map into the ledger.
- **Recorded on GitHub:**
  - #992: settled row S9 in the body, the decision index and counts updated, and card D1 marked answered in the first comment;
  - the D1 rows of RP-4 (#1001), RP-5 (#1002) and RP-7 (#1004) marked answered.
- **Not part of the answer:** the middle path above (optional `citations` and coverage fields for spec-panel, with the reflect-only fields kept in reflect's adapter). It stays an agent suggestion that RP-4 may propose and the owner may accept separately.
- **Next steps it unlocks:** RP-4 plans the digest field. RP-5 builds it with a round-trip test; if that test cannot pass, card D1 is asked again.

## 9. History: which format came first, and what "legacy" means

The owner asked whether v1 is the new review panel and v2 the legacy one. The record says the opposite on age, and neither format is the legacy engine.

| Format or piece | Added | Commit and PR | Evidence |
|---|---|---|---|
| `findings.py` (findings-v1), `ledger.py`, `panel.py`, `merge_cmd.py` | 2026-11-11 | `9163bd1c7`, PR #498 "Merge 346Claude-integration into master (#346 review loop, @live7 panel, ccsession Tier 2b)" | `git log --diff-filter=A` on each file |
| `findings_v2.py` (findings-v2), `cluster.py`, `verify_cmd.py`, `manifest.py`, `card_convert.py` | 2026-11-12 | `d2d8a2d16`, PR #519 "reflect: Stage 0-2 of the Tier 2 review panel (measurement, dormant kernel, shadow mode)" | same; PR #519 body: "Default engine stays legacy ... findings-v2 and the panel stay dormant or shadow-only" |

**Neither file has changed since.** `git log` on `findings.py` and `findings_v2.py` shows only their adding commits on `origin/integration`.

**What v2 was designed to be.** The design behind PR #519 is `.dev/brainstorms/20261111T182026-reflect-tier2-panel-replacement/merged-requirements.md`, titled "Replacing /sc:reflect Tier 2 with the shared review panel: a layered kernel design". It chose architecture C, "the Layered Review Kernel": the kernel generalizes panel resolution, dispatch adapters, findings-v2 and deterministic clustering, and reflect keeps its briefs, calibration, evidence gate and debate. It calls findings-v2 "a strict superset of findings-v1 ... A v1 line is valid v2 by construction". The shipped checker matches that only for finding lines of a first review; it refuses v1's prior lines (section 5.2). The same document:
- rejected making reflect a full spec-panel loop (its option B), because reflect never revises the plan it reviews, so "rounds 2-3 would have nothing to verify";
- kept the ledger out of reflect ("The panel ledger is not used for reflect in Stages 0-4").

**What "legacy" means in the code.** `--t2-engine legacy` is reflect's original Tier 2 engine, which reads neither format:
- a rotation table of reviewers;
- reviewer cards written as YAML with `severity: blocking|minor`, categories `ordering|acceptance|deviation|coverage|risk` and `evidence: [plan:57, ...]` line references (design document, "maintenance unit" paragraph, citing a recorded card);
- the `/sc:adversarial` debate as the merge.

**Would D1-b have brought legacy elements into the shared engine? Partly.**
- **Legacy vocabulary.** Three v2 elements carry the legacy card vocabulary: `reflect_category` (its values are the legacy card categories); `deviation_class` (reflect's deviation taxonomy); and the rule that, with `reflect_category`, MAJOR must be blocking (the legacy two-value `blocking|minor` severity). `card_convert.py` exists to translate legacy cards into v2. Making v2 the shared core would have moved this reflect vocabulary into spec-panel's world.
- **Not legacy.** v2's path-aware `citations`, coverage proof and completion states are the newest parts of the engine. The design document built them to fix defects it verified in v1's machinery: the ledger row stores a line span with no file path, `review merge` takes a single document, and same-defect matching can merge line 10 of two different files.
- **The deciding gap was not legacy either.** v2 has no round-to-round memory because it was designed for reflect's single pass.

**Debt that D1-a keeps.** v1's ledger stays path-blind. The design document names the fix for any multi-file use: a ledger row with `citations[]` under a new `ledger/2` schema (its open item O-5). That is where the middle path above would land.

## 10. Not verified

- No code was run. The statement "v1 ignores extra keys" is read from `_check_finding`, which has no unknown-key check.
- How `cli/reflect/ensemble.py` relates to the skill's Wave 3 rotation was not traced.
- The stoprule files under `~/.claude/` were not read for this note.
- Whether any shadow run on disk used `channel` or `self_confidence` was not checked. Only `src/` and `tests/` were searched.
