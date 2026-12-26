072620dffcf00b30d4cd4d64602038c62202f251

family: 7z-nonsolid-row
defect form: the 7z non-solid row is measured only when a 7z program is on PATH; with py7zr alone it prints "not run", so T1.AC2 ("two more measured rows") is not met.
command: grep -n -e 'non-solid' -e 'seven_zip' -- scripts/archive_format_bench.py tests/unit/test_archive_format_bench.py
before:
scripts/archive_format_bench.py:11:imports, as 7z solid and 7z non-solid. One row per format is printed: size, time
scripts/archive_format_bench.py:15:py7zr writes solid archives only, so the non-solid 7z row is built by a 7z
scripts/archive_format_bench.py:127:    seven_zip = next((p for p in SEVEN_ZIP_PROGRAMS if shutil.which(p)), None)
scripts/archive_format_bench.py:179:            print("7z non-solid   not run: py7zr not importable")
scripts/archive_format_bench.py:188:            if seven_zip is None:
scripts/archive_format_bench.py:190:                    "7z non-solid   not run: py7zr writes solid archives only "
scripts/archive_format_bench.py:196:                    [seven_zip, "a", "-ms=off", "-bso0", "-bsp0", str(nonsolid), "."],
scripts/archive_format_bench.py:202:                        "7z non-solid",
scripts/archive_format_bench.py:206:                        f"written by {seven_zip} a -ms=off, read by py7zr",
coupled sites: the module docstring lines 11 and 15-16 (state how the non-solid row is built); line 127 (the PATH lookup used only by this branch); the `subprocess` import (used only by this branch); the test file has no line on this rule (it runs without py7zr and checks only that two `7z ` lines exist).
after: scripts/archive_format_bench.py:11:imports, as 7z solid and 7z non-solid. One row per format is printed: size, time
after: scripts/archive_format_bench.py:16:non-solid 7z archive is built with one append session per file. That build is
after: scripts/archive_format_bench.py:177:            print("7z non-solid   not run: py7zr not importable")
after: scripts/archive_format_bench.py:187:            # block, which is what non-solid means. Slow to build, read as usual.
after: scripts/archive_format_bench.py:196:                    "7z non-solid",
