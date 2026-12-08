221680f5d5cf70f7c018bca9724da2fd81f1b3e9
A1 r1-1 F1.1 minor tests/skills/api_error_coordinator_sim.py:367 ac=scope n,n,n,n sweep spacing of 5 minutes is enforced only in run(); a direct sweep() call has no guard (anchor was task text, not AC words, so the amiss answer fails Read-back)
A1 r1-1 F1.2 minor tests/skills/api_error_coordinator_sim.py:387-399 ac=scope n,n,n,n the intent run-notes line carries evidence_at only, not the error record time, last transcript entry time or last semantic progress time
A1 r1-1 F1.3 minor tests/skills/api_error_coordinator_sim.py:346-347 ac=scope n,n,n,n a corrupt or unreadable notes file raises out of sweep() with no L5 report (nothing is sent)
