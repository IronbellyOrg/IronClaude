c809fdfd30633d999b3dd272b379a3e2b7761068
family a5-approval-citation: a sentence that says A5 is approved without the "(issue 771)" citation
command: grep -n -o -F -e "approved amendment A5" -e "approved A5" -- src/superclaude/core/WORKER-CONTRACT.md
before:
300:approved amendment A5
421:approved amendment A5
coupled sites: contract line 300 (carries "(issue 771)"), contract line 421 (does not); no other contract line says A5 is approved
after:
300:approved amendment A5 on 2026-12-03 (issue 771)
421:approved amendment A5 on 2026-12-03 (issue 771)
