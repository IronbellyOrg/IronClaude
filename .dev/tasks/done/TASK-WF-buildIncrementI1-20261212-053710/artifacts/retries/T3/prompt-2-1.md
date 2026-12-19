c34b3605e0be484630cf86305ff58db39fd5e2f7
Review one task for spec compliance.

Task brief: ## Task 3: Build the key, table, render and branch-role modules

Depends on: Task 1

Create `<skill>/scripts/lib/keys.py` (the only code that builds or parses `<KEY>-<number>` display keys and issue identities by repository node id and number, design section 7 "Identity"), `<skill>/scripts/lib/tables.py` (the only TSV reader and writer, driven by `data/tsv-schemas.json`, closed values enforced, [REQ 8.4]), `<skill>/scripts/lib/render.py` (owner-facing names and times from the configured time zone with a label, never a bare issue number, no em dashes; [REQ 8.5]) and `<skill>/scripts/lib/branches.py` (branch roles `daily`, `staging`, `release` resolved from a repository identity file, else the config `branches` map which is refused once an identity file exists, else an approver ruling; the live default branch never resolves a role; design D10 and [REQ 4.6, 4.7]). Create `test_keys.py` and `test_branches.py`.

Acceptance criteria:
- `test_keys.py` shows a key never resolves against another repository, a bare number is refused, and a display key never selects an API target.
- `test_branches.py` shows a role never comes from the live default branch, a config map is refused once an identity file exists, and an unresolved role yields the signal for the `E-ITER-ROLE-UNRESOLVED` wait with the default branch shown as a fact only.
- `tables.py` rejects a row with a value outside a closed list and a file whose header differs from `tsv-schemas.json`; `render.py` has a function that rejects an em dash and a bare issue number, which `test_render_status.py` exercises in Task 26.

