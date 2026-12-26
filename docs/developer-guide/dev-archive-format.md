# Archive format for packed `.dev` data

This page answers one research question of issue 1442 with measurements, and names the format the `.dev` archive workflow will produce. Measured on 2026-12-25.

## The question

Can one file be read from a `.zip` without unpacking the rest?

## The answer

**Yes.** A `.zip` keeps an index of its members at the end of the file, and each member is compressed by itself. Python's standard library module `zipfile` reads the index, then reads and decompresses only the member that was asked for. Nothing is written to disk.

The archive workflow will produce **`.zip` (deflate)**, written and read with the Python standard library alone. No extra program or package is needed.

## Measurements

All rows come from `scripts/archive_format_bench.py`. It unpacks one existing weekly archive into a temporary directory, rebuilds the same files in each format, and times three actions: read one named member, list all names, and search every member for the string `Acceptance criteria`. The input folder is only read.

Small archive: the 798 files of `.dev/tasks/done-archive/2026-W46.tgz`, with the Python package `py7zr` available.

| Format | Size in bytes | Read one member | List names | Search every member | How it was produced |
|---|---|---|---|---|---|
| zip (deflate) | 2352245 | 0.0036 s | 0.0032 s | 0.0519 s | python zipfile, ZIP_DEFLATED |
| tgz | 1468294 | 0.1194 s | 0.0892 s | 0.1019 s | python tarfile, w:gz |
| 7z non-solid | 2075532 | 0.0320 s | 0.0219 s | 0.8608 s | written by py7zr, one append per file; read by py7zr |
| 7z solid | 674377 | 0.1111 s | 0.0138 s | 0.2246 s | written and read by py7zr (SevenZipFile) |

"Solid" means all files are compressed together as one block, which makes the archive smaller but means reading one file must decompress everything before it. "Non-solid" means each file is compressed by itself, as in a `.zip`.

What the rows say:

- `.zip` is the fastest format for reading one member: about 30 times faster than `.tgz` and 9 times faster than non-solid 7z on these files.
- `.zip` is the largest: 60% larger than `.tgz` and 3.5 times the size of solid 7z. Fast single-file access is paid for with size.
- 7z needs the package `py7zr`, which is not a dependency of this project, or a 7z program, which is not installed here.

### Small archive against large archive

The same script without `py7zr`, on the smallest and on the largest weekly archive:

| Archive | Members | `.zip` size in bytes | `.zip` read one member | `.tgz` read one member |
|---|---|---|---|---|
| small (`2026-W46.tgz`) | 798 | 2352245 | 0.0047 s | 0.1094 s |
| large (`2026-W45.tgz`) | 3547 | 31591976 | 0.0200 s | 0.6970 s |

Reading one member of a `.zip` does **not** take the same time on both: 0.0047 s on the small archive and 0.0200 s on the large one. The difference is the time to read the index, which grows with the number of members (798 against 3547), not with the size of the archive (13 times larger). With the archive already open, the read of one member took 0.0002 s on both. Both times are far below what a person or an agent would notice, and the `.tgz` times are 23 to 35 times higher.

## What agent tools can do with a `.zip`

| Tool | Action | Command or tool call | Result |
|---|---|---|---|
| Bash with Python `zipfile` | list names | `zipfile.ZipFile(p).namelist()` | works: small 798 names in 0.0033 s, large 3547 names in 0.0112 s |
| Bash with Python `zipfile` | read one member | `zipfile.ZipFile(p).read(member)` | works, bytes equal to the original file: small 0.0035 s, large 0.0105 s |
| Bash with Python `zipfile` | search one member | read the member, then test each line | works: small 0.0035 s, large 0.0112 s |
| Bash with Python `zipfile` | search every member | read each member in turn | works: small 224 members with a hit in 0.0433 s, large 508 members in 0.3004 s |
| `unzip -p` | list, read, search | `which unzip zip 7z` | not run: none of the three programs is installed |
| Read tool | the `.zip` path itself | `Read <archive>.zip` | refused: "This tool cannot read binary files." |
| Read tool | a path inside the `.zip` | `Read <archive>.zip/<member path>` | fails: "ENOTDIR: not a directory" |
| Glob tool | a pattern inside the `.zip` | `Glob <archive>.zip/**/source.md` | "No files found" |
| Grep tool | a string, on the `.zip` path | `Grep <string> <archive>.zip` | matches member names only (they are stored uncompressed); it cannot search file contents |

So an agent can list, read and search packed data without unpacking it, but only through the Bash tool and Python. The Read, Glob and Grep tools do not see inside an archive. The archive workflow therefore has to ship a small reader command; an agent cannot be expected to find packed files with its usual file tools.

Tool availability on the machine that ran the measurements:

```
tools: on PATH: zip=no, unzip=no, 7z=no, 7zz=no, 7za=no, 7zr=no; python imports: zipfile=yes, py7zr=no
```

(`py7zr=yes` in the run that fetched it with `--with py7zr`.)

## Read one file yourself

```bash
uv run python -c "import zipfile,sys; sys.stdout.buffer.write(zipfile.ZipFile(sys.argv[1]).read(sys.argv[2]))" <archive>.zip <member path>
```

List the names:

```bash
uv run python -m zipfile -l <archive>.zip
```

## Repeat the measurement

```bash
# zip and tgz rows, smallest archive in the folder
uv run python scripts/archive_format_bench.py .dev/tasks/done-archive

# the same plus both 7z rows (fetches py7zr for this run only; the non-solid build takes about a minute)
uv run --no-project --with py7zr python scripts/archive_format_bench.py .dev/tasks/done-archive

# a chosen archive, here the largest
uv run python scripts/archive_format_bench.py .dev/tasks/done-archive --archive 2026-W45.tgz

# the script's own test
uv run pytest tests/unit/test_archive_format_bench.py -v
```

Times change a little from run to run; sizes and counts do not.

## Limits of this research

- One machine. Each benchmark row is one run. In the tool table, the list, read-one and search-one times are medians of five runs; the search-every-member times and the 0.0002 s figure are from one run.
- The data is `.dev` task packages: many small text files. Other data may give other ratios.
- The seven existing `.tgz` archives in `.dev/tasks/done-archive` were only read. Whether they are converted to `.zip` is a separate decision for the owner.
