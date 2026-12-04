"""Behavioral controls for the checkout working-record dependency guard."""

import importlib.util
import io
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from tests.dev_record_guard import WorkingRecordReadError, check_record_read

_REPO = Path(__file__).resolve().parents[2]
_RECORD = _REPO / ".dev" / "must-not-be-a-test-input.txt"


def _import(path):
    spec = importlib.util.spec_from_file_location("record_guard_probe", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize(
    "read",
    [
        lambda p: p.read_text(),
        lambda p: p.read_bytes(),
        lambda p: p.exists(),
        lambda p: p.is_file(),
        lambda p: p.is_dir(),
        lambda p: os.stat(p),
        lambda p: os.lstat(p),
        lambda p: p.lstat(),
        lambda p: p.is_symlink(),
        lambda p: os.path.lexists(p),
        lambda p: os.access(p, os.F_OK),
        lambda p: os.path.exists(p),
        lambda p: open(p),
        lambda p: io.open(p),
        lambda p: os.open(p, os.O_RDONLY),
        lambda p: os.open(p, os.O_RDWR),
        lambda p: open(os.fsencode(p)),
        lambda p: open(str(p.parent / "subdir" / ".." / p.name)),
    ],
)
def test_installed_guard_rejects_actual_reads(read):
    # The guard rejects the attempt even if this hypothetical record is absent.
    with pytest.raises(WorkingRecordReadError, match="checkout working records"):
        read(_RECORD)


@pytest.mark.parametrize("guarded", [True, False])
def test_read_write_probe_is_confined_to_disposable_records(tmp_path, guarded):
    root = tmp_path / "checkout"
    record = root / ".dev" / "sentinel"
    record.parent.mkdir(parents=True)
    record.write_bytes(b"test-owned sentinel")
    program = (
        "from pathlib import Path\n"
        "from tests.dev_record_guard import install_record_guard, WorkingRecordReadError\n"
        f"root = Path({str(root)!r})\n"
        f"if {guarded!r}: install_record_guard(root)\n"
        "try:\n"
        "    with open(root / '.dev' / 'sentinel', 'w+'):\n"
        "        pass\n"
        "except WorkingRecordReadError:\n"
        "    print('denied')\n"
        "else:\n"
        "    print('opened')\n"
    )
    result = subprocess.run(
        ["uv", "run", "--no-sync", sys.executable, "-c", program],
        cwd=_REPO,
        capture_output=True,
        text=True,
    )
    # The unguarded arm proves the witness detects truncation, only in tmp_path.
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.strip() == ("denied" if guarded else "opened")
    assert record.read_bytes() == (b"test-owned sentinel" if guarded else b"")


@pytest.mark.parametrize(
    "enumerate_records",
    [
        lambda: os.listdir(_REPO / ".dev"),
        lambda: os.scandir(_REPO / ".dev"),
        lambda: list((_REPO / ".dev").iterdir()),
        lambda: list(_REPO.glob(".dev/*")),
        lambda: list(_REPO.glob(".dev/missing.txt")),
        lambda: list((_REPO / ".dev").rglob("*.md")),
    ],
)
def test_installed_guard_rejects_directory_discovery(enumerate_records):
    with pytest.raises(WorkingRecordReadError):
        enumerate_records()


def test_installed_guard_rejects_dynamic_import():
    with pytest.raises(WorkingRecordReadError):
        _import(_REPO / ".dev" / "not_a_fixture.py")


def test_guard_resolves_symlink_alias(tmp_path):
    alias = tmp_path / "records"
    alias.symlink_to(_REPO / ".dev", target_is_directory=True)
    with pytest.raises(WorkingRecordReadError):
        (alias / "anything.txt").read_text()


def test_descriptor_relative_scratch_reads_and_cleanup_are_allowed(tmp_path):
    records = tmp_path / ".dev"
    records.mkdir()
    sample = records / "input.txt"
    sample.write_text("test-owned")
    directory_fd = os.open(tmp_path, os.O_RDONLY)
    try:
        fd = os.open(".dev/input.txt", os.O_RDONLY, dir_fd=directory_fd)
        try:
            assert os.read(fd, 20) == b"test-owned"
        finally:
            os.close(fd)
        assert os.stat(".dev/input.txt", dir_fd=directory_fd).st_size == 10
    finally:
        os.close(directory_fd)
    shutil.rmtree(records)
    assert not records.exists()


def test_descriptor_relative_checkout_reads_are_rejected():
    directory_fd = os.open(_REPO, os.O_RDONLY)
    try:
        with pytest.raises(WorkingRecordReadError):
            os.open(".dev/not-an-input", os.O_RDONLY, dir_fd=directory_fd)
        with pytest.raises(WorkingRecordReadError):
            os.stat(".dev/not-an-input", dir_fd=directory_fd)
        with pytest.raises(WorkingRecordReadError):
            os.lstat(".dev/not-an-input", dir_fd=directory_fd)
        with pytest.raises(WorkingRecordReadError):
            os.access(".dev/not-an-input", os.F_OK, dir_fd=directory_fd)
    finally:
        os.close(directory_fd)


def test_literal_strings_are_not_reads():
    assert ".dev/tasks/done".startswith(".dev")
    assert (_REPO / ".dev" / "anything").name == "anything"


def test_temporary_dev_inputs_remain_allowed(tmp_path):
    records = tmp_path / ".dev"
    records.mkdir()
    sample = records / "sample.py"
    sample.write_text("value = 42\n")
    assert sample.read_text() == "value = 42\n"
    assert list(records.glob("*.py")) == [sample]
    assert "sample.py" in os.listdir(records)
    with os.scandir(records) as entries:
        assert next(entries).name == "sample.py"
    assert _import(sample).value == 42
    fd = os.open(records, os.O_RDONLY)
    try:
        assert "sample.py" in os.listdir(fd)
    finally:
        os.close(fd)


@pytest.mark.parametrize("mode,flags", [("w", os.O_WRONLY), ("a", os.O_WRONLY)])
def test_write_only_events_are_not_record_reads(mode, flags):
    # Inspect event policy rather than writing into the actual checkout.
    check_record_read("open", (str(_RECORD), mode, flags), _REPO / ".dev")


def test_similarly_named_sibling_is_not_a_record(tmp_path):
    sibling = tmp_path / ".development"
    sibling.mkdir()
    sample = sibling / "sample.txt"
    sample.write_text("test-owned")
    check_record_read("open", (str(sample), "r", 0), tmp_path / ".dev")
    assert sample.read_text() == "test-owned"


@pytest.mark.parametrize(
    "expression",
    [
        "os.stat(record)",
        "os.lstat(record)",
        "os.path.lexists(record)",
        "os.access(record, os.F_OK)",
        "record.lstat()",
        "record.is_symlink()",
        "record.stat(follow_symlinks=False)",
        "spoofed_collector(repo / '.dev')",
        "production_helper(repo / '.dev')",
        "production_helper(repo / '.dev' / 'pyvenv.cfg')",
        "production_helper(repo / '.dev' / 'conda-meta' / 'history')",
        "production_helper(record)",
        "safe_exists(record)",
        "safe_exists(repo / '.dev' / 'pyvenv.cfg')",
        "safe_exists(repo / '.dev' / 'conda-meta' / 'history')",
    ],
)
def test_metadata_is_denied_without_a_test_frame(expression):
    """Real production/pytest helpers must not grant metadata access."""
    program = (
        "import os\n"
        "from pathlib import Path\n"
        "from _pytest.pathlib import safe_exists\n"
        "from tests.dev_record_guard import install_record_guard, WorkingRecordReadError\n"
        f"repo = Path({str(_REPO)!r})\n"
        f"record = Path({str(_RECORD)!r})\n"
        "helpers = {}\n"
        "exec(compile('def production_helper(path):\\n return path.exists()', "
        "str(repo / 'src' / 'metadata_helper.py'), 'exec'), helpers)\n"
        "production_helper = helpers['production_helper']\n"
        "exec(compile('def pytest_ignore_collect(collection_path):\\n return collection_path.is_dir()', "
        "str(repo / '_pytest' / 'main.py'), 'exec'), helpers)\n"
        "spoofed_collector = helpers['pytest_ignore_collect']\n"
        "install_record_guard(repo)\n"
        "try:\n"
        f"    {expression}\n"
        "except WorkingRecordReadError:\n"
        "    print('metadata denied')\n"
        "else:\n"
        "    raise AssertionError('metadata policy was bypassed')\n"
    )
    result = subprocess.run(
        ["uv", "run", "--no-sync", sys.executable, "-c", program],
        cwd=_REPO,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.strip() == "metadata denied"


def test_metadata_is_denied_through_real_pytest_helper():
    from _pytest.pathlib import safe_exists

    with pytest.raises(WorkingRecordReadError):
        safe_exists(_RECORD)


def test_metadata_is_denied_through_production_helper():
    helpers = {}
    exec(
        compile(
            "def metadata(path):\n return path.exists()",
            str(_REPO / "src" / "metadata_helper.py"),
            "exec",
        ),
        helpers,
    )
    with pytest.raises(WorkingRecordReadError):
        helpers["metadata"](_RECORD)


def test_real_collector_metadata_operations_are_allowed(tmp_path):
    """Only real collector bookkeeping may stat its exact hidden-root paths."""
    root = tmp_path / "checkout"
    (root / ".dev").mkdir(parents=True)
    program = (
        "import os\n"
        "from pathlib import Path\n"
        "from _pytest.main import pytest_ignore_collect\n"
        "from tests.dev_record_guard import install_record_guard\n"
        f"root = Path({str(root)!r})\n"
        "real_stat = os.stat\n"
        "def traced_stat(path, *args, **kwargs):\n"
        "    if isinstance(path, (str, bytes, os.PathLike)):\n"
        "        p = Path(os.fsdecode(path))\n"
        "        if p == root / '.dev' or p.is_relative_to(root / '.dev'):\n"
        "            print(p.relative_to(root).as_posix())\n"
        "    return real_stat(path, *args, **kwargs)\n"
        "os.stat = traced_stat\n"
        "class Config:\n"
        "    def _getconftest_pathlist(self, *args, **kwargs): return []\n"
        "    def getoption(self, name): return False\n"
        "    def getini(self, name): return ['.*']\n"
        "install_record_guard(root)\n"
        "assert pytest_ignore_collect(root / '.dev', Config()) is True\n"
    )
    result = subprocess.run(
        ["uv", "run", "--no-sync", sys.executable, "-c", program],
        cwd=_REPO,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines() == [
        ".dev/pyvenv.cfg",
        ".dev/conda-meta/history",
        ".dev",
    ]


@pytest.mark.parametrize(
    "expression",
    [
        "Path(RECORD).exists()",
        "safe_exists(Path(RECORD))",
        "os.lstat(RECORD)",
        "os.path.lexists(RECORD)",
        "os.access(RECORD, os.F_OK)",
    ],
)
def test_guard_blocks_collection_time_metadata(tmp_path, expression):
    (tmp_path / "conftest.py").write_text(
        "from pathlib import Path\n"
        "from tests.dev_record_guard import install_record_guard\n"
        f"install_record_guard(Path({str(_REPO)!r}))\n"
    )
    (tmp_path / "test_metadata.py").write_text(
        "import os\n"
        "import pytest\n"
        "from pathlib import Path\n"
        "from _pytest.pathlib import safe_exists\n"
        f"RECORD = {str(_RECORD)!r}\n"
        f"@pytest.mark.skipif(not {expression}, reason='synthetic record absent')\n"
        "def test_probe(): pass\n"
    )
    env = os.environ.copy()
    env["PYTHONPATH"] = str(_REPO) + os.pathsep + str(_REPO / "src")
    result = subprocess.run(
        [
            "uv",
            "run",
            "--no-sync",
            sys.executable,
            "-m",
            "pytest",
            str(tmp_path / "test_metadata.py"),
            "-q",
        ],
        cwd=_REPO,
        env=env,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2, result.stdout + result.stderr
    assert "WorkingRecordReadError" in result.stdout + result.stderr


def test_cached_path_stat_is_routed_through_guard(tmp_path):
    """Model an already-captured stat without touching private pathlib state."""
    program = (
        "import os\n"
        "from pathlib import Path\n"
        "from tests.dev_record_guard import install_record_guard, WorkingRecordReadError\n"
        "cached_stat = os.stat\n"
        "def retained_stat(self, *, follow_symlinks=True):\n"
        "    return cached_stat(self, follow_symlinks=follow_symlinks)\n"
        "Path.stat = retained_stat\n"
        f"root = Path({str(tmp_path)!r})\n"
        "record = root / '.dev' / 'absent'\n"
        "install_record_guard(root)\n"
        "for call in (record.stat, record.exists, record.is_file, record.is_dir):\n"
        "    try: call()\n"
        "    except WorkingRecordReadError: pass\n"
        "    else: raise AssertionError('cached stat bypassed guard')\n"
    )
    result = subprocess.run(
        ["uv", "run", "--no-sync", sys.executable, "-c", program],
        cwd=_REPO,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_path_stat_preserves_symlink_and_descriptor_semantics(tmp_path):
    sample = tmp_path / "sample"
    sample.write_text("test-owned")
    alias = tmp_path / "alias"
    alias.symlink_to(sample)
    assert alias.stat() == os.stat(sample)
    assert alias.stat(follow_symlinks=False) == os.lstat(alias)
    assert alias.lstat() == os.lstat(alias)
    assert os.path.lexists(alias)
    assert os.access(sample, os.F_OK)
    assert not os.access(tmp_path / "absent", os.F_OK)
    if os.access in os.supports_effective_ids:
        assert os.access(sample, os.R_OK, effective_ids=True)
    alias.unlink()
    alias.symlink_to(tmp_path / "absent")
    assert os.path.lexists(alias)
    assert alias.is_symlink()
    assert not os.access(alias, os.F_OK)
    if os.access in os.supports_follow_symlinks:
        assert os.access(alias, os.F_OK, follow_symlinks=False)
    directory_fd = os.open(tmp_path, os.O_RDONLY)
    try:
        assert os.stat("alias", dir_fd=directory_fd, follow_symlinks=False) == os.lstat(
            alias
        )
        assert os.lstat("alias", dir_fd=directory_fd) == os.lstat(alias)
        assert os.access("sample", os.F_OK, dir_fd=directory_fd)
        file_fd = os.open(sample, os.O_RDONLY)
        try:
            assert os.stat(file_fd) == os.fstat(file_fd)
        finally:
            os.close(file_fd)
    finally:
        os.close(directory_fd)


def test_guard_preserves_stat_capabilities():
    assert os.stat in os.supports_fd
    assert os.stat in os.supports_dir_fd
    assert os.stat in os.supports_follow_symlinks
    assert os.open in os.supports_dir_fd


def test_metadata_wrappers_preserve_native_capability_sets(tmp_path):
    program = (
        "import os\n"
        "from pathlib import Path\n"
        "from tests.dev_record_guard import install_record_guard\n"
        "names = ('stat', 'lstat', 'access', 'open')\n"
        "sets = (os.supports_fd, os.supports_dir_fd, "
        "os.supports_follow_symlinks, os.supports_effective_ids)\n"
        "before = [[getattr(os, name) in supported for name in names] "
        "for supported in sets]\n"
        f"install_record_guard(Path({str(tmp_path)!r}))\n"
        "assert before == [[getattr(os, name) in supported for name in names] "
        "for supported in sets]\n"
    )
    result = subprocess.run(
        ["uv", "run", "--no-sync", sys.executable, "-c", program],
        cwd=_REPO,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_guard_blocks_collection_time_read(tmp_path):
    """A module-level historical read cannot run before an autouse fixture."""
    (tmp_path / "conftest.py").write_text(
        "from pathlib import Path\n"
        "from tests.dev_record_guard import install_record_guard\n"
        f"install_record_guard(Path({str(_REPO)!r}))\n"
    )
    (tmp_path / "test_probe.py").write_text(
        f"from pathlib import Path\nPath({str(_RECORD)!r}).read_text()\n"
    )
    env = os.environ.copy()
    env["PYTHONPATH"] = str(_REPO) + os.pathsep + str(_REPO / "src")
    result = subprocess.run(
        [
            "uv",
            "run",
            "--no-sync",
            sys.executable,
            "-m",
            "pytest",
            str(tmp_path / "test_probe.py"),
            "-q",
        ],
        cwd=_REPO,
        env=env,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 2, result.stdout + result.stderr
    assert "WorkingRecordReadError" in result.stdout + result.stderr
