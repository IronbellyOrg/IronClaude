# Sysop E2E Test Guide: `/sc:post-release` helper `resolve.py` (`v6.4.0`)

Anchor: v6.4.0 (tag `f06c16c61`)

- **Capability:** `resolve.py` is the helper script of the `/sc:post-release` skill (new in 6.4.0). It answers the git and file questions the skill text used to describe by hand, and prints exactly one line per call: `RESOLVE <subcommand> <WORD> key=value ...`. The run reads the word and acts on it; it never re-derives it. Five subcommands: `tag <version>` (is the local tag the one published on `origin`), `lineage <version> [--refresh]` (is the tag on the default branch, read live from `origin`), `baseline <version> [--output <dir>] [--also <dir>]... [--default-branch <name>]` (which earlier release manifest this run builds on), `stub <version> --dir <dir> --templates <dir>` (create the two output files as `incomplete`), `finish <version> --dir <dir> --lineage passed|failed|unverified` (mark them `complete`).
- **Audience:** system operator (the person who runs `/sc:post-release` after a release is tagged, and who debugs a run that stopped on a `RESOLVE` word).
- **Supersedes:** nothing. This is a new guide. The release catalogue row for the post-release skill (`docs/testing/release/G06-pr-git-closeout.md:106-121`) only checks that the skill, the command and the two templates exist; this guide does not repeat that.
- **Gate:** the command `/sc:post-release` is run by a person (no `--unattended`). The helper itself has no role check. Its write limits are the gate: `tag` and `baseline` write nothing; `lineage` writes only remote-tracking refs and, when the tag is not local yet, that one tag, fetched without force; `stub` and `finish` write only the two output files and their `.new` pair in `--dir`, each through a new randomly named temporary file, and refuse (`output-symlink`) a `--dir` reached through a symlink or an output file that is one; a finished manifest is never overwritten, and nothing is deleted (`src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:1-30`).
- **Source of truth:** `src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py` (the whole file, 665 lines); the calling text in `SKILL.md` lines 86, 104, 121, 131, 173 and 252; real command output at the tag.
- **Est. time:** 25 minutes plain-host.

## Which steps need what

Steps 1 to 9 are plain-host. They run the script with `uv` in a throwaway HOME. Steps 2 to 8 build their own throwaway `origin` (a bare repository in `/tmp`) and a clone, so every word of the helper can be produced and checked offline, with no GitHub and nothing in the real repository touched. Step 9 runs `tag` and `baseline` in the checkout under test; `tag` and `baseline` write nothing, but they ask the real `origin` about the tag, so the answer depends on whether `origin` can be reached from the host. `lineage` is deliberately not run in the real checkout, because it fetches into it. Step 10 is the real command and is marked `UNVERIFIED (not run: needs a Claude session and GitHub)`.

## Preconditions

- `superclaude --version` prints `SuperClaude, version 6.4.0`; `uv`, `git`, `jq`, `timeout`.
- Run from the repository checkout at the tag (the script path and the templates are read from it). Installed, the script is `~/.claude/skills/sc-post-release-protocol/scripts/resolve.py` and the templates `~/.claude/skills/sc-post-release-protocol/templates`.
- **Privilege/gate satisfied:** none for steps 1 to 8. Step 9 needs a checkout with an `origin` remote. Step 10 needs a Claude session and a tagged release.
- **Safety.** Every call runs under `env -i` with a throwaway `HOME` and a `PATH` that holds only `uv` and `git`. Never `export HOME`. `UV_PYTHON_INSTALL_DIR` is passed only so `uv` can find the host's Python (read only). The only deletion is a guarded `rm -rf` of the throwaway folder at the end.

## What you're verifying

