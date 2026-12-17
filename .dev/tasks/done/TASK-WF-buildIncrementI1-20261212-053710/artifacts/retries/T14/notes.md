f1d859c1b67f36cd8a6b6aa4f925882c7bbca7c9
A1 r1-1 F1.2 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/themes.py:99 ac=T14.AC1 n,n,n,n a dependency line without the leading dash is skipped, not reported
A1 r1-1 F1.3 medium src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/themes.py:29 ac=scope n,n,n,n consumer-unknown: ORDER_KINDS counts partial, completion and planned-order edges in the cycle check, REQ says hard
A1 r1-1 F1.4 medium src/superclaude/skills/sc-iteration-plan-protocol/templates/prompts/prompt-merge.md:26 ac=T14.AC2 n,n,n,n the prompt never says that a row's rank is a positive whole number
A1 r1-1 F1.5 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/themes.py:9 ac=scope n,n,n,n WORKER_REASONS and ORDER_KINDS are typed in the module although the docstring says every list is read from vocabulary.json
A2 r2-1 F2.3 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:584 ac=T14.AC3 n,n,n,n consumer-unknown: ends_3 trusts the latest ok receipt, so after prepare merge --rebuild an old receipt could stay current (same pattern in ends_2)
A2 r2-1 F2.4 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:606 ac=scope n,n,n,n check cards flips each file as it turns quiet, so a failed run can leave some flipped; the docstring still says all
