# Code analysis: review entry points and ledger boundaries

## Scope and method

Following the Discover, Scan, Evaluate, Recommend and Report flow of `/sc:analyze`, without a depth override. Target: `src/superclaude/cli/review/` and the four caller files named by issue #998. Additional boundary checks covered spec-panel's command, newly committed stoprule, retired commands, and the RP-1 baseline record.

Comparison ref: `origin/integration`, commit `1148b90fab69851192de71e8073d09910b3e5d26`. This Coordinator checkout is older: workflow's quick-depth change, spec-panel's Diffgate wording, the stoprule package and RP-1 record must be read from integration objects. Local files were used only where target comparisons established agreement for the relevant material.

Codegraph: index_state=fresh, checked_at=2026-12-02T05:08:05Z; degraded: graph:unlisted

Access: cli. The guarded readiness check found no running indexer, CLI status reported up to date, and version was 1.6.2. No Codegraph MCP lookup or Augment tool was exposed to this worker. Per the command's fallback rules, the analysis used Glob, Grep, Read and read-only git objects, not CLI graph lookups. The graph describes the local checkout, not a substitute for inspecting the integration ref.

## Discovery and metrics

- 20 top-level Python modules in the shared review package. Eleven optional command-module names in its registration tuple; nine corresponding command files exist, while `lint_cmd.py` and `estimate_cmd.py` do not.
- Four requested caller routes confirmed as instruction-level integrations; they are not four unconditional Python callers.
- Additional review-helper references occur in implement, managed-workspace and rf-qa sources. A caller map claiming package-wide completeness must distinguish those from panel-resolution routes.
- Four distinct review/evaluation ledger examples were verified, but the historical #487 cross-compare's precise four-item list was not available. Additional execution and reflect diagnostic ledgers prove that four is not an exhaustive repository-wide count.
- No dynamic analysis, lint, sync or tests ran. The historical baseline is evidence of RP-1, not a fresh validation of RP-2.

## Architecture and caller map

| Route | Verified chain | Conditions and authority |
|---|---|---|
| spec-panel | `src/superclaude/commands/spec-panel.md`, Review-loop prompts hard gate, requires the installed prompt; `src/superclaude/rules/prompts/document_review_loop_prompts.md`, Review panel section, instructs `review panel resolve`, `review merge`, then `review ledger revise` after revision | The prompt gate covers re-review and accepting/writing review/revise briefs. This is agent-executed CLI orchestration, not a direct Python import. The command has changed through #1048; cite integration. |
| reflect shadow | `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 4.3a shadow steps, instructs panel resolve, manifest init/advance, cluster, verify-citations | UC-1, final Tier 2 and effective shadow only. Default legacy never invokes the panel; UC-2 accepts and ignores the flag for now. Legacy debate and stable contract 1.9.0 remain authoritative. |
| workflow via reflect | `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, Wave 4, invokes reflect pre with defaults | #969 adds explicit quick depth for quick workflow. That path never calls the panel. Other workflow depths use reflect's default engine, also legacy; a direct workflow-to-kernel arrow would mislead. Show the reflect call plus the separate shadow condition, not default execution. |
| cli-eval via spec-panel | `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, CREATE W2, invokes command-only spec-panel in critique mode | Reuses spec-panel's route indirectly. It is not a Skill call. The precise invocation precedes the issue's cited line 85. |

Shared CLI layer: `src/superclaude/cli/review/__init__.py` creates the review Click group and imports optional modules, then registers their commands. `panel_cmd.py` delegates to panel resolution code. `merge_cmd.py` reads reports and document text, loads or creates the typed ledger, calls `merge_round`, renders the merged report and saves the ledger. `ledger.py` owns typed finding status and the cap-based PASS/REVISE/ESCALATE decision.

Retired routes: #629 removed cli-portify's package, command, skill and main registration; #632 removed the roadmap/tasklist/sprint family; #633 introduced retirement of old installed files. `install_retired_data.py` lists tasklist and cli-portify commands and skills. Retirement applies to those command surfaces, not workflow-generated tasklist documents.

New sibling route: #1035 committed spec-panel-stoprule and its skill/script. Its sealed report ledger and computed verdict are separate from shared `review-ledger/1`. The glossary must not imply it is already an adapter to the common runtime ledger or still exists only outside the repository.

## Ledger glossary evidence

These are four verified, distinct review/evaluation uses. They are not asserted to be the exact four intended by the unavailable historical cross-compare.

| Meaning | Source | Records and purpose | Not interchangeable with |
|---|---|---|---|
| Runtime review finding ledger | `src/superclaude/cli/review/ledger.py`, `ledger_cmd.py`, `merge_cmd.py` | JSON schema `review-ledger/1`; rounds and finding rows, states open/resolved_check/resolved/regressed/deferred; reviser state and loop decision | An answer key used to score an experiment |
| Ground-truth defect catalogue | `.dev/research/346-review-loop-experiments/p17/ledger.json` | Known defects, severity, source lines, wrong outcome and `is_fixed_when`; evaluates whether final specs fix known defects | A reviewer's newly emitted findings or execution progress |
| Recipe Ledger / Sweep Sheet evidence ledger | `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/scaffold/ledgerv1.py` | `ledger-v1` rows for assigned items with OK/PROBLEM/UNSURE and quote evidence; reader, quote checking, linking, demotion and promotion | The common typed status-transition store; this remains experimental code |
| Stoprule sealed claim ledger | Integration `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, The ledger and Failure table | Fenced `stoprule-ledger` JSON lines; reviewer claim/prior/checked records, seals and script records; computed verdict checked against the sealed report | The `review-ledger/1` format or an assumption that reviewers may hand-write the verdict |