- Every `tag` word (`TAG_OK`, `TAG_MISSING`, `TAG_LOCAL_ONLY`, `TAG_ORIGIN_ONLY`, `TAG_DIFFERS`, `TAG_BAD_NAME`, `TAG_LOCAL_UNVERIFIED`, `TAG_UNREACHABLE`) is printed in exactly the situation that defines it, and a tag is never moved or deleted.
- `lineage` says `PASSED`, `FAILED` or `UNVERIFIED` correctly and writes only what it says.
- `baseline` picks the highest earlier complete manifest, and counts the ones it skipped and why.
- `stub` and `finish` write only the two files, mark them in the right order, never overwrite a finished manifest, and refuse a symlinked folder.
- A wrong call is a usage error: one line on standard error and exit 2.

---

## Steps

### Step 1: set up the throwaway folder and the helper call

**Do:** from the repository checkout:

```bash
T=$(mktemp -d /tmp/e20.XXXXXX) && echo "T=$T"
case "$T" in /tmp/e20.*) ;; *) echo "T not under /tmp"; false ;; esac
mkdir -p "$T/home" "$T/bin"
ln -s "$(command -v uv)" "$T/bin/uv"; ln -s "$(command -v git)" "$T/bin/git"
PYDIR=${UV_PYTHON_INSTALL_DIR:-$HOME/.local/share/uv/python}
REPO=$PWD
R="$REPO/src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py"
TPL="$REPO/src/superclaude/skills/sc-post-release-protocol/templates"
test -f "$R" && test -f "$TPL/post-release-manifest.json" && echo "helper and templates found"
g() { env -i HOME="$T/home" PATH="$T/bin" GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid git "$@"; }
rs() { (cd "${CO:-$T/work}" && timeout 90 env -i HOME="$T/home" PATH="$T/bin" UV_PYTHON_INSTALL_DIR="$PYDIR" uv run --offline --no-project python "$R" "$@"); }
```

**Expected result:** `T=/tmp/e20.<random>` and `helper and templates found`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 2: build a throwaway `origin` with tags in every state

**Do:**

```bash
g init -q --bare -b main "$T/origin.git"
g init -q -b main "$T/work"
cd "$T/work"
echo a > f; g add f; g commit -qm A; A=$(g rev-parse HEAD)
g remote add origin "$T/origin.git"
g tag v1.0.0
echo b > f; g commit -qam B; B=$(g rev-parse HEAD)
g push -q origin main v1.0.0
g tag v4.0.0 "$A"                          # local v4.0.0 at A ...
g push -q origin "$B:refs/tags/v4.0.0"     # ... origin v4.0.0 at B: they differ
g tag v3.0.0                               # local only
g tag v2.0.0-rc.1; g push -q origin v2.0.0-rc.1   # a similar name for v2.0.0
g tag v6.0.0 "$B"; g push -q origin v6.0.0; g tag -d v6.0.0 >/dev/null   # origin only
g checkout -q -b side; echo c > f; g commit -qam C; g tag v7.0.0; g push -q origin side v7.0.0
g checkout -q main
cd "$T"
g clone -q "$T/origin.git" "$T/work2"; g -C "$T/work2" remote set-url origin /nonexistent/origin.git   # an unreachable origin
```

**Expected result:** no output (all commands are quiet). `git -C "$T/work" tag -l` lists `v1.0.0 v2.0.0-rc.1 v3.0.0 v4.0.0 v7.0.0`, and `git -C "$T/origin.git" tag -l` lists `v1.0.0 v2.0.0-rc.1 v4.0.0 v6.0.0 v7.0.0`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 3: usage errors

**Do:**

```bash
rs; echo "exit=$?"
rs nope; echo "exit=$?"
rs tag; echo "exit=$?"
rs tag a b; echo "exit=$?"
rs lineage; echo "exit=$?"
rs baseline; echo "exit=$?"
rs baseline v1 --nope; echo "exit=$?"
rs baseline v1 v2; echo "exit=$?"
```

**Expected result:** (real run; `entry`, `usage`, `resolve.py:658-661`) every call prints one line to standard error and exits 2: `usage error: one of: tag, lineage, baseline, stub, finish` (first two), `usage error: tag <version>` (third and fourth), `usage error: lineage <version> [--refresh]`, and `usage error: baseline <version> [--output <dir>] [--also <dir>]... [--default-branch <name>]` (last three).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 4: `tag`, every word

