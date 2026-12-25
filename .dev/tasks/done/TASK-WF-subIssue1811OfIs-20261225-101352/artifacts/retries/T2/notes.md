e5df8d1ac1e146e824fc37807cef06ede5a1bcc8
A1 r1-1 F1.1 note tests/swarm/test_auto_inject_guard.py:441 ac=scope chk=n,n,n,n The test checks only the top level of the staged job file for a key named auto_inject_guard, so a nested key would not be caught. The code writes no such key anywhere. first=A1 origin=new
