42fe9674f1eed6ae9ad5afff7b61a14032f9f193
family: stand-in-marking
defect form: a comment says every test that reads a successful AskUserQuestion result is named with stand_in, but the shape is built through shared helpers in tests with other names
command: grep -n -i -E "stand.in|STAND_IN_RESULT|pairs\(" tests/asks/test_decision_matching.py
before-output (reviewed tree 409bf0fbf4cc9cf5e8b6d870a98331e517cca3d4): lines 4, 306, 309, 311 (the comment), 313 (STAND_IN_RESULT), 349-350 (pairs), 405, 431, 502 (tests named stand_in) and the pairs( calls at 408, 432, 451, 483, 490-498, 535, 545, 557, 570-581, 826, 838
coupled sites: tests/asks/test_decision_matching.py:306-311 (the comment), STAND_IN_RESULT at 313, pairs() at 349
after: the comment at lines 306-312 now names STAND_IN_RESULT and pairs() as the marker (see recheck list)
