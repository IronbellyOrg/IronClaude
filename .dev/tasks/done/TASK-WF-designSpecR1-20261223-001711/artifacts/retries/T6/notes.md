9ffafde20afb1eee16d62f7262700ec4d3f27842
A1 r1-1 F1.1 minor src/superclaude/cli/sweep/probes.py:164-207 ac=scope n,n,n,n Only the ledger's over-bound read is reported as ledger-over-bound; an over-bound source.md is read as None and hashed as empty bytes, so the package can come out ok with a wrong source revision or conflict with source-changed; no T6 acceptance criterion rests on it.
