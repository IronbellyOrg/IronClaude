## Findings of three audits that this issue already covers

Added from the consolidated report of the three code base audits (follow-up of issue 1703, the cleanup audit): [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/afa6867bba2162f6bbb2ba831c189f52cf96f4e3/.dev/audits/fable-consolidated/CONSOLIDATED.md). The report found that issue 562 already covers the fault below, so no new issue was created for it. Statements: 1 (audit 1: 0, the code review: 1, the three-pass cleanup audit: 0); full text in [areas/92-existing-562.md](https://github.com/IronbellyOrg/IronClaude/blob/afa6867bba2162f6bbb2ba831c189f52cf96f4e3/.dev/audits/fable-consolidated/areas/92-existing-562.md). Nothing here changes the scope of this issue: use the statements as extra evidence, and close them with it.

Tags: VERIFIED = re-read in the real file for the report on 2026-12-25. NOT RE-READ = taken from the audit as written.

- `src/superclaude/cli/eval/commands.py` (strongest grade: high)
  - C-0380 · audit 2 · high · `src/superclaude/cli/eval/commands.py:1836` · Coverage gate checks only the selected evals, so --eval filters and every suite other than real exit 2 on a host with the shipped hooks installed Evidence: `suite=specs,` [VERIFIED] Re-read: `cli/eval/commands.py:1783-1794` narrows the list to the `--eval` selection and 1834-1838 hands that narrowed list and `~/.claude/settings.json` to the coverage gate. Open issue 562 reproduced the exit code 2 on 16 of 17 suites.
