# Coordinator addition to the part 6 plan (decision 20261228T021405Z-1774-p6-repo)

## In plain words

Background: the coordinator will not leave commands that pass the repository name unchecked as a known note.
What each answer does: No answer needed.
Risks: an empty or malformed repository name can send a command to the public parent repository.

verdict: FAIL

## Findings

- D1 Blocking (Safety): every command in the sc-pr-submit-protocol documents and scripts that passes `--repo`, or puts the repository into a `gh api` path, must refuse an empty value and a value that is not `owner/name`, and the scan test pins it. Surgical, only refuses more. A form that does this with a small edit at each place: one "Repository lines" block in `SKILL.md`, `REPO="$(git remote get-url origin | sed -E '...')"` followed by `[[ "$REPO" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ && ! "/$REPO/" =~ /\.\.?/ ]] || REPO=` (the same pattern the five scripts already use), so a bad value becomes empty; every document command then passes `"${REPO:?}"` (also in place of `<owner/repo>` placeholders and inside `repos/${REPO:?}/` paths), and each document that holds such a command says that the same shell call starts with those lines. A command the run prints for a person to run carries the checked owner/name written out (one fixed placeholder the scan allows), never a variable, because the person's shell has no `REPO`. The five scripts that call `gh` already refuse a bad value before their first call; the test pins that for every script with a `gh` call. `scripts/probe-merge.sh` makes no `gh` call, only compares `--repo` with origin, and its tests use a folder path as identity: it stays unchanged and its document calls are checked like the others. The known note about unchecked `--repo` is removed. A behaviour test runs the Repository lines under bash and zsh with an empty and a malformed origin and sees no `gh` call. Tests that pin `"$REPO"` move to the new form and assert no less.
- D2 Blocking (Missing): the zsh cases skip where zsh is absent, the pull request text says the hosted checks may not run them, and they are run locally where zsh exists.

## Findings block

```findings-v1
{"id": "D1", "severity": "CRITICAL", "blocking": true, "category": "safety", "anchor": "commands this part does not touch still pass `--repo \"$REPO\"`", "refs": ["Constraints", "Task 1", "Task 2", "Task 3"], "claim": "An empty or malformed repository name can reach the public parent repository."}
{"id": "D2", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "run under bash and zsh with a stub `gh`", "refs": ["Task 2", "Constraints"], "claim": "The zsh cases fail where zsh is absent and the pull request text does not say they may not run."}
```
