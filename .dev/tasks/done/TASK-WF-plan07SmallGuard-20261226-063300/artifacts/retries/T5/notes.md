8b55f28ee8a29543d28fe76063cb36496359574c
A1 r1-1 F1.1 note CHANGELOG.md:9 ac=scope n,n,n,n The entry does not say that a run with both --scaffold and --dry-run returns before the new check (src/superclaude/cli/init_lite.py:384-388), so it prints the report, does not refuse and writes nothing.
