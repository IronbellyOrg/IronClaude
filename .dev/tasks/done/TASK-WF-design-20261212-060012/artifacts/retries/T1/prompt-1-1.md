59a143b5fd599b929b04d4feda2df4b337282650
Review one task for spec compliance.

Task brief: ## Task 1: Create scripts/release_prep.py with the shared foundation

Create `scripts/release_prep.py` (new file) with a module docstring in the style of `scripts/staging_parity.py` (its docstring says the names come from `.github/branch-roles.conf`, so the script types no branch name, and it ends with one fixed line). Build only the foundation in this task: `main(argv=None) -> int` with `argparse` subparsers `propose` (`[version]`, `--pr <n>`) and `check` (`version`, `--base <ref>` or `--pr <n>`, mutually exclusive), `if __name__ == "__main__": sys.exit(main())`; a usage error exits 2.

Put every `git` and `gh` call behind one function (for example `_run(argv: list[str]) -> tuple[int, str]`) so tests can replace it. Only read calls are allowed: git verbs `fetch origin --tags`, `show`, `ls-remote`, `ls-tree`, `cat-file`, `merge-base`, `rev-parse`, `log`, `status`, `diff`, `config`, `remote get-url`; gh verbs `pr list` and `pr view` only, and every gh call carries `--repo <R>`. The script writes no file.

Add the shared pieces the later tasks use: a function that prints the one last line `RELEASE_PREP <WORD> [version=X.Y.Z] [base=<branch>] [pr=<n>] [commit=<40hex>] [token=<t>|leg=<l>] next: <exact text>` and returns the exit code (words `PROPOSED`, `PREP_IN_PROGRESS`, `PREP_PR_OPEN`, `PREP_PR_MERGED`, `CHECKED_OK`, `PREP_MERGED` exit 0; `REFUSED` and `CHECK_FAILED` exit 1); a roles reader that runs `git config -f .github/branch-roles.conf --get roles.development` (and `roles.staging`, `roles.release`) and refuses with token `no_role` when the file or a role is missing; the origin check that refuses with token `origin` when `git remote get-url origin` is not a GitHub URL or names the upstream parent `SuperClaude-Org/SuperClaude_Framework`, and otherwise derives `<R>` as `owner/repo`; version shape (`N.N.N` only, a leading `v` refused) with token `bad_version`; release tags read with `git ls-remote --tags origin`, keeping only names matching `^v[0-9]+\.[0-9]+\.[0-9]+$` (peeled `^{}` lines, `v3.9` and `archive/...` names are dropped) sorted by the three numbers, with token `tag_list_failed` when the listing fails or is empty, `not_above` when the version is not above the newest tag and `tag_exists` when the tag exists. Every refusal's `next:` is one plain sentence that names the way out.

