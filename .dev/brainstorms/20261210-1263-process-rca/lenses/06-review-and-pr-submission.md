# Lens 06: Review and PR submission (issue 1263 process RCA)

Tags: [V] VERIFIED (I opened it), [I] INFERRED, [U] UNVERIFIED, [M] MISSING. Paths are repo-relative to /home/coder/workspaces/worktrees/IronClaude/Coordinator. Reviewer text was re-fetched with `gh api repos/IronbellyOrg/IronClaude/{pulls/N/comments,pulls/N/reviews,issues/N/comments}`.

## 1. Stage and scope

Everything between "implementation committed" and "code on master": the PR body, the two bot reviewers (Augment, Codex), `/sc:pr-submit` (triggers them, fixes what they report), `/sc:auggie-review` (fallback and rubric), `/sc:reflect --mode post`, CI, and the release PR. Defined by:
- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and `refs/{severity-routing,finding-verify}.md`
- `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`, `refs/{severity-rubric,auggie-prompts}.md`
- `src/superclaude/skills/sc-reflect-protocol/SKILL.md` §3.2 and `refs/runtime-surface.md`
- `.github/PULL_REQUEST_TEMPLATE.md`, `.github/workflows/test.yml`, `AGENTS.md`, `docs/developer-guide/release-procedure.md`

## 2. Evidence reviewed

- PRs #1111, #1090, #977, #988, #1100, #1095, #1117, #1229: bodies, inline comments, reviews, issue comments, `mergedBy`, `reviewDecision`, times [V].
- The files in section 1; `git diff --numstat 49014b66e^ e60c45170`; `cli/asks/{relay,commands,net}.py`; `WORKER-CONTRACT.md:97-109`; Codex and Augment rule documentation (Tavily) [V].
- From `enrichment/codebase-context.md`, not re-opened: `tests/paid/harness.py:526-562`, the 92-Run count [U].

## 3. What this stage should have caught, and why that is partly fair

