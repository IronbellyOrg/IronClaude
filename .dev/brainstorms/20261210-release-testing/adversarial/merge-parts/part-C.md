## 7. Coder test template (separate item for the Coder repo)

<!-- Source: Base (original): intro and table C1 to C6 unchanged -->
This is the list for the Coder repo's own issue. Nothing here is designed beyond what the pin needs; all facts are from FGC 5 (read 10 Dec, UNVERIFIED where marked there).

| # | Coder-repo change | Why |
|---|---|---|
| C1 | New template folder, a copy of `templates/VSCode-AIDev02/` (99 files), whose `image/Dockerfile.coder` `ARG IRONCLAUDE_GIT_SHA=` line (line 289 today) holds the staging commit. Name is the Coder owners' choice. Whether two templates can share one `image/` folder: UNVERIFIED | The pin is a source line and no build argument exists (`main.tf:110-121`), so a second pin needs a second Dockerfile |
| C2 | `coder-template-main.yml` and `coder-ci-push.yml` (the AIDev02 name is hardcoded about 20 and 15 times): push the new template on merge to `main` the way every non-AIDev02 name is pushed (`coder templates push`, no proof). Recommend that over the promote-after-proof path | It is a test template, not the users' default; the proof path is built for one name |
| C3 | One new workflow with `workflow_dispatch` input `sha`: check it is 40 lowercase hex and is the head of the IronClaude staging role, rewrite only that ARG line with the monitor's own `sed` shape (`ironclaude-upstream-monitor.yml:131`), open a PR that a person merges (the monitor never merges either) | This is how "the pin moves when a fix lands" is done by one command |
| C4 | `test-48-ironclaude-provenance.sh` and its fixture allow exactly one concrete sha in the one Dockerfile; extend to one per template Dockerfile. Decide `test-74` and `test-75` (block sync) | They would fail on a second pin |
| C5 | Leave `.github/upstream-monitor/renovate-global.json5:105` alone (one exact path), so the staging template never follows the release role | Staging must not track the release role |
| C6 | Update `coder-automation-routes.yaml` and its inventory test, `CODEOWNERS`, `ironclaude-pipx-probe.yml:95`, `docs/operations/aidev02-operator.md`, `docs/operations/upstream-monitor.md` | They name the one template |

<!-- Source: Variant 3 (backend), Section ref: 7, merged per Change #26 -->
**D7.1 The skill reads the pin and prints the commands; a person runs them.** After a fix PR merges and the staging head becomes `M2`, the skill reads the pin (`gh api repos/IronbellyOrg/Coder/contents/<Dockerfile path>`, read only). If it is not `M2`, the skill prints `gh workflow run <C3 workflow> --repo IronbellyOrg/Coder -f sha=<M2>` and `coder update <workspace>` and runs neither. A person runs the first, merges the pin PR it opens (the template then pushes itself, C2), and runs the second (a workspace gets a new image only by update). Rows with `where = Coder test template` stay `RERUN` (D6.2) until their evidence carries `coder_pin=match`; a pin other than `M2` makes them MISSING, never PASS. The skill writes to the Coder repo by no path (question 7).

<!-- Source: Base (original, modified): stand-in evidence and S9 `n/a` replace "S9 stays MISSING until P5 or a waiver" (INV-016, Shared decision 14) -->
**D7.2 Coder rows before the Coder template exists.** Rows with `where = Coder test template` (S1, S2, S3, S5, S6, S9, M2) run as a stand-in: a person or agent in a logged-in session with the candidate installed runs them (FTC 5), and the evidence line carries `where=stand-in`. S9 has no stand-in: it is `n/a` with the recorded reason "Coder test template not built yet", leaves the selection (D5.2) and costs no waiver. A stand-in row without evidence is MISSING, so the verdict is INCOMPLETE (D5.3). A waiver is never used for "not built yet" (D5.4): five blocking Coder rows and a cap of 2 waivers would make every early go impossible. UNVERIFIED: whether a tester can create a workspace from an inactive template version without C1 (FGC 5.4 item 8).

## 8. The Release Candidate Record

