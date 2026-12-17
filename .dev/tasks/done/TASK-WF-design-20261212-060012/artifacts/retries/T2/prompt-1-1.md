e982a1d32745e07809424255aa605be1b9395bf4
Review one task for spec compliance.

Task brief: ## Task 2: Add the propose state machine to scripts/release_prep.py

Depends on: Task 1

In `scripts/release_prep.py` (created by Task 1), implement `propose [X.Y.Z] [--pr <n>]` with the exact order of reads of design section 4: roles (`no_role`), origin (`origin`), version shape (`bad_version`), tags (`tag_list_failed`, then `not_above`, then `tag_exists`), then the PR, then the tree.

The PR read comes before any test of the working tree, because after the merge the prep branch is behind development and `not_from_development` would be a false refusal. Find the prep PR by the exact title `chore(release): prepare X.Y.Z` with `gh pr list --repo <R> --state all --search '"chore(release): prepare X.Y.Z" in:title' --json number,title,state,mergeCommit` (or `gh pr view <n> --repo <R> --json state,mergeCommit,title,number` when `--pr <n>` is given). A merged PR prints `PREP_PR_MERGED pr=<n>` (more than one merged PR with the exact title is a refusal that tells the owner to pass `--pr <n>`); an open PR prints `PREP_PR_OPEN pr=<n>` with `next: merge PR <n> in GitHub (the Merge commit button), then run /sc:release-prep X.Y.Z`; an open prep PR for another version refuses `open_prep_pr`; a failed or unparseable `gh` read refuses `gh_failed`.

Then the tree refusals in this order: `role_branch` (HEAD is the development, staging or release branch itself), `not_merged_back` (the release branch is not an ancestor of development, `git merge-base --is-ancestor origin/<release> origin/<development>`), `release_pending` (the newest `## [X.Y.Z]` heading of `CHANGELOG.md` read with `git show origin/<development>:CHANGELOG.md` has no tag; the working tree is not read for it, so a prep in progress is not a pending release; the refusal prints the facts and names two exits, finish that release or a revert PR, then rerun), `dirty` (tracked changes outside the five prep paths `pyproject.toml`, `src/superclaude/__init__.py`, `CHANGELOG.md`, `docs/releases/vX.Y.Z.md`, `src/superclaude/cli/install_retired_data.py`, and untracked files outside `.dev/`), `not_from_development` (HEAD lacks the development tip), `no_entries` (`## [Unreleased]` holds no text and no prep is in progress). The last word is `PREP_IN_PROGRESS` when the tree or HEAD already holds version X and no PR exists, else `PROPOSED`. Every word carries `version=` and `base=<development branch name read at run time>`.

With no version, `propose` also prints the facts for a proposal and picks none: the current version (the `pyproject.toml` `version =` line), the newest release tag, the counts of `### Breaking` and `### New` headings under `## [Unreleased]` with up to 20 heading lines as evidence, and three candidate versions (patch, minor, major). Its last line is `RELEASE_PREP PROPOSED ... next: /sc:release-prep X.Y.Z`. It must not turn a `### Breaking` heading into a major bump (`CHANGELOG.md` has a `### Breaking:` heading inside 6.1.0, which shipped as a minor bump from 6.0.0).

