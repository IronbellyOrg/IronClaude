# /sc:analyze report: src/superclaude/skills (focus architecture, depth quick)

Run: `/sc:analyze src/superclaude/skills --focus architecture --depth quick --unattended --report-dir .dev/issuecleanup/a716/1/analyze`
Purpose: compare master with the asks of issues 782 (C1), 783 (C2) and 784 (C3) of umbrella issue 716.
Codegraph: index_state=fresh, checked_at=2026-11-24T21:00:13Z; degraded: graph:partial (status reports 139037 unresolved references from an interrupted index run); no graph lookup was used, every finding below rests on Grep and Read.

## Metrics (Grep and Read, master HEAD f2894fc44)

| Measure | Value |
|---|---|
| Skill folders with a numbered `## Waves` or file table, lazy `refs/`, `templates/` | 2 of the protocol skills checked: `sc-issue-protocol`, `sc-closeout-protocol` |
| `sc-coordinator-protocol` folder or `/sc:coordinator` command | absent (no hit outside `.dev/`) |
| `tests/coordinator/` | absent |
| `E-NO-GRANT` in `src/`, `tests/`, `WORKER-CONTRACT.md` | 0 hits |
| `## Activation` heading in any `SKILL.md` | 0 hits; present in command files (`src/superclaude/commands/closeout.md:85`) |

## Findings

| # | Severity | Finding | Evidence |
|---|---|---|---|
| A1 | Medium | Layout pattern the three issues ask for already exists twice and is tested; the coordinator copy is the only missing piece. | `src/superclaude/skills/sc-issue-protocol/SKILL.md:24` (file table), `:52` (stub first), `:105` (return contract); `src/superclaude/skills/sc-closeout-protocol/SKILL.md:28,45,57,69` |
| A2 | Medium | Issue 782 says existing protocol skills already pass an Activation test on `SKILL.md`. They do not: Activation sits in the command file and is tested there. | `src/superclaude/commands/closeout.md:85`; `tests/commands/test_closeout_command.py:73-101`; `grep -rn '^#+ .*activation' src/superclaude/skills/*/SKILL.md` returns nothing |
| A3 | Medium | Both two-way tests exist as copyable code: file table (`tests/skills/test_closeout_protocol.py:3194`, `tests/skills/test_issue_protocol.py:147`) and STOP codes (`tests/skills/test_closeout_protocol.py:3213`). | same files |
| A4 | Low | STOP codes are shared across skills today (`E-NO-ORIGIN`, `E-FOREIGN-REPO`, `E-GH-AUTH` in both issue and closeout skills), so issue 783's "must not clash" needs a sharper rule: same code, same meaning. | `sc-issue-protocol/SKILL.md` Error handling table; `sc-closeout-protocol/SKILL.md:61,78-83` |
| A5 | Medium | The verbs half of issue 783 and the schema question of issue 784 depend on `superclaude coordinator` verbs (FR-26), which are NOT BUILT. | `.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md:62,228,497` (read-only copy at `/home/coder/workspaces/IronClaude/`) |
| A6 | Low | A return-contract vocabulary already in use for completion: `succeeded|failed|blocked|partial` in `superclaude issue-pipeline complete`. | `src/superclaude/cli/issue_pipeline/complete.py:51`; `src/superclaude/core/WORKER-CONTRACT.md:302` |

## Recommendations

1. Build C1 to C3 by copying the closeout skill's shape, not from the 655 design text (PR 700 removed it from master; SPEC.md Appendix B).
2. Correct the Activation expectation in 782 before building (command file, not skill file).
3. Narrow 783 to the skill's own error table until the verbs exist; decide the 784 schema before coding.

## Not verified

- Local stage prerequisites S13 to S15 of the plan and requirement R38 (not found in the plan files read).
- Whether any unpushed branch already holds coordinator work.
