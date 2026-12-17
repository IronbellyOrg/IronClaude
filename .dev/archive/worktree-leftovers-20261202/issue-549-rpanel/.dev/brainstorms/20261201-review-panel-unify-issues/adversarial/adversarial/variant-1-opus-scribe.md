---
variant: 1
persona: scribe
focus: documentation clarity, decision rationale, audit trail
topic: one parent issue with ordered, gated sub-issues for one re-usable Review Panel (unifies #549, #520; links #487)
written: 2026-12-01
basis: origin/integration 2eba2d81f, as read by the six Task 1 reports
status: DRAFT variant for adversarial debate; nothing here is decided
---

# Requirements spec: one parent issue for the re-usable Review Panel

## How to read this spec (audit conventions)

The scribe lens asks one thing of every line: can a reader who was not here see where it came from, who decided it, and how to check it again? So this spec keeps three habits.

1. **Evidence keys.** Every claim cites a source by key and section. Keys (all under `.dev/issues/review-panel-unify/`):
   - `IR549`, `IR520`, `IR487`: the `issue-<N>-pr-impact.md` reports.
   - `CC549`, `CC520`, `CC487`: the `issue-<N>-cross-compare.md` reports.
   - `I<N>`: the issue copy `task2/src/issue-<N>.json` (body) or `.txt` (comments).
   - `SEED`: `.dev/brainstorms/20261201-review-panel-unify-issues/seed-brief.md`.
   File and line numbers such as `panel.py:80-134` are quoted from those reports, which read origin/integration `2eba2d81f` on 2026-12-01. This spec did not re-read source files.
2. **Authority labels** (from the issue 921 template, `I921` part 1, "Labels and classes"). Only *Owner answer*, *Owner ruling* and *Owner direction* may be called decided. Everything this spec proposes is an *Agent pick* or *Inference*. The one owner answer in scope is SEED line 24: the parent uses the 921 Full template (body plus a decision-cards first comment) and sub-issues use 921 Standard.
3. **UNVERIFIED** marks anything not found in the sources. Size estimates are INFERRED, not measured.

Short names used below: **parent** = the new issue this spec proposes; **RP-n** = a new sub-issue in execution order; **G-A** = the deterministic baseline gate (section Gates); **G-Q1**, **G-Q2** = quality evals.

## Parent shape

**Recommendation (Agent pick, card D1): file a NEW parent issue; do not promote #549 or #520 by editing it in place.**

Rationale, each point checkable:

1. **Audit trail.** #549 and #520 carry dated owner notes and three rounds of review (2026-11-14 to 2026-12-01, `I549`, `I520`). Rewriting either body in place leaves the old text only in GitHub's edit history, where agents do not look. A new parent leaves both as frozen records that the parent links, item by item.
2. **Template.** Both bodies use the `/sc:issue` feature-simple template (`I549`, `I520` body markers). The owner chose the 921 Full template for the parent (SEED line 24). A Full body replaces every heading anyway, so "promote and edit" is a full rewrite under an old number.
3. **Close rules conflict.** #549 closes on a process event (new worktree exists, old ones deleted; `I549` AC8). #520 closes on feature adoption (`I520` comment 2026-11-24, step 5). One issue cannot hold both as one rule (CC549 section 2, K9). A new parent can state one rule and put the process event in its own sub-issue (RP-11).
4. **Counter-argument recorded.** CC520 section 5.A recommends making #549 the parent because it already tracks the programme and owns #550. That saves one issue and one re-parenting call. This spec rejects it for reasons 1 to 3, and lists it as option D1-b so the owner can choose it.

**Title (proposed):** `Review Panel: one re-usable panel for spec-panel, reflect and workflow (unifies #549 and #520)`

**Template:** 921 Full. Body holds the `[HUMAN]` summary, the ordered sub-issue index, the fact register and "Done when". The first comment holds the decision cards D1 to D11 (section "Open owner decisions"). Keep "Done when" inside the first 20,000 characters of the body, because `/sc:closeout` reads only that much (`I921` judge review, section 8, item 2; INFERRED there, script not run).

**Close rule (proposed, one rule, written into "Done when"):**

> Close the parent when (a) every sub-issue RP-1 to RP-12 is closed (RP-2 is the existing #550), each either completed with its gate output posted or closed as moved with a link to where the work went; (b) the cross-caller integration check of RP-10 passes on origin/integration; and (c) every decision card is either answered by the owner or marked moot with the reason. #487 is not required: it is a linked sibling (card D8). The worktree transition (RP-12) is required but carries no feature gate.

Why (c) is in the rule: a parent that closes with open cards loses the record of what was never decided. That is the failure this programme already shows (CC549 section 5, owner decisions a to f, open since 2026-11-24).

## Disposition of existing issues

Rule used: an issue is closed only when every item in it is mapped (done with a PR, moved to a named sub-issue, kept elsewhere, or dropped with a reason). The mapping is posted on the old issue before it closes, so the old issue is a complete pointer, not a dead end (SEED, success criterion 4).

| Issue | Disposition | Reason (evidence) |
|---|---|---|
| #549 "Review-Panel Merged Efforts" | **Superseded, closed** after the parent and RP-1 to RP-11 exist | Tracker role moves to the parent. Items: AC1, AC2, AC7-link done (IR549 section 2); AC3 moves to RP-3; AC4 research half, AC5, AC6, AC8 move to RP-12; P2 gates move to RP-4; P1 pin, `master` target, 1.8.0 and 36-test wording dropped (section "Dropped as stale"). |
| #520 "Centralized Review Panel" | **Superseded, closed** after the parent exists | Every AC maps: AC1a to RP-1, AC1b to RP-5, AC2 residue to RP-6, AC3 to RP-8, AC4 to RP-9, AC5 remainder to RP-10, AC6 to RP-1 (IR520 section 2; CC520 section 5.D). AC2 escalation and four AC5 behaviours are done (IR520 section 2). |
| #487 "Re-useable Spec-Task Eval Framework" | **Kept open, separate track, linked from the parent** (card D8, Agent pick) | Different product (an experiment rig, `superclaude lab`), XL, no code, and its own unanswered owner gate on the headless-Claude backlog rule (IR487 sections 1, 5; `I487` comments 2026-11-17 and 2026-11-24). Making it a child would hold the parent open on that gate (CC549 section 4, R2). Only the shared Fable/Tier 0 check moves into the parent (RP-7, card D5). |
| #550 "Record, fold in and re-test proven tasklist experiment designs" | **Kept open, re-parented from #549 to the parent** (card D11) | Its inventory is a plan input (`I520` comment 2026-11-24, step 2) and is cheap and urgent (evidence loss reported in #890, IR549 section 2 AC6). It runs as RP-2, scoped to inventory and capture (its ACs 1, 3, 6). Its ACs 4 and 5 (fold in, re-test) move to RP-11. |
| #890 (wonsol evidence defects) | **Kept separate, linked** from #550 and the parent | Reports a counting defect, a report that cannot be rebuilt and lost files (IR549 section 4, item 20). Body read by IR549 only; claims UNVERIFIED by search. |
| #877 (spec-panel variants) | **Kept separate, linked** as "constrains RP-6" | Its findings and owner outcomes of 2026-11-29 landed in PR #940 (IR549 section 3). Its current state was not read (UNVERIFIED). If it is open and already owns the stoprule commit, RP-6 links it instead of duplicating the work. |
| #489 (eval-framework tiers) | **Kept separate, linked** to #487 | Product side done (tier2b, live7 in code); only the ab5 harness half is open (CC487 section 3, row 4). |
| #733, #734, #878 | **Kept separate, context only** | Wait on stoprule's computed verdict (PR #940 body, per CC549 section 3, item 1). RP-6 unblocks them; they are not part of the panel. |
| #531, #552 | **Kept separate, context only** | #552 is the severity programme carried by #581/#582; #531 not read (UNVERIFIED overlap with 487, CC487 section 1 row 9). |

**Comments to post** (drafts; posting needs the owner's typed go; plain text, links filled in when the parent number exists):

- **On #549:** "Superseded by #PARENT, which replaces this tracker with ordered sub-issues and gates. Mapping of every item: AC1 done (PR #581); AC2 done, status partial (PR #581); AC3 moves to RP-3; AC4 tasklist half done (PR #873), research half, AC5, AC6, AC8 move to RP-12; AC7 link done, inventory stays on #550 (step RP-2 of #PARENT), fold-in and re-test move to RP-11; P2 gates rewritten as G-A in RP-4 (contract 1.9.0, 38 verdict tests); dropped as stale: 1.8.0 byte-identical wording, 36-test count, merge to `master`, tasklist thin module, the run-2 pin. Full table: #PARENT body, section 'Relevant files and links' E. Closing as not planned (superseded)."
- **On #520:** "Superseded by #PARENT. AC1a and AC6 move to RP-1, AC1b (one finding model) to RP-5 after card D2, AC2 residue to RP-6, AC3 to RP-8, AC4 to RP-9 after card D3, AC5 caller checks to RP-10. Done and not redone: AC2 third-review escalation (`commands/spec-panel.md:261`, tests in `tests/review/test_review_ledger.py`), the four AC5 behaviours, AC4's `reflect_*` recording. Dropped: cli-portify (PR #629), `data/review-panel.default.json` (now `review-default.json`, PR #623), contract 1.8.0 (now 1.9.0). The orchestrator-mode alignment asked for on 2026-11-13 moves to RP-3 as a named plan section. Closing as not planned (superseded)."
- **On #487:** "Linked from #PARENT as a sibling track, not a sub-issue. Nothing in #PARENT waits on this issue except the optional quality evals (card D7). The Fable/Tier 0 check for all panel templates moves to #PARENT RP-7 if the owner answers card D5 that way; the Opus ceiling and `opus_roles_allowed` stay here. Still open here: the owner question whether the headless-Claude backlog rule covers this framework. Spec Part E premises are stale (cli/sprint removed by PR #632, the companion script by PR #656); see the 2026-12-01 impact comment."
- **On #550:** none in this restructure, because the seed allows writes only to #549, #520, #487 and new issues (SEED, Constraints). Card D11 asks the owner for permission to re-parent and comment.

## Sub-issues in execution order

**Order rationale (one line per principle).** Facts and evidence first, because every later step cites them; the plan before code, because #520's own reviews put the per-caller split after the plan (`I520` comments 2026-11-17 step 2, 2026-11-24 step 2); the gate suite before any code, so each later PR is checked against one recorded baseline; the finding model before any port, because #940's 11 contracts and stoprule's promotion read the ledger shape (CC549 section 3, item 1); callers in the order spec-panel, reflect, workflow, because workflow reaches the panel only through reflect (`sc-workflow-protocol/SKILL.md:91`, IR520 section 2); quality re-tests and process closeout last. Decision-only steps are NOT sub-issues: they are cards on the parent, so every decision lives in one place with its options and the owner's words (921 Full design). A sub-issue that needs a card lists it under "Depends on" and may not start until the card is answered.

All sub-issues use the 921 Standard template (SEED line 24), base branch `integration` (PR #824; CC549 K5), one PR each through `/sc:pr-submit --monitor 3`. Sizes are INFERRED (S under a day of agent work, M one to two days, L more).

| # | ID and title | Scope: what it does (old items absorbed) | Depends on | Base | Size | Ends with a gate |
|---|---|---|---|---|---|---|
| 1 | **RP-1** Caller map and stale-fact corrections (docs only) | Write one entry-point document against `src/superclaude/cli/review/` naming each live call path: spec-panel via `rules/prompts/document_review_loop_prompts.md:68-70`; reflect shadow via `sc-reflect-protocol/SKILL.md:338-349`; workflow via reflect `sc-workflow-protocol/SKILL.md:91`; cli-eval indirectly via spec-panel (`sc-cli-eval-protocol/SKILL.md:85`). State cli-portify removed (#629) and tasklist retired (#632/#633). Add a glossary that separates the four "ledger" meanings (CC487 section 1, row 4). Note `lint_cmd` and `estimate_cmd` are named in `cli/review/__init__.py` but absent (IR520 section 5, Q6). (520 AC1a, AC6; 549 Components list) | nothing | `integration` | S | No checkpoint gate; standard L1 to L6 only |
| 2 | **RP-2 = #550** Inventory and capture of tasklist experiment designs | Every experiment after `6c0984326` with evidence path and class (proven, not proven, untested); record Recipe Ledger and Sweep Sheet as not adopted (PR #873); record #890's defects against the severity evidence; list lost files. (550 ACs 1, 3, 6; 549 AC7 inventory half; 549 P1 fold-in, now documentation only) | RP-1 (glossary), card D11 | `integration` | M | No checkpoint gate; done when the inventory is posted and linked from RP-3 |
| 3 | **RP-3** Unification plan (decision record) | Write the plan: answers of cards D2, D3, D4, D6, D9 copied with the owner's words and date; one decision per #940 port-list contract (11, `findings.md:516-546`); OQ-7 owner and date; engine cutover order (legacy, shadow, panel; `SKILL.md:309-328`); the gate split (deterministic vs quality); branch and stacked-PR rule (card D10); orchestrator-mode alignment record (`I520` 2026-11-13); for each of the 13 `ironbelly/shadow-runs` commits not in integration, whether its content landed (IR549 section 2, AC4). (549 AC3, P2, P4; 520 comment steps 2 and 3) | RP-2; cards D2, D3, D4 | `integration` | M | **Gate P (plan review):** see Gates |
| 4 | **RP-4** Baseline gate suite G-A | Fix the exact G-A command set (section Gates), add a test or script that runs `panel_lint` over the recorded 1.8.0 fixtures and one 1.9.0 run, record G-A's output at the integration commit the sub-issue starts from. Coordinate with open PR #953 (test-owned reflect fixtures). (549 P2 gates rewritten; 549 2026-11-24 step 3) | RP-3; card D9 | `integration` | M | **G-A baseline recorded** |
| 5 | **RP-5** One shared finding model in code | Implement card D2's answer: for the Agent pick, `findings-v1` plus `review-ledger/1` stay the shared model, `findings-v2` stays the reflect extension built on v1, and `ledger.py` gains the digest field so stoprule's report maps to `review-ledger/1` (end condition of conflict C520-1, `findings.md:103, 119-121, 554`). One shared grading statement carries consequence grading and `review fixcheck` (PR #582). (520 AC1b; OQ-7; C520-1) | RP-4; card D2 | `integration` | M | **G-A + mapping tests** |
| 6 | **RP-6** Spec-panel path on the shared model | Commit stoprule pieces into `src/` (keep-and-commit), fold diffgate into spec-panel prose, add held-count disclosure and fix map per hunk (`findings.md:533-534`); add an end-to-end loop check: first review, revision, re-review, escalation at review 3 through the CLI helpers. Link #877; unblocks #733, #734. (520 AC2 residue; #940 port list) | RP-5 | `integration` | L | **G-A + loop test** |
| 7 | **RP-7** One Fable/Tier 0 check for every panel template | Move the check from `reflect-*` only (`panel.py:80-134`, `:249-254`; docstring "Generic panels are not checked", `panel.py:87`) to all templates. Opus ceiling stays in #487. Skipped (closed as moved) if card D5 is answered b. (487 scope 3, part; CC487 section 5, item 2) | RP-4; card D5 | `integration` | S | **G-A + negative test** |
| 8 | **RP-8** Reflect `panel` engine | Build the Stage 3 `panel` engine so `cli/reflect/` calls `cli/review/` (today no import, IR549 section 2); keep `legacy` default unless card D6 says otherwise; preserve contract 1.9.0; write requested and effective engine as today (`SKILL.md:453-454`). (520 AC3; 549 thin reflect module) | RP-5, RP-7 (or its skip); card D6 | `integration` | L | **G-A + panel_lint on panel runs**; G-Q1 only if D6 allows a default change |
| 9 | **RP-9** Workflow reach | Implement card D3. For the Agent pick (through reflect only): reword the workflow docs, keep Wave 4 advisory and Wave 4R separate (#903, `SKILL.md:95`), and record that quick depth never reaches the panel (open PR #969). (520 AC4) | RP-8; card D3; #969 merged or closed | `integration` | S | **G-A + workflow command tests** |
| 10 | **RP-10** Cross-caller integration check | One test that shows spec-panel, reflect (panel engine) and workflow resolve the same panel template and parse the same finding model. This is the feature-adoption checkpoint. (520 AC5 caller checks; 520 AC1 "same model") | RP-6, RP-8, RP-9 | `integration` | M | **G-A + cross-caller test** (parent close condition b) |
| 11 | **RP-11** Fold in and re-test proven designs | For each design RP-2 classed as proven: fold it in as the plan says, re-test against the same 16-defect ground truth, post results on #550. (550 ACs 4, 5; 549 P5) | RP-10; card D7 | `integration` | M to L | **G-Q2** |
| 12 | **RP-12** Worktree and branch closeout | Account for the 13 `shadow-runs` commits (from RP-3's list); record whether `issue-549-rpanel` counts as the unification worktree (card D10); record evidence that the old worktrees are finished and deleted, with commands. No worktree is created or deleted without the owner's go. (549 AC4 research half, AC5, AC6, AC8) | RP-3; card D10 | `integration` | S | **Gate C (closeout checklist)** |

Not a sub-issue, on purpose: PR review as a future caller (549 Feature Summary). It has no code and no owner (IR549 section 2); the parent lists it under "Out of scope (file separately)".

## Gates

Two kinds, kept apart on purpose. **Deterministic gates** give the same answer on every run and decide whether a PR may merge. **Quality evals** are measured, blind-scored runs on live models; they decide only whether a default changes or a design is adopted, never whether code merges. Reason: #487, the only planned host for quality evals, has no code and an unanswered owner gate (IR487 sections 1, 5), and a deterministic gate that waited for it would stall the programme (CC549 section 3, item 8; R2). No test listed here was run by the Task 1 reports (IR520 section 6), so "passes today" is UNVERIFIED until RP-4 records it.

### Deterministic gates

**G-A, baseline gate (defined and first recorded by RP-4, re-run at the end of RP-5 to RP-10):**

```bash
uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q
uv run pytest tests/cli/reflect/test_verdict_mapping.py -q
make verify-sync
make lint
```

Passes when: zero failures and zero errors; the verdict-mapping run reports at least the count RP-4 records (38 test functions on 2026-12-01, IR549 section 2; the old "36" is dropped); `make verify-sync` reports no drift; `make lint` is clean. Plus the contract check RP-4 adds: `panel_lint` accepts the recorded 1.8.0 fixtures and a fresh 1.9.0 run (`panel_lint.py:187-190`, `CONTRACT_VERSIONS = ("1.8.0", "1.9.0")`). The command that invokes `panel_lint` is UNVERIFIED (the reports cite the module, not a CLI entry); RP-4 must name it and add it to this block in the parent body.

Named test files inside G-A, so a reader can see what it protects (all cited by IR520 section 2): `tests/review/test_review_panel.py:294` (byte-identical resolution), `test_review_ledger.py:153, :277, :345, :476` (revision, rounds 1 to 3, no-valid-block refusal, escalation), `test_review_telemetry.py:111`, `test_review_fixcheck.py`, `test_review_panel_exclusion.py`, `test_review_panel_reflect_profile.py`, `test_review_default_template.py`; `tests/cli/reflect/test_shadow_skill_contract.py`, `test_shadow_exit_script.py`, `test_verdict_replay_script.py`; `tests/skills/test_spec_panel_review_loop.py:117` (review cap).

**Per sub-issue gates (each is G-A plus the item named):**

| Sub-issue | Extra deterministic check | Passes when |
|---|---|---|
| RP-3 | **Gate P, plan review:** `/sc:spec-panel` review of the plan file (agent-run review, not a test) and a checklist in the plan's own "Done when" | Review verdict PASS; the plan names a decision for each of the 11 port-list contracts, the engine cutover order, both gate kinds, the OQ-7 owner and date, the 13-commit list, and quotes each card answer it relies on with date and words. A missing card answer stops RP-3 (no default is written in its place). |
| RP-4 | G-A first run | G-A output (counts and the integration commit hash) posted on RP-4 and copied into the parent fact register. |
| RP-5 | New tests in `tests/review/` for the mapping chosen by card D2 | A stoprule report round-trips into `review-ledger/1` with the digest field; a report that cannot map is refused with a named error (paired negative test). |
| RP-6 | New end-to-end loop test through the CLI helpers | First review, revision, re-review and escalation at review 3 run in one test; no fourth review starts. |
| RP-7 | Negative test in `tests/review/` | A `wonsol`, `classic` or `live7` template with a Fable or Tier 0 slot fails validation; all shipped templates still pass. |
| RP-8 | `panel_lint` over panel-engine runs | Panel-engine runs lint clean against 1.9.0; with `--t2-engine legacy` the panel code is never called (as `SKILL.md:309-328` states today); verdict tests unchanged. |
| RP-9 | `tests/commands/test_workflow_command.py` | Workflow still records `reflect_status` and `reflect_report_path`; Wave 4 never edits the plan. |
| RP-10 | New cross-caller test | Spec-panel, reflect and workflow resolve the same template and parse one finding model, in one test. |
| RP-12 | **Gate C, closeout checklist** | `git log origin/integration..origin/ironbelly/shadow-runs` is empty, or each listed commit has a written reason (landed under another hash, or dropped); `orca worktree list` output posted; card D10 answered. |

### Quality evals (never block a merge)

- **G-Q1, reflect engine comparison** (only if card D6 allows a default change after RP-8): legacy against panel on the same inputs, baselines run concurrently (stored baselines drift: "the same design cost 0.53x tokens when re-run", `I487` body, Why), blind ledger scoring, a decision rule written before the runs. Any run whose served model is unserved, substituted or unknown is INVALID and excluded (PR #941 note in `review-tiers.default.json`; `model-aliases.md:144`, IR487 section 3). Passes when the pre-registered rule says the panel is not worse. The 15 shadow runs of #581 do not count: they were not blind-scored (`I520` comment 2026-11-17).
- **G-Q2, #550 re-test** (RP-11): each proven design re-run inside the unified panel against the same 16-defect ground truth with blind judges (`I550` Proposed Solution 4). Passes when the design keeps its recorded effect under the pre-registered rule; a miss is posted on #550 and the design is not adopted.
- **Human override record.** If the owner keeps a design that missed its bar (as with `wonsol`, PR #886), the override is written into the parent's settled table as an *Owner ruling*, never as a gate pass (CC487 section 5; IR487 section 5, Q5).
- **Host:** card D7. Agent pick: the existing hand-run rig (`.dev/eval-workspaces/tasklist-review-panel/`, `.dev/research/346-review-loop-experiments/`), with #487 as a later upgrade (CC487 section 3, row 3).

## Already done (do not redo)

Each row is linked, not redone. A sub-issue that touches one of these cites the row and re-checks only what it relies on.

| Item | PR | Evidence |
|---|---|---|
| Shared kernel `src/superclaude/cli/review/` (panel, findings, ledger, telemetry; 20 modules) | https://github.com/IronbellyOrg/IronClaude/pull/490, https://github.com/IronbellyOrg/IronClaude/pull/498 | `panel.py`, `telemetry.py`, `ledger.py` first added in `9163bd1c7` (#498) (IR487 section 3b); group registered `cli/main.py:590` (IR520 section 2) |
| Reflect Stage 0 to 2: measurement, dormant kernel, shadow engine; `legacy` stays default | https://github.com/IronbellyOrg/IronClaude/pull/519 | `manifest.py` added in `d2d8a2d16`; `SKILL.md:87` (IR520 section 2) |
| Shared document-review prompts and hard gate for spec-panel | https://github.com/IronbellyOrg/IronClaude/pull/484 | `I520` comment 2026-11-24, Related PRs |
| Consequence-based grading and `review fixcheck` | https://github.com/IronbellyOrg/IronClaude/pull/582 | `fixcheck.py` added in `64e8eacf2` (IR487 section 3b) |
| `wonsol` as default panel (provisional); evidence kept; owner kept it after the confirm test missed its bar | https://github.com/IronbellyOrg/IronClaude/pull/623, https://github.com/IronbellyOrg/IronClaude/pull/886 | `data/review-default.json` selects `wonsol` (IR520 section 2); #886 body (IR549 section 3) |
| Run-2 research report and run-1/run-2 merge (status `partial`: 14 open points, 7 HIGH invariants) (549 AC1, AC2) | https://github.com/IronbellyOrg/IronClaude/pull/581 | `RESEARCH-REPORT-review-panel-unification-run2.md`, `MERGED-review-panel-unification.md` lines 1 to 40 (IR549 section 2) |
| Tasklist branch fully in integration; Recipe Ledger not adopted, Sweep Sheet stopped (549 AC4 tasklist half; P1 commits reachable) | https://github.com/IronbellyOrg/IronClaude/pull/873 | tip `f255fd221` in integration (IR549 section 2) |
| Spec-panel variant outcomes: stoprule keep-and-commit, diffgate fold, ledger, ponytail, armb retire; port list and OQ-7 handed to the plan | https://github.com/IronbellyOrg/IronClaude/pull/940 | `.dev/research/spec-panel-variants-877/findings.md:516-560` (IR549 section 3) |
| Workflow Wave 4R repairs on a copy; Wave 4 records `reflect_*` and stays advisory (520 AC4 recording half) | https://github.com/IronbellyOrg/IronClaude/pull/903 | `sc-workflow-protocol/SKILL.md:91, :95` (IR520 section 2) |
| Reflect contract kept at 1.9.0; dead attribute removed; verdict tests 37 to 38 | https://github.com/IronbellyOrg/IronClaude/pull/889 | IR549 section 3 |
| Base branch is `integration` everywhere | https://github.com/IronbellyOrg/IronClaude/pull/824 | `cli/reflect/config.py` default (IR549 section 3) |
| Tier models current (glm-5.4, qwen4-max; tiers file 1.3.0); named models are not pins | https://github.com/IronbellyOrg/IronClaude/pull/947, https://github.com/IronbellyOrg/IronClaude/pull/941 | `review-tiers.default.json` (IR549 section 3) |
| Served-model proof rule for gateway models (INVALID on substitution) | https://github.com/IronbellyOrg/IronClaude/pull/935, https://github.com/IronbellyOrg/IronClaude/pull/960, https://github.com/IronbellyOrg/IronClaude/pull/964 | `model-aliases.md:66, :144, :156` (IR487 section 3) |
| cli-portify removed (drops a 520 caller) | https://github.com/IronbellyOrg/IronClaude/pull/629 | `docs/user-guide/cli-groups.md:24` (IR520 section 2) |
| Tasklist command and skill retired (drops a 549 module) | https://github.com/IronbellyOrg/IronClaude/pull/632, https://github.com/IronbellyOrg/IronClaude/pull/633 | `install_retired_data.py:25, :72` (IR549 section 2) |
| 520 AC2 third-review escalation, no fourth review | PR not identified in the sources (UNVERIFIED) | `commands/spec-panel.md:261`; `tests/review/test_review_ledger.py:277, :476`; `tests/skills/test_spec_panel_review_loop.py:117` (IR520 section 2) |
| 520 AC5 four behaviours: deterministic resolution, revision transitions, no-valid-block refusal, telemetry validation | Kernel PRs above (#498, #582); exact PR per test UNVERIFIED | `test_review_panel.py:294`, `test_review_ledger.py:153, :345`, `test_review_telemetry.py:111` (IR520 section 2) |
| #550 created and linked as sub-issue of #549 (549 AC7 link half) | none (issue link) | sub-issues API returns #550 (IR549 section 2) |

## Dropped as stale

Each dropped item is listed so that nobody restores it from an old body. "Drop" means the parent does not carry it; the old text stays readable on the closed issue.

| Item (where it was written) | Why dropped | Evidence |
|---|---|---|
| "Reflect contract 1.8.0 byte-identical gate" (#549 P2, Out of Scope; #520 Problem Statement) | Frozen contract is 1.9.0; 1.8.0 survives only as recorded fixtures that `panel_lint` still accepts | `SKILL.md:706-709`; `panel_lint.py:187-190` (IR549 section 2; CC520 C4) |
| "36-test verdict matrix" (#549 P2) | 38 tests today (37 before #889); the 36-case fixture set is not recorded; #549's own 2026-11-24 review says do not rerun it without that set | `test_verdict_mapping.py` count (IR549 section 2); `I549` comment 2026-11-24, step 3 |
| "Merge to `master`" (#549 P3, AC4); "fetched `origin/master`" (#520 Components) | PRs target `integration`; `master` takes release PRs | PR #824 (IR549 section 3; CC520 C5) |
| Thin tasklist module (#549 Feature Summary) | Command and skill retired; tasklist enters only as #550 designs, pending card D4 | `install_retired_data.py:25, :72`, PR #633 (IR549 section 2) |
| cli-portify as a caller (#520 AC6, Proposed Solution, Components) | Removed in 6.0.0 | PR #629, commit `956f49642` (IR520 section 2) |
| `data/review-panel.default.json` (#520 Components) | File gone; default is `review-default.json` pointing to `wonsol` | `panel.py:447-462` (IR520 section 2) |
| Run-2 pin to `6c0984326` and "fold `c44c98a77` in eventually" as git work (#549 P1; #550 AC6) | Both commits are in master; what remains is documentation, carried by RP-2 | `git merge-base --is-ancestor` (IR549 section 2) |
| "#520 still describes #519 as open" (#549 comments 2026-11-14, 2026-11-24) | #520's body now says merged | `I520` body (CC549 section 1, row 8) |
| "Inventory complete before the tasklist worktree is deleted" as a deadline (#550 AC2) | Deadline passed: #890 reports the worktree already deleted; the evidence is now protected by PRs #873 and #886, minus the files #890 lists as lost | IR549 section 2, AC6 (claim of #890 UNVERIFIED by search) |
| Model names GLM 5.3, Qwen 3.8 in research text and #487's spec | Replaced by glm-5.4, qwen4-max | PR #947 (IR487 section 2) |
| `feat_review-panel/<name>` branch names (#549 P4) | Conflicts with the repo rule `<login>/issue-<N>[-words]`; no such branch exists. Dropped unless card D10 keeps it as an exception | `git branch -r` (IR549 section 2); repo branch rule (IR549 section 4, item 9) |
| #546 and IronbellyOrg/Coder#505 as related (#549, #550) | #546 judged unrelated by #549's 2026-11-24 review; Coder#505 is in another repo and was not read | `I549` comment 2026-11-24 |
| Arms built from retired spec-panel variants (#487 registry) | Variants retired or folded; kept here only as a note for #487's comment, not parent scope | PR #940 (IR487 section 3a) |

## Open owner decisions for decision cards

All cards are **OPEN**. Each "pick" is the agents' suggestion (*Agent pick* or *Inference*), never a decision. They go in the parent's first comment in the 921 card format; the owner answers one card per message by reply code, and an agent records the exact words and date (`I921` part 2; SEED, Constraints). Suggested answer order: D1, D11, D4, D2, D3, D9, D10, D5, D6, D7, D8 (the first two let the restructure happen; D4 and D2 unblock the plan).

| ID | Question | Options (reply code: what it does) | Agents' pick and why | Blocks |
|---|---|---|---|---|
| D1 | Which issue is the parent? | `D1-a` new issue, Full template; #549 and #520 closed as superseded. `D1-b` promote #549, rewrite its body in Full form. `D1-c` promote #520. | `D1-a`: keeps both old bodies as records, one close rule (section Parent shape). `D1-b` is CC520's pick. | The whole restructure |
| D11 | May the restructure re-parent #550 under the parent and comment on it? (The seed allows writes only to #549, #520, #487 and new issues.) | `D11-a` yes, re-parent and post a scoping comment (inventory stays; fold-in and re-test move to RP-11). `D11-b` link #550 from the parent body only; it stays under #549, which then stays open until #550 closes. `D11-c` leave it. | `D11-a`: otherwise #549 cannot close cleanly and RP-2 has no parent link (Inference). | RP-2, closing #549 |
| D4 | Does a tasklist caller stay in the target? | `D4-a` drop; tasklist enters only as #550 designs. `D4-b` keep; first restore a tasklist host. | `D4-a`: the command family is retired and #550's own review says "without restoring the retired tasklist command family" (IR549 section 5, Q2; `I550` 2026-11-24). | RP-3 |
| D2 | Which finding model is the one shared model, and does stoprule map to it before promotion? | `D2-a` `findings-v1` + `review-ledger/1` shared, `findings-v2` as reflect extension, stoprule maps to `review-ledger/1` through a digest field (C520-1 end condition). `D2-b` a new model all callers map to. `D2-c` accept two models; reword 520 AC1. | `D2-a`: it is the end condition #940 already accepted and needs the smallest change (`findings.md:554`; CC520 section 5.E). | RP-3, RP-5, RP-6 |
| D3 | How does workflow reach the panel? | `D3-a` only through reflect's defaults; reword 520 AC4; no workflow code. `D3-b` Wave 4 passes `--t2-engine shadow` (later `panel`). `D3-c` wait for a reflect default change (D6). | `D3-a`: keeps Wave 4 advisory and adds no second review pass, as #520 itself says (CC549 K1; IR520 section 4, item 5). | RP-3, RP-9 |
| D9 | Is `wonsol` protected by the gate or still provisional? | `D9-a` provisional: G-A pins only determinism, not `wonsol` as default. `D9-b` protected: a test pins `wonsol` as default. | `D9-a`: its confirm test missed its bar and #890 questions the evidence (PR #886; IR549 section 4, item 15). | RP-4 |
| D10 | Does worktree `issue-549-rpanel` count as #549's unification worktree, and which branch names does the programme use? | `D10-a` yes it counts; standard `<login>/issue-<N>` names. `D10-b` no; create a unification worktree when RP-3 lands; standard names. `D10-c` keep `feat_review-panel/<name>` as an exception. | `D10-b`: this worktree was opened for reporting, `linkedIssue: null` (IR549 section 5, Q1; Inference). | RP-3 (branch rule), RP-12 |
| D5 | Where does the Fable/Tier 0 ban live? | `D5-a` one check for all templates in `review/panel.py` now (RP-7); Opus ceiling stays in #487. `D5-b` leave all policy to #487. `D5-c` `D5-a` plus the Opus ceiling on `reflect-*` templates. | `D5-a`: one validator, no second copy in `lab` (CC487 section 3, row 2). `D5-c` would reject the five reflect templates that use `tier1a` (CC487 section 2, item 2). | RP-7 |
| D6 | Does RP-8 change reflect's default engine? | `D6-a` build `panel`, keep `legacy` default; a default change is a new card after G-Q1. `D6-b` switch the default in RP-8 if G-A and G-Q1 pass. `D6-c` stop at shadow; no `panel` engine. | `D6-a`: no blind-scored evidence exists yet (`I520` 2026-11-17; CC520 section 4). | RP-8, G-Q1 |
| D7 | Who hosts quality evals (G-Q1, G-Q2)? | `D7-a` the existing hand-run rig now; #487 later. `D7-b` wait for #487. `D7-c` no quality eval; owner judgment, recorded as an Owner ruling. | `D7-a`: avoids a circular wait on #487's own gate (CC487 section 3, row 3). | RP-11, G-Q1 |
| D8 | How does #487 relate to the parent? | `D8-a` sibling, linked; only the policy check moves (via D5). `D8-b` sub-issue of the parent. `D8-c` split: policy and telemetry extension into the parent, `lab` stays in #487. | `D8-a`: its headless-Claude gate must not hold the parent (CC549 R2). `D8-c` is CC487's pick, and close to `D8-a` once D5 is answered. | Disposition of #487 only |

**Parked, not a card here (owner-only, belongs to #487):** whether the headless-Claude backlog rule covers #487 (`I487` comments 2026-11-17, 2026-11-24). The parent lists it so the record is complete, and asks nothing.

## Coordinator instructions

These go into the parent's Pick-up note and are repeated, shortened, in each sub-issue's Standard "Pick-up note".

**Claim rule.** One sub-issue at a time, in table order. Claim with `/sc:issue --claim <N>` (it assigns the issue, writes a summary and launches an agent in a new Orca worktree; check `~/.claude/commands/sc/issue.md` for the exact flags). Never claim RP-(n+1) while RP-n is open, except that RP-7 may be closed as moved when card D5 is answered `D5-b`.

**Preconditions before claiming RP-n** (all must hold; say which failed and stop if one does):

1. Every card in RP-n's "Depends on" is answered by the owner (Owner answer, with date and words, in the parent's settled table). An agent pick is not an answer.
2. RP-(n-1) is closed, and its last comment carries its gate output (or "no checkpoint gate" for RP-1 and RP-2).
3. Any PR named in "Depends on" (for example #969 for RP-9) is merged or closed.

**How to verify the previous step** (read-only; run before the claim, paste the output into the claim comment):

```bash
gh issue view <prev> --repo IronbellyOrg/IronClaude --json state,closedAt
gh pr view <prev-pr> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit
git fetch origin
git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION
```

Expected: issue `CLOSED`; PR `MERGED` with `baseRefName` `integration`; `IN_INTEGRATION` printed. Then re-run G-A on a fresh checkout of origin/integration (from RP-5 onward). A G-A failure on clean integration is reported to the owner and blocks the claim: the previous step is not finished.

**Base branch.** `integration` for every sub-issue (PR #824). Rebase onto `origin/integration` before pushing, per the repo CLAUDE.md pre-PR check 2. Branch names follow card D10.

**PRs.** Only through `/sc:pr-submit --monitor 3`, which opens against `IronbellyOrg/IronClaude`; check that the returned URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`. Never touch SuperClaude-Org; pass `--repo IronbellyOrg/IronClaude` on every `gh` call; no Orca `--issue` or `--pr` flags for this repo.

**Do not touch** (unless the claimed sub-issue names the file as allowed):

- `src/superclaude/cli/review/data/review-tiers.default.json` and the panel templates: moved three times since 2026-11-24 (CC549 section 3, item 9). Only RP-7 may touch template validation.
- Reflect contract stable fields (1.9.0) and `tests/cli/reflect/test_verdict_mapping.py` expectations: changing them is a contract change that needs its own card.
- The reflect default engine (`legacy`), unless card D6 says otherwise.
- Workflow Wave 4R code (`scripts/remediate.py`, `refs/remediation.md`): owned by issue 703 work (PR #903).
- Evidence folders from PRs #873, #886, #940 under `.dev/`: read only; RP-2 links them, never edits them.
- Anything of #487 (`superclaude lab`, its spec): separate track.
- `.claude/` except `.claude/settings.json`, and `~/.claude/`: edit `src/superclaude/`, then `make sync-dev`.
- No worktree is created or deleted for RP-12 without the owner's typed go.

**Recording rule (the scribe's rule).** When a sub-issue closes, its last comment states: what changed (PR link), the gate output (counts and the integration commit), which old issue items it closed (by their IDs in this spec, for example "520 AC3"), and anything found that changes a later sub-issue. The coordinator then updates the parent's sub-issue index and fact register in the same pass. A sub-issue that closes without that comment is reopened.

## Risks

Format: risk, trigger, mitigation in this spec, evidence.

1. **Decisions drift into "decided" without the owner.** Trigger: an agent writes a pick into the plan as fact. Mitigation: RP-3's Gate P fails a plan that relies on an unanswered card; the parent close rule (c) requires every card answered or marked moot. Evidence: CC549 section 5 lists six owner decisions open since 2026-11-24.
2. **The restructure itself breaks the write limit.** Trigger: re-parenting or commenting on #550 is a write to an issue the seed does not allow. Mitigation: card D11. Evidence: SEED, Constraints.
3. **Second ledger shape lands before the model decision.** Trigger: #877 work commits stoprule before RP-5. Mitigation: RP-6 waits on RP-5; #877 linked as "constrains". Evidence: CC549 R5, R8; `findings.md:546, 554` (`stoprule.py` 2,050 lines).
4. **Quality claims rest on weak evidence.** Trigger: a plan or gate treats `wonsol` or the severity test as proven. Mitigation: card D9 pick keeps `wonsol` provisional; G-Q evals never gate merges; #890 linked. Evidence: PR #886 body; #890 (CC549 R4).
5. **Silent model failover corrupts quality evals.** Trigger: a G-Q run served by a substituted model. Mitigation: INVALID rule in G-Q1. Evidence: PR #941 note; `model-aliases.md:129, :144` (CC549 R3; CC487 section 4, risk 5).
6. **Gate baseline is not green today.** Trigger: G-A fails on clean integration because no Task 1 report ran tests. Mitigation: RP-4 records the first run; failures there are reported before any code sub-issue starts. Evidence: IR520 section 6.
7. **Open PRs move the gate surface.** Trigger: #953 (test-owned reflect fixtures), #969 (workflow quick depth), #951 (adversarial scoring) merge mid-programme. Mitigation: RP-4 names #953; RP-9 waits on #969; the claim check re-runs G-A on fresh integration. Evidence: IR549 section 3.
8. **Lost research commits.** Trigger: 13 `ironbelly/shadow-runs` commits, including reflect fixes `c2e3347d3`, `9874d63fb`, never reach integration, and RP-8 rebuilds or contradicts them. Mitigation: RP-3 must list each commit's fate before RP-8 starts, not only at closeout (a choice this variant makes on audit grounds; CC549 puts the whole closeout last). Evidence: IR549 section 2, AC4.
9. **Parent body too long for closeout.** Trigger: a Full body near 50,000 characters puts "Done when" past the first 20,000 characters that `/sc:closeout` reads. Mitigation: "Done when" placed early (section Parent shape). Evidence: `I921` judge review, section 8 (INFERRED there).
10. **#487 moves under the parent's feet, or the reverse.** Trigger: `lab` defines its own slot map and telemetry, or RP-5 changes formats #487 reads. Mitigation: card D8 and the #487 comment name `review/` as the owner of shared formats; RP-7 holds the one policy check. Evidence: CC487 section 4, risks 1, 7, 8; CC520 section 4.
11. **"Ledger" means four things.** Trigger: wrong-file edits or wrong claims in later bodies. Mitigation: RP-1 glossary. Evidence: CC487 section 1, row 4; risk 12.
12. **Rebase target disagreement.** The repo CLAUDE.md says rebase onto `origin/integration`; an older owner note seen outside the sources (a 2026-11-17 memory entry saying "rebase on master before PR") predates PR #824. UNVERIFIED which one the owner wants for this programme; the coordinator asks once before RP-1's PR.
13. **Owner capacity.** Eleven cards land on one owner at once. Mitigation: the suggested answer order; only D1 and D11 are needed to start. Evidence: CC487 section 4, risk 6 (three XL/L issues share the same owners).

**Not verified in this spec (do not state as facts):** whether any G-A test passes at HEAD; the CLI entry for `panel_lint`; the state of #877, #531, #733, #734, #878; #890's claims; which PR added the AC2 escalation; whether the 13 `shadow-runs` commits landed under other hashes; whether `/sc:issue --claim` takes exactly that flag form; size estimates.