**Do:**

```bash
for v in v1.0.0 v2.0.0 v3.0.0 v4.0.0 v6.0.0 v9.9.9 'v1..0'; do rs tag "$v"; done
CO=$T/work2 rs tag v1.0.0
CO=$T/work2 rs tag v9.9.9
```

**Expected result:** (real run; `tag_state`, `resolve.py:121-146`; the commit ids differ per run, here written `<A>` for the first commit and `<B>` for the second; `v3.0.0` and `v6.0.0` point at `<B>`; `v1.0.0` at `<A>`)

```text
RESOLVE tag TAG_OK version=v1.0.0 local_commit=<A> origin_commit=<A>
RESOLVE tag TAG_MISSING version=v2.0.0 local_commit=- origin_commit=- similar=v2.0.0-rc.1
RESOLVE tag TAG_LOCAL_ONLY version=v3.0.0 local_commit=<B> origin_commit=-
RESOLVE tag TAG_DIFFERS version=v4.0.0 local_commit=<A> origin_commit=<B>
RESOLVE tag TAG_ORIGIN_ONLY version=v6.0.0 local_commit=- origin_commit=<B>
RESOLVE tag TAG_MISSING version=v9.9.9 local_commit=- origin_commit=-
RESOLVE tag TAG_BAD_NAME version=v1..0
RESOLVE tag TAG_LOCAL_UNVERIFIED version=v1.0.0 local_commit=<A> origin_commit=unreachable
RESOLVE tag TAG_UNREACHABLE version=v9.9.9 local_commit=- origin_commit=unreachable
```

Each call exits 0 (a decided outcome is not an error). `similar=` lists longer tag names that start with the version, never the tag itself (`_similar`, `:101-118`), at most 10. The tag name is matched exactly, leading `v` included.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 5: `lineage`

**Do:**

```bash
for v in v1.0.0 v7.0.0 v6.0.0 v3.0.0 v9.9.9; do rs lineage "$v"; echo "exit=$?"; done
rs lineage v1.0.0 --refresh
CO=$T/work2 rs lineage v1.0.0
g -C "$T/work" tag -l | tr '\n' ' '; echo
```

**Expected result:** (real run; `cmd_lineage`, `resolve.py:196-274`)

- `v1.0.0`: `RESOLVE lineage PASSED default_branch=main source=live fetch=ok tag_commit=<A>`.
- `v7.0.0` (on a side branch only): `RESOLVE lineage FAILED default_branch=main source=live fetch=ok tag_commit=<C> refresh=ok contains=origin/side truncated=no`: a failure also refreshes every remote branch and names the branches that hold the tag.
- `v6.0.0` (origin only): `RESOLVE lineage PASSED default_branch=main source=live fetch=ok tag_commit=<B>`; the helper fetched that one tag into the local clone (no force, no `--tags`).
- `v3.0.0` and `v9.9.9`: the helper stops on the tag word and does nothing else: `RESOLVE lineage TAG_LOCAL_ONLY version=v3.0.0 local_commit=<B> origin_commit=-` and `RESOLVE lineage TAG_MISSING version=v9.9.9 local_commit=- origin_commit=-` (no fetch).
- `--refresh`: `RESOLVE lineage PASSED default_branch=main source=live fetch=ok tag_commit=<A> refresh=ok contains=origin/main,origin/side truncated=no`.
- Unreachable origin: `RESOLVE lineage UNVERIFIED default_branch=main source=fallback fetch=failed tag_commit=<A> fetch_error=fatal:_'/nonexistent/origin.git'_does_not_appear_to_be_a_git_repository reason=fetch-failed` (the default branch comes from the stale local pointer, so it is `source=fallback`, and a fallback is never a pass).
- Each call exits 0. The last command lists `v1.0.0 v2.0.0-rc.1 v3.0.0 v4.0.0 v6.0.0 v7.0.0`: `v6.0.0` is now a local tag, the only tag `lineage` added; `v4.0.0` still points at `<A>`, so a tag that differs was never moved.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 6: `baseline`

