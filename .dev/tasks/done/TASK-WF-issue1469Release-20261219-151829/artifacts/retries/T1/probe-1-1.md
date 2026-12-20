63f2ffa4c726da4ee09d7a59783272ad5052846a
family stale-go-text: command: grep -n -i -e '--go' -e go_mismatch -e GO= src/superclaude/skills/sc-release-protocol/scripts/release.sh
  before: release.sh:456 (comment) ; coupled sites: none
  after: no hit
family renamed-test-pinned-by-ledger: command: grep -n -e ledger_rows -e LEDGER tests/skills/test_release_protocol.py
  before: the two ledger tests, ledger_rows and LEDGER ; coupled sites: tests named in .dev/issues/1385/findings-ledger.md
  after: no hit
family replaced-test-left-behind: command: grep -n -e run_publication -e hostile_title tests/skills/test_release_protocol.py
  before: the hostile-title test and run_publication ; after: no hit
