"""Run every statement of the part 05 section of LEFT-OUT-RULES.md on made-up folders, clause by clause.

Run from the repository root: uv run python <this file>. Prints one line per clause and exits 1 on a miss.
"""

import hashlib
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

W = Path.cwd()
F = W / ".dev/eval-workspaces/exp-find-then-disprove"
sys.path[:0] = [str(F), str(F / "tests")]

import test_freeze as t  # noqa: E402
from ftd import freeze, score  # noqa: E402

import superclaude  # noqa: E402

MISSES = []


def check(clause, held):
    print(f"{'ok  ' if held else 'MISS'} {clause}")
    if not held:
        MISSES.append(clause)


def refuses(call, kind=freeze.Refused):
    try:
        call()
    except kind:
        return True
    return False


def made(git=True):
    tree = t.Tree(Path(tempfile.mkdtemp()) / "repo")
    if git:
        t.git(tree.repo, "init", "-b", "main")
        t.commit(tree)
    superclaude.__file__ = str(tree.repo / "src/superclaude/__init__.py")
    return tree


def run(tree, study="s1"):
    return freeze.freeze(tree.repo, tree.experiment, study)


def names(tree):
    return set(freeze.frozen_set(tree.repo, tree.experiment))


def verify(tree, root_hash, study="s1"):
    return freeze.verify(tree.repo, tree.experiment, study, root_hash)


tree = made()
tree.write(tree.path("cases/pilot/p01/task.md"), "pilot")
tree.write(tree.path("ftd/deep/more.py"), "")
tree.write(tree.path("ftd/note.txt"), "")
tree.write(tree.path("draw/tool.py"), "")
found = names(tree)
check("P1 the five named files", all(tree.relative(name) in found for name in t.REQUIRED))
check("P1 scored cases and prompts", {tree.relative(t.CASE), tree.relative(t.PROMPT)} <= found)
check("P1 every ftd python file and every top python file", {"exp/ftd/deep/more.py", "exp/score_study.py"} <= found)
check("P1 nothing else: no pilot case, no other file", not found & {"exp/cases/pilot/p01/task.md", "exp/ftd/note.txt", "exp/draw/tool.py"})
for name in t.REQUIRED:
    one = made()
    one.path(name).unlink()
    check(f"P1 refused without {name}", refuses(lambda: run(one)))
for name in (t.CASE, t.PROMPT):
    one = made()
    one.path(name).unlink()
    check(f"P1 refused with an empty folder of {name}", refuses(lambda: run(one)))

tree = made()
found = names(tree)
check("P2 a direct import and its package files", {t.IMPORTED, "src/superclaude/__init__.py", "src/superclaude/cli/__init__.py"} <= found)
check("P2 the fixed list", set(t.FIXED) <= found and len(t.FIXED) == 9)
one = made()
one.write(one.path("ftd/extra.py"), "import superclaude.absent\n")
check("P2 an import that is no file refuses", refuses(lambda: run(one)))
for name in t.FIXED:
    one = made()
    one.path(name).unlink()
    check(f"P2 refused without {name}", refuses(lambda: run(one)))

tree = made()
record = run(tree)
files = record["files"]
lines = "".join(f"{name}\0{hashlib.sha256((tree.repo / name).read_bytes()).hexdigest()}\n" for name in sorted(files))
check("P3 the root hash", record["root_hash"] == hashlib.sha256(lines.encode()).hexdigest())
check("P3 without the study name", run(tree, "s2")["root_hash"] == record["root_hash"])
saved = json.loads(tree.path("plan/freeze.json").read_text())
check("P4 the keys, sorted", list(saved) == ["files", "format", "root_hash", "study"])
before = tree.path("plan/freeze.json").read_bytes()
held = os.replace
os.replace = lambda *a: (_ for _ in ()).throw(OSError("stop"))
check("P4 a failed replace keeps the old file", refuses(lambda: run(tree, "s3"), OSError) and tree.path("plan/freeze.json").read_bytes() == before)
os.replace = held
check("P4 plain study names", all(refuses(lambda s=s: run(made(), s)) for s in ("", "-a", ".a", "a/b", "a b")) and bool(run(made(), "A.b_c-1")))

