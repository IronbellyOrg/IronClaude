# Coordinator findings on the issue 1622 plan (not approved yet)

Plan: `.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-214955/TASK-WF-remediationSourc-20261222-214955.md`, sha256 a13fce797c64... Everything except Task 8 is accepted as written. Two blocking findings on Task 8, both observed on 2026-12-22, read-only.

## C1 (blocking): every governed first push in a private repository would be refused

The hook runs git with `GIT_CONFIG_NOSYSTEM=1`. In our workspaces the GitHub login helper is set only in `/etc/gitconfig` (`credential.https://github.com.helper = !/usr/bin/gh auth git-credential`), so `ls-remote` cannot log in. Run with the hook's own environment (`env -i HOME=... PATH=/usr/bin:/bin LC_ALL=C GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 GIT_NO_LAZY_FETCH=1`):

| Remote | Visibility | Result |
|---|---|---|
| IronbellyOrg/IronClaude | public | rc 0, 1435 refs |
| IronbellyOrg/Coder | private | rc 128, `could not read Username for 'https://github.com': terminal prompts disabled` |
| IronbellyOrg/IronFlow | private | rc 128, same text |
| IronbellyOrg/Coder with the helper below | private | rc 0, 862 refs |

The plan lists this as a residual. It is not one: the hook is installed in those clones too, and it would stop every worker's first push there.

Change: on the `ls-remote` call only, add `-c 'credential.https://github.com.helper=!/usr/bin/gh auth git-credential'`. It is a fixed path and a fixed host. Update the header comment (git may run gh for the login on that one call). Keep the residual only for hosts other than github.com. Add a test that the recorded `ls-remote` call carries exactly this option and that no other git call does.

## C2 (blocking): the lookup can be sent to another repository by git's address rewriting

`git ls-remote <url>` applies `url.<other>.insteadOf` from `.git/config`, which the worker can write. Observed: `git -c url./tmp/fake.insteadOf=https://github.com/x ls-remote --get-url https://github.com/x/y` prints `/tmp/fake/y`. By git's documented rules a push address made by `pushInsteadOf` is not rewritten again, so the push can go to the real remote while the lookup reads a fake one (this second half is inferred, not run). That brings the forged-ref bypass (F2) back.

Change: before `ls-remote`, run `l2_git ls-remote --get-url -- "$url"` (it makes no network call) and refuse with `L2-PATHS-UNKNOWN` when the status is not 0 or the printed address differs from `$url`. Add a failing-first test: a fake bare repository that holds the leak, `url.<fake>.insteadOf=<real>`, and the push reaching the real one through `pushInsteadOf`. If git refuses that shape, record what was observed and keep the equality check with a direct test. Count `ls-remote` calls in the existing test so that `--get-url` is not counted as the lookup.

## Next

Amend Task 8, the header text, the CHANGELOG residuals in Task 10 and the constraint line about credentials. Then run the one review that is left (review 4 of 4, scoped to the changed lines plus C1 and C2) and give the new plan hash.