- `pr-submit` promises to fix verified findings of Medium or higher from two reviewers and to "verify each finding grounds in real code" (`SKILL.md:16-26`; `finding-verify.md:14-22`) [V]. It promises nothing about scenarios, so a fair expectation covers only what a bot can see in the diff.
- PR #1111 held a diff-visible contradiction: `--run` help says "Default: the Run bound to this terminal" (`cli/asks/commands.py:42`), while `net.py:17-47` creates the automation with `--fresh-session` and a prompt without `--run`; both files came in one commit (`net.py` 121 lines, `relay.py` 191) [V]. That a fresh Orca session has no bound Run is Orca behavior outside the repo [U], so only a reviewer told to ask would see it.
- Reviewers do test a stated claim against the system when it invites it: Augment on #1100 found that `/sc:sweep` `collect()` reads every worktree, contradicting the new scope wording (4775515477, 4775586569) [V]. "Check a stated default against its launch context" is fair once asked, unfair when unprompted.
- The release PR promises only that it "carries nothing new" (`release-procedure.md:41`; #1229 "Promotion only") [V]; no gate was promised to run the shipped commands.

## 4. What it actually checked

- #1111: eight bot reviews in four rounds, 02:00 to 02:32 [V]. Eleven bot inline findings [V]: ask detection, coverage, foreign-project filtering, Run scoping of the ledger. The three Run findings (4778884190, 4778969827, 4778973419) ask what happens once a scan has a Run id. None asks where `run_id = single_run(payload)` (`relay.py:235`) comes from when the sweep returns zero or several Runs [V]. The `None` branch is handled with a failure row (`relay.py:238-242`), so a diff reader sees "handled", not "the only path the automation takes" [I].
- Reviewers read beyond the diff: Codex traced `probes.collect()` (4778863042) [V]. They chase data flow downward from changed code; nobody asks upward who launches it, in what state [I].
- The #1111 body said C5 (the real automation) "is skipped because creating the real automation is the owner's call" and that INV-002 is open [V]. No reviewer reacted [V].
- #1111 additions: 1,338 `src`, 3,485 test, 16,570 `.dev` lines [V]; the code to review is about 6% [I].
- #1117 reviewers studied the automation launch for budget (4780696876) and start-time races (4780749337) [V], through a paid harness that adds `--run` [U].
- #977: Augment asked for a `run-list` preflight (4749687727) and for the "stop when several Runs exist" outcome to be pinned (4750286242) [V]. The rule (`WORKER-CONTRACT.md:102`) stops when `run-list` shows several. The review hardened the exactly-one branch and never asked about an actor with no bound Run [V text, I conclusion].
- #1111 merged 02:34:32; the Codex Security review ended 02:32:59 with a High advisory (4779086023) that none of the 10 owner replies answers; `mergeGateEnabled:false` [V].
- All eight PRs: `mergedBy=ironbelly` (also the account writing "Fixed in" replies), `reviewDecision=REVIEW_REQUIRED`: no independent human approval [V].
- PR bodies skip `.github/PULL_REQUEST_TEMPLATE.md`; the template itself asks only "How to verify this PR works" and has no environment or lifecycle item [V].
- `reflect --mode post` for 980, 755, 1094: no report [M] (searched `.dev/reflect`); `HOW-WE-WORK.md:80` calls it "an extra audit" [V]. `/sc:auggie-review` output: [M] (`.dev/reviews`); no decline comment on #1111, so the fallback did not fire [V]. `pr-submit` run logs: [M] (`.dev/pr-monitor`); that these PRs used it is [U].
- #1229: 10,342 changed files, 0 reviews. Codex code review at `199aa38` posted a P1 on `relay.py:112-114` (allowlist drops Orca-default worktrees); its security review failed on a usage limit; `has_unresolved_findings:true`; created 16:10:21, merged 16:42:21 [V]. It became issue 1238 (open) afterwards [V]. The procedure says not to use `pr-submit` here (`release-procedure.md:82`) [V].
- CI: pytest, swarm lanes, lint, `doctor-check` (`superclaude install`, `doctor`; `test.yml:144-188`); `doctor.py` has no `asks` hit; gate G7 runs `./update.sh`, a new session, `doctor`, `install --list`, `/sc:graph status` (`release-procedure.md:127`) [V]. Nothing ran `asks relay --send` in a fresh session before master [I].
- The cases (unbound, fresh session, restart, several Runs or projects) had to appear in the PR body, the reviewers' rules, or a CI step. All three are empty [V].

## 5. Why it missed (causal chain)

1. `pr-submit` gives the bots nothing but trigger phrases (`SKILL.md` Wave 6, S5a) [V]. The repo has no reviewer rules: `AGENTS.md` has no review section and there is no `.augment/` [V], although both bots document such files (`## Code Review Rules`; `.augment/code_review_guidelines.yaml`) [V]. The bots' defaults decide what they ask.
2. The unbound case is not a missing branch but a launch context where the existing branch is the only one taken [I]. Seeing it needs "a fresh automation session has no Run", which is in neither diff nor repo [U].
3. The skills' filters would drop such a finding. `auggie-review` wants a `file:line` in the diff hunks or the finding is "downgraded to context or dropped" (`SKILL.md:224`); the category list (`auggie-prompts.md:49`), rubric floors (`severity-rubric.md:70-87`) and focus blocks (`:92-104`) have no lifecycle or launch-context item [V]. `pr-submit` keeps a finding only if the defect "reproduces against the working-tree code" (`finding-verify.md:45-52`) [V]; a defect that depends on Orca does not reproduce from code, so it would end report-only [I].
4. The loop stops when findings stop, not when scenarios are covered [I]. "Clean" measures bot attention.
5. `reflect --mode post`, the one stage with an entry point notion, was optional and not run [M]. It marks Click commands and packaging entrypoints `DEGRADE` (`runtime-surface.md` §3a-b): it checks that a caller exists, not the state of the caller's session [V]. An automation prompt string is not a surface symbol [I].
6. No second pair of eyes, and a High security advisory unanswered at merge (section 4) [V].
7. The release PR reviews nothing new by design and excludes `pr-submit` [V]. Codex still found another relay defect there (worktree location) and it merged unresolved [V]: a fresh read finds environment gaps at random, with no list of environments to try [I].
8. #1111's body disclosed the gap; nothing turns "not proven live" into a merge condition [I].

## 6. Deficient characteristics

Never asked:
- D1. No reviewer input names launch contexts or lists entry points [V].
- D2. No environment or lifecycle item in the PR template; bodies skip it [V].
- D3. No rubric category for a stated default that fails in a launch context [V].
- D4. No gate runs a shipped command line verbatim in a clean session [V].
- D5. A disclosed "not proven live" item has no merge consequence [I].
- D6. `reflect --mode post` is optional and ignores launch state [V].
- D7. Release PRs have no review or smoke step for what they first expose [V].

Asked, answered wrongly or in part:
- W1. "Which Run" was asked of the ledger (which Run owns this row) and closed by a filter, not of the launcher (which Run does the caller have) [V text, I reading].
- W2. #977 pinned "several Runs: stop", giving contract and relay the same exactly-one assumption [V].
- W3. A High security advisory (#1111) and unresolved Codex state (#1229) did not block merge [V].

## 7. Refactor proposals (ranked)

**R1. A "Launch contexts" section in every PR body that touches a launcher, checked by CI.**
- Change: add a table (context x works / not run / not applicable x evidence; contexts: fresh session, no Run bound, restart, several Runs, several projects) to `.github/PULL_REQUEST_TEMPLATE.md`; add a path-triggered workflow modelled on `.github/workflows/contract3-generator-constraint-lint.yml` for files that create automations, hooks or launch prompts (for example `cli/**/net.py`); `pr-submit` Wave 0 fills it from the template. "Not run" rows name an issue.
- Cost: one template block, one small workflow, one Wave 0 sentence.
- Replay test: run the lint on the saved body of #1111 with the changed paths of `49014b66e`; it must fail (no section). A body with the table but an empty "no Run bound" evidence cell must also fail.
- Risk: prose fills the table; a cell without a command or test id counts as empty.

**R2. Repository-owned reviewer rules plus a runtime entry point list.**
- Change: `## Code Review Rules` in `AGENTS.md` and `.augment/code_review_guidelines.yaml`, generated from one source file: for any changed command, automation, hook or launch prompt, name each launch context from a new `docs/developer-guide/runtime-entry-points.md` and flag a default that needs state that context lacks. Add a `launch-context` category (floor Medium) to `refs/severity-rubric.md` and `refs/auggie-prompts.md`.
- Cost: low to write; the list needs an owner.
- Replay test: a unit test that fails when the rules section is absent, or when `git grep 'automations create'` finds a call with no row in the entry point list (`net.py:create_args` has none on the 980 artifacts). Bot behavior on the rules needs one live trial on `49014b66e` [U].
- Risk: Augment warns long guidelines lower quality; bots may ignore rules; the list goes stale without the grep test.

**R3. Merge and release gate on unresolved findings, plus a fresh-session smoke step.**
- Change: (a) `pr-submit` and the release procedure refuse a merge while the Codex state comment shows `has_unresolved_findings:true` unless the owner answers each finding in chat; (b) `doctor-check` (and G8) runs each shipped automation command line verbatim under `env -i`, with a fake `orca` listing two Runs, and with none bound.
- Cost: medium; the fake `orca` is the hard part.
- Replay test: on `199aa3860` the smoke step runs `superclaude asks relay --send`, exits 1 "no single Run to send to", and fails the job; (a) fails on the #1229 state comment.
- Risk: the fake drifts from the real CLI; (a) can stall a release over a wrong bot finding.

**R4. `reflect --mode post` with a "launcher" surface class.**
- Change: add the class (automation create, hook registration, launch prompt) to `refs/runtime-surface.md` §1; its row must state the session's Run binding, directory and environment; an unstated row is a blocking gap, not `DEGRADE`. Require the pass in `HOW-WE-WORK.md` step 9 for launcher paths.
- Cost: highest. Risk: static; Orca semantics stay outside the repo.
- Replay test: run it over `49014b66e^..e60c45170`; it must emit a gap row for `ironclaude-ask-net`.

## 8. Open questions and what I could not verify

- Whether a `--fresh-session` automation session has a bound Run in Orca [U]; it decides whether a bot could answer R2's rule.
- Whether Augment has dashboard rules outside the repo [U].
- Whether these PRs ran through `/sc:pr-submit` [U]; run logs are [M].
- Whether the owner knowingly overrode the High advisory at the #1111 merge, and whether G1-G9 ran for #1229 [U].
- Bot behavior on changed input (R1, R2) is untested [U]; the replay tests are script checks, not bot trials.
