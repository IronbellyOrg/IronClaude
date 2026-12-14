f31cd538f6bfac9d88d1f8f80c91bd972819eeff
Review one task for spec compliance.

Task brief: ## Task 3: Add the check subcommand with its eight legs to scripts/release_prep.py

Depends on: Task 2

In `scripts/release_prep.py`, implement `check X.Y.Z [--base <ref> | --pr <n>]`. It runs eight named legs and prints one line `CHECK <leg> pass|fail` per leg (the matching lines are printed for the `notes` leg), then the last line: `RELEASE_PREP CHECKED_OK ...` when every leg passes, `RELEASE_PREP CHECK_FAILED ... leg=<first failing leg> next: <text>` otherwise (exit 1). The legs:

- `version_format`: X is `N.N.N` and above the newest release tag by numeric sort.
- `version_files`: `pyproject.toml` (the `version = "X.Y.Z"` line, read by pattern) and `src/superclaude/__init__.py` (`__version__`) both equal X, and the newest changelog section heading is `## [X.Y.Z]`.
- `unreleased_empty`: `## [Unreleased]` holds no text.
- `section_ok`: exactly one `## [X.Y.Z]` heading and its section is not empty.
- `entries_kept`: every line under `## [Unreleased]` at the base is found under `## [X.Y.Z]` now, ignoring the release-notes link line; the base is `--base <ref>`, or the first parent of the merge commit when `--pr` is given.
- `tag_absent`: the tag `vX.Y.Z` is not listed; a failed or empty tag listing is a failure, not "absent".
- `source_tags`: `SOURCE_TAGS` in `src/superclaude/cli/install_retired_data.py` holds the newest release tag.
- `notes`: `docs/releases/vX.Y.Z.md` exists and holds no template token (`X.Y.Z`, `YYYY-MM-DD`, bracketed capitals such as `[TITLE]`); the matching lines are printed so a legitimate `X.Y.Z` in prose is easy to clear.

With `--pr <n>` the PR must be merged (else a refusal) and every leg reads the tree of its merge commit with `git show <sha>:<path>`, because pr-submit may have pushed review fixes after the early check. On a full pass with `--pr`, the last line is `RELEASE_PREP PREP_MERGED version=X.Y.Z pr=<n> commit=<40hex> next: /sc:release-testing --commit <sha>` (the sha is printed only on a pass). A failing leg on `--pr` carries the `next:` text "fix on a fresh branch from the development tip, open the fix PR with /sc:pr-submit --monitor 3, merge it, then run /sc:release-prep X.Y.Z --pr <the fix PR number>". Without `--pr`, the working tree is read.

Acceptance criteria (ids added by the orchestrator):
T3.AC1: A tree that satisfies all eight legs prints `CHECKED_OK` (no `--pr`) or `PREP_MERGED` with `commit=<40hex>` and the `next: /sc:release-testing --commit <sha>` text (`--pr`), exit 0; each leg has an input that makes it the first failing leg and prints `CHECK_FAILED` with `leg=<that leg>`, exit 1.
T3.AC2: With `--pr`, every file read goes through `git show <merge sha>:<path>` and the working tree is not read; a PR that is not merged is refused.
T3.AC3: A line present under `[Unreleased]` at the base and absent under `[X.Y.Z]` fails `entries_kept`; a notes file containing `YYYY-MM-DD` fails `notes` and prints the matching line.
T3.AC4: The file still holds no `import tomllib`, no git or gh verb outside the read list of Task 1, and still parses under Python 3.10; the whole file is about 130 to 160 lines (record the real line count in Task 15, the design marks this size UNVERIFIED).
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: f31cd538f6bfac9d88d1f8f80c91bd972819eeff
Diff against the start snapshot: === untracked file scripts/release_prep.py: diff of the start snapshot (a/) against the file now (b/) ===
diff --git aa/scripts/release_prep.py b/b/scripts/release_prep.py
index 5ecdb6b1b..b5e4eda55 100644
--- aa/b/scripts/release_prep.py
+++ b/b/scripts/release_prep.py
@@ -465,42 +465,210 @@ def cmd_propose(args: argparse.Namespace) -> int:
 
 
 def _leg_version_format(ctx: dict) -> tuple[bool, str]:
-    tags = _tags()
+    tags = ctx["tags"]
     if not _VERSION.fullmatch(ctx["version"]):
         return False, "the version is not N.N.N"
