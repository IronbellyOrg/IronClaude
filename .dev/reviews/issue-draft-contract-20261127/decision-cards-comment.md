## 🗳️ Decision cards D1 to D4

The index, the settled table and the label legend are in the issue body (`[HUMAN]` block). Answer one card per message by its code (for example `D2-a`). If a card here and the body disagree about a decision (options, labels, class, state), this card wins; about the value of a fact (F1 to F11), the body's fact register wins.

**On every card below these are N/A:** digest (no card file; revision r1, 2026-11-27, source: the issue body); the ask-the-owner option (you are asked); option defenders (no Decide debate was run); claim counts and searched sources (no claim inventory was run; a second reader re-ran F1 to F11); confidence (no source gives one); an owner label (no owner answer found yet). Conflicts: none, except on D4. Every "pick" is the AI agents' suggestion, not yours.

**Under every answer:** an answer only records your choice, plus the local edits a card names. No agent pushes, merges, posts to GitHub, runs `reset` or touches the 534 terminal without your typed go.

<details>
<summary><b>D1</b> · What happens to issue 534? · <code>OPEN</code></summary>

**🆔 Identity.** Asked as "What happens to issue 534?" · also: Part C item C1.

**❓ Need.**
- **Choice:** whether anyone acts on 534's launched session, and how.
- **Why now:** the session started 2026-11-27 03:26 UTC and stopped early (only `scout.md` exists); the watcher saved it as `unknown` and will not relaunch it; `status` lists it only from about 2026-11-28 03:26 UTC, without level, stage or claim line (F6).
- **Affected:** issue 534; its Orca terminal (connected, shows unrelated work, yours); the watcher's entry for 534.
- **Cost of waiting:** nothing changes; the entry clears itself only if the session posts its claim marker (F4, F5).

**📚 Context.** *Words used:* **`unknown`** = the watcher could not confirm the session started. **Claim marker** = the comment a finished claim posts. **Full Submit** = the level where the agent may push a branch and open a pull request. **`reset`** = `issue-watch reset`, lets the watcher launch again. *Needs first:* nothing. *Premises:* S3 (inference), S2.

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Leave it: do nothing | Cannot start a second agent; clears itself if the claim posts its marker (F4, F5) | 534 makes no progress; nothing says whether the session is dead (F1) | Yes · Yes |
| **b.** A person stops or redirects the session by hand, and closes or re-scopes 534 | Prepares a clean re-run | Touches a terminal that is yours (F9) | N/A · Yes |
| **c.** You run `issue-watch reset 534 --forfeit-guarantee`; the watcher may launch 534 again | Gets 534 running | May start a **second** Full Submit agent while the first lives; needs Status moved to an allowed value and `Approved` set again; the issue 703 hook warning may recur ("Relevant files", section G, item 5) | N/A · Yes, owner only |

