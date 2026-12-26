e0c99a01e61800c55d473ac020096705fd8a00b2
A1 r1-1 F32B.1 blocking eval/runner.py:543 a cut-off reply was not rerun (fixed in A2).
A1 r1-1 F32B.2 blocking eval/runner.py:619 a leak hid a silent call (fixed in A2).
A1 r1-1 F32B.3 blocking eval/runner.py:57 a complete reply with a bad exit read as silence (fixed in A2).
A1 r1-1 F32B.4 blocking plan wording said "gave no answer" for any broken rule (fixed in A2).
A1 r1-1 F32B.5 blocking eval/probes.py:58 a model that never answers blocks the study; end state written in the plan (coordinator rules).
A1 r1-1 F32B.6 blocking plan said every call is rerun; P-BLEED named as the exception (fixed in A2).
A1 r1-1 F32B.7 minor eval/cli.py:269 a repeat replaces all Stage 0 results; now said in the plan.
A2 r2-1 F32B.1 blocking eval/judge.py:78 an empty reply counted as an answer (fixed).
A2 r2-1 F32B.2 blocking probes did not send the stated sizes (fixed).
A2 r2-1 F32B.3 blocking plan did not say how each probe scores a rule-breaking reply; a substituted read now counts as not measured (fixed).
A2 r2-1 F32B.4 minor eval/report.py:106 a cut-off call with a good served line still enters p90 and the good-call count (disclosed in the plan).
A3 r3-1 F32B.1 blocking plan said fallback as in production, the eval passes --no-fallback (fixed).
A3 r3-1 F32B.2 blocking eval/probes.py:170 a wrong judge beside a silent one was left open (fixed).
A3 r3-1 F32B.3 blocking eval/cli.py:276 message claimed reruns (fixed).
A3 r3-1 F32B.4 minor eval/cli.py:269 a repeat replaces measured results (disclosed in the plan).
A4 r4-1 F32B.1 blocking plan left out that a wrong judge beside a silent one counts (sentence narrowed, standing leave, not re-reviewed).
A4 r4-1 F32B.2 blocking eval/runner.py:550 a rerun reply can be refused as too late by accept, and the run is scored 0 without an INVALID mark. OPEN, escalated to the coordinator.
A4 r4-1 F32B.3 blocking plan said cut-off calls are in neither rate (sentence corrected, standing leave, not re-reviewed).
A4 r4-1 F32B.4 minor two more cases of a not-measured read (added to the plan).
A4 r4-1 F32B.5 minor eval/cli.py:273 the stop reason counts silent probes as not agreed.
