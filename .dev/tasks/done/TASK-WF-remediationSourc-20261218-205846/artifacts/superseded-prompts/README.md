# Superseded saved prompts

The archive FINAL (ledger line `FINAL: issues ...`, the first one after the five `complete` lines) flagged every saved
reviewer prompt of this package: the diff line read `Diff against the start snapshot (the files are live in the working
tree at <path>):` where the closed template reads `Diff against the start snapshot: {diff}`. The saved-prompt recovery
re-reviewed each task with a template-exact prompt (the parenthesis now sits inside the diff slot), saved as the next unused
`j` of the same `k`, and moved each defective prompt here unchanged. Every re-review returned no blocking finding.

| Moved file | Old path (under `artifacts/retries/`) | Replacing prompt (same k, higher j) |
|---|---|---|
| T1-prompt-1-1.md | T1/prompt-1-1.md | T1/prompt-1-2.md |
| T2-prompt-1-1.md | T2/prompt-1-1.md | T2/prompt-1-2.md |
| T3-prompt-1-1.md | T3/prompt-1-1.md | T3/prompt-1-2.md |
| T4-prompt-1-1.md | T4/prompt-1-1.md | T4/prompt-1-2.md |
| T4-prompt-2-1.md | T4/prompt-2-1.md | T4/prompt-2-2.md |
| T5-prompt-1-1.md | T5/prompt-1-1.md | T5/prompt-1-2.md |
| T5-prompt-2-1.md | T5/prompt-2-1.md | T5/prompt-2-3.md |
| T5-prompt-2-2.md | T5/prompt-2-2.md | T5/prompt-2-3.md |
