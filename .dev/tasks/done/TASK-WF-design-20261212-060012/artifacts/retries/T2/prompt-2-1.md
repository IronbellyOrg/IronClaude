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
Diff against the start snapshot: === untracked file scripts/release_prep.py: diff of the start snapshot (a/) against the file now (b/) ===
diff --git aa/scripts/release_prep.py b/b/scripts/release_prep.py
index 6cf37933a..bbf01d3db 100644
--- aa/b/scripts/release_prep.py
+++ b/b/scripts/release_prep.py
@@ -20,6 +20,7 @@ usage error.
 from __future__ import annotations
 
 import argparse
+import json
 import re
 import subprocess
 import sys
@@ -53,15 +54,34 @@ GH_READS = (("pr", "list"), ("pr", "view"))
 _VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
 _TAG = re.compile(r"v([0-9]+)\.([0-9]+)\.([0-9]+)")
 _ORIGIN = re.compile(r"(?:^|[/@])github\.com[:/]([^/\s]+/[^/\s]+?)(?:\.git)?/?$")
+TITLE_PREFIX = "chore(release): prepare "
+PREP_PATHS = (
+    "pyproject.toml",
+    "src/superclaude/__init__.py",
+    "CHANGELOG.md",
+    "src/superclaude/cli/install_retired_data.py",
+)
+_NOTES_PATH = re.compile(r"docs/releases/v[0-9]+\.[0-9]+\.[0-9]+\.md")
+_PYPROJECT_VERSION = re.compile(r'^version\s*=\s*"([^"]+)"', re.M)
+_HEADING_VERSION = re.compile(r"^## \[([0-9]+\.[0-9]+\.[0-9]+)\]", re.M)
+
+
+def _allowed(argv: list[str]) -> bool:
+    if argv[0] == "git":
+        verb = argv[1]
+        if verb == "config":  # reads only: never a set or an unset
+            return "--get" in argv and "-f" in argv
+        if verb == "remote":
+            return argv[1:3] == ["remote", "get-url"]
+        if verb == "fetch":
+            return argv[2:3] == ["origin"]
+        return verb in GIT_READS
+    return argv[0] == "gh" and tuple(argv[1:3]) in GH_READS and "--repo" in argv
 
 
 def _run(argv: list[str]) -> tuple[int, str]:
     """The one place that runs git or gh. Tests replace it."""
-    if argv[0] == "git":
-        allowed = argv[1] in GIT_READS
-    else:
-        allowed = argv[0] == "gh" and tuple(argv[1:3]) in GH_READS and "--repo" in argv
-    if not allowed:
+    if not _allowed(argv):
         raise ValueError(f"not a read: {' '.join(argv[:3])}")
     done = subprocess.run(argv, capture_output=True, text=True, check=False)
     return done.returncode, done.stdout
@@ -132,27 +152,271 @@ def _context(version: str | None) -> tuple[int | None, dict]:
             "origin",
             "origin must be your GitHub fork and not the upstream project; fix the origin remote",
             version=version,
+            base=roles["development"],
         ), {}
     if version is not None and not _VERSION.fullmatch(version):
         return refuse(
             "bad_version",
             f"{version!r} is not N.N.N (no leading v); type a version such as 6.2.0",
+            base=roles["development"],
         ), {}
     return None, {"roles": roles, "repo": repo, "base": roles["development"]}
 
 
