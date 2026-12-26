# Notes for the pull request text (issue 1775, part 03)

## 1. Outcome per finding

- C-0700 (a gh word anywhere in a command part hid a merge address or a GitHub API host from rule H5): done. Only a gh word that the guard takes for the program of its command part sets rule H5 aside (`src/superclaude/hooks/scripts/launch-level-guard.sh` line 779). `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` and `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` are now refused at all four levels.
- C-0701 (`cd` or `pushd` into a `.git` folder, then a write with a relative name, was not seen): done as a text rule. After a word `cd` or `pushd`, the first later word of the command part that does not start with `-`, in lower case, is refused as tampering when `.git` is a whole path part of it (guard lines 594 to 603).
- The guard version line is 8 (guard line 10, its plugin copy, and `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` line 1022). The pre-push hook stamp is unchanged at version 6.

## 2. Tests run, before and after

- The guard test set (eight files) before any change: 5455 passed, 0 failed (`./artifacts/t1-before.md`).
- The guard test set after the change, on the version 8 guard: 5528 passed, 0 failed (`./artifacts/t6-test.md`).
- The new tests were seen failing before the change: 8 results for the gh word rows (`./artifacts/t1-red.md`), 28 for the `cd` rows (`./artifacts/t2-red.md`), 10 for the version pins and rows, in a run that also showed the 8 gh word results again (`./artifacts/t3-red.md`).
- The four test files that read the documents, after the document change: `./artifacts/t7-test.md`.
- The full test run (`make test`) has an after result only: it is made once in the submit steps, and there is no full run of the tree before the change to compare it with.

## 3. Every verdict that changed

Recorded inputs (`./artifacts/t6-old-new.md`): 1079 distinct inputs, 4232 replays, 36 differences, all "allowed before, refused now". No result went from refused to allowed. The 36 are these nine commands at the four levels:

- `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh`: now refused as a merge.
- `wget https://uploads.github.com/repos/o/r/releases/1/assets gh`: now refused as a direct GitHub write.
- `cd .git && echo x >> config`, `cd /repo/.git && mv hooks old`, `pushd .git; cp /tmp/x hooks/`, `cd .git && ls`, `cd -P .git && ls`, `cd .GIT && ls`, `cd sub/.git/info && ls`: now refused as tampering.

Hand probes outside the recorded inputs (`./artifacts/t7-probe.md`; old guard against new guard at four levels; 0 results refused before and not refused now):

- `timeout -s KILL 60 gh pr create --repo o/r --body "uses api.github.com"` (final review finding F1): refused before and now at worktree, worktree-agent and full, with a different message (before: a submit action; now: a direct GitHub API call); allowed before and refused now at full-submit. This is an accepted over-block: the guard takes the option's value for the program, so the gh word is not in command position.
- `cd ,/.git && ls`, `cd -- .git && ls`, `echo cd .git`: allowed before, refused now at all four levels. `git commit -m "then cd .git and look"`: refused before and now at three levels (now as tampering), allowed before and refused now at full-submit. A message or commit text that holds the words `cd .git` is refused; write the text to a file.

Departure from the source on one row: the source says `git clone /tmp/r.git` stays allowed. The guard refused it before the change at all four levels with its unknown-command message, and it still does. The plan tests that row as "keeps today's refusal" (`test_clone_keeps_its_unknown_refusal`); allowing it would make the guard refuse less.

Forms that this change leaves open. All were allowed by the guard before the change and are still allowed, unless a line says otherwise:

- For `cd`: a redirection between `cd` and the folder name (`cd 2>/dev/null .git`); a line continuation between them; a path in which a cut or blanked character stands before `.git` (`cd /tmp/a,b/.git && echo x >> config`, `cd /home/josé/p/.git && echo x >> config`, `cd "$(pwd)/.git" && echo x >> config`, `cd ${HOME}/repo/.git && echo x >> config`); a folder held in a variable; wildcards; a quoted folder name with a space; `env -C`, `find -execdir`, `git rev-parse --git-dir`, scripts.
- For the gh word: an address held in a variable; `X="a gh" curl -o view -X PUT https://api.github.com/repos/o/r/pulls/1/merge`; `curl -H "x: a;gh pr view" -X PUT https://api.github.com/repos/o/r/pulls/1/merge`.
- A correction to the plan's list: the plan names `>gh curl ...` and `sudo -u gh curl ...` as allowed before the change. The probe shows both spellings refused before and after, with the unknown-command message. The same two forms followed by words that read as an allowed gh command are allowed before and after: `>gh >auth curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge`, `>gh pr view curl ...`, `sudo -u gh pr view curl ...`.

These forms are written into section 16 of `docs/designs/sc-issue-launch-level-hook.md` (rows R18 to R20) and are recorded for the owner; part 03 is not widened to cover them.

## 4. What the new version line means on a machine

The claim preflight requires exactly the version 8 line. A machine whose installed guard carries version 7 or older passes no governed launch after this change is in use, until a person reinstalls the hooks on it. This change installs nothing.

## 5. Files and reference line

Changed: `src/superclaude/hooks/scripts/launch-level-guard.sh`, `plugins/superclaude/hooks/scripts/launch-level-guard.sh` (byte copy), `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (one constant), `tests/hooks/test_launch_level_guard.py`, `tests/hooks/test_launch_level_guard_l2_tokens.py`, `tests/skills/test_issue_orca_worktree.py`, `docs/designs/sc-issue-launch-level-hook.md`, `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`.

Extra files named by the coordinator's approval message msg_c3a60a3a7dd3 (2026-12-26, 12:21Z), one version sentence each: `docs/developer-guide/branch-protection.md`, `docs/developer-guide/release-pipeline.md`, `docs/user-guide/freshness-hooks.md`. The local part text (`.dev/issues/1775/sub-issues/03-guard-text-gaps.md`, under "Extra files") names the three guides; it was written there after the guides were changed, not before. The part text on issue 1775 itself is written by the coordinator only and is reported to the coordinator.

After the final review, by the coordinator's message msg_ac9df396efbc (2026-12-26, 13:56Z): in each of the three guides the one word "closes" in "closes two text gaps" became "narrows", because the forms of section 16, rows R18 and R19, stay open, so the gaps are narrowed and not shut. No test pins that sentence. The same message accepts the two new over-blocks at the full-submit level (row R20) and keeps the open forms of row R19 for the owner; both are named in the request text. Follow-up candidates: the two stale comments of the guard at lines 751 and 872.

After the full test run, by the coordinator's message msg_89a74ff084fe (2026-12-26, 18:09Z): `docs/testing/release/a6-baseline.md` is a named file of part 03. Its line 21 pinned guard line 696; the ten new lines of the `cd` rule moved that same guard line to 706, and the one number was changed. The full run on f108c18f5 had 2 failed tests (both in `tests/skills/test_release_testing_baselines.py`) from this one pin; the rerun of that test file after the change is in `.dev/issues/1775/gate/part03b-rerun.txt`.

Refs IronbellyOrg/IronClaude#1775 (part 03)