tree = made()
root = run(tree)["root_hash"]
tree.path(t.CASE).write_text("x")
check("P5 expected values come back", verify(tree, root) == {"passed": False, "first_differing_file": tree.relative(t.CASE), "study": "s1", "root_hash": root})
freeze_name = tree.relative("plan/freeze.json")
check("P5 other study names the freeze file", verify(tree, root, "s9")["first_differing_file"] == freeze_name)
check("P5 other root hash names the freeze file", verify(tree, "0" * 64)["first_differing_file"] == freeze_name)
good = tree.path("plan/freeze.json").read_text()
data = json.loads(good)
data["files"][next(iter(data["files"]))] = "0" * 64
tree.path("plan/freeze.json").write_text(json.dumps(data))
check("P5 a root hash that does not follow from files", verify(tree, root)["first_differing_file"] == freeze_name)
tree.path("plan/freeze.json").write_text("{")
check("P5 unreadable freeze file", verify(tree, root)["first_differing_file"] == freeze_name)
tree.path("plan/freeze.json").unlink()
check("P5 missing freeze file", verify(tree, root)["first_differing_file"] == freeze_name)
tree.path("plan/freeze.json").write_text(good)
tree.write(tree.path("cases/scored/a.md"), "new")
check("P5 recorded files before new ones", verify(tree, root)["first_differing_file"] == tree.relative(t.CASE))
tree = made()
root = run(tree)["root_hash"]
tree.path("prompts/link").symlink_to(tree.repo)
check("P5 and P6 a link is named at verify", verify(tree, root)["first_differing_file"] == tree.relative("prompts/link"))


def used(change, study="s1", git=True):
    one = made(git)
    change(one)
    return refuses(lambda: run(one, study))


def marker_then_gone(tree):
    t.git(tree.repo, "switch", "-c", "side")
    tree.write(tree.path("markers/s1.json"), "{}")
    t.commit(tree)
    t.git(tree.repo, "switch", "main")


check("P6 marker on disk", used(lambda x: x.write(x.path("markers/s1.json"), "{}")))
check("P6 marker in a commit of another branch", used(marker_then_gone))
tree = made()
clone = tree.repo.parent / "clone"
t.git(tree.repo, "commit", "--allow-empty", "-m", "second")
t.git(tree.repo.parent, "clone", "--depth", "1", f"file://{tree.repo}", str(clone))
check("P6 shallow clone", refuses(lambda: freeze.freeze(clone, clone / "exp", "s1")))
check("P6 file under private", used(lambda x: x.write(x.path("private/s1/a/b"), "")))
check("P6 link under private", used(lambda x: (x.path("private/s1").mkdir(parents=True), x.path("private/s1/l").symlink_to("/nowhere"))))


def row(scored):
    def change(tree):
        t.rows.__globals__["STUDY"] = "s1"
        t.rows(tree, scored)

    return change


check("P6 scored row", used(row(True)))
check("P6 unscored row is accepted", not used(row(False)))
check("P6 unreadable rows", used(lambda x: x.write(x.path("results/s1/rows.jsonl"), "no")))
os.environ["GIT_CEILING_DIRECTORIES"] = tempfile.gettempdir()
check("P6 outside a repository", used(lambda x: None, git=False))
for folder in ("cases/scored", "prompts", "ftd"):
    check(f"P6 link under {folder} at freeze", used(lambda x, f=folder: x.path(f"{f}/link").symlink_to(x.repo)))

tree = made()
record = run(tree)
marker = tree.path("markers/s1.json")
check("P7 marker content", json.loads(marker.read_text()) == {"study": "s1", "root_hash": record["root_hash"]})
text = marker.read_text()
check("P7 a marker is never replaced", refuses(lambda: freeze._write_marker(marker, "s1", "x"), OSError) and marker.read_text() == text)
for earlier in (False, True):
    one = made()
    if earlier:
        run(one, "first")
    path = one.path("plan/freeze.json")
    old = path.read_bytes() if path.exists() else None
    held, os.link = os.link, lambda *a: (_ for _ in ()).throw(OSError("full"))
    order = refuses(lambda: run(one, "s2"), OSError)
    os.link = held
    check(f"P7 failed marker write, earlier freeze file {earlier}", order and (path.read_bytes() if path.exists() else None) == old and not one.path("markers/s2.json").exists())
order = []
held_write, held_marker = freeze.write_freeze, freeze._write_marker
freeze.write_freeze = lambda *a: order.append("freeze file") or held_write(*a)
freeze._write_marker = lambda *a: order.append("marker") or held_marker(*a)
run(made())
freeze.write_freeze, freeze._write_marker = held_write, held_marker
check("P7 the freeze file first", order == ["freeze file", "marker"])