-    newest = tags[-1] if tags else (0, 0, 0)
-    ok = _vt(ctx["version"]) > newest
-    return ok, f"newest release tag is v{'.'.join(map(str, newest))}"
+    if tags is None:
+        return False, "the tag list could not be read"
+    # above every tag but its own: a version that is already tagged then fails tag_absent
+    # on its own, and not here first
+    others = [tag for tag in tags if tag != _vt(ctx["version"])]
+    newest = others[-1] if others else (0, 0, 0)
+    return (
+        _vt(ctx["version"]) > newest,
+        f"newest release tag other than v{ctx['version']} is v{'.'.join(map(str, newest))}",
+    )
+
+
+def _leg_version_files(ctx: dict) -> tuple[bool, str]:
+    version, get = ctx["version"], ctx["get"]
+    pyproject = _PYPROJECT_VERSION.search(get("pyproject.toml") or "")
+    init = re.search(
+        r'^__version__\s*=\s*"([^"]+)"', get("src/superclaude/__init__.py") or "", re.M
+    )
+    top = _HEADING_VERSION.search(get("CHANGELOG.md") or "")
+    found = [
+        pyproject and pyproject.group(1),
+        init and init.group(1),
+        top and top.group(1),
+    ]
+    return all(item == version for item in found), (
+        f"pyproject.toml {found[0]}, __init__.py {found[1]}, newest changelog section {found[2]}"
+    )
+
+
+def _leg_unreleased_empty(ctx: dict) -> tuple[bool, str]:
+    lines = _section(ctx["get"]("CHANGELOG.md"), "Unreleased")
+    if lines is None:
+        return False, "the [Unreleased] heading is missing"
+    held = [line for line in lines if line.strip()]
+    return not held, f"{len(held)} line(s) of text under [Unreleased]"
+
+
+def _leg_section_ok(ctx: dict) -> tuple[bool, str]:
+    text, version = ctx["get"]("CHANGELOG.md") or "", ctx["version"]
+    count = len(re.findall(rf"^## \[{re.escape(version)}\]", text, re.M))
+    held = [line for line in _section(text, version) or [] if line.strip()]
+    return count == 1 and bool(held), f"{count} heading(s), {len(held)} line(s) of text"
+
+
+def _leg_entries_kept(ctx: dict) -> tuple[bool, str]:
+    before = _section(ctx["base_text"], "Unreleased")
+    if before is None:
+        return False, f"[Unreleased] could not be read at {ctx['label']}"
+    after = {
+        line.strip()
+        for line in _section(ctx["get"]("CHANGELOG.md"), ctx["version"]) or []
+    }
+    lost = [
+        line.strip()
+        for line in before
+        if line.strip() and "docs/releases/" not in line and line.strip() not in after
+    ]
+    return not lost, f"{len(lost)} entry line(s) of {ctx['label']} lost" + (
+        f": {lost[0]}" if lost else ""
+    )
 
 
-LEGS = [("version_format", _leg_version_format)]
+def _leg_tag_absent(ctx: dict) -> tuple[bool, str]:
+    tags = ctx["tags"]
+    if tags is None:
+        return False, "the tag list could not be read, so absence is not shown"
+    absent = _vt(ctx["version"]) not in tags
+    return (
+        absent,
+        f"tag v{ctx['version']} {'is not' if absent else 'is'} in the list of {len(tags)}",
+    )
+
+
+def _leg_source_tags(ctx: dict) -> tuple[bool, str]:
+    tags = ctx["tags"]
+    if not tags:
+        return False, "no release tag to look for"
+    listed = re.search(
+        r"SOURCE_TAGS\s*=\s*\(([^)]*)\)",
+        ctx["get"]("src/superclaude/cli/install_retired_data.py") or "",
+    )
+    names = re.findall(r'"([^"]+)"', listed.group(1)) if listed else []
+    newest = "v" + ".".join(map(str, tags[-1]))
+    return (
+        newest in names,
+        f"newest tag {newest}, SOURCE_TAGS holds {', '.join(names) or 'nothing'}",
+    )
+
+
+def _leg_notes(ctx: dict) -> tuple[bool, str]:
+    path = f"docs/releases/v{ctx['version']}.md"
+    text = ctx["get"](path)
+    if text is None:
+        return False, f"{path} is missing"
+    token = re.compile(r"X\.Y\.Z|YYYY-MM-DD|\[[A-Z][A-Z0-9 _/.-]+\]")
+    hits = [
+        f"{no}: {line.strip()}"
+        for no, line in enumerate(text.splitlines(), 1)
+        if token.search(line)
+    ]
+    for hit in hits[:10]:
+        print(f"  {path}:{hit}")
+    return not hits, f"{len(hits)} line(s) of {path} hold a template token"
+
+
+LEGS = [
+    ("version_format", _leg_version_format),
+    ("version_files", _leg_version_files),
+    ("unreleased_empty", _leg_unreleased_empty),
+    ("section_ok", _leg_section_ok),
+    ("entries_kept", _leg_entries_kept),
+    ("tag_absent", _leg_tag_absent),
+    ("source_tags", _leg_source_tags),
+    ("notes", _leg_notes),
+]
+
+
+def _merge_commit(ctx: dict, number: int) -> tuple[int | None, str | None]:
+    """The merge commit of a merged prep PR, or a refusal code."""
+    row = _gh_json(
+        "view", ctx["repo"], str(number), "--json", "number,state,mergeCommit"
+    )
+    fields = {"version": ctx["version"], "base": ctx["base"], "pr": number}
+    if not isinstance(row, dict):
+        return refuse(
+            "gh_failed",
+            f"PR {number} could not be read; run gh auth status, then rerun",
+            **fields,
+        ), None
+    if row.get("state") == "OPEN":
+        return refuse(
+            "open_prep_pr",
+            f"PR {number} is not merged yet; merge it, then rerun",
+            **fields,
+        ), None
+    commit = (row.get("mergeCommit") or {}).get("oid")
+    if row.get("state") != "MERGED" or not commit:
+        return refuse(
+            "gh_failed", f"PR {number} was closed without a merge", **fields
+        ), None
+    return None, commit
 
 
 def cmd_check(args: argparse.Namespace) -> int:
