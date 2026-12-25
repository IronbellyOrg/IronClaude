**Priority:** High

## In plain words

Background: `plugins/superclaude/` (149 files) is a hand-kept second copy of `src/superclaude/`: 100 files identical, 48 different, 1 without a source. Its build cannot run, its hook settings point outside the plugin, four of its commands start skills it does not ship, and every built package carries it although no code reads it. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: no: retire `plugins/superclaude/`, the build script, `VERSION`, the two Makefile targets and the three `pyproject.toml` lines, with the tests and documents that name them.
- `D1-b`: yes: repair the build and regenerate the whole tree from `src/superclaude/` so no file is kept by hand.
- `D1-c`: leave it as it is.

Risks: if nothing is done, this stays true: the documented Makefile target `build-plugin` fails because its manifest folder is missing, and the plugin copy that ships in every package is stale and partly broken. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

---

## 👤 [HUMAN]

> [!IMPORTANT]
> ⚡ **TL;DR.** `plugins/superclaude/` is a **second copy** of the source that is **kept by hand**: 48 of its 149 files differ from `src/superclaude/`, its **build cannot run**, and every built package carries it. Anyone who installs the plugin gets stale and partly broken files. **The owner is asked to answer one question: retire the plugin copy, or repair its build and regenerate it.** Nothing is built or changed yet; the normal install path (`superclaude install`, which reads `src/superclaude/`) is not changing.