<!-- Source: Base (original): D8.1 -->
**D8.1 Where it lives: a comment on the candidate's parent issue.** One comment starts with `<!-- sc:release-testing record commit=<40-hex> decision=GO|NO-GO -->` and holds one fenced YAML block (the fixed `templates/record.md`). A repo file would be a commit, which changes the staging head the record names; the issue body can be edited by anyone; a comment has an author and a date, and history stays. The parent is found by its marker (section 3).

<!-- Source: Base (original, modified): `computed` and `by_criterion` dropped; `verdict`, per-row `comment_id` and `result_sha256` added per Change #27; no digest, no `lastEditedAt` -->
**D8.2 Fields (exact, under key `release_candidate_record`).**
```
schema: 1                      scorecard: v1
commit: <40-hex staging head tested>     tree: <40-hex tree of that commit>
source_commit: <40-hex daily commit promoted>   promotion_pr: <n>   version: X.Y.Z
parent_issue: <n>              tier: light|full
selected_by: [every, paths:<glob hits>, count:<n>, judgment:<reason>]
rows: [{id, blocks, status PASS|FAIL|SKIP|WAIVED|MISSING|STALE, evidence_commit, issue, comment_id, result_sha256}]
not_applicable: [{row, reason}]
score: {value, minimum}
hard_failures: []              known_issues: [<id of each failed or missing `no` row>]
waivers: [{row, head, by, reason}]
fixes: [{pr, merge_commit, rows_rerun: [ids]}]
coder_template: {pin_commit, template_version} | none
verdict: PASS|FAIL|INCOMPLETE (D5.3)
owner_decision: GO|NO-GO   decided_by: <login>   decided_at: <UTC time>
```
`commit` and `tree` serve `release`'s exact-commit and tested-tree checks (`release-procedure.md:119-121` live). `blocks` and `status` ride in each row so `check` recomputes the score without the catalogue (D5.2). `comment_id` and `result_sha256` bind a row to its evidence comment (D4.2); a row with no evidence carries neither.

<!-- Source: Base (original, modified): `computed` replaced by `verdict`; GO only on PASS -->
**D8.3 How the owner's decision enters: build, ask in chat, one post.** `record.sh build` prints the record with `verdict` and the hard failures, waivers and known issues, and writes nothing. The session shows it in plain words and asks the owner for go or no-go in chat (never the pop-up tool). Only then does `record.sh post` write one comment with `owner_decision` set. GO can be written only when `verdict` is PASS; NO-GO can always be written and is posted too. A FAIL or INCOMPLETE verdict is not turned into GO by the owner; the way out is a fix and rerun (D6.2) or a waiver of a `yes` row (D5.4).

<!-- Source: Variant 3 (backend), Section ref: 8; Variant 2 (analyzer), Section ref: 8; merged per Change #27 (Shared decision 8) -->
**D8.4 How `release` reads it: one read-only call, `record.sh check`.** `release` runs `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh check --staging <role> --remote <role> --repo <fork> --head <40-hex>` (the project `.claude/` copy in a dev checkout). `check` reads the live staging head itself, so `--head` is optional for a person and always passed by `release`. It finds the newest record comment on the open or just-closed candidate parent and prints exactly one line:
- Exit 0: `RECORD ok commit=<sha> version=X.Y.Z score=NN parent=<n>`.
- Exit 1: `RECORD refuse why=<token>`.
- Exit 2: `RECORD unknown why=<token>` (a read failed; never GO).