+def _read(path: str) -> str | None:
+    """A file of the working tree, or None."""
+    try:
+        with open(path, encoding="utf-8") as handle:
+            return handle.read()
+    except OSError:
+        return None
+
+
+def _show(ref: str, path: str) -> str | None:
+    code, out = _run(["git", "show", f"{ref}:{path}"])
+    return out if code == 0 else None
+
+
+def _section(text: str | None, name: str) -> list[str] | None:
+    """The lines under '## [name]' up to the next '## [' heading, or None."""
+    found = None
+    for line in (text or "").splitlines():
+        if line.startswith("## ["):
+            if found is not None:
+                break
+            if line.startswith(f"## [{name}]"):
+                found = []
+        elif found is not None:
+            found.append(line)
+    return found
+
+
+def _has_version(pyproject: str | None, changelog: str | None, version: str) -> bool:
+    found = _PYPROJECT_VERSION.search(pyproject or "")
+    return bool(found and found.group(1) == version) or f"## [{version}]" in (
+        changelog or ""
+    )
+
+
+def _gh_json(sub: str, repo: str, *extra: str):
+    code, out = _run(["gh", "pr", sub, "--repo", repo, *extra])
+    if code != 0:
+        return None
+    try:
+        return json.loads(out)
+    except ValueError:
+        return None
+
+
+def _find_prep_pr(repo: str, version: str, number: int | None) -> list[dict] | None:
+    """The prep PRs of this version (exact title, or the one --pr names); None when gh failed."""
+    title = TITLE_PREFIX + version
+    fields = ("--json", "number,title,state,mergeCommit")
+    if number is not None:
+        row = _gh_json("view", repo, str(number), *fields)
+        return [row] if isinstance(row, dict) else None
+    rows = _gh_json(
+        "list", repo, "--state", "all", "--search", f'"{title}" in:title', *fields
+    )
+    if not isinstance(rows, list):
+        return None
+    return [row for row in rows if row.get("title") == title]
+
+
+def _other_open(repo: str, version: str | None) -> list[dict] | None:
+    rows = _gh_json(
+        "list",
+        repo,
+        "--state",
+        "open",
+        "--search",
+        f'"{TITLE_PREFIX.strip()}" in:title',
+        "--json",
+        "number,title",
+    )
+    if not isinstance(rows, list):
+        return None
+    own = TITLE_PREFIX + (version or "")
+    return [
+        row
+        for row in rows
+        if str(row.get("title", "")).startswith(TITLE_PREFIX)
+        and row.get("title") != own
+    ]
+
+
+def _pr_step(ctx: dict, version: str | None, number: int | None) -> int | None:
+    """Read the PR before any test of the tree: after the merge the branch is behind
+    development, and a tree test first would refuse falsely. An int ends the call."""
+    repo, base = ctx["repo"], ctx["base"]
+    failed = "GitHub could not be read for the prep PR; run gh auth status, then rerun"
+    if version is not None:
+        rows = _find_prep_pr(repo, version, number)
+        if rows is None:
+            return refuse("gh_failed", failed, version=version, base=base)
+        merged = [row for row in rows if row.get("state") == "MERGED"]
+        if len(merged) > 1:
+            return refuse(
+                "open_prep_pr",
+                f"more than one merged PR has the title for {version}; pass --pr <n> to pin one",
+                version=version,
+                base=base,
+            )
+        if merged:
+            num = merged[0]["number"]
+            return emit(
+                "PREP_PR_MERGED",
+                f"run check {version} --pr {num} to read the merge commit",
+                version=version,
+                base=base,
+                pr=num,
+            )
+        opened = [row for row in rows if row.get("state") == "OPEN"]
+        if opened:
+            num = opened[0]["number"]
+            return emit(
+                "PREP_PR_OPEN",
+                f"merge PR {num} in GitHub (the Merge commit button), then run "
+                f"/sc:release-prep {version}",
+                version=version,
+                base=base,
+                pr=num,
+            )
+    others = _other_open(repo, version)
+    if others is None:
+        return refuse("gh_failed", failed, version=version, base=base)
+    if others:
+        return refuse(
+            "open_prep_pr",
+            f"PR {others[0]['number']} is an open prep PR for another version; merge or "
+            "close it first",
+            version=version,
+            base=base,
+        )
+    return None
+
+
+def _dirty(status: str) -> str | None:
+    """The first path with changes other than prep work, or None. Allowed: the four fixed
+    prep paths, a notes file, and untracked files under .dev/ (the work-files folder).
+    Every other tracked change is dirty, and so is every untracked file outside .dev/."""
+    for line in status.splitlines():
+        untracked = line[:2] == "??"
+        for path in (part.strip().strip('"') for part in line[3:].split(" -> ")):
+            if path in PREP_PATHS or _NOTES_PATH.fullmatch(path):
+                continue
+            if untracked and path.startswith(".dev/"):
+                continue
+            return path
+    return None
+
+
+def _tree_step(ctx: dict, version: str | None) -> tuple[int | None, str | None]:
+    """The refusals about the working tree, in design order. Returns (exit code, version
+    already in the tree); a code ends the call."""
+    roles, base, tags = ctx["roles"], ctx["base"], ctx["tags"]
+    dev, rel = f"origin/{base}", f"origin/{roles['release']}"
+    fields = {"version": version, "base": base}
+    code, head = _run(["git", "rev-parse", "--abbrev-ref", "HEAD"])
+    if code == 0 and head.strip() in roles.values():
+        return refuse(
+            "role_branch",
+            f"HEAD is the {head.strip()} branch itself; make a prep branch from {dev} and "
+            "run there",
+            **fields,
+        ), None
+    if _run(["git", "merge-base", "--is-ancestor", rel, dev])[0] != 0:
+        return refuse(
+            "not_merged_back",
+            f"the previous release is not merged back: merge {rel} into {dev} first",
+            **fields,
+        ), None
+    pending = _HEADING_VERSION.search(_show(dev, "CHANGELOG.md") or "")
+    if pending and _vt(pending.group(1)) not in tags:
+        return refuse(
+            "release_pending",
+            f"release {pending.group(1)} is in the changelog on {dev} but has no tag; "
+            f"finish it first (/sc:release-testing, then /sc:release {pending.group(1)}) "
+            "or merge a revert PR, then rerun",
+            **fields,
+        ), None
+    code, status = _run(["git", "status", "--porcelain"])
+    other = _dirty(status) if code == 0 else None
+    if other:
+        return refuse(
+            "dirty",
+            f"{other} has other changes; commit or stash them, then rerun",
+            **fields,
+        ), None
+    if _run(["git", "merge-base", "--is-ancestor", dev, "HEAD"])[0] != 0:
+        return refuse(
+            "not_from_development",
+            f"HEAD does not contain {dev}; make the prep branch from the development tip",
+            **fields,
+        ), None
+    pyproject, changelog = _read("pyproject.toml"), _read("CHANGELOG.md")
+    current = _PYPROJECT_VERSION.search(pyproject or "")
+    in_tree = None
+    if version is not None and (
+        _has_version(pyproject, changelog, version)
+        or _has_version(
+            _show("HEAD", "pyproject.toml"), _show("HEAD", "CHANGELOG.md"), version
+        )
+    ):
+        in_tree = version
+    elif version is None and current and tags and _vt(current.group(1)) > tags[-1]:
+        in_tree = current.group(1)
+    entries = any(line.strip() for line in _section(changelog, "Unreleased") or [])
+    if not entries and in_tree is None:
+        return refuse(
+            "no_entries",
+            "[Unreleased] in CHANGELOG.md holds nothing to cut; merge a change first",
+            **fields,
+        ), None
+    return None, in_tree
+
+
+def _facts(ctx: dict) -> list[str]:
+    """Print the facts for a proposal (it picks none) and return the three candidates."""
+    pyproject, changelog = _read("pyproject.toml"), _read("CHANGELOG.md")
+    current = _PYPROJECT_VERSION.search(pyproject or "")
+    newest = ctx["tags"][-1] if ctx["tags"] else (0, 0, 0)
+    heads = [
+        line
+        for line in _section(changelog, "Unreleased") or []
+        if line.startswith("### ")
+    ]
+    breaking = sum(1 for line in heads if line.lower().startswith("### breaking"))
+    new = sum(1 for line in heads if line.lower().startswith("### new"))
+    print(f"current version: {current.group(1) if current else 'unknown'}")
+    print(f"newest release tag: v{'.'.join(map(str, newest))}")
+    print(f"[Unreleased] headings: {breaking} Breaking, {new} New, {len(heads)} in all")
+    for line in heads[:20]:
+        print(f"  {line}")
+    major, minor, patch = newest
+    return [
+        f"{major}.{minor}.{patch + 1}",
+        f"{major}.{minor + 1}.0",
+        f"{major + 1}.0.0",
+    ]
+
+
 def cmd_propose(args: argparse.Namespace) -> int:
     version = args.version
