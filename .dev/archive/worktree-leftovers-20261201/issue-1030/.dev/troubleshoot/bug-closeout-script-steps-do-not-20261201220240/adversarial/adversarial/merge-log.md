# Merge Log

- Base: Variant 3 (variant-3-original.md)
- Plan: refactor-plan.md (10 planned changes)
- Output: /home/coder/workspaces/worktrees/IronClaude/issue-1030/.dev/troubleshoot/bug-closeout-script-steps-do-not-20261201220240/adversarial/merged-output.md

## Applied changes
| # | Status | Where in merged output | Before / after |
|---|---|---|---|
| 1 | Applied | Proposed change, placement 1 | Before: gate only. After: `ISSUE_N=$OPT_ISSUE` set before refusal (settle.sh:223 reason). |
| 2 | Applied | Placements 1 to 4, Test plan | Before: no failure tokens named. After: `issue_lookup_failed`, `EVIDENCE fail why=gh_failed`, `task_lookup_failed`, `entry_command_failed`. |
| 3 | Applied | Proposed change, first subsection | Before: "same token as the other proposals". After: token, predicate, fixed sentence, `refs/settle.md` rows. |
| 4 | Applied | Proposed change, "Files that change" | Before: short file list. After: docs, SKILL.md, result refs, `AUDIT_WHY_TOKENS`, whole-directory plugin copy. |
| 5 | Applied | Risks, item 4 | Before: "about ten". After: "at least ten", with the eight named caller lines including `:2894`. |
| 6 | Applied | Risks | Before: two risks, no mitigations. After: four risks, each with a mitigation. |
| 7 | Applied | Out of scope (new) | Four exclusions plus the optional `state` hardening note. |
| 8 | Applied | Terms (new) | `PRJ`, `tpr`, `ev_fail`, `not_reached`. |
| 9 | Applied | Test plan, Proposed change closing line | Before: "same ... as the other proposals". After: full matrix. |
| 10 | Applied | Assumptions (new) | A-001, A-002, A-003. |

## Not applied (per plan "Changes NOT Being Made")
S-002 shared `require_merged`, C-002 extra evidence read or move above `mktemp`, C-003 task gate before `not_reached`, C-004 `entry --pr` required at parse, A-001 option `state == MERGED`. None appear in the merged text as a proposal; the `state` option is mentioned only as an optional later hardening under Out of scope, as the plan records.

## Notes
- The base's "Documented constraints to honor" section is kept; the em dashes between citation and quote were written as hyphens to meet the no-dash rule. Quoted text is unchanged.
- No line numbers were added beyond those in the three variants and the plan. No file was Read in src or tests.
- Provenance: a header comment names the base; every section carries a Source comment.

## Validation
- Planned 10, applied 10, skipped 0.
- Structural integrity: PASS (one H1; H2 sections Problem statement, Proposed change, Evidence, Risks, Test plan, Out of scope, Terms, Assumptions, Documented constraints to honor; H3 only under Proposed change and Documented constraints; no gaps).
- Internal references: total 4, resolved 4, broken 0 (Test plan section, Risks item 1, A-001, A-002).
- Dash scan: 0 em or en dashes.
- New contradictions: 0. Entry `--pr` is optional at parse and required only after the `--match differs` check, so `:2905` and `:3134` stay passing; `:2901` and `:2894` are listed as needing updates. No text requires `--pr` at parse time.
- Pending item: A-001 live `gh pr view` check was not run (needs permission).