AC ids (source order):
T3.AC1: `test_keys.py` shows a key never resolves against another repository, a bare number is refused, and a display key never selects an API target.
T3.AC2: `test_branches.py` shows a role never comes from the live default branch, a config map is refused once an identity file exists, and an unresolved role yields the signal for the `E-ITER-ROLE-UNRESOLVED` wait with the default branch shown as a fact only.
T3.AC3: `tables.py` rejects a row with a value outside a closed list and a file whose header differs from `tsv-schemas.json`; `render.py` has a function that rejects an em dash and a bare issue number, which `test_render_status.py` exercises in Task 26.
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: c34b3605e0be484630cf86305ff58db39fd5e2f7
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/branches.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/branches.py
new file mode 100644
index 000000000..86ca83788
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/branches.py
@@ -0,0 +1,97 @@
+"""Branch role resolution (design D10, REQ 4.6 and 4.7).
+
+Roles are the words `daily`, `staging` and `release`. A role resolves from, in order: (1) the repository's identity file,
+(2) the config `repositories[].branches` map (refused once an identity file exists), (3) an approver `branch-role` ruling.
+The live default branch never resolves a role: it is only a fact shown beside a wait. A role no source resolves is the
+`E-ITER-ROLE-UNRESOLVED` wait (exit 5).
+
+The identity file's name and format are UNVERIFIED (REQ 4.6); this module reads its text as a JSON object whose
+`branch_roles` object maps a role word to a branch name, and leaves fetching the file to lib/gh.py.
+"""
+from __future__ import annotations
+
+import json
+from dataclasses import dataclass
+
+ROLES = ("daily", "staging", "release")
+
+
+class BranchError(Exception):
+    def __init__(self, code: str, message: str):
+        self.code = code
+        self.message = message
+        self.exit_code = 2
+        super().__init__(f"{code}: {message}")
+
+
+@dataclass(frozen=True)
+class Resolved:
+    repo_key: str
+    role: str
+    name: str
+    source: str  # "identity-file@<commit>", "config" or "ruling:<id>"
+
+
+@dataclass(frozen=True)
+class Unresolved:
+    repo_key: str
+    role: str
+    default_branch: str | None  # a fact for the wait text, never a role
+
+    code = "E-ITER-ROLE-UNRESOLVED"
+    exit_code = 5
+
+    def wait_text(self) -> str:
+        shown = f" The repository's live default branch is {self.default_branch}; that is a fact, not a role." if self.default_branch else ""
+        return (f"Repository {self.repo_key} has no {self.role} branch: no identity file entry, no branches entry in the config.{shown}\n"
+                f"DECISION NEEDED: name the {self.role} branch of {self.repo_key} in a branch-role ruling.")
+
+
+def parse_identity_file(text: str, commit: str) -> dict:
+    """{"roles": {role: name}, "commit": commit} from the identity file text; a malformed file is refused."""
+    try:
+        obj = json.loads(text)
+        roles = obj["branch_roles"]
+        if not isinstance(roles, dict):
+            raise TypeError
+    except (ValueError, KeyError, TypeError):
+        raise BranchError("E-ITER-CONFIG-INVALID", "the identity file does not hold a branch_roles object") from None
+    clean = {}
+    for role, name in roles.items():
+        if role in ROLES and isinstance(name, str) and name:
+            clean[role] = name
+    return {"roles": clean, "commit": commit}
+
+
+def resolve(repo_key: str, role: str, identity: dict | None, config_branches: dict | None, rulings: list[dict] | None,
+            default_branch: str | None = None) -> Resolved | Unresolved:
+    """Resolve one role of one repository. `rulings` are rows of rulings.tsv; only `branch-role` rulings for this key count."""
+    if role not in ROLES:
+        raise BranchError("E-ITER-CONFIG-INVALID", f"{role!r} is not a branch role")
+    if identity is not None and config_branches:
+        raise BranchError("E-ITER-CONFIG-INVALID",
+                          f"repositories[{repo_key}].branches is refused because the repository has an identity file")
+    if identity is not None and role in identity.get("roles", {}):
+        return Resolved(repo_key, role, identity["roles"][role], f"identity-file@{identity.get('commit', 'unknown')}")
+    if identity is None and config_branches and role in config_branches:
+        return Resolved(repo_key, role, config_branches[role], "config")
+    # a later ruling for the same key and role replaces an earlier one only when it names it as superseded; the last row wins
+    hit = None
+    for r in rulings or []:
+        if r.get("kind") == "branch-role" and r.get("key") == f"{repo_key}:{role}" and r.get("value"):
+            hit = r
+    if hit is not None:
+        return Resolved(repo_key, role, hit["value"], f"ruling:{hit['id']}")
+    return Unresolved(repo_key, role, default_branch)
+
+
+def resolve_all(repos: list[dict], needed: tuple[str, ...], identities: dict, rulings: list[dict] | None,
+                default_branches: dict | None = None) -> tuple[list[Resolved], list[Unresolved]]:
+    """Every needed role of every configured repository; the unresolved ones become the one wave 0 wait."""
+    done, waits = [], []
+    for repo in repos:
+        key = repo["key"]
+        for role in needed:
+            got = resolve(key, role, identities.get(key), repo.get("branches"), rulings, (default_branches or {}).get(key))
+            (done if isinstance(got, Resolved) else waits).append(got)
+    return done, waits
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/keys.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/keys.py
new file mode 100644
index 000000000..cb79db758
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/keys.py
@@ -0,0 +1,110 @@
+"""Display keys and canonical issue identities (design section 7 "Identity", REQ 2.2).
+
+The only code that builds or parses `<KEY>-<number>` keys and (repository node id, issue number) identities.
+A display key is a nickname for people and file names. It never picks an API target: the target is derived from the
+repository node id of the identity, through the configured repositories.
+"""
+from __future__ import annotations
+
+import re
+from dataclasses import dataclass
+
+RE_KEY = re.compile(r"^([A-Z][A-Z0-9]{1,7})-([1-9][0-9]{0,8})$")
+
+
+class KeysError(Exception):
+    """A key or identity rule was broken. Callers report it as a failed check (exit 1)."""
+
+    def __init__(self, message: str):
+        self.message = message
+        self.exit_code = 1
+        super().__init__(message)
+
+
+@dataclass(frozen=True)
+class Identity:
+    repo_node_id: str
+    number: int
+    issue_node_id: str | None = None
+
+    @property
+    def canonical(self) -> str:
+        return f"{self.repo_node_id}#{self.number}"
+
+
+def format_key(key: str, number: int) -> str:
+    if not re.fullmatch(r"[A-Z][A-Z0-9]{1,7}", key or ""):
+        raise KeysError(f"not a repository key: {key!r}")
+    if isinstance(number, bool) or not isinstance(number, int) or number < 1:
+        raise KeysError(f"not an issue number: {number!r}")
+    return f"{key}-{number}"
+
+
+def parse_key(text: str) -> tuple[str, int]:
+    """Split a display key. A bare number, an offset number and a key with leading zeros are refused."""
+    m = RE_KEY.fullmatch(text or "")
+    if not m:
+        raise KeysError(f"not a display key (<KEY>-<number>): {text!r}")
+    return m.group(1), int(m.group(2))
+
+
+class KeyTable:
+    """The keys of one run: display key <-> identity, checked on build.
+
+    repos: the configured repositories as [{"key": ..., "repo": "owner/name", "node_id": ...}], node ids from `facts.json`.
+    rows: dicts with key, repo_node_id, number, issue_node_id (the columns of keys.tsv).
+    """
+
+    def __init__(self, repos: list[dict], rows: list[dict]):
+        self._repo_by_key = {r["key"]: r for r in repos}
+        self._repo_by_node = {r["node_id"]: r for r in repos}
+        if len(self._repo_by_node) != len(repos):
+            raise KeysError("two configured repositories share one node id")
+        self._by_key: dict[str, Identity] = {}
+        self._by_identity: dict[tuple[str, int], str] = {}
+        for row in rows:
+            key = row["key"]
+            prefix, number = parse_key(key)
+            if prefix not in self._repo_by_key:
+                raise KeysError(f"unknown repository key in {key}")
+            ident = Identity(str(row["repo_node_id"]), int(row["number"]), row.get("issue_node_id") or None)
+            if ident.repo_node_id not in self._repo_by_node:
+                raise KeysError(f"{key}: the repository node id belongs to no configured repository")
+            if self._repo_by_node[ident.repo_node_id]["key"] != prefix:
+                raise KeysError(f"{key}: the node id belongs to a different repository than the key says")
+            if ident.number != number:
+                raise KeysError(f"{key}: the number in the key differs from the number of the issue")
+            if key in self._by_key and self._by_key[key] != ident:
+                raise KeysError(f"{key}: the key maps to two issues")
+            other = self._by_identity.get((ident.repo_node_id, ident.number))
+            if other is not None and other != key:
+                raise KeysError(f"{key} and {other}: two keys for one issue")
+            self._by_key[key] = ident
+            self._by_identity[(ident.repo_node_id, ident.number)] = key
+
+    def resolve(self, text: str) -> Identity:
+        """The identity of a display key; an unknown key or a bare number is refused. Never touches GitHub."""
+        parse_key(text)
+        if text not in self._by_key:
+            raise KeysError(f"unknown key {text}")
+        return self._by_key[text]
+
+    def key_of(self, ident: Identity) -> str:
+        try:
+            return self._by_identity[(ident.repo_node_id, ident.number)]
+        except KeyError:
+            raise KeysError(f"no key for {ident.canonical}") from None
+
+    def repo_of(self, ident: Identity) -> dict:
+        """The configured repository an identity belongs to, by its node id (never by a key prefix)."""
+        try:
+            return self._repo_by_node[ident.repo_node_id]
+        except KeyError:
+            raise KeysError(f"{ident.repo_node_id} is not a configured repository") from None
+
+    def api_target(self, ident: Identity) -> tuple[str, int]:
+        """(owner/name, number) for a read or a write; derived from the node id, so a display key cannot redirect it."""
+        return self.repo_of(ident)["repo"], ident.number
+
+    def keys(self) -> list[str]:
+        return sorted(self._by_key, key=lambda k: (parse_key(k)[0], parse_key(k)[1]))
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py
new file mode 100644
index 000000000..a933e905f
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py
@@ -0,0 +1,81 @@
+"""Owner-facing names and times (design section 7, REQ 8.5).
+
+An issue is always `<repository> #<number> (<one-line title>)` and a pull request `<repository> PR <number> (<one-line
+title>)`; neither is ever a bare number. Times are shown in the configured time zone with its label; logs keep UTC.
+No dash that is wider than a hyphen appears in owner-facing text.
+"""
+from __future__ import annotations
+
+import re
+from datetime import datetime, timezone
+from zoneinfo import ZoneInfo
+
+EM_DASH = chr(0x2014)  # built from the code point so no wide dash character sits in this file
+EN_DASH = chr(0x2013)
+
+_REPO = r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"  # owner/name, the repository as the config names it
+_ISSUE_ANY = re.compile(r"#\d+")
+_PR_ANY = re.compile(r"\bPR \d+")
+
+
+class RenderError(Exception):
+    def __init__(self, message: str):
+        self.message = message
+        super().__init__(message)
+
+
+def one_line(text: str) -> str:
+    return re.sub(r"\s+", " ", (text or "")).strip()
+
+
+def issue_ref(repository: str, number: int, title: str) -> str:
+    return f"{repository} #{int(number)} ({one_line(title)})"
+
+
+def pr_ref(repository: str, number: int, title: str) -> str:
+    return f"{repository} PR {int(number)} ({one_line(title)})"
+
+
+def time_label(iso_utc: str, tz_name: str) -> str:
+    """`2026-12-12 05:56 WET (Europe/Lisbon)` from a UTC timestamp such as 2026-12-12T05:56:00Z."""
+    dt = datetime.fromisoformat(iso_utc.replace("Z", "+00:00"))
+    if dt.tzinfo is None:
+        dt = dt.replace(tzinfo=timezone.utc)
+    local = dt.astimezone(ZoneInfo(tz_name))
+    return f"{local:%Y-%m-%d %H:%M} {local.tzname()} ({tz_name})"
+
+
+def _bare(text: str, any_rx, ok_rx) -> list[str]:
+    """Every number match that is not itself part of a proper `<repository> #<n> (` or `<repository> PR <n> (` reference."""
+    spans = [(m.start(), m.end()) for m in ok_rx.finditer(text)]
+    out = []
+    for m in any_rx.finditer(text):
+        if not any(a <= m.start() and m.end() <= b for a, b in spans):
+            out.append(text[max(0, m.start() - 20): m.end() + 5])
+    return out
+
+
+def problems(text: str) -> list[str]:
+    """Every breach of the owner-facing rules in text: a wide dash, a bare issue number, a bare pull request number.
+
+    Each number is judged on its own: a good reference elsewhere in the text does not excuse it. The repository in a
+    reference is `owner/name`, so an ordinary word before the number does not pass as a repository.
+    """
+    found = []
+    if EM_DASH in text or EN_DASH in text:
+        found.append("a dash wider than a hyphen")
+    issue_ok = re.compile(rf"(?<![A-Za-z0-9._/-]){_REPO} #\d+ \(")
+    pr_ok = re.compile(rf"(?<![A-Za-z0-9._/-]){_REPO} PR \d+ \(")
+    for near in _bare(text, _ISSUE_ANY, issue_ok):
+        found.append(f"a bare issue number near {near!r}")
+    for near in _bare(text, _PR_ANY, pr_ok):
+        found.append(f"a bare pull request number near {near!r}")
+    return found
+
+
+def check_text(text: str) -> str:
+    """Return text unchanged, or refuse it when it holds an em dash or a bare issue or pull request number."""
+    bad = problems(text)
+    if bad:
+        raise RenderError("owner-facing text breaks a rule: " + "; ".join(bad))
+    return text
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
new file mode 100644
index 000000000..d657fd2f0
--- /dev/null
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/tables.py
@@ -0,0 +1,121 @@
+"""The only TSV reader and writer (design section 8 "Library modules", REQ 8.4).
+
+Every run-folder TSV has a header row and a schema in data/tsv-schemas.json. A file is read and written only through
+that schema: the header must equal the schema's columns, every row must have exactly those columns, and a closed column
+accepts only its listed values. No other code opens a TSV.
+"""
+from __future__ import annotations
+
+import json
+import os
+import tempfile
+from pathlib import Path
+
+_SCHEMAS = Path(__file__).resolve().parents[2] / "data" / "tsv-schemas.json"
+with open(_SCHEMAS, encoding="utf-8") as _fh:
+    SCHEMAS: dict = json.load(_fh)["schemas"]
+
+
+class TablesError(Exception):
+    def __init__(self, message: str):
+        self.message = message
+        self.exit_code = 1
+        super().__init__(message)
+
+
+def schema(name: str) -> dict:
+    """The schema of a TSV by file name (`selection.tsv`) or by run-relative path (`plan/selection.tsv`)."""
+    base = os.path.basename(name)
+    if base not in SCHEMAS:
+        raise TablesError(f"no schema for {name}")
+    return SCHEMAS[base]
+
+
+def _cell(value, column: str) -> str:
+    text = "" if value is None else str(value)
+    if "\t" in text or "\n" in text or "\r" in text:
+        raise TablesError(f"column {column}: a value holds a tab or a line break")
+    return text
+
+
+def check_row(name: str, row: dict) -> dict:
+    """Return the row as strings, in schema order; refuse a missing or unknown column or a value outside a closed list."""
+    sc = schema(name)
+    cols = sc["columns"]
+    for k in row:
+        if k not in cols:
+            raise TablesError(f"{os.path.basename(name)}: unknown column {k}")
+    out = {}
+    for c in cols:
+        if c not in row:
+            raise TablesError(f"{os.path.basename(name)}: column {c} is missing")
+        text = _cell(row[c], c)
+        closed = sc["closed"].get(c)
+        if closed is not None and text not in closed:
+            raise TablesError(f"{os.path.basename(name)}: column {c}: {text!r} is not one of {closed}")
+        out[c] = text
+    return out
+
+
+def read(path: str | os.PathLike, name: str | None = None) -> list[dict]:
+    p = Path(path)
+    sc = schema(name or p.name)
+    lines = p.read_text(encoding="utf-8").split("\n")
+    if lines and lines[-1] == "":
+        lines.pop()
+    if not lines:
+        raise TablesError(f"{p.name}: the file is empty (no header row)")
+    header = lines[0].split("\t")
+    if header != sc["columns"]:
+        raise TablesError(f"{p.name}: the header differs from the schema: {header} against {sc['columns']}")
+    rows = []
+    for n, line in enumerate(lines[1:], 2):
+        cells = line.split("\t")
+        if len(cells) != len(sc["columns"]):
+            raise TablesError(f"{p.name} line {n}: {len(cells)} columns, expected {len(sc['columns'])}")
+        row = dict(zip(sc["columns"], cells))
+        check_row(name or p.name, row)
+        rows.append(row)
+    return rows
+
+
+def _text(sc: dict, rows: list[dict]) -> str:
+    out = ["\t".join(sc["columns"])]
+    for r in rows:
+        out.append("\t".join(r[c] for c in sc["columns"]))
+    return "\n".join(out) + "\n"
+
+
+def write(path: str | os.PathLike, rows: list[dict], name: str | None = None) -> bool:
+    """Write the whole file atomically. Returns False and touches nothing when the bytes would not change."""
+    p = Path(path)
+    sc = schema(name or p.name)
+    checked = [check_row(name or p.name, r) for r in rows]
+    data = _text(sc, checked)
+    if p.exists() and p.read_text(encoding="utf-8") == data:
+        return False
+    p.parent.mkdir(parents=True, exist_ok=True)
+    fd, tmp = tempfile.mkstemp(dir=p.parent, prefix=".tmp-", suffix=".tsv")
+    try:
+        with os.fdopen(fd, "w", encoding="utf-8") as fh:
+            fh.write(data)
+        os.replace(tmp, p)
+    except BaseException:
+        if os.path.exists(tmp):
+            os.unlink(tmp)
+        raise
+    return True
+
+
+def append(path: str | os.PathLike, row: dict, name: str | None = None) -> None:
+    """Append one row to an append-only file; the file is created with its header when absent."""
+    p = Path(path)
+    sc = schema(name or p.name)
+    checked = check_row(name or p.name, row)
+    if not p.exists():
+        write(p, [checked], name)
+        return
+    existing = read(p, name)  # refuses a file whose header or rows are wrong
+    del existing
+    with open(p, "a", encoding="utf-8") as fh:
+        fh.write("\t".join(checked[c] for c in sc["columns"]) + "\n")
diff --git a/tests/skills/iteration_plan/test_branches.py b/tests/skills/iteration_plan/test_branches.py
new file mode 100644
index 000000000..a1de56e95
--- /dev/null
+++ b/tests/skills/iteration_plan/test_branches.py
@@ -0,0 +1,76 @@
+"""branches.py: roles resolve from the identity file, the config map or a ruling, never the live default branch."""
+import json
+import sys
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+from lib import branches  # noqa: E402
+
+IDENT = branches.parse_identity_file(json.dumps({"branch_roles": {"daily": "dev-line", "release": "ship-line", "other": "x"}}), "abc123")
+
+
+def test_identity_file_resolves_first_and_keeps_its_source():
+    got = branches.resolve("WEB", "daily", IDENT, None, [])
+    assert got == branches.Resolved("WEB", "daily", "dev-line", "identity-file@abc123")
+    assert "other" not in IDENT["roles"]  # only the three role words are kept
+
+
+def test_config_map_resolves_when_there_is_no_identity_file():
+    got = branches.resolve("WEB", "daily", None, {"daily": "cfg-line"}, [])
+    assert got == branches.Resolved("WEB", "daily", "cfg-line", "config")
+
+
+def test_a_config_map_is_refused_once_an_identity_file_exists():
+    with pytest.raises(branches.BranchError) as ei:
+        branches.resolve("WEB", "daily", IDENT, {"daily": "cfg-line"}, [])
+    assert ei.value.code == "E-ITER-CONFIG-INVALID"
+    # the identity file alone, and an empty map beside it, are fine
+    assert branches.resolve("WEB", "release", IDENT, {}, []).name == "ship-line"
+
+
+def test_ruling_resolves_last_and_the_last_row_wins():
+    rulings = [{"id": "r1", "kind": "branch-role", "key": "WEB:staging", "value": "first"},
+               {"id": "r2", "kind": "branch-role", "key": "WEB:staging", "value": "second"},
+               {"id": "r3", "kind": "branch-role", "key": "DOCS:staging", "value": "elsewhere"},
+               {"id": "r4", "kind": "note", "key": "WEB:staging", "value": "ignored"}]
+    got = branches.resolve("WEB", "staging", None, None, rulings)
+    assert got == branches.Resolved("WEB", "staging", "second", "ruling:r2")
+    # the identity file outranks a ruling for a role it holds
+    assert branches.resolve("WEB", "daily", IDENT, None, [{"id": "r9", "kind": "branch-role", "key": "WEB:daily", "value": "x"}]).source.startswith("identity-file")
+
+
+def test_a_role_never_comes_from_the_live_default_branch():
+    got = branches.resolve("WEB", "daily", None, None, [], default_branch="trunk")
+    assert isinstance(got, branches.Unresolved)
+    assert got.default_branch == "trunk"
+    assert not hasattr(got, "name")
+    # a role the identity file does not hold is not filled from the default branch either
+    got = branches.resolve("WEB", "staging", IDENT, None, [], default_branch="trunk")
+    assert isinstance(got, branches.Unresolved)
+
+
+def test_unresolved_role_is_the_wait_with_the_default_branch_as_a_fact_only():
+    got = branches.resolve("WEB", "daily", None, None, [], default_branch="trunk")
+    assert got.code == "E-ITER-ROLE-UNRESOLVED" and got.exit_code == 5
+    text = got.wait_text()
+    assert "live default branch is trunk" in text and "a fact, not a role" in text
+    assert text.splitlines()[-1].startswith("DECISION NEEDED:")
+    assert "default branch" not in branches.resolve("WEB", "daily", None, None, []).wait_text()
+
+
+def test_resolve_all_groups_the_waits():
+    repos = [{"key": "WEB", "branches": {"daily": "a"}}, {"key": "DOCS"}]
+    done, waits = branches.resolve_all(repos, ("daily",), {}, [], {"DOCS": "main-ish"})
+    assert [d.repo_key for d in done] == ["WEB"] and [w.repo_key for w in waits] == ["DOCS"]
+    assert waits[0].default_branch == "main-ish"
+
+
+def test_identity_file_text_and_roles_are_checked():
+    for bad in ("not json", "[]", json.dumps({"x": 1}), json.dumps({"branch_roles": []})):
+        with pytest.raises(branches.BranchError):
+            branches.parse_identity_file(bad, "c")
+    with pytest.raises(branches.BranchError):
+        branches.resolve("WEB", "main", None, None, [])
diff --git a/tests/skills/iteration_plan/test_keys.py b/tests/skills/iteration_plan/test_keys.py
new file mode 100644
index 000000000..573bfec3f
--- /dev/null
+++ b/tests/skills/iteration_plan/test_keys.py
@@ -0,0 +1,82 @@
+"""keys.py: display keys and canonical identities (design section 7 "Identity")."""
+import sys
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+from lib import keys  # noqa: E402
+
+REPOS = [
+    {"key": "WEB", "repo": "sample-org/web", "node_id": "R_web"},
+    {"key": "DOCS", "repo": "sample-org/docs", "node_id": "R_docs"},
+]
+
+
+def row(key, node, number, issue_node="I_x"):
+    return {"key": key, "repo_node_id": node, "number": number, "issue_node_id": issue_node}
+
+
+def table(*rows):
+    return keys.KeyTable(REPOS, list(rows))
+
+
+def test_same_number_in_two_repositories_resolves_to_two_targets():
+    t = table(row("WEB-12", "R_web", 12, "I_1"), row("DOCS-12", "R_docs", 12, "I_2"))
+    a, b = t.resolve("WEB-12"), t.resolve("DOCS-12")
+    assert a != b and a.canonical == "R_web#12" and b.canonical == "R_docs#12"
+    assert t.api_target(a) == ("sample-org/web", 12)
+    assert t.api_target(b) == ("sample-org/docs", 12)
+    assert t.key_of(a) == "WEB-12"
+
+
+def test_a_key_never_resolves_against_another_repository():
+    # the node id of the row belongs to the docs repository but the key says WEB
+    with pytest.raises(keys.KeysError, match="different repository"):
+        table(row("WEB-12", "R_docs", 12))
+    with pytest.raises(keys.KeysError, match="different repository"):
+        table(row("DOCS-7", "R_web", 7))
+    with pytest.raises(keys.KeysError, match="no configured repository"):
+        table(row("WEB-12", "R_other", 12))
+    # beside the passing case
+    assert table(row("WEB-12", "R_web", 12)).resolve("WEB-12").repo_node_id == "R_web"
+
+
+def test_a_bare_number_is_refused():
+    for bad in ("12", "#12", "20013", "WEB-012", "WEB-0", "web-12", "WEB12", "", None):
+        with pytest.raises(keys.KeysError):
+            keys.parse_key(bad)
+    t = table(row("WEB-12", "R_web", 12))
+    for bad in ("12", "12 ", "WEB-13"):
+        with pytest.raises(keys.KeysError):
+            t.resolve(bad)
+    assert keys.parse_key("WEB-12") == ("WEB", 12)
+    assert keys.format_key("WEB", 12) == "WEB-12"
+    for bad_args in (("web", 1), ("WEB", 0), ("WEB", True), ("WEB", "1")):
+        with pytest.raises(keys.KeysError):
+            keys.format_key(*bad_args)
+
+
+def test_a_display_key_never_selects_an_api_target():
+    t = table(row("WEB-12", "R_web", 12))
+    # the only way to a target is through an identity, whose repository comes from the node id
+    assert not any(n for n in dir(t) if "target" in n and n != "api_target")
+    with pytest.raises((keys.KeysError, AttributeError)):
+        t.api_target("WEB-12")  # a key text is not an identity
+    forged = keys.Identity("R_docs", 12)  # same number, other repository: the target follows the node id, not the number
+    assert t.api_target(forged) == ("sample-org/docs", 12)
+    with pytest.raises(keys.KeysError):
+        t.api_target(keys.Identity("R_missing", 12))
+
+
+def test_consistency_rules_of_the_table():
+    with pytest.raises(keys.KeysError, match="share one node id"):
+        keys.KeyTable(REPOS + [{"key": "WEB2", "repo": "sample-org/web2", "node_id": "R_web"}], [])
+    with pytest.raises(keys.KeysError, match="maps to two issues"):
+        table(row("WEB-12", "R_web", 12, "I_1"), row("WEB-12", "R_web", 12, "I_2"))
+    with pytest.raises(keys.KeysError, match="unknown repository key"):
+        table(row("NOPE-1", "R_web", 1))
+    with pytest.raises(keys.KeysError, match="number in the key"):
+        table(row("WEB-12", "R_web", 13))
+    assert table(row("WEB-12", "R_web", 12), row("WEB-3", "R_web", 3)).keys() == ["WEB-3", "WEB-12"]
diff --git a/tests/skills/iteration_plan/test_render.py b/tests/skills/iteration_plan/test_render.py
new file mode 100644
index 000000000..0a4baa0f2
--- /dev/null
+++ b/tests/skills/iteration_plan/test_render.py
@@ -0,0 +1,45 @@
+"""render.py: owner-facing names and times; a bare issue number and an em dash are rejected."""
+import sys
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+from lib import render  # noqa: E402
+
+GOOD_ISSUE = "sample-org/web #5 (Fix the login)"
+GOOD_PR = "sample-org/web PR 9 (Add the login)"
+
+
+def test_proper_references_pass_and_are_built_by_the_helpers():
+    assert render.issue_ref("sample-org/web", 5, "Fix  the\nlogin") == GOOD_ISSUE
+    assert render.pr_ref("sample-org/web", 9, "Add the login") == GOOD_PR
+    assert render.check_text(f"See {GOOD_ISSUE} and {GOOD_PR}.") == f"See {GOOD_ISSUE} and {GOOD_PR}."
+
+
+@pytest.mark.parametrize("text", [
+    "#5",
+    "issue #5 is open",
+    "by #7 (the fix)",
+    f"{GOOD_ISSUE} is blocked by #7",          # a good reference in the same line does not excuse the bare one
+    f"#7 comes before {GOOD_ISSUE}",
+    f"{GOOD_PR} follows PR 3",
+    "PR 3",
+    "web #5 (no owner in the repository name)",
+])
+def test_a_bare_number_is_rejected_even_beside_a_good_reference(text):
+    with pytest.raises(render.RenderError):
+        render.check_text(text)
+
+
+@pytest.mark.parametrize("dash", [render.EM_DASH, render.EN_DASH])
+def test_a_wide_dash_is_rejected(dash):
+    with pytest.raises(render.RenderError, match="dash"):
+        render.check_text(f"left{dash}right")
+    assert render.check_text("left-right") == "left-right"
+
+
+def test_time_is_shown_in_the_configured_zone_with_its_label():
+    assert render.time_label("2026-07-01T12:00:00Z", "Europe/Lisbon") == "2026-07-01 13:00 WEST (Europe/Lisbon)"
+    assert render.time_label("2026-12-12T12:00:00Z", "Europe/Lisbon") == "2026-12-12 12:00 WET (Europe/Lisbon)"
diff --git a/tests/skills/iteration_plan/test_tables.py b/tests/skills/iteration_plan/test_tables.py
new file mode 100644
index 000000000..f7c248a9e
--- /dev/null
+++ b/tests/skills/iteration_plan/test_tables.py
@@ -0,0 +1,70 @@
+"""tables.py: the only TSV reader and writer, driven by data/tsv-schemas.json."""
+import sys
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+from lib import tables  # noqa: E402
+
+RULING = {"id": "R1", "time": "2026-12-12T05:00:00Z", "kind": "include", "key": "WEB-1", "before": "", "value": "",
+          "reason": "owner said so", "source": "chat", "by": "kim", "supersedes": ""}
+
+
+def test_round_trip_and_unchanged_write_touches_nothing(tmp_path):
+    p = tmp_path / "rulings.tsv"
+    assert tables.write(p, [RULING]) is True
+    assert p.read_text().splitlines()[0].split("\t") == tables.schema("rulings.tsv")["columns"]
+    assert tables.read(p) == [RULING]
+    before = p.stat().st_mtime_ns
+    assert tables.write(p, [RULING]) is False and p.stat().st_mtime_ns == before
+
+
+def test_a_value_outside_a_closed_list_is_rejected(tmp_path):
+    with pytest.raises(tables.TablesError, match="not one of"):
+        tables.write(tmp_path / "rulings.tsv", [{**RULING, "kind": "nonsense"}])
+    assert not (tmp_path / "rulings.tsv").exists()
+    tables.write(tmp_path / "rulings.tsv", [{**RULING, "kind": "move"}])  # beside the passing case
+
+
+def test_a_file_whose_header_differs_is_rejected(tmp_path):
+    p = tmp_path / "keys.tsv"
+    p.write_text("key\trepo\n" + "WEB-1\tx\n")
+    with pytest.raises(tables.TablesError, match="header differs"):
+        tables.read(p)
+    p.write_text("")
+    with pytest.raises(tables.TablesError, match="empty"):
+        tables.read(p)
+
+
+def test_wrong_column_count_unknown_column_missing_column_and_tabs(tmp_path):
+    cols = tables.schema("keys.tsv")["columns"]
+    p = tmp_path / "keys.tsv"
+    p.write_text("\t".join(cols) + "\nWEB-1\tonly-two\n")
+    with pytest.raises(tables.TablesError, match="columns, expected"):
+        tables.read(p)
+    good = {c: "" for c in cols} | {"state": "open"}
+    with pytest.raises(tables.TablesError, match="unknown column"):
+        tables.check_row("keys.tsv", {**good, "extra": "x"})
+    with pytest.raises(tables.TablesError, match="is missing"):
+        tables.check_row("keys.tsv", {k: v for k, v in good.items() if k != "title"})
+    with pytest.raises(tables.TablesError, match="tab or a line break"):
+        tables.check_row("keys.tsv", {**good, "title": "a\tb"})
+    with pytest.raises(tables.TablesError, match="no schema"):
+        tables.schema("nope.tsv")
+
+
+def test_append_creates_the_header_and_refuses_a_bad_file(tmp_path):
+    p = tmp_path / "rulings.tsv"
+    tables.append(p, RULING)
+    tables.append(p, {**RULING, "id": "R2"})
+    assert [r["id"] for r in tables.read(p)] == ["R1", "R2"]
+    p.write_text("garbage\n")
+    with pytest.raises(tables.TablesError):
+        tables.append(p, RULING)
+
+
+def test_schema_lookup_by_run_relative_path():
+    assert tables.schema("plan/selection.tsv") is tables.schema("selection.tsv")
+    assert tables.schema("apply-plan.tsv")["columns"][0] == "action id"


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py
index 89371ad01..a933e905f 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py
@@ -10,11 +10,10 @@ import re
 from datetime import datetime, timezone
 from zoneinfo import ZoneInfo
 