+    if args.pr is not None and version is None:
+        print("release_prep.py: --pr needs a version", file=sys.stderr)
+        return 2
     code, ctx = _context(version)
     if code is not None:
         return code
-    tags = _tags()
+    tags = ctx["tags"] = _tags()
     if tags is None:
         return refuse(
             "tag_list_failed",
             "the tag list of origin could not be read (empty or failed); check the network "
             "and the origin remote, then rerun",
             version=version,
+            base=ctx["base"],
         )
     if version is not None:
         newest = ".".join(map(str, tags[-1])) if tags else "none"
@@ -161,6 +425,7 @@ def cmd_propose(args: argparse.Namespace) -> int:
                 "not_above",
                 f"{version} is below the newest release tag v{newest}; choose a higher version",
                 version=version,
+                base=ctx["base"],
             )
         if _vt(version) in tags:
             return refuse(
@@ -168,13 +433,32 @@ def cmd_propose(args: argparse.Namespace) -> int:
                 f"tag v{version} already exists; start the next release with /sc:release-prep "
                 "and no version to get a proposal",
                 version=version,
+                base=ctx["base"],
             )
-    return emit(
-        "PROPOSED",
-        f"/sc:release-prep {version}" if version else "/sc:release-prep X.Y.Z",
-        version=version,
-        base=ctx["base"],
-    )
+    base = ctx["base"]
+    code = _pr_step(ctx, version, args.pr)
+    if code is not None:
+        return code
+    code, in_tree = _tree_step(ctx, version)
+    if code is not None:
+        return code
+    if in_tree is not None:
+        return emit(
+            "PREP_IN_PROGRESS",
+            f"continue prep for {in_tree}: finish the page's items, run check {in_tree} "
+            f"--base origin/{base}, then stage, commit and open the PR",
+            version=in_tree,
+            base=base,
+        )
+    if version is not None:
+        return emit(
+            "PROPOSED",
+            f"start prep for {version}: run the page's prep items in order",
+            version=version,
+            base=base,
+        )
+    picks = " or ".join(f"/sc:release-prep {cand}" for cand in _facts(ctx))
+    return emit("PROPOSED", f"choose one and run {picks}", base=base)
 
 
 def _leg_version_format(ctx: dict) -> tuple[bool, str]:

