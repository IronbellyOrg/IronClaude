## Analysis for #1339: workflow plan gate and task-template adoption

**Verdict:** out_of_date — the re-test and scope decisions are complete, but the selected wording is not shipped on the checked integration revision.

Checked against `origin/integration` at `266a3680efd7da95aca7b6b4910973193537009d`, after `git fetch origin`. This is the `/sc:analyze` Discover → Scan → Evaluate → Recommend → Report pass at its default depth, with no depth override. The file began from the accuracy-check template; no analysis-specific template exists in the issue-protocol template directory, so the evidence table and merged-PR section are retained and the analysis command's required assessment/recommendations are added.

Codegraph: index_state=fresh, checked_at=2026-12-13T23:27:02Z; degraded: graph:unlisted

Graph access: CLI readiness only, version 1.6.2, worktree root `/home/coder/workspaces/worktrees/IronClaude/Coordinator`. No codegraph lookup or Augment search tools were exposed. The command requires the Glob/Grep/Read fallback for CLI-only access; the graph indexes the older local checkout rather than integration, so no graph result is used as remote-revision evidence. Read-only Git comparisons established that the workflow skill, five target Markdown files and four non-installer requested guard files match integration. The installer guard was read separately with `git show origin/integration:tests/unit/test_cli_install.py`, because the local copy has unrelated output-style resource-list differences. PR #1337's new checklist test was also read directly from integration, not assumed present locally.

### Discover: files and data flow

One subsystem is affected: workflow plan authoring and its shipped copies. Existing workflow synthesis reads the bundled task template; gating then reads `quality-gates.md`. Therefore a gate-only edit would teach rejection without teaching the author the passing bullet shape, and a template-only edit would omit the explicit gate rules. No runtime command parser, hook implementation, archive helper, schema version, installer API or new flag needs changing.

Inventory: five text delivery files (two gate copies; three template copies), five named existing regression files, the workflow consumer skill, the five supplied evidence files and the old Tasks 8–9 specification. Current copy equality was checked by SHA-256: both gates match, and all three templates match. No target-path changes appeared in integration's history since issue creation. The old proposed launch-context test module and fixture directory do not exist on integration.

### Scan and evaluate

| # | Claim or condition checked | Status today / severity | Evidence |
|---|---|---|---|
| 1 | The selected gate clauses and delivery-evidence exception exist | Missing / Medium implementation gap against the new scope, not a newly discovered runtime failure | `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` and its plugin mirror contain schema, `Covers:` and structural checks only. Their delivery-file paragraph still has the unqualified verification-only-task ban. |
| 2 | The plan author is taught the selected start-state shape | Missing / Medium implementation gap | All three `00_mdtm_template_simple_task.md` copies have the existing authoring comment, `Covers:` rule and generic verification ban, but no launch-context rule, evidence-result grammar, worked example or counter-example. |
| 3 | Existing tests prove A1b is present | Not established / Medium regression gap | `test_workflow_command.py` guards schema, template installation, mirror equality and task authoring; `test_workflow_criteria_citation.py` guards REQ/Covers rules and copy equality. Neither pins A1b. The old `tests/skills/test_launch_contexts.py` was never delivered. |
| 4 | The tested payload is ready to paste unchanged | Changed / Low shipping defect | `evidence/adopt-text.md` contains the brittle “template line 18” sentence. Old Task 8 explicitly requires “it is defined in the task template's authoring comment” instead. Preserve the rest of the selected treatment and its teaching example. |
| 5 | Existing guards can be relaxed to make adoption pass | Not justified / Medium compatibility concern | The criteria-citation test keeps the `Covers:` gate after the no-checkbox line. Remediation-source tests depend on both checkbox and numbered-list rejection. Lifecycle tests parse the first YAML block and forbid inline comments there. Authoring guards retain `executor-owned`, `./artifacts/`, `repo-relative` and no status fields. None conflicts with the narrow exception if inserted carefully. |
| 6 | O-1 still prevents this issue's plugin scope | Changed / informational | The original plan still says NOT RECORDED, but comment 7682519722 records the later go for this change only. Do not broaden it into adoption of brainstorm/design/PR-table changes or permission to mutate the historical package. |
| 7 | The successful re-test proves real workflow behavior | Not established / Medium evidence limit | `evidence/protocol.md`, section 9: isolated single-call approximations, not real workflow runs; tolerant scoring does not compare bullet cells to the source row; same model for answers and blind grading; baseline false alarms unmeasured. Strict A1b and blind A1b results agree, but those limits remain. |
| 8 | The original two-file/under-120-line scope is unchanged | Changed files, unresolved bound / Low planning concern | The later comment adds templates and a wording test. It does not explicitly lift the original diff bound. Measure before submission; if the full treatment cannot fit, report the conflict rather than replacing it with the failed one-liner or deleting the worked example. |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #1337 | docs(pr-template): add the launch-contexts and real-host checklist lines (issue 1272) | `.github/PULL_REQUEST_TEMPLATE.md`, `tests/core/test_pr_template_launch_contexts.py`, historical task packages | Complete 105-file inventory checked. The only product/test changes are two checklist lines and their guard; no gate/template adoption. |
| #1341, #1340, #1338, #1336 | Sweep/asks follow-ups; chain-map docs; real-prompt evidence; approval-role change | Inventories recorded in `../accuracy-check.md` and `../scout.md` | No target overlap. Adjacent runtime or approval topics do not implement this authoring contract. |
| #1335 | Sweep worker checkout-root change | Engine/sweep paths and task records | Before creation; date-search inclusion only, no target overlap. |

