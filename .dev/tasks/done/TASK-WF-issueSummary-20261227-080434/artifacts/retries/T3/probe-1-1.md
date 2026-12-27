dd8382ae437198e7fa4b1a71373a3fb6cd5399db
families: cross-call-leak, outputs-false-clean, filter-program-starts, placeholder-per-line, submodule-abort, user-config-diff, user-config-search
defect form: a value found later than a save; a result called clean that was not; a program or user setting that changes what git does
search: grep -n -E "os.walk|_git\(|_UNSCANNED|fingerprints" src/superclaude/cli/secret_scan.py
before: sources scanned only when a call shows them; os.walk without onerror; no filter or colour overrides
coupled sites: the collect, search, diff and outputs paths of secret_scan.py and their tests
after: whole reviewed tree scanned on the first call; onerror set; filters and settings overridden