-EM_DASH = "—"
-EN_DASH = "–"
+EM_DASH = chr(0x2014)  # built from the code point so no wide dash character sits in this file
+EN_DASH = chr(0x2013)
 
-_ISSUE_OK = re.compile(r"[A-Za-z0-9._/-]+ #\d+ \(")
-_PR_OK = re.compile(r"[A-Za-z0-9._/-]+ PR \d+ \(")
+_REPO = r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"  # owner/name, the repository as the config names it
 _ISSUE_ANY = re.compile(r"#\d+")
 _PR_ANY = re.compile(r"\bPR \d+")
 
@@ -46,17 +45,31 @@ def time_label(iso_utc: str, tz_name: str) -> str:
     return f"{local:%Y-%m-%d %H:%M} {local.tzname()} ({tz_name})"
 
 
+def _bare(text: str, any_rx, ok_rx) -> list[str]:
+    """Every number match that is not itself part of a proper `<repository> #<n> (` or `<repository> PR <n> (` reference."""
+    spans = [(m.start(), m.end()) for m in ok_rx.finditer(text)]
+    out = []
+    for m in any_rx.finditer(text):
+        if not any(a <= m.start() and m.end() <= b for a, b in spans):
+            out.append(text[max(0, m.start() - 20): m.end() + 5])
+    return out
+
+
 def problems(text: str) -> list[str]:
