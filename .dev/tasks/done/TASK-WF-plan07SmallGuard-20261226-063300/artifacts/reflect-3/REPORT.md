review: final, outside the 4-review cap

## Evidence block

The changed lines come from the saved `diff -w` file. I confirmed by search that the key part of each AFTER quote is in the candidate and of each BEFORE quote is in the baseline. The two plans are not swapped. For long lines only the changed part is quoted.

**BEFORE (baseline)**

```text
6   < slug: TASK-WF-plan07SmallGuard-20261226-062049
15  < when the way to a scaffold file passes through the project's `.claude/` folder, link by link;
24  < it follows the way to each scaffold file one link at a time and refuses when a step lies in the project's `.claude/` folder.
31  < --owner TASK-WF-plan07SmallGuard-20261226-052357 -- <command>
64  < and `"  2 kept " in message`. The three installers
143 < and ends with the same hint about `superclaude update` and `<name>.bak.<time>`
165 < when the way to a scaffold file passes through the project's `.claude/` folder by a link.
```

**AFTER (candidate)**

```text
6   > slug: TASK-WF-plan07SmallGuard-20261226-063300
15  > when the way to a scaffold file's folder passes through the project's `.claude/` folder (or the folder it links to), link by link, or the file finally points at `CLAUDE.md`, `.mcp.json` or a file under `.claude/`;
15  > On a disk that ignores letter case, a link that spells `.claude` in other letter case was not tried and may not be refused.
24  > it follows the way to each scaffold file's folder one link at a time and refuses when a step lies in the project's `.claude/` folder or in the folder `.claude` links to; it also refuses a scaffold file that finally points at `CLAUDE.md`, `.mcp.json` or a file under `.claude/`.
31  > --owner TASK-WF-plan07SmallGuard-20261226-063300 -- <command>
64  > , and ``"(run with --force or `superclaude update` to refresh; a differing file is saved as <name>.bak.<time> first):" in message``.
129 > - Known limit, not changed here: when the pinned version is set back to an older listed folder while `current` points at a newer one, `fresh` is left as it is, so the cleanup of the same run can delete the newer folder.
144 > and ends with the bracket of the core note word for word, ``(run with --force or `superclaude update` to refresh; a differing file is saved as <name>.bak.<time> first):``
166 > when the way to a scaffold file's folder passes through the project's `.claude/` folder (or the folder it links to) by a link, or the file finally points at `CLAUDE.md`, `.mcp.json` or a file under `.claude/`. [...] On a disk that ignores letter case, a link that spells `.claude` in other letter case was not tried and may not be refused.
```

## Findings

**F1. Medium, origin=unchanged: the stated limit of the scaffold check is narrower than what is really unchecked.**

- **Plan lines:** 15, 24 and 166. All three say the unchecked link is one "that points straight at a folder outside `.claude/`, which a link inside `.claude/` also points to".
- **Case not covered by that sentence:** `.claude/skills` links to `/shared/skills`, and `project-guidance` links to `/shared/skills/x`.
- **What happens:** the helper (plan lines 85-100) compares each step only with `.claude` and the folder `.claude` itself links to. The older check (`src/superclaude/cli/init_lite.py:206-218`) does not follow links held inside `.claude/` either. Neither refuses.
- **Wrong outcome:** with `--force`, the write at `init_lite.py:276-278` replaces `/shared/skills/x/SKILL.md`, which the project sees as `.claude/skills/x/SKILL.md`. A linked single file inside `.claude/` has the same gap. A reader of the release note would think only the exact linked folder goes unchecked.
- **Why not blocking:** this is the same kind of gap the source accepts as a limit. Today's code already writes there, so the plan adds no new way to lose data. The fault is in how widely the limit is worded.
- **Possible wording:** "a link that points straight to a place outside `.claude/` that a link inside `.claude/` also leads to (that folder, a folder below it, or a linked file) is not checked."

**F2. Note, origin=changed: the new known-limit sentence leaves out its condition.**

- **Plan line 129:** it says `fresh` (the mark that keeps the previous version for one more run) "is left as it is" after a version set-back.
- **The rule at line 127:** `fresh` is set to true when the earlier run had stopped part way, so the sentence holds only when that run finished.
- **No wrong build follows:** line 127 states the rule, and line 133 tests it.

## Follow-up candidates

- F1 (Medium): widen the stated limit on plan lines 15, 24 and 166.
- F2 (Note): add "when the earlier run finished" on plan line 129.

verdict: PASS

**What I checked**

- **(a) Advice text in brackets:** it matches the text printed at `install_core.py:119-120` character for character.
  - The core row passes that check today.
  - The agents and templates rows fail today, because their installers print no such note (`install_agents.py:83-88`, `install_templates.py:100-105`).
  - Both rows can pass once Task 4 is built as written. Names, order, count and where the list ends all fit.
  - The counts of nine failing and five passing still hold.
- **(b) Descriptions of the scaffold check:**
  - The Goal, the limit bullet and the release note agree with each other.
  - They also agree with the helper and with `_is_protected_context_path`, apart from the narrow limit in F1.
  - The release-note rule on line 172 is consistent with the new bullet if "the way to the two scaffold files" includes where a file link ends.
- **(c) Known limit:** it is true against `prune_old_versions` (`install_codegraph.py:368-404`) and the link reset (`:248-264`), apart from F2. It contradicts no acceptance line.
- **(d) Owner name:** the `--owner` value on line 31 equals the plan's `slug` on line 6 and the package folder name.

**Not checked**

- I ran nothing: no test, helper, diff or checksum. Every prediction comes from reading the code.
- I did not re-check unchanged parts of the plan beyond what the changed lines depend on.
- The path I was given for the evidence code, `src/superclaude/evidence/`, does not exist. I read `src/superclaude/cli/evidence/cli.py` instead.
- My short message to the team lead was blocked by the launch guard. I did not retry it, so this reply is the only copy.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "a link that points straight at a folder outside `.claude/`, which a link inside `.claude/` also points to", "refs": [], "claim": "Medium: The stated limit omits a link into a subfolder of, or a file behind, a link held inside .claude, so with --force the scaffold write can replace a file visible under .claude although the stated limit does not warn of it."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "while `current` points at a newer one, `fresh` is left as it is", "refs": [], "claim": "Note: The known-limit sentence says fresh is left as it is, but the rule two bullets above sets it to true when the earlier run stopped part way."}
```
