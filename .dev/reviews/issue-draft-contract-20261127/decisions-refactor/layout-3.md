# Layout 3: decisions and questions section, for the person who answers one decision at a time in chat

Written 2026-11-27 by layout agent 3 (angle: a card the owner can answer from alone, with answer lines, and a clear view of what is still open versus already settled). Brief: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/decisions-refactor/00-brief.md`. Issue body used as the source of every fact: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reviews/issue-draft-contract-20261127/FINAL-body.md`. Decide spec cited by section number: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md` ("spec" below). Exemplar: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md`.

Where the spec and the exemplar disagree I follow the spec and say so. Terms: "FINAL-body" is the issue body file above; "fact F1 to F11" are its fact-register rows.

## Contents
1. Section layout (paste-ready replacement of the human decisions table)
2. The card template
3. D1 to D4 in that layout (they are already inside section 1; this part lists the authority checks behind them)
4. Agent-side mirror
5. Outside-section changes and open questions for the Decide-skill session
6. Self-check

## 1. Section layout (paste-ready)

Replace the table headed "### 🗳️ 4 decisions (answer in chat; no file needed)" in the `[HUMAN]` block (FINAL-body lines 38 to 45) with everything between the two PASTE lines. Notes on the layout, outside the paste:
- No GitHub alert is used inside it. The body already has two (IMPORTANT near the top, CAUTION below the check list); GitHub's writing guide says alerts cannot be nested inside other elements, should not be placed consecutively, and suggests at most two per article (fetched 2026-11-27 from docs.github.com basic writing syntax; the five types are NOTE, TIP, IMPORTANT, WARNING, CAUTION). The cards sit inside `<details>`, so an alert there would break that rule anyway.
- The `<details>` convention (a blank line after `</summary>`) is the one the body already uses. The GitHub page I fetched says nothing about `<details>`, so that part is UNVERIFIED against the docs and rests only on the body's existing use.
- It works for 1 decision (one index row, one card) or 20 (20 rows, 20 collapsed cards, the same small tables). The index row is the only thing read first.

*PASTE STARTS BELOW THIS LINE*

---

### 🗳️ Decisions: 4 open, 0 answered (answer in chat; no file needed)

*State recorded 2026-11-27: 🟡 4 open, ✅ 0 answered. Chat is the live record: an answer you give there reaches this page only after your typed go. Plain meaning of every label and class: "Labels and classes" at the end of this section.*

**How to answer.** One decision at a time. Read its row below. Open its card only if you want the reasoning. Then reply in chat with the copy-paste reply on the card's last line (for example `D2-A`). Suggested order: D2 first; D4 and D3 matter only if D2 is not `D2-drop`; D1 can be answered at any time. An agent's pick is a recommendation, never your decision.

| # | Decision in plain words | Class | Agent's pick (not yours) | Reply codes | Ask after |
|---|---|---|---|---|---|
| D1 | What happens to issue 534, whose launched session stopped early | 🟡 OPEN | Leave it for now (confidence: N/A) | `D1-a` leave it, `D1-b` stop or re-scope it by hand, `D1-c` you run `reset` | none |
| D2 | Fix the rulebook only, or also change the `status` tool | 🟡 OPEN | Rulebook fix (A) now, `status` change (B) later (confidence: N/A) | `D2-A`, `D2-A+B`, `D2-drop` | none |
| D3 | Where the `status` change (B) would live | 🟡 OPEN | Its own pull request, linked to #816 and #819 (confidence: N/A) | `D3-own`, `D3-816`, `D3-819` | D2 is `D2-A+B` |
| D4 | Which branch the rulebook pull request starts from | 🟡 OPEN | `integration` (confidence: N/A) | `D4-integration`, `D4-master` | D2 is not `D2-drop` |

Also owner-only, **not asked in this issue**: C3 whether to clear four stale `claimed` entries in the watcher's store; C4 whether to remove two stale pre-push hook files; C5 whether the stale `first-run.txt` gate line needs its own issue. They get a card only when you want them asked.

<details>
<summary>✅ Already settled: 2 decided by you, 2 locked by those (provisional), 2 not yet your decision (S4, S5), 1 fact (S7). Open to see who decided what.</summary>

| ID | What is settled | Class | Label | Your words found? | What I could check |
|---|---|---|---|---|---|
| S3 | A person's typed go in chat (or a dashboard response once it ships) is the only approval for a push, a merge or a GitHub write | ✅ DECIDED | Owner direction | Yes, in agent memory: 2026-11-17, extended 2026-11-26 (file `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/approvals-through-chat-never-files.md`) | The memory file was read; the rule's text in `WORKER-CONTRACT.md` was not re-read |
| S6 | Pull request 707's watcher design stays in force; none of Clay's issue-655 design is adopted (your rule R38) | ✅ DECIDED | Owner ruling | Yes, in agent memory: 2026-11-21 (file `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/zero-setup-watcher-decisions.md`) | The memory file was read; the requirements file it cites was not opened |
| S1 | The watcher never relaunches an `unknown` launch by itself | 🔗 LOCKED by S6 | Inference | Not found as your words | Behaviour VERIFIED in code (`cycle.py`, fact F4). That the rule belongs to PR 707's design ("FR-21") is stated in the body and was not re-read. Provisional: falls back to 🟡 OPEN if that quote is not found |
| S2 | The watcher's store (`dispatch.json`) stays a closed schema: no new fields (rule R23) | 🔗 LOCKED by S6 | Inference | Not found as your words | As S1; the body quotes a code comment at `cycle.py` lines 1366 to 1371. Provisional |
| S4 | A supervising session starts a worker only at level `none` | 🟡 OPEN (downgraded) | Unverified | Partly: on 2026-11-18 you told the coordinator "Yes take on those duties" (memory file `issue-pipeline-duties-accepted.md`), which covers the duties as a whole, not this sentence | Conflict: that memory file also says a later pull request deleted the duties; the body says that note is stale and the section exists on master. Not resolved here |
| S5 | A front-matter block in `next-steps.md` is rejected | 🟡 OPEN (agent default you can lift) | Agent triage | No: the judge's merge of three drafting agents rejected it | Reasons are in the body's "What was tried", section 5 |
| S7 | The ship gate (the switch that lets the watcher launch Full and Full Submit levels) is open | N/A: a fact, not a decision | N/A | Who authorized opening it: UNVERIFIED | Code VERIFIED: `GOVERNED_LEVELS_ALLOWED = True` on master (fact F8) |

Agents treat S1 to S7 as constraints they may not break. They may not call S1, S2, S4 or S5 "decided by the owner".

</details>

