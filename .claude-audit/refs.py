"""Audit helper: who mentions each in-scope file. Reads only; writes under .claude-audit/."""

import ast
import collections
import hashlib
import re
import subprocess
from pathlib import Path

OUT = Path(".claude-audit/pass1/input")
OUT.mkdir(parents=True, exist_ok=True)


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


# inventory.txt is not committed; remake it with: sh <skill>/scripts/repo-inventory.sh . 50 > .claude-audit/inventory.txt
# repo-inventory.sh restarts its batch numbers in every domain, so only its file order
# is kept and the files are cut into batches of 50 here.
scope = re.findall(r"^\s+\[batch-\d+\] (.+)$", Path(".claude-audit/inventory.txt").read_text(), re.M)
batches = {i // 50 + 1: scope[i : i + 50] for i in range(0, len(scope), 50)}
scope_set = set(scope)
tracked = [p for p in git("ls-files", "-z").split("\0") if p and not p.startswith(".claude-audit/")]
ignored = set(git("ls-files", "-ci", "--exclude-standard", "-z").split("\0"))

by_suffix = collections.defaultdict(set)
by_base = collections.defaultdict(set)
for p in scope:
    parts = p.split("/")
    by_base[parts[-1]].add(p)
    for i in range(len(parts) - 1):
        by_suffix["/".join(parts[i:])].add(p)

names = {}  # bare component name -> file
modules = {}  # dotted module -> file
for p in scope:
    m = re.match(r"(?:src|plugins)/superclaude/(agents|commands|skills)/(.+)$", p)
    if m and p.startswith("src/"):
        kind, rest = m.groups()
        if kind == "agents" and rest.endswith(".md") and "-" in rest:
            names[rest[:-3]] = p
        elif kind == "commands" and rest.endswith(".md"):
            names["sc:" + rest[:-3]] = p
        elif kind == "skills" and rest.endswith("/SKILL.md") and "-" in rest:
            names[rest.split("/")[0]] = p
    if p.endswith(".py"):
        mod = p[:-3].removesuffix("/__init__").replace("/", ".")
        modules[mod] = p
        if mod.startswith("src."):
            modules[mod[4:]] = p

live = collections.defaultdict(dict)  # target -> {referrer: (line, how)}
record = collections.defaultdict(set)


def credit(target, ref, line, how):
    if target == ref:
        return
    if ref.startswith(".dev/"):
        record[target].add(ref)
    else:
        live[target].setdefault(ref, (line, how))


def resolve_module(mod, ref):
    if mod in modules:
        return modules[mod]
    base = ref.rsplit("/", 1)[0].replace("/", ".") if "/" in ref else ""
    while base:  # sibling imports and sys.path inserts of a parent folder
        if f"{base}.{mod}" in modules:
            return modules[f"{base}.{mod}"]
        base = base.rpartition(".")[0]
    return None


TOKEN = re.compile(r"[A-Za-z0-9_.\-/:]+")
skipped = []
for ref in tracked:
    path = Path(ref)
    if path.is_symlink() or not path.is_file():
        continue
    data = path.read_bytes()
    if b"\0" in data[:4096]:
        continue
    if len(data) > 20_000_000:
        skipped.append(ref)
        continue
    text = data.decode("utf-8", "replace")
    seen = set()
    for lineno, line in enumerate(text.split("\n"), 1):
        for raw in TOKEN.findall(line):
            if raw in seen:
                continue
            seen.add(raw)
            tok = raw.strip(".:-/")
            if tok in names:
                credit(names[tok], ref, lineno, "name")
            tok = tok.split(":")[0].strip("./-") if not tok.startswith("sc:") else tok
            if "/" in tok:
                parts = tok.split("/")
                if tok in scope_set:
                    credit(tok, ref, lineno, "path")
                for i in range(len(parts) - 1):
                    hit = by_suffix.get("/".join(parts[i:]))
                    if hit:
                        for t in hit:
                            credit(t, ref, lineno, "path" if len(hit) == 1 else "ambiguous-path")
                        break
            base = tok.rsplit("/", 1)[-1]
            hit = by_base.get(base)
            if hit and "." in base:
                if base in scope_set and base == tok:
                    credit(base, ref, lineno, "path")
                elif len(hit) == 1:
                    credit(next(iter(hit)), ref, lineno, "basename")
                elif "/" not in tok:
                    here = ref.rsplit("/", 1)[0] + "/" + base if "/" in ref else base
                    if here in hit:
                        credit(here, ref, lineno, "same-folder-name")
            if "." in tok and "/" not in tok:
                parts = tok.split(".")
                for n in range(len(parts), 1, -1):
                    if ".".join(parts[:n]) in modules:
                        credit(modules[".".join(parts[:n])], ref, lineno, "dotted")
                        break
    if ref.endswith(".py"):
        try:
            tree = ast.parse(text)
        except (SyntaxError, ValueError):
            continue
        for node in ast.walk(tree):
            wanted = []
            if isinstance(node, ast.Import):
                wanted = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom):
                mod = node.module or ""
                if node.level:
                    pkg = ref[:-3].split("/")[: -node.level]
                    mod = ".".join(pkg + ([mod] if mod else []))
                wanted = [mod] + [f"{mod}.{a.name}" for a in node.names]
            for mod in wanted:
                target = resolve_module(mod, ref)
                if target:
                    credit(target, ref, node.lineno, "import")


