# Round 2 (rebuttal), V3 goes third and last

I read round2-V2.md and round2-V1.md. No new repo reads this round; I rely on what I re-read in Round 1.

## P-A scan scope: ACCEPT
Same scope I moved to in Round 1: no `tests/`, no `plugins/` (both byte-pinned or self-failing), per-file counts plus the stale-row check, about 35 rows.
Reason: counts still catch a listed file gaining a new typed name, which a path list cannot.

## P-B workflows covers, rulesets equals, floors covers: ACCEPT
V2's reason is better than mine in Round 1: the rename PR is filtered by its old base branch, so a new-name-only list would run no CI on it. That is a case where covers wins for workflows.
Rulesets never trigger CI and change in one commit, so equals is right there. The cleanup PR that drops old names is named as a follow-up.

## P-C reference page: ACCEPT
The conf file with its header comment is the page; no table, no generator, one pointer line plus the rename steps in `branch-protection.md`. My table was a second copy of the names.
Tell Clay plainly that this changes the brief's word "generated" on purpose.

## P-D three PRs in order 1a, 1b, 1c: ACCEPT
1c owns the version bump and sha re-pin, and a person creates `staging` only after 1c merged and `superclaude install` ran. One issue, three PRs, as in my Round 1 verdict.
Reason: the order cannot change protection while `staging` does not exist, so the smaller mechanical PR goes first.

## P-E pr-submit default base: ACCEPT, my read contract fits
File absent: the repo default branch, no error. File present but no `daily` key, a duplicate key or a bad value: stop with one line naming the file and key. That is the same split as my table (missing is a state, malformed is an error).
Caveat for the slice 3 author: `git config -f` takes the last of two duplicate keys silently, so the CI shape test, not the command text, is what catches a duplicate. Noted, with the correction that `origin/HEAD` points to master here, so this fixes today's behaviour rather than keeping it.

## P-F the no-file sentence: ACCEPT V2's sentence with V1's parenthesis
Nothing to add. The exact text is: V2's sentence, with "when the file does not exist (a file with no `daily` key is an error)" after pr-submit's `--base`.

## Which of my ideas must survive
1. Resolve at call time, not import time (`config.py:259` uses the constant as a default argument, so an import-time read breaks every import in any folder). Yes, with the version bump and sha re-pin, which `test_install_hooks.py:1155-1156` already forces on any hook edit.
2. Yes to your second one, as you guessed.
3. I would fight for one more: the floor-pin test plus its twin. T2 fails when a role value is missing from a hook floor, and T4 proves a temp repo with no file still refuses a governed push to `main`, `master`, `integration` and `staging`. Without them "the hooks do not read the file" has no fail-closed proof. I would not fight for the 10-case read-contract table; five cases (missing, no section, duplicate, bad value, no `staging`) are enough.
