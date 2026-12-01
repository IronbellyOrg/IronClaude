2db9916c79fcfee0f8ab345c306b1f23864db8ad
Review one task for spec compliance.

Task brief: ## Task 3: Update the tier docs and the changelog

Depends on: Task 1

- `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md` section 1 (the paragraph that ends "sees Tiers 2, 3 and 4 only", l.73-75): add that the role limit applies to the person's own choices only and that a request made for an agent is served whatever the role, marked by the `x-claude-code-agent-id` header; also correct the Member list to Tiers 2, 2b, 3 and 4 (issue 932 notes it omits 2b).
- `src/superclaude/skills/ccsession-tag/README.md`, "Per-user tiers" (l.689 onward): the same two sentences, including that a person can also send the header and that this adds no exposure beyond an agent file naming the tier.
- `docs/reference/model-aliases.md`, section "Tier requests, named IDs and review seats" (l.21 onward): one sentence that an agent file may name a tier outside the owner's role and the shim serves it.
- `CHANGELOG.md` under `## [Unreleased]`: one entry headed `ccsession: agent requests are served outside the role tier limit (#932)`.

Acceptance criteria:
- T3.AC1: Each of the four files states the policy in the sentence above and none claims the picker or start tier changed.
- T3.AC2: `make verify-sync` and `make lint` pass; no file under `.claude/` other than `settings.json` is staged.
Global constraints: ## Constraints

- Change this repository only (`IronbellyOrg/IronClaude`); no Coder change. Do not touch `models.py` `user_access`/`tier_access` semantics: they still define the role limit for the person's own requests and for the picker.
- Edit `src/superclaude/` only; never stage `.claude/` mirrors (run `make sync-dev` and stage the `src/` side).
- Do not move the 12 agents of issue 916.
- The marker is the request header `x-claude-code-agent-id` with a non-empty value. Evidence: `.dev/research/932-agent-origin-20261201/capture-run1.txt` (Claude Code 2.1.333): every agent request has it, no main-loop request has it. A person can also send this header; that adds no exposure beyond what an agent file already gives (anyone can write an agent file naming any tier). State this plainly in the docs and the pull request.
Start sha: 2db9916c79fcfee0f8ab345c306b1f23864db8ad
Diff against the start snapshot: 
diff --git a/CHANGELOG.md b/CHANGELOG.md
index e0c7421f1..10a008563 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,10 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### ccsession: agent requests are served outside the role tier limit (#932)
+
+- The shim now serves a request made for an agent (Claude Code marks every agent request with the header `x-claude-code-agent-id`) from any defined tier or named model, whatever the person's Coder role, so an agent file may name a tier such as `claude-gw-tier1b` that a Member cannot pick. The person's own requests, the `/model` picker and the start tier keep the role limit and still get HTTP 400 `... is not available to ...`. The header is not authentication: a person can also send it, which adds no exposure beyond an agent file naming the tier. The tier lists in `MODEL-TIERS.md` now give the Member tiers as 2, 2b, 3 and 4. The shim writes one log line when it serves an agent request outside the role.
+
 ### ccsession: a failed profile lookup is no longer reported as an unknown profile (#879)
 
 - `ccsession --profile` now stops with exit 1 and a "profile lookup failed" message when the lookup helper fails with any exit code other than 0 or 3, instead of printing an unknown-profile error and a profile list. An unknown profile, its text and its exit 2 are unchanged.
diff --git a/docs/reference/model-aliases.md b/docs/reference/model-aliases.md
index a1aafe89d..d07adefd5 100644
--- a/docs/reference/model-aliases.md
+++ b/docs/reference/model-aliases.md
@@ -20,7 +20,7 @@ The existing [launcher tests](../../tests/unit/test_ccsession_tiers.py) cover fu
 
 ## Tier requests, named IDs and review seats
 
