512b69b7045e8087de782ca0dbdf8b1154f65f50
Review one task for spec compliance.

Task brief: ## Task 4: Remove the merge-back exception for missing checks

Covers: REQ-1736002

In `docs/developer-guide/release-procedure.md`:

- Step 5: replace the sentence that lets the merge-back go on when `gh pr checks` prints "no checks reported". The new text says to stop at the first failure, and that "no checks reported" is not a pass: the development branch requires `Evidence guard`, so repeat the command until it lists that check.
- The sentence after it ends "and `<development>`'s ruleset does not require one", which becomes false. Correct only that clause (the merge command does not wait for checks).
- Step 4 ends a sentence with ", and do not apply the no-checks rule of Step 5 here", which would point at a removed rule. Delete only that trailing clause.

Acceptance criteria:
T4.AC1: No text in the guide lets a pull request be merged with no checks, and no text says the development branch's ruleset requires none.
T4.AC2: Nothing else in the file changes.
T4.AC3: `uv run pytest tests/docs/test_release_procedure.py` passes.
Global constraints: - The owner's words (chat, 2026-12-24): "Oversized file check should stop merging".
- Scope set by the coordinator on 2026-12-24, narrower than the Source: only `.github/rulesets/protect-integration.json` changes. `.github/rulesets/protect-staging.json` and `.github/rulesets/protect-master.json` stay as they are, because the `Tests` workflow copies on those two branches have no `Evidence guard` job and requiring it there would hold every pull request into them. `docs/developer-guide/branch-protection.md` says those two follow once a release has carried the job there.
- One required check: context `Evidence guard`, from GitHub Actions (app id 15368), not strict (the head need not be up to date with the base).
- `docs/developer-guide/release-procedure.md` may change only where it lets a merge-back go on with no checks, including the two phrases that depend on that exception (named in Task 4).
- No change to `.github/workflows/`, `scripts/`, `src/` or `.github/rulesets/other-repos/`. No write to a live ruleset: the coordinator applies it after the merge.
Start sha: 512b69b7045e8087de782ca0dbdf8b1154f65f50
Diff against the start snapshot: 
diff --git a/docs/developer-guide/release-procedure.md b/docs/developer-guide/release-procedure.md
index faf1e3ac7..09b992dad 100644
--- a/docs/developer-guide/release-procedure.md
+++ b/docs/developer-guide/release-procedure.md
@@ -147,7 +147,7 @@ git rev-parse origin/<release>
 gh pr checks <n> --repo IronbellyOrg/IronClaude --watch
 ```
 
-The two recorded values are `<reviewed-head-sha>` (the PR's `headRefOid`) and `<release-tip>` (`origin/<release>`). If `<staging>` moves, record both again and repeat from the `gh pr checks` line; a push to `<staging>` also voids an earlier approval (`dismiss_stale_reviews_on_push`), so the approval must be given on the head that is recorded and merged. Run right after the PR is opened, `gh pr checks` can print `no checks reported` and exit 1 before GitHub has registered the checks. The release PR into `<release>` always runs the `Tests` workflow (`.github/workflows/test.yml:3-7`), so repeat the command until it lists at least one check, and do not apply the no-checks rule of Step 5 here.
+The two recorded values are `<reviewed-head-sha>` (the PR's `headRefOid`) and `<release-tip>` (`origin/<release>`). If `<staging>` moves, record both again and repeat from the `gh pr checks` line; a push to `<staging>` also voids an earlier approval (`dismiss_stale_reviews_on_push`), so the approval must be given on the head that is recorded and merged. Run right after the PR is opened, `gh pr checks` can print `no checks reported` and exit 1 before GitHub has registered the checks. The release PR into `<release>` always runs the `Tests` workflow (`.github/workflows/test.yml:3-7`), so repeat the command until it lists at least one check.
 
 Read the merge setting and the review state, then merge:
 
@@ -244,7 +244,7 @@ gh pr view <m> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateSt
 gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>
 ```
 
-Stop at the first failure, with one exception: `gh pr checks` exits with a nonzero status and prints "no checks reported" when the PR has no checks. Record that and go on. Both checks come before the merge, because the merge command does not wait for a check and `<development>`'s ruleset does not require one. The merge-back PR needs the same review as the release PR: the `gh pr view ... reviewDecision,mergeStateStatus` line just before the merge must print `reviewDecision` `APPROVED` for the recorded `<head-sha>` (a push voids an approval) and a `mergeStateStatus` other than `BLOCKED`; on `REVIEW_REQUIRED` do not merge: the owner merges by hand in GitHub and the skill goes on after it (the command-line `--admin` merge stays the release owner's alone, under the conditions of Step 4). The first `gh pr view` line prints `<head-sha>`, the head the checks run on, and the merge line pins it with `--match-head-commit`, so GitHub refuses the merge if `<release>` has moved since. If it refuses, start again from the `gh pr view` line. A merge-back that carries content is expected when a fix PR went into `<staging>` after the first test: it brings those commits into `<development>`. If a check fails or the PR conflicts, do not merge: take it to the release owner. After the merge, fetch again and check that the first proof exits 0. The same ancestry fact, `git merge-base --is-ancestor origin/<release> origin/<development>`, is the precondition of the next release (the Step 2 precondition).
+Stop at the first failure. "no checks reported" is not a pass: `<development>` requires `Evidence guard`, so when `gh pr checks` prints it, repeat the command until it lists that check. Both checks come before the merge, because the merge command does not wait for a check. The merge-back PR needs the same review as the release PR: the `gh pr view ... reviewDecision,mergeStateStatus` line just before the merge must print `reviewDecision` `APPROVED` for the recorded `<head-sha>` (a push voids an approval) and a `mergeStateStatus` other than `BLOCKED`; on `REVIEW_REQUIRED` do not merge: the owner merges by hand in GitHub and the skill goes on after it (the command-line `--admin` merge stays the release owner's alone, under the conditions of Step 4). The first `gh pr view` line prints `<head-sha>`, the head the checks run on, and the merge line pins it with `--match-head-commit`, so GitHub refuses the merge if `<release>` has moved since. If it refuses, start again from the `gh pr view` line. A merge-back that carries content is expected when a fix PR went into `<staging>` after the first test: it brings those commits into `<development>`. If a check fails or the PR conflicts, do not merge: take it to the release owner. After the merge, fetch again and check that the first proof exits 0. The same ancestry fact, `git merge-base --is-ancestor origin/<release> origin/<development>`, is the precondition of the next release (the Step 2 precondition).
 
 ## Step 6: Post-release follow-through
 

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
