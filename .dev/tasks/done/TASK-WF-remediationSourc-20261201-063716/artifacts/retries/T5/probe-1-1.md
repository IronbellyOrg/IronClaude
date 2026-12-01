86b07d16ec535f86f9318484d8515b8fd5ca4928
family: regex-first-flag-group-only (failing review r1-1, finding F1.1)
defect form: the grep branch of EARLY_EXIT_PIPE tests only the first flag group after grep, so a quiet flag in a later group (grep -F -q, grep -Fx --quiet) is missed.
command: grep -n -F -e "EARLY_EXIT_PIPE" -e "grep -Fxq" -- tests/skills/test_closeout_protocol.py
before:
1267:EARLY_EXIT_PIPE = re.compile(
1277:        if not line.lstrip().startswith("#") and EARLY_EXIT_PIPE.search(line)
1284:        """if ! printf '%s\\n' "$t" | grep -Fxq -- "$x"; then""",
1292:        """if ! grep -Fxq -- "$x" <<<"$t"; then""",
1293:        """# printf '%s\\n' "$t" | grep -Fxq -- "$x" """,
coupled sites: the pattern definition (line 1267 to 1270), its use in early_exit_pipes (line 1277), the positive samples tuple (lines 1283 to 1287) that must gain the multi-group samples, and the AC2 evidence script ./artifacts/t5-old-script-scan.py that imports early_exit_pipes (no text change needed there; its log is re-run after the fix).
after:
1267:EARLY_EXIT_PIPE = re.compile(
1277:        if not line.lstrip().startswith("#") and EARLY_EXIT_PIPE.search(line)
1284:        """if ! printf '%s\\n' "$t" | grep -Fxq -- "$x"; then""",
1294:        """if ! grep -Fxq -- "$x" <<<"$t"; then""",
1295:        """# printf '%s\\n' "$t" | grep -Fxq -- "$x" """,
