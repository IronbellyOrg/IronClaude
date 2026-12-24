# Invariant Probe Results (second pass)

One finding is HIGH. I checked by reading the code and plan; I ran nothing.

**INV-001** | collection boundaries / guard conditions | **HIGH** | open
- **Assumption:** every question's message id can be learned from the question's own result, or from a read of its output file that ends in success.
- **Problem:** a background `ask` that times out ends in failure, so its output file does not end with `[exited with code 0]`. The plan ignores such a file completely, so the id is never noted. The later `ask --resume` returns a real answer, "an id no ask reported" answers nothing, and the question stays open. That leaves the third reported case (answer returned by resume) unfixed for background asks. That a timed-out original `ask` exits with failure is inferred: the grounding note records it for resume with `--json`.
- **Evidence:** plan `TASK-WF-issueSummary-20261224-193623.md:91` (success line required), `:110` (id only from own or late result); `artifacts/codegraph-grounding.md:29`.
- **Fix:** take the message id from any whole read of that ask's output file, whatever the exit code (noting an id answers nothing), and test a timed-out background ask followed by a successful resume.

**INV-002** | sufficiency | MEDIUM | open, depends on how Orca behaves (not checked)
- **Assumption:** dropping the repeated-reply guard (fix f) is safe because a local scan found no reply delivered twice.
- **Problem:** `source.md:76` says the new plan must not repeat exactly this fault: a reply already returned by resume shows again in a later check and closes a second question. Naming it as a limit still repeats it. It becomes HIGH if Orca does deliver the reply twice.
- **Evidence:** `source.md:74-76`; `src/superclaude/cli/sweep/asks.py:462-468` (a reply first seen in a check closes the latest open question).
- **Fix:** before dropping the guard, run one free live sequence (ask, answer, resume, then check) and record whether the reply appears again.

**INV-003** | guard conditions | MEDIUM | open
- **Assumption:** the two-question test proves fix (e), which counts only questions waiting when the background job started.
- **Problem:** the test in the plan sends the second question after the job's completion notice. The old notice-time rule passes it too. Fix (e) also means a check started before the question was sent never settles it, and the plan does not name that limit.
- **Evidence:** plan `:93`, `:100`.
- **Fix:** send the second question between the job's start result and its notice, and list "check started before the question" as a limit.

**INV-004** | count divergence / interaction | MEDIUM | open
- **Assumption:** the second task (no double record in the saved question ledger) covers two passes of the ledger reader.
- **Problem:** it covers only the shell question first and its printed copy later. With the printed `DECISION NEEDED:` line read in one pass and the shell question in the next, there are still two records. A question file and the shell question naming it, split across passes, also give two records. Both happen with or without a notice.
- **Evidence:** `src/superclaude/cli/asks/decision_ingest.py:816-817` (existing known shortcut), `:907-908` (the repeat guard looks only at printed copies); plan `:49-50`, `:58`.
- **Fix:** name both orders as limits in the plan and pull request.

Skipped: running any test or Orca command, and checking the plain (non-JSON) output of a timed-out `ask`. The main risk is INV-001, which fails quietly on the safe side: an answered question keeps showing as open.
