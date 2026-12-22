review: 3 of 4

# Re-review of the revised local rehearsal plan (issue 1476), saved from the reviewer's reply

Candidate: `.dev/tasks/to-do/TASK-WF-localRehearsalPl-20261221-235118/TASK-WF-localRehearsalPl-20261221-235118.md`. Baseline: `.dev/tasks/archive/TASK-WF-localRehearsalPl-20261221-234629/TASK-WF-localRehearsalPl-20261221-234629.md`. Prior report: `.dev/reflect/pre-localRehearsalPl-20261221234259/re-review-1/REPORT.md`. The changed lines (candidate lines 6, 39 and 42) are in `diff-w.txt` next to this file.

**Verdict: PASS, with notes.** The only earlier blocking finding, G1, is fixed (the bounded wait run prints `CHECK origin pass` and no `CHECK wait` line: `src/superclaude/skills/sc-release-protocol/scripts/release.sh:1147-1155`, `:158`, `:683`, `:690`, `:704`; pinned by `tests/skills/test_release_protocol.py:670`). Task 3 (candidate lines 50 and 55) is consistent with the change. No new blocking finding.

## Prior blocking finding G1: resolved

## Findings

Medium: H1 (origin=changed, refs G1). The reused thin `git` wrapper answers only the plain `remote get-url origin` call with the acme stand-in URL (`tests/skills/release_testing_fakes.py:41-42`, `:153-160`, `:490`) and lets `get-url --push` fall through to real git (`:180`), so `release.sh` stops with `CHECK origin stop code=ORIGIN` (`release.sh:142-149`, `:112-119`) unless the driver fakes both URLs as the fork URL, as `tests/skills/test_release_protocol.py:62-80` does. Suggested wording: the driver fakes both the fetch and the push URL of origin as the fork URL, so pushes still go to the local bare origin. Risk: a real push URL set to the fork would send `promote.sh`'s `git push origin` (`src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:422`) to the real fork.

Note: H2 (origin=changed). The line 42 note passes for a run that stopped at the origin or roles check (no `CHECK wait` line either, exit 1 at once). Suggested wording: a note that the bounded run printed `CHECK origin pass` as its only CHECK line and that `timeout` ended it with exit 124.

## Follow-up candidates

H1 (Medium), H2 (Note), the earlier G2 (Medium: no `gh pr view` rule makes `branch-landed.sh` give `UNKNOWN reason=gh_failed`, `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:110-121`) and M-03 (Medium: the scratch HOME has no `branch-landed.sh`, so the wait prints `CHECK wait fail why=wait_unreadable ... reason=missing_script`, `release.sh:677-678`; `tests/skills/test_release_protocol.py:3171-3172` plants a stub copy first).

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "G1", "status": "resolved"}
{"id": "H1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "It prints `CHECK origin pass` and no `CHECK wait` line then", "refs": ["G1"], "claim": "The reused thin git wrapper answers only the plain get-url origin call with the acme stand-in URL and lets get-url --push fall through to the local bare path, so release.sh stops with CHECK origin stop code=ORIGIN instead of printing CHECK origin pass unless the driver fakes both URLs as the fork."}
{"id": "H2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a note that the bounded `wait` run printed no `CHECK wait` line, so it was still waiting", "refs": ["G1"], "claim": "A run that stopped at the origin or roles check also prints no CHECK wait line and exits 1 at once, so the criterion passes with a false still-waiting note unless it also requires CHECK origin pass and the timeout exit code 124."}
```