Acceptance criteria (ids added by the orchestrator):
T1.AC1: `uv run --no-project python scripts/release_prep.py --help` exits 0 and lists `propose` and `check`; a call with no subcommand or an unknown flag exits 2.
T1.AC2: The file imports and parses under Python 3.10 (`ast.parse(source, feature_version=(3, 10))` succeeds) and contains no `import tomllib`.
T1.AC3: Every refusal and every success path prints exactly one last line in the shape `RELEASE_PREP <WORD> ... next: <text>`, with the exit code of the word (0 for the six success words, 1 for `REFUSED` and `CHECK_FAILED`).
T1.AC4: A tag list holding `v6.9.0`, `v6.10.0`, `v3.9`, `archive/pr-682-issue-pipeline-removal` and a peeled `v6.1.0^{}` line yields `v6.10.0` as the newest release tag.
T1.AC5: No `git` verb outside the read list above and no `gh` verb other than `pr list` and `pr view` appears in the source, and each gh call in the source carries `--repo`.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: 59a143b5fd599b929b04d4feda2df4b337282650
Diff against the start snapshot: === new untracked file: scripts/release_prep.py ===
     1	#!/usr/bin/env python3
     2	"""Read-only checks for /sc:release-prep: where a release prep stands, and whether it is done.
     3	
     4	Two subcommands. Both are read-only: the only write is ``git fetch origin``, no file is
     5	written, and gh runs only ``pr list`` and ``pr view`` with ``--repo``. The branch roles come
     6	from ``.github/branch-roles.conf``, so this script types no branch name. Python 3.10,
     7	standard library only (Python 3.10 has no TOML reader), so version lines are read by pattern.
     8	
     9	Usage:
    10	  uv run --no-project python scripts/release_prep.py propose [X.Y.Z] [--pr N]
    11	  uv run --no-project python scripts/release_prep.py check X.Y.Z [--base REF | --pr N]
    12	
    13	Every call ends with one line, the only line a caller reads:
    14	``RELEASE_PREP <WORD> [version=X.Y.Z] [base=<branch>] [pr=<n>] [commit=<40hex>]
    15	[token=<t>|leg=<l>] next: <text>``. Exit 0 for PROPOSED, PREP_IN_PROGRESS, PREP_PR_OPEN,
    16	PREP_PR_MERGED, CHECKED_OK and PREP_MERGED; exit 1 for REFUSED and CHECK_FAILED; exit 2 for a
    17	usage error.
    18	"""
    19	
    20	from __future__ import annotations
    21	
    22	import argparse
    23	import re
    24	import subprocess
    25	import sys
    26	
    27	ROLE_FILE = ".github/branch-roles.conf"
    28	UPSTREAM = "superclaude-org/superclaude_framework"
    29	OK_WORDS = (
    30	    "PROPOSED",
    31	    "PREP_IN_PROGRESS",
    32	    "PREP_PR_OPEN",
    33	    "PREP_PR_MERGED",
    34	    "CHECKED_OK",
    35	    "PREP_MERGED",
    36	)
    37	# The only git and gh verbs this script may run; _run refuses anything else.
    38	GIT_READS = (
    39	    "fetch",
    40	    "show",
    41	    "ls-remote",
    42	    "ls-tree",
    43	    "cat-file",
    44	    "merge-base",
    45	    "rev-parse",
    46	    "log",
    47	    "status",
    48	    "diff",
    49	    "config",
    50	    "remote",
    51	)
    52	GH_READS = (("pr", "list"), ("pr", "view"))
    53	_VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
    54	_TAG = re.compile(r"v([0-9]+)\.([0-9]+)\.([0-9]+)")
    55	_ORIGIN = re.compile(r"(?:^|[/@])github\.com[:/]([^/\s]+/[^/\s]+?)(?:\.git)?/?$")
    56	
    57	
    58	def _run(argv: list[str]) -> tuple[int, str]:
    59	    """The one place that runs git or gh. Tests replace it."""
    60	    if argv[0] == "git":
    61	        allowed = argv[1] in GIT_READS
    62	    else:
    63	        allowed = argv[0] == "gh" and tuple(argv[1:3]) in GH_READS and "--repo" in argv
    64	    if not allowed:
    65	        raise ValueError(f"not a read: {' '.join(argv[:3])}")
    66	    done = subprocess.run(argv, capture_output=True, text=True, check=False)
    67	    return done.returncode, done.stdout
    68	
    69	
    70	def emit(word: str, text: str, **fields: object) -> int:
    71	    """Print the one last line and return the exit code of its word."""
    72	    parts = ["RELEASE_PREP", word]
    73	    parts += [f"{key}={val}" for key, val in fields.items() if val not in (None, "")]
    74	    print(" ".join(parts), "next:", text)
    75	    return 0 if word in OK_WORDS else 1
    76	
    77	
    78	def refuse(token: str, text: str, **fields: object) -> int:
    79	    return emit("REFUSED", text, **fields, token=token)
    80	
    81	
    82	def _role(name: str) -> str | None:
    83	    code, out = _run(["git", "config", "-f", ROLE_FILE, "--get", f"roles.{name}"])
    84	    return out.strip() if code == 0 and out.strip() else None
    85	
    86	
    87	def _roles() -> dict[str, str] | None:
    88	    found = {name: _role(name) for name in ("development", "staging", "release")}
    89	    return found if all(found.values()) else None  # type: ignore[return-value]
    90	
    91	
    92	def _origin() -> str | None:
    93	    """owner/repo of origin, or None when it is not GitHub or is the upstream project."""
    94	    code, out = _run(["git", "remote", "get-url", "origin"])
    95	    found = _ORIGIN.search(out.strip()) if code == 0 else None
    96	    if not found or found.group(1).lower() == UPSTREAM:
    97	        return None
    98	    return found.group(1)
    99	
   100	
   101	def _vt(version: str) -> tuple[int, ...]:
   102	    return tuple(int(part) for part in version.split("."))
   103	
   104	
   105	def _tags() -> list[tuple[int, ...]] | None:
   106	    """Release tags (vN.N.N only), sorted by number; None when the listing failed or is empty."""
   107	    code, out = _run(["git", "ls-remote", "--tags", "origin"])
   108	    if code != 0 or not out.strip():
   109	        return None
   110	    found = set()
   111	    for line in out.splitlines():
   112	        ref = line.split("\t")[-1].strip().removeprefix("refs/tags/")
   113	        match = _TAG.fullmatch(ref)  # drops v3.9, archive/... and peeled ^{} lines
   114	        if match:
   115	            found.add(tuple(int(part) for part in match.groups()))
   116	    return sorted(found)
   117	
   118	
   119	def _context(version: str | None) -> tuple[int | None, dict]:
   120	    """The refusals every call shares, in order: roles, origin, version shape."""
   121	    roles = _roles()
   122	    if roles is None:
   123	        return refuse(
   124	            "no_role",
   125	            "the role file .github/branch-roles.conf is missing or lacks a role; run this "
   126	            "from an IronClaude checkout",
   127	            version=version,
   128	        ), {}
   129	    repo = _origin()
   130	    if repo is None:
   131	        return refuse(
   132	            "origin",
   133	            "origin must be your GitHub fork and not the upstream project; fix the origin remote",
   134	            version=version,
   135	        ), {}
   136	    if version is not None and not _VERSION.fullmatch(version):
   137	        return refuse(
   138	            "bad_version",
   139	            f"{version!r} is not N.N.N (no leading v); type a version such as 6.2.0",
   140	        ), {}
   141	    return None, {"roles": roles, "repo": repo, "base": roles["development"]}
   142	
   143	
   144	def cmd_propose(args: argparse.Namespace) -> int:
   145	    version = args.version
   146	    code, ctx = _context(version)
   147	    if code is not None:
   148	        return code
   149	    tags = _tags()
   150	    if tags is None:
   151	        return refuse(
   152	            "tag_list_failed",
   153	            "the tag list of origin could not be read (empty or failed); check the network "
   154	            "and the origin remote, then rerun",
   155	            version=version,
   156	        )
   157	    if version is not None:
   158	        newest = ".".join(map(str, tags[-1])) if tags else "none"
   159	        if tags and _vt(version) < tags[-1]:
   160	            return refuse(
   161	                "not_above",
   162	                f"{version} is below the newest release tag v{newest}; choose a higher version",
   163	                version=version,
   164	            )
   165	        if _vt(version) in tags:
   166	            return refuse(
   167	                "tag_exists",
   168	                f"tag v{version} already exists; start the next release with /sc:release-prep "
   169	                "and no version to get a proposal",
   170	                version=version,
   171	            )
   172	    return emit(
   173	        "PROPOSED",
   174	        f"/sc:release-prep {version}" if version else "/sc:release-prep X.Y.Z",
   175	        version=version,
   176	        base=ctx["base"],
   177	    )
   178	
   179	
   180	def _leg_version_format(ctx: dict) -> tuple[bool, str]:
   181	    tags = _tags()
   182	    if not _VERSION.fullmatch(ctx["version"]):
   183	        return False, "the version is not N.N.N"
   184	    newest = tags[-1] if tags else (0, 0, 0)
   185	    ok = _vt(ctx["version"]) > newest
   186	    return ok, f"newest release tag is v{'.'.join(map(str, newest))}"
   187	
   188	
   189	LEGS = [("version_format", _leg_version_format)]
   190	
   191	
   192	def cmd_check(args: argparse.Namespace) -> int:
   193	    code, ctx = _context(args.version)
   194	    if code is not None:
   195	        return code
   196	    ctx.update(
   197	        version=args.version, pr=args.pr, ref=args.base or f"origin/{ctx['base']}"
   198	    )
   199	    failed = None
   200	    for name, leg in LEGS:
   201	        ok, detail = leg(ctx)
   202	        print(f"CHECK {name} {'pass' if ok else 'fail'} {detail}")
   203	        failed = failed or (None if ok else name)
   204	    if failed:
   205	        return emit(
   206	            "CHECK_FAILED",
   207	            f"repair the {failed} leg and run check again",
   208	            version=args.version,
   209	            base=ctx["base"],
   210	            leg=failed,
   211	        )
   212	    return emit(
   213	        "CHECKED_OK",
   214	        "stage and commit the five prep paths",
   215	        version=args.version,
   216	        base=ctx["base"],
   217	    )
   218	
   219	
   220	def main(argv: list[str] | None = None) -> int:
   221	    parser = argparse.ArgumentParser(
   222	        prog="release_prep.py", description=__doc__.split("\n\n")[0]
   223	    )
   224	    sub = parser.add_subparsers(dest="cmd", required=True)
   225	    propose = sub.add_parser(
   226	        "propose", help="where does prep stand; with no version, propose one"
   227	    )
   228	    propose.add_argument("version", nargs="?")
   229	    propose.add_argument(
   230	        "--pr", type=int, help="the prep PR number, when its title is not the fixed one"
   231	    )
   232	    check = sub.add_parser(
   233	        "check", help="run the eight legs on the tree or on a merged prep PR"
   234	    )
   235	    check.add_argument("version")
   236	    where = check.add_mutually_exclusive_group()
   237	    where.add_argument("--base", help="the ref whose [Unreleased] entries must be kept")
   238	    where.add_argument(
   239	        "--pr", type=int, help="the merged prep PR; legs read its merge commit"
   240	    )
   241	    args = parser.parse_args(argv)
   242	    _run(["git", "fetch", "origin", "--tags", "--quiet"])
   243	    return cmd_propose(args) if args.cmd == "propose" else cmd_check(args)
   244	
   245	
   246	if __name__ == "__main__":
   247	    sys.exit(main())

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
