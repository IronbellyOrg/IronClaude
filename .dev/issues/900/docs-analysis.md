# Docs analysis for issue 900: text made wrong or incomplete by the new review rules

Analysis date: 2026-12-08. Branch ironbelly/issue-900-docs (equal to origin/integration).
Method: /sc:analyze, read-only, Grep and Read over docs/, src/superclaude/{commands,skills,agents,core,hooks,templates}, CLAUDE.md files, README, CONTRIBUTING, .github/.
Codegraph: index_state=fresh, checked_at=2026-12-08T18:58:31Z; degraded: graph:not-applicable (docs are not indexed).

New facts used: 1 approving review on every PR to integration and master; code-owner review (CODEOWNERS: @ironbelly owns .github/issue-watch-approvers/ and .github/CODEOWNERS); a push dismisses earlier approvals; an author cannot approve their own PR; the admin bypass (`gh pr merge --admin`); the issue watcher can read approvers from the repo (`approvers_source`).

Finding: most issue-900 text (branch-protection.md, branch-protection-multi-repo.md, issue-watcher-setup.md, issue-watcher.md, issue-pipeline-fu1.md, the ruleset JSON files, the .github/CODEOWNERS file) already states the new rules and is NOT listed. What is left is the text that describes the merge step without the review requirement, plus one sentence that says the rulesets are not yet applied.

All paths below are source files in this checkout. `src/superclaude/...` is the source of truth (installed copies and `.claude/` are generated; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is a byte copy of HOW-WE-WORK.md and must be re-copied).

---

## A) Must change

### A1. docs/developer-guide/release-procedure.md (source, docs)

The release PR (integration to master) and the merge-back PR (master to integration) now need one approving review or the admin bypass. This page tells the maintainer to merge right after CI and forbids the bypass.

1. Line 24: "A person promotes a batch with a release PR from `integration` to `master`, merged as a merge commit, and the annotated tag goes on that merge commit. `master` is then merged back into `integration` by pull request."
   Fix: add that each of the two PRs needs one approving review (an author cannot approve their own PR, so a second reviewer approves) or the release owner's admin bypass, recorded as in branch-protection.md "Break glass".
2. Line 98: "`merge` must be `true`, or the run stops. Never use `--squash`, `--rebase`, `--delete-branch`, `--admin` or `--auto`. A blocked merge is a stop, not a bypass."
   Fix: with review required, a merge is blocked until approved. Before the merge command, read `reviewDecision` and `mergeStateStatus` of the PR; `REVIEW_REQUIRED` means get a second reviewer's approval. Replace "never `--admin`" with: only the release owner may use `--admin`, only after the gates pass, and a comment on the tracking issue records who, when and why. Keep the ban on `--squash`, `--rebase`, `--delete-branch`, `--auto`.
3. Line 82 (the `<reviewed-head-sha>` pin; the PR head is `integration`): "If `integration` moves, record both again and repeat from the `gh pr checks` line."
   Fix: also say that a push to `integration` voids an earlier approval (`dismiss_stale_reviews_on_push`), so the approval must be given on the head that is recorded and merged.
4. Lines 66-72 (step 6 opens the release-prep PR; step 7 starts "once the release-prep PR has merged"): fix: say the release-prep PR needs the same review (or the owner's bypass) before it merges.
5. Lines 176 and 179 (Step 5): "`gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>`" and "Both checks come before the merge, because the merge command does not wait for a check and `integration`'s ruleset does not require one."
   Fix: the "does not require one" is about checks and stays true, but the step must add the review: the merge-back PR also needs one approving review or the admin bypass, plus a push-voids-approval note.

### A2. CONTRIBUTING.md (source, root)

1. Line 70: "`master` and `integration` take pull requests only. The server refuses direct pushes (including edits in the GitHub web editor), force pushes and deletion, so open a pull request from a branch. Merging `master` into `integration` is a pull request too."
   Fix: add that every pull request needs one approving review before it can be merged (a push to the PR voids earlier approvals), that a PR changing `.github/issue-watch-approvers/` or `.github/CODEOWNERS` needs the code owner's review, and that an author cannot approve their own PR (second reviewer, or the owner's admin bypass).
