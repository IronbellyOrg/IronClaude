c3b151cdc42e0ccf9a1adc2a0cbcd5a79358304c
A1 r1-1 F1.3 note src/superclaude/cli/sweep/probes.py:2054-2064 ac=scope n,n,n,n _kept_file checks islink and isfile and then reads; a swap between the check and the read is only partly covered by _stable, which compares size and mtime; a theoretical window
A1 r1-1 F1.4 note tests/sweep/test_probes_allowlist.py:3751 ac=scope n,n,n,n the midway-change test patches _stable to raise ReadFailed instead of changing the file between two reads; the task text allows it
A2 r2-1 F2.1 note src/superclaude/cli/sweep/probes.py:2060 ac=scope n,n,n,n the oversize refusal reads "too large"; the task text names no phrase for it
A2 r2-1 F2.2 note src/superclaude/cli/sweep/probes.py:2060-2062 ac=scope n,n,n,n _kept_file checks the size with stat before _stable reads; a file that grows in between is caught by _stable, so this is form only
