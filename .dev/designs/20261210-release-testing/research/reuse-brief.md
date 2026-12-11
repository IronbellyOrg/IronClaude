# Reuse research: the shared brief for the four readers

Owner question (Clay, 11 Dec): did anyone check whether existing IronClaude skills or infrastructure already fill the roles and requirements of `/sc:release-testing`, so we extend them and do not build a second one? The design chose models for SHAPE only. This research compares ROLES.

Work from `/home/coder/workspaces/worktrees/IronClaude/release-testing-skill` (HEAD ae79e8ca6). READ-ONLY on everything except your one output file. No GitHub writes, no commits, no model override, no em or en dashes in what you write. Read each file with Read before you cite `file:line`. Use `uv run` for any python. Do not run install, update, tests that write outside /tmp.

The design under review: `.dev/designs/20261210-release-testing/design.md` (read sections 1 to 6, 9, 12 and 19; D5.3 and D5.6 hold the catalogue). Inventory of what ships: `.dev/designs/20261210-release-testing/research/inventory.md` (S10 lists existing tests and CI; S12 the 18 groups).

## The items to judge (every reader judges the items their files could cover; say "not my area" for the rest)

Scripts and what each does:
- `promote.sh check` (6 read-only lines: staging exists, X on development, X not already on staging, version files agree and `## [Unreleased]` empty and tag absent, merge-tree tree equality, release is ancestor), `promote.sh run` (bookmark push, PR via pr-submit, wait for `Tests` CI up to 30 min, approval wait, pinned `gh pr merge --match-head-commit`, verify `M^2 == X` and tree), `promote.sh merge` (same steps 3 and 4 for fix PRs).
- `file-tests.sh open` (find or create the one open parent issue `[RELEASE TEST] candidate <sha7>` that holds the commit in a marker, author filter, the lock), `file-tests.sh rows` (expand the catalogue into up to 49 sub-issues under the parent, with markers, read-back, orphan detection).
- `record.sh result` (post one evidence comment `RESULT <id> <sha> PASS|FAIL|SKIP` plus `FINDING` lines; refuses bad form, stale head, secrets, pass cap), `record.sh build` (compute row statuses and the binary verdict and coverage scorecard from comments), `record.sh post` (write the fixed Release Candidate Record comment; refuses GO over FAIL), `record.sh check` (the one read-only call `release` makes: prints `RECORD ok commit=.. version=.. parent=..` or `RECORD refuse why=..`).

Mechanisms:
- M1 parent issue plus one sub-issue per test row (GitHub issue types, `gh issue create --parent`), the parent as the only lock and state.
- M2 evidence comments (per row, by head commit, secret scan before posting).
- M3 grading: findings graded Blocking / Medium / Note by consequence (Decision, Missing, Safety), binary PASS/FAIL verdict decided only by Blocking findings and computed by a script, missing = failure.
- M4 waivers: written reason, bound to one commit, safety rows never waivable.
- M5 the fix loop capped at 2 fix cycles (3 passes) then escalate; bug issue plus fix PR through `/sc:pr-submit --monitor 3`; rerun only rows whose `paths` match.
- M6 the Release Candidate Record (a fixed comment on the parent) and the read-only `check` handoff to `release`.
- M7 the coverage test `tests/skills/test_release_testing_coverage.py` (every shipped command, skill, agent, hook, top-level CLI command is in exactly one catalogue row; names exist; step heading exists).
- M8 step files under `docs/testing/release/` (one per group, guide format Do / Expected result / Result, Tier A read-only, Tier B throwaway HOME, Tier C live session) reusing `docs/testing/v5.0.0/` guides by reference.
- M9 the pr-submit `--frozen-head` option (section 19).
- M10 the plugin-drift baseline and the `gh --repo` scan baseline (rows P1 and A6).

Catalogue rows. 18 groups (each a Tier A/B row `Gnn` and a Tier C row `GnnC`): G01 routing and help; G02 plan and implement; G03 review and reflect; G04 troubleshoot and analyze; G05 ideation, adversarial and panels; G06 PR, git, worktrees, closeout, post-release; G07 issue pipeline; G08 coordination and observability; G09 swarm; G10 eval and tier validation; G11 code quality, docs and audit; G12 code graph and project context; G13 research; G14 specialist agents and confidence; G15 freshness hooks; G16 guard and launch hooks; G17 session start and ccsession; G18 installer, doctor, MCP, version. 13 cross-cutting rows: C1 CI green on the staging head; B1 `uv build` and release notes file; U1 fresh install of the candidate (uses `docs/testing/v6.0.0/c-e2e-run.sh`); U2 upgrade over the Coder-pinned baseline; U3 `./update.sh` path; A1 user-edited file survives upgrade; A2 foreign or broken config survives; A3 containment (read-only `~/.claude`, symlinked commands dir); A4 no secret leaks (fake tokens); A5 hostile text in untrusted input (issue body and PR comment through `/sc:issue --claim` and pr-submit); A6 fork-only `--repo` static scan; P1 plugin copy drift; R1 review of the promotion PR by pr-submit.

## What to produce

Write your file with a header stub first, then fill it section by section. For EACH item you judge, one table row:

| item | existing thing found (exact command, file and line, or test path) | verdict | one line: what we call, or what changes there, or what you searched and found nothing |

Verdict is exactly one of: (a) an existing skill or tool already does this: use it by calling it (name the exact command or file); (b) an existing one does part: extend it (say what changes there); (c) nothing exists: build it (say exactly what you searched: paths and grep patterns).
Be honest and concrete: if a thing looks similar but does a different job, say why it cannot be called. If a thing could be called but only with a change, that is (b). Quote at most one short line per fact. At the end add "Surprises": anything in your files that contradicts a claim of the design (cite the design line) or that the design missed entirely and the owner should know.
Your report must end with the line `DONE <n> items judged`. Return only the path of your file.
