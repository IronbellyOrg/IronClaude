# Analysis of `src/superclaude/agents/` for #572

Read-only pass on `origin/integration` at d06928211 with `git grep`. Codegraph was not used.

## Inventory

54 agent files (55 `.md` including README). New since the issue was filed: finding-grader, issue-estimator, issue-judge-t1, issue-judge-t2, issue-judge-t3, workflow-reviser.

## Who calls the rf-* agents today

| Agent | Callers in commands or skills | Other references |
|---|---|---|
| rf-qa | reflect, spec-panel, spec-panel-stoprule, sc-reflect-protocol | other rf-* agents, templates |
| rf-analyst, rf-assembler, rf-task-researcher, rf-qa-qualitative | reflect, sc-reflect-protocol | other rf-* agents, templates |
| rf-task-builder | none | rf-task-executor, rf-task-researcher, rf-team-lead, templates under `templates/documents/` and `templates/workflow/` |
| rf-task-executor, rf-team-lead | none | other rf-* agents, templates under `templates/documents/` and `templates/modularization-template-review/` |

## Known defects in kept agents

- `src/superclaude/agents/rf-task-builder.md:69-124, 319-378` still routes to the complex task template 02.
- `src/superclaude/agents/rf-qa.md:308` names the removed tech-research stage.

## Findings

- rf-task-executor, rf-team-lead and rf-task-builder have no command or skill caller; they are the first removal candidates, subject to cross-links in the other rf-* files, the templates and the installer test named in the 2026-11-24 comment.
- The eval agents are now used by `sc-cli-eval-protocol`, so the "held" note can be resolved.
- Six new agents need a disposition too.
- Removals are breaking changes and follow the #571 flow, one pull request each.

Not checked: hooks, core rules, tests and the plugin mirror; usage frequency; external projects.
