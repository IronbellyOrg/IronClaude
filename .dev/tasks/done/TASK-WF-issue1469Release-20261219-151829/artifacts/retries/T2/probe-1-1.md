172f6a6458495d1c49ae9c350530db6e9c0cdf35
family header-comment: command: grep -n -e wait -e RELEASE_WAIT_SECONDS src/superclaude/skills/sc-release-protocol/scripts/release.sh
  before: no header mention ; after: the header lists wait and RELEASE_WAIT_SECONDS
family test-scope: command: grep -n -e reason= tests/skills/test_release_protocol.py
  before: five wait cases ; after: three wait cases