**Do:**

```bash
rs baseline v2.5.0
cd "$T/work"
mk() { mkdir -p "docs/testing/$1"; printf '%s\n' "$2" > "docs/testing/$1/post-release-manifest.json"; }
mk v1.0.0 '{"schema_version":1,"tag":"v1.0.0","generated_at":"2026-01-01T00:00:00Z"}'
mk v2.0.0 '{"schema_version":2,"status":"complete","tag":"v2.0.0","generated_at":"2026-02-01T00:00:00Z"}'
mk v3.0.0 '{"schema_version":2,"status":"incomplete","tag":"v3.0.0"}'
mk notag  '{"schema_version":2,"status":"complete"}'
mk broken 'not json'
mk nightly '{"schema_version":2,"status":"complete","tag":"nightly"}'
cd "$T"
for v in v2.5.0 v2.0.0 v1.0.0 abc; do rs baseline "$v"; done
rs baseline v2.5.0 --default-branch main
mkdir -p "$T/other/x"; printf '{"schema_version":2,"status":"complete","tag":"v2.2.0"}\n' > "$T/other/x/post-release-manifest.json"
rs baseline v2.5.0 --also "$T/other"
```

**Expected result:** (real run; `cmd_baseline`, `resolve.py:375-460`; nothing is written)

1. With no manifest anywhere: `RESOLVE baseline NONE reason=no-manifest skipped_incomplete=0 skipped_no_tag=0 skipped_bad_json=0 skipped_unordered=0 behind=unknown`.
2. `v2.5.0`: `RESOLVE baseline FOUND tag=v2.0.0 path=docs/testing/v2.0.0/post-release-manifest.json ties=1 tag_check=TAG_MISSING skipped_incomplete=1 skipped_no_tag=1 skipped_bad_json=1 skipped_unordered=1 behind=unknown`. The highest complete manifest below `v2.5.0` is `v2.0.0`; the four unusable ones are counted by reason (`v3.0.0` is incomplete, `notag` has no tag, `broken` is not JSON, `nightly` has a tag that cannot be ordered). `tag_check=` is the `tag` word for the baseline's own tag (`v2.0.0` is neither local nor on origin in this setup).
3. `v2.0.0`: `FOUND tag=v1.0.0 ... tag_check=TAG_OK` (a schema-1 manifest with no `status` counts as complete).
4. `v1.0.0`: `RESOLVE baseline NONE reason=none-below ...`; `abc`: `RESOLVE baseline NONE reason=bad-version ...`.
5. With `--default-branch main`: the same `FOUND` line with `behind=0` (the count of commits `origin/main` has that `HEAD` lacks).
6. With `--also <dir>`: `FOUND tag=v2.2.0 path=<T>/other/x/post-release-manifest.json ...` (a path outside the checkout is printed absolute).

All exit 0. The helper looks in `.dev/releases`, `docs/testing`, `--also` folders and `--output`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 7: `stub` and `finish`

**Do:**

```bash
O="$T/out/v9.0.0"
rs stub v9.0.0 --dir "$O" --templates "$TPL"
head -1 "$O/post-release-report.md"; jq -c '{version,tag,status,lineage,schema_version}' "$O/post-release-manifest.json"
rs stub v9.0.0 --dir "$O" --templates "$TPL" | cut -d' ' -f1-6
rs finish v9.0.0 --dir "$O" --lineage passed
head -1 "$O/post-release-report.md"; jq -c '{status,lineage}' "$O/post-release-manifest.json"
rs stub v9.0.0 --dir "$O" --templates "$TPL"
ls "$O"
rs finish v9.0.0 --dir "$O" --lineage failed
ls "$O"; jq -c '{status,lineage}' "$O/post-release-manifest.json"; head -1 "$O/post-release-report.md"
```

**Expected result:** (real run; `cmd_stub`, `cmd_finish`, `resolve.py:545-646`)

