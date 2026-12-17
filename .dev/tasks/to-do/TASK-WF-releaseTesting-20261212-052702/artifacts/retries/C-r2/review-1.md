# Review of c-r2 diff (e2e-install.sh source decision)

Reviewer: independent, read-only. Diff: /tmp/rt-diffs/c-r2.diff. Worktree: release-testing-skill, branch clayphi/issue-1267-steps.

## Verdict: PASS (no blocking finding)

Two Medium findings and five Notes. The source decision is right for a branch head, a tag, an annotated tag and an unreachable origin. The timeout works. The fallback cannot reach outside the scenario root. U3 behaves as before.

## What I ran

- `bash -n docs/testing/release/e2e-install.sh`: OK.
- `uv run pytest` on test_release_testing_e2e_install.py, test_release_testing_coverage.py and test_release_testing_baselines.py: 113 passed.
- `ruff check` and `ruff format --check` on the test file: both clean.
- Real `git ls-remote` output shapes: a throwaway bare repo in my own mktemp dir, used as a `file://` origin. I extracted the script's own `origin_refs`, `ref_lists` and `decide_source` with sed and ran them unchanged against it.
- Hang and large-list cases: a shim `git` in the scenario `shims` dir that hangs, and one that prints 300000 refs.
- Mutations on copies in my own mktemp dir (results below).
- Hard-rule greps on the added lines of the diff.
- The worktree is unchanged by me: `git status` shows only the four files that were already modified. My temp dirs are removed. I left two tiny marker files, /tmp/rt-review-c2.mutdir and /tmp/rt-review-c2.expdir, which are not in a mktemp dir.

## (1) Source decision: correct

Real output of `git ls-remote <origin>` (no pattern) for my test origin has branch heads, a lightweight tag, an annotated tag with its peeled line, and a pull ref:

```
<C3>  refs/heads/main2
<C3>  refs/heads/side
<C3>  refs/pull/5/head
<tagobj>  refs/tags/annot
<C1>  refs/tags/annot^{}
<C2>  refs/tags/light
```

`decide_source` read these as follows.

| Case | Result |
|---|---|
| Branch head | `SOURCE: git-url` |
| Lightweight tag target | `SOURCE: git-url` |
| Annotated tag target (peeled `^{}` line, column 1) | `SOURCE: git-url`. `resolve` uses `^{commit}`, so the script holds the commit sha and matches the peeled line. |
| Commit that is only an ancestor of a tip | `SOURCE: local-archive (origin lists no ref at commit ...)` |
| Unpushed commit | local-archive, same reason |
| Candidate tip plus baseline tag | git-url |
| Candidate tip plus ancestor-only baseline | local-archive for the whole run |
| Unreachable origin (exit 128) | local-archive, "origin cannot be read without a credential" |
| Empty origin | local-archive |
| 12-character prefix of a listed sha | no match (the compare is an exact column-1 compare) |

- **Pipe safety.** `ref_lists` is `printf '%s\n' "$1" | awk ... END {exit !f}`. awk reads the whole input, so there is no early exit and no SIGPIPE hazard under `set -o pipefail`. With 300000 refs the decision took 0.75 s and was correct. The substitution `refs=$(origin_refs ...)` captures everything. The quoting is fine: `awk -v s=` with a hex sha, and `"$c"` quoted.
- **Hang.** With a shim `git` that sleeps 60 s and leaves a background child holding stdout, I used a copy of the function with `timeout 2`. The call returned in 2 s, the child was killed (0 left over), and the result was the local-archive fallback. `timeout` exits 124, which makes `refs=$(...)` fail, which takes the fallback branch. The branch is right, but the reason text says "cannot be read without a credential" even for a timeout (cosmetic).
- **Prompts.** `env -i` clears GIT_ASKPASS, SSH_ASKPASS, DISPLAY, SSH_AUTH_SOCK and the credential variables. `GIT_TERMINAL_PROMPT=0` is set and `timeout 30` bounds the call. I see no way to hang beyond 30 s.
- **Ancestor-only commit takes the archive path: acceptable, and the README is true.** The README says "takes the archive path too, which installs the same code", which matches the code. See Note 1.