**⭐ Pick (agents').** **a** now; **b** if you want 534 re-run later; **c** only once the old session is confirmed dead. Beats c: cannot start a second agent. Beats b: leaves your terminal alone.

**🔍 Unknowns.** Why the claim stopped; who set Status `Backlog` and cleared `Approved` at about 13:36 UTC; what the terminal shows now.

**🔗 Effects.** Issues 819 and 821 (open): nothing changes (819 needs an operation id, a number Orca gives a launch, which 534 lacks; the store is never edited by hand). Permission: N/A.

**🔀 Would flip.**
- You want 534 re-run later → **b** (trigger: you say so; resolves: you).
- The old session is confirmed dead → **c** becomes allowed, not the pick (trigger: the terminal shows it ended; resolves: you).

**🗨️ Response.** *Question:* for issue 534, do you choose a (leave it), b (you handle the session by hand and close or re-scope 534), or c (you run `reset` yourself)?
- `D1-a`: nothing changes; 534 stays `unknown`.
- `D1-b`: you, a person, stop or redirect the session and close or re-scope 534; no agent touches the terminal.
- `D1-c`: you run `reset` in your own terminal; the watcher may then launch a second agent; no agent does anything.

If you wait or do not answer: same as a, the card stays open.

</details>

<details>
<summary><b>D2</b> · Rulebook fix only, or also a <code>status</code> change? · <code>OPEN</code></summary>

**🆔 Identity.** Asked as "Rulebook fix (A) only, or also a `status` change (B)?" · also: Part C item C2.

**❓ Need.**
- **Choice:** (A) one edit to the supervising session's rulebook, (A+B) that edit plus a change to what `issue-watch status` shows, or neither.
- **Why now:** "Done when" Step 0 says the owner records which applies before any agent edits a file.
- **Affected:** A: `src/superclaude/core/WORKER-CONTRACT.md` and its test file. B: the watcher's `status` code and its tests. Every project sharing the contract text.
- **Cost of waiting:** no agent may edit a file; the next launch that stops early could again get guessed values (RC1, RC2).

**📚 Context.** *Words used:* **A** = the rulebook edit (the worker contract's adoption bullet). **B** = the optional `status` change, a follow-up. **`status`** = `superclaude issue-watch status`. *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| Part A touches only two allowed files and about 60 changed lines (a larger diff needs your word) | Agent triage (a proposed limit) | Guardrails (a), (b) |
| A `status` change alters pinned test behaviour and must update those tests on purpose | Inference (test names from draft B; line numbers not re-read) | "Relevant files", section B |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** A now (one bullet and its tests); B later as its own pull request | Small; one file plus tests; revert one commit and nothing else needs undoing (RC1, RC2, Rollback) | Leans on a best-effort side file; names a watcher file layout; same file as issues 772 and 774 (merge conflict); leaves the blind spot (RC3) | Yes · Yes |
| **b.** A and B together | Fixes the blind spot (RC3) at once | B changes Python and pinned tests; bigger than the 60-line guardrail; overlaps issues 816 and 819 | N/A · Yes |
| **c.** Neither: do nothing | No change risk | The contract still names no source of level and stage, so the 534 mistake can repeat (Inference) | Yes · Yes |

**⭐ Pick (agents').** **a.** Beats b: B changes Python and pinned tests, so it is better reviewed alone. Beats c: c leaves the 534 mistake possible. Uncertainty: whether a `status` change is safe near `launch.retry_argv` is unverified.

**🔍 Unknowns.** What `launch.retry_argv` does; the test line numbers (not re-read); which other tests mention `status_report`. Master changed the contract file by about 72 lines, so the pinning tests are re-read on the chosen base (D4).

**🔗 Effects.** Issues 772 and 774 (open; same contract file): possible merge conflict; whoever lands second rebases. Issues 816 (alert after three bad cycles) and 819 (retry of unknown launches): B overlaps them. Permission: N/A.

**🔀 Would flip.** You decide the blind spot (RC3) must be fixed now → **b** (only B fixes RC3; trigger: you say so; resolves: you).

**🗨️ Response.** *Question:* do you want the rulebook fix only (A), the fix plus the `status` change (A+B), or neither?
- `D2-a` (A only): an agent may prepare the rulebook edit and tests locally; B is not started.
- `D2-b` (A+B): same as a, and B is prepared as a linked follow-up; D3 then decides where it lives.
- `D2-c` (neither): no file changes; the fix is dropped.

If you wait or do not answer: no file changes, the card stays open (Step 0).

</details>

<details>
<summary><b>D3</b> · Where does the <code>status</code> change live? · <code>OPEN</code> (only if D2 is <code>D2-b</code>)</summary>

**🆔 Identity.** Asked as "Where does B live?"

**❓ Need.**
- **Choice:** if B is wanted, which pull request carries it.
- **Why now:** only after D2 says A+B; otherwise this card is moot.
- **Affected:** issues 816 and 819; the files in "Relevant files", section B.
- **Cost of waiting:** none; B is a follow-up.

**📚 Context.** *Words used:* **B** = the `status` change (see D2). **Operation id** = the number Orca gives a launch; 534 has none. *Needs first:* **D2**.

| Premise | Authority label | Source |
|---|---|---|
| B must not duplicate issue 816 or 819; the pull request says which it belongs to, or you say keep them separate | Agent triage | "Done when", Part B item 4 |
| Issue 819 is a poor home for a case like 534 because it needs an operation id 534 lacks | Inference | Pick-up note |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** B in its own pull request, linked to issues 816 (alert after three bad cycles) and 819 (retry an unknown launch through its operation id) | Keeps a Python and pinned-test change apart from the rulebook edit | Overlaps two open issues, so the pull request must say which it belongs to | N/A · Yes |
| **b.** Fold B into issue 816 (the alert work) | Same area (what `status` reports) | 534's state ends each cycle with exit 0, so the alert would not flag it (RC3) | N/A · Yes |
| **c.** Fold B into issue 819 (the retry work) | Same topic (unknown launches) | Needs an operation id 534 lacks, so as written it does not cover 534; whether Orca's retry could start a second session is unverified | N/A · Yes |
| **d.** Do nothing: no B | Matches D2 answer a or c | The blind spot (RC3) stays | Yes · Yes |

**⭐ Pick (agents').** **a**, linked to both issues. Beats c: it cannot cover 534 as written. Beats b: the alert would not flag 534 either. Uncertainty: that 819 is a poor home is an inference.

**🔍 Unknowns.** Whether Orca's retry can start a second session (owner question Q2 in issue 819 is unanswered).

**🔗 Effects.** Issues 816 and 819 (open): overlap on `status` and exit codes; 819's rule that the watcher never relaunches must stay true. Permission: N/A.

**🔀 Would flip.** N/A: no sensitivity step was run. The one reason a flip would have to remove: issue 819 needs an operation id that 534 lacks.

**🗨️ Response.** *Question:* if B is wanted, do you choose its own pull request, a home inside issue 816, or a home inside issue 819?
- `D3-a` (own pull request): B becomes its own pull request, linked to 816 and 819.
- `D3-b` (issue 816): B is folded into the alert work.
- `D3-c` (issue 819): B is folded into the retry work.
- `D3-d` (no B): nothing is built; matches D2 answer a or c.

If you wait or do not answer: B has no home and is not started, the card stays open.

</details>

<details>
<summary><b>D4</b> · Which base branch for the pull request? · <code>OPEN</code></summary>

**🆔 Identity.** Asked as "Base branch for the pull request?"

**❓ Need.**
- **Choice:** which branch the fix branch starts from and the pull request targets.
- **Why now:** Part A item 7 opens the pull request only from "the base branch decided" here.
- **Affected:** the pull request base; the contract bullet's line (302 on master, 296 in the stale checkout, integration unchecked, F11); merge risk with issues 772 and 774.
- **Cost of waiting:** none until work starts; until you answer, agents follow the repo's `CLAUDE.md`.

**🏷️ Conflicts.** The repo `CLAUDE.md` (`integration`) against your 2026-11-17 rule (`origin/master`), unresolved; your rule is narrower (premise 2), so not a proven conflict (Inference).

**📚 Context.** *Words used:* **`integration`** = the branch where feature work is tested before release. **`master`** = the production branch; 8 commits ahead of integration, none behind (F10, changes within hours). *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| 1. The repo `CLAUDE.md` says branch from `integration` and open pull requests against it | Unverified as an owner label (no author or date found). Seen at lines 73 and 294 on 2026-11-27; an earlier copy loaded at the start of some sessions said `master` | `/home/coder/workspaces/worktrees/IronClaude/Coordinator/CLAUDE.md` |
| 2. Before pushing stage 3 work of issue 552 (and later work of that kind), rebase onto the current `origin/master` | Owner direction (2026-11-17, scope: that work only); applying it to this fix is an Inference | `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/rebase-on-master-before-pr.md` |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** Branch from and target `integration` | What the repo `CLAUDE.md` says; the notes on issue 703 agree | Your 2026-11-17 rule points at `master` | N/A · Yes |
| **b.** Branch from and target `master` | Superset of integration by 8 commits, so it has the needed code (F10); matches your 2026-11-17 rule | Contradicts the repo `CLAUDE.md` text | N/A · Yes |
| **c.** Do nothing: no answer, default a applies | Agents are never blocked | You did not choose | Yes · Yes |

**⭐ Pick (agents').** **a** (`integration`), until you answer. Beats b: it follows the file agents are told to follow. Uncertainty: only the superset fact was verified, so either base has the needed code.

**🔍 Unknowns.** Whether the bullet is at line 296 on integration (draft B). Re-run: F10 by the judge; `CLAUDE.md` lines 73 and 294 by this layout's author.

**🔗 Effects.** Part A item 7 (the pull request): opens against the chosen base, only after your typed go, through `/sc:pr-submit --monitor 3`. Permission: your typed go.

**🔀 Would flip.** You answer `master` → **b** (your answer is the owner label this card lacks; trigger: you say so; resolves: you).

**🗨️ Response.** *Question:* should the pull request start from `integration` or from `master`?
- `D4-a` (`integration`): the branch starts from `integration` and the pull request targets it.
- `D4-b` (`master`): the branch starts from `master` and the pull request targets it.
- `D4-c` (no answer): same as a, the default.

If you wait: the default is `integration`.

</details>