Acceptance criteria (ids added by the orchestrator):
T2.AC1: Each of the fourteen refusal tokens `no_role`, `origin`, `bad_version`, `not_above`, `tag_exists`, `tag_list_failed`, `open_prep_pr`, `gh_failed`, `role_branch`, `not_merged_back`, `release_pending`, `dirty`, `not_from_development`, `no_entries` can be produced by `propose`, each with a `next:` sentence.
T2.AC2: With a merged prep PR present, `propose X.Y.Z` prints `PREP_PR_MERGED` even when HEAD lacks the development tip (the PR is read before `not_from_development`); with an open PR it prints `PREP_PR_OPEN` and exits 0.
T2.AC3: On the development branch itself `propose X.Y.Z` refuses `role_branch`, but after a merged PR is found the same call from that branch prints `PREP_PR_MERGED` (read-only rerun works from any checkout).
T2.AC4: An untracked folder under `.dev/` does not make the tree `dirty`; a tracked change to a file outside the five prep paths does.
T2.AC5: `propose` with no version prints the facts and three candidates, picks none, and ends with the `PROPOSED` line whose `next:` names `/sc:release-prep X.Y.Z`.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: e982a1d32745e07809424255aa605be1b9395bf4
Diff against the start snapshot: diff --git a/scripts/release_prep.py b/scripts/release_prep.py
deleted file mode 100644
index 6cf37933a..000000000
--- a/scripts/release_prep.py
+++ /dev/null
@@ -1,247 +0,0 @@
-#!/usr/bin/env python3
-"""Read-only checks for /sc:release-prep: where a release prep stands, and whether it is done.
-
-Two subcommands. Both are read-only: the only write is ``git fetch origin``, no file is
-written, and gh runs only ``pr list`` and ``pr view`` with ``--repo``. The branch roles come
-from ``.github/branch-roles.conf``, so this script types no branch name. Python 3.10,
-standard library only (Python 3.10 has no TOML reader), so version lines are read by pattern.
-
-Usage:
-  uv run --no-project python scripts/release_prep.py propose [X.Y.Z] [--pr N]
-  uv run --no-project python scripts/release_prep.py check X.Y.Z [--base REF | --pr N]
-
-Every call ends with one line, the only line a caller reads:
-``RELEASE_PREP <WORD> [version=X.Y.Z] [base=<branch>] [pr=<n>] [commit=<40hex>]
-[token=<t>|leg=<l>] next: <text>``. Exit 0 for PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN,
-PREP_PR_MERGED, CHECKED_OK and PREP_MERGED; exit 1 for REFUSED and CHECK_FAILED; exit 2 for a
-usage error.
-"""
-
-from __future__ import annotations
-
-import argparse
-import re
-import subprocess
-import sys
-
-ROLE_FILE = ".github/branch-roles.conf"
-UPSTREAM = "superclaude-org/superclaude_framework"
-OK_WORDS = (
-    "PROPOSED",
-    "PREP_IN_PROGRESS",
-    "PREP_PR_OPEN",
-    "PREP_PR_MERGED",
-    "CHECKED_OK",
-    "PREP_MERGED",
-)
-# The only git and gh verbs this script may run; _run refuses anything else.
-GIT_READS = (
-    "fetch",
-    "show",
-    "ls-remote",
-    "ls-tree",
-    "cat-file",
-    "merge-base",
-    "rev-parse",
-    "log",
-    "status",
-    "diff",
-    "config",
-    "remote",
-)
-GH_READS = (("pr", "list"), ("pr", "view"))
-_VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
-_TAG = re.compile(r"v([0-9]+)\.([0-9]+)\.([0-9]+)")
-_ORIGIN = re.compile(r"(?:^|[/@])github\.com[:/]([^/\s]+/[^/\s]+?)(?:\.git)?/?$")
-
-
-def _run(argv: list[str]) -> tuple[int, str]:
-    """The one place that runs git or gh. Tests replace it."""
-    if argv[0] == "git":
-        allowed = argv[1] in GIT_READS
-    else:
-        allowed = argv[0] == "gh" and tuple(argv[1:3]) in GH_READS and "--repo" in argv
-    if not allowed:
-        raise ValueError(f"not a read: {' '.join(argv[:3])}")
-    done = subprocess.run(argv, capture_output=True, text=True, check=False)
-    return done.returncode, done.stdout
-
-
-def emit(word: str, text: str, **fields: object) -> int:
-    """Print the one last line and return the exit code of its word."""
-    parts = ["RELEASE_PREP", word]
-    parts += [f"{key}={val}" for key, val in fields.items() if val not in (None, "")]
-    print(" ".join(parts), "next:", text)
-    return 0 if word in OK_WORDS else 1
-
-
-def refuse(token: str, text: str, **fields: object) -> int:
-    return emit("REFUSED", text, **fields, token=token)
-
-
-def _role(name: str) -> str | None:
-    code, out = _run(["git", "config", "-f", ROLE_FILE, "--get", f"roles.{name}"])
-    return out.strip() if code == 0 and out.strip() else None
-
-
-def _roles() -> dict[str, str] | None:
-    found = {name: _role(name) for name in ("development", "staging", "release")}
-    return found if all(found.values()) else None  # type: ignore[return-value]
-
-
-def _origin() -> str | None:
-    """owner/repo of origin, or None when it is not GitHub or is the upstream project."""
-    code, out = _run(["git", "remote", "get-url", "origin"])
-    found = _ORIGIN.search(out.strip()) if code == 0 else None
-    if not found or found.group(1).lower() == UPSTREAM:
-        return None
-    return found.group(1)
-
-
-def _vt(version: str) -> tuple[int, ...]:
-    return tuple(int(part) for part in version.split("."))
-
-
-def _tags() -> list[tuple[int, ...]] | None:
-    """Release tags (vN.N.N only), sorted by number; None when the listing failed or is empty."""
-    code, out = _run(["git", "ls-remote", "--tags", "origin"])
-    if code != 0 or not out.strip():
-        return None
-    found = set()
-    for line in out.splitlines():
-        ref = line.split("\t")[-1].strip().removeprefix("refs/tags/")
-        match = _TAG.fullmatch(ref)  # drops v3.9, archive/... and peeled ^{} lines
-        if match:
-            found.add(tuple(int(part) for part in match.groups()))
-    return sorted(found)
-
-
-def _context(version: str | None) -> tuple[int | None, dict]:
-    """The refusals every call shares, in order: roles, origin, version shape."""
-    roles = _roles()
-    if roles is None:
-        return refuse(
-            "no_role",
-            "the role file .github/branch-roles.conf is missing or lacks a role; run this "
-            "from an IronClaude checkout",
-            version=version,
-        ), {}
-    repo = _origin()
-    if repo is None:
-        return refuse(
-            "origin",
-            "origin must be your GitHub fork and not the upstream project; fix the origin remote",
-            version=version,
-        ), {}
-    if version is not None and not _VERSION.fullmatch(version):
-        return refuse(
-            "bad_version",
-            f"{version!r} is not N.N.N (no leading v); type a version such as 6.2.0",
-        ), {}
-    return None, {"roles": roles, "repo": repo, "base": roles["development"]}
-
-
-def cmd_propose(args: argparse.Namespace) -> int:
-    version = args.version
-    code, ctx = _context(version)
-    if code is not None:
-        return code
-    tags = _tags()
-    if tags is None:
-        return refuse(
-            "tag_list_failed",
-            "the tag list of origin could not be read (empty or failed); check the network "
-            "and the origin remote, then rerun",
-            version=version,
-        )
-    if version is not None:
-        newest = ".".join(map(str, tags[-1])) if tags else "none"
-        if tags and _vt(version) < tags[-1]:
-            return refuse(
-                "not_above",
-                f"{version} is below the newest release tag v{newest}; choose a higher version",
-                version=version,
-            )
-        if _vt(version) in tags:
-            return refuse(
-                "tag_exists",
-                f"tag v{version} already exists; start the next release with /sc:release-prep "
-                "and no version to get a proposal",
-                version=version,
-            )
-    return emit(
-        "PROPOSED",
-        f"/sc:release-prep {version}" if version else "/sc:release-prep X.Y.Z",
-        version=version,
-        base=ctx["base"],
-    )
-
-
-def _leg_version_format(ctx: dict) -> tuple[bool, str]:
-    tags = _tags()
-    if not _VERSION.fullmatch(ctx["version"]):
-        return False, "the version is not N.N.N"
-    newest = tags[-1] if tags else (0, 0, 0)
-    ok = _vt(ctx["version"]) > newest
-    return ok, f"newest release tag is v{'.'.join(map(str, newest))}"
-
-
-LEGS = [("version_format", _leg_version_format)]
-
-
-def cmd_check(args: argparse.Namespace) -> int:
-    code, ctx = _context(args.version)
-    if code is not None:
-        return code
-    ctx.update(
-        version=args.version, pr=args.pr, ref=args.base or f"origin/{ctx['base']}"
-    )
-    failed = None
-    for name, leg in LEGS:
-        ok, detail = leg(ctx)
-        print(f"CHECK {name} {'pass' if ok else 'fail'} {detail}")
-        failed = failed or (None if ok else name)
-    if failed:
-        return emit(
-            "CHECK_FAILED",
-            f"repair the {failed} leg and run check again",
-            version=args.version,
-            base=ctx["base"],
-            leg=failed,
-        )
-    return emit(
-        "CHECKED_OK",
-        "stage and commit the five prep paths",
-        version=args.version,
-        base=ctx["base"],
-    )
-
-
-def main(argv: list[str] | None = None) -> int:
-    parser = argparse.ArgumentParser(
-        prog="release_prep.py", description=__doc__.split("\n\n")[0]
-    )
-    sub = parser.add_subparsers(dest="cmd", required=True)
-    propose = sub.add_parser(
-        "propose", help="where does prep stand; with no version, propose one"
-    )
-    propose.add_argument("version", nargs="?")
-    propose.add_argument(
-        "--pr", type=int, help="the prep PR number, when its title is not the fixed one"
-    )
-    check = sub.add_parser(
-        "check", help="run the eight legs on the tree or on a merged prep PR"
-    )
-    check.add_argument("version")
-    where = check.add_mutually_exclusive_group()
-    where.add_argument("--base", help="the ref whose [Unreleased] entries must be kept")
-    where.add_argument(
-        "--pr", type=int, help="the merged prep PR; legs read its merge commit"
-    )
-    args = parser.parse_args(argv)
-    _run(["git", "fetch", "origin", "--tags", "--quiet"])
-    return cmd_propose(args) if args.cmd == "propose" else cmd_check(args)
-
-
-if __name__ == "__main__":
-    sys.exit(main())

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
