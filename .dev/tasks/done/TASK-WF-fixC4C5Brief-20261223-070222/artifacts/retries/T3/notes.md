e91f04228305100aa8dd31ad8ba114b2ccdc57bb
A1 r1-1 F1.1 minor tests/paid/timing.py:221 ac=scope n,n,n,n A header with a priority flag such as [HIGH] or [URGENT] is not read; the relay sends no priority.
A1 r1-1 F1.2 note tests/paid/timing.py:242 ac=T3.AC2 n,n,n,n A bare header with nothing under it is accepted with an empty subject; no reader matches it.
A1 r1-2 F1.1 note tests/paid/timing.py:242 ac=T3.AC2 n,n,n,n A plain status header with nothing under it is accepted with an empty subject and body.