### Quality, architecture, security and performance assessment

- Quality: preserve byte-equal groups and teach the writer the same contract the gate checks. The worked example is part of the successful treatment, not optional explanatory bulk: A1 without it still fails the strict reading on two cases, whereas A1b passes both readings.
- Architecture: the existing template/gate split is sufficient. Keep the schema and consumer skill unchanged. Tests may pin wording and copy equality without inventing a new production checker or importing evaluation scorers into the product.
- Security: no security code, credential handling or data migration is in scope. Keep source text as data, preserve the existing instruction not to copy commands from issue criteria, and keep the example explicitly fictional rather than treating its paths or command text as real execution targets. This was a scoped static pass, not a repository-wide security audit.
- Performance: no runtime hot path is changed. Prompt length increases, but real-run latency and token impact were not measured here; do not claim performance gains from the experiment.
- Metrics: five delivery text files in two equal-copy groups; five existing guard files reviewed; six scout PR results assessed, five after creation; 126 scored experimental calls recorded, zero void; A1b 6/6 discriminating cases at 3/3 each, 0/9 decoy false alarms, two clean cases at 3/3. No test execution or fresh model calls in this pass.

### Recommended implementation

Use the selected text from `../evidence/adopt-text.md`, not the older NO ADOPTION branch. Put clauses (a)–(d) in schema-min after the existing criteria-citation bullet, so quick plans also get the rule; append the stable delivery-evidence reference to the delivery-file/final-verification paragraph. In the template comment, add the start-state/evidence authoring instructions and the tested worked example/counter-example, and extend the existing verification-only-task ban with only the named-source-state, unchanged-command, artifacts-only exception. Keep existing no-status/no-checkbox protections and copy each canonical edit to its distribution copies.

The gate must preserve all four tested checks: launch-surface tasks need a start-state bullet even without a source matrix; non-withdrawn rows map exactly once into task acceptance criteria with matching cells and task-owned evidence; a neighbouring merged requirements file (or the source provenance file when no neighbour exists) cannot lose launch rows or its not-applicable declaration; a not-applicable source cannot hide a runtime-id placeholder. Evidence instructions retain result/argv fields, exit code and output only for an actual run, an issue reference for not-run evidence, and `works` only for a same-session row.

Do not edit the old package in place or restart it: integration stores revision 082034 under `to-do/`, and its Tasks 8–9 note records no product edits for the previous NO ADOPTION result. Use that package for source mapping and the stable sentence only. Do not adopt the old broad replay/fixture work as an implicit new requirement.

### Test plan and acceptance evidence

Add a small wording regression under `tests/skills/` (filename not decided yet). It should fail against the pre-adoption gate/template texts and pass after adoption, pinning the four clauses, start-state fields, evidence outcomes, narrow exception, worked example and rejected extra-LC-id shape, plus absence of the brittle template-line reference. Reuse the existing byte-equality tests and add only any missing assertions. Wording tests prove the shipped instructions exist; they do not prove a model or a real workflow obeys them.

Run the five requested regression files after implementation: `tests/commands/test_workflow_command.py`, `tests/skills/test_workflow_criteria_citation.py`, `tests/unit/test_cli_install.py`, `tests/cli/reflect/test_remediation_source_template.py` and `tests/skills/test_task_workspace_lifecycle.py`, plus the new wording test. Preserve the issue's workflow-filtered skills check as an additional check, not as a substitute for this explicit set. Then follow the project's normal sync and verification procedure in the implementation checkout without staging generated `.claude/` mirrors. Check that brainstorm/design/PR-table files and old evaluation evidence are unchanged, and measure the changed-line bound before submission.

### Limits and next handoff

Priority remains Medium: planned follow-up with no failing command identified by this check. Estimated implementation/review effort is 6 hours in the workflow-authoring subsystem. The frozen protocol hash, manifest hash and extracted A1b payload hash were independently matched, but the five copied files are not a complete independent audit of all 51 original frozen files, every call log or archive persistence. No source edits, tests, sync, new evaluation, commit, push or GitHub write were performed. The next handoff should plan the narrow adoption from the tested text and latest scope, not repeat D1 or describe the experiment as pending.
