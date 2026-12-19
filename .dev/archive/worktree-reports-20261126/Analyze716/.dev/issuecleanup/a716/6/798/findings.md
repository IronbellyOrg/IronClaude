# Findings: issue 798 (C17): Default list of merge-safety files

Checked against master `f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9` on 2026-11-24. Live issue state: OPEN, label `enhancement`, no comments. Static analysis: `.dev/issuecleanup/a716/6/analyze/analyze-report.md`. Plan files read read-only from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`.

## Relevancy
Not built, and not consumable today. On master there is no `merge_safety_files` key, no `merge` config block and no reader: Grep of `src/` and `tests/` finds nothing, and the per-repo watcher config rejects unknown keys (`src/superclaude/cli/issue_watch/cycle.py:59-72` lists the ten allowed top-level keys; `cycle.py:223-226` raises `config_invalid` for any other). The key came from Clay's PR 686 (`repos.py` lines 47-84 per `debates/D06/VERDICT.md:66`), which was closed unmerged on 2026-11-23. The plan says to adopt the key in an optional per-repo `merge` block read only at merge time (`debates/D07/VERDICT.md:19`, DECISIONS.md:328), to keep it write-protected (SEC-10, SPEC.md:299) and, per FR-12, to read an absent authority key as "the most restrictive value" (SPEC.md:202). Nothing in the plan states what the default list is or what "most restrictive" means for a list (every file? no hold?). That gap is real, and is what this item asks to close.
Facts for the default: `.github/CODEOWNERS` does not exist in this checkout (FR-75 not landed; issues #702 and #723 open), so a list naming it holds nothing yet, as the item says. The FR-75 core paths are `docs/designs/`, `src/superclaude/core/WORKER-CONTRACT.md` and `/.github/CODEOWNERS` (SPEC.md:339); `.github/workflows/` exists in this checkout and is the one path D06 names as a rename risk (`debates/D06/VERDICT.md:34`, citing the design text).
No PR or branch implements it (`gh pr list` search: none).

## Value
What it gives: a defined meaning for "absent key" so the merge gate cannot be silently weakened by omission, and a list the `merge_safety` reason can test (the only reason of the 13 that has no helper at all, see issue 797). What depends on it: the `merge_safety` reason and its override key `merge_safety:<PR>:<head sha>` (SEC-03, SEC-08; SPEC.md:292,297) and the SEC-10 config-weakening test (`test_config_weakening_refused`).
Without it: nothing breaks today, because no code reads the key. If #797 is built without it, the gate has no safety list or an implicit one. The value is almost entirely conditional on #797.

## Contradictions
1. **R38 (owner, 2026-11-21)** (`.dev/releases/backlog/issue-watcher-zero-setup/requirements.md:64`): the "read-only merge gate" and the per-repo registry/keys of Clay's design are "not adopted"; `merge_safety_files` is a key of that gate. Same ruling as #797; the 2026-11-24 backlog review on #716 lists "C16-C17's merge gate" as needing reconciliation.
2. **"An empty list is refused" versus the decided rule.** QG3 OD-12 decided `merge_safety_files: []` "is a valid choice for a repo that wants no hold, so it needs an owner-recorded value to count as deliberate" (`debates/QG3/VERDICT.md:64`; DECISIONS.md:943). SEC-10 says the controls "fail closed on weakening values (`merge_safety_files: []` ...) unless a record names them" (SPEC.md:299). A bare refusal contradicts the recorded exception. The test should say: empty list refused unless an owner answer record names it.
3. **"Absent means most restrictive" (FR-12) versus "absent gets a default list".** These are two different semantics. If the default is a fixed path list, a PR touching only other files is not held, which is less restrictive than "hold every PR". The item says "say how it combines", which is the right ask, but the owner must pick (a) default list or (b) hold every merge for an owner-recorded override.
4. **Config location.** SEC-10 and FR-12 put the key in a `merge` block of the per-repo JSON, which needs a schema change to the unknown-key check in `cycle.py:223`; the key must not be writable by the coordinator without a record. That write protection is a different, unbuilt item (the `repos` verbs of FR-26) and is not in this item's done-when.
5. No conflict with WORKER-CONTRACT.md, the merged PR #707 watcher or PR #729 beyond R38.

## Conflicts with other open issues
- **#797 (C16):** blocked by it; the key has no reader until the gate exists. Strong candidate to merge into it.
- **#803 (C22, per-repo tier defaults):** overlap on the per-repo config schema; both add keys past the unknown-key check in `cycle.py:223` and should share one schema change. (#804, C23, adds a per-repo overview file; whether it touches the same schema is UNVERIFIED.)
- **#794 (C13, answer-check):** related through the `merge_safety:<PR>:<head sha>` question key.
- **#702 and #723 (protect master, CODEOWNERS):** related; a default that names CODEOWNERS or ruleset files is moot until those land (the item's own watch-out), and a ruleset would make part of the list redundant.
- **#722 (shared GitHub login):** related; the "owner-recorded" override depends on who can record.
No duplicate in the open list (`gh issue list --state open`).

## Recommended priority
P3: no code reads the key, the owner's R38 voids the gate it serves, and the gate (#797) is itself P3.

## Recommended complexity and size
simple, S: as written it is one constant, one schema key and a validation test; the write protection, the gate and the override are other items.

## Suggested action
Merge into #797: the key has no consumer without the merge gate, both depend on the same R38 ruling, and the open choices (what "absent" means, how an empty list is recorded) are decisions of that gate. When merging, carry over three changes: the empty-list test must allow an owner-recorded empty list (QG3 OD-12); state whether "absent" means a named default list or "hold every merge"; and name the default list explicitly (the FR-75 core paths plus `.github/workflows/` are the starting candidates). The owner decides.
