12591ab73aa913d3fcf8ec77a9d616085a5d6aba
A1 r1-1 F1.1 minor tests/docs/test_post_release_docs.py:526 ac=scope n,n,n,n Check (b) of the contract-line test matches a guide name as a plain substring of the contract line, so a prefix such as /sc:iteration would pass; unbackticked names on the guide line escape check (b). Fix idea: compare whole tokens.
A1 r1-1 F2.1 note tests/docs/test_post_release_docs.py:462 ac=scope n,n,n,n The table-of-contents test keys headings by slug, so duplicate heading texts would overwrite each other; no duplicate numbered heading exists today.
A1 r1-1 F3.1 note tests/docs/test_post_release_docs.py:545 ac=scope n,n,n,n The wrap check accepts a following line that starts with a backtick and would report a following numbered-list line as a wrap.
