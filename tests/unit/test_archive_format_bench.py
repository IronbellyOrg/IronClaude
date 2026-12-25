"""Tests for scripts/archive_format_bench.py (issue 1442, archive format research)."""

import hashlib
import importlib.machinery
import importlib.util
import io
import sys
import tarfile
import types
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "archive_format_bench.py"
MEMBERS = {
    "pkg/a.md": b"alpha\nAcceptance criteria:\n- one\n",
    "pkg/sub/b.txt": b"beta " * 500,
    "pkg/z-last.md": b"the last member in sorted order\n",
}


def load():
    spec = importlib.util.spec_from_file_location("archive_format_bench", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def make_tgz(folder: Path) -> Path:
    path = folder / "small.tgz"
    with tarfile.open(path, "w:gz") as t:
        for name, data in MEMBERS.items():
            info = tarfile.TarInfo(name)
            info.size = len(data)
            t.addfile(info, io.BytesIO(data))
    return path


def test_rows_tool_line_and_untouched_input(tmp_path, capsys):
    tgz = make_tgz(tmp_path)
    before = hashlib.sha256(tgz.read_bytes()).hexdigest()

    assert load().main([str(tmp_path)]) == 0

    out = capsys.readouterr().out
    lines = out.splitlines()
    for label in ("zip (deflate)", "tgz"):
        row = next(line for line in lines if line.startswith(label))
        assert "read_one=" in row and "list_names=" in row and "search=" in row
        assert "(3 names)" in row and "(1 hits)" in row and "VERIFIED: python" in row
    assert sum(line.startswith("7z ") for line in lines) == 2
    if importlib.util.find_spec("py7zr") is None:
        assert out.count("not run: py7zr not importable") == 2
    assert lines[-2].startswith("tools: on PATH: zip=")
    assert "zipfile=yes" in lines[-2] and "py7zr=" in lines[-2]
    assert "standard library alone" in lines[-1]
    assert hashlib.sha256(tgz.read_bytes()).hexdigest() == before
    assert sorted(p.name for p in tmp_path.iterdir()) == ["small.tgz"]


def test_one_member_of_the_built_zip_returns_the_original_bytes(tmp_path):
    bench = load()
    path = tmp_path / "built.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in MEMBERS.items():
            z.writestr(name, data)

    read, names, search = bench.zip_ops(path, "pkg/z-last.md")

    assert read() == MEMBERS["pkg/z-last.md"]
    assert sorted(names()) == sorted(MEMBERS)
    assert search() == 1


class _Factory:
    def __init__(self, limit):
        self.products = {}


class _SevenZip(zipfile.ZipFile):
    """Stand-in for py7zr.SevenZipFile: the calls the script makes, on a zip."""

    def __init__(self, file, mode="r"):
        # the fixture's members carry time 0, which a strict zip refuses
        super().__init__(file, mode, strict_timestamps=False)

    def getnames(self):
        return self.namelist()

    def extract(self, targets, factory):
        for name in targets:
            factory.products[name] = io.BytesIO(self.read(name))

    def extractall(self, factory):
        self.extract(self.namelist(), factory)


def test_7z_rows_are_measured(tmp_path, capsys, monkeypatch):
    # Without the real package a stand-in runs the script's 7z branch; with it
    # (uv run --with py7zr) the same checks run against the real package.
    if importlib.util.find_spec("py7zr") is None:
        for name, attrs in (
            ("py7zr", {"SevenZipFile": _SevenZip}),
            ("py7zr.io", {"BytesIOFactory": _Factory}),
        ):
            module = types.ModuleType(name)
            module.__spec__ = importlib.machinery.ModuleSpec(name, None)
            vars(module).update(attrs)
            monkeypatch.setitem(sys.modules, name, module)
    make_tgz(tmp_path)

    assert load().main([str(tmp_path)]) == 0

    lines = capsys.readouterr().out.splitlines()
    for label in ("7z non-solid", "7z solid"):
        row = next(line for line in lines if line.startswith(label))
        assert "(3 names)" in row and "(1 hits)" in row and "read by py7zr" in row
    assert "py7zr=yes" in lines[-2]


def test_unsafe_member_name_is_refused(tmp_path, capsys):
    with tarfile.open(tmp_path / "bad.tgz", "w:gz") as t:
        info = tarfile.TarInfo(str(tmp_path / "escaped.txt"))
        info.size = 1
        t.addfile(info, io.BytesIO(b"x"))

    assert load().main([str(tmp_path)]) == 2

    assert "unsafe member name" in capsys.readouterr().err
    assert sorted(p.name for p in tmp_path.iterdir()) == ["bad.tgz"]


def test_folder_without_archives_is_an_error(tmp_path, capsys):
    assert load().main([str(tmp_path)]) == 2
    assert "no .tgz archive found" in capsys.readouterr().err
    assert "archive_format_bench" not in sys.modules