-A tier request selects a configured ordered fallback list. See [current tier contents and windows](../../src/superclaude/skills/ccsession-tag/MODEL-TIERS.md#1-tiers-at-a-glance) rather than a second copy of model names here. Tier settings and access can differ by workspace; packaged data alone is not proof of live availability.
+A tier request selects a configured ordered fallback list. See [current tier contents and windows](../../src/superclaude/skills/ccsession-tag/MODEL-TIERS.md#1-tiers-at-a-glance) rather than a second copy of model names here. Tier settings and access can differ by workspace; packaged data alone is not proof of live availability. An agent file may name a tier outside the owner's role: the shim serves a request made for an agent from any tier (it is marked by the `x-claude-code-agent-id` header), while the picker, the start tier and the person's own `/model` choice keep the role limit.
 
 Named picker IDs select a model to try first, not a guaranteed backend. In [models.py](../../src/superclaude/skills/ccsession-tag/models.py), `gateway_alias` creates a lowercase `claude-gw-` name from a non-native model ID, sanitizing other punctuation to hyphens. `assign_aliases` adds `-2`, `-3` and so on for collisions in input order. Native Claude/Anthropic IDs retain their native spelling in the picker. Picker visibility is broader than what repository agent frontmatter may name; the policy below is the authority for that boundary.
 
diff --git a/src/superclaude/skills/ccsession-tag/MODEL-TIERS.md b/src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
index fc84bf552..48df71e36 100644
--- a/src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
+++ b/src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
@@ -71,8 +71,11 @@ Tier names match the Coder env slots (`T0Model01` is Tier 0, `T1aModel01` is Tie
 number with an optional letter. Prices are USD per million tokens (input / cached input / output).
 Who starts where and which tiers they see come from `CCSESSION_TIER_RULES` in the same Coder env
 file (see the README's "Per-user tiers"): anyone with a Coder role above Member starts on Tier 1b
-(Coder issue 445, release `20261104-1`; Tier 1a before that) with every tier and each model listed in the picker; a Member starts on Tier 2 and sees Tiers 2, 3
-and 4 only.
+(Coder issue 445, release `20261104-1`; Tier 1a before that) with every tier and each model listed in the picker; a Member starts on Tier 2 and sees Tiers 2, 2b, 3
+and 4 only. That limit applies to the person's own choices (the picker, the start tier, `/model` and
+`--tier`). A request made for an agent is served from any tier whatever the person's role, so an agent
+file may name a tier the person cannot pick (issue 932). Claude Code marks every agent request with the
+header `x-claude-code-agent-id`; the picker and the start tier are unchanged.
 
 Windows are configured policy, not measured backend maxima. The inspected predecessor slots use
 850K in Tier 2 and 900K in Tiers 2b/3 (Grok remains 500K). Named launch takes the first matching
diff --git a/src/superclaude/skills/ccsession-tag/README.md b/src/superclaude/skills/ccsession-tag/README.md
index 7c17c38d2..7b90539a5 100644
--- a/src/superclaude/skills/ccsession-tag/README.md
+++ b/src/superclaude/skills/ccsession-tag/README.md
@@ -708,7 +708,14 @@ tier order). With no matching entry, the user starts on
 `CODER_WORKSPACE_OWNER_NAME` and their roles from
 `CODER_WORKSPACE_OWNER_ROLES`, both set by the Coder template. For a limited
 user, `--help` and `/model` show only their tiers, `--tier` and `--model`
-refuse anything outside them, and the shim refuses requests for other tiers.
+refuse anything outside them, and the shim refuses the person's own requests
+for other tiers. A request made for an agent is the exception: Claude Code
+marks every agent request with the header `x-claude-code-agent-id`, and the
+shim serves such a request from any tier whatever the role, so an agent file
+may name a tier the person cannot pick (issue 932). The picker and the start
+tier are unchanged. A person can also send that header, which adds no exposure
+beyond an agent file naming the tier: the limit is advisory (see below), and an
+agent file is plain text anyone can write.
 A broken or repeated entry that applies to this user stops their launch with
 the reason, rather than opening every tier. Set it on one line with a literal
 value, `export CCSESSION_TIER_RULES="..."`, and do not name it on any other

Codegraph context
index_state: fresh; checked_at: 2026-12-01T06:00:59Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-932; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-932
call codegraph only when index_state: fresh, never to widen scope
Q2b: the four changed files are Markdown, which codegraph does not index; dependents were checked by Grep: the only tests that read these docs are in tests/skills/test_model_alias_policy.py.
Evidence logs in the package (package root /home/coder/workspaces/worktrees/IronClaude/issue-932/.dev/tasks/to-do/TASK-WF-issue932ServeATi-20261201-055659): ./artifacts/t3-sync.log shows make sync-dev and make verify-sync (line 15 'All components in sync.', line 16 rc-verify-sync=0); ./artifacts/t3-lint.log shows make lint (line 6 'All checks passed!', line 7 rc=0); ./artifacts/t3-pytest.log shows tests/skills/test_model_alias_policy.py. 'git diff --cached --name-only' lists no path under .claude/ (checked by the orchestrator: none staged).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (none)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