<details>
<summary>🟡 D1 OPEN: What happens to issue 534? (agent's pick: leave it for now)</summary>

**🎯 Decide**

| | |
|---|---|
| **Choice** | What to do about issue 534 now: leave it, stop its session by hand, or run `reset` yourself |
| **Why now** | The watcher launched a Full Submit session for 534 on 2026-11-27 at 03:26 UTC. It stopped early: only `scout.md` was written (03:27). The watcher saved the launch as `unknown` and will never relaunch it by itself. Only you may pick (the body's owner-only item C1). Nothing breaks today; the options differ in the risk of a second agent |
| **Affected** | Issue 534; its Orca terminal (`term_87d1be5d-8274-47c9-9582-8dfb43d52023`), which the body calls part of your current work; its Project item (Status `Backlog`, Pipeline `Full Submit`, Approved empty) |
| **Cost of waiting** | None today: every watcher cycle for 534 ends with exit 0. After about 2026-11-28 03:26 UTC the `status` tool lists 534 as stale, with no level, stage or claim line (INFERRED from its 24-hour rule) |

**📖 Words used.** *Watcher*: the timer-run program (`superclaude issue-watch`) that launches an AI session for each approved issue. *`unknown`*: the watcher could not confirm the session started. *Full Submit*: the launched agent owns the issue and may push a branch and open a pull request. *Claim*: that session's first job (look the issue up, check it, write a summary). *`reset`*: your own command `issue-watch reset 534 --forfeit-guarantee`, which clears the entry so the watcher may launch again. *Claim marker*: the comment `<!-- sc:issue:claim -->` a finished claim posts.

**⚖️ Options**

| ID | Option and what it does | For | Against | Undo? Feasible? | Evidence |
|---|---|---|---|---|---|
| `a` | **Leave it for now** (do nothing). Nothing is changed. The entry clears by itself if the claim ever posts its marker comment | No risk of a second agent; no state touched | 534 stays unfinished and unexplained; shows as stale after 24 hours | Undo: yes, you can choose b or c later. Feasible: nothing to do | Fact F1: entry `unknown`, no operation id. Fact F5: 0 claim marker comments |
| `b` | **A person stops or redirects the session by hand**, then closes or re-scopes 534. Agents do none of it | Ends a session that may be alive while Approved is empty (INFERRED) | Touches a terminal that belongs to your current work; its screen showed other work (issue 409), read by the drafting agents, not by the judge | Undo: INFERRED no, a stopped session cannot be resumed from where it was. Feasible: needs you or a person you name | Fact F9: terminal connected. Fact F7: Status now `Backlog` |
| `c` | **You run `reset` yourself** in your own terminal. The watcher may then launch 534 again | Lets 534 run through the pipeline again | Can start a SECOND Full Submit agent while the first may still be alive; needs Status moved to an allowed value and Approved set again; an old warning about a stale pre-push guard may recur; gives up the watcher's launch guarantee | Undo: INFERRED no, a second agent that pushes cannot be un-pushed by this card. Feasible: yes, in your terminal only | The body's Pick-up note, D1 text; issue 703's launch warning (body, section G) |
| Ask the owner | N/A: this card is the ask | N/A | N/A | N/A | N/A |

Argued by: N/A for every option (no isolated debate ran; the options come from three drafting agents and the judge's merge).

**🤖 Agent's pick (the agent's, not yours): `a` now.** `b` if you want 534 re-run later; `c` only after the old session is confirmed dead. Why it beats the rivals (INFERRED): `b` and `c` both act on a session whose state is not verified, and `c` can put two agents on one issue. Confidence level: N/A (no source gives one). Basis: N/A. Uncertainty: why the claim stopped, who changed the Project fields at about 13:36 UTC, and what the terminal shows now are all UNVERIFIED.

**🧱 What this rests on**

| Premise | Label | Source |
|---|---|---|
| The watcher never relaunches an `unknown` launch | Inference (S1) | Code VERIFIED (fact F4); owner words not found |
| `reset` may only be run by the owner | Unverified | Stated as present contract in the body's section F; not re-read |
| 534's entry is `unknown`, no operation id; 0 claim markers; Status `Backlog` | Fact VERIFIED | Body's facts F1, F5, F7 |
| Approved is empty; Project item last changed 13:36:30 UTC by someone unknown | Fact reported by two drafting agents, not re-run by the judge | Body's timeline; who changed it is UNVERIFIED |

Conflicts: none known.

**🔍 Checked.** Claims counted and checked by an independent verifier: N/A: no Decide run yet. Re-run by the judge (per the body): the entry state, 0 claim markers, Status `Backlog`, terminal connected. Unknown: why 534's claim stopped; why Orca's reply was unreadable (log `/home/coder/.aidev/logs/issue-watch.log` not read); who moved Status and cleared Approved; the terminal's current screen. Searched: the watcher's store, the kept claim lines, the audit log, issue 534's comments, the Orca terminal list.

**🔗 Effects on other work**
- Issue 819 (the designed retry of an `unknown` launch through Orca's operation id, OPEN, not built): 534 has no operation id, so 819 as written does not cover it. `D1-c` must not pre-empt it. Needs your say.
- Issue 788 (the same idea for worker starts, OPEN): a consistent rule for both launch paths would help. No action.
- Issue 821 (size bound for the store, OPEN): nobody edits `dispatch.json` by hand. No action.

**🔀 Would flip**

| If this changes | Winner becomes | Why | You would see it as | Who can resolve |
|---|---|---|---|---|
| The old session is confirmed dead | `c` becomes reasonable | The second-agent risk is gone | `orca terminal list --worktree path:/home/coder/workspaces/worktrees/IronClaude/Coordinator --json` shows no `sc-issue-claim-534` terminal, and a person has looked | You |
| You want 534 re-run later | `b` | The old session must be stopped first | Your word in chat | You |
| The claim posts its marker comment | The entry becomes `claimed` by itself; the question is moot | The watcher's own rule (fact F4) | A comment containing `<!-- sc:issue:claim -->` on issue 534 | The watcher |

**💬 Reply**

Question: *What should happen to issue 534?*
- `D1-a`: nothing changes now. Authorizes nothing.
- `D1-b`: you or a person you name stops or redirects the session and closes or re-scopes 534. Authorizes no agent to do any of it; any GitHub write still needs your typed go.
- `D1-c`: you run `reset` in your own terminal and the watcher may start a second agent. Authorizes no agent to run `reset`; agents never do.

If you wait: nothing changes. Default if unanswered: `D1-a`.
**Copy-paste reply:** `D1-a`

**🗂️ Card record.** Revision r1, 2026-11-27. Digest: N/A: no Decide run yet. Source: the body's `[HUMAN]` table row 1 and Pick-up note D1. Aliases: N/A: none. Gates (script check and blind read): not run.

</details>

<details>
<summary>🟡 D2 OPEN: Fix the rulebook only, or also change the `status` tool? (agent's pick: rulebook fix now, `status` later)</summary>

**🎯 Decide**

| | |
|---|---|
| **Choice** | Part A only (edit one rulebook bullet and add tests), A and B together, or neither |
| **Why now** | It is "Step 0" of the work: no agent may edit a file before you answer. The rulebook told the supervising session to read an issue's level and stage from `next-steps.md`, a file written late in a claim. On 534 it did not exist, the session guessed `none` and `plan`, and the true values were `Full Submit` and `spec` |
| **Affected** | Part A: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_worker_contract.py`. Part B: the watcher's `status_report` in `cycle.py` and its tests in `tests/issue_watch/test_cli.py` |
| **Cost of waiting** | The next watcher-claimed issue that stops early may get the same wrong guess (INFERRED from the body's root causes RC1 and RC2) |

**📖 Words used.** *Rulebook* or *worker contract*: `WORKER-CONTRACT.md`, the supervising session's rules. *Level* (Project field `Pipeline`): `none`, `Worktree`, `Full` or `Full Submit`, how far the launched agent may go. *Stage* (Project field `Status`): Research, Spec, Plan or Debug, which job to run. *Claim line*: the command the watcher launched (here `--pipeline full --submit --stage spec`), kept in `launch-prompts.json`. *Part A*: the bullet edit. *Part B*: make `superclaude issue-watch status` list every `unknown` launch with its claim line.

**⚖️ Options**

| ID | Option and what it does | For | Against | Undo? Feasible? | Evidence |
|---|---|---|---|---|---|
| `A` | **Rulebook fix only.** The adoption bullet says: read the kept claim line first; treat `next-steps.md` as a copy; ask the owner when no source exists; start a worker only at level `none`; report an `unknown` entry without re-claiming, resetting or relaunching it. Plus tests | Small: one bullet and tests, proposed limit about 60 changed lines; no state touched | Leans on a best-effort side file; names a file layout the watcher owns; edits the same file as issues 772 and 774 (merge conflict possible); does not fix `status`'s blind spot | Undo: yes, revert one commit. Feasible: yes | Body sections 3 to 5; facts F2, F11 |
| `A+B` | **Both together.** A plus B, in one change | Also closes the blind spot: today `status` shows nothing for 534 for 24 hours | B changes Python and tests that pin the `status` output; alters the watcher design's status shape; overlaps issues 816 and 819; bigger diff | Undo: yes by revert, but the tests are changed on purpose. Feasible: yes; whether B is safe near `launch.retry_argv` is UNVERIFIED | Body Part B; section "Relevant files" B |
| `drop` | **Neither.** Do nothing | No risk, no work | The rulebook keeps naming a source that may not exist, so the same guess can recur (INFERRED) | Undo: yes. Feasible: nothing to do | Body root causes RC1, RC2 |
| Ask the owner | N/A: this card is the ask | N/A | N/A | N/A | N/A |

Argued by: N/A for every option (no isolated debate ran).

**🤖 Agent's pick (the agent's, not yours): `A` now; B later as its own pull request.** Why it beats the rivals: A is small and reversible; B changes Python and pinned tests, so it deserves its own review (the body's reasoning). `drop` leaves the cause in place. Confidence level: N/A. Basis: N/A. Uncertainty: A leans on a file the watcher may not have written (best effort).

**🧱 What this rests on**

| Premise | Label | Source |
|---|---|---|
| The bullet says level and stage come from `next-steps.md`, which the claim writes only at its Wave 5 | Fact VERIFIED | Body RC1 |
| The true values for 534 were `--pipeline full --submit --stage spec` | Fact VERIFIED | Body fact F2 |
| The kept claim line is best effort | Fact VERIFIED | Body section 3 (the code's own docstring) |
| "A now, B later" is the better order | Inference | The body's recommendation; no owner words |

Conflicts: none known.

**🔍 Checked.** Claims counted and checked by an independent verifier: N/A: no Decide run yet. The body records that the judge re-read the adoption bullet's line on master (fact F11). Unknown: the line numbers of the pinned tests (not re-read); what `launch.retry_argv` does; a design note `docs/designs/issue-watcher-status-pipelines.md` that nobody read. Searched: the contract, the watcher code, the claim skill, the tests that mention the bullet.

**🔗 Effects on other work**
- Issue 772 (stage flow through the watcher): same section; its false last sentence of the "Status to command" bullet stays untouched here. Needs no action from you.
- Issue 774 (docs refresh of the contract): edits the same file; whoever lands second rebases. Needs no action.
- Issues 816 (alert after three bad cycles) and 819 (retry through the operation id): overlap B only (see D3).
- Issue 891 (adds a fifth stage): the new wording must not hard-code four stages.

**🔀 Would flip**

| If this changes | Winner becomes | Why | You would see it as | Who can resolve |
|---|---|---|---|---|
| The kept claim line proves often missing | `A+B` | If it is lost, level and stage cannot be recovered; `status` would then need to show them (INFERRED from the body's section G) | More `unknown` entries with no line in `launch-prompts.json` | You, after a person checks |
| Issue 772 or 774 merges first | No change: `A` still wins | Only the base of the edit moves | The merge on the main branch | N/A |

**💬 Reply**

Question: *Rulebook fix only, both, or neither?*
- `D2-A`: an agent may edit the two allowed files on a branch and show you the exact new bullet text. Authorizes no push, no pull request and no GitHub write; each needs your typed go.
- `D2-A+B`: the same, plus the `status` change. Authorizes the same limits.
- `D2-drop`: nothing is edited. Ends the work on this issue.

If you wait: no file is edited. Default if unanswered: nothing is edited.
**Copy-paste reply:** `D2-A`

**🗂️ Card record.** Revision r1, 2026-11-27. Digest: N/A: no Decide run yet. Source: the body's `[HUMAN]` table row 2 and Pick-up note D2. Aliases: N/A. Gates: not run.

</details>

<details>
<summary>🟡 D3 OPEN: Where would the `status` change (B) live? (agent's pick: its own pull request). Ask only after D2 is `D2-A+B`.</summary>

**🎯 Decide**

| | |
|---|---|
| **Choice** | Put the `status` change in its own pull request, fold it into issue 816's work, or fold it into issue 819's work |
| **Why now** | It matters only if you chose B in D2. The pull request for B must say which of the three it belongs to, or you say in chat to keep them separate (body, Part B item 4) |
| **Affected** | Issues 816 and 819; the watcher's `status` output and its pinned tests |
| **Cost of waiting** | None until D2 is `D2-A+B` |

**📖 Words used.** *B*: the `status` change from D2. *Operation id*: the number Orca gives a launch so it can be asked about later; 534 has none. Issue 816: an alert after three bad watcher cycles. Issue 819: one retry of an `unknown` launch through the operation id.

**⚖️ Options**

| ID | Option and what it does | For | Against | Undo? Feasible? | Evidence |
|---|---|---|---|---|---|
| `own` | **Its own pull request**, linked to 816 and 819 | Keeps each design small; neither issue is pre-empted | A third piece of work touching `status` | Undo: yes. Feasible: yes | Body, issue table rows 816, 819 |
| `816` | **Fold into issue 816** (alert on bad cycles). That issue would make `status` exit non-zero after three bad cycles | Same program, same output | 534's state yields exit 0 every cycle, so 816 would not flag it as written | Undo: N/A. Feasible: 816 is OPEN and not built | Body, issue table row 816 |
| `819` | **Fold into issue 819** (retry of `unknown` launches) | Same topic: `unknown` launches | 819 needs an operation id; 534 has none, so it is a poor home for a case like 534 (INFERRED). Whether Orca's retry could start a second session is UNVERIFIED | Undo: N/A. Feasible: 819 is OPEN and not built | Body, issue table row 819 |
| Do nothing | N/A: it is `D2-drop`, decided in D2 | N/A | N/A | N/A | N/A |
| Ask the owner | N/A: this card is the ask | N/A | N/A | N/A | N/A |

Argued by: N/A for every option.

**🤖 Agent's pick (the agent's, not yours): `own`.** Why it beats the rivals (INFERRED): 816 would not catch 534 and 819 needs an id 534 lacks. Confidence level: N/A. Basis: N/A. Uncertainty: neither 816 nor 819 is built, so both could change shape.

**🧱 What this rests on**

| Premise | Label | Source |
|---|---|---|
| 816 would exit non-zero only after three bad cycles; 534 yields exit 0 | Fact VERIFIED (judge-run `status`) | Body root cause RC3 |
| 819 needs an operation id; its "never relaunches" rule must stay true | Fact (issue text); owner question Q2 on 819 is unanswered | Body issue table |
| 819 is a poor home for 534's case | Inference | Body Pick-up note D3 |

Conflicts: none known.

**🔍 Checked.** Claims counted and checked by an independent verifier: N/A: no Decide run yet. Unknown: whether Orca's retry can start a second session; the content of the two issues beyond what the body quotes. Searched: the body's issue table (states read 2026-11-27).

**🔗 Effects on other work.** Issue 816 and issue 819 are the two homes; choosing `816` or `819` hands the `status` change to that issue's work. The dashboard (issue 718) would need the same level and stage source. No action from you beyond the answer.

**🔀 Would flip**

| If this changes | Winner becomes | Why | You would see it as | Who can resolve |
|---|---|---|---|---|
| 819 is redesigned to cover entries with no operation id | `819` | Its main weakness for 534 is gone (INFERRED) | A new design in issue 819 | You |
| 816 is widened to alert on `unknown` entries, not only failed cycles | `816` | Its main weakness is gone (INFERRED) | A new design in issue 816 | You |

**💬 Reply**

Question: *Where should the `status` change live?*
- `D3-own`: B gets its own pull request, linked to 816 and 819. Authorizes nothing yet; it applies only after `D2-A+B`.
- `D3-816`: B is handed to issue 816's work. Same limit.
- `D3-819`: B is handed to issue 819's work. Same limit.

If you wait: nothing happens; the question only matters after `D2-A+B`. Default if unanswered: `own`, as an agent default you can lift.
**Copy-paste reply:** `D3-own`

**🗂️ Card record.** Revision r1, 2026-11-27. Digest: N/A: no Decide run yet. Source: the body's `[HUMAN]` table row 3 and Pick-up note D3. Depends on: D2 (the spec's `edges.json`, written here by hand). Aliases: N/A. Gates: not run.

</details>

<details>
<summary>🟡 D4 OPEN: Which branch does the rulebook pull request start from? (agent's pick: `integration`). Ask only after D2 is not `D2-drop`.</summary>

**🎯 Decide**

| | |
|---|---|
| **Choice** | Start the pull request from, and open it against, `integration` or `master` |
| **Why now** | The pull request cannot be opened without a base, and the body's sources point both ways. It matters only if D2 is not `D2-drop` |
| **Affected** | The pull request for the rulebook fix; the contract file's line numbers (the adoption bullet is line 302 on master and 296 in the stale checkout) |
| **Cost of waiting** | None until D2 is answered. Until you answer, the agent follows the repo's `CLAUDE.md` (an agent default you can lift) |

**📖 Words used.** *Base branch*: the branch a pull request is built on and merged into. *`master`*: the production branch. *`integration`*: the testing branch that feeds `master`. *Superset*: master holds every commit integration holds, plus 8 more.

**⚖️ Options**

| ID | Option and what it does | For | Against | Undo? Feasible? | Evidence |
|---|---|---|---|---|---|
| `integration` | **Branch from and open against `integration`.** This is also the do-nothing option: it is what the repo's `CLAUDE.md` says today | Matches the repo's written workflow and the issue 703 notes | Your rule of 2026-11-17 asks for a rebase onto `origin/master` before a pull request; whether it applies to this one is an interpretation (INFERRED) | Undo: a base can be changed before the pull request is opened. Feasible: yes | Body Pick-up note D4; memory `rebase-on-master-before-pr.md` |
| `master` | **Rebase onto `origin/master` and open against it** | Follows your 2026-11-17 rule; master is a strict superset of integration by 8 commits, so it has all the needed code (judge-verified, fact F10, volatile) | Differs from what the repo's `CLAUDE.md` says today | Undo: as above. Feasible: yes | Fact F10; memory file |
| Ask the owner | N/A: this card is the ask | N/A | N/A | N/A | N/A |

Argued by: N/A. The body notes that draft A said master and draft B said master, then integration.

**🤖 Agent's pick (the agent's, not yours): `integration`**, because the repo's `CLAUDE.md` says so. Why it beats `master` (the body's reasoning): either base has the needed code, so the written workflow decides. Confidence level: N/A. Basis: N/A. Uncertainty: the body's two drafts disagreed.

**🧱 What this rests on**

| Premise | Label | Source |
|---|---|---|
| The repo's `CLAUDE.md` on disk says branch from and open against `integration` | Fact VERIFIED in the body | Body Pick-up note D4 |
| Rebase onto `origin/master` before pushing a pull request | Owner ruling, 2026-11-17, scoped to issue 552's stage 3 "and any later stage work" | `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/rebase-on-master-before-pr.md` |
| That rule covers this pull request | Inference | Not stated by you |
| "Until answered, follow `CLAUDE.md`" | Agent-accepted default | Body Pick-up note D4 |

Conflicts: yes, the two sources point to different bases. Unresolved; this card is how you resolve it.

**🔍 Checked.** Claims counted and checked by an independent verifier: N/A: no Decide run yet. The judge verified only that master is a strict superset of integration by 8 commits (volatile: re-run `git rev-list --left-right --count origin/master...origin/integration`; the judge saw `8 0`). Unknown: whether integration's bullet line is 296 and master's 302 beyond the drafts' reports. Searched: the repo `CLAUDE.md`, issue 703's notes, the memory file.

**🔗 Effects on other work.** The pull request body must say the change touches the same file as issues 772 and 774 and why the edits do not collide (body, Part A item 7). Whichever of 772 or 774 lands second rebases.

**🔀 Would flip**

| If this changes | Winner becomes | Why | You would see it as | Who can resolve |
|---|---|---|---|---|
| You confirm the 2026-11-17 rebase rule applies to every pull request | `master` | The rule would outrank the written workflow | Your reply | You |
| `integration` falls behind in a way that lacks code the edit needs | `master` | Today either base has it (judge-verified); that could change | The count from the command above | A person re-running it |

**💬 Reply**

Question: *Which base branch should the rulebook pull request use?*
- `D4-integration`: the pull request starts from and opens against `integration`. Authorizes nothing by itself: no push, no pull request, until your typed go.
- `D4-master`: the pull request starts from `origin/master` and opens against `master`. Same limit.

If you wait: nothing is pushed. Default if unanswered: `integration`.
**Copy-paste reply:** `D4-integration`

**🗂️ Card record.** Revision r1, 2026-11-27. Digest: N/A: no Decide run yet. Source: the body's `[HUMAN]` table row 4 and Pick-up note D4. Depends on: D2. Aliases: N/A. Gates: not run.

</details>

<details>
<summary>🏷️ Labels and classes (plain meaning)</summary>

**Class: what state is this decision in?**

| Class | Plain meaning |
|---|---|
| 🟡 OPEN | You have not answered yet, or only an agent's default exists. Waiting for you |
| ✅ DECIDED | You answered it yourself, with a dated quote and its scope |
| 🔗 LOCKED | Another decision of yours already settles it; the result shown is an inference, not your word |
| ➡️ MOVED | It was handed to another issue, with that issue's agreement |

**Label: who made this statement true?** Only the first three may be reported as decided.

| Label | Plain meaning | Counts as decided? |
|---|---|---|
| Owner answer | Your direct answer to the named question | Yes, for that scope |
| Owner ruling | Your explicit resolution of a disputed rule | Yes, for that scope |
| Owner direction | Your stated goal or priority | Only for that direction, not for unstated details |
| Agent-accepted default | A reversible choice agents adopted; you can lift it | No |
| Agent triage | An agent narrowed, deferred or moved work | No |
| Inference | An agent's reasoning from other facts | No |
| Unverified | Support is missing or was not checked | No |

Other words: **confidence** is high, moderate or low with a stated basis; a bare number is not accepted, so `N/A` means no source gave one. **Gates** are the Decide pipeline's script check and blind read; none has run on these cards.

</details>

*PASTE ENDS ABOVE THIS LINE*

---

## 2. The card template

**Rule for absent content.** Write `N/A: <short reason>` (for example `N/A: no Decide run yet`). Never leave a cell blank and never invent a value. A "none" with a reason is fine for effects and dependencies (spec section 2). REQUIRED means the spec (section 2, "Card fields: all are required") demands the field; OPTIONAL means it comes only from the exemplar or from this layout's reading aids.

**Authority legend and classes.** One copy only, kept in the pasted block above ("Labels and classes", the last collapsed block). The Decide template should carry that text once; cards refer to it and do not repeat it. Short form: classes OPEN, DECIDED, LOCKED, MOVED (spec section 5); labels Owner answer, Owner ruling, Owner direction (these three may establish "decided"), Agent-accepted default, Agent triage, Inference, Unverified (spec section 3). Human wording for each is in that block.

**Index row (one per card, REQUIRED for every card, any class).** Columns: `#` | decision in plain words | class | agent's pick, with confidence in brackets | reply codes | ask after. A DECIDED, LOCKED or MOVED card appears in the "Already settled" table instead of the open index, with the same row fields plus the label and what could be checked.

**Card sections** (each a bold marker line inside one `<details>`; summary line: `<class icon> <id> <CLASS>: <plain question>? (agent's pick: ...)`):

| Sec | Marker | Spec key (section 2) | REQ / OPT | If absent |
|---|---|---|---|---|
| 1 | 🎯 Decide | `choice`, `why_now`, `affected`, `cost_of_waiting` | REQUIRED | `N/A: <reason>`; never blank |
| 2 | 📖 Words used | `glossary` (every code, issue number and label explained in a few words) | REQUIRED | Write `N/A: no codes used` only if true |
| 3 | ⚖️ Options | `options[]`: `id`, `name`, `description`, `benefit` (For), `cost` (Against), `reversibility` (Undo), `feasibility` (Feasible), `evidence_refs`, `defender` | REQUIRED; rows for do nothing and ask the owner are always present (spec section 6) | Cell `N/A: <reason>`; if the card is itself the ask, the ask-the-owner row says so |
| 4 | 🤖 Agent's pick | `pick`: `option_id`, `beats_each_rival`, `confidence_level`, `confidence_basis`, `uncertainty`; always labelled "the agent's, not yours" | REQUIRED | `confidence_level` `N/A: no source gives one` (see open question 1); never a bare percentage |
| 5 | 🧱 What this rests on | `authority_labels`, `premise_ids` (one row per premise: statement, label, source), `conflicts`, `constraints`, `defaults` (agent defaults shown apart from constraints) | REQUIRED | `Conflicts: none known`, or `N/A` with reason |
| 6 | 🔍 Checked | `claims_total`, `claims_checked`, `unknowns`, `searched_sources` | REQUIRED | Counts `N/A: no Decide run yet`; `unknowns` and `searched_sources` must still be listed by hand |
| 6a | (same block) "Checked personally by the author" | Exemplar only (its Decision 5 "Validation (done personally)") | OPTIONAL | Omit; the spec counts only the independent verifier's checks (section 7), so this line never replaces the counts |
| 7 | 🔗 Effects on other work | `effects[]`: related work in plain words, what changes for it, permission needed; `dependencies` here too | REQUIRED | `none: <reason>` |
| 8 | 🔀 Would flip | `flips[]`: changed condition, alternate winner, reason, observable trigger, who can resolve (spec section 8); at least one row, or the full list of tested conditions | REQUIRED | Not allowed to be empty |
| 8a | (same block) Re-evaluation table after an owner what-if | Exemplar Decision 1 (shown twice) | OPTIONAL | Omit; spec section 12 says one card with a revision history |
| 9 | 💬 Reply | `answer_question`, `answer_lines[]` (one line per option, each saying what it does), `wait_consequence`, `default_if_unanswered`, `authorizes` | REQUIRED | `default_if_unanswered`: write what happens, even if "nothing" |
| 9a | (same block) Copy-paste reply | Exemplar "sentence for the owner" (its Decision 4) | OPTIONAL | Omit; the answer-line code serves |
| 10 | 🗂️ Card record | `id`, `revision`, `digest`, `source_location`, `aliases`, `title`, `question` (title and question sit in the summary line and "Decide"), plus gate state | REQUIRED | `digest` `N/A: no Decide run yet`; `aliases` `N/A: none`; gates `not run` |
| index | Ask after | `edges.json` row (spec section 5) | REQUIRED when a card depends on another | `none` |

**Answer-line rules** (spec section 2): one line per option, form `Code: this does ...`; a line never joins two actions; never one question that asks the owner to accept several cards. Codes are the card id plus the option id (`D2-A`), so one chat message can answer one card without ambiguity and an answer is recorded only for a card named explicitly (spec section 2, 40-decision rule).

**Chat view** (spec section 2: one complete card, then wait). Same sections in the same order as plain text, with no `<details>`: choice and why now; words used; options as short paragraphs (for, against); the agent's pick marked as the agent's; what it rests on; what was checked; effects; would-flip lines; then the answer lines last, and the copy-paste reply as the final line. The index and "Already settled" tables are sent only on the owner's request or once at the start. Example for a short card (D4 in chat):

> **D4 (open): which branch should the rulebook pull request use?** Words: base branch = the branch the pull request is built on and merged into. Why now: a pull request needs a base and two sources disagree (the repo's `CLAUDE.md` says `integration`; your 2026-11-17 rule says rebase onto `origin/master`). Options: integration (matches the written workflow; may not follow your rule), master (follows your rule; differs from `CLAUDE.md`; master is ahead by 8 commits, either has the needed code). Agent's pick, not yours: integration. Rests on: CLAUDE.md fact (verified); your 2026-11-17 rule (owner ruling, scope: issue 552 stage 3 and later stage work); that it covers this PR (inference). Would flip: you confirm the rule covers every PR. Reply: `D4-integration` = start from and open against integration; `D4-master` = start from origin/master and open against master. Neither pushes anything. If you wait: nothing is pushed; I use integration.

**Open versus settled, in one place.** The heading counts ("4 open, 0 answered"), the class icon on every index row and summary line, and the separate "Already settled" block with its own count line are the only three places state appears. After the owner answers a card in chat the agent changes only: the heading count, that row's class to ✅ DECIDED, the card's label to Owner answer or Owner ruling with the quoted words, date and scope, and the "Already settled" count. That edit is a GitHub write, so it needs the owner's typed go (body's Forbidden list; spec section 9).

## 3. D1 to D4 in that layout: authority audit

The four cards are inside the paste block in section 1. Every fact in them comes from FINAL-body (the "Pick-up note", the fact register F1 to F11, the issue table and "What was tried"); where I added a reading it carries INFERRED. This table is the honesty check on them.

| Card | Class shown | Anything shown as decided? | Labels used | Confidence figure | Where the recommendation sits |
|---|---|---|---|---|---|
| D1 | 🟡 OPEN | No | Fact VERIFIED, Inference, Unverified | N/A: FINAL-body gives none | Section 4 of the card, marked "the agent's, not yours" |
| D2 | 🟡 OPEN | No | Fact VERIFIED, Inference | N/A | Same |
| D3 | 🟡 OPEN | No | Fact, Inference | N/A | Same |
| D4 | 🟡 OPEN | No | Fact VERIFIED, Owner ruling (scope-limited), Agent-accepted default, Inference | N/A | Same |

**Problems found in the body's own wording while rendering (these are why the "Already settled" block exists).**
1. The Pick-up note's "Already made (do not reopen)" list mixes four kinds of statement: an owner ruling (PR 707, R38), an owner direction (typed go), design rules with no owner quote found (the watcher never relaunches an `unknown` launch, the closed store schema), an agent's own rejection (the front-matter idea for `next-steps.md` was rejected by the judge's merge of three drafting agents, not by the owner) and a plain code fact (the ship gate is open). Under spec section 3 only the first two may be called decided. This is the Q9 and Q17 mistake in miniature (agent defaults presented as settled).
2. "A coordinator starts a worker only at level `none`" is contract text. The owner's only dated answer I could find (2026-11-18, "Yes take on those duties", memory file `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/issue-pipeline-duties-accepted.md`) covers the duties as a whole. That same memory file also carries a note that a later pull request deleted the duties; FINAL-body section 6 item 7 says the note is stale and the section exists on master. I did not resolve this; the card marks S4 downgraded.
3. The ship gate "is open" is a code fact (VERIFIED by the judge). Who authorized opening it (pull requests 851 and 856) is not shown. The 2026-11-19 owner answer I found in memory was "ship gate closed by one constant", which is the design, not the opening. So S7 is a fact with an UNVERIFIED authority.
4. Part C item C2 ("whether to approve part B") joins what the human table splits into D2 and D3. The mirror in section 4 aligns it.
5. Authority for "the watcher never relaunches an `unknown` launch" and "closed store schema" rests on the body's naming of design rules FR-21 and R23 as parts of PR 707's design. I did not open `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/` or the requirements file, so both are shown LOCKED but provisional.

## 4. Agent-side mirror (least edit)

**Principle.** Write each decision once. The cards in the `[HUMAN]` block become the only copy of D1 to D4's facts, options, pick and answer lines; the agent side points to them and keeps only agent duties. That makes disagreement impossible for those items. **Which side wins on conflict:** for the decisions (class, label, options, pick, answer lines, and the owner's recorded answer) the card wins; for every repo fact (F1 to F11, VERIFIED, INFERRED and UNVERIFIED tags, line numbers) the `[AGENT]` record wins, because it carries the recheck commands. This replaces the body's single sentence "If it disagrees with the [AGENT] record below, the [AGENT] record wins" (FINAL-body line 5) with a split rule (outside-section change 1).

Exact replacements in FINAL-body, in order of appearance:

**R1. Pick-up note, "Decisions: made, open, forbidden", the paragraph beginning `**Already made (do not reopen):**` (line 344).** Replace the whole paragraph with:

> **Already made:** see "Already settled" (S1 to S7) in the `[HUMAN]` block. Only S3 (typed go in chat) and S6 (PR 707's design, rule R38) carry an owner label. S1 (the watcher never relaunches an `unknown` launch) and S2 (closed store schema) follow from S6 and are provisional until the design's own words are re-read. S4 (a worker starts only at level `none`) and S5 (the front-matter idea for `next-steps.md` is rejected) are agent defaults the owner can lift: cite them as "agent default", never as "decided by the owner". S7 (the ship gate is open) is a code fact. Treat all seven as constraints; reopen none without the owner.

**R2. Same section, the paragraph beginning `**Open (the owner decides; ask ONE at a time ...` and its four numbered items D1 to D4 (lines 346 to 350).** Replace with:

> **Open (the owner decides).** D1 to D4 are the cards in the `[HUMAN]` block under "Decisions". The facts, options, recommendation and answer lines live only there; do not restate them here. Ask ONE at a time, in chat, in plain English: paste the card's "Decide" lines, then its "Reply" block (question, one line per answer, what waiting does). Order: D2 first; D4 and D3 only if D2 is not `D2-drop`; D1 any time. When the owner answers, record the exact words, the date, the card revision and the scope in your reply. Mark a card DECIDED only if the answer carries an owner label (Owner answer or Owner ruling) for that card's scope; the recommendation stays the agent's. Updating the card on GitHub needs the owner's typed go.

**R3. "Done when", Part C (line 319).** Replace the line with:

> C1 is D1. C2 is D2 and D3. C3, C4 and C5 are not asked in this issue and have no card (the owner may ask for one): C3 whether to clear the four stale `claimed` entries (the owner, or #821 when built; never an agent editing `dispatch.json`); C4 whether to remove the stale L2 hook files; C5 whether the stale `first-run.txt` gate line needs its own issue. An agent may only recommend on any of them.

**R4. "Relevant files", F "Past, present and future decisions that bind this work", first bullet (line 256).** Insert as its first sentence: `Labels for each item below are in the "Already settled" block of the [HUMAN] section; if a label there differs from the wording here, the block wins.` Keep the rest. Also change `Standing authorization (2026-11-18): the coordinator takes the issue-pipeline duties unasked.` to `Standing authorization (2026-11-18, owner answer, scope: the duties as a whole; see S4 for an unresolved conflicting note in memory).`

**R5. Pick-up note "Read this first" (line 329).** Replace `on the four open decisions below` with `on the four open decisions D1 to D4 in the [HUMAN] block`.

Effect on size: the agent side shrinks by about 20 lines (the four D1 to D4 paragraphs); the human block grows by the four cards. The two sides then share only IDs (D1 to D4, S1 to S7, C1 to C5), never prose.

## 5. Outside-section changes and open questions for the Decide-skill session

### Outside-section changes
1. FINAL-body line 5 (the HTML comment opening the `[HUMAN]` block): replace `If it disagrees with the [AGENT] record below, the [AGENT] record wins.` with `If it disagrees with the [AGENT] record below, the [AGENT] record wins for repo facts; for decisions, the card in this block wins.` Needed because after R1 to R3 the decisions are authored once, in the card.
2. R5 in section 4 (one phrase in "Read this first"). Needed so the pointer to the decisions stays true.
3. Nothing else. The TL;DR alert, the check list and the CAUTION alert stay as they are; they are not decisions.

### Observation to verify (outside FINAL-body)
The project `CLAUDE.md` loaded in this session says both things about D4: its Git workflow section says branch from `integration` and merge to `integration`, while its fallback `gh pr create` example uses `--base master` and its pre-PR checks say rebase onto `origin/master`. FINAL-body says only that CLAUDE.md "says `integration`". I did not edit the D4 card for this (the brief limits facts to FINAL-body). If it holds, it strengthens D4's "conflict" row, and the agent's default pick (follow CLAUDE.md) is weaker than the card says. A person should check before D4 is asked.

### Open questions for the Decide-skill session (spec section cited)
1. **N/A versus "all fields required" (section 2).** The spec says every card field is required and blank text is not allowed, and a bare percentage fails; it has no rule for a field the sources cannot fill. I used `N/A: <reason>`. Does `decide_check.py pack` accept that, and for which fields (confidence, counts, digest)?
2. **Confidence scale (section 2 against the exemplar).** The spec wants high, moderate or low with a basis; the exemplar uses percentages with no basis. I followed the spec and wrote `N/A` because no source gives a level. Who assigns the level when the author has no evidence for one?
3. **"Short card" for settled items (section 5, "DECIDED, LOCKED and MOVED items still get a complete short card").** Which fields does "short" drop? I used one table row (class, label, whether the owner's words were found, what could be checked) and no options, pick or flips.
4. **Provisional LOCKED (section 5).** LOCKED needs a quoted consequence chain. When the chain is stated by a source but not re-read, I showed LOCKED "provisional". The spec has only LOCKED or downgrade to OPEN. Add a state, or require downgrade?
5. **Rendering inside an issue body (section 2).** The spec defines `pack.md` and a chat view only. The layout here is a third rendering (index, collapsed cards, an "Already settled" block, a state count in the heading). Who renders it, from which JSON, and does the count heading count as a field? Also, section 9 forbids automatic edits, so the counts go stale between an owner's answer and a recording edit: should the heading carry an "as of" date (I added one)?
6. **"Ask the owner" option when the card is already addressed to the owner (section 6).** Section 6 requires it on every OPEN card. I show the row as `N/A: this card is the ask`. Is that accepted, or must the option name a different person or channel?
7. **Do nothing when the card is conditional (section 6).** For D3 "do nothing" equals D2's answer `drop`. I showed `N/A: decided in D2`. Does a dependent card need its own do-nothing option, or can it point to its prerequisite?
8. **Author's personal checks (exemplar versus section 7).** The exemplar credits what the author checked personally; the spec counts only the independent verifier's checks. I kept the exemplar line as OPTIONAL and said it never replaces the counts. Confirm.
9. **Revision history and re-evaluation (exemplar Decision 1, section 12).** The spec says one card with a revision history but the card schema has no field for it. I made it OPTIONAL (8a). Add a `revisions[]` key?
10. **Copy-paste reply (exemplar "sentence for the owner").** Not in the schema; `answer_lines[]` carry the codes. I added a copy-paste reply line as OPTIONAL. Keep, or fold into `answer_question`?
11. **Delivery state with gates not run (section 2).** READY, PARTIAL and EMPTY assume gates ran. These cards were hand-written, so the gates are `not run`. Is there a fourth state (UNCHECKED), so a hand-made pack can never be mistaken for READY?
12. **Reply codes and multi-card answers (section 2, "40 decisions").** I made codes the card id plus the option id (`D2-A`). Does the runner's "record an answer only for a card the reply names explicitly" rule match that, and how does it treat a code that is valid for another card?
13. **Owner routes for memory-held answers (section 3).** I found owner words only in an agent's memory file (for example `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/zero-setup-watcher-decisions.md`), not as typed chat or a listed comment id. Spec section 3 routes (a) to (c) do not include "agent memory". I labelled S3 and S6 as owner labels on the strength of the memory note; under the spec they might stay Unverified.
14. **Level of a cited fact ID (section 2, "text shall carry every decision-changing fact").** The cards cite fact IDs (F1, F5, F7) that live in the `[AGENT]` block. I restated each fact in the card text and kept the ID as an audit trail. Confirm that is the intended use of links.

## 6. Self-check

Every Decide field (spec section 2 card keys, plus section 1, 3, 5, 8, 9 requirements and the exemplar's extras) against where this layout puts it. "Sec" is the card section number from the template table in part 2.

| Field | Where | REQ / OPT | If absent |
|---|---|---|---|
| `id` | Index `#` column; summary line; card record (sec 10) | REQUIRED | Never absent |
| `title` | Summary line plain question | REQUIRED | Never absent |
| `question` | Sec 9 "Question:" line and index "Decision in plain words" | REQUIRED | Never absent |
| `source_location` | Sec 10 "Source" | REQUIRED | `N/A: <reason>` |
| `revision` | Sec 10 | REQUIRED | `r1` on first write |
| `digest` | Sec 10 | REQUIRED | `N/A: no Decide run yet` |
| `aliases` | Sec 10 | REQUIRED | `N/A: none` |
| `choice` | Sec 1 "Choice" | REQUIRED | `N/A: <reason>` |
| `why_now` | Sec 1 "Why now" | REQUIRED | `N/A: <reason>` |
| `affected` | Sec 1 "Affected" | REQUIRED | `N/A: <reason>` |
| `cost_of_waiting` | Sec 1 "Cost of waiting"; sec 9 "If you wait" | REQUIRED | `N/A: <reason>` |
| `class` | Index "Class"; summary line | REQUIRED | Never absent (OPEN is the default) |
| `authority_labels` | Sec 5 "Label" column; "Already settled" table "Label" | REQUIRED | `Unverified` when nothing is checked |
| `premise_ids` | Sec 5 one row per premise | REQUIRED | `N/A: no premises` only if true |
| `conflicts` | Sec 5 "Conflicts:" line | REQUIRED | `Conflicts: none known` |
| `glossary` | Sec 2 "Words used" | REQUIRED | `N/A: no codes used` only if true |
| `dependencies` | Index "Ask after"; sec 10 "Depends on"; sec 7 | REQUIRED | `none` |
| `constraints` | Sec 5 rows with a Fact or Owner label; "Already settled" block | REQUIRED | `none: <reason>` |
| `defaults` | Sec 5 rows labelled Agent-accepted default; sec 9 "Default if unanswered" | REQUIRED | `none: <reason>` |
| `options[].id` | Sec 3 "ID" | REQUIRED | Never absent |
| `options[].name`, `description` | Sec 3 "Option and what it does" (bold name, then action) | REQUIRED | Never absent |
| `options[].benefit` | Sec 3 "For" | REQUIRED | `N/A: <reason>` |
| `options[].cost` | Sec 3 "Against" | REQUIRED | `N/A: <reason>` |
| `options[].reversibility` | Sec 3 "Undo?" | REQUIRED | `N/A` or `INFERRED: ...` |
| `options[].feasibility` | Sec 3 "Feasible?" | REQUIRED | `N/A: <reason>` |
| `options[].evidence_refs` | Sec 3 "Evidence" | REQUIRED | `N/A: <reason>` |
| `options[].defender` | The "Argued by" line under the options table | REQUIRED | `N/A: no isolated debate ran` |
| Do nothing option | Sec 3 row (`a`, `drop`, `integration` or an `N/A` row that names why) | REQUIRED on every OPEN card (spec section 6) | Row present with reason |
| Ask the owner option | Sec 3 last row | REQUIRED on every OPEN card | `N/A: this card is the ask` (open question 6) |
| `pick.option_id` | Sec 4 | REQUIRED | Never absent on an OPEN card |
| `pick.beats_each_rival` | Sec 4 "Why it beats the rivals" | REQUIRED | `N/A: <reason>` |
| `pick.confidence_level`, `confidence_basis` | Sec 4 and index "Agent's pick" bracket | REQUIRED | `N/A: no source gives one` |
| `pick.uncertainty` | Sec 4 "Uncertainty" | REQUIRED | `N/A: <reason>` |
| `claims_total`, `claims_checked` | Sec 6 | REQUIRED | `N/A: no Decide run yet` |
| `unknowns` | Sec 6 "Unknown" | REQUIRED | Listed by hand; `none` only if true |
| `searched_sources` | Sec 6 "Searched" | REQUIRED | Listed by hand |
| Checked personally by the author | Sec 6a | OPTIONAL | Omit |
| `effects[]` | Sec 7 | REQUIRED | `none: <reason>` |
| `flips[]` (condition, alternate winner, reason, observable trigger, who resolves) | Sec 8 table columns | REQUIRED, at least one row | Full list of tested conditions if none changes the winner |
| Re-evaluation after an owner what-if | Sec 8a | OPTIONAL | Omit |
| `answer_question` | Sec 9 "Question:" | REQUIRED | Never absent |
| `answer_lines[]` | Sec 9 bullets with codes | REQUIRED | Never absent |
| `wait_consequence` | Sec 9 "If you wait" | REQUIRED | Write what happens |
| `default_if_unanswered` | Sec 9 "Default if unanswered" | REQUIRED | Write what happens |
| `authorizes` | Sec 9, last clause of each answer line | REQUIRED | `Authorizes nothing` |
| Copy-paste reply ("sentence for the owner") | Sec 9a, last line | OPTIONAL | Omit |
| Class definitions and the seven labels | Collapsed "Labels and classes" block, once per section | REQUIRED once | n/a |
| Gate state (script check, blind read) | Sec 10 "Gates" | REQUIRED | `not run` |
| Delivery state (READY, PARTIAL, EMPTY) | Not shown; no pack has been built (open question 11) | REQUIRED once the pipeline exists | `N/A: no Decide run yet` |
| One decision at a time with answer lines | Index "Suggested order"; sec 9; chat view | REQUIRED | n/a |
| Durable file versus chat view | Section 2 "Chat view" and the card list | REQUIRED | n/a |
| Open versus settled at a glance | Heading counts; index class column; "Already settled" block | REQUIRED | n/a |

**Weaknesses of this layout.**
1. It is long. Four cards of about 500 to 700 words each go into an issue body that is already long. The index row is the mitigation; the cards stay collapsed.
2. The index cannot link into a collapsed card: GitHub anchors do not open a `<details>` block. The reader scrolls to the card with the same number. I did not test this on GitHub; the body's existing use of `<details>` is my only evidence the markup renders.
3. State lives in two places: chat is live, the body is last-recorded. Between an owner's answer and the recording edit (which needs a typed go) the heading count is stale. The "State recorded" date is the only guard.
4. Many cells read `N/A` (confidence, counts, digest, defender, gates) because Decide has not run and FINAL-body gives no such figures. That is honest but makes the cards look unfinished, and a hand-written card that skipped the gates can look as polished as one that passed them.
5. Nothing here is machine-checked: there is no renderer or checker, the layout is hand-written, and I found two source problems (the body's "Already made" list mixing agent defaults with owner decisions; the owner words held only in agent memory) that the layout exposes but cannot repair. Owner words for S3 and S6 were read in agent memory, not in the original chat or in the requirements file.

