sha256 of the file the reader was given: 2716844ea9df5ae3c1846bb68dde0ea2c2575112e4a3f6ab8fcb5784538ca0f5
reader prompt: ./artifacts/reader-prompts/command-read-1.md

I found no case where the command text states something the code contradicts (no A items). I found one omission (O1), recorded below. I sent the full report to team-lead by message. Every `file:line` below is relative to the skill folder `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`.

**O (text omits a condition the code enforces)**

O1. The Will Not bullet reads "set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval) and then the conditions of the story: ... the owner is the only assignee." It reads as the whole rule for when `Approved` is set.
- The code refuses or skips the write for conditions the list omits:
  - The issue is closed, so the row is journaled `skipped-closed` with no call (`scripts/lib/apply.py:407-415`).
  - The plan marks the row `restricted`, so it is not written (`apply.py:502-508`).
  - A row the approved row requires is not good, so the approved row inherits that state or fails (`apply.py:384-393`, `apply.py:500-501`).
  - An earlier run verified the row, so a repeat run only re-reads it (`apply.py:477-488`).
- The code is stricter than the text, so following the text produces no forbidden write. SKILL.md has the same wording.

**N (wording only)**
- N1. "once the plan files of waves 1 to 6 exist" is looser than the real test. `--status` needs a readable config, then `keys.tsv`, `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` and `plan/themes.tsv` (`scripts/lib/closeout.py:380`, `scripts/lib/live.py:149-158`).
- N2. "a wait prints one `DECISION NEEDED:` line" is true by count. The branch-role wait also prints one explanation line per unresolved role first (`scripts/lib/intake.py:586-592`).
- N3. The run folder name uses a reduced form of the title: lower-case ASCII, at most 64 characters, `iteration` if empty (`scripts/lib/state.py:44-52`).
- N4. The gh wrapper accepts `gh pr list` and `gh pr view` as reads (`scripts/lib/gh.py:137-144`). No driver code calls them, so "Run ... a pull request command" is not contradicted.
- N5. The driver restores a worker's stub from the wave backup on replacement and on `--take-over` (`scripts/lib/workers.py:383-397`, `scripts/lib/workers.py:599-616`). "Edit a worker's stub" is about the session, so it stands.

**What held**
- All of the following matched the code:
  - Options table: `--iteration`, `--config` default, `--resume`, `--take-over`, `--amend-config` and `--status`.
  - Outputs: run folder name and the "built whole" files.
  - The apply sentence in the Boundaries (Will) list.
  - The `Approved` guard conditions in the Will Not list.
  - The result-block and wait rules.
  - The intro's wave order and "nothing written before the approver's line".
- Specific matches:
  - The five refused amend keys.
  - The take-over behaviour with no `HOME` set.
  - Install-hash checking at the first worker start and at end-check.
  - Nothing is written to GitHub on `--status`.

**Not verified**
- `--status` says a failed read does not fail the call. The code catches `GhError`, `SnapshotError`, `TablesError`, `KeysError`, `OSError`, `KeyError` and `ValueError` (`scripts/lib/closeout.py:392-401`). I did not read `workmap.py` to see whether a `MapError` can escape from `hard_edges`.
- I did not read the templates, so the first line of `record.md` is unchecked.

**Not read**
- `tables.py`, `keys.py`, `render.py`, `cards.py`, `themes.py`, `links.py`, `selection.py`, `assignment.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `snapshot.py`, `journal.py`, the other `data/*.json` files, and `src/superclaude/cli/review/ledger.py`.
- No command sentence depends on them beyond what is covered above.

Not checkable, so not counted as disagreements: usage-block printing, "`--config` refused with `--resume`", "`--take-over` and `--amend-config` need `--resume`", "`--refresh` needs `--resume`", and the rule that no person, repository, organization or branch is named in any skill file.

| Status | Result |
|---|---|
| DONE | Read `iteration-plan.md` against the driver and 18 library files plus `error-codes.json`, `vocabulary.json` and `SKILL.md`. Found 0 A, 1 O and 5 N. Sent the full report to team-lead. |
| NEXT | None from me. |

I skipped the files listed under "Not read", so a sentence that depends on them could still differ.
