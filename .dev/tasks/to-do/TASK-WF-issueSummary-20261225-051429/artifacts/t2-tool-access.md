# Task 2: what each agent tool can do with a `.zip` without unpacking it

Measured on 2026-12-25 in this worktree. Two archives were built outside the repository from the files of two existing weekly archives:

- small: `/tmp/r1442/t2zip/small.zip`, 2352245 bytes, 798 members (files of `.dev/tasks/done-archive/2026-W46.tgz`)
- large: `/tmp/r1442/t2zip/large.zip`, 31591976 bytes, 3547 members (files of `.dev/tasks/done-archive/2026-W45.tgz`)

Nothing was unpacked to disk for any row below. The list, read-one and search-one times are medians of five runs, recorded in `./t2-zip-access.log`; the search-every-member times and the 0.0002 s figure are from the one run shown under the table.

| Tool | Action | Command or tool call | Result |
|---|---|---|---|
| Bash with Python `zipfile` | list names | `zipfile.ZipFile(p).namelist()` | works: small 798 names in 0.0033 s, large 3547 names in 0.0112 s |
| Bash with Python `zipfile` | read one member | `zipfile.ZipFile(p).read(member)` | works, bytes equal to the original file: small 0.0035 s (5529 bytes), large 0.0105 s (6024 bytes); with the archive already open the read alone took 0.0002 s on both |
| Bash with Python `zipfile` | search one member | `[n for n, line in enumerate(z.read(member).splitlines(), 1) if needle in line]` | works: small 0.0035 s, large 0.0112 s (the string `Acceptance criteria` has 0 lines in these two members; a second run with the string `issue` found 8 lines in the small member) |
| Bash with Python `zipfile` | search every member | `sum(needle in z.read(i) for i in z.infolist() if not i.is_dir())` | works: small 224 members with a hit in 0.0433 s, large 508 members in 0.3004 s |
| `unzip -p` | list, read, search | `which unzip zip 7z` | not run: none of the three programs is installed (exit code 1, no output) |
| Read tool | the `.zip` path itself | `Read /tmp/r1442/t2zip/small.zip` | refused: "This tool cannot read binary files. The file appears to be a binary .zip file." |
| Read tool | a path inside the `.zip` | `Read /tmp/r1442/t2zip/small.zip/.dev/tasks/done/TASK-WF-tiers488-20261112-131345/source.md` | fails: "ENOTDIR: not a directory" |
| Glob tool | a pattern inside the `.zip` | `Glob small.zip/**/source.md` in `/tmp/r1442/t2zip` | "No files found" |
| Grep tool | a string, on the `.zip` path | `Grep TASK-WF-tiers488 /tmp/r1442/t2zip/small.zip` (count mode) | 23 matches, but only because member names are stored uncompressed in the archive; file contents are compressed, so the Grep tool cannot search them |

Second Bash run (one process per archive, timings taken inside it):

```
== small
list: 798 names, first source.md: .dev/tasks/done/TASK-WF-addTheSharedCode-20261111-193909/source.md 0.0037 s
read: .dev/tasks/done/TASK-WF-tiers488-20261112-131345/source.md 5529 bytes 0.0002 s; first line: b'# Issue 488 (ccsession tiers): remaining work after the 346 '
search one member for issue: 8 lines 0.0 s
search all members for Acceptance criteria: 224 members 0.0433 s
== large
list: 3547 names, first source.md: .dev/tasks/done/TASK-WF-applyTheV1Worker-20261107-211837/source.md 0.0151 s
read: .dev/tasks/done/TASK-WF-writeTheP2Static-20261107-011441/source.md 6024 bytes 0.0002 s; first line: b'Write the P2 STATIC plan for the Orca worker contract, per .'
search one member for issue: 0 lines 0.0 s
search all members for Acceptance criteria: 508 members 0.3004 s
```

Conclusion: an agent can list, read and search inside a `.zip` without unpacking it, but only through the Bash tool and Python. The Read, Glob and Grep tools do not see inside an archive.