def flags(p, data):
    out = []
    name = p.rsplit("/", 1)[-1]
    if p.startswith("tests/") or "/tests/" in p:
        if re.match(r"(test_.*|.*_test)\.py$", name) or name == "conftest.py":
            out.append("pytest-discovered")
        if "/fixtures/" in p:
            out.append("test-fixture")
    if name in ("__init__.py", "__main__.py"):
        out.append("package-marker")
    if re.match(r"src/superclaude/(agents|commands|skills|core|hooks|templates|modes|mcp|scripts)/", p):
        out.append("shipped-by-installer")
    if p.startswith("plugins/superclaude/"):
        out.append("plugin-mirror")
    if p in ignored:
        out.append("TRACKED-BUT-GITIGNORED")
    if not data.strip():
        out.append("EMPTY")
    return out


hashes = collections.defaultdict(list)
contents = {}
for p in scope:
    f = Path(p)
    contents[p] = f.read_bytes() if f.is_file() else b""
    if len(contents[p]) > 100:
        hashes[hashlib.sha256(contents[p]).hexdigest()].append(p)
twins = {p: [q for q in g if q != p] for g in hashes.values() if len(g) > 1 for p in g}

CODE = re.compile(r"\.(py|sh|toml|ya?ml|json|js|ts)$|(^|/)Makefile$")
candidates = []
for num, files in batches.items():
    rows = []
    for p in files:
        refs = sorted(live[p].items(), key=lambda kv: (not CODE.search(kv[0]), kv[1][1].startswith("ambig"), kv[0]))
        cites = "; ".join(f"{r}:{n} ({how})" for r, (n, how) in refs[:3]) or "none"
        fl = flags(p, contents[p])
        twin = twins.get(p, [])
        rows.append(
            f"{p}\n  live_referrers={len(refs)} [{cites}]\n  dev_record_referrers={len(record[p])}"
            f" flags={','.join(fl) or '-'} identical_copy={twin[0] if twin else '-'}"
        )
        if not refs and not {"pytest-discovered", "package-marker"} & set(fl):
            candidates.append(f"{num}\t{p}\t{len(record[p])}\t{','.join(fl) or '-'}")
    (OUT / f"batch-{num:02d}.txt").write_text("\n".join(rows) + "\n")
Path(".claude-audit/pass1/zero-live-referrers.tsv").write_text("\n".join(candidates) + "\n")

print("scope", len(scope), "batches", len(batches), "tracked searched", len(tracked))
print("zero-live-referrers", len(candidates))
print("tracked-but-gitignored in scope", len(scope_set & ignored), "all tracked", len(ignored - {""}))
print("identical-copy files", len(twins), "empty", sum(not contents[p].strip() for p in scope))
print("skipped >20MB", skipped)