Delta diff from the previous reviewed tree (empty on the first review): diff --git aa/scripts/release_prep.py b/b/scripts/release_prep.py
index fc36732a4..bbf01d3db 100644
--- aa/b/scripts/release_prep.py
+++ b/b/scripts/release_prep.py
@@ -152,11 +152,13 @@ def _context(version: str | None) -> tuple[int | None, dict]:
             "origin",
             "origin must be your GitHub fork and not the upstream project; fix the origin remote",
             version=version,
+            base=roles["development"],
         ), {}
     if version is not None and not _VERSION.fullmatch(version):
         return refuse(
             "bad_version",
             f"{version!r} is not N.N.N (no leading v); type a version such as 6.2.0",
+            base=roles["development"],
         ), {}
     return None, {"roles": roles, "repo": repo, "base": roles["development"]}
 
@@ -296,15 +298,16 @@ def _pr_step(ctx: dict, version: str | None, number: int | None) -> int | None:
 
 def _dirty(status: str) -> str | None:
     """The first path with changes other than prep work, or None. Allowed: the four fixed
-    prep paths, a notes file, untracked files under .dev/, and .dev/tasks (always staged)."""
+    prep paths, a notes file, and untracked files under .dev/ (the work-files folder).
+    Every other tracked change is dirty, and so is every untracked file outside .dev/."""
     for line in status.splitlines():
-        path = line[3:].split(" -> ")[-1].strip().strip('"')
         untracked = line[:2] == "??"
-        if path in PREP_PATHS or _NOTES_PATH.fullmatch(path):
-            continue
-        if path.startswith(".dev/tasks/") or (untracked and path.startswith(".dev/")):
-            continue
-        return path
+        for path in (part.strip().strip('"') for part in line[3:].split(" -> ")):
+            if path in PREP_PATHS or _NOTES_PATH.fullmatch(path):
+                continue
+            if untracked and path.startswith(".dev/"):
+                continue
+            return path
     return None
 
 
@@ -413,6 +416,7 @@ def cmd_propose(args: argparse.Namespace) -> int:
             "the tag list of origin could not be read (empty or failed); check the network "
             "and the origin remote, then rerun",
             version=version,
+            base=ctx["base"],
         )
     if version is not None:
         newest = ".".join(map(str, tags[-1])) if tags else "none"
@@ -421,6 +425,7 @@ def cmd_propose(args: argparse.Namespace) -> int:
                 "not_above",
                 f"{version} is below the newest release tag v{newest}; choose a higher version",
                 version=version,
+                base=ctx["base"],
             )
         if _vt(version) in tags:
             return refuse(
@@ -428,6 +433,7 @@ def cmd_propose(args: argparse.Namespace) -> int:
                 f"tag v{version} already exists; start the next release with /sc:release-prep "
                 "and no version to get a proposal",
                 version=version,
+                base=ctx["base"],
             )
     base = ctx["base"]
     code = _pr_step(ctx, version, args.pr)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC4 at=scripts/release_prep.py:305 anchor="a tracked change to a file outside the five prep paths does" chk=y,n,n,n family=dirty-scope fix=drop the .dev/tasks clause from the exemption in _dirty first=start origin=new: _dirty skips every .dev/tasks path, tracked or not; status "A  .dev/tasks/x/y.md" gave PROPOSED instead of REFUSED dirty.
F1.2 sev=blocking trigger=B4 ac=scope at=scripts/release_prep.py:411-431 anchor="Every word carries `version=` and `base=<development branch name read at run time>`" chk=n,n,n,y family=base-field fix=pass base in the tag_list_failed, not_above, tag_exists, origin and bad_version refusals first=start origin=new: those refusals print no base= although the base is known.
Saved-probe re-check hit locations (may be empty): dirty-scope hits: 
base-field hits (lines ending version=version,): 10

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
