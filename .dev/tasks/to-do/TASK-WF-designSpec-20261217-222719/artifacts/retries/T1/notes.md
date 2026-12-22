996f3eda51af3519205e4d9e9c15148edc655740
A2 r2-1 F3.1 minor src/superclaude/cli/review/decide/eval/_proc.py:76 ac=scope n,n,n,n the prefix match misses a clustered short flag such as `gh api -iX POST`; no caller builds such a command and the module docstring says the guard is against mistakes in our own calls, not a sandbox (fix if needed: refuse a short-flag cluster containing X, f or F)
