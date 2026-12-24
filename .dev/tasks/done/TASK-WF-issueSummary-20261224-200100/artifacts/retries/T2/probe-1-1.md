783eabeef3d6af5bb739b71791e4ad0956c426bc
Family dispatch-view-outlives-reply: a pending Dispatch view hides a printed copy although a person replied after the ask.
Command: grep -n 'pending' src/superclaude/cli/asks/decision_ingest.py
Before: lines 897, 898, 900, 908, 923 (_repeats_pending), 1022, 1027, 1036 (cursor shape), 1139, 1163, 1188, 1213 (ForwardReader._one)
Coupled sites: _repeats_pending reads the views, ForwardReader._one saves them, _settle keeps an ask waiting after a reply that ends in "?".
after: lines 817 897 898 900 908 923 1023 1028 1037 1140 1164 1165 1189 1191 1223 (decision_ingest.py)
