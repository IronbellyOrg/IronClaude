# Round 2 rebuttal, V1 (second)

I read round2-V2.md and round1-V3.md. Repo reads this round: `commands/pr-submit.md:51`, `pr-submit.md:26`, `skills/sc-pr-submit-protocol/SKILL.md:234,245,357` (grep, 5 lines).

## P-A scan scope: ACCEPT
V2's scope is what I moved to in Round 1 (no `tests/`, no `plugins/`, counts plus stale check). Reason: a test that asserts a real name fails by itself on a rename, and `plugins/` is byte-pinned to `src/`. About 35 rows is fine; I did not recount it.

## P-B workflows covers, rulesets equals, floors covers: ACCEPT, and I concede X-006 for workflows
Reason: a `pull_request` run is picked by the PR's base branch, which stays the old name until the remote is renamed, so a new-name-only list leaves the rename PR with no CI (V2 states this from memory, and so do I; it is the safe direction either way). Equals stays for ruleset files, since they never trigger CI and move in one commit. The hook floors stay covers (append-only, never shrink). The workflow test must still fail when a role value is missing from a list, and the cleanup PR that drops old names is a named follow-up.

## P-C reference page: CONCEDE (my table goes)
V2 and V3 both hold "no table", and a table is a second copy of the names plus its own test. Smallest honest answer to the brief's "one generated reference page": the conf file with its header comment is the one page, and nothing is generated because the file is the source. Say this to Clay as a deliberate change of the word "generated", not as an oversight. `branch-protection.md` gets prose that points to the file, plus the rename steps.
FINAL POSITION: the conf file is the page; one pointer line in `branch-protection.md`; no table, no generator.

## P-D three slice-1 PRs: ACCEPT
Order does not change protection while `staging` does not exist. Two additions: 1c owns the version bump and sha re-pin (`test_install_hooks.py:1151-1152`), and `staging` is created by a person only after 1c merged and `superclaude install` ran, because the hooks reach `~/.claude/hooks` through the install.

## P-E pr-submit default base: ACCEPT, command text only (not fully verified)
Base is resolved in text: `pr-submit.md:51` tells the model to run `gh repo view "$REPO" --json defaultBranchRef`, and `SKILL.md:234` only lists `--base` as an input. In the 5 lines I read I found no code that resolves the base. Two matching lines (`SKILL.md:298-299`) were cut off as too long and I did not read them, so the slice 3 author must grep `scripts/` for the base before calling it text-only. Today `roles.daily` and the repo default are both `integration`, so behaviour is the same; it differs only where they differ, which is the point. It also removes the typed `--base integration` in `CLAUDE.md`.

## P-F no-file sentence: ACCEPT with one edit
Edit: pr-submit falls back to the repo default only when the file is absent; if the file exists but has no `daily` key it stops and says what to add. Reason: a half-written file is a mistake to report, not a case to guess through (my Round 1 rule, and V3's strict contract). So: "...the only exceptions are pr-submit's `--base`, which falls back to the repo default branch when the file does not exist (a file with no `daily` key is an error), and post-release, which reads nothing."
FINAL POSITION: V2's sentence plus that parenthesis.

## Summary
Accepted: P-A, P-B, P-D, P-E. Accepted with one edit: P-F. Conceded: P-C (and X-006 for workflows).
