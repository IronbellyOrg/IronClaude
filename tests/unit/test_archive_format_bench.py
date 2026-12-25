"""Tests for scripts/archive_format_bench.py (issue 1442, archive format research)."""

import hashlib
import importlib.util
import io
import sys
import tarfile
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


def test_folder_without_archives_is_an_error(tmp_path, capsys):
    assert load().main([str(tmp_path)]) == 2
    assert "no .tgz archive found" in capsys.readouterr().err
    assert "archive_format_bench" not in sys.modules