Tokens: `none` (no record on the parent), `head_moved` (the record's commit differs from the live head, or from `--head` when given), `nogo` (owner decision NO-GO, or recomputed verdict FAIL), `incomplete` (recomputed verdict INCOMPLETE), `author_untrusted` (comment author is not the parent issue's author), `row_changed` (a row's evidence comment is missing or its hash differs, or the written `verdict` differs from the recomputed one), `scorecard_version` (the script does not know the scorecard version; the line says to score again), `read_failed` (exit 2). `check` recomputes verdict and score from the record's own rows (D5.2, D5.3).

`release` treats exit 1, exit 2, a missing script, any other nonzero exit and any output without a `RECORD ok` line as refuse. Immediately before it merges it runs `check --head <the sha it pins with --match-head-commit>`, and it merges only that sha: a fix landing in between fails the merge instead of shipping an untested head. `release` never parses YAML, so the record format can change without changing `release`. Brief 3 may counter by reading the comment itself; then it must pin the same tokens.

<!-- Source: Base (original, modified): author rule now "equals the parent's author" (Variant 2, Section 8) -->
**D8.5 Honest limit.** The agents run under the owner's own `gh` login, so `author_untrusted` stops other accounts but cannot tell an agent's comment from the owner's, and no script can know the owner said go in chat. The protection is the rule set above plus the printed record the owner read; the row evidence stays on GitHub for anyone to audit.

<!-- Source: Base (original, modified): D8.6 replaced per Change #28 (Variant 2, Section 8; INV-020) -->
**D8.6 Closing issue 429's gate and the parent.** (1) Issue 429 closes through `/sc:closeout` after the negative-case tests exist (missing row, stale head, changed row, high score with a failed `hard` row, third waiver, waiver of a `hard` row, record from another author, GO over a non-PASS verdict) and one scratch-repository rehearsal ran a candidate. The closing note lists what the rehearsal did not cover: the real repo's `Test` issue type, the staging ruleset and the `Tests` trigger on staging (D2.8). The skill's PR does not carry `Closes #429`. (2) Per release the gate is closed by `RECORD ok` for the head. The parent stays open until `release` tags and closes it with the tag link; closing at go would lift the skill's own one-candidate guard (D2.7).

<!-- Source: Variant 3 (backend), Section ref: 8; Variant 2 (analyzer), Section ref: 8; merged per Change #27 -->
**D8.7 What brief 3 (release) must accept.**
1. Call `record.sh check` before any merge with `--head <the sha pinned with --match-head-commit>`, and merge only that sha.
2. A missing script, a nonzero exit of any kind, or output without a `RECORD ok` line is refuse (D8.4).
3. Run release-prep (version bump, changelog) on daily before testing (D2.6), so the tested commit is the shipped commit.
4. Close the parent at the tag with the tag link, and keep the merge-back that brings staging fixes into daily with its check that staging is contained in daily (D6.4).

## 9. Boundary with post-release

<!-- Source: Base (original, modified): item 2 says C tests the tag URL and item 5 lets post-release read the record URL (Variant 2, Section 9), per Change #29 -->
**Proposal to brief 4 (accept or counter).**
1. **release-testing owns "what must pass before the tag".** That includes everything workstreams D and E tried to cover (user and sysop hand tests). The catalogue replaces the hand-test guides: a human row's steps are its `how` column, filed as that row's sub-issue (D3.3), and its proof is the evidence comment. No `docs/testing/<version>/user/` or `/sysop/` guide folder and no per-release guide is written any more.
2. **post-release keeps workstreams A (user docs), B (technical docs) and C (the install and deploy run on the real tag).** C stays because only after the tag does a real tag URL exist, and it is the one check that the shipped tag installs; it tests the tag URL, not a sha. Because release-testing already ran U1 to U4 on the same tree, brief 4 can shrink C to the single new-user scenario from the tag URL; that is brief 4's call.
3. **post-release stops writing D and E.** Files that name them today (live grep for the template names, "Workstream D" and "hand-test"): `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, `refs/workstream-playbook.md`, `templates/post-release-report.md`, the guide templates `user-test-guide.md` and `sysop-test-guide.md`, `src/superclaude/core/HOW-WE-WORK.md` (the post-release row, live line 353, and one routing sentence) and its plugin copy, `tests/recommend/fixtures/routing_refresh_cases.json`, and `tests/unit/test_cli_install.py` (UNVERIFIED why that one matches). Those edits are brief 4's to list and make; I make none of them.
4. **The two guide templates are not moved.** My skill does not use them, so brief 4 may delete them or leave them; `templates/test-body.md` has the same four parts (FTC 3).
5. **Order, and the one interface.** release-testing runs before `release`; post-release runs after the tag and reads the tag, merge commit and version from `release` (brief 3 handoff). It needs nothing from release-testing; workstream C may read the record URL on the parent for its report, and `record.sh check` (D8.4) is the only interface.
6. **Where a counter would hurt.** If post-release keeps writing D and E, a release gets two test sets that disagree on pass criteria. For a surface the catalogue lacks, the fix is a new catalogue row, not a guide.

## 10. Registration list

<!-- Source: Base (original, modified): the three tests checked live on 10 Dec; negative record tests, fake `gh` and `git`, no branch name in scripts and the grep line added, per Change #29 -->
All paths from the repo root; list taken from FSM 4 and re-checked on 10 Dec against the live tests named.

1. Create `src/superclaude/commands/release-testing.md` (frontmatter `name: release-testing`, `---` first line, ends with a blocking `## Activation` naming `Skill sc:release-testing-protocol`) and `src/superclaude/skills/sc-release-testing-protocol/` (D1.3). No `src/superclaude/` path inside them: name `~/.claude/skills/sc-release-testing-protocol/...` and the project `.claude/` copy. Set no `model:` in either frontmatter: `tests/skills/test_model_alias_policy.py::test_frontmatter_model_is_an_alias_when_present` (exists) allows only an alias.
2. `src/superclaude/core/HOW-WE-WORK.md`: one job row of 8 cells after the post-release row (live line 353 is the model), then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. The row's notes may only name `/sc:` tokens and flags that exist in the command file (`tests/core/test_how_we_work_routing_table.py`). `_EXPECTED_IDS` (exists, line 58) is a subset check: a new row id needs no edit. `_OTHER_COMMANDS` (exists, line 27) must equal the Other table: a job row needs no edit, an Other-table row would.
3. `tests/recommend/test_routing_refresh.py:37`: add `"release-testing"` to `_POST_REFRESH_ADDITIONS` (live: the set holds `closeout`, `coordinator`, ... `worktrees` today). The test fails until this is done.
4. Worker eligibility (never-as-worker, D1.6): add `/sc:release-testing` to `src/superclaude/core/WORKER-CONTRACT.md:24` and to `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py` (tuple at line 978). Whether that test also pins `gh` lines of closeout's scripts (named at lines 2890 and 2892) so that ours must be added: UNVERIFIED.
5. New tests, copying `tests/commands/test_closeout_command.py` and `tests/skills/test_closeout_protocol.py`: command frontmatter, Options rows, STOP rules before Activation, no `src/superclaude/` path, Will and Will Not bullets equal the skill's. Plus the catalogue parse test (D5.6); script tests with a fake `gh` and a thin `git` wrapper first on `PATH`, as the closeout test does, for every `promote.sh check` and `record.sh check` token; the negative cases of D8.6; and a check that no script holds a branch name. `tests/commands/test_routing_plugin_parity.py` needs the guide copy of item 2; a command copy under `plugins/` is not required (FSM 4 item 6).
6. `CHANGELOG.md` entry; `docs/user-guide/commands.md` row and section; a design doc `docs/designs/sc-release-testing.md`; the command-count line of the developer guide.
7. `make sync-dev` then `make verify-sync` (glob based, nothing to register); never stage `.claude/` mirrors.
8. Open the PR with `/sc:pr-submit --monitor 3` only. If it touches a gate or validator file, the body needs a "## Generator-Constraint Considered" section.
9. Not in this skill's PR: `release-procedure.md` and `tests/docs/test_release_procedure.py` (brief 3), the post-release files of section 9 (brief 4), P1 to P4 of D2.8 (brief 1 or one issue), the Coder items of section 7.
10. Before every commit: `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` and justify each hit against the repo CLAUDE.md rule.

## 11. Deliberately left out

<!-- Source: Base (original, modified): union of the base list, the Variant 2 and Variant 3 lists and every row of the plan's "Changes NOT Being Made", de-duplicated, per Change #30 -->
**Shape and scripts**
- **A fourth script `install-run.sh`; two big scripts `candidate.sh` and `score.sh`.** 12 files and 3 scripts fit the brief's ceiling (question 4).
- **Flags `--full`, `--extra`, `--abandon`, `--dry-run`, `--unattended`, a phase flag, seven named states.** `--supersede` covers abandon, a rerun resumes, `check` and `select` already read only, and the skill is never-as-worker (D1.6).
- **A state file, local journal, score history, database, dashboard, runner or plugin system.** GitHub is the state and the history; a second source drifts.
- **A parent flag on `/sc:issue --create`.** It would change a 242-line skill for one caller; `gh issue create --parent` is two lines.
- **A plugin copy of the command; copying `skill_template.md`.** Not required (FSM 4 item 6); that template scaffolds removed commands.

**Promotion, candidate and flow-back**
- **A mechanical merge pause** (freeze label, temporary ruleset, toggle, merge queue). None exists, the toggle removes protection, the bookmark (D2.3) makes it unnecessary (question 3).
- **Fast-forward by direct push, fetch-and-reset, candidate tags, a per-release branch.** They bypass the staging ruleset or the PR check; the owner ruled out candidate tags.
- **A lock against two sessions starting at once.** GitHub has none; `candidate_open` (D2.7) is enough.
- **The version-bump fallback (prep PR into staging after the tests, `post_test_paths`).** Considered and cut: it needs a "prep paths only" rule in `check` and tests a tree that is not the shipped one (question 1).
- **Version bump, changelog, tag, GitHub release and merge-back text inside this skill.** That is release-prep and `release` (D2.6); this skill only checks them (row Q4).
- **Flow-back after every fix or at once for a `hard` fix; automatic conflict resolution; an automatic merge of the Coder pin PR; the skill writing to the Coder repo.** Each costs a daily review or adds a risk or an outward action (D6.4, D7.1; questions 7 and 8).

**Rows, evidence and scoring**
- **The six-criterion weights table, category weights, per-row point weights, partial credit, fitted weights.** No data to fit; row weight comes from `blocks` (D5.1).
- **Waived rows leaving the denominator.** Waiving would lift the score (V2's own case rose from 77.8 to 100.0).
- **A time estimate per tier or row.** The only ones were never run (FTC 5).
- **A second runner or second-agent rerun; a transcript sha256 on local disk.** They double cost or cannot be checked from another machine; the control is scripted rows, the per-row comment hash and the owner reading the record.
- **Rows cut:** RB1 scans, RB6, RB7, RB10 (reflect, parked), RB11, RB5 parts (b) to (d), Tier C live-session steps as separate tests (S4 and S5 cover them), guide steps D04, D10, D11, D13, the paid suite `tests/paid/` (costs money), macOS and arm64 (never tested before, RB3; a new row if the owner names them), G1, G2 and G9 (stay in `release`), V3 T17 and T27 (T27 folds into A8), and the concurrent-install half of A5.
- **A `Tested at:` sha in the sub-issue body** (the body must not change per head; the evidence line carries the sha, D4.2) and **workers posting evidence** (the worker contract lets only the coordinator write to an issue, Shared decision 3).
- **Blocked-by links to order rows; the watcher trigger label on any row.** Links stop claims, the label starts the watcher; only a failed row is blocked by its own bug (D3.5).

**Record and owner decision**
- **A whole-record digest, `catalogue_digest`, `lastEditedAt`.** An unkeyed digest only catches accidents and `lastEditedAt` is UNVERIFIED in `gh --json`; the per-row hash covers the real risk (D8.2).
- **Enforced owner identity for go and waivers** (reactions, signed comments). Agents and the owner share a login: false comfort (D8.5).
- **Closing the parent at go.** It lifts the one-candidate guard and `release` would then refuse with `head_moved` after a second promotion (D8.6).
- **Hand-test guides D and E and sysop guides from this skill; abort and rollback of the release; docs follow-through.** Rows replace the guides (section 9); the rest belongs to `release` and post-release.

## 12. Open questions for the owner

<!-- Source: Base (original, modified): the 12 questions of Change #30; Variant 2 Section 12 (fourth script, rehearsal), Variant 3 Section 12 (when 429 closes, human rows, Coder rows) merged -->
Each: my recommendation first, then what each answer does.

1. **Where do the version bump and changelog land?** Recommend: on daily before promotion (D2.6).
   - Before: the tested commit is the shipped commit; brief 3 runs release-prep first.
   - After the tests: a prep PR into staging; version strings reach users untested and `release` must accept a differing tree.
2. **Approvals on the staging ruleset?** Recommend: PR required, 0 approvals, `Tests` required if the plan allows (UNVERIFIED).
   - 0: an agent can promote and merge fixes alone; the human gate is the release PR.
   - 1: a second person for every promotion and fix PR; a one-agent run stalls (PR 1248 merged with none, FGC 4.2).
3. **Merge pause?** Recommend: none, bookmark only (D2.4).
   - None: nothing to build, daily keeps moving.
   - A notice: one line in the promotion PR body; nothing enforces it.
   - A mechanical pause: an untried ruleset trick (UNVERIFIED) that blocks the admin too.
4. **A fourth script, `install-run.sh`?** Recommend: not yet; add it if the first candidate shows the install hazards (D4.1 U1 to U4 notes) rebuilt by hand.
   - Not yet: 12 files and 3 scripts; the agent runs install scenarios from the row text.
   - Now: repeatable scripted scenarios, at the price of a 13th file and a fourth script.
5. **When does issue 429 close?** Recommend: after the negative-case tests and one scratch-repository rehearsal, through `/sc:closeout` (D8.6).
   - That: the closing note lists what the rehearsal did not cover.
   - When the skill's PR merges: delivered at once, but the gate has never run.
   - After the first real PASS record: safest, and 429 stays open for weeks.
6. **Pass mark 90 and a cap of 2 waivers?** Recommend: both, revised after three candidates (judgment, UNVERIFIED).
   - 95: one missed row in the light tier can fail a candidate.
   - 80: a missing live check could pass on score (the `hard` and `yes` rules still stop it).
   - A cap of 1 leaves the owner little room; above 2, more rows ship waived.
7. **Who runs the Coder pin dispatch and merges its PR?** Recommend: the skill prints the commands, a person runs them and merges (D7.1).
   - The skill runs the dispatch: a faster loop, but it holds a token for the Coder repo.
   - An automatic merge: every fix round is automatic, but bots never merge today and Coder has no required checks (403, FGC 5.2).
8. **Who reviews the flow-back PR into daily?** Recommend: a second person; the owner's admin bypass only for zero fixes (empty content diff).
   - Second person: an audit trail, but a one-agent run waits (the skill's login cannot approve its own PR, INV-005).
   - Admin bypass always: fast, but daily's review rule is skipped for real fixes.
9. **Coder rows before the Coder template exists?** Recommend: stand-in evidence and S9 `n/a`, no waiver (D7.2).
   - Stand-in: releases are not held up; the evidence line says `where=stand-in`.
   - Waivers: a cap of 2 cannot cover five blocking Coder rows.
   - Block until the template exists: safest, nothing ships until then.
10. **Are the tier signals and the 50-commit trigger right?** Recommend: keep both (UNVERIFIED, from 175 PRs, FTC 5); revisit after three runs.
    - More signals or a lower number: more full-tier runs (about 3.5 hours, never run).
    - Drop the size trigger: only paths and the version step choose, so a large docs-only release stays light.
11. **Human rows that agents could claim?** Recommend: accept the stated limit (marker, title and body say human; nothing stops the shared login).
    - Accept: no new field.
    - Add a Project field or label: a mechanical block, but more to maintain and a change to the claim rules.
12. **Is the first real candidate a scratch-repository rehearsal?** Recommend: yes, as issue 826 did, before 429 closes (D2.8 P6).
    - Yes: finds `--parent`, record-reading and worker-row problems cheaply.
    - No: the first real promotion is the rehearsal.

**UNVERIFIED in this document.** That `gh issue create --parent` and `--type Test` work end to end; that `/sc:pr-submit` accepts the staging role as `--base`; that `/sc:issue --claim` can start from the staging head and a claimed worker can run a test row; that a free-plan ruleset accepts a required `Tests` check; that a closing keyword in a fix PR into staging does not close the bug; that `claude -p` can run a slash command for S1; every A row's expected behaviour (each is a first draft); the 50-commit and 3-round numbers; the 90 minimum; the Coder facts marked so in FGC 5.4; time per tier.
