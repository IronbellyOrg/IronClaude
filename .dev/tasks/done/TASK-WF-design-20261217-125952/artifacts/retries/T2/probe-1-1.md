fcb85372c88717cda16389afc1fbb5350bf912a3
family=anchor-docstring-readonly
defect form: a docstring line says read-only for a subcommand that runs a git fetch
search: grep -n -F -e read-only -e 'writes nothing' -e 'Writes:' src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py
before:
8:  tag <version>        read-only: is the tag the published tag (local and origin, by commit)?
12:                       read-only: is the commit a real commit, does it hold this version, and
24:Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
550:    # checkout and is the published tag, so judge it as `tag` judges the release tag (read-only).
coupled sites: lines of the module docstring that state what each subcommand writes (the Writes: paragraph) and the one-line entries above it
after:
8:  tag <version>        read-only: is the tag the published tag (local and origin, by commit)?
25:Writes: `tag` and `baseline` write nothing. `lineage` writes only remote-tracking refs and, when
551:    # checkout and is the published tag, so judge it as `tag` judges the release tag (read-only).
