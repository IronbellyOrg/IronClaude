persona: qa
model_class: reported by the card as GPT (agent run with model alias haiku; the pin and the harness report disagree, so independence of the class is unverified)

Condensed copy of the returned card (the agent has no write tool; the orchestrator saved it). Verdict: FAIL.

- QA-1 Blocking (Decision), label HIGH: Task 2 gives the `--what` rows the verdict-refusal outcome (exit 1, no_verdict, no writes) but a refused `--what` sentence is replaced by the default sentence and the issue closes (settle.sh:721-739; test_closeout_protocol.py:2076-2083). The same paragraph asks to inspect the posted note, contradicting its no-write assertion. Fix: split verdict rows (refused, no write) from `--what` rows (closed_now, default sentence, token absent from note).
- QA-2 Blocking (Decision), label HIGH: Task 3 says stderr holds only the fixed reason; Task 1 keeps the extra `verdict_refuse` line (settle.sh:548-550, 564-565), so two lines print.
- QA-3 Blocking (Decision), label HIGH: Task 1 acceptance forbids the match in every WORK file, but the callers already write the text there (settle.sh:563-564, 725-727); spec line 14 asks only for no additional stored copy.
- QA-4 Blocking (Missing), label HIGH: Task 5 forbids changing `.claude/` yet requires `make verify-sync`, which compares src with `.claude/` (Makefile:108-123, 165-182); the plan needs `make sync-dev` first, with the generated copies not staged.
- Note: verdict input reaches the text gate before the awk shape check (settle.sh:563-567), so a token in `reason` is refused for the right cause.
