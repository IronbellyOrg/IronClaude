## 🗳️ Decision cards D1 to D1

The index, the settled table and the label legend are in the issue body (`[HUMAN]` block). Answer by the card's code (for example `D1-a`). If the card here and the body disagree about a decision (options, labels, class, state), this card wins; about the value of a fact (F1 to F4), the body's fact register wins.

**On every card below these are N/A:** digest (no card file; revision r1, 2026-12-25, source: the issue body); the ask-the-owner option (you are asked); option defenders (no debate was run); claim counts and searched sources (no claim inventory was run); confidence (no source gives one); an owner label (no owner answer found yet). Conflicts: none. Every "pick" is the AI agents' suggestion, not yours.

**Under every answer:** an answer only records your choice. No agent pushes, merges, posts to GitHub, removes the plugin tree or runs `make sync-plugin-repo` without your typed go.

<details>
<summary><b>D1</b> · Retire or regenerate the plugin copy · <code>OPEN</code></summary>

**🆔 Identity.** Asked as "Does anyone install this project as a Claude Code plugin?" · also: Part C item C1.

**❓ Need.**
- **Choice:** whether `plugins/superclaude/` is removed, rebuilt from the source by a working build, or left as it is.
- **Why now:** on 2026-12-25 the tree had 48 of 149 files different from the source (F1) and a build that cannot run (F2).
- **Affected:** 149 plugin files, the build script, `VERSION`, two Makefile targets, three `pyproject.toml` lines, one installer fallback, about 60 test lines, release test row P1 (issue 1532).
- **Cost of waiting:** the copy falls further behind with every source edit, and every built package keeps carrying it.

**🏷️ Conflicts.** N/A: no conflict

**📚 Context.** *Words used:* **plugin copy** = the folder `plugins/superclaude/`; **source** = `src/superclaude/`; **retire** = remove after a reference search; **regenerate** = rebuild the whole copy with one command. *Needs first:* nothing.

| Premise | Authority label | Source |
|---|---|---|
| 1. The build that would regenerate the copy cannot run | Inference (from a verified fact) | F2 |
| 2. The normal install path reads the source, not the plugin copy | Inference (from the project file) | S1 |
| 3. Nobody is known to install the plugin | Unverified (nobody could check) | N/A |

**🧭 Options.**

| Option and what it does | For | Against | Reversible · Feasible |
|---|---|---|---|
| **a.** no: retire `plugins/superclaude/`, the build script, `VERSION`, the two Makefile targets and the three `pyproject.toml` lines, with the tests and documents that name them | Removes a stale copy, 149 packaged files and a broken build (F1 to F3) | Breaks anyone who installs the plugin (premise 3 is unverified); the routing-guide copy rule (S2) must change | Yes · Yes, owner only |
| **b.** yes: repair the build and regenerate the whole tree from `src/superclaude/` so no file is kept by hand | Keeps the plugin install path and ends the drift for good | More work: the manifest files must be written again and a comparing test added | Yes · Yes, owner only |
| **c.** leave it as it is | No work and no risk today | The copy keeps drifting and shipping (F1, F3, F4) | Yes · Yes |

**⭐ Pick (agents').** **a** if nobody installs the plugin. Beats b: less to maintain. Beats c: it ends the drift. Uncertainty: whether anyone installs the plugin (Agent triage).

**🔍 Unknowns.** Whether anyone installs this project as a Claude Code plugin; whether `.claude-plugin/plugin.json` at the repository root is in use.

**🔗 Effects.** #1532 (release test row P1 changes or goes), #1037 open (two plugin commands), the root-copies and installer sub-issues of this report. Permission: the owner types the reply code in chat.

**🔀 Would flip.** Someone is found who installs the plugin → **b** (trigger: the owner or a user says so; resolves: the owner). N/A beyond that: no sensitivity step was run.

**🗨️ Response.** *Question:* Does anyone install this project as a Claude Code plugin? a: retire it; b: repair the build and regenerate it; c: leave it.
- `D1-a`: no: retire `plugins/superclaude/`, the build script, `VERSION`, the two Makefile targets and the three `pyproject.toml` lines, with the tests and documents that name them. It does not push, merge or post anything by itself.
- `D1-b`: yes: repair the build and regenerate the whole tree from `src/superclaude/` so no file is kept by hand. It does not push, merge or post anything by itself.
- `D1-c`: leave it as it is. It does not push, merge or post anything by itself.

If you wait or do not answer: nothing changes and the card stays open.

</details>

<!-- issue-template: decision-cards -->
