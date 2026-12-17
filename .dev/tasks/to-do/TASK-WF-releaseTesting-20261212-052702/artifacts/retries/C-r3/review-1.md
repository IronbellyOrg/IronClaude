# c-r3 review: origin_refs run outside the checkout (issue 1267, review round 3)

Verdict: PASS (no blocking finding)

Reviewed: /tmp/rt-diffs/c-r3.diff against the worktree /home/coder/workspaces/worktrees/IronClaude/release-testing-skill. Nothing in the worktree was edited, staged or committed. Scratch work: /tmp/rt-c-r3-rev.Znx171XW (my own mktemp directory, kept).

## 1. Is the finding fixed: yes

Setup: a throwaway repository whose `.git/config` holds `http.https://example.invalid/.extraheader = AUTHORIZATION: x` and `url.https://rewritten.invalid/.insteadOf`. The stand-in `git` printed `git config --show-origin --list`, the GIT_* environment and the cwd. Git 2.47.3.

| Case | cwd git saw | Config visible |
|---|---|---|
| Old function, called from inside the repo | the repo | `.git/config` (extraheader and insteadOf both listed) AND `/etc/gitconfig` (lfs filters, `gh auth git-credential` helper for github.com) |
| New function, called from inside the repo | the scenario dir | nothing at all |
| New function, called from `/` | the scenario dir | nothing at all |

- `GIT_CONFIG_NOSYSTEM=1` is honoured by this git: `/etc/gitconfig` (root-owned, present here, holds a gh credential helper) disappears from the list.
- Environment that reached git in the new form: only `GIT_TERMINAL_PROMPT=0` and `GIT_CONFIG_NOSYSTEM=1`. `env -i` clears GIT_DIR, GIT_CONFIG_*, GIT_ALTERNATE_*, GIT_SSH_COMMAND and the rest. Nothing slips through.
- The other config scopes are empty: HOME is `$1/home` (empty, so no `~/.gitconfig`, no `~/.config/git/config`), and GIT_CONFIG_GLOBAL is unset.
- Note only: git discovers a repository by walking up from the cwd. The scenario dirs sit in `/tmp/rt-install.XXXXXXXX/<scenario>`, so this matters only if `/tmp` or `/` were themselves a repository. `GIT_CEILING_DIRECTORIES=/tmp` would close that; not needed for the finding.

## 2. cd target and failure paths: fine

- `$1` is the scenario dir (`$ROOT/u1` and so on). `decide_source` runs from `install_from`, which runs after `mkenv`/`_mkenv` (`mkdir -p "$E/home" "$E/shims"`), so the dir, `$1/home` and `$1/shims` exist at the call. `ROOT` is `mktemp -d /tmp/rt-install.XXXXXXXX`.
- The script runs `set -u -o pipefail`, not `set -e`. If `cd` fails, the subshell returns 1 (`cd ... && env ...`), `if ! refs=$(origin_refs "$1")` is true, and the source becomes local-archive. A missing dir therefore fails safe toward the credential-free archive path; it never silently picks git-url. I ran it with a missing dir: the `cd` error shows on stderr (the `2>/dev/null` covers only the git command), rc=1, local-archive path.
- Low note: in that case the recorded reason reads "origin cannot be read without a credential", which would be misleading, but the case cannot occur once `mkenv` has succeeded.
- ls-remote exit 128 and a timeout (tested with `timeout 1` and a sleeping stand-in) both give a nonzero status out of the subshell and take the local-archive path. Same mapping as before.

## 3. Tests

- `bash -n docs/testing/release/e2e-install.sh`: OK.
- `uv run pytest` on test_release_testing_e2e_install.py, test_release_testing_coverage.py, test_release_testing_baselines.py: 113 passed.
- `ruff check` on the test file: all checks passed. `ruff format --check`: already formatted.
- Would the new assertions fail on the pre-fix script: yes. I put `git show HEAD:docs/testing/release/e2e-install.sh` in my own mktemp copy and ran a copy of the test with `SCRIPT` pointed at it. `test_a_reachable_origin_installs_from_the_git_url` failed at `assert "NOSYSTEM=1" in calls[0]`, with `NOSYSTEM=unset CWD=.../clone` in the logged line. The CWD assertions would also fail there (cwd was the clone, not `root/u1`).
- The stand-in `git -C "{repo}" rev-list --all` change is needed: the stand-in now runs from the scenario dir, so a bare `rev-list` would no longer see the clone. The `repo` fixture dependency added to `stub_bin` causes no failures.

## 4. Hard rules on the added lines

- No em dash, no en dash, no non-ASCII (grep over the added lines found none).
- No tag literal outside comments. No new `gh` line (A6 baseline unaffected; the baselines test passes).
- Branch name: no added line types a branch name in the script. The test stand-in still prints `refs/heads/dev` on a line that was edited (only `-C "{repo}"` was added); that literal is old and is a fixture ref name, not a project branch selection, so I do not count it. Note only.

## Findings

- Blocking: none.
- Medium: none.
- Note 1: a `cd` failure would be reported under the reason "origin cannot be read without a credential". Cosmetic and unreachable after `mkenv`.
- Note 2: repository discovery above `/tmp` is possible only if `/tmp` is itself a git repository; `GIT_CEILING_DIRECTORIES` would remove that. Optional.
- Note 3: with the system config now excluded, a machine whose only way to read a private origin was the system credential helper takes the local-archive path, which is the intended credential-free behaviour.

Verdict: PASS
