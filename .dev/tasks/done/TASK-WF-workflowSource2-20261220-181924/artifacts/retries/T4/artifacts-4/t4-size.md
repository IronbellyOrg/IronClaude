# live-session.sh size

`wc -l src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh`: 235 lines. The header comment is lines 1-17; the save step that setup runs on the workspace is lines 123-143 (21 lines); the rest is the usage lines, the flag reading, the six verbs and the wait. The design and plan target is about 200 lines with the header; the first version had 278 lines and was cut to 233 (the header shortened, the remote block runner shared by setup and check, the bounds read in four lines); the confirmed close of attempt 4 adds 2.
