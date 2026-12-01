Make /sc:workflow pass its depth to the /sc:reflect call it makes (GitHub issue 898, IronbellyOrg/IronClaude).

Evidence from the scratch run (.dev/issues/898/evidence.md): a /sc:workflow run with --depth quick calls `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` with defaults for every other flag. Reflect therefore runs at its default depth (standard), and a plan whose source has few labelled requirement IDs gets coverage_degraded: parsed-sparse, which forces Tier 2.

Requirements:

- A /sc:workflow run with --depth quick passes `--depth quick` explicitly to its Wave 4 /sc:reflect call, so the review stays in Tier 1 (reflect's SKILL.md Step 1B.2b says an explicit --depth quick overrides the parsed-sparse rule).
- /sc:workflow runs with --depth standard and --depth deep keep their current behaviour: their reflect call passes no --depth flag.
- The unattended call keeps passing `--unattended --output <report-dir>/nested/reflect-<n>/` and still passes no --remediate; with depth quick it also passes `--depth quick`.
- Change only the workflow protocol (src/superclaude/skills/sc-workflow-protocol/SKILL.md) and its tracked plugin mirror (plugins/superclaude/skills/sc-workflow-protocol/SKILL.md). Do not edit the issue claim summary or reflect's input (issue 899) and do not build the shared complexity system (issue 923).
- An automated regression check covers the quick path and the existing standard, deep and unattended calls, and fails without the change.
