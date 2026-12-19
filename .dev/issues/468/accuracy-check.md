## Accuracy check for #468

**Verdict:** out_of_date

Checked against `origin/integration` at d42e1b241, and the pull requests merged since the issue was opened (1 relevant PR found in a 30-result sample; the 200-result lookup failed twice with HTTP 504, list truncated: yes).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "`--types` controls the wake condition of `check --wait`, not the contents of the returned FIFO delivery" | still true | `src/superclaude/core/WORKER-CONTRACT.md:110` ("`--types` only decides when a waiter wakes. A returned Delivery is the whole FIFO batch, replayed until `--ack`") |
| 2 | "Installed orchestration guidance: `~/.claude/skills/orchestration/SKILL.md`" | changed (not in the repo and not present under `~/.claude/skills` on this host; it belongs to Orca, delivered by `orca skills get orchestration`) | glob `**/orchestration/SKILL.md` under `~/.claude/skills` found nothing |
| 3 | "The notification producer's implementation location and ownership have not yet been established" | still true | no match for "orchestration message" anywhere under `src/`; only the coordinator wait command is in the repo (`WORKER-CONTRACT.md:108`) |
| 4 | Done-when: "An outstanding-decision ledger accumulates unresolved user questions..." | still true (not built) | no match for "decision ledger" / "outstanding decision" under `src/superclaude`; no question-store symbol found either (comment of 2026-11-24 names an existing dashboard question store; I did not find it by name under `src/superclaude`, so it may live outside `src/` or under another name: Not known yet) |
| 5 | "No product-code fix was implemented" / coordinator wait "timeout-only recheck cadence can be doubled" | changed | the wait is now a specified rule, `--timeout-ms 300000` (5 min) and a sweep at most once every 5 minutes (`WORKER-CONTRACT.md:108`, `:117`); liveness rules arrived via PR #434 per the 2026-11-24 comment |
| 6 | Comment 2026-11-24: "`src/superclaude/core/WORKER-CONTRACT.md:104` ... say the wait's type filter does not control what a delivery contains" | changed (line moved) | the statement is now at `WORKER-CONTRACT.md:110`; line 104 is the "starting value" paragraph |
| 7 | Done-when: "Routine checks do not print repetitive DONE/NEXT tables or empty-decision notices" | still true (no repo change); a user memory rule (orchestration decision ledger only) covers it outside the repo | no repo hit for the rule |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| #933 | feat(coordinator): bound API-error continuation to verified idle halts | `src/superclaude/core/WORKER-CONTRACT.md` | Edits the same contract; changes line numbers (claim 6). The "API-error" text is not in my local checkout (grep found none), so the checkout may lag `origin/integration`. Does not touch notification cadence. |
| #434 | docs(orca): add the v1 worker-liveness rules to the worker contract | `src/superclaude/core/WORKER-CONTRACT.md` | Added the wait command and sweep cadence (claims 1, 5). Merged before this check. |

Other commits since creation that edit `WORKER-CONTRACT.md` (92337992f, c48c786af, 784254002, 6fce3651b, 2ea524514, 4d3c0b126, per `scout.md`): none addresses notification noise, a coalescing rule or a decision ledger; only their effect on line numbers matters.

<!-- sc:issue:accuracy-check -->