2. Line 72: "Release PRs are the one exception: a maintainer promotes `integration` to `master` as described in [Release Procedure]..."
   Fix: say the release PR needs the same review (or the bypass); it is an exception only in its method (merge commit), not in the review rule.

### A3. CLAUDE.md (repo root, project instructions) - Git Workflow section

Line 135: "4. Merge to `integration` → validate. Release: a person opens a PR from `integration` to `master`, merges it as a merge commit, tags that commit, then merges `master` back into `integration` by PR (exact commands: `docs/developer-guide/release-procedure.md`)"
Fix: "Merge to integration" needs one approving review (second reviewer, since an author cannot approve their own PR; code-owner review for the approvers lists and CODEOWNERS; a push voids approvals) or the owner's admin bypass; same for the release PR and the merge-back PR.
Note: `src/superclaude/core/CLAUDE.md` has no Git Workflow section; no change needed there.

### A4. docs/developer-guide/branch-protection.md (source, docs)

Line 205 (section "Apply the approvers-list change (issue 900, owner-run)"): "The two branch rulesets already exist on GitHub with 0 approvals and no code-owner review, and changing the JSON files in this repository does not change them."
Fix: this is now false. Say the owner applied the update on 2026-12-08 and the two rulesets now require 1 approving review with code-owner review and dismiss-on-push; keep the commands as the record of how it was done, and reword "Run them only after..." to past tense (or mark the section as done).

### A5. src/superclaude/skills/sc-coordinator-protocol/refs/merge-gate.md (installed primitive)

1. Line 5: "...the coordinator may merge under standing order O5 once CI is green and every Medium-or-higher reviewer finding is fixed, and on every other pull request it waits for the person's typed go..."
2. Line 8: "...either the owner's own pull request meets the conditions of standing order O5, or the person's typed go ... is recorded".
   Fix: the conditions must include the review: the PR needs one approving review (the owner is the author and cannot approve it, so a second reviewer approves) or the coordinator uses the admin bypass where the owner's standing order allows it (owner order of 2026-12-05, memory note; confirm the wording with the owner before editing); the gate output must show `reviewDecision` and `mergeStateStatus`.

### A6. src/superclaude/core/WORKER-CONTRACT.md (installed core file) - standing order O5