-    """Every breach of the owner-facing rules in text: a wide dash, a bare issue number, a bare pull request number."""
+    """Every breach of the owner-facing rules in text: a wide dash, a bare issue number, a bare pull request number.
+
+    Each number is judged on its own: a good reference elsewhere in the text does not excuse it. The repository in a
+    reference is `owner/name`, so an ordinary word before the number does not pass as a repository.
+    """
     found = []
     if EM_DASH in text or EN_DASH in text:
         found.append("a dash wider than a hyphen")
-    for m in _ISSUE_ANY.finditer(text):
-        if not _ISSUE_OK.search(text[max(0, m.start() - 80): m.end() + 2]):
-            found.append(f"a bare issue number near {text[max(0, m.start() - 20): m.end() + 5]!r}")
-    for m in _PR_ANY.finditer(text):
-        if not _PR_OK.search(text[max(0, m.start() - 80): m.end() + 2]):
-            found.append(f"a bare pull request number near {text[max(0, m.start() - 20): m.end() + 5]!r}")
+    issue_ok = re.compile(rf"(?<![A-Za-z0-9._/-]){_REPO} #\d+ \(")
+    pr_ok = re.compile(rf"(?<![A-Za-z0-9._/-]){_REPO} PR \d+ \(")
+    for near in _bare(text, _ISSUE_ANY, issue_ok):
+        found.append(f"a bare issue number near {near!r}")
+    for near in _bare(text, _PR_ANY, pr_ok):
+        found.append(f"a bare pull request number near {near!r}")
     return found
 
 
