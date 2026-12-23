# Research (deep, Tavily; Context7 unavailable: monthly quota reached)

Query: keeping bulky test/CI evidence out of git while committing compact, verifiable summaries with stable archive references. Confidence is per finding. Source quality: official docs (pytest, GitHub) high; blogs medium.

## Findings

1. **pytest output controls (high; docs.pytest.org output how-to and reference).**
   - `-v` prints one line per test and widens assertion detail; `-q` removes per-test lines; `-r` controls the "short test summary info" and defaults to `fE` (failures and errors), so a quiet run still lists every failed test id.
   - `--tb=short|line|no` shrinks tracebacks; `--no-header` and `--no-summary` exist; `--force-short-summary` forces a condensed summary at any verbosity.
   - `-v` also controls assertion-diff truncation (a `-v` run shows fuller diffs; `-vv` shows them whole). Dropping it from `addopts` loses per-test names in the log, not failure ids. Fine-grained `verbosity_assertions` exists as an ini option.
   - `--junitxml=<file>` gives a machine-readable per-test record (large: one element per test) that can live in the archive instead of git.
   - Implication: removing `-v` from `addopts` and letting the gate command pass `-q -rfE --tb=short` (or `-rA` only when a person asks) reduces the source of the spam; it does not by itself stop other bulky producers.
2. **Git preserves assurance state, not execution exhaust (medium; RAHP toolkit evidence-retention doc).** Four classes: `ephemeral` (logs; not in git; short retention), `referenced` (large bundles; manifest only in git with immutable URI, SHA-256, collection time, sensitivity), `durable` (findings, dispositions, evidence references; in git), `exemplar` (curated fixtures; explicit promotion). CI artifacts are operational convenience, not the durable record; their expiry must not erase reviewed state. Directly maps to: full log = referenced, summary + manifest row = durable.
3. **Pointer-plus-content-hash is the standard pattern (medium).** Git LFS pointer files hold a SHA-256 oid and size; DVC commits a small metadata file with the content hash and keeps data in a remote. Both leave a small committed record that is verifiable against the stored bytes. LFS is for versioned assets that must travel with the repo; build outputs and logs "belong in an artifact store" (several sources). LFS adds server, quota (GitHub 1 to 2 GB free) and a clone-time dependency, so it fits poorly for disposable logs.
4. **Guards: server-side beats client-side (medium).** Hooks are optional and bypassable with `--no-verify`; CI checks are mandatory (OWASP DevSecOps and a git-hygiene guide). Pre-commit hooks should stay under about 10 to 15 seconds or they get bypassed.
5. **GitHub push rulesets (high; GitHub Docs "About rulesets", "Available rules").** For private or internal repositories, a push ruleset can block pushes by file path (fnmatch, up to 200 entries, allowed exceptions), file extension, path length and file size (with exceptions); it applies to every push, not selected branches. This is a server-side guard that needs repository settings access (an owner action, not a code change); whether this fork is private and on a plan that offers it is UNVERIFIED here.
6. **Cleanup of existing history needs a rewrite (high, several sources).** Deleting a file in a later commit does not shrink history; only `git filter-repo` plus coordination does. Out of scope for #1591, so prevention at the producer is the only lever for new work.

## Gaps and unverified

- Context7 quota exhausted: pytest option names were confirmed from docs.pytest.org through Tavily only, not Context7.
- No source gave a standard format for "line-cited summary that survives trimming"; that design is ours (keep cited lines verbatim with their original line numbers in the summary, or cite the archive object by hash and line).
- Whether GitHub push rulesets are available to this repository (plan, visibility) is not verified.
- The cost and quota of the existing evidence repo (`IronbellyOrg/run-evidence`) as a per-run archive was not researched; it is a codebase question.

## Sources

- https://docs.pytest.org/en/stable/reference/reference.html
- https://docs.pytest.org/en/stable/how-to/output.html
- https://sankarshanmukhopadhyay.github.io/rahp-toolkit/docs/evidence-retention.html
- https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets
- https://medium.com/@pablojusue/git-lfs-and-dvc-the-ultimate-guide-to-managing-large-artifacts-in-mlops-c1c926e6c5f4
- https://github.com/joshka/practice/blob/main/src/content/rules/source/source-keep-binaries-out-of-source-control.md
- https://owasp.github.io/DevSecOpsGuideline/2-Process/2-2-Develop/2-2-1-Pre-commit/2-2-1-1-Pre-commit
- https://www.debuggedit.com/post/git-large-file-handling-strategies-for-binary-assets-in-repositories
