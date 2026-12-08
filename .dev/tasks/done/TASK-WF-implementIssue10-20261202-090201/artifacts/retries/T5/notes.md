19c08033d1e4b7f1299d837233d9a12e1ee4448a
A1 r1-2 F1.1 minor tests/review/test_review_telemetry.py:595 ac=T5.AC1 amiss=n,false=n,harm=n,constraint=n the no-leak test asserts value not in stored, which cannot fail because the probe strings never enter the appended record; the validate_record asserts after it are the real check
A2 r2-2 F1.1 minor tests/review/test_review_telemetry.py:599 ac=T5.AC1 amiss=n,false=n,harm=n,constraint=n same weak assertion at the later line numbers; the validation asserts still reject the free text
