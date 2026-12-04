# Research (deep): how secret scanners cover git edge cases

Run: 2026-12-04, `/sc:research --depth deep`, 3 hops, Tavily search plus extract. Query was generic (no project names sent). Output placed here instead of `claudedocs/` because that folder does not exist in this repo and is not git-ignored.

## Executive summary

1. **Context and removed lines.** The best-known scanner, gitleaks, scans only added lines (`textFragment.Raw(gitdiff.OpAdd)`) and runs `git log -p -U0`. It does this because it scans history, where every pre-existing line was scanned in the commit that added it. Our save is different: it publishes a whole patch file, so every line in the file leaves the machine. Copying the "added lines only" rule was the PR 1164 mistake (gap 1). Gitleaks itself documents the matching blind spot: a secret that is not on an added line is silently not found (gitleaks PR 2236, issue 2218).
2. **Dangling commits are a known, real leak class.** TruffleHog added scanning of dangling and deleted-branch commits, and Truffle Security reports tens of millions of publicly reachable dangling commits. Scanners get them either by asking git for them through unusual refs, or by reading the object store directly. Scanning object content (what we do) is the second kind; scanning object *names* needs the same coverage (gap 3).
3. **`git log --all --reflog` is not "every commit".** It includes reflog-referenced commits but not commits no ref or reflog entry points to. `git fsck --unreachable` / `--lost-found` is the git command that finds them, and it writes files (`.git/lost-found/`), so it is not usable here.
4. **Binary diffs.** `git diff --binary` stores a binary change as base85 text of a compressed delta, and a plain diff prints only "Binary files differ". Scanning the patch text therefore cannot find a secret inside a binary change. Gitleaks issue 2337 shows the real-world result: staged files git treats as binary are skipped silently, and the maintainers' own first suggestion is to read the blob (`git cat-file blob`) and scan its bytes. This rules out the "scan the binary patch bytes" fix idea for gap 2.
5. **Chunk boundaries.** Trivy's streaming scanner reads 64 KB chunks with a 4096-byte overlap, "large enough to contain the longest possible secret pattern", with the sizes configurable. The general rule for a regex over a stream: the held-back tail must be at least the longest possible match.
6. **Index entries.** `git ls-files --cached` (default mode) lists every index entry, one line per path, and `-z` prints names verbatim. `git rev-list --objects` documents that "if an object would appear multiple times with different names, only one name is shown", which is exactly why an index-only path sharing a blob with another file is hidden (gap 4).

## Findings with sources

| # | Finding | Confidence | Source |
|---|---|---|---|
| F1 | Gitleaks scans only added lines of a diff; context lines are not seen; a range scan misses pre-existing secrets | High (maintainer-merged docs fix describes `sources/git.go`) | https://github.com/gitleaks/gitleaks/pull/2236 |
| F2 | Gitleaks full-history command is `git log -p -U0 --full-history --all --diff-filter=tuxdb`; deletions skipped on purpose; binary files other than archives skipped | Medium (secondary summary page, consistent with F1 and F4) | https://zread.ai/gitleaks/gitleaks/12-git-repository-scanning |
| F3 | TruffleHog scans deleted-branch and dangling commits; they stay recoverable; revoke rather than rewrite | High (vendor blog) | https://trufflesecurity.com/blog/trufflehog-scans-deleted-git-branches , https://trufflesecurity.com/blog/how-to-scan-force-pushed-commits-for-secrets |
| F4 | A staged text file that git treats as binary (`core.bigFileThreshold`, `-diff` attribute) is skipped silently by gitleaks; suggested fix is to read the index blob | High (open issue with reproduction) | https://github.com/gitleaks/gitleaks/issues/2337 |
| F5 | `git diff --binary` encodes binary changes as base85 text; plain diff shows only "Binary files differ" | Medium (tutorial page; the compressed-delta detail comes from git's binary patch format and was not re-fetched from git docs) | https://gotgit.readthedocs.io/en/stable/07-git-app/030-binary-diff.html |
| F6 | Trivy streaming scanner: 64 KB chunks, 4096-byte overlap sized to the longest secret pattern | High (source file) | https://raw.githubusercontent.com/aquasecurity/trivy/main/pkg/fanal/secret/scanner.go |
| F7 | `git log --all --reflog` includes reflog-only commits; `git fsck --unreachable --lost-found` finds the rest and writes `.git/lost-found/` | Medium (tutorial pages) | https://www.tutorialpedia.org/blog/get-a-list-of-all-git-commits-including-the-lost-ones |
| F8 | `rev-list --objects`: one name shown per object id; `--indexed-objects` lists index trees and blobs | High (git docs) | https://git-scm.com/docs/git-rev-list |
| F9 | `ls-files -c` is the default; `-z` prints names verbatim, NUL-terminated | High (git docs) | https://git-scm.com/docs/git-ls-files |
| F10 | `ls-tree -z` prints names verbatim; SHA-256 repositories use 32-byte binary object names | High (git docs) | https://git-scm.com/docs/git-ls-tree , https://git-scm.com/docs/hash-function-transition |
| F11 | git-secrets `--scan-history` walks every revision; `--cached`, `--untracked`, `--no-index` widen the file scan | Medium | https://github.com/awslabs/git-secrets |

## Implications for the four gaps (inputs for proposals, not decisions)

- **Gap 1.** Whole-patch scanning is the stricter reading and matches what is actually published. Gitleaks' choice (added lines only) is justified only for history scans, so it is not a precedent for a save. The cost is false refusals on a context or removed line that already holds a documented example URL.
- **Gap 2.** Scan the file bytes (or the staged blob), not the patch. One shared block scanner with the 1024-byte tail and both pattern families would also close item 6.
- **Gap 3.** Two routes exist: (a) read tree entries out of the already-listed object bytes (every tree object, reachable or not, holds its entry names as `<mode> <name>\0<binary id>`), no new git command; (b) list commit objects and run `ls-tree -r` per commit (the issue's own idea), which needs new allowed shapes and object ids on standard input. The tree format itself was not re-fetched from git docs in this run (UNVERIFIED here; it is long-stable, and the id width follows the repository's hash: 20 or 32 bytes).
- **Gap 4.** `ls-files -z --cached` is a plain, read-only, allowlist-friendly shape and gives one line per index path, which removes the shared-blob ambiguity.

## Not found / limits

- No source describing how any scanner name-checks paths of unreachable trees without `fsck`; route (a) above is our own design, not prior art.
- Hostile-input behaviour of tree parsing (a crafted tree with a short or oversized entry) was not researched; the proposals must state a fail-closed rule (an unreadable tree refuses the save).
