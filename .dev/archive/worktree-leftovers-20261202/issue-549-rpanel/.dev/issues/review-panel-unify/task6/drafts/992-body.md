
<!-- [HUMAN] START. Summary for a person coming in cold. If it disagrees with the [AGENT] record below, the [AGENT] record wins, except: about a decision (options, labels, class, state) the card in the first comment wins; about the value of a fact (F1 to F19) the fact register wins. -->

---

## 👤 [HUMAN]

> [!IMPORTANT]
> ⚡ **TL;DR.** Three open issues (#549, #520, #487) each hold a piece of one plan: **one re-usable Review Panel** shared by spec-panel, reflect and workflow. Their bodies have drifted from the code (an old contract version, the wrong base branch, modules that no longer exist), two of them close on different events, and nobody owns the **unification plan**. This parent replaces them as the tracker, with 14 ordered sub-issues (RP-1 to RP-14), each ending in a gate. **You are asked to answer 12 decision cards (D1 to D12) in chat, one at a time, starting with D1;** the shared kernel is built and spec-panel uses it, but none of the 14 sub-issues is built and no default changes here.

| | |
|---|---|
| 🎫 **Case** | [#549](https://github.com/IronbellyOrg/IronClaude/issues/549) "[FEATURE] Review-Panel Merged Efforts"; [#520](https://github.com/IronbellyOrg/IronClaude/issues/520) "[FEATURE] Centralized Review Panel"; [#487](https://github.com/IronbellyOrg/IronClaude/issues/487) "Re-useable Spec-Task Eval Framework" |
| 🚀 **Its session** | N/A: no session |
| 🔴 **Risk** | An agent writes its own pick into the plan as if you had decided it, flips reflect's default engine with no blind-scored result, or writes on #550 against your rule. Current tools would not show it: the old bodies still read as current, and an automated claim of #550 would post a comment on it unasked. |
| 🛠️ **Fix** | Designed, not built |

```mermaid
flowchart LR
    A["📄 Issues 549, 520, 487: three bodies, three close rules"] --> B["⚠️ Bodies drifted from the code"]
    B --> C["❌ Nobody owns the unification plan"]
    C --> D["🤖 New parent with RP-1 to RP-14"]
    D --> E["👤 Owner answers cards D1 to D12"]
    E --> G["🛠️ One panel kernel for three callers"]
    D -. "true state lives in" .-> F["✅ Code on origin/integration"]
```

| | ❌ Assumed | ✅ True |
|---|---|---|
| **Reflect contract** | A "1.8.0 byte-identical gate" and a 36-test matrix | The frozen contract is 1.9.0; 1.8.0 survives only as recorded fixtures; there are 38 verdict tests |
| **Base branch** | Work merges to `master` | Pull requests target `integration` (PR #824); `master` takes release PRs |
| **Callers** | Tasklist and cli-portify call the panel | Both were removed (PRs #632, #633, #629) |
| **One panel everywhere** | Every caller already shares one panel | Reflect imports nothing from the kernel and defaults to `legacy`; workflow reaches the panel only through reflect |
| **Quality gates** | #487 will supply them | #487 has no code and an unanswered owner gate |
| **Fable ban** | Product panels never use the Fable model family | Only `reflect-*` templates are checked |
| **Close rule** | One issue closes on both "worktrees deleted" (#549) and "feature adopted" (#520) | Two different rules; the parent has the feature rule, RP-14 the worktree checklist |

### 🗳️ Decisions: 🟡 0 open, ✅ 12 answered (answer in chat; no file needed)

**All 12 cards are decided (D1 on 2026-12-01; the other 11 on 2026-12-02).** Every "pick" is the AI agents' suggestion, not yours. 📎 The 12 cards are in the **first comment on this issue**, headed "🗳️ Decision cards D1 to D12"; agents must read it before answering. Answer one card per message by its code (for example `D1-a`); a message naming several cards is recorded only for those named. Silence changes nothing. Suggested order: D1, D4, D5 and D11 first (RP-4 needs D1, D4 and D5; D11 sets the branch names of every child), then D6, D12, D3, D2, D7, D8, then D9 and D10 last. When a card is answered, update the heading counts, this index and the settled table.

| ID | The question, in plain English | Status | Needs first | Reply with |
|---|---|---|---|---|
| **D1** | Which finding model is the one shared model? | ✅ ANSWERED 2026-12-01: `D1-a` (Owner answer; settled row S9) | nothing | `D1-a` `D1-b` `D1-c` `D1-d` |
| **D2** | How does workflow reach the panel? | ✅ ANSWERED 2026-12-02: `D2-b` (Owner answer; settled row S13) | nothing | `D2-a` `D2-b` `D2-c` |
| **D3** | Does reflect's default engine change? | ✅ ANSWERED 2026-12-02: `D3-b` (Owner answer; settled row S13) | nothing (b needs D7 and D8 answered before RP-10 flips) | `D3-a` `D3-b` `D3-c` |
| **D4** | Does tasklist stay a caller of the panel? | ✅ ANSWERED 2026-12-02: `D4-a` (Owner answer; settled row S11) | nothing | `D4-a` `D4-b` `D4-c` |
| **D5** | Is the default 3-reviewer panel (`wonsol`) protected by a gate, or provisional? | ✅ ANSWERED 2026-12-02: `D5-a` (Owner answer; settled row S12) | nothing | `D5-a` `D5-b` `D5-c` |
| **D6** | Where does the Fable/Tier 0 ban live? | ✅ ANSWERED 2026-12-02: `D6-b` (Owner answer; settled row S13) | nothing | `D6-a` `D6-b` `D6-c` |
| **D7** | Who hosts the quality evals G-Q1 and G-Q2? | ✅ ANSWERED 2026-12-02: `D7-a` (Owner answer; settled row S13) | nothing | `D7-a` `D7-b` `D7-c` `D7-d` |
| **D8** | Does the headless-Claude backlog rule cover #487 only, or also the hand-run rig and reflect live runs? | ✅ ANSWERED 2026-12-02: `D8-a` (Owner answer; settled row S13) | nothing | `D8-a` `D8-b` `D8-c` `D8-d` |
| **D9** | When does #549 close? | ✅ ANSWERED 2026-12-02: `D9-a` (Owner answer; settled row S10) | nothing | `D9-a` `D9-b` `D9-c` |
| **D10** | What happens to #550? | ✅ ANSWERED 2026-12-02: `D10-a` (Owner answer; settled row S13) | nothing | `D10-a` `D10-b` `D10-c` |
| **D11** | Which branch names, and is there a standing unification worktree? | ✅ ANSWERED 2026-12-02: `D11-a` (Owner answer; settled row S13) | nothing | `D11-a` `D11-b` `D11-c` `D11-d` |
| **D12** | How does #487 relate to the parent? | ✅ ANSWERED 2026-12-02: `D12-a` (Owner answer; settled row S13) | nothing | `D12-a` `D12-b` `D12-c` `D12-d` |

🅿️ **Parked, not asked here** (owner-only; an agent may only recommend): N/A: nothing parked (D8 is a card).

<details>
<summary>🏷️ Labels and classes: what they mean</summary>

Each premise carries one authority label. **Only these may be reported as "decided":** *Owner answer* (you answered that exact question), *Owner ruling* (you settled a disputed rule), *Owner direction* (you stated a goal; for that goal only). **Never:** *Agent-accepted default* (a reversible default agents picked), *Agent triage* (an agent narrowed, deferred or moved work), *Inference* (reasoned from facts), *Unverified* (nobody checked; never build on it). Class: **Open** needs your answer; **Decided** you answered; **Locked in** follows from a decision of yours; **Moved** another issue owns it. `N/A: reason` means the source holds nothing for that field; it is never a guess.

</details>

<details>
<summary>✅ Already settled: 9 decided by you, 1 locked (provisional), 2 not yet your decision, 1 fact. Open to see who decided what.</summary>

| ID | What is settled | Class | Label | Your words found? | What was checked |
|---|---|---|---|---|---|
| S1 | The parent uses the 921 Full template and every child uses 921 Standard. Each issue is filed by copying the template to a temporary file, filling every section in the copy, and running `gh issue create --repo IronbellyOrg/IronClaude --body-file <the copy>` (rule 10 route). | ✅ DECIDED | Owner answer | Yes: 2026-12-01, relayed by the coordinator in task_e0874da52008 | The coordinator's record; not re-asked |
| S2 | #550 moves under the parent: it is removed from #549's sub-issue list and added to the parent's. No edit and no comment is made on #550. | ✅ DECIDED | Owner answer | Yes: 2026-12-01, relayed by the coordinator in task_e0874da52008 | Same record |
| S3 | GitHub writes go only to #549, #520, #487 and new issues; each of #549, #520 and #487 gets a comment that links the replacement. | ✅ DECIDED | Owner answer | Yes: 2026-12-01, relayed by the coordinator in task_e0874da52008 | Same record (with S2) |
| S4 | An old issue is closed only if it is fully superseded. | ✅ DECIDED | Owner answer | Yes: 2026-12-01, relayed by the coordinator in task_e0874da52008 | Same record (with S2) |
| S5 | The work gets a new parent issue; #549 is not promoted by editing it in place. | 🔗 LOCKED by S1 and S2 (provisional) | Agent triage | Not found | Reasons 1 to 4 under section 5, REJECTED; the owner's S1 and S2 presuppose a parent |
| S6 | The 14 children run in a strict order, one at a time, each blocked by the one before it. | 🟡 OPEN (default you can lift) | Agent triage | Not found | Reasoning only; no owner statement read |
| S7 | #487 stays open as a sibling track, not a sub-issue (this is card D12). | 🟡 OPEN (default you can lift) | Inference | Not found | Reports on #487 read; the owner has not answered D12 |
| S8 | Pull requests target `integration`. | N/A: a fact | N/A | N/A | PR #824 as reported in the 2026-12-01 comments on #549; its state was not re-run |
| S9 | Card D1: the one shared finding model is `findings-v1` plus the ledger `review-ledger/1`; `findings-v2` stays reflect's extension built on v1; a digest field lets stoprule's report map into the ledger (option `D1-a` as written on the card). | ✅ DECIDED | Owner answer | Yes: 2026-12-01, the owner's chat message "D1-a and add a note" | Scope is option a as written. Not part of this answer: the agents' suggestion that spec-panel may also carry findings-v2's `citations` and coverage fields as optional keys while the reflect-only fields stay in reflect's adapter (an input for RP-4, Agent triage). Evidence note: `.dev/issues/review-panel-unify/findings-v1-v2-cycles.md` in the coordinator's checkout (not pushed). Owner's condition, 2026-12-01: "D1-a with the caveat that the recommendations and findings are pursued" (one end-state core finding format and a file-aware ledger; it pursues the suggestion above through RP-4's Convergence section); carried by RP-4 (#1001), RP-5 (#1002), RP-9 (#1006), RP-12 (#1009) and the follow-ups #1040, #1041, #1042, #1043; findings summarised in the #992 comment "Why D1-a carries a condition" (2026-12-01) |
| S10 | Card D9: #549 closes now; its leftover items (AC4 final check, AC5, AC6, AC8) are carried by RP-14 (#1011), which replaces #549's own close rule (option `D9-a`). | ✅ DECIDED | Owner answer | Yes: 2026-12-02, the owner's chat message "D9-A Close it now" | #549 closed as not planned on 2026-12-02 with a comment pointing to #992 and #1011. RP-14 still records evidence for AC4, AC5, AC6 and AC8 under card D11. |
| S11 | Card D4: tasklist is dropped as a caller of the panel; tasklist designs enter only through RP-3 (#1000) and RP-13 (#1010) (option `D4-a`). | ✅ DECIDED | Owner answer | Yes: 2026-12-02, the owner's chat message "D4-A Drop it" | RP-4's plan says tasklist is not a caller. The #550 designs are not discarded. If RP-3 proves a design that needs a tasklist host, card D4 is asked again (its "Would flip" line). |
| S12 | Card D5: `wonsol` stays the default panel but provisional; the gates check only that the default pointer resolves to a packaged template, not which one (option `D5-a`). | ✅ DECIDED | Owner answer | Yes: 2026-12-02, the owner's chat message "D5-A" | Matches the owner's PR #886 order ("provisional by owner order"). Correction to card D5 (2026-12-02): a test already pins the name, `tests/review/test_review_default_template.py:41` asserts the default `== "wonsol"`; RP-4 plans changing that assert so it checks only that the pointer resolves. The default does not change. |
| S13 | Cards D2, D3, D6, D7, D8, D10, D11, D12: `D2-b`, `D3-b`, `D6-b`, `D7-a`, `D8-a`, `D10-a`, `D11-a`, `D12-a`. | ✅ DECIDED | Owner answer | Yes: 2026-12-02, one chat message listing "D11-A, D3-B, D2-B, D6-b, D12-A, D8-A, D7-A, D10-A" | What each answer does is on its card in the first comment. D12-a's Fable-check part is moot under D6-b (INFERRED). RP-8 and RP-11 close as not planned when the order reaches them (owner's go for each close). |

</details>


### ✅ Check an agent's answer

- [ ] Does it ask for ONE card at a time and record an answer only for a card you named, with your exact words and the date?
- [ ] Does it keep every unanswered card `OPEN` (none today), record an answered card only with the owner's date and words, and never call a pick "decided"?
- [ ] Does it write nothing on #550, and no comment or dependency link on #877, #733, #734 or #890?
- [ ] If a recheck differs from the fact register, does it say so first and stop?
- [ ] Does every file, line or link it cites exist (checked, not recalled)?
- [ ] Edits nothing under `~/.claude/`, stages nothing under `.claude/`, opens a pull request only through `/sc:pr-submit --monitor 3`

> [!CAUTION]
> 🚫 No GitHub write, push or merge without **your typed go in chat**. Never claim, comment on, edit or close #550 (the only exception is a close you grant under D10-a). Never write to any issue except #549, #520, #487 and new issues. Never delete a worktree or branch without your typed go. Never change reflect's default engine unless you answer D3 that way.

🔎 *Written 2026-12-01 by one AI technical-writing agent, from a requirements spec that came out of an AI brainstorm and an adversarial merge (status partial, convergence 0.96). Facts tagged VERIFIED in the `[AGENT]` record were re-run by the drafting agent; no second reader has re-run them. Not verified: whether any gate test passes today, #890's claims, the sizes and risk ratings (full list in the Pick-up note).*

<details>
<summary>📖 Glossary</summary>

| Term | Meaning |
|---|---|
| **Review Panel** | The shared code in `src/superclaude/cli/review/` that picks reviewers, records findings and keeps a ledger |
| **parent / RP-n** | This issue is the parent; RP-1 to RP-14 are its sub-issues in execution order |
| **card Dn** | One owner decision (D1 to D12), written in the first comment |
| **spec-panel** | The command that reviews a specification with several expert reviewers |
| **reflect** | The command that audits a plan or finished work against its spec |
| **workflow** | The command that turns a spec into a phased plan; it reaches the panel only through reflect |
| **engine** | Reflect's Tier 2 mode: `legacy` (old reviewer rotation, the default), `shadow` (panel runs alongside, for measurement) or `panel` (planned) |
| **contract 1.9.0** | The frozen report format of reflect; `panel_lint` is the checker that reads it |
| **finding model** | The shape of one review finding: `findings-v1` with `review-ledger/1` (spec-panel), `findings-v2` with `review-panel/1` (reflect shadow) |
| **ledger** | Used four ways in this code base; RP-2 writes a glossary that separates them |
| **stoprule** | An installed-only spec-panel variant with a sealed ledger and a computed verdict; RP-7 commits it |
| **OQ-7** | Open question 7 of PR #940: how stoprule's ledger converges with `review-ledger/1` |
| **wonsol** | The 3-reviewer default panel template, kept provisionally |
| **Fable / Tier 0** | A model family and tier class that #487 forbids in product panels |
| **G-A** | The deterministic baseline gate every code child re-runs (commands under "Done when") |
| **G-contract** | The check that reflect's contract 1.9.0 stays unchanged |
| **G-Q1, G-Q2** | Quality evals (blind-scored runs); they never block a merge |
| **Gate P, Gate C** | RP-4's plan-review gate; RP-14's closeout checklist |
| **blocked-by link** | A GitHub link saying one issue cannot start until another closes |

</details>

## 👤 [/HUMAN]

<!-- [/HUMAN] END. [AGENT] record starts below. -->

---

## 🤖 [AGENT]

**Read order.** 🔴 REQUIRED: this quick reference, the "Done when" part (Part A and the close rule), the Pick-up note (Forbidden and Coordinator instructions), the settled table in the `[HUMAN]` block, and the decision cards D1 to D12 in the first comment, headed "🗳️ Decision cards D1 to D12". 🟡 OPTIONAL, read only for evidence: "What was tried" sections 2 to 6 and "Relevant files and links" parts C, D, E and G. N/A: no follow-up part.

**Tags.** **VERIFIED** (someone read the source line or ran the read-only command named next to it, 2026-12-01), **INFERRED** (reasoned from verified facts), **UNVERIFIED** (not checked; never build on it). "Judge-checked" means the judge re-ran it after the drafting agents disagreed. Fact IDs F1 to F19 below are stable: cite them in your answer. Decision IDs D1 to D12 are the 12 owner decisions (cards in the first comment, summarised in the Pick-up note); D1 is answered (`D1-a`, 2026-12-01, settled row S9) and 11 are open.

### Quick reference (REQUIRED)

**Metadata.** Type: feature (review panel). Component: `src/superclaude/cli/review/` and its callers (spec-panel, reflect, workflow). Projects affected: N/A: one project. Suggested label: N/A: the task forbids labels. Base branch: `integration`. Written 2026-12-01 by one AI technical-writing agent from the merged requirements spec.

| | Goals | Non-goals (do not do here) |
|---|---|---|
| 1 | G1: one shared panel kernel used by spec-panel, reflect and workflow | N1: no #487 framework build here (`superclaude lab` stays in #487) |
| 2 | G2: every item of #549, #520 and #487 mapped to done, moved, kept or dropped | N2: no reflect default flip without card D3 |
| 3 | G3: ordered sub-issues, each with a gate | N3: no writes to #550 |
| 4 | N/A: no fourth goal | N4: no worktree deletion without the owner's go |

**Close rule (one paragraph; full text under "Done when").** Close the parent when (a) every new child RP-1 to RP-14 is closed, either completed with its gate output posted or closed as not planned with the owner's answer named; the allowed not-planned closes are RP-8 under D6-b, RP-10 under D3-c, RP-11 under D2-b or D2-c, RP-13 "none proven", and RP-13 as not planned with the re-test not run and carried to #487 when D7 is b or c, or D8 is unanswered or answered b (naming the owner's answer or "D8 unanswered on <date>"); under D3-b, RP-10 closes with the default left at `legacy`, no flip and G-Q1 not run, carried to #487 the same way, when D7 is b or c, or D8 is unanswered or answered b (naming the owner's answer or "D8 unanswered on <date>"); (b) RP-12's cross-caller check passes on origin/integration (its workflow leg only under D2-a); (c) every card except D8 is answered, or marked moot by the owner in chat with the reason; (d) #550 is handled as card D10 says; and (e) RP-12's caller document carries rollback notes for the shipped paths. #487 and card D8 are not required. Closing the parent does not claim a default change: under D3-a reflect's default stays `legacy` and no blind-scored result is claimed.

**Preflight.** First run the 7 commands in the Pick-up note under "Re-check these first". If any output differs from the fact register, say so in your first message and stop.

**Stop and ask the owner** when: you need any of D1 to D12; a step would write to GitHub, push, merge or run a forbidden command (including any write on #550 or an issue other than #549, #520, #487 and new ones); a diff would leave the allowed files (guardrails G-a below); G-A fails on clean integration; or a recheck contradicts the register.

**Guardrails for the parent.** (a) Allowed files: N/A: the parent changes no files; each sub-issue names its own, plus whatever `make sync-dev` regenerates under ignored paths. (b) Keep the diff small: the parent has no diff; each sub-issue states its own limit in changed lines (sizes S, M, L in the plan are INFERRED); a larger diff needs the owner's word. (c) No secrets, tokens or personal data in the body, the diff or any comment.

**Fact register** (re-run the command; "volatile" facts change within hours).

| ID | Fact | Recheck | Kind |
|---|---|---|---|
| F1 | `panel_lint` accepts contract versions 1.8.0 and 1.9.0 (1.9.0 is the frozen one) | `grep -n CONTRACT_VERSIONS src/superclaude/cli/reflect/panel_lint.py` | stable |
| F2 | There are 38 verdict tests (37 before PR #889; the old "36" is stale) | `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` | volatile |
| F3 | Reflect's default Tier 2 engine is `legacy`; `panel` is rejected today | `grep -n "t2-engine" src/superclaude/skills/sc-reflect-protocol/SKILL.md` | stable |
| F4 | Nothing in `cli/reflect` imports `cli/review` | `grep -rn "cli.review" src/superclaude/cli/reflect` (prints nothing) | stable |
| F5 | `cli/review` has 20 Python modules | `ls src/superclaude/cli/review/*.py \| wc -l` | stable |
| F6 | The default panel is the `wonsol` template | `cat src/superclaude/cli/review/data/review-default.json` | stable |
| F7 | The tasklist command and skill are retired | `grep -n tasklist src/superclaude/cli/install_retired_data.py` | stable |
| F8 | The Fable check covers `reflect-*` templates only | `grep -n "Generic panels are not checked" src/superclaude/cli/review/panel.py` | stable |
| F9 | The tier file still has `claude-fable-5-1` entries (lines 17, 23, 38, 40 on 2026-12-01) | `grep -n "fable" src/superclaude/cli/review/data/review-tiers.default.json` | volatile |
| F10 | `.claude/*` is gitignored except `.claude/settings.json` | `grep -n "^\.claude/\*$" .gitignore` | stable |
| F11 | CI runs `make sync-dev` before `make verify-sync` (lines 127 and 131) | `grep -nE "sync-dev\|verify-sync" .github/workflows/test.yml` | stable |
| F12 | PR #969 (workflow passes `--depth quick`) is MERGED (2026-12-01T06:44Z) | `gh pr view 969 --repo IronbellyOrg/IronClaude --json state,mergedAt` | stable |
| F13 | PRs #953 and #951 are OPEN | `gh pr view 953 --repo IronbellyOrg/IronClaude --json state` (same for 951) | volatile |
| F14 | PRs #873, #886 and #940 are MERGED | `gh pr view 940 --repo IronbellyOrg/IronClaude --json state` (same for 873, 886) | stable |
| F15 | #549, #520, #487 and #550 are OPEN | `gh issue view 550 --repo IronbellyOrg/IronClaude --json state` (same for the others) | volatile |
| F16 | #550's parent is #549 today; after the move it shows the new parent | `gh api repos/IronbellyOrg/IronClaude/issues/550 --jq .parent_issue_url` | volatile |
| F17 | #549 has exactly one sub-issue today (#550) | `gh api repos/IronbellyOrg/IronClaude/issues/549/sub_issues --jq '.[].number'` | volatile |
| F18 | 13 commits are on `ironbelly/shadow-runs` and not in integration | `git log --oneline origin/integration..origin/ironbelly/shadow-runs \| wc -l` | volatile |
| F19 | The coordinator's checkout lags origin/integration by 53 commits (2026-12-01); review and reflect sources do not differ | `git fetch origin -q && git rev-list --count HEAD..origin/integration` | volatile |

## What was tried

### 1. Summary for a human

Moved to the `[HUMAN]` block at the top of this body (it was section 1 here).

### 2. Timeline (UTC, 2026-12-01 unless stated)

| Time | Event | Tag and source |
|---|---|---|
| 2026-11-10 | #487 created; spec updated (commit `2813b945`); plan to build a sibling `superclaude lab` package | VERIFIED: the #487 body |
| 2026-11-12 | #520 filed; PR #519 (reflect shadow engine, `legacy` stays default) merged | VERIFIED: the #520 body, #549 comment of 2026-11-17 |
| 2026-11-14 | #549 filed with its first progress update; #550 created as its sub-issue | VERIFIED: #549 comment "Progress update 2026-11-14" |
| 2026-11-15 | Run 2 of the research and the run-1/run-2 merge recorded (status `partial`) | VERIFIED: #549 comment "Progress (2026-11-15)" |
| 2026-11-17 | Status reviews on #549, #520, #487, #550; PRs #581 and #582 merged (severity rule, `review fixcheck`) | VERIFIED: the "Status review 2026-11-17" comments |
| 2026-11-24 | Backlog reviews on the same issues; PR #824 merged (base branch `integration`) | VERIFIED: the "Backlog review, 2026-11-24" comments |
| 2026-11-26 | PRs #873, #886 (the owner kept `wonsol` although its confirm test missed the bar), #889 and #903 merged | VERIFIED: #549 comment of 2026-12-01; F14 |
| 2026-11-29 | The owner approved the PR #940 outcomes (stoprule keep-and-commit, diffgate fold, ledger, ponytail and armb retire) | VERIFIED: impact comment on #487, 2026-12-01 |
| 2026-11-30 | PRs #940, #947 and #941 merged | VERIFIED: #549 comment of 2026-12-01 |
| 2026-12-01 | Impact comments on #549, #520, #487; PR #969 merged (06:44Z); this brainstorm produced the parent shape | VERIFIED: F12 |

### 3. Where the Review Panel stands today (VERIFIED)

- **The kernel exists.** `src/superclaude/cli/review/` has 20 Python modules (panel, findings, ledger, telemetry, fixcheck and others) (F5).
- **Callers.** Spec-panel reaches it through `src/superclaude/rules/prompts/document_review_loop_prompts.md` (lines 68 to 70, per the reports); reflect shadow mode runs panel commands (`SKILL.md` lines 338 to 349); workflow only through reflect (`sc-workflow-protocol/SKILL.md` line 91); cli-eval indirectly through spec-panel.
- **Reflect keeps its old engine.** The default is `legacy`, `panel` is rejected, and `cli/reflect` imports nothing from `cli/review` (F3, F4). With `legacy` the panel code is never called.
- **Contract and tests.** Contract 1.9.0 is frozen and 1.8.0 is accepted as a recorded fixture (F1); 38 verdict tests (F2).
- **Two finding models today, plus a third shape.** Spec-panel uses `findings-v1` with `review-ledger/1`; reflect shadow uses `findings-v2` with `review-panel/1`; stoprule's sealed ledger may not map fully to either (maps in part, `findings.md:554`; OQ-7).
- **Default panel.** `wonsol` (F6), provisional: its confirm test missed the bar (PR #886); the owner kept it on 2026-11-26.
- **Fable ban is partial.** Only `reflect-*` templates are checked (F8) and the tier file still lists Fable entries (F9).
- **Retired.** Tasklist (F7; PRs #632, #633), cli-portify (PR #629).
- **Gate trap.** `.claude/*` is ignored (F10) and CI syncs before it verifies (F11), so `make verify-sync` alone on a clean checkout is red (exit 2, 184 MISSING lines in the probe).
- **Done, not to be redone.** The kernel (PRs #490, #498, #519, #582, #623); wonsol evidence (#886); tasklist branch (#873); variant outcomes (#940); Wave 4R and `reflect_*` recording (#903); `--depth quick` (#969, F12); contract 1.9.0 (#889); base branch (#824); tier models (#941, #947); served-model proof rule (#935, #960, #964); third-review escalation (`src/superclaude/commands/spec-panel.md` line 261).
- **Not built.** The unification plan; one finding model; the reflect `panel` engine; workflow reach; a cross-caller test; one Fable check; the shared telemetry fields; all of #487.

### 4. Root causes

- **RC1 (VERIFIED).** Facts in the bodies outran the code, so gates name things that no longer exist (contract 1.8.0, `master`, cli-portify, tasklist, `data/review-panel.default.json`). Shape: a dated fact register here; pointer comments on the old bodies; each child re-checks its facts at claim time.
- **RC2 (INFERRED).** One deliverable (the unification plan, #549 acceptance criterion 3) is owed to two issues and nobody owns it; PR #940 names "the #549 plan owner" for OQ-7, but #549 records none. Shape: RP-4 is the plan and names the OQ-7 owner and date.
- **RC3 (VERIFIED).** Two close rules on one programme: #549 closes on worktrees (process), #520 on adoption (feature). Shape: the parent has the feature rule; the worktree work shrinks to RP-14.
- **RC4 (INFERRED).** Quality gates were assumed to come from #487, which has no code and an unanswered owner gate. Shape: deterministic gates carry the build; quality evals run on a hand-run rig (D7) and never block a merge; #487 stays a sibling (D12).
- **RC5 (INFERRED).** Evidence was lost because a worktree was deleted before its inventory existed (#890 says reports and score folders are in no branch; not verified by search). Shape: evidence accounting is RP-1; nothing is deleted without the owner's typed go.

### 5. What was tried, rejected, proposed

- **Tried and wrong.** The three issue bodies each grew by comment and drifted. Facts now false: the "1.8.0 byte-identical gate" and "36-test matrix" (#549, #520); "merge to `master`" (#549, #520); the thin tasklist module (#549); cli-portify as a caller and `data/review-panel.default.json` (#520); the run-2 pin to `6c0984326` (#549); the worktree-deletion deadline (#550); GLM 5.3 and Qwen 3.8 (#487). Status reviews on 2026-11-17, 2026-11-24 and 2026-12-01 found these but did not restructure (details in section 6).
- **REJECTED: promote #549 in place.** Why: (1) its text and three review rounds would survive only in GitHub's edit history; (2) its body uses the feature-simple template and the owner chose 921 Full (S1), so a promotion is a full rewrite; (3) its close rule is a process event and #520's is feature adoption; (4) the cards must be the first comment, and #549 and #520 already carry 6 and 5 comment blocks.
- **REJECTED: make #487 a sub-issue.** Why: a different product (an experiment rig), XL, no code, its own unanswered owner gate; as a child it would hold the parent open (card D12).
- **REJECTED: the parent body as the whole plan.** Why: 14 steps with gates do not fit one body under the 65,536-character limit and the 20,000-character window that closeout (the step that checks a merged pull request and closes its issue) reads; each step is its own 921 Standard issue.
- **PROPOSED (14 steps, each one pull request, needs the owner's go): this parent with RP-1 to RP-14.** It must file one parent with the cards as the first comment, 14 children each blocked by the one before, move #550 under the parent without writing on it, and post a mapping comment on #549, #520 and #487.
- **OPTIONAL: N/A: none**

**Drawbacks of the proposed fix (INFERRED).**
1. Twelve cards land on one owner; only D1, D4, D5 and D11 are needed before RP-4.
2. A strict chain: one stuck child blocks every later child.
3. Fifteen new issues to keep current, and #549 was closed on 2026-12-02 (card D9, `D9-a`).
4. Quality evals do not gate merges, so a quality drop could merge on deterministic gates alone.
5. The body is large; the Close rule is repeated in the Quick reference because "Done when" sits late.

**Rollback.** Close the new issues (the parent and RP-1 to RP-14) as not planned; move #550 back under #549 (remove it from the parent's sub-issue list, add it to #549's); reopen #520 if it was already closed. The old issues keep all their comments, including the pointer comments.

### 6. Corrections to earlier notes (the old versions still live on the bodies and comments of #549, #520, #487 and #550; this body replaces them)

1. The "1.8.0 byte-identical gate" (#549 P2, #520) is stale: the frozen contract is 1.9.0; 1.8.0 survives as recorded fixtures that `panel_lint` accepts.
2. The "36-test verdict matrix" (#549 P2) is stale: there are 38 tests, and #549's 2026-11-24 review says not to rerun the 36-case set without its fixtures.
3. "Merge to `master`" (#549 P3, AC4) and "fetched `origin/master`" (#520) are stale: pull requests target `integration` (PR #824).
4. The thin tasklist module (#549) is gone (PRs #632, #633); tasklist designs enter only through RP-3 and RP-13 (card D4, `D4-a`, 2026-12-02).
5. cli-portify as a caller (#520) was removed in PR #629.
6. `data/review-panel.default.json` (#520) is gone: `review-default.json` selects `wonsol`.
7. The run-2 pin to `6c0984326` and "fold `c44c98a77` in eventually" as git work (#549 P1, #550 AC6) are stale: both commits are in master; what remains is documentation (RP-3).
8. "#520 still describes #519 as open" (#549 comments) is stale: #520's body says merged.
9. "Inventory complete before the tasklist worktree is deleted" (#550 AC2) is a passed deadline: #890 reports the worktree already deleted (its claim is not verified by search).
10. GLM 5.3 and Qwen 3.8 (#487) are replaced by glm-5.4 and qwen4-max (PR #947).
11. `feat_review-panel/<name>` branch names (#549 P4) conflict with the repo rule `<login>/issue-<N>[-words]`; dropped unless card D11 keeps them. The stacked-PR decision (#549 P4) is dropped: children run one at a time.
12. #546 as a related item (#549, #550) was judged unrelated on 2026-11-24; Coder#505 is in another repository and was not read.
13. The 2026-11-26 findings link is not evidence: PR #861 is closed unmerged.
14. #487's Part E premises (`cli/sprint/` scheduler, `eval_workflow_vs_task_builder.py`) were deleted (PRs #632, #656).
15. `/sc:issue --create` as the route for 921 templates is replaced by the copy-then-fill route (S1).

## Relevant files and links

🟡 OPTIONAL evidence. Sections A and B (files to change, and what pins them) matter for the sub-issues that change files; C and D are collapsed.

Repo `IronbellyOrg/IronClaude`. Root of the coordinator's checkout: `/home/coder/workspaces/worktrees/IronClaude/issue-549-rpanel` (branch `ironbelly/issue-549-rpanel`, commit `2eba2d81f`, STALE: 53 commits behind origin/integration, counted by the drafting agent with `git fetch origin -q && git rev-list --count HEAD..origin/integration` on 2026-12-01; `git diff --stat HEAD origin/integration -- src/superclaude/cli/review src/superclaude/cli/reflect` printed nothing). Line numbers below come from the 2026-12-01 reports (origin/integration `2eba2d81f`) unless a fact says otherwise. **Find a line by its text, not its number.**

### A. Files to change and the tests that pin them

The parent changes no files. Each row names the sub-issue that may touch the paths.

| Path (repo-relative) | What for this issue |
|---|---|
| `src/superclaude/cli/reflect/panel_lint.py`, `tests/cli/reflect/` | RP-1: add the contract test over recorded 1.8.0 fixtures and one 1.9.0 contract (`CONTRACT_VERSIONS`, near line 187). `test_verdict_mapping.py` expectations must not change. |
| `src/superclaude/rules/prompts/document_review_loop_prompts.md` (68 to 70), `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (338 to 349), `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (91), `src/superclaude/skills/sc-cli-eval-protocol/SKILL.md` (85), `src/superclaude/cli/review/__init__.py` | RP-2: documentation only. The entry-point document names each live call path; it notes `lint_cmd` and `estimate_cmd` are named in `__init__.py` but absent. |
| `.dev/research/spec-panel-variants-877/findings.md` and other `.dev/` evidence from PRs #873, #886, #940 | RP-3 and RP-4: read only. RP-3 posts its inventory as comments; RP-4 writes the plan file at a path it chooses. The 11-contract port list is at `findings.md` lines 516 to 546. |
| `src/superclaude/cli/review/findings.py`, `findings_v2.py`, `ledger.py`, `tests/review/` | RP-5 (file names INFERRED from the module list): the shared model and the digest field in `ledger.py`. Must not touch `src/superclaude/cli/reflect/` or `src/superclaude/skills/sc-reflect-protocol/`. |
| `src/superclaude/commands/spec-panel.md` (261), `tests/review/test_review_ledger.py`, `tests/skills/test_spec_panel_review_loop.py` (117) | RP-6: diffgate fold into spec-panel prose and the end-to-end loop test; these tests already pin the review cap of 3. |
| New `src/superclaude/` copies of the stoprule command, skill, `stoprule.py` and `finding-grader` agent | RP-7: ported from installed-only copies through the 11-contract port list; justify every `src/superclaude` grep hit. |
| `src/superclaude/cli/review/panel.py` (80 to 134, 249 to 254), `src/superclaude/cli/review/data/review-tiers.default.json`, `tests/review/fixtures/panel-golden-packaged-tiers.json` | RP-8 only: the single Fable check for every template; golden fixture updated in the same pull request. |
| `src/superclaude/cli/review/telemetry.py`, `tests/review/test_review_telemetry.py` (111) | RP-9: served-model identity per call, token lane, reconciliation check; old records must still validate. |
| `src/superclaude/cli/reflect/`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (87, 309 to 328, 453 to 454), `tests/cli/reflect/` | RP-10: the opt-in `panel` engine; `legacy` stays default under D3-a; contract 1.9.0 stable fields unchanged. |
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md` (Wave 4 at 91, Wave 4R at 95), `tests/commands/test_workflow_command.py` | RP-11: Wave 4 passes the engine to reflect under D2-a. Do not edit Wave 4R code (`scripts/remediate.py`, `refs/remediation.md`). |
| One new cross-caller test under `tests/`, RP-2's document | RP-12: spec-panel and reflect (`panel` engine) resolve the same template and parse one finding model; workflow leg only under D2-a. |
| `.dev/eval-workspaces/tasklist-review-panel/`, `.dev/research/346-review-loop-experiments/` | RP-13: the existing hand-run rig; results go on RP-13 and the parent, never on #550. |
| N/A: no repository files | RP-14: evidence only (`orca worktree list`, the 13-commit log, the card D11 answer). |

### B. Files for the optional follow-up part only

- N/A: no follow-up part

<details>
<summary>C and D. Files to read and runtime state (click to open)</summary>

### C. Files to read, not change

- Gate sources: `.github/workflows/test.yml`, `.gitignore`.
- Reflect: `src/superclaude/cli/reflect/contract.py`, `src/superclaude/cli/reflect/config.py` (default base branch), `tests/cli/reflect/test_shadow_skill_contract.py`, `test_shadow_exit_script.py`, `test_verdict_replay_script.py`.
- Review tests in G-A: `tests/review/test_review_panel.py` (line 294), `test_review_fixcheck.py`, `test_review_panel_exclusion.py`, `test_review_panel_reflect_profile.py`, `test_review_default_template.py`; `tests/skills/test_model_alias_policy.py`.
- Research from PRs #581 and #940: `RESEARCH-REPORT-review-panel-unification-run2.md`, `MERGED-review-panel-unification.md`, `.dev/research/spec-panel-variants-877/findings.md` (lines 493 to 560); the served-model rule in `model-aliases.md` (lines 66, 144, 156 per the reports).

### D. Runtime state (outside the repo; read only, never write)

- The installed-only stoprule copies under `~/.claude/` (command, skill, `stoprule.py`, `finding-grader` agent): RP-7 copies them into `src/superclaude/`; never edit them in place.
- Orca worktrees (`orca worktree list`): RP-14 posts the output; never delete one without the owner's typed go.
- The impact reports and issue copies behind this body sit in a local working checkout, not on a branch; this body restates what it relies on.

</details>

### E. Overlapping issues, pull requests and decisions (states read 2026-12-01)

**By type (read this first).**
- 🔀 **Same file, merge risk:** PRs #953 and #951 (move gate inputs); #877 (stoprule work could commit a second ledger shape before RP-5).
- ⛓️ **Constrains this work (do not pre-empt):** #487 (owns the headless-Claude rule, the Opus ceiling and `lab`); #550 (moved, never claimed); #890 (evidence caveats); #733 and #734 (wait on stoprule's computed verdict).
- 🧩 **Overlaps the optional follow-up part:** N/A: none.
- 🌳 **Parents and umbrellas:** #549 and #520 (old trackers), #550 (moves under this parent), #487 (sibling).
- 📎 **Context only:** the rest of the table.

<details>
<summary>Full table (click to open)</summary>

Issue links are `https://github.com/IronbellyOrg/IronClaude/issues/<n>`; no issues from other repositories are relied on (the Coder#505 mention in #549 and #550 was not read).

| Item | State | Relationship to this issue |
|---|---|---|
| #549 "[FEATURE] Review-Panel Merged Efforts" | CLOSED 2026-12-02, was the tracker | Replaced as tracker; got a mapping comment; closed 2026-12-02 (card D9, `D9-a`); its leftover items are RP-14 (#1011) |
| #520 "[FEATURE] Centralized Review Panel" | OPEN, defines the feature | Fully superseded; mapping comment, then closed as not planned as the last write |
| #487 "Re-useable Spec-Task Eval Framework" | OPEN, not built | Sibling track (card D12); only the Fable check (RP-8) and the telemetry format (RP-9) move in; acceptance 4: the Fable half moves to RP-8; the Opus-ceiling half stays in #487; do not build `lab` here |
| #550 "[FEATURE] Record, fold in and re-test proven tasklist experiment designs" | OPEN, not built | Moves under the parent; never claimed, commented, edited or closed by an agent; its work is done by RP-3 and RP-13 |
| #890 "[BUG] wonsol evidence (PR 886): severity-test blocking recall is overstated and the joint report cannot be rebuilt" | OPEN | Linked only; no comment, no dependency edge; claims not verified |
| #877 "[FEATURE] Re-review and iterate on the five installed-only spec-panel variants" | OPEN | Linked only; named in RP-7's body only; outcomes landed in PR #940 |
| #489 "Follow-up to #488: update the eval-framework panel tiers and live alias map for Tier 2b" | OPEN | Linked only; its harness half stays with #487 |
| #733 "[FEATURE] Unattended mode for /sc:implement" | OPEN | Linked only; named in RP-7's body only; not part of the panel |
| #734 "[FEATURE] Unattended mode for /sc:spec-panel-stoprule (plan review loop as a worker)" | OPEN | Linked only; waits on stoprule's computed verdict; named in RP-7's body only |
| #878 "[BUG] src/superclaude/commands/agent.md has no opening --- in its front matter" | OPEN | Linked only; outside the panel; link to stoprule not verified |
| #731 "[BACKLOG] Reusable release planning pipeline: BMAD for planning, IronClaude for implementation" | OPEN | Linked only (added per #549's 2026-12-01 suggested edit) |
| #531 "[FEATURE] Shadow Run Module" | OPEN | Linked only; overlap with #487 not verified |
| #552 "[FEATURE] Issues being classified as blockers too egregiously" | OPEN | Linked only; severity programme (PRs #581, #582) |
| #346 (origin of the review-loop experiments) | CLOSED (per #549's related list; not re-read) | Context only; not relied on |
| #488 (the tier reorganisation behind #489) | CLOSED (per #549's related list; not re-read) | Context only; not relied on |
| PR #519 (reflect stages 0 to 2, shadow engine) | MERGED | Context only; `legacy` stays the default |
| PR #969 "fix(workflow): pass --depth quick to the Wave 4 reflect call (issue 898)" | MERGED 2026-12-01 | Input fact: RP-11 keeps quick depth as merged |
| PR #953 "test: isolate working-record dependencies (refs #313)" | OPEN | RP-1 coordinates with it; re-check at every claim |
| PR #951 "fix(adversarial): validate complete thirty-criterion scoring" | OPEN | Moves a gate input; re-check at every claim |
| PR #940 "docs(spec-panel): findings on the five installed-only variants (refs #877)" | MERGED 2026-11-30 | Hands RP-4 the port list and OQ-7; read only |
| PR #886 "docs(eval): evidence behind the wonsol default review panel" | MERGED 2026-11-26 | `wonsol` stays provisional (card D5, `D5-a`); read only |
| PR #873 "docs(eval): tasklist review panel evaluation, Recipe Ledger hold-out result and the owner's answers of 2026-11-16" | MERGED 2026-11-26 | Tasklist branch is in integration; read only |

</details>

### F. Past, present and future decisions that bind this work

- **Past (owner):** S1 to S4 (2026-12-01); the PR #940 outcomes approved 2026-11-29 (stoprule keep-and-commit, diffgate fold, ledger, ponytail and armb retire); `wonsol` kept as default on 2026-11-26 after the confirm test missed its bar (PR #886); #549's acceptance criteria 5, 6 and 8 are the owner's own rules, so no agent drops them; rule 10 (issue filing by copy, fill, `gh issue create --body-file`).
- **Present (contract):** base branch `integration` (PR #824); pull requests only through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`; reflect contract 1.9.0 frozen; reflect default engine `legacy`; no hardcoded `src/superclaude/` paths in installed primitives; `.claude/` (except `.claude/settings.json`) is never staged.
- **Future:** the complexity factors that choose a template tier are being defined in #923; the 921 template family sets the shape of this parent (Full) and its children (Standard); #487's `lab` extends the telemetry record RP-9 defines.

### G. Broader implications

Ratings are likelihood then impact (L low, M medium, H high), all INFERRED unless marked.

1. **Decisions drift into "decided" (M, H).** An agent writes a pick into the plan as fact. Gate P fails a plan that relies on an unanswered card; close rule (c) needs every card but D8 answered or moot.
2. **The write limit is broken (L, H).** A write to #550 or an issue other than #549, #520, #487 and new ones. #550 is moved, never written on; card D10 covers the one later write.
3. **A second ledger shape lands first (M, H).** #877 work commits stoprule before RP-5. RP-7 waits on RP-5 and RP-6.
4. **Quality claims rest on weak evidence (M, M).** `wonsol` or the severity test treated as proven. Card D5 (`D5-a`, owner, 2026-12-02) keeps `wonsol` provisional; quality evals never gate merges.
5. **Silent model failover corrupts quality evals (M, H).** A run on a substituted model is INVALID; RP-9 adds the served-model field.
6. **The gate baseline may not be green today (M, H).** No report ran tests. RP-1 records the first run and failing test ids; later gates need "no new failures".
7. **Open PRs move the gate surface (M, M).** #953 or #951 merges mid-programme. Every child re-runs G-A; PR states are re-read at claim time.
8. **Lost research commits (M, M).** The 13 `ironbelly/shadow-runs` commits (including reflect fixes `c2e3347d3`, `9874d63fb`) never reach integration. RP-1 gives each a fate first; RP-14 re-checks.
9. **Parent body too long for closeout (M, M).** Closeout reads only the first 20,000 characters, so the Close rule sits in the Quick reference; every body is checked with `wc -m`.
10. **#487 moves under the parent's feet (M, M).** `lab` defines its own slot map and telemetry. D12 names `review/` as owner of shared formats (RP-8 the policy check, RP-9 the telemetry).
11. **"Ledger" means four things (M, L).** RP-2's glossary separates them.
12. **Rebase target disagreement (L, M; UNVERIFIED which the owner wants).** The repo's CLAUDE.md says rebase onto `origin/integration`; an owner rule of 2026-11-17 recorded outside the repo says rebase on master before PR; it predates PR #824. The coordinator asks once before RP-1's pull request.
13. **Owner capacity (H, M).** Twelve cards land on one owner; use the suggested order. RP-13 can close without D7 and D8.
14. **Reflect reviewer cap of 3 against 7-wide designs (L, M).** `_REFLECT_MAX_REVIEWERS` is 3; the best-measured shapes are 7 wide. RP-4 and RP-13 record the cap.
15. **#487's spec exists only on a branch (M, L).** Branch `346Claude-ab-experiment-artifacts`, reachability UNVERIFIED; no child edits it.
16. **The headless-Claude rule may stop reflect live runs (M, M; UNVERIFIED).** If D8 is b or unanswered, or D7 is b or c, RP-10 (under D3-b) and RP-13 close as not planned, as the close rule says.
17. **`make verify-sync` alone is red by construction (H, M; VERIFIED).** G-A starts with `make sync-dev` (F10, F11).

## Done when

**Step 0 (a decision, no code).** The owner records in chat which applies for each card, in the suggested order D1, D4, D5, D11, then D6, D12, D3, D2, D7, D8, then D9 and D10 (the options are on the cards in the first comment; the agents' picks are D1-a, D2-a, D3-a, D4-a, D5-a, D6-a, D7-a, D9-b, D10-a, D11-a and D12-a, and D8 has none). The picking agent's first deliverable is a short recommendation with evidence from "What was tried" and what each option does to the sub-issues, not a diff. An agent that edits files before the owner answers has overstepped.

### Layered definition of done for each sub-issue's own files (🔴 REQUIRED)

Each sub-issue runs L1 to L6 for the files it changes; the parent has no diff. Run in this order; each layer must pass before the next.

- [ ] **L1, focused test:** the focused test the sub-issue names, run as `uv run pytest <that test> -q`
- [ ] **L2, sync:** `make sync-dev` then `make verify-sync` report no drift
- [ ] **L3, wider tests:** the G-A pytest line below
- [ ] **L4, lint:** `make lint`
- [ ] **L5, hygiene:** `git diff --cached --name-only` lists only the files the sub-issue allows; nothing under `.claude/` (except `.claude/settings.json`) or `~/.claude/`
- [ ] **L6, review:** the pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`

The numbered checks below say what the programme must contain.

### Part A: the programme (required: it is the whole parent)

All of these must hold, each one checkable:

1. **The 14 children exist in this order, each blocked by the one before, each ending in its gate** (the base branch of every child is `integration`):

| ID | Issue | Title | Depends on | Ends with a gate |
|---|---|---|---|---|
| RP-1 | #997 | Baseline gate suite and evidence accounting | nothing | G-A first run recorded, contract test added, 13 commits each with a fate, no deletion |
| RP-2 | #998 | Caller map, entry-point document and "ledger" glossary (docs only) | RP-1 | Document names every live call path with file and line; G-A |
| RP-3 | #1000 | Tasklist experiment inventory (a new issue doing #550's inventory) | RP-2 | `test -e` over every evidence path or marked "lost"; class counts posted |
| RP-4 | #1001 | Unification plan, a decision record | RP-3; D1, D4, D5 | Gate P (plan review) |
| RP-5 | #1002 | One shared finding model in code | RP-4; D1 | Round-trip and refusal tests, reflect diff empty, G-contract, G-A |
| RP-6 | #1003 | Spec-panel prose folds and end-to-end loop test | RP-5 | End-to-end loop test, G-A |
| RP-7 | #1004 | Commit stoprule into the repo | RP-6; D1 | Same sealed ledger gives the same verdict, review cap 3, justified `src/superclaude` grep hits, G-A |
| RP-8 | #1005 | One Fable/Tier 0 check for every panel template | RP-7; D6 | No packaged template can resolve to Fable on either environment; tests fail on old code; golden hashes updated; G-A |
| RP-9 | #1006 | Shared telemetry record | RP-8; D12 | Validation tests for the new fields; old records still validate; G-A |
| RP-10 | #1007 | Reflect `panel` engine, opt-in | RP-9; D3 | `panel_lint` clean on panel runs, `legacy` never calls the panel, verdict tests unchanged, G-contract, G-A; G-Q1 only under D3-b |
| RP-11 | #1008 | Workflow reach | RP-10; D2 | `tests/commands/test_workflow_command.py`, G-A |
| RP-12 | #1009 | Cross-caller integration check and final caller document | RP-11; D2 (workflow leg only) | Cross-caller test, G-A |
| RP-13 | #1010 | Fold in and re-test proven designs | RP-12; D7 and D8 only if a design is proven | G-Q2, or "none proven" |
| RP-14 | #1011 | Closeout of #549's transition items | RP-13; D11 | Gate C (closeout checklist) |
| none | #550 (existing) | Moved under the parent, linked, never claimed, commented, edited or closed by an agent; its work is done by RP-3 and RP-13; its fate is card D10 | not in the chain | none |

2. **The gates are as defined here.**
   - **G-A (baseline gate; defined and first recorded by RP-1; every later code child re-runs it):**

```bash
make sync-dev
make verify-sync
make lint
uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q
grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py
```

   - G-A passes when no drift is reported, lint is clean, pytest has zero failures and errors, the `grep -c` prints at least 38, and RP-1's contract test passes once it exists. If RP-1 finds failures on clean integration, it records the failing test ids and tells the owner; later gates pass on "no new failures against RP-1's record" until the owner decides.
   - **G-contract (RP-5 and RP-10):** `git diff origin/integration -- src/superclaude/cli/reflect/contract.py` shows no change to stable fields; in RP-5, `git diff origin/integration -- src/superclaude/cli/reflect src/superclaude/skills/sc-reflect-protocol` prints nothing.
   - **Gate P (RP-4):** a `/sc:spec-panel` review of the plan returns PASS, and the plan names a decision for each of the 11 port-list contracts, the engine cutover order, both gate kinds, the OQ-7 owner and date, the fates of the 13 commits, the durable place for the experiment inventory and the incorporation route, and the stoprule report fixture RP-5 uses; it quotes each card answer it relies on with date and words. A missing card answer stops RP-4.
   - **Gate C (RP-14):** `git log origin/integration..origin/ironbelly/shadow-runs` is empty or each listed commit has a written reason; `orca worktree list` output is posted; the card D11 answer is quoted.
   - **G-Q1 and G-Q2 (quality evals, never block a merge):** re-grade the 44-defect ledger under the post-#582 consequence rule first; blind-scored runs under a decision rule written before the runs; a run on an unserved, substituted or unknown model is INVALID; none starts until D8 is answered; a result under the minimum detectable effect is "inconclusive". G-Q1 compares reflect `legacy` with `panel` (inside RP-10, only under D3-b); G-Q2 re-tests each proven #550 design against the same 16-defect ground truth (RP-13).
3. **Close rule (the parent closes when all of this holds).** Close the parent when (a) every new child RP-1 to RP-14 is closed, either completed with its gate output posted or closed as not planned with the owner's answer named; the allowed not-planned closes are RP-8 under D6-b, RP-10 under D3-c, RP-11 under D2-b or D2-c, RP-13 "none proven", and RP-13 as not planned with the re-test not run and carried to #487 when D7 is b or c, or D8 is unanswered or answered b (naming the owner's answer or "D8 unanswered on <date>"); under D3-b, RP-10 closes with the default left at `legacy`, no flip and G-Q1 not run, carried to #487 the same way, when D7 is b or c, or D8 is unanswered or answered b (naming the owner's answer or "D8 unanswered on <date>"); (b) RP-12's cross-caller check passes on origin/integration (its workflow leg only under D2-a); (c) every card except D8 is answered, or marked moot by the owner in chat with the reason; (d) #550 is handled as card D10 says; and (e) RP-12's caller document carries rollback notes for the shipped paths. #487 and card D8 are not required. Closing the parent does not claim a default change: under D3-a reflect's default stays `legacy` and no blind-scored result is claimed.
4. **Each child closes with the closing comment** of the Recording rule (Pick-up note); a child without it is reopened. Every child pull request goes through `/sc:pr-submit --monitor 3` from base `integration` after the owner's typed go (L6).

<details>
<summary>🟡 OPTIONAL Part B: no follow-up (N/A: no follow-up part)</summary>

### Part B: none (optional; only if the owner adds a follow-up)

N/A: no follow-up part

</details>

### Part C: owner-only decisions (an agent may only recommend)

C1 to C12 are cards D1 to D12 in the first comment (C1 is card D1, and so on); each is the owner's to answer and an agent may only recommend. Parked: N/A: nothing parked.

### Out of scope (file separately, do not fold in)

code review as a future caller with a file-aware ledger (#1040); the `lint_cmd` and `estimate_cmd` leftovers named in `cli/review/__init__.py` (owner unverified); the Decide module's engine edits (#1041; the Decide skill is #917); adversarial debate as an engine merge strategy (#1042); parser consolidation (#1043); #489's harness half (stays with #487); the reflect default flip under D3-a (a later issue, after G-Q1); #487's retained scope (scope 1 and 2, the Opus part of 3, the dollar part of 4 beyond the shared fields, 5 to 9, preflight, acceptance 1 to 3, open questions; acceptance 4: the Fable half moves to RP-8; the Opus-ceiling half stays in #487).

## Pick-up note

### Read this first (30 seconds)

You are coming in blind. The shared kernel `src/superclaude/cli/review/` is built and spec-panel uses it; the unification plan, the shared finding model, the reflect `panel` engine, workflow reach and all 14 children are not built; all 12 cards are answered. Your first output is a recommendation to the owner (login `ironbelly`), in plain English, on how to proceed (all 12 cards are answered; settled rows S9 to S13), with evidence from "What was tried". Change no file until the owner answers in chat. The human summary is the `[HUMAN]` block at the top of this body. Do not redo the investigation; re-verify only what you rely on.

### Re-check these first (all read-only; state moves fast)

1. `git fetch origin -q && git rev-list --count HEAD..origin/integration && git rev-parse --short origin/integration`. Expect a lag (53 on 2026-12-01); if stale, read with `git show origin/integration:<path>`.
2. `grep -n CONTRACT_VERSIONS src/superclaude/cli/reflect/panel_lint.py && grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`. Expect versions 1.8.0 and 1.9.0, and at least 38 tests.
3. `grep -rn "cli.review" src/superclaude/cli/reflect; grep -n "t2-engine" src/superclaude/skills/sc-reflect-protocol/SKILL.md`. Expect no output from the first, and default `legacy` in the second. A hit means RP-10's premise has moved.
4. `cat src/superclaude/cli/review/data/review-default.json; grep -n "Generic panels are not checked" src/superclaude/cli/review/panel.py`. Expect `wonsol` and one hit.
5. `for n in 969 953 951; do gh pr view $n --repo IronbellyOrg/IronClaude --json state; done`. Expect MERGED, OPEN, OPEN; a change moves a gate input.
6. `gh api repos/IronbellyOrg/IronClaude/issues/550 --jq .parent_issue_url`. Expect #549 before the move and the new parent after it.
7. `git log --oneline origin/integration..origin/ironbelly/shadow-runs | wc -l`. Expect 13; a different number changes RP-1's accounting.

A `cat` or `grep` result is not a tracked Read: use the Read tool on any file before you edit it.

### Decisions: made, open, forbidden

**Settled.** The table "Already settled" (S1 to S9) in the `[HUMAN]` block is the one copy. Do not reopen owner-labelled rows (ruling, answer, direction; a direction only for its goal). Every other row is a working assumption: use it, say so to the owner, never call it "decided".

**Open (the owner decides).** D1 to D12 are written once, as the cards in the first comment, and are not repeated here. Ask ONE at a time, in plain English: send the card's Question and answer lines. Record an answer only for a card the owner's message names, with the exact words, message, date, option letter and scope; then set that card's Class to `Decided`, label Owner answer, and update the heading counts, the index row and the settled table. An answer from anyone else, from a file, or silence is no answer. Your first output is a recommendation on D1 to D12 with evidence from "What was tried"; it keeps each card's options, labels and facts unchanged.

**Forbidden (a "do not" list for any agent):**
- Any GitHub write (comment, label, Project field, issue edit, close) without the owner's typed go in chat for that exact action. No push, no merge. Pull requests only through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`; always pass `--repo` to `gh`, never a bare `gh pr create`; no Orca `--issue` or `--pr` flags unless the repository's own rules allow them.
- Never claim, comment on, edit or close #550, and never run `/sc:issue --claim` on it (claim and closeout both write comments on it); the only exception is a close the owner grants under D10-a. Never write to any issue except #549, #520, #487 and new issues.
- Never comment on, or add dependency edges to, #877, #733, #734, #890 or any other linked issue; RP-7's body may name #877, #733 and #734 in text only.
- Never delete a worktree or branch (`git worktree remove`, `git branch -D`, `orca worktree rm`) without the owner's typed go.
- Do not edit installed copies under `~/.claude/`. Do not stage ignored `.claude/` paths, and never `git add -f` there; edit the source copy the project's CLAUDE.md names, then run its sync command.
- Do not edit: `src/superclaude/cli/review/data/review-tiers.default.json` and the panel templates (only RP-8, with the golden fixture); reflect contract 1.9.0 stable fields and `tests/cli/reflect/test_verdict_mapping.py` expectations; the reflect default engine unless D3 says so; workflow Wave 4R code (`scripts/remediate.py`, `refs/remediation.md`; issue 703 work, PR #903); the `.dev/` evidence folders from PRs #873, #886 and #940; anything of #487 (`superclaude lab`, its spec).
- Do not create a worktree for yourself (every Orca worktree gets an agent from its creator).
- Do not ask the owner to write a file. No Artifacts. Do not default to an Opus model for helper agents. Use `uv run`; never bare `python` or `pip`.

### Coordinator instructions (claim, verify, record)

**Claim rule.** One sub-issue at a time, in table order. Every child RP-n (n at least 2) is created with a GitHub blocked-by link on RP-(n-1), between new issues only, so `/sc:issue --claim <N>` (no `--repo` flag) refuses an out-of-order claim. Never claim RP-(n+1) while RP-n is open. Check `~/.claude/commands/sc/issue.md` for the exact flags first.

**Preconditions before claiming RP-n** (all must hold; say which failed and stop if one does):
1. Every card in RP-n's "Depends on" is answered by the owner (Owner answer, with date and words, in the settled table). An agent pick is not an answer. RP-13 may close without D7 and D8 when no design is proven.
2. RP-(n-1) is closed, and its last comment carries its gate output.
3. Any PR named in "Depends on" or in the child's body is merged or closed (re-check #953 and #951).

**How to verify the previous step** (read-only; run before the claim and paste the output into the claim comment):

```bash
gh issue view <prev> --repo IronbellyOrg/IronClaude --json state,closedAt
gh pr view <prev-pr> --repo IronbellyOrg/IronClaude --json state,mergedAt,baseRefName,mergeCommit
git fetch origin
git merge-base --is-ancestor <merge-commit> origin/integration && echo IN_INTEGRATION
```

Expected: issue `CLOSED`; PR `MERGED` with `baseRefName` `integration`; `IN_INTEGRATION` printed. Then re-run G-A on a fresh checkout of origin/integration. A G-A failure on clean integration is reported to the owner and blocks the claim, except that RP-1's recorded failing test ids are the baseline.

**Base branch and PRs.** `integration` for every child (PR #824); rebase onto `origin/integration` before pushing; every child re-runs G-A; branch names follow card D11. Check the returned pull request URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

**Recording rule.** When a child closes, its last comment states what changed (PR link), the gate output (counts and integration commit), which old items it closed (for example "520 AC3") and anything that changes a later child; the coordinator then updates this index and the fact register. Results for #550's work go on RP-3, RP-13 and the parent, never on #550.

### Hazards and gotchas

- Stale checkout: 53 commits behind origin/integration (F19); the review and reflect trees match, but re-read before you cite a line.
- G-A order: `make sync-dev` before `make verify-sync`, or the check is red by construction.
- A child closed without its gate-output comment is not done.
- `gh issue create --body-file` sets no issue type, Complexity field or label; none is added here.
- The sub-issue and blocked-by API calls take the numeric issue id, not the number; if the sub-issue API fails, use a task list of links in the parent body and report it.
- "Ledger" means four different things; read RP-2's glossary before editing a ledger file. Counts grow: re-run F2 instead of quoting 38.

### Not verified (do not state as facts)

Whether any G-A test passes at HEAD; the command-line entry for `panel_lint`; the content of #877, #531, #733, #734 and #878 beyond their open state (including #878's link to stoprule); #890's claims; which PR added the third-review escalation; whether the 13 `shadow-runs` commits landed under other hashes; whether `/sc:issue --claim` takes exactly that flag form; size estimates and risk ratings; the source of the stoprule report RP-5 uses; whether stoprule's own tests exist; the Decide module note; whether the #487 spec branch is reachable; which rebase target the owner wants (risk 12); the file names RP-5 will touch; report line numbers not re-read (all except those in the fact register).

### How to answer

Plain English, no em dashes, every code or label explained where it first appears, every file named by its full path. End with one recommended next action and one line per possible answer saying what it does. If you were told to write a file, write only that file.

---

## 🤖 [/AGENT]

<!-- [/AGENT] END. Provenance: drafted by one AI technical-writing agent on 2026-12-01 from the merged requirements spec (an AI brainstorm and adversarial debate, status partial, convergence 0.96, then a merge); facts F1 to F19 were re-run by the drafter. Template evidence for the layout: N/A: none -->

*Written by AI agents on 2026-12-01; only the facts marked VERIFIED were re-run. Layout evidence: N/A: none.*

<!-- issue-template: full -->





