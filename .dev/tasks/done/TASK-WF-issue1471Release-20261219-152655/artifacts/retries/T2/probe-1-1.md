6d8b738f642767d938176228585a815f323da8c0
## family header-claim
defect: a header comment says the script writes nothing but one thing, while the code also fetches and makes a temporary checkout
cmd: grep -n -F -e 'writes nothing' -e 'It writes' src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh
before:
14:#           It writes nothing but the private work folder, which the session removes at the end.
coupled sites: Contract lines of the header only
after:
14:#           It writes only the remote-tracking refs that git fetch --no-tags origin brings, the