-    code, ctx = _context(args.version)
+    version = args.version
+    code, ctx = _context(version)
     if code is not None:
         return code
     ctx.update(
-        version=args.version, pr=args.pr, ref=args.base or f"origin/{ctx['base']}"
+        version=version,
+        tags=_tags(),
+        commit=None,
+        ref=args.base or f"origin/{ctx['base']}",
     )
+    ctx["label"] = ctx["ref"]
+    ctx["get"] = _read
+    if args.pr is not None:
+        code, ctx["commit"] = _merge_commit(ctx, args.pr)
+        if code is not None:
+            return code
+        # every leg reads the tree of the merge commit, because review fixes may have landed
+        # after the early check; the base is the first parent of that commit
+        ctx["get"] = lambda path: _show(ctx["commit"], path)
+        ctx["ref"] = f"{ctx['commit']}^1"
+        ctx["label"] = (
+            "the first parent of the merge commit"  # the sha is shown on a pass only
+        )
+    ctx["base_text"] = _show(ctx["ref"], "CHANGELOG.md")
     failed = None
     for name, leg in LEGS:
         ok, detail = leg(ctx)
         print(f"CHECK {name} {'pass' if ok else 'fail'} {detail}")
         failed = failed or (None if ok else name)
+    fields = {"version": version, "base": ctx["base"], "pr": args.pr}
+    if failed and args.pr is not None:
+        return emit(
+            "CHECK_FAILED",
+            "fix on a fresh branch from the development tip, open the fix PR with "
+            f"/sc:pr-submit --monitor 3, merge it, then run /sc:release-prep {version} "
+            "--pr <the fix PR number>",
+            **fields,
+            leg=failed,
+        )
     if failed:
         return emit(
             "CHECK_FAILED",
             f"repair the {failed} leg and run check again",
-            version=args.version,
-            base=ctx["base"],
+            **fields,
             leg=failed,
         )
+    if args.pr is not None:
+        return emit(
+            "PREP_MERGED",
+            f"/sc:release-testing --commit {ctx['commit']}",
+            **fields,
+            commit=ctx["commit"],
+        )
     return emit(
         "CHECKED_OK",
-        "stage and commit the five prep paths",
-        version=args.version,
-        base=ctx["base"],
+        "stage the five prep paths and commit them",
+        **fields,
     )
 
 

Delta diff from the previous reviewed tree (empty on the first review): diff --git aa/scripts/release_prep.py b/b/scripts/release_prep.py
index 2b560afd3..b5e4eda55 100644
--- aa/b/scripts/release_prep.py
+++ b/b/scripts/release_prep.py
@@ -470,10 +470,14 @@ def _leg_version_format(ctx: dict) -> tuple[bool, str]:
         return False, "the version is not N.N.N"
     if tags is None:
         return False, "the tag list could not be read"