## (2) Archive fallback

- **U3 is unchanged.** `u3_export() { export_commit "$COMMIT" "$1/clone"; }` expands to `mkdir -p "$1/clone" && git archive "$COMMIT" | tar -x -C "$1/clone"`, which is exactly the old body. The failure name `act_u3_export` is unchanged. No existing test runs U3's real path (before or after this change), so that is unchanged coverage.
- **Flags and path.** The old git-URL call used only `--force` for an upgrade (no `--python`, no `--pip-args`). The directory call keeps `--force` through the same `f` array.
  - `pkg=$1/pkg-<12 hex>` starts with `/tmp/rt-install.XXXXXXXX/<scenario>/`, so it is absolute. It has no spaces and cannot start with a dash, and it is quoted.
  - For the same commit as both baseline and candidate the folder is the same and `tar -x` overwrites it, which is harmless.
- **Cleanup.** The folder is inside the scenario dir, which is inside ROOT. `cleanup_root` is unchanged: it checks the `/tmp/rt-install.????????` pattern, `-d`, not a link, `-O`, then `chmod -R` and `rm -rf -- "$ROOT"`. A failed export is tracked as `act_export_commit` (pipefail covers the pipeline). A4 keeps ROOT as before.
- **.gitattributes and submodules.**
  - No `.gitattributes` is tracked anywhere. There is no info/attributes file and no `core.attributesFile`, so `export-ignore` cannot drop files.
  - `.vendor/anthropic-skills` is a submodule (gitlink). `git archive` leaves an empty folder for it. The wheel config includes only `src/**` and `plugins/**`, so the package does not need it, but I could not prove that with a real build (no network).
- **Version source.** pyproject.toml has a static `version = "6.1.0"` with hatchling. It has no scm or VCS plugin and no build hook, so a missing `.git` in the archive does not change the build metadata. This was not proven by a real install.

## (3) Security: no issue found

- `origin_refs` runs under `env -i` with `HOME=<scenario>/home`, `GIT_TERMINAL_PROMPT=0` and a fixed PATH. It adds no GH_TOKEN or ANTHROPIC_API_KEY, even in A4. The test stub logs `GH_TOKEN=unset` for the call. My mutation that adds a token to the call was caught.
- The archive install goes through the same `run` as before: `env -i`, with the A4 injection only in `run`'s own `extra`. Nothing new reads a credential or prints one. The `SOURCE:` line prints no URL, only a commit prefix. `$HTTPS` has the user info stripped by `norm_url`.
- The real-HOME proof covers the new calls: ls-remote uses the scenario HOME and git archive writes only under ROOT. `git archive | tar` runs in the script's own environment (not `env -i`), as U3's export did before, and is read-only on the repo.
- **Git config isolation.** Isolated:
  - the global config (HOME is the empty scenario home);
  - XDG config;
  - every GIT_* variable (cleared by `env -i`);
  - ssh agent and askpass.

  Not isolated: the system config `/etc/gitconfig` (`GIT_CONFIG_NOSYSTEM` is not set). Here it holds only an lfs filter. A system `url.insteadOf` or credential helper would apply equally to ls-remote and to pip's clone, so both see the same thing. Note 3 covers it.

## (4) Tests

- **Existing assertions:** none weakened. The diff only adds entries to the two contract lists, a `/*)` branch to the pipx stub, a stub `git` and new tests.
- **Mutations** (each on a copy; 53 tests in the e2e file, run with `-x`):