def start(tree):
    return freeze.check_start(tree.repo, tree.experiment, "s1")


tree = made()
run(tree)
check("P8 refused before a commit", refuses(lambda: start(tree)))
t.commit(tree)
check("P8 passes after it", start(tree)["passed"])
for name in ("markers/s1.json", "plan/freeze.json"):
    held = tree.path(name).read_bytes()
    tree.path(name).write_bytes(held + b"\n")
    check(f"P8 other bytes than HEAD: {name}", refuses(lambda: start(tree)))
    tree.path(name).write_bytes(held)
held = tree.path(t.CASE).read_bytes()
tree.path(t.CASE).write_bytes(b"x")
check("P8 verify must pass", refuses(lambda: start(tree)))
tree.path(t.CASE).write_bytes(held)
superclaude.__file__ = str(W / "elsewhere/superclaude/__init__.py")
check("P8 superclaude from elsewhere", refuses(lambda: start(tree)))
superclaude.__file__ = str(tree.repo / "src/superclaude/__init__.py")
tree.write(tree.path("markers/s1.json"), json.dumps({"study": "s2", "root_hash": "0"}))
t.commit(tree)
check("P8 a marker of another study", refuses(lambda: start(tree)))


def earlier(tree, study, text):
    tree.write(tree.path(f"markers/{study}.json"), json.dumps({"study": study}))
    tree.write(tree.path(f"results/{study}/result.md"), text)


def listed(tree):
    return [(m["study"], m["outcome"]) for m in freeze.listing(tree.experiment)]


tree = made()
earlier(tree, "b", "PASS\nother\n")
earlier(tree, "a", "FAIL\n")
check("P9 not committed shows no result", listed(tree) == [("a", "no result"), ("b", "no result")])
t.commit(tree)
tree.path("results/a/result.md").write_text("PASS\n")
check("P9 file-name order, last line, the HEAD copy", listed(tree) == [("a", "FAIL"), ("b", "no result")])
outside = made(git=False)
earlier(outside, "a", "PASS\n")
check("P9 outside git the disk", listed(outside) == [("a", "PASS")])

tree = made()
run(tree)
check("P10 the four commands", [freeze.main(a, tree.repo, tree.experiment) for a in (["verify", "--study", "s1"], ["check-start", "--study", "s1"], ["markers"], ["freeze", "--study", "s1"])] == [0, 1, 0, 1])
source = (F / "ftd/freeze.py").read_text()
check("P11 no check record is written", "ftd-check" not in source and "write_records" not in source)

tree = made()
root = run(tree)["root_hash"]
(tree.repo / "src/superclaude/deeper.py").write_text("changed")
tree.write(tree.path("src/superclaude/dynamic.py"), "")
tree.write(tree.path("ftd/dyn.py"), "import importlib\nimportlib.import_module('superclaude.dynamic')\n")
check("limit: an import of an import is not frozen", "src/superclaude/deeper.py" not in names(tree))
check("limit: a dynamic import is not frozen", "src/superclaude/dynamic.py" not in names(tree))
tree = made()
tree.write(tree.path("private/s1/closed/record"), "x")
os.chmod(tree.path("private/s1/closed"), 0)
check("limit: an unreadable private folder is skipped", os.geteuid() == 0 or not refuses(lambda: run(tree)))
os.chmod(tree.path("private/s1/closed"), 0o755)
tree = made()
earlier(tree, "a", "PASS\n")
link = tree.repo.parent / "linked-results"
link.symlink_to(tree.path("results"))
check("limit: a linked results folder is read from disk", freeze.marker_outcome(tree.path("markers/a.json"), link)["outcome"] == "PASS")
tree = made()
held = os.chmod
real_unlink = Path.unlink


def fail_after_link(self, *a, **k):
    real_unlink(self, *a, **k)
    if self.name.startswith(".marker-"):
        raise OSError("late")


Path.unlink = fail_after_link
late = refuses(lambda: run(tree), OSError)
Path.unlink = real_unlink
check("limit: a late failure leaves a marker without its freeze file, start refused", late and tree.path("markers/s1.json").exists() and not tree.path("plan/freeze.json").exists() and refuses(lambda: start(tree)))
import contextlib  # noqa: E402
import importlib.util  # noqa: E402
import io  # noqa: E402

import test_score  # noqa: E402