1. `RESOLVE stub CREATED version=v9.0.0 tag=v9.0.0 mode=fresh manifest=<T>/out/v9.0.0/post-release-manifest.json report=<T>/out/v9.0.0/post-release-report.md`; the report starts `Status: incomplete`; the manifest is `{"version":"v9.0.0","tag":"v9.0.0","status":"incomplete","lineage":"unverified","schema_version":2}`.
2. A second `stub` over the still-incomplete pair: `RESOLVE stub CREATED version=v9.0.0 tag=v9.0.0 mode=fresh` (an incomplete pair is replaced).
3. `finish ... --lineage passed`: `RESOLVE finish DONE version=v9.0.0 lineage=passed mode=inplace manifest=... report=...`; the report starts `Status: complete`, the manifest is `{"status":"complete","lineage":"passed"}`. The report is written first, the manifest last, because the manifest is what makes a run a baseline.
4. `stub` again on the complete pair: `RESOLVE stub CREATED ... mode=beside manifest=<O>/post-release-manifest.json.new report=<O>/post-release-report.md.new`; `ls` shows four files (the pair and its `.new` pair). The finished manifest is not overwritten.
5. `finish ... --lineage failed`: `RESOLVE finish DONE version=v9.0.0 lineage=failed mode=beside ...`; `ls` shows the two files again (the `.new` pair was swapped in at `finish`), the manifest is `{"status":"complete","lineage":"failed"}` and the report starts `Status: complete`.

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 8: refusals of `stub` and `finish`

**Do:**

```bash
rs finish v9.1.0 --dir "$O" --lineage passed
rs finish v9.0.0 --dir "$O" --lineage maybe; echo "exit=$?"
rs finish v9.0.0 --dir "$T/out/empty" --lineage passed
rs stub v9.5.0 --dir "$O" --templates "$TPL"
rs stub v9.0.0 --dir "$T/out/x" --templates "$T/nonexistent"
mkdir -p "$T/real"; ln -s "$T/real" "$T/lnk"
rs stub v9.0.0 --dir "$T/lnk" --templates "$TPL"
rs finish v9.0.0 --dir "$T/lnk" --lineage passed
rs stub v9.0.0; echo "exit=$?"
rs finish v9.0.0 --dir "$O"; echo "exit=$?"
```

**Expected result:** (real run) these are decided refusals, exit 0 with one `RESOLVE` line each, except the usage errors:

| call | line | exit |
|---|---|---|
| `finish v9.1.0` over a `v9.0.0` pair | `RESOLVE finish REFUSED reason=manifest-other-version` | 0 |
| `finish ... --lineage maybe` | `usage error: --lineage must be one of passed\|failed\|unverified` | 2 |
| `finish` in an empty folder | `RESOLVE finish REFUSED reason=manifest-missing` | 0 |
| `stub v9.5.0` over a `v9.0.0` pair | `RESOLVE stub REFUSED reason=existing-manifest-not-replaceable` | 0 |
| `stub` with a missing templates folder | `RESOLVE stub REFUSED reason=template-missing` | 0 |
| `stub` into a symlinked folder | `RESOLVE stub REFUSED reason=output-symlink` | 0 |
| `finish` in a symlinked folder | `RESOLVE finish REFUSED reason=output-symlink` | 0 |
| `stub v9.0.0` with no flags | `usage error: stub <version> --dir <output-dir> --templates <skill base>/templates` | 2 |
| `finish v9.0.0 --dir <O>` with no `--lineage` | `usage error: finish <version> --dir <output-dir> --lineage <passed\|failed\|unverified>` | 2 |

The `reason=` words not run here, from the code: `template-invalid` (`:555`), `manifest-invalid` (`:616`), `manifest-other-tag` (`:623`), `report-missing` (`:626`): UNVERIFIED (not run: each needs a hand-damaged file; the writer did not build one).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 9: the same calls in the checkout under test

**Do:** from the repository checkout (`cd "$REPO"`):

```bash
cd "$REPO"
CO=$REPO rs tag v6.4.0
CO=$REPO rs baseline v6.4.0 --output docs/testing/v6.4.0
git status --short | awk '$1 != "M" && $1 != "??"' | wc -l
```