Other meanings require explicit qualification rather than silent omission: managed execution's sibling `progress.md`, reflect's deviation ledger, runtime-surface edge ledger and reachability ledger. Their existence makes the phrase “four meanings in this code base” too broad. The exact historical set is **Not known yet**. A small reference document can name its chosen four review/evaluation meanings and add a short disambiguation note, without deciding any mapping or finding-model policy.

## Prioritized findings

### Medium: the predecessor and baseline wording is stale

RP-1 #997 is closed and #1055 is the integration tip. The requested contract-version test already exists inside the selected reflect suite. #520 and #549 are closed. Repeating prerequisite work or planning another closure would add unnecessary work.

Recommendation: start RP-2 from the merged RP-1 record and preserve its acceptance policy: all G-A passes, or no new failures against its zero-failure baseline when a failure is demonstrably unrelated. Record a new integration commit and fresh output for RP-2 rather than copying historical counts.

### Medium: indirect/default caller distinction can produce a false map

Workflow calls reflect but does not select shadow; quick explicitly stays Tier 1. Reflect shadow is non-authoritative measurement, not the default verdict engine. Cli-eval reaches spec-panel as a command. A map with four unconditional arrows would conceal these constraints.

Recommendation: use a small table separating direct helper use, transitive command/skill use, activation conditions and verdict authority. Include the extra helper entry points discovered by the source sweep, or explicitly scope the four-row map to the G1 panel routes.

### Medium: glossary scope is underspecified and has changed since drafting

The issue does not name its four historical meanings, and the cited cross-compare is absent from integration's tracked paths and this checkout. Stoprule now ships in source after #1035. There are more than four repository-wide ledger uses.

Recommendation: label each concrete format and purpose; do not invent a four-way equivalence or a migration decision. Note the unavailable provenance. Keep finding-model unification for RP-5 and do not change stoprule or experiments in this docs-only issue.

### Low: optional command names can be mistaken for installed commands

`lint_cmd` and `estimate_cmd` are listed but no corresponding review modules exist. The loader intentionally skips an absent optional module, while re-raising a missing dependency inside an existing one. Their presence in the tuple is not an active CLI surface.

Recommendation: document the distinction. Do not add implementations or remove names as part of RP-2. Placeholder ownership is **Not known yet**.

### Low: line-only references will drift

The issue's cli-eval line 85 is explanatory text, with the actual call at 83-84. Workflow's line 91 remains relevant but its content changed through quick-depth routing. The Coordinator command is older than integration.

Recommendation: date the document, name the checked integration commit, include section/symbol names beside line ranges and verify all references immediately before the documentation PR.

## Quality, security and performance assessment

Quality and architecture are the load-bearing concerns: documentation could accidentally claim authority or reachability the current code does not provide. No new security vulnerability or performance defect was established by this targeted static pass. That is not a security audit or runtime performance measurement. The proposed change is one documentation file and needs no new runtime abstraction, schema, dependency or code.

## Minimal implementation and validation roadmap

1. Use `docs/reference/review-panel-callers.md` as the sole requested product change, under the issue's estimated 300-line budget. Record the integration commit/date, kernel entry layer, four G1 chains with conditions, relevant helper/sibling routes and retired surfaces.
2. Add the glossary with concrete source links and format names; state the historical-four uncertainty and distinguish execution/diagnostic ledgers. Record the two absent optional command modules without fixing them.
3. Recheck every cited target path and line, and confirm that each claimed call is a real instruction or registration rather than a mention in a test, comment or working record. Review the spec-panel and stoprule changes already merged in #1048 and #1035.
4. In the implementation session, run the issue's G-A order: sync-dev, verify-sync, lint, the five named pytest paths, and the verdict-function count. The RP-1 contract test is already collected by `tests/cli/reflect`. Compare failures with the RP-1 record, which has none. No fresh gate result is claimed here.
5. Check that the product diff contains only the allowed reference document, then follow the issue's owner-approval and fork PR rules. This analysis grants no outward-action consent.

## Limits

The historical #487 cross-compare was not recovered, so its exact four-item glossary remains unknown. This pass verified representative ledger implementations and instruction chains, not every function body in all 20 modules. Capped scout PR file lists were supplemented with integration path history; they were not treated as complete no-change proof. No runtime tracing, test execution, source edit, GitHub write or other repository interaction was performed.