Line 322: "2026-12-02 (O5): ... the coordinator may merge and close out once CI is green and every Medium-or-higher reviewer finding is fixed, with at most 2 extra fix rounds, then merge and file the leftovers; every other pull request stays the owner's to merge."
Fix: this is the live definition of O5 (A5 only restates it). It is a dated owner order, so do not rewrite it in place: append a new dated entry that adds the review condition (one approving review from a second reviewer, or `gh pr merge --admin` on the owner's own PRs as the owner allowed on 2026-12-05) and say that a coordinator push after the approval voids it. The date and wording of that order come from the owner; the memory note is the only source seen here.

---

## B) Optional (incomplete, low risk)

### B1. docs/developer-guide/branch-protection.md (more lines)
- Line 17: "- Merging `master` into `integration` is a pull request too." Fix: add "and needs one approving review or the admin bypass".
- Line 16: "The scratch test of 2026-12-04 saw such a pull request blocked, but it could not tell the code-owner requirement from the count of 1..." Fix: add the live test of PR 1253 on 2026-12-08: any PR to integration was `BLOCKED` / `REVIEW_REQUIRED` until reviewed; it also could not separate the two rules.
- Line 32: "an app with `write` can push, and once the rulesets are on it must use pull requests, because only the admin role can bypass them." Fix: add that its PR also needs one approving review.

### B2. docs/designs/issue-watcher-setup.md (source, docs)
Line 269: "Run them only after step 1; from then on every pull request into `integration` and `master` needs one approving review." Fix: mark step 2 as done on 2026-12-08 (rulesets live), so a new reader does not wait for it. Line 256 ("what the live test of 2026-12-04 did and did not show") could name the 2026-12-08 test too.

### B3. src/superclaude/core/HOW-WE-WORK.md (installed core file; copy to plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md)
Line 258: "One exception: after that approved push, `/sc:pr-submit --monitor 3` (workflow 3.11) pushes the fixes it makes for review findings and failing CI checks without asking again."
Fix: add one sentence that a fix push voids the approvals the PR already has, so the person who approved must approve again after the run ends. The same sentence could go into workflow 3.11 (lines 191-208), `src/superclaude/commands/pr-submit.md` (Merge guard section, lines 83-87) and `docs/user-guide/commands.md` (pr-submit section, near line 517).

### B4. src/superclaude/core/WORKER-CONTRACT.md (more lines)
- Line 457: "the coordinator tells the person that the work is done, that the pull request is up and green and that the agent is idle ...; the person merges it and types `/sc:closeout <PR>` themselves." Fix: say "up, green and waiting for its approving review" or print `reviewDecision` in the notice, because green is no longer enough to merge. The mirror is `docs/designs/issue-closeout-coordinator-route.md` line 38 ("work done, pull request `<N>` up and green, agent idle").
- Line 137: "a `merge_ready` merges only on the person's instruction, or under standing order O5 for the owner's own pull requests" - still true as an authority rule; only add "and only once the review requirement is met" if A6 is changed.

### B5. docs/developer-guide/documentation-index.md
Line 39: "The three rulesets that make `master` and `integration` pull-request-only and protect `v*` release tags: what they do, how to apply and check them, how to break glass". Fix: add "and require one approving review".

### B6. docs/developer-guide/contributing-code.md
Line 197 (step 3 "Submit Pull Request") and lines 235-243 ("Code Review Process"): describe opening a PR and the review topics but not that the merge needs one approving review from a second person. Fix: one sentence after line 207.

### B7. .github/PULL_REQUEST_TEMPLATE.md
Checklist ("CI/CD pipeline successful (green status)") says nothing about review. Fix (optional): add "- [ ] One approving review requested from a second person (the author cannot approve; code-owner review if `.github/issue-watch-approvers/` or `.github/CODEOWNERS` changed)".

---

## Checked and NOT listed (no change needed)
- docs/developer-guide/branch-protection-multi-repo.md (says the file asks for one approving review and code-owner review; says it is not applied to other repos).
- docs/designs/issue-watcher.md, issue-pipeline-fu1.md, issue-watcher-zero-setup-coder-handoff.md (already describe `approvers_source`, launch account dropped, admin bypass).
- docs/developer-guide/git-standards-protocols.md (imported, not IronClaude's process; its own table already says 1 approver).
- src/superclaude/commands/pr-submit.md and sc-pr-submit-protocol (`BLOCKED` is normalised by `mergeability_hint` as a hint and does not stop the run; no merge claim). Only the B3 note applies.
- sc-closeout-protocol, sc-issue-protocol, sc-post-release-protocol, hooks (launch-level-guard says only a person reviews and merges: still true).
- .github/rulesets/*.json (values are 1, true, true, false as the new facts say), .github/CODEOWNERS, .github/workflows/README.md.
- Dated decision records: `.dev/` archives, `docs/memory/`, `docs/testing/`.

## Count
- Group A: 6 documents (release-procedure.md, CONTRIBUTING.md, CLAUDE.md, branch-protection.md line 205, merge-gate.md, WORKER-CONTRACT.md line 322), 12 statements.
- Group B: 7 groups (branch-protection.md 3 lines, issue-watcher-setup.md, HOW-WE-WORK.md plus 3 related pr-submit texts, WORKER-CONTRACT.md 2 lines plus the closeout-route design, documentation-index.md, contributing-code.md, PULL_REQUEST_TEMPLATE.md).
- Not verified: the owner's 2026-12-05 `--admin` order (taken from the memory note, not from a file in the repo); the live rulesets on GitHub (read from the JSON files and the facts in the brief, no `gh` call made).