**Expected result:** (real run at the tag, on a host where `origin` answers; `origin` is the repository's own GitHub remote, asked anonymously, because the throwaway home holds no credentials)

- `RESOLVE tag TAG_OK version=v6.4.0 local_commit=f06c16c616e3ad767b18319465cbd1cb9be7d78c origin_commit=f06c16c616e3ad767b18319465cbd1cb9be7d78c`. If `origin` cannot be reached from the host the word is `TAG_LOCAL_UNVERIFIED` with `origin_commit=unreachable`; that is also a correct answer of the helper, not a failure of it.
- `RESOLVE baseline FOUND tag=v6.0.0 path=docs/testing/v6.0.0/post-release-manifest.json ties=1 tag_check=TAG_OK skipped_incomplete=0 skipped_no_tag=1 skipped_bad_json=0 skipped_unordered=0 behind=unknown`. This is an observed finding: the baseline of this post-release run (`docs/testing/master-51f0c9a1/`) is not chosen, because its manifest names no `tag` (counted in `skipped_no_tag=1`), so the helper falls back to `v6.0.0`. The run that wrote the 6.4.0 guides used `master-51f0c9a1` as its baseline by hand; a run that follows the helper would be told `v6.0.0`.
- The last command prints `0` (it counts status lines that are neither a modified file nor an untracked one: `tag` and `baseline` add no staged, deleted or renamed entry; it does not prove no file changed, which `git status` before and after would). `lineage` is not run here: it fetches into the checkout (UNVERIFIED (not run: would write remote-tracking refs into the checkout under test)).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

### Step 10: the command

**Do:** in a Claude session in a checkout of a tagged release: `/sc:post-release <version>`.

**Expected result:** UNVERIFIED (not run: needs a Claude session and GitHub; this guide tests the helper only). Per the skill text (`SKILL.md:86,100,121,131,173,252`): the run calls `tag` first and acts on the word (a `TAG_LOCAL_UNVERIFIED` run ends with lineage `unverified`); calls `lineage` and `baseline` in the early waves; writes the stub when the run header is written; and calls `finish` when both files are filled. If the helper cannot run (`uv` missing, `resolve.py` missing, or no `RESOLVE` line), the run stops and says which (`SKILL.md:100`): git questions are never decided by hand. The changelog states that a local tag that points at another commit than `origin` stops the run (`TAG_DIFFERS`, step 4).

**Pass/Fail:** ☐ PASS ☐ FAIL: notes: `______`

---

## Negative / gate check

| Try this (without the privilege) | Expected behavior | Source | Pass/Fail |
|---|---|---|---|
| `tag` for a tag that differs from `origin` | `TAG_DIFFERS`; the helper never moves or deletes a tag (step 4, and `v4.0.0` unchanged in step 5) | `resolve.py:133-134,219` | ☐ |
| `lineage` on a tag that is local only | stops on the tag word, no fetch (step 5) | `resolve.py:158-165,203-205` | ☐ |
| `stub` over a finished manifest | writes a `.new` pair beside it, never overwrites (step 7) | `resolve.py:566-567` | ☐ |
| `stub` or `finish` into a symlinked folder | `REFUSED reason=output-symlink` (step 8) | `resolve.py:517-527,557-559,601-603` | ☐ |
| a call with missing or extra arguments | `usage error: ...` on standard error, exit 2 (steps 3 and 8) | `resolve.py:65-68,658-661` | ☐ |

## Cleanup

```bash
cd /tmp && case "$T" in /tmp/e20.*) rm -rf -- "$T" ;; *) echo "skip $T" ;; esac
```

## Overall result

☐ **PASS**: `resolve.py` decides, writes and refuses as above for `v6.4.0` (step 10 stays UNVERIFIED until run in a Claude session)
☐ **FAIL**: see failing step(s) above

**Tester:** `______`  **Date:** `______`  **Build:** `v6.4.0 (f06c16c61)`