| Mutation | Result |
|---|---|
| none (baseline copy) | 53 passed |
| ref check always true (the "unpublished" case never falls back) | FAILED (`test_an_origin_that_cannot_serve...[unpublished]`) |
| unreadable origin never takes the fallback reason | FAILED (`test_u1_real_path_is_green...`) |
| `decide_source` always returns git-url | FAILED (`test_dry_run_leaves_the_source_to_run_time...`) |
| archive pipx call run as `env GH_TOKEN=<real> pipx install` | FAILED, but only because `run` echoes the command line and "Zx9" appears in the output (incidental) |
| ls-remote forwards GH_TOKEN | FAILED (`test_a_reachable_origin_installs_from_the_git_url`) |
| archive folder outside the scenario root | FAILED (path assertion) |
| remove `timeout 30` | not caught (53 passed): Medium 2 |
| silent GH_TOKEN forward only to the archive-mode `pipx` call, from inside `run` | not caught (53 passed): Medium 2 |

## (5) Hard rules on added lines: all clear

- No em or en dash, and no non-ASCII character.
- No tag literal or version number in a code line. The existing no-tag-literal test passes.
- No branch name typed in the script or in the .md text. The existing branch-name test passes.
- No `src/superclaude` path in the .md text. The script line that has one is the pre-existing count read.
- No `gh` line added.

## Findings

### Medium 1: the archive export is 1.4 GB per install

`git archive "$commit"` exports the whole tree. Of 1.22 GB tracked, `.dev/` holds nearly all of it; src is 12 MB. I measured 10 s and 1.4 GB per export on this machine.

- U2, A1 and A3 install twice or more, and A2 installs three times (baseline, candidate, and the fresh malformed-settings install).
- A2 therefore writes about 4 GB under /tmp, which may be tmpfs on another machine.
- A4's leak scan then greps all of it. It took 0.9 s here, which is fine.
- It works, but it is slow and heavy. Suggested fix: give the install export a pathspec of what the build reads, for example `git archive "$1" -- src plugins pyproject.toml README.md LICENSE`, and keep U3's full export as it is. Re-check that the wheel still builds from it.

### Medium 2: two properties the tests do not pin

- **Credential to the pipx call.** The new test comment says "no credential reached the ls-remote or the install". The stub `pipx` does not record its environment, so the install half is not enforced. A silent GH_TOKEN forward to the archive-mode pipx call passes all 53 tests. The code is correct today because `run` is the only path and it uses `env -i`. A cheap fix: have the stub pipx append `${GH_TOKEN-unset}` to a log and assert `unset`.
- **Timeout and exit 124.** Removing `timeout 30` changes no test result. The hang guard rests on code reading plus my manual run. A cheap fix is one assertion that the script text has `timeout 30 git ls-remote`, or a stub ls-remote that sleeps with the timeout shortened.

### Note 1: pull refs and ancestor commits

The comment says a commit that is a ref target "is one that pip's clone of the same URL receives". A plain clone does not fetch `refs/pull/*`. From memory (not run here), pip's git backend falls back to `git fetch <url> <sha>` when the sha is missing after the clone, which GitHub allows for reachable commits. So an ancestor-only commit would probably also work through the URL, and the archive path is the conservative choice. This is not a bug.

### Note 2: README wording

"It never forwards a credential to either path" is true for the real credential. In A4 the archive-mode `pipx install` still receives the two fake values, as the git-URL install did, which is the intended A4 injection. Consider saying "no real credential".

### Note 3: the `timeout` lookup

`timeout` is found through the `env -i` PATH (`/usr/bin:/bin` plus shims), while the tool check uses the caller's PATH. If `timeout` lives only elsewhere, `env` exits 127 and the script silently takes the archive path with the credential reason.

### Note 4: fallback reason text

A timeout (exit 124) and a missing `timeout` (127) are reported as "origin cannot be read without a credential". The decision is still safe.

### Note 5: not proven by a real build

No real `pipx install` of a directory was run (no network, by the brief). The directory install, the empty submodule folder and the static version were checked by reading pyproject.toml, not by building.