| | |
|---|---|
| 🎫 **Case** | [Issue 1703](https://github.com/IronbellyOrg/IronClaude/issues/1703), "the cleanup audit"; this is work area 24 of its consolidated report |
| 🚀 **Its session** | N/A: no session |
| 🔴 **Risk** | Stale agents, commands and hook scripts reach whoever installs the plugin, and nothing shows it: no test compares the copy with its source, and the build that would regenerate it fails. A careless removal breaks the installer fallback and about 60 test lines |
| 🛠️ **Fix** | N/A: no fix proposed until the owner answers D1 |

```mermaid
flowchart LR
    A["📄 src/superclaude: the source"] --> B["🤖 copied by hand, no working build"]
    B --> C["⚠️ plugins/superclaude: 48 of 149 files differ"]
    C --> D["❌ make build-plugin fails: manifest folder missing"]
    C --> E["⚠️ every built package carries the copy"]
    A -. "true values" .-> F["✅ superclaude install reads src only"]
```

| | ❌ Assumed | ✅ True |
|---|---|---|
| **The plugin copy** | It mirrors the source | 100 files identical, 48 different, 1 without a source (measured 2026-12-25) |
| **The build** | `make build-plugin` regenerates it | The script needs `plugins/superclaude/manifest`, which does not exist; the Makefile itself calls the target broken |
| **The hook settings** | They point inside the plugin | 14 command lines point at `~/.claude/hooks` |
| **The package** | It ships only what is used | `pyproject.toml:82` puts `plugins/` into every built package; no code reads it |

### 🗳️ Decisions: 🟡 1 open, ✅ 0 answered (answer in chat; no file needed)

**None is decided.** Every card stays `OPEN` until you answer in chat, and every "pick" is the AI agents' suggestion, not yours. 📎 The 1 card is in the **first comment on this issue**, headed "🗳️ Decision cards D1 to D1"; agents must read it before answering. Answer by its code (for example `D1-a`). Silence changes nothing. Suggested order: N/A: one card. When the card is answered, update the heading counts, this index and the settled table.

| ID | The question, in plain English | Status | Needs first | Reply with |
|---|---|---|---|---|
| **D1** | Does anyone install this project as a Claude Code plugin? | 🟡 OPEN, awaiting you | nothing | `D1-a` `D1-b` `D1-c` |

🅿️ **Parked, not asked here** (owner-only; an agent may only recommend): N/A: nothing parked

<details>
<summary>🏷️ Labels and classes: what they mean</summary>

Each premise carries one authority label. **Only these may be reported as "decided":** *Owner answer* (you answered that exact question), *Owner ruling* (you settled a disputed rule), *Owner direction* (you stated a goal; for that goal only). **Never:** *Agent-accepted default* (a reversible default agents picked), *Agent triage* (an agent narrowed, deferred or moved work), *Inference* (reasoned from facts), *Unverified* (nobody checked; never build on it). Class: **Open** needs your answer; **Decided** you answered; **Locked in** follows from a decision of yours; **Moved** another issue owns it. `N/A: reason` means the source holds nothing for that field; it is never a guess.

</details>

<details>
<summary>✅ Already settled: 0 decided by you, 0 locked (provisional), 2 not yet your decision, 2 fact. Open to see who decided what.</summary>

| ID | What is settled | Class | Label | Your words found? | What was checked |
|---|---|---|---|---|---|
| S1 | The source of truth for agents, commands, skills and hooks is `src/superclaude/` | N/A: a fact | N/A | Not found | Read the project file `CLAUDE.md`, section "Component Sync" |
| S2 | The routing guide must be copied byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, and tests check it | N/A: a fact | N/A | Not found | Read the project file `CLAUDE.md`, section "Key Documentation Files"; the tests were not run |
| S3 | Single plugin files are not edited by hand to match their source | 🟡 OPEN (default you can lift) | Agent-accepted default | Not found | Nothing beyond the audits |
| S4 | The three root folders `agents/`, `commands/`, `skills/` are decided in their own sub-issue | 🟡 OPEN | Agent triage | Not found | The split into work areas in the consolidated report |

</details>


### ✅ Check an agent's answer

- [ ] Does the answer name D1 and one of `D1-a`, `D1-b`, `D1-c`, and keep the options as written on the card?
- [ ] Does it show a reference search for `plugins/superclaude` before any removal?
- [ ] Does it keep or deliberately replace the routing-guide copy that the project file requires (S2)?
- [ ] Does it change release test row P1 (issue 1532) and `docs/testing/release/plugin-drift.md` together with the tree?
- [ ] Edits nothing under `~/.claude/`, stages nothing under `.claude/`, opens a pull request only through `/sc:pr-submit --monitor 3`

> [!CAUTION]
> 🚫 No GitHub write, push or merge without **your typed go in chat**. Do not run `make sync-plugin-repo` (it copies into another repository). Do not edit plugin files one by one to match their source.

🔎 *Written 2026-12-25 by one AI agent (Claude Fable 5.2) from three audits. Facts tagged VERIFIED in the `[AGENT]` record were re-run by that agent, not by a second reader. Not verified: Whether anyone installs the plugin (nobody could check); the exact count of files to bring in line (audit 3 says 32, this report measured 34 in the same four folders).*

<details>
<summary>📖 Glossary</summary>

| Term | Meaning |
|---|---|
| **Plugin copy** | The folder `plugins/superclaude/`: agents, commands, skills and hooks packaged so that Claude Code can load them as a plugin |
| **Source** | The folder `src/superclaude/`, which `superclaude install` reads |
| **Manifest** | The small files that tell Claude Code what a plugin contains; the build script expects them in `plugins/superclaude/manifest` |
| **Retire** | Remove the copy and everything that only exists for it, after searching for references |
| **Regenerate** | Rebuild the whole copy from the source with one command, so no file is kept by hand |

</details>

## 👤 [/HUMAN]

---

## 🤖 [AGENT]

**Read order.** 🔴 REQUIRED: this quick reference, "Done when", the Pick-up note (Forbidden), the settled table in the `[HUMAN]` block, and the decision card D1 in the first comment, headed "🗳️ Decision cards D1 to D1". 🟡 OPTIONAL, read only for evidence: "What was tried" and the Findings list at the end. N/A: no follow-up part.

**Tags.** **VERIFIED** (the source line was read or the read-only command beside it was run, 2026-12-25, between 02:00 and 05:00 UTC), **INFERRED** (reasoned from verified facts), **UNVERIFIED** (not checked; never build on it). No judge was used. Fact IDs F1 to F4 below are stable: cite them in your answer. Decision ID D1 is the one open decision.

### Quick reference (REQUIRED)

**Metadata.** Component: the plugin copy `plugins/superclaude/` and its build. Projects affected: N/A: one project. Base branch: integration. Effort in hours: N/A: not known: no estimate was run. Written 2026-12-25 by one AI agent (Claude Fable 5.2).

**Priority.** High: the documented Makefile target `build-plugin` fails because its manifest folder is missing, and the plugin copy that ships in every package is stale and partly broken.

| | Goals | Non-goals (do not do here) |
|---|---|---|
| 1 | G1: Either no plugin copy, or one that a command regenerates and a test compares. | N1: Do not edit single plugin files by hand to match their source. |
| 2 | G2: No built package carries files nothing reads. | N2: Do not touch the root `agents/`, `commands/` and `skills/` folders here (their own sub-issue). |

**Preflight.** Before anything else run the 4 commands in the Pick-up note under "Re-check these first". If any output differs from the fact register, say so in your first message and stop.

**Stop and ask the owner** when: you need D1; a step would write to GitHub, push, merge or run a forbidden command; a diff would leave the allowed files (guardrails G-a below); a test that pins the plugin tree must change in a way the card does not name; or a recheck contradicts the register.

**Guardrails for the change.** (a) Allowed files: `plugins/**`, `scripts/build_superclaude_plugin.py`, `VERSION`, `Makefile` (plugin targets only), `pyproject.toml` (lines 77, 82, 87 only), `src/superclaude/cli/install_commands.py` (the fallback only), `tests/unit/test_cli_install.py` (the plugin baseline only), `tests/**` lines that name `plugins/superclaude`, `docs/testing/release/plugin-drift.md`, `docs/testing/release/XC-cross-cutting.md`, `.claude-plugin/**`, plus N/A: none. (b) Keep the diff small: for D1-a the removal of the tree and of the lines that name it, with no other edit, at most 400 changed lines outside deleted files; for D1-b the build repair and one regenerated tree; a larger diff needs the owner's word. (c) No secrets, tokens or personal data in the body, the diff or any comment.

**Fact register** (re-run the command; "volatile" facts change within hours).

| ID | Fact | Recheck | Kind |
|---|---|---|---|
| F1 | 149 plugin files: 100 identical to their source, 48 different, 1 without a source. | `git ls-files plugins/superclaude \| while read f; do s="src/superclaude/${f#plugins/superclaude/}"; if [ ! -e "$s" ]; then echo no-source; elif cmp -s "$f" "$s"; then echo same; else echo differ; fi; done \| sort \| uniq -c` | stable |
| F2 | `scripts/build_superclaude_plugin.py:18` needs `plugins/superclaude/manifest`, which does not exist. | `sed -n '18p' scripts/build_superclaude_plugin.py; ls plugins/superclaude/manifest` | stable |
| F3 | `pyproject.toml:82` maps `plugins` into every built package. | `sed -n '77p;82p;87p' pyproject.toml` | stable |
| F4 | `plugins/superclaude/hooks/hooks.json` has 14 command lines that point at `~/.claude/hooks`. | `grep -c '~/.claude/hooks\\|\$HOME/.claude/hooks' plugins/superclaude/hooks/hooks.json` | stable |

## What was tried

### 1. Summary for a human

Moved to the `[HUMAN]` block at the top of this body (it was section 1 here).

### 2. Timeline (UTC)

| Time | Event | Tag and source |
|---|---|---|
| 2026-12-23 | Audit 1 finds 88 plugin files byte-identical to their source and lists them as merge candidates | VERIFIED: all 88 pairs compared again on 2026-12-25 |
| 2026-12-25 | Audit 2 (code review) and audit 3 (three-pass cleanup audit) find the broken build, the hook paths and the drift | VERIFIED for F1 to F4; the other statements were not re-read |
| 2026-12-25 | The consolidated report measures the tree again: 100 identical, 48 different, 1 without a source | VERIFIED: the command of F1 |

### 3. Where the plugin copy really comes from (VERIFIED)

- **No generator runs.** `scripts/build_superclaude_plugin.py:18` needs a manifest folder that is not in the repository, so the tree in git is whatever was last copied by hand.
- **The package carries it anyway.** `pyproject.toml:77, 82, 87` map `plugins/` into the built package as `superclaude/_plugins`.
- **One code path reads it.** `src/superclaude/cli/install_commands.py:150-157` falls back to `plugins/superclaude/commands` when the package folder is missing.

### 4. Root causes

- **RC1 (VERIFIED).** The build script cannot run (missing `plugins/superclaude/manifest`; `VERSION` says 3.7 while `pyproject.toml:7` says 6.5.0), so the copy cannot be regenerated.
- **RC2 (INFERRED).** With no working build and no test that compares the tree with its source, every later edit of `src/superclaude/` let the copy fall further behind. Gotcha: release test row P1 (issue 1532) reports drift but does not stop it.

### 5. What was tried, rejected, proposed

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **REJECTED: bring the 34 drifted agent, command and hook files in line by hand.** Why: the next source edit undoes it; audit 3 proposed it, and it leaves RC1 in place.
- **PROPOSED (needs the owner's answer to D1): retire the plugin copy (`D1-a`).** large either way: retire touches 149 files, the build script, three `pyproject.toml` lines, two Makefile targets and about 60 test lines; regenerate needs a working build first.
- **STEPS (a proposal until the owner answers).**
  - Step 1: The owner answers D1.
  - Step 2: If retire: search for every reference to `plugins/superclaude`, remove the tree, `scripts/build_superclaude_plugin.py`, `VERSION`, `Makefile:80-102, 607-608`, `pyproject.toml:77, 82, 87`, the fallback at `src/superclaude/cli/install_commands.py:150-157`, the plugin baseline at `tests/unit/test_cli_install.py:347-429`, `docs/testing/release/plugin-drift.md` and release test row P1; keep `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` only if a test still needs the copy.
  - Step 3: If regenerate: restore the three manifest files, make the build read the version from `pyproject.toml`, rewrite the hook paths to the plugin folder, ship the four missing skills, and add a test that compares the tree with its source.
  - Step 4: Run the full suite and `make verify-sync`.
- **OPTIONAL: N/A: none**

**Drawbacks of the proposed fix (INFERRED).**
1. If someone does install the plugin, retiring it removes their install path without notice.
2. The routing-guide copy under the plugin tree is required by the project file and by tests, so a full removal must change that rule too.

**Rollback.** Revert the pull request; N/A beyond that: nothing is changed yet.

### 6. Corrections to earlier notes (the audit reports under `.dev/audits/`; this body replaces them for this area)

1. Audit 3 counts 32 plugin files to bring in line and 12 drifted agents; the tree measured on 2026-12-25 has 34 such files and 13 drifted agents.

## Relevant files and links

🟡 OPTIONAL evidence. Sections A and B matter for the change; C and D are collapsed.

Repo `IronbellyOrg/IronClaude`. Root of the checkout the audits read: the Orca worktree `cleanupaudit-fable` (branch `ironbelly/cleanupaudit-fable`, source files equal `origin/integration` at commit `46dd933c7`, FRESH on 2026-12-25: counted by the consolidated report). Line numbers below come from that tree. **Find a line by its text, not its number.**

### A. Files to change and the tests that pin them

| Path (repo-relative) | What for this issue |
|---|---|
| `plugins/superclaude/**` | D1-a: removed. D1-b: regenerated as a whole. Never edited file by file |
| `scripts/build_superclaude_plugin.py`, `VERSION` | D1-a: removed after a reference search. D1-b: line 18 (manifest folder) and line 25 (version source) repaired |
| `Makefile` | Only the plugin targets (lines 80-102 and 607-608 in the audited tree) |
| `pyproject.toml` | Only lines 77, 82 and 87 (the `plugins` mapping) |
| `src/superclaude/cli/install_commands.py` | Only the fallback at lines 150-157 |
| `tests/unit/test_cli_install.py` | Only the plugin baseline at lines 347-429; the other lists belong to other sub-issues |
| `docs/testing/release/plugin-drift.md`, `docs/testing/release/XC-cross-cutting.md` | The release test row for plugin drift changes or goes with the tree |

### B. Files for the optional follow-up only

- N/A: no follow-up part

<details>
<summary>C and D. Files to read and runtime state (click to open)</summary>

### C. Files to read, not change

- The area file of the consolidated report: [areas/24-plugin-copy.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/24-plugin-copy.md), every statement in full.
- The consolidated report: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

### D. Runtime state (outside the repo; read only, never write)

- N/A: none

</details>

### E. Overlapping issues, pull requests and decisions (states read 2026-12-25)

**By type (read this first).**
- 🔀 **Same file, merge risk:** the installer sub-issue of this report (`src/superclaude/cli/install_commands.py`) and the root build sub-issue (`pyproject.toml`, `Makefile`).
- ⛓️ **Constrains this work (do not pre-empt):** #1037 open (two plugin commands carry the checkout-only template path); #1532 (release test row P1, plugin drift).
- 🧩 **Overlaps the optional follow-up:** N/A: none.
- 🌳 **Parents and umbrellas:** #1703 (the cleanup audit).
- 📎 **Context only:** #1697 open (remove the `/sc:` command files).

<details>
<summary>Full table (click to open)</summary>

Issue links are `https://github.com/IronbellyOrg/IronClaude/issues/<n>`; N/A: none in another repository.

| Item | State | Relationship to this issue |
|---|---|---|
| #1703 | OPEN | The audit this issue follows up |
| #1037 | OPEN | Owns the checkout-only template path, also in two plugin command files; do not fix it here |
| #1532 | state not read | Release test row P1 reports plugin drift; it must change or go with this work |
| #1697 | OPEN | Proposes removing the command files; if it lands first, the plugin commands go the same way |

</details>

### F. Past, present and future decisions that bind this work

- **Past (owner):** N/A: not known: no owner decision about the plugin copy was found in the audits or in the project file.
- **Present (contract):** `src/superclaude/` is the source of truth; `.claude/` copies are never staged; the routing guide is copied byte for byte into the plugin tree and tests check it.
- **Future:** #1697 (removing the command files) and the root-copies sub-issue of this report.

### G. Broader implications

1. **Package size (INFERRED).** Retiring the copy removes 149 files from every built package.

## Done when

**Step 0 (a decision, no code).** The owner records in chat which applies (card D1): (a) retire, (b) repair the build and regenerate, (c) leave it. The picking agent's first deliverable is a short recommendation with the evidence from "What was tried" and the reference list for `plugins/superclaude`, not a diff. An agent that edits files before the owner answers has overstepped.

### Layered definition of done for the change (🔴 REQUIRED)

Run in this order; each layer must pass before the next.

- [ ] **L1, focused test:** `uv run pytest tests/unit/test_cli_install.py -q`
- [ ] **L2, sync:** `make sync-dev && make verify-sync` exits 0
- [ ] **L3, wider tests:** `uv run pytest -q`
- [ ] **L4, lint:** `make lint`
- [ ] **L5, hygiene:** `git diff --cached --name-only` lists only the allowed files (guardrails G-a); nothing under `.claude/` (except `.claude/settings.json`) or `~/.claude/`
- [ ] **L6, review:** the pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`

- [ ] **Success measure:** `uv build` and then listing the wheel shows no `_plugins` folder (D1-a), or shows a tree equal to its source (D1-b)
- [ ] **Documentation:** `docs/testing/release/plugin-drift.md` and the project file's sentence about the routing-guide copy say what is true after the change

The numbered checks below say what the change must contain.

### The change: what D1 decides (required if the owner says D1-a or D1-b)

All of these must hold, each one checkable:

1. Every statement in the Findings list has one outcome in the pull request description: fixed, not a defect (with the line that shows it), or moved to a named follow-up issue.
2. For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing a file is never a result by itself.
3. If retire: `git grep -n 'plugins/superclaude' -- . ':!.dev' ':!docs/testing/v*' ':!CHANGELOG.md'` returns only lines the pull request explains.
4. If regenerate: `make build-plugin` exits 0 and a test fails when a plugin file differs from its source.
5. The pull request is opened only through `/sc:pr-submit --monitor 3`, against the fork, from the base branch integration.

<details>
<summary>🟡 OPTIONAL Part B: N/A (no follow-up part)</summary>

### Part B: N/A (optional)

N/A: no follow-up part

</details>

### Part C: owner-only decisions (an agent may only recommend)

C1 is card D1 (retire or regenerate the plugin copy; the owner decides). Nothing is parked.

### Out of scope (file separately, do not fold in)

The three root folders `agents/`, `commands/`, `skills/` (the root-copies sub-issue of this report); the checkout-only template path in the spec-panel commands (#1037); removing the command files (#1697).

## Pick-up note

### Read this first (30 seconds)

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (login `ironbelly`), in plain English, on the 1 open decision (card D1 in the first comment), with evidence from "What was tried". Change no file until the owner answers in chat. The human summary is the `[HUMAN]` block at the top of this body. Do not redo the investigation; re-verify only what you rely on.

### Re-check these first (all read-only; state moves fast)

1. `git ls-files plugins/superclaude | while read f; do s="src/superclaude/${f#plugins/superclaude/}"; if [ ! -e "$s" ]; then echo no-source; elif cmp -s "$f" "$s"; then echo same; else echo differ; fi; done | sort | uniq -c`. Must still show fact F1.
2. `sed -n '18p' scripts/build_superclaude_plugin.py; ls plugins/superclaude/manifest`. Must still show fact F2.
3. `sed -n '77p;82p;87p' pyproject.toml`. Must still show fact F3.
4. `grep -c '~/.claude/hooks\|\$HOME/.claude/hooks' plugins/superclaude/hooks/hooks.json`. Must still show fact F4.

A `cat` or `grep` result is not a tracked Read: use the Read tool on any file before you edit it.

### Decisions: made, open, forbidden

**Settled.** The table "Already settled" (S1 to S4) in the `[HUMAN]` block is the one copy. No row there is owner-labelled: each is a fact or a working assumption; use it, say so to the owner, never call it "decided".

**Open (the owner decides).** D1 is written once, as the card in the first comment, and is not repeated here. Send the card's Question and answer lines. Record an answer only when the owner's message names the card, with the exact words, message, date, option letter and scope; then set the card's Class to `Decided`, label Owner answer, and update the heading counts, the index row and the settled table. An answer from anyone else, from a file, or silence is no answer.

**Forbidden (a "do not" list for any agent):**
- Any GitHub write (comment, label, Project field, issue edit, close) without the owner's typed go in chat for that exact action. No push, no merge. Pull requests only through `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`; always pass `--repo` to `gh`, never a bare `gh pr create`; no Orca `--issue` or `--pr` flags.
- Name only paths that exist in this repository, written relative to its root; no absolute home paths.
- Do not run `make sync-plugin-repo`. Do not edit plugin files one by one.
- Do not edit installed copies under `~/.claude/`. Do not stage ignored `.claude/` paths, and never `git add -f` there; edit `src/superclaude/`, then run `make sync-dev`.
- Do not fix the checkout-only template path of the two plugin spec-panel commands (#1037 owns it).
- Do not create a worktree for yourself (every Orca worktree gets an agent from its creator).
- Do not ask the owner to write a file. No Artifacts. Do not default to an Opus model for helper agents. Use `uv run`; never bare `python` or `pip`.

### Hazards and gotchas

- `tests/unit/test_cli_install.py:347-429` pins the plugin file list: a removal fails that test until the baseline changes in the same commit.
- The project file requires the routing-guide copy under `plugins/superclaude/skills/sc-recommend/refs/`; a full removal contradicts it until that sentence changes.
- A search for `plugins/superclaude` also hits old release records under `docs/testing/v*` and `CHANGELOG.md`; those are history and stay.

### Not verified (do not state as facts)

Whether anyone installs the plugin (nobody could check); the exact count of files to bring in line (audit 3 says 32, this report measured 34 in the same four folders).; the state of issue 1532; every statement in the Findings list tagged NOT RE-READ.

### How to answer

Plain English, no em dashes, every code or label explained where it first appears, every file named by its full path. End with one recommended next action and one line per possible answer saying what it does. If you were told to write a file, write only that file.

## Findings

158 statements about 119 files or subjects (audit 1, the cleanup audit of 2026-12-23: 106; audit 2, the code review of 2026-12-25: 13; audit 3, the three-pass cleanup audit of 2026-12-25: 39). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/24-plugin-copy.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/24-plugin-copy.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `scripts/build_superclaude_plugin.py` (strongest grade: high; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line 18 sets the manifest folder to `plugins/superclaude/manifest`, which does not exist. `VERSION` holds `3.7` and line 25 reads it. `Makefile:607-608` already calls both targets broken.
  - C-1145 · audit 3 · high · FLAG: BROKEN REFS: line 18 sets `MANIFEST_DIR = plugins/superclaude/manifest`, and lines 22, 84 and 89 open three files there. The folder does not exist (glob `plugins/superclaude/manifest/*`: 0 files), so the script stops at line 22. `Makefile:607-608` ... [VERIFIED]
  - C-1161 · audit 3 · broken reference · `scripts/build_superclaude_plugin.py:18` · `scripts/build_superclaude_plugin.py:18` -> `plugins/superclaude/manifest/` (Glob `plugins/superclaude/manifest/*`: 0 files). [NOT RE-READ]
  - C-1387 · audit 3 · broken reference · `scripts/build_superclaude_plugin.py:22` · `scripts/build_superclaude_plugin.py:22` -> `plugins/superclaude/manifest/metadata.json` (missing; already tracked in Pass 2) [NOT RE-READ]
  - C-1388 · audit 3 · broken reference · `scripts/build_superclaude_plugin.py:84` · `scripts/build_superclaude_plugin.py:84` -> `plugins/superclaude/manifest/plugin.template.json` (missing; same) [NOT RE-READ]
  - C-1389 · audit 3 · broken reference · `scripts/build_superclaude_plugin.py:89` · `scripts/build_superclaude_plugin.py:89` -> `plugins/superclaude/manifest/marketplace.template.json` (missing; same) [NOT RE-READ]
  - C-1023 · audit 2 · low · `scripts/build_superclaude_plugin.py:22` · The plugin build script cannot run: its manifest folder does not exist Evidence: `with (MANIFEST_DIR / "metadata.json").open() as f:` [NOT RE-READ]
- `plugins/superclaude/commands/pm.md` (strongest grade: merge candidate; audit 1 found an identical copy of this file; audit 3 raises another point about it; no conflict)
  - C-0027 · audit 1 · merge candidate · byte-identical: plugins/superclaude/commands/pm.md = src/superclaude/commands/pm.md [VERIFIED]
  - C-1391 · audit 3 · broken reference · `plugins/superclaude/commands/pm.md:52` · `plugins/superclaude/commands/pm.md:52` -> `plugins/superclaude/skills/sc-pm-protocol/` (not in the plugin) [NOT RE-READ]
- `plugins/superclaude/core/PRINCIPLES.md` (strongest grade: merge candidate; only audit 1 names this file)
  - C-0032 · audit 1 · merge candidate · byte-identical: plugins/superclaude/core/PRINCIPLES.md = src/superclaude/core/PRINCIPLES.md [VERIFIED]
  - C-0181 · audit 1 · look at · engineering principles; identical to source copy; not built; no specific reader found. [NOT RE-READ]
- `plugins/superclaude/core/RULES.md` (strongest grade: merge candidate; only audit 1 names this file)
  - C-0033 · audit 1 · merge candidate · byte-identical: plugins/superclaude/core/RULES.md = src/superclaude/core/RULES.md [VERIFIED]
  - C-0183 · audit 1 · look at · behavior rules; identical to source copy; not built; no specific reader found. [NOT RE-READ]
- `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` (strongest grade: merge candidate; audit 1 found an identical copy of this file; audit 3 raises another point about it; no conflict)
  - C-0034 · audit 1 · merge candidate · byte-identical: plugins/superclaude/hooks/scripts/auggie-flag-clear.sh = src/superclaude/hooks/scripts/auggie-flag-clear.sh [VERIFIED]
  - C-1384 · audit 3 · note · **F7**: `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` is registered (`hooks.json:119-126`) but the plugin copies of the two scripts that set its flag never do. Half a feature. Resolved by refreshing the two freshness scripts. [NOT RE-READ]
- `plugins/superclaude/mcp/configs/context7.json` (strongest grade: merge candidate; only audit 1 names this file)
  - C-0043 · audit 1 · merge candidate · byte-identical: plugins/superclaude/mcp/configs/context7.json = src/superclaude/mcp/configs/context7.json [VERIFIED]
  - C-0188 · audit 1 · look at · identical to the `src/` copy; plugin build skips `mcp/`; no test reads this copy. [NOT RE-READ]
- `plugins/superclaude/modes/MODE_Brainstorming.md` (strongest grade: merge candidate; only audit 1 names this file)
  - C-0045 · audit 1 · merge candidate · byte-identical: plugins/superclaude/modes/MODE_Brainstorming.md = src/superclaude/modes/MODE_Brainstorming.md [VERIFIED]
  - C-0189 · audit 1 · look at · brainstorming mode; identical to source copy; not built; no specific reader found. [NOT RE-READ]
- `plugins/superclaude/modes/MODE_Introspection.md` (strongest grade: merge candidate; only audit 1 names this file)
  - C-0046 · audit 1 · merge candidate · byte-identical: plugins/superclaude/modes/MODE_Introspection.md = src/superclaude/modes/MODE_Introspection.md [VERIFIED]
  - C-0192 · audit 1 · look at · identical to source twin; plugin build skips modes; test globs (`test_codegraph_guide.py:232`) still scan the folder. [NOT RE-READ]
- `plugins/superclaude/modes/MODE_Token_Efficiency.md` (strongest grade: merge candidate; only audit 1 names this file)
  - C-0047 · audit 1 · merge candidate · byte-identical: plugins/superclaude/modes/MODE_Token_Efficiency.md = src/superclaude/modes/MODE_Token_Efficiency.md [VERIFIED]
  - C-0195 · audit 1 · look at · Identical to source copy; not built; no reference to this plugin path found. [NOT RE-READ]
- `plugins/superclaude/scripts/clean_command_names.py` (strongest grade: merge candidate; audit 1 found an identical copy of this file; audit 3 raises another point about it; no conflict; the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays)
  - C-0049 · audit 1 · merge candidate · byte-identical: plugins/superclaude/scripts/clean_command_names.py = src/superclaude/scripts/clean_command_names.py [VERIFIED]
  - C-1360 · audit 3 · medium · FLAG: STRUCTURAL ISSUE: the script cannot find its root in any layout this repo produces. Retire both twins together (update `tests/unit/test_cli_install.py:165,407` and `src/superclaude/scripts/README.md:7`) or fix the root lookup. An owner statement on ... [NOT RE-READ]
  - C-1120 · audit 2 · low · `plugins/superclaude/scripts/clean_command_names.py:38` · Command name cleanup script cannot find its project root and always exits 1 Evidence: `if (current_dir / "plugin.json").exists():` [NOT RE-READ]
  - C-1121 · audit 2 · low · `plugins/superclaude/scripts/clean_command_names.py:57` · Cleanup script removes every line that starts with name:, not only the frontmatter one Evidence: `name_pattern = re.compile(r"^\s*name\s*:\s*.*$", re.MULTILINE | re.IGNORECASE)` [NOT RE-READ]
- `plugins/superclaude/hooks/hooks.json` (strongest grade: medium; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): 14 command lines point at `~/.claude/hooks`; none uses the plugin's own folder variable.
  - C-1122 · audit 2 · medium · The plugin copy is a recorded, hand-kept stale mirror that still ships in the wheel [NOT RE-READ]
  - C-1116 · audit 2 · low · `plugins/superclaude/hooks/hooks.json:8` · Plugin hook registration is far behind the source and points outside the plugin Evidence: `"command": "~/.claude/hooks/session-init.sh",` [NOT RE-READ]
  - C-1379 · audit 3 · note · **F2**: `plugins/superclaude/hooks/hooks.json`. All 12 commands point at `~/.claude/hooks/`. On a plugin-only install those files do not exist. Action: if the plugin stays, rewrite paths to `${CLAUDE_PLUGIN_ROOT}/hooks/scripts/` (and ... [NOT RE-READ]
  - C-1396 · audit 3 · note · `plugins/superclaude/hooks/hooks.json`: FLAG. 10 registrations missing; all commands point outside the plugin folder; one registration clears a flag the plugin never sets. Evidence in its profile. [NOT RE-READ]
- `plugins/superclaude/commands/brainstorm.md` (strongest grade: broken reference; the code review and the cleanup audit name different faults here; no conflict)
  - C-1390 · audit 3 · broken reference · `plugins/superclaude/commands/brainstorm.md:141` · `plugins/superclaude/commands/brainstorm.md:141` -> `plugins/superclaude/skills/sc-brainstorm-protocol/` (not in the plugin; exists in src) [NOT RE-READ]
  - C-1114 · audit 2 · low · `plugins/superclaude/commands/brainstorm.md:141` · Plugin commands activate skills that the plugin copy does not contain Evidence: `> Skill sc:brainstorm-protocol` [NOT RE-READ]
  - C-1380 · audit 3 · note · `brainstorm.md:141` · **F3**: four plugin commands start skills the plugin does not ship: `brainstorm.md:141`, `pm.md:52`, `reflect.md:140`, `task.md:159`. `reflect.md` also names the agent `confidence-calibrator`, absent from `plugins/superclaude/agents/`. Action: ship the skills ... [NOT RE-READ]
- `plugins/superclaude/commands/reflect.md` (strongest grade: broken reference; only audit 3 names this file)
  - C-1392 · audit 3 · broken reference · `plugins/superclaude/commands/reflect.md:140` · `plugins/superclaude/commands/reflect.md:140` -> `plugins/superclaude/skills/sc-reflect-protocol/` (not in the plugin) [NOT RE-READ]
- `plugins/superclaude/commands/task.md` (strongest grade: broken reference; only audit 3 names this file)
  - C-1393 · audit 3 · broken reference · `plugins/superclaude/commands/task.md:159` · `plugins/superclaude/commands/task.md:159` -> `plugins/superclaude/skills/sc-task-protocol/` (not in the plugin) [NOT RE-READ]
- `VERSION` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Holds `3.7`; read by `scripts/build_superclaude_plugin.py:25`; `pyproject.toml:7` says `6.5.0`.
  - C-1018 · audit 2 · low · `VERSION:1` · Four version numbers disagree across VERSION, pyproject.toml, package.json and __version__.py Evidence: `3.7` [NOT RE-READ]
  - C-1034 · audit 2 · low · Leftovers of the upstream project remain in the root build files and scripts [NOT RE-READ]
  - C-1132 · audit 3 · low · FLAG: STALE: the value is four major versions behind and its only reader cannot run. Action: decide the fate of the plugin build first. If the build is dropped, delete `VERSION` with `scripts/build_superclaude_plugin.py` and the two Makefile targets. If it is ... [NOT RE-READ]
- `plugins/superclaude/agents/deep-research.md` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-1113 · audit 2 · low · `plugins/superclaude/agents/deep-research.md:16` · Plugin agent copies miss the tool policy and safety line added in the source Evidence: `- Execute searches in parallel using approved tools (Tavily, WebFetch, Context7, ...` [NOT RE-READ]
  - C-1361 · audit 3 · low · FLAG - STALE - known, test-recorded drift from the source agent. Action: on the next plugin refresh copy the source file and remove line 19 from `plugin-drift.md`; whether `deep-research` and `deep-research-agent` merge must be decided in `src/` first (Pass ... [NOT RE-READ]
- `plugins/superclaude/commands/troubleshoot.md` (strongest grade: low; only audit 2 names this file)
  - C-1115 · audit 2 · low · `plugins/superclaude/commands/troubleshoot.md:3` · Thirteen plugin commands are old versions, five untouched since May Evidence: `description: "Diagnose and resolve issues in code, builds, deployments, and system ...` [NOT RE-READ]
- `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1362 · audit 3 · low · FLAG - STALE - a drifted copy that no installer, build or primitive reads. Action: owner decides whether `plugins/superclaude/core/` is retired or refreshed; retiring needs edits to `test_cli_install.py:371-376` and `plugin-drift.md:43-45`. (full profile: ... [NOT RE-READ]
  - C-0179 · audit 1 · look at · panel usage examples; not built; outdated copy on drift list (line 43), so removal needs list update. [NOT RE-READ]
- `plugins/superclaude/core/BUSINESS_SYMBOLS.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1363 · audit 3 · low · FLAG - STALE - same finding and action as `BUSINESS_PANEL_EXAMPLES.md`. (full profile: `.claude-audit/pass2/batch-08.md`) [NOT RE-READ]
  - C-0180 · audit 1 · look at · business symbol table; not built; outdated copy on drift list (line 44). [NOT RE-READ]
- `plugins/superclaude/core/RESEARCH_CONFIG.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1364 · audit 3 · low · FLAG - STALE - drifted copy that also fails its one in-plugin reference. Action: same owner decision as the other `core/` files; if kept, copy the source file and shrink the drift list. (full profile: `.claude-audit/pass2/batch-08.md`) [NOT RE-READ]
  - C-0182 · audit 1 · look at · research settings; not built; on drift list (line 45) and in `.secrets.baseline:178`. [NOT RE-READ]
- `plugins/superclaude/examples/deep_research_workflows.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1365 · audit 3 · low · FLAG - STALE - drifted copy with no reader. Action: owner decides retire or refresh together with `core/` and `mcp/`. (full profile: `.claude-audit/pass2/batch-08.md`) [NOT RE-READ]
  - C-0184 · audit 1 · look at · research examples; not built; outdated copy on drift list (line 46). [NOT RE-READ]
- `plugins/superclaude/hooks/scripts/freshness-file-changed.sh` (strongest grade: low; only audit 3 names this file)
  - C-1366 · audit 3 · low · FLAG - STALE - an unregistered script whose plugin copy has also drifted from the source. Action: keep until the owner rules on the source script's "v1.5" plan; if the source is retired, retire both and update `test_cli_install.py:385`, ... [NOT RE-READ]
- `plugins/superclaude/hooks/scripts/freshness-post-read.sh` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-1117 · audit 2 · low · `plugins/superclaude/hooks/scripts/freshness-post-read.sh:42` · Plugin copy of the read tracker can leave a torn record and nothing ever trims the log Evidence: `jq -nc --arg ts "$NOW_ISO" --argjson tu "$NOW_UNIX" --arg sid "$SESSION_ID" \` [NOT RE-READ]
  - C-1398 · audit 3 · note · `plugins/superclaude/hooks/scripts/freshness-post-read.sh`: FLAG. Missing the safe-append fix. [NOT RE-READ]
- `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-1118 · audit 2 · low · `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh:70` · Plugin copy of the edit gate blocks creating new files and fails closed on one corrupt log line Evidence: `if [ "$LAST_READ_TS_UNIX" -le 0 ] 2>/dev/null; then` [NOT RE-READ]
  - C-1397 · audit 3 · note · `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh`: FLAG. Missing two bug fixes present in the source copy (new-file writes blocked; one bad log line hides later records). [NOT RE-READ]
- `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - C-1119 · audit 2 · low · `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh:11` · Plugin copy of the subagent counter builds a file path from an unchecked session id Evidence: `BG_FILE="$STATE_DIR/bg-agents/$SESSION_ID.txt"` [NOT RE-READ]
  - C-1400 · audit 3 · note · `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh`: FLAG. 40% overlap; missing policy injection. [NOT RE-READ]
- `plugins/superclaude/mcp/MCP_Context7.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1367 · audit 3 · low · FLAG - STALE - drifted copy with no reader. Lines 23-24 recommend "Sequential" and "Magic" servers that the install registry does not offer (`install_mcp.py:43-107` lists context7, playwright, morphllm-fast-apply, tavily, auggie, codegraph, litellm). Action: ... [NOT RE-READ]
  - C-0185 · audit 1 · look at · documentation lookup server guide; not built; outdated copy on drift list (line 54). [NOT RE-READ]
- `plugins/superclaude/mcp/MCP_Morphllm.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1368 · audit 3 · low · FLAG - STALE - drifted copy with no reader; line 22 names a "Sequential" server not in the registry. Same action as `MCP_Context7.md`. (full profile: `.claude-audit/pass2/batch-08.md`) [NOT RE-READ]
  - C-0186 · audit 1 · look at · bulk editing server guide; not built; outdated copy on drift list (line 55). [NOT RE-READ]
- `plugins/superclaude/mcp/MCP_Playwright.md` (strongest grade: low; only audit 3 names this file)
  - C-1369 · audit 3 · low · FLAG - STALE - drifted copy; lines 24-25 name "Sequential" and "Magic" servers not in the registry. Retiring it needs an edit to `test_chrome_devtools_mcp_removed.py:13-18` as well as the two baselines. (full profile: `.claude-audit/pass2/batch-08.md`) [NOT RE-READ]
- `plugins/superclaude/mcp/MCP_Tavily.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1370 · audit 3 · low · FLAG - STALE - drifted copy with no reader; it lacks the pinned version and depth-profile text the source carries (grep `tavily-mcp@` and `Depth Profiles` here: 0; present at `src/superclaude/core/RESEARCH_CONFIG.md:61` and ... [NOT RE-READ]
  - C-0187 · audit 1 · look at · web search server guide; not built; outdated copy on drift list (line 57). [NOT RE-READ]
- `plugins/superclaude/modes/MODE_Business_Panel.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1371 · audit 3 · low · FLAG: STALE: copy the source twin over it and remove `plugin-drift.md:58`, or retire the modes folder as a whole. The copy names two servers that the installer no longer offers. (full profile: `.claude-audit/pass2/batch-09.md`) [NOT RE-READ]
  - C-0190 · audit 1 · look at · Stale copy; plugin build skips `modes/`; drift list (docs/testing/release/plugin-drift.md:58) would need updating. [NOT RE-READ]
- `plugins/superclaude/modes/MODE_DeepResearch.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1372 · audit 3 · low · FLAG: STALE: refresh from the source twin and drop `plugin-drift.md:59`, or retire the folder. Line 51 names a server removed from the installer. (full profile: `.claude-audit/pass2/batch-09.md`) [NOT RE-READ]
  - C-0191 · audit 1 · look at · Stale copy; plugin build skips `modes/`; listed at plugin-drift.md:59, which a test checks. [NOT RE-READ]
- `plugins/superclaude/modes/MODE_Orchestration.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1373 · audit 3 · low · FLAG: STALE: refresh from the source twin and remove `plugin-drift.md:60`. The tool table names servers the installer no longer offers. (full profile: `.claude-audit/pass2/batch-09.md`) [NOT RE-READ]
  - C-0193 · audit 1 · look at · Stale copy, not built; named by tests/core/test_codegraph_guide.py:141 and plugin-drift.md:60. [NOT RE-READ]
- `plugins/superclaude/modes/MODE_Task_Management.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1374 · audit 3 · low · FLAG: STALE: refresh from the source twin and remove `plugin-drift.md:61`, or retire the folder. (full profile: `.claude-audit/pass2/batch-09.md`) [NOT RE-READ]
  - C-0194 · audit 1 · look at · Stale copy; plugin build skips `modes/`; listed at plugin-drift.md:61, which a test checks. [NOT RE-READ]
- `Makefile` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): Lines 104-112: the `translate` target links a program from one person's home folder. Lines 607-608 call the two plugin targets broken.
  - C-1381 · audit 3 · note · `Makefile:96-101` · **F4**: `Makefile:96-101` syncs `agents`, `commands`, `hooks`, `scripts`, `skills` and `.claude-plugin`, but not `rules/`, which the build copies (`build_superclaude_plugin.py:76`) and `spec-panel.md:266` needs. Action: add the `rules/` line if the target is ... [NOT RE-READ]
- `docs/testing/release/plugin-drift.md` (strongest grade: note; only audit 3 names this file)
  - C-1385 · audit 3 · note · `docs/testing/release/plugin-drift.md:7` · **F8**: stale numbers. `docs/testing/release/plugin-drift.md:7` says "143 twins"; the computed table shows 148 (100 identical plus 48 differing). `tests/unit/test_cli_install.py:347-429` lists a plugin baseline that lacks `finding-grader.md`, ... [NOT RE-READ]
- `plugins/superclaude/` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): Measured again: 149 tracked plugin files, 100 byte-identical to their source under `src/superclaude/`, 48 differ, 1 has no source (`plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`). All 93 identical sets of audit 1 are still identical. In the ...
  - C-1377 · audit 3 · note · `commands/spec-panel.md:266` · The 12 agents, 13 commands, 5 freshness scripts and 2 confidence-check files profiled above. Unique plugin content to keep: only `commands/spec-panel.md:266`. Each refresh also needs its line removed from `docs/testing/release/plugin-drift.md`. [NOT RE-READ]
  - C-1378 · audit 3 · note · **F1, whole tree**: `plugins/superclaude/` (149 files). Action: the owner chooses retire or regenerate. Retire touches `scripts/build_superclaude_plugin.py`, `Makefile:80-102,607-608`, `pyproject.toml:77,82,87`, `install_commands.py:150-157`, ... [NOT RE-READ]
- `plugins/superclaude/hooks/scripts/freshness-session-start.sh` (strongest grade: note; only audit 3 names this file)
  - C-1399 · audit 3 · note · `plugins/superclaude/hooks/scripts/freshness-session-start.sh`: FLAG. Missing log trimming and flag handling. [NOT RE-READ]
- `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh` (strongest grade: note; only audit 3 names this file)
  - C-1401 · audit 3 · note · `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh`: FLAG. Missing the "search first" block. [NOT RE-READ]
- `pyproject.toml` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): Lines 77, 82 and 87 put `plugins/` into every built package (`superclaude/_plugins`), and lines 59-62 give the project links of the public parent repository.
  - C-1382 · audit 3 · note · `pyproject.toml:82` · **F5**: `pyproject.toml:82` puts the whole stale tree in every wheel as `superclaude/_plugins`. No code reads it. Action: drop the include, or name the reader. [NOT RE-READ]
- 80 plugin files that audit 1 found byte-identical to their source under `src/superclaude/` and that no other statement names (merge candidates, VERIFIED: still identical on 2026-12-25; the file names are in the area file): C-0015, C-0016, C-0017, C-0018, C-0019, C-0020, C-0021, C-0022, C-0023, C-0024, C-0025, C-0026, C-0028, C-0029, C-0030, C-0031, C-0035, C-0036, C-0037, C-0038, C-0039, C-0040, C-0041, C-0042, C-0044, C-0048, C-0050, C-0051, C-0052, C-0053, C-0054, C-0055, C-0056, C-0057, C-0058, C-0059, C-0060, C-0061, C-0062, C-0063, C-0064, C-0065, C-0066, C-0067, C-0068, C-0069, C-0070, C-0071, C-0072, C-0073, C-0074, C-0075, C-0076, C-0077, C-0078, C-0079, C-0080, C-0081, C-0082, C-0083, C-0084, C-0085, C-0086, C-0087, C-0088, C-0089, C-0090, C-0091, C-0092, C-0093, C-0094, C-0095, C-0011, C-0096, C-0097, C-0098, C-0099, C-0100, C-0101, C-0102

---

## 🤖 [/AGENT]

<!-- [/AGENT] END. Provenance: drafted on 2026-12-25 by one AI agent (Claude Fable 5.2) from three audits; no debate, no judge. Template evidence for the layout: N/A: none -->

*Written by AI agents on 2026-12-25; only the facts marked VERIFIED were re-run. Layout evidence: N/A: none.*

<!-- issue-template: full -->
