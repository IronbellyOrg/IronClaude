f9ba365c0bde1d8dbe62cc9632af37222a9f677e
A1 r1-1 F1.1 note src/superclaude/cli/issue_watch/cycle.py:647 ac=scope n,n,n,n _Cycle.__init__ also seeds self.snapshot with an empty static snapshot, which the plan did not ask for; harmless because run overwrites it after validate_setup