diff --git a/tests/skills/iteration_plan/test_render.py b/tests/skills/iteration_plan/test_render.py
new file mode 100644
index 000000000..0a4baa0f2
--- /dev/null
+++ b/tests/skills/iteration_plan/test_render.py
@@ -0,0 +1,45 @@
+"""render.py: owner-facing names and times; a bare issue number and an em dash are rejected."""
+import sys
+from pathlib import Path
+
+import pytest
+
+SKILL = Path(__file__).resolve().parents[3] / "src" / "superclaude" / "skills" / "sc-iteration-plan-protocol"
+sys.path.insert(0, str(SKILL / "scripts"))
+from lib import render  # noqa: E402
+
+GOOD_ISSUE = "sample-org/web #5 (Fix the login)"
+GOOD_PR = "sample-org/web PR 9 (Add the login)"
+
+
+def test_proper_references_pass_and_are_built_by_the_helpers():
+    assert render.issue_ref("sample-org/web", 5, "Fix  the\nlogin") == GOOD_ISSUE
+    assert render.pr_ref("sample-org/web", 9, "Add the login") == GOOD_PR
+    assert render.check_text(f"See {GOOD_ISSUE} and {GOOD_PR}.") == f"See {GOOD_ISSUE} and {GOOD_PR}."
+
+
+@pytest.mark.parametrize("text", [
+    "#5",
+    "issue #5 is open",
+    "by #7 (the fix)",
+    f"{GOOD_ISSUE} is blocked by #7",          # a good reference in the same line does not excuse the bare one
+    f"#7 comes before {GOOD_ISSUE}",
+    f"{GOOD_PR} follows PR 3",
+    "PR 3",
+    "web #5 (no owner in the repository name)",
+])
+def test_a_bare_number_is_rejected_even_beside_a_good_reference(text):
+    with pytest.raises(render.RenderError):
+        render.check_text(text)
+
+
+@pytest.mark.parametrize("dash", [render.EM_DASH, render.EN_DASH])
+def test_a_wide_dash_is_rejected(dash):
+    with pytest.raises(render.RenderError, match="dash"):
+        render.check_text(f"left{dash}right")
+    assert render.check_text("left-right") == "left-right"
+
+
+def test_time_is_shown_in_the_configured_zone_with_its_label():
+    assert render.time_label("2026-07-01T12:00:00Z", "Europe/Lisbon") == "2026-07-01 13:00 WEST (Europe/Lisbon)"
+    assert render.time_label("2026-12-12T12:00:00Z", "Europe/Lisbon") == "2026-12-12 12:00 WET (Europe/Lisbon)"
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC3 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py:55 anchor="render.py has a function that rejects an em dash and a bare issue number" chk=y,n,n,n family=render-bare-number-window first=start origin=new: problems() judges a number against a window, so a bare number beside a good reference passes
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