# the scorer: a damaged freeze file, then one replaced by another study's
for label, text in (("damaged", "{"), ("replaced", json.dumps({"study": "other", "root_hash": "0" * 64}))):
    saved = test_score.Saved(Path(tempfile.mkdtemp()))
    saved.paths["freeze"].write_text(text)
    with contextlib.redirect_stderr(io.StringIO()):
        code = saved.run()
    check(f"limit: a {label} freeze file makes the scorer exit 2 with no result", code == 2 and not saved.out.exists())

# P5 and P10: verify takes the root hash from the study's marker
tree = made()
record = run(tree)
argv = ["verify", "--study", "s1"]
with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
    right = freeze.main(argv, tree.repo, tree.experiment)
    tree.path("markers/s1.json").write_text(json.dumps({"study": "s1", "root_hash": "0" * 64}))
    wrong = freeze.main(argv, tree.repo, tree.experiment)
    other = freeze.main(["rescore"], tree.repo, tree.experiment)
check("P10 verify takes the root hash of the marker", (right, wrong) == (0, 1))
check("P10 there is no other command", other == 2)

# P5: two recorded files changed, the first in path order is named
tree = made()
root = run(tree)["root_hash"]
for name in (t.PROMPT, t.CASE):
    tree.path(name).write_text("x")
check("P5 recorded files in path order", verify(tree, root)["first_differing_file"] == min(tree.relative(t.PROMPT), tree.relative(t.CASE)))


def linked(tree, name):
    real = tree.repo / name
    moved = tree.repo.parent / "moved"
    shutil.move(real, moved)
    real.symlink_to(moved)


for name, named in (
    ("exp/wordlist.txt", "exp/wordlist.txt"),
    ("src/superclaude/cli", "src/superclaude/cli"),
    ("exp/plan/freeze.json", "exp/plan/freeze.json"),
    ("exp/plan", "exp/plan/freeze.json"),
):
    tree = made()
    root = run(tree)["root_hash"]
    linked(tree, name)
    check(f"P5 linked {name} is reported as {named}", verify(tree, root)["first_differing_file"] == named)
    check(f"P6 linked {name} refuses a freeze", refuses(lambda: run(tree, "s2")))

# P9: the scorer calls the same function for each marker
saved = test_score.Saved(Path(tempfile.mkdtemp()))
calls, held = [], freeze.marker_outcome
freeze.marker_outcome = lambda path, results: calls.append(path.name) or held(path, results)
code = saved.run()
freeze.marker_outcome = held
check("P9 the scorer uses the same function", code == 0 and calls == ["one.json"])

# limit: a full disk while the earlier freeze file is put back
tree = made()
run(tree, "first")
t.commit(tree)
held_link, held_replace = os.link, freeze._replace
writes = []


def full(path, data):
    writes.append(path)
    if len(writes) > 1:
        raise OSError("full")
    held_replace(path, data)


os.link = lambda *a: (_ for _ in ()).throw(OSError("full"))
freeze._replace = full
failed = refuses(lambda: run(tree, "s2"), OSError)
os.link, freeze._replace = held_link, held_replace
left = json.loads(tree.path("plan/freeze.json").read_text())["study"]
check("limit: a full disk on restore leaves the new freeze file beside the earlier marker", failed and left == "s2" and tree.path("markers/first.json").exists())
check("limit: a start is then refused for both", refuses(lambda: freeze.check_start(tree.repo, tree.experiment, "first")) and refuses(lambda: freeze.check_start(tree.repo, tree.experiment, "s2")))

# limit: the proxy's model list can be a newer downloaded one
cache = Path(tempfile.mkdtemp())
spec = importlib.util.spec_from_file_location("model_data", W / "src/superclaude/skills/ccsession-tag/models.py")
model_data = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model_data)
newer = json.loads(model_data.BUNDLED.read_text()) | {"version": "9999-01-01.1"}
(cache / "ccsession").mkdir()
(cache / "ccsession/models.json").write_text(json.dumps(newer))
os.environ["XDG_CACHE_HOME"] = str(cache)
data, source = model_data.load()
check("limit: a newer list in the user's cache is the one loaded", (source, data["version"]) == ("downloaded", "9999-01-01.1"))
proxy = (W / "src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py").read_text()
check("limit: the proxy loads its list through that function (source read)", "model_data.load()" in proxy)

print(f"\n{len(MISSES)} missed")
sys.exit(1 if MISSES else 0)
