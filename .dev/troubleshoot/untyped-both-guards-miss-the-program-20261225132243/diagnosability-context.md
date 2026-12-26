# Diagnosability Context Card

**Issue**: Both guards miss the program name orca-ide, and recognising it the simple way would allow a quoted-message send that the launch guard refuses today
**failing_component**: src/superclaude/hooks/scripts/launch-level-guard.sh (word loop 587-637, send/ask check 639-679) and src/superclaude/hooks/scripts/require-orca-worktree-agent.sh (line 145)
**Verdict**: sufficient (recomputed after the probe rows ran; first computed as partial because the discriminator trigger fired with three surviving producers)
**Complexity**: trivial (score 1: scope spans more than 2 files +1; no intermittent, performance or security-type signal)
**Hard-stop fired**: false
**Round**: 1 of 3
**Captured bytes (failing run)**: n/a (audit-time only; the guards write no log file)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | yes | The decision is a deterministic function of the command text; the probe reproduces it on every run (tier1-observation.md). |
| Where | partial | A refusal message names the kind of action but not the word or the name test that set it (branch A, answer 1); the site was located by reading the three name tests instead. |
| Why   | partial | An allow leaves no trace (branch A, answer 2); the reason was established by paired probe rows that change only the program name. |

## Branch A — Log-call inventory

Total: 14. Breakdown: logger_call (stderr message): 5 | print: 0 | exception_handler (silent class or exit path): 9 | error_reporter_init: 0. Richness: rich 0 | minimal 6 | silent 8. `degraded`: false.

## Branch B — Log-config reachability

Effective log level: none (no level exists; refusal text goes to stderr with exit 2). Source: src/superclaude/hooks/hooks.json (registration, timeouts 3 s and 5 s). Reachability: reaches_sink 2 | filtered_out 0 | unknown 0. `degraded`: false.

## Sufficiency rubric application

Row fired: S9 on first pass (only stderr prints, deterministic symptom) gives `partial`; the discriminator trigger (three `surviving=yes` producer rows) also forces `partial`. After the paired probe rows of the tasklist were observed in this run, each producer has its own captured exit code, S14 does not apply (no layer hides the datum: the exit code is read directly), and the recomputed verdict is `sufficient` for this deterministic decision.

## Implication for diagnosis confidence

The guards' only signal is the exit code and a prose refusal on stderr; an allow is silent and no debug switch exists.
The gap: a refusal does not say which word or name test fired.
For this issue the gap is closed by paired probes that differ only in the program name, all observed in this run.
Hypotheses can be checked against captured exit codes; no instrumentation is needed before diagnosis.

## Tasklist reference

/home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/diagnosability-tasklist.md
