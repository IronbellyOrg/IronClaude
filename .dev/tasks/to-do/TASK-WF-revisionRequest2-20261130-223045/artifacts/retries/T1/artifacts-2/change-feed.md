# Change feed (type-tagged records; Task 17 turns the `change` and `fast-forward` records into the change log)

Format: `<type> | <task> | <source> | <what> | <entries and sections edited> | <read time UTC>`. Types: `change`, `no change`, `queue`, `fast-forward`.

change | T1 | git fetch origin (tip 02076ed80ce47ac078d15bfacec47827b6722953, 40 commits after 44e877319, unchanged since 2026-11-30T21:15Z) | added the line `post-baseline reads: ...` after the line `baseline IronClaude:`; status line and scope line untouched | header | 2026-11-30T22:43Z
queue | T1 | changed-cited-files.tsv | 32 cited paths changed between 44e877319 and the pin; the map has a fourth column (bare file name only) because the draft cites mostly by register ID or bare name; Tasks 7 to 14 and 15 read it | none | 2026-11-30T22:43Z
