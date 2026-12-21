Implementer claims (not verified):
- A1 built live-session.sh with the six verbs of design 4.1, a fake coder and orca test file with the ten planned tests, and the two script-list entries.
- The A2 fix pass rewrote the script to 233 lines: a shared run_block for setup and check, a __RT_RAN marker so check refuses ssh_failed when the block never ran, a shorter header, and one TAKES map where a name ending in ? is optional (replacing the separate NEEDS map).
- It believed T4.AC1 met by the marker (live-session.sh:166) and the new check test, T4.AC4 by the 233-line count in t4-size.md, and the header line fixed at live-session.sh:7-8.
- The ? markers in TAKES were chosen to save lines; the loop that reads them was left unquoted, which is the fix-induced glob defect F2.1.