-    newest = tags[-1] if tags else (0, 0, 0)
-    return _vt(
-        ctx["version"]
-    ) > newest, f"newest release tag is v{'.'.join(map(str, newest))}"
+    # above every tag but its own: a version that is already tagged then fails tag_absent
+    # on its own, and not here first
+    others = [tag for tag in tags if tag != _vt(ctx["version"])]
+    newest = others[-1] if others else (0, 0, 0)
+    return (
+        _vt(ctx["version"]) > newest,
+        f"newest release tag other than v{ctx['version']} is v{'.'.join(map(str, newest))}",
+    )
 
 
 def _leg_version_files(ctx: dict) -> tuple[bool, str]:
@@ -511,7 +515,7 @@ def _leg_section_ok(ctx: dict) -> tuple[bool, str]:
 def _leg_entries_kept(ctx: dict) -> tuple[bool, str]:
     before = _section(ctx["base_text"], "Unreleased")
     if before is None:
-        return False, f"[Unreleased] could not be read at {ctx['ref']}"
+        return False, f"[Unreleased] could not be read at {ctx['label']}"
     after = {
         line.strip()
         for line in _section(ctx["get"]("CHANGELOG.md"), ctx["version"]) or []
@@ -521,7 +525,7 @@ def _leg_entries_kept(ctx: dict) -> tuple[bool, str]:
         for line in before
         if line.strip() and "docs/releases/" not in line and line.strip() not in after
     ]
-    return not lost, f"{len(lost)} entry line(s) of {ctx['ref']} lost" + (
+    return not lost, f"{len(lost)} entry line(s) of {ctx['label']} lost" + (
         f": {lost[0]}" if lost else ""
     )
 
@@ -530,9 +534,11 @@ def _leg_tag_absent(ctx: dict) -> tuple[bool, str]:
     tags = ctx["tags"]
     if tags is None:
         return False, "the tag list could not be read, so absence is not shown"
-    return _vt(
-        ctx["version"]
-    ) not in tags, f"tag v{ctx['version']} is not in the list of {len(tags)}"
+    absent = _vt(ctx["version"]) not in tags
+    return (
+        absent,
+        f"tag v{ctx['version']} {'is not' if absent else 'is'} in the list of {len(tags)}",
+    )
 
 
 def _leg_source_tags(ctx: dict) -> tuple[bool, str]:
@@ -616,6 +622,7 @@ def cmd_check(args: argparse.Namespace) -> int:
         commit=None,
         ref=args.base or f"origin/{ctx['base']}",
     )
+    ctx["label"] = ctx["ref"]
     ctx["get"] = _read
     if args.pr is not None:
         code, ctx["commit"] = _merge_commit(ctx, args.pr)
@@ -625,6 +632,9 @@ def cmd_check(args: argparse.Namespace) -> int:
         # after the early check; the base is the first parent of that commit
         ctx["get"] = lambda path: _show(ctx["commit"], path)
         ctx["ref"] = f"{ctx['commit']}^1"
+        ctx["label"] = (
+            "the first parent of the merge commit"  # the sha is shown on a pass only
+        )
     ctx["base_text"] = _show(ctx["ref"], "CHANGELOG.md")
     failed = None
     for name, leg in LEGS:
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC1 at=scripts/release_prep.py:473-476,529-535 anchor="each leg has an input that makes it the first failing leg" chk=y,n,n,n family=unreachable-leg fix=make tag_absent reachable first=start origin=new: tag_absent can only fail when X is already in the tag list, and then version_format has already failed.
F1.2 sev=blocking trigger=B4 ac=scope at=scripts/release_prep.py:524 anchor="(the sha is printed only on a pass)" chk=n,n,n,y family=sha-leak fix=print a fixed phrase instead of ctx['ref'] under --pr first=start origin=new: the CHECK entries_kept line prints <40hex>^1 even on a failing run.
F1.3 sev=blocking trigger=B1 ac=T3.AC4 at=scripts/release_prep.py:692 anchor="the whole file is about 130 to 160 lines" chk=y,n,n,n family=file-size fix=none that Task 3 can make first=start origin=new: the file is 692 lines (464 after Task 2); the design's estimate is about 145.
Saved-probe re-check hit locations (may be empty): file-size: 702 lines
unreachable-leg hits (tags[-1]): 367:    elif version is None and current and tags and _vt(current.group(1)) > tags[-1]: 421:        newest = ".".join(map(str, tags[-1])) if tags else "none" 422:        if tags and _vt(version) < tags[-1]: 553:    newest = "v" + ".".join(map(str, tags[-1])) 
sha-leak hits (ctx ref): 625:    ctx["label"] = ctx["ref"] 634:        ctx["ref"] = f"{ctx['commit']}^1" 638:    ctx["base_text"] = _show(ctx["ref"], "CHANGELOG.md")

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
