1aa202d5661b9bf491e7c19938cf4dc3d60968cc
A1 r1-1 F1.1 note tests/skills/test_post_release_manifest.py:489 ac=T7.AC2 n,n,n,n the line-shape check is one looping test over an ordered call list, not pytest.mark.parametrize; the calls depend on order (stub, then finish), each assert prints the failing call; same behaviour checked
